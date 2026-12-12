//! Finds each language's compiler/runtime on this machine (cached until a re-check).

use std::collections::HashMap;
use std::sync::Mutex;
use std::time::Duration;

use serde::Serialize;

use crate::runner::run_proc;

#[derive(Debug, Clone)]
pub struct Resolved {
    pub bin: String,
    pub pre: Vec<String>,
}

#[derive(Debug, Clone, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Toolchain {
    pub id: String,
    pub name: String,
    pub found: bool,
    pub bin: Option<String>,
    pub version: Option<String>,
    pub install: String,
    pub note: Option<String>,
}

struct Def {
    id: &'static str,
    name: &'static str,
    cands: &'static [(&'static str, &'static [&'static str])],
    version: &'static [&'static str],
    win: &'static str,
    linux: &'static str,
    note: Option<&'static str>,
}

#[cfg(windows)]
const PY: &[(&str, &[&str])] = &[("py", &["-3"]), ("python", &[]), ("python3", &[])];
#[cfg(not(windows))]
const PY: &[(&str, &[&str])] = &[("python3", &[]), ("python", &[])];
#[cfg(windows)]
const BASH: &[(&str, &[&str])] = &[("C:\\Program Files\\Git\\bin\\bash.exe", &[]), ("C:\\Program Files\\Git\\usr\\bin\\bash.exe", &[])];
#[cfg(not(windows))]
const BASH: &[(&str, &[&str])] = &[("bash", &[])];
#[cfg(windows)]
const TSC: &[(&str, &[&str])] = &[("tsc.cmd", &[])];
#[cfg(not(windows))]
const TSC: &[(&str, &[&str])] = &[("tsc", &[])];

const DEFS: &[Def] = &[
    Def { id: "python", name: "Python 3", cands: PY, version: &["--version"], win: "winget install -e --id Python.Python.3.12", linux: "sudo apt install python3", note: None },
    Def { id: "node", name: "Node.js", cands: &[("node", &[])], version: &["--version"], win: "winget install -e --id OpenJS.NodeJS.LTS", linux: "sudo apt install nodejs", note: Some("Also runs the SQL, HTML and CSS lessons (Node 22.13 or newer).") },
    Def { id: "tsc", name: "TypeScript compiler", cands: TSC, version: &["--version"], win: "npm install -g typescript", linux: "npm install -g typescript", note: None },
    Def { id: "cc", name: "C compiler", cands: &[("gcc", &[]), ("clang", &[])], version: &["--version"], win: "winget install -e --id BrechtSanders.WinLibs.POSIX.UCRT", linux: "sudo apt install build-essential", note: Some("GCC or Clang.") },
    Def { id: "cxx", name: "C++ compiler", cands: &[("g++", &[]), ("clang++", &[])], version: &["--version"], win: "winget install -e --id BrechtSanders.WinLibs.POSIX.UCRT", linux: "sudo apt install build-essential", note: None },
    Def { id: "javac", name: "Java (JDK 21+)", cands: &[("javac", &[])], version: &["-version"], win: "winget install -e --id EclipseAdoptium.Temurin.21.JDK", linux: "sudo apt install openjdk-21-jdk", note: None },
    Def { id: "java", name: "Java runtime", cands: &[("java", &[])], version: &["-version"], win: "winget install -e --id EclipseAdoptium.Temurin.21.JDK", linux: "sudo apt install openjdk-21-jdk", note: None },
    Def { id: "rustc", name: "Rust", cands: &[("rustc", &[])], version: &["--version"], win: "winget install -e --id Rustlang.Rustup", linux: "curl --proto =https -sSf https://sh.rustup.rs | sh", note: None },
    Def { id: "swiftc", name: "Swift", cands: &[("swiftc", &[])], version: &["--version"], win: "winget install -e --id Swift.Toolchain", linux: "see swift.org/install/linux", note: Some("SwiftUI and iOS lessons need a Mac.") },
    Def { id: "lua", name: "Lua 5.4", cands: &[("lua", &[]), ("lua5.4", &[]), ("lua54", &[])], version: &["-v"], win: "winget install -e --id DEVCOM.Lua", linux: "sudo apt install lua5.4", note: None },
    Def { id: "bash", name: "Bash", cands: BASH, version: &["--version"], win: "winget install -e --id Git.Git", linux: "preinstalled", note: Some("On Windows the Academy uses Git Bash.") },
    Def { id: "svl", name: "SVL 0.8.7", cands: &[("svl", &[])], version: &["--version"], win: "Set the SVL path in Settings", linux: "Set the SVL path in Settings", note: None },
    Def { id: "git", name: "Git", cands: &[("git", &[])], version: &["--version"], win: "winget install -e --id Git.Git", linux: "sudo apt install git", note: None },
];

