//! Runs learner code on the machine's own toolchains: a fresh temp folder per run,
//! a time limit, a 64 KB output cap and the whole process tree killed on timeout.

use std::io::{Read, Write};
use std::path::Path;
use std::process::{Command, Stdio};
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::{Duration, Instant};

use serde::Serialize;

use crate::tools::{Resolved, Tools};

pub const OUT_CAP: usize = 64 * 1024;
pub const DEFAULT_TIMEOUT: Duration = Duration::from_secs(10);
const COMPILE_TIMEOUT: Duration = Duration::from_secs(90);

#[derive(Debug, Clone, Serialize, Default)]
#[serde(rename_all = "camelCase")]
pub struct ProcRes {
    pub stdout: String,
    pub stderr: String,
    pub exit: Option<i32>,
    pub ms: u64,
    pub timed_out: bool,
    pub truncated: bool,
    pub not_found: bool,
}

/// Outcome of running a learner's program (build + run).
#[derive(Debug, Clone, Serialize, Default)]
#[serde(rename_all = "camelCase")]
pub struct RunRes {
    /// "tools" (toolchain missing), "compile", "run"
    pub phase: String,
    pub ok: bool,
    pub stdout: String,
    pub stderr: String,
    pub exit: Option<i32>,
    pub ms: u64,
    pub timed_out: bool,
    pub truncated: bool,
    pub missing: Vec<String>,
}

fn read_capped<R: Read + Send + 'static>(mut r: R, truncated: Arc<Mutex<bool>>) -> thread::JoinHandle<Vec<u8>> {
    thread::spawn(move || {
        let mut out = Vec::new();
        let mut buf = [0u8; 8192];
        loop {
            match r.read(&mut buf) {
                Ok(0) | Err(_) => break,
                Ok(n) => {
                    if out.len() < OUT_CAP {
                        let take = n.min(OUT_CAP - out.len());
                        out.extend_from_slice(&buf[..take]);
                        if take < n {
                            *truncated.lock().unwrap() = true;
                        }
                    } else {
                        *truncated.lock().unwrap() = true;
                    }
                }
            }
        }
        out
    })
}

#[cfg(unix)]
fn kill_tree(pid: u32) {
    // The child leads its own process group, so this also kills anything it spawned.
    unsafe {
        libc::kill(-(pid as i32), libc::SIGKILL);
    }
}

#[cfg(windows)]
fn kill_tree(pid: u32) {
    use std::os::windows::process::CommandExt;
    let _ = Command::new("taskkill")
        .args(["/PID", &pid.to_string(), "/T", "/F"])
        .creation_flags(0x0800_0000)
        .output();
}

/// `npm root -g`, looked up once. None when npm is missing.
fn global_node_modules() -> Option<&'static str> {
    static DIR: std::sync::OnceLock<Option<String>> = std::sync::OnceLock::new();
    DIR.get_or_init(|| {
        let npm = if cfg!(windows) { "npm.cmd" } else { "npm" };
        let mut c = Command::new(npm);
        c.args(["root", "-g"]).stdin(Stdio::null()).stderr(Stdio::null());
        #[cfg(windows)]
        {
            use std::os::windows::process::CommandExt;
            c.creation_flags(0x0800_0000);
        }
        let out = c.output().ok()?;
        let dir = String::from_utf8_lossy(&out.stdout).trim().to_string();
        (out.status.success() && !dir.is_empty()).then_some(dir)
    })
    .as_deref()
}