#[derive(Default)]
pub struct Tools {
    svl: Option<String>,
    cache: Mutex<Option<HashMap<String, (Toolchain, Option<Resolved>)>>>,
}

impl Tools {
    pub fn with_svl(svl: Option<String>) -> Self {
        Tools { svl, cache: Mutex::new(None) }
    }

    fn probe(&self, d: &Def) -> (Toolchain, Option<Resolved>) {
        let svl_cand;
        let cands: Vec<(String, Vec<String>)> = if d.id == "svl" && self.svl.is_some() {
            svl_cand = self.svl.clone().unwrap();
            vec![(svl_cand, vec![])]
        } else {
            d.cands.iter().map(|(b, a)| (b.to_string(), a.iter().map(|s| s.to_string()).collect())).collect()
        };
        let install = if cfg!(windows) { d.win } else { d.linux }.to_string();
        let mut row = Toolchain { id: d.id.into(), name: d.name.into(), found: false, bin: None, version: None, install, note: d.note.map(String::from) };
        for (bin, pre) in cands {
            if bin.contains('\\') && !std::path::Path::new(&bin).exists() {
                continue;
            }
            let mut args = pre.clone();
            args.extend(d.version.iter().map(|s| s.to_string()));
            let r = run_proc(&bin, &args, &std::env::temp_dir(), None, Duration::from_secs(8));
            if r.not_found || r.timed_out || r.exit.is_none() {
                continue;
            }
            let all = format!("{}\n{}", r.stdout, r.stderr);
            let v = all.lines().map(str::trim).find(|l| !l.is_empty() && !l.starts_with("Picked up")).unwrap_or("").to_string();
            // Windows ships a python.exe stub that opens the Store and prints no version.
            if d.id == "python" && !v.contains("Python 3") {
                continue;
            }
            row.found = true;
            row.bin = Some(bin.clone());
            row.version = Some(v);
            return (row, Some(Resolved { bin, pre }));
        }
        (row, None)
    }

    pub fn scan(&self, refresh: bool) -> Vec<Toolchain> {
        let mut c = self.cache.lock().unwrap();
        if c.is_none() || refresh {
            let rows: Vec<_> = thread_scope_probe(self);
            *c = Some(rows.into_iter().map(|(t, r)| (t.id.clone(), (t, r))).collect());
        }
        let map = c.as_ref().unwrap();
        DEFS.iter().filter_map(|d| map.get(d.id).map(|(t, _)| t.clone())).collect()
    }

    pub fn resolve(&self, id: &str) -> Option<Resolved> {
        {
            let c = self.cache.lock().unwrap();
            if let Some(m) = c.as_ref() {
                return m.get(id).and_then(|(_, r)| r.clone());
            }
        }
        // Not scanned yet: probe only what is needed (keeps the first run fast).
        let d = DEFS.iter().find(|d| d.id == id)?;
        self.probe(d).1
    }
}

fn thread_scope_probe(t: &Tools) -> Vec<(Toolchain, Option<Resolved>)> {
    std::thread::scope(|s| {
        let hs: Vec<_> = DEFS.iter().map(|d| s.spawn(move || t.probe(d))).collect();
        hs.into_iter().map(|h| h.join().unwrap()).collect()
    })
}