/// Runs one process. Never panics; a missing binary sets `not_found`.
pub fn run_proc(bin: &str, args: &[String], cwd: &Path, stdin: Option<&str>, timeout: Duration) -> ProcRes {
    let t0 = Instant::now();
    let mut cmd = Command::new(bin);
    cmd.args(args)
        .current_dir(cwd)
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .env("PYTHONIOENCODING", "utf-8")
        .env("PYTHONUTF8", "1");
    // Let Node lessons use globally installed packages (npm install -g jsdom react ...).
    if let Some(dir) = global_node_modules() {
        if std::env::var_os("NODE_PATH").is_none() {
            cmd.env("NODE_PATH", dir);
        }
    }
    #[cfg(unix)]
    {
        use std::os::unix::process::CommandExt;
        cmd.process_group(0);
    }
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        cmd.creation_flags(0x0800_0000); // CREATE_NO_WINDOW
    }
    let mut child = match cmd.spawn() {
        Ok(c) => c,
        Err(e) => {
            return ProcRes {
                stderr: format!("Not found: {bin} ({e})"),
                not_found: e.kind() == std::io::ErrorKind::NotFound,
                ..Default::default()
            }
        }
    };
    let pid = child.id();
    let truncated = Arc::new(Mutex::new(false));
    let out_h = read_capped(child.stdout.take().unwrap(), truncated.clone());
    let err_h = read_capped(child.stderr.take().unwrap(), Arc::new(Mutex::new(false)));
    if let Some(mut si) = child.stdin.take() {
        let data = stdin.unwrap_or("").to_string();
        thread::spawn(move || {
            let _ = si.write_all(data.as_bytes());
        });
    }
    let mut timed_out = false;
    let exit = loop {
        match child.try_wait() {
            Ok(Some(st)) => break st.code(),
            Ok(None) => {
                if t0.elapsed() >= timeout || *truncated.lock().unwrap() {
                    timed_out = t0.elapsed() >= timeout;
                    kill_tree(pid);
                    let _ = child.kill();
                    let _ = child.wait();
                    break None;
                }
                thread::sleep(Duration::from_millis(10));
            }
            Err(_) => break None,
        }
    };
    let stdout = String::from_utf8_lossy(&out_h.join().unwrap_or_default()).into_owned();
    let stderr = String::from_utf8_lossy(&err_h.join().unwrap_or_default()).into_owned();
    let truncated = *truncated.lock().unwrap();
    ProcRes {
        stdout: if truncated { format!("{stdout}\n… output cut off (64 KB limit)") } else { stdout },
        stderr,
        exit,
        ms: t0.elapsed().as_millis() as u64,
        timed_out,
        truncated,
        not_found: false,
    }
}

/// One process to start. `tool` is a toolchain id or "@prog" for the compiled binary.
#[derive(Debug, Clone, PartialEq)]
pub struct Step {
    pub tool: &'static str,
    pub args: Vec<String>,
    pub compile: bool,
}

fn ext(f: &str) -> String {
    f.rsplit_once('.').map(|(_, e)| e.to_lowercase()).unwrap_or_default()
}

/// Helper script the Academy writes next to SQL, HTML and CSS lessons (run with Node).
const RUNNER_FILE: &str = "academy-runner.mjs";

fn helper_runner(entry: &str) -> Option<&'static str> {
    match ext(entry).as_str() {
        "sql" => Some(include_str!("runners/sql.mjs")),
        "html" | "htm" => Some(include_str!("runners/html.mjs")),
        "css" => Some(include_str!("runners/css.mjs")),
        _ => None,
    }
}

/// How to build and run `entry` (chosen by its extension).
pub fn plan(entry: &str, files: &[String], win: bool) -> Option<Vec<Step>> {
    let exe = if win { "prog.exe" } else { "prog" }.to_string();
    let prog = if win { "prog.exe".to_string() } else { "./prog".to_string() };
    let of = |e: &str| files.iter().filter(|f| ext(f) == e).cloned().collect::<Vec<_>>();
    let s = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<_>>();
    let base = entry.rsplit_once('.').map(|(b, _)| b).unwrap_or(entry).to_string();
    let run_prog = Step { tool: "@prog", args: vec![prog], compile: false };
    Some(match ext(entry).as_str() {
        "py" => vec![Step { tool: "python", args: s(&["-X", "utf8", entry]), compile: false }],
        "js" | "mjs" => vec![Step { tool: "node", args: s(&[entry]), compile: false }],
        "ts" => {
            let mut a = s(&["--strict", "--target", "es2022", "--module", "nodenext", "--moduleResolution", "nodenext", "--outDir", "out"]);
            a.extend(of("ts"));
            vec![Step { tool: "tsc", args: a, compile: true }, Step { tool: "node", args: vec![format!("out/{base}.js")], compile: false }]
        }
        "c" => vec![Step { tool: "cc", args: s(&["-std=c17", "-Wall", "-Wextra", "-g", "-pthread", entry, "-o", &exe, "-lm"]), compile: true }, run_prog],
        "cpp" => vec![Step { tool: "cxx", args: s(&["-std=c++20", "-Wall", "-Wextra", "-g", "-pthread", entry, "-o", &exe]), compile: true }, run_prog],
        "java" => {
            let mut a = s(&["-encoding", "UTF-8", "-d", "out"]);
            a.extend(of("java"));
            vec![Step { tool: "javac", args: a, compile: true }, Step { tool: "java", args: s(&["-Dstdout.encoding=UTF-8", "-Dstderr.encoding=UTF-8", "-cp", "out", &base]), compile: false }]
        }
        "rs" => vec![Step { tool: "rustc", args: s(&["--edition", "2021", "-g", entry, "-o", &exe]), compile: true }, run_prog],
        "swift" => {
            let mut a = s(&["-o", &exe]);
            a.extend(of("swift"));
            // On Linux, Double.rounded() and squareRoot() call libm, which swiftc doesn't link without Foundation.
            if cfg!(target_os = "linux") {
                a.push("-lm".into());
            }
            vec![Step { tool: "swiftc", args: a, compile: true }, run_prog]
        }
        "lua" => vec![Step { tool: "lua", args: s(&[entry]), compile: false }],
        "sh" => vec![Step { tool: "bash", args: s(&[entry]), compile: false }],
        "svl" => vec![Step { tool: "svl", args: s(&["run", entry]), compile: false }],
        "sql" => vec![Step { tool: "node", args: s(&["--no-warnings", RUNNER_FILE, entry]), compile: false }],
        "html" | "htm" | "css" => vec![Step { tool: "node", args: s(&[RUNNER_FILE, entry]), compile: false }],
        _ => return None,
    })
}

/// Builds and runs a program made of `files` (name → source), starting at `entry`.
pub fn run_files(tools: &Tools, files: &[(String, String)], entry: &str, stdin: Option<&str>, timeout: Duration) -> RunRes {
    let dir = match tempfile::Builder::new().prefix("murayon-run-").tempdir() {
        Ok(d) => d,
        Err(e) => return RunRes { phase: "run".into(), stderr: e.to_string(), ..Default::default() },
    };
    for (name, code) in files {
        let p = dir.path().join(name);
        if let Some(parent) = p.parent() {
            let _ = std::fs::create_dir_all(parent);
        }
        let _ = std::fs::write(&p, code);
    }
    if let Some(src) = helper_runner(entry) {
        let _ = std::fs::write(dir.path().join(RUNNER_FILE), src);
    }
    if entry.ends_with(".ts") {
        let _ = std::fs::write(dir.path().join("package.json"), "{ \"type\": \"module\" }\n");
    }
    let names: Vec<String> = files.iter().map(|(n, _)| n.clone()).collect();
    let Some(steps) = plan(entry, &names, cfg!(windows)) else {
        return RunRes { phase: "run".into(), stderr: format!("No runner for '{entry}'"), ..Default::default() };
    };
    let mut missing = vec![];
    let mut resolved: Vec<Option<Resolved>> = vec![];
    for s in &steps {
        if s.tool == "@prog" {
            resolved.push(None);
            continue;
        }
        match tools.resolve(s.tool) {
            Some(r) => resolved.push(Some(r)),
            None => {
                if !missing.contains(&s.tool.to_string()) {
                    missing.push(s.tool.to_string());
                }
                resolved.push(None);
            }
        }
    }
    if !missing.is_empty() {
        return RunRes {
            phase: "tools".into(),
            stderr: format!("{} is not installed on this PC. Open Settings → Toolchains to install it.", missing.join(", ")),
            missing,
            ..Default::default()
        };
    }
    let mut ms = 0;
    for (s, r) in steps.iter().zip(resolved.iter()) {
        let (bin, mut args) = match r {
            Some(r) => (r.bin.clone(), r.pre.clone()),
            None => (dir.path().join(&s.args[0]).to_string_lossy().into_owned(), vec![]),
        };
        args.extend(if r.is_some() { s.args.clone() } else { s.args[1..].to_vec() });
        let res = run_proc(&bin, &args, dir.path(), if s.compile { None } else { stdin }, if s.compile { COMPILE_TIMEOUT } else { timeout });
        ms += res.ms;
        if s.compile {
            if res.exit != Some(0) {
                let msg = if res.stderr.trim().is_empty() { res.stdout } else { res.stderr };
                return RunRes { phase: "compile".into(), stderr: msg, exit: res.exit, ms, ..Default::default() };
            }
            continue;
        }
        return RunRes {
            phase: "run".into(),
            ok: res.exit == Some(0) && !res.timed_out,
            stdout: res.stdout,
            stderr: res.stderr,
            exit: res.exit,
            ms,
            timed_out: res.timed_out,
            truncated: res.truncated,
            missing: vec![],
        };
    }
    RunRes { phase: "run".into(), ..Default::default() }
}

/// Collapses Windows line endings and trailing spaces so output compares fairly.
pub fn norm(s: &str) -> String {
    s.replace("\r\n", "\n").lines().map(|l| l.trim_end()).collect::<Vec<_>>().join("\n").trim().to_string()
}

#[cfg(test)]
mod tests {
    use super::*;

    fn py(code: &str, timeout: Duration) -> RunRes {
        let t = Tools::default();
        run_files(&t, &[("main.py".into(), code.into())], "main.py", None, timeout)
    }

    #[test]
    fn kills_an_endless_program_at_the_limit() {
        let t0 = Instant::now();
        let r = py("while True:\n    pass\n", Duration::from_millis(1500));
        assert!(r.timed_out, "{r:?}");
        assert!(t0.elapsed() < Duration::from_secs(5));
    }

    #[test]
    fn caps_huge_output() {
        let r = py("import sys\nfor i in range(200000): sys.stdout.write('x'*20 + '\\n')\n", DEFAULT_TIMEOUT);
        assert!(r.truncated);
        assert!(r.stdout.len() < OUT_CAP + 100);
    }

    #[test]
    fn reports_a_missing_toolchain() {
        let t = Tools::with_svl(Some("/nonexistent/svl".into()));
        let r = run_files(&t, &[("main.svl".into(), String::new())], "main.svl", None, DEFAULT_TIMEOUT);
        assert_eq!(r.phase, "tools");
        assert_eq!(r.missing, vec!["svl".to_string()]);
    }

    #[test]
    fn feeds_stdin() {
        let t = Tools::default();
        let r = run_files(&t, &[("main.py".into(), "print(int(input()) * 2)".into())], "main.py", Some("21\n"), DEFAULT_TIMEOUT);
        assert_eq!(norm(&r.stdout), "42");
    }

    #[test]
    fn windows_binary_names() {
        for f in ["main.c", "main.cpp", "main.rs", "main.swift"] {
            let p = plan(f, &[f.to_string()], true).unwrap();
            assert!(p[0].args.contains(&"prog.exe".to_string()), "{f}");
            assert_eq!(p[1].args, vec!["prog.exe".to_string()]);
        }
    }
}
