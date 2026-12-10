//! Grades a learner's code against a step's checks and explains what is off.

use std::collections::HashMap;

use regex::Regex;
use serde::Serialize;

use crate::content::{Check, Mistake};
use crate::runner::{norm, run_files, RunRes, DEFAULT_TIMEOUT};
use crate::tools::Tools;

#[derive(Debug, Clone, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct CheckRow {
    pub name: String,
    pub ok: bool,
    /// Why it failed, in plain words.
    pub say: Option<String>,
}

#[derive(Debug, Clone, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct CheckRes {
    pub ok: bool,
    pub rows: Vec<CheckRow>,
    /// The most useful single message for the learner (a known mistake, an error, or the first failure).
    pub say: Option<String>,
    /// What the program printed (first run), so the learner can see it.
    pub output: String,
    pub error: String,
    pub missing: Vec<String>,
}

/// Turns an interpreter/compiler error into one readable line.
pub fn friendly_error(lang: &str, stderr: &str) -> String {
    let lines: Vec<&str> = stderr.lines().map(str::trim_end).filter(|l| !l.trim().is_empty()).collect();
    if lang == "python" {
        if let Some(last) = lines.last() {
            let line_no = lines.iter().rev().find_map(|l| {
                let l = l.trim();
                l.strip_prefix("File \"").and_then(|r| r.split(", line ").nth(1)).and_then(|r| r.split(|c: char| !c.is_ascii_digit()).next()).map(String::from)
            });
            return match line_no {
                Some(n) => format!("Line {n}: {}", last.trim()),
                None => last.trim().to_string(),
            };
        }
    }
    lines.iter().take(4).cloned().collect::<Vec<_>>().join("\n")
}

fn probe_lines(stdout: &str) -> String {
    norm(&stdout.lines().filter_map(|l| l.trim_start().strip_prefix("@@")).collect::<Vec<_>>().join("\n"))
}

fn explain_run(r: &RunRes, lang: &str, timeout_s: u64) -> Option<String> {
    if r.phase == "tools" {
        return Some(r.stderr.clone());
    }
    if r.timed_out {
        return Some(format!("Your program ran for {timeout_s} seconds without finishing. Look for something that repeats forever or waits for input."));
    }
    if r.phase == "compile" || r.exit != Some(0) {
        return Some(format!("Your code stopped with an error. {}", friendly_error(lang, &r.stderr)));
    }
    None
}

/// Runs every check against `code` (the whole file). Programs run once per distinct stdin/probe.
pub fn grade(tools: &Tools, lang: &str, file: &str, code: &str, checks: &[Check], mistakes: &[Mistake]) -> CheckRes {
    let mut runs: HashMap<(String, String), RunRes> = HashMap::new();
    let mut run = |probe: &str, stdin: &str| -> RunRes {
        runs.entry((probe.to_string(), stdin.to_string()))
            .or_insert_with(|| {
                let src = if probe.is_empty() { code.to_string() } else { format!("{code}\n{probe}\n") };
                run_files(tools, &[(file.to_string(), src)], file, Some(stdin), DEFAULT_TIMEOUT)
            })
            .clone()
    };
    let t = DEFAULT_TIMEOUT.as_secs();
    let mut rows = vec![];
    let mut first_output = None::<RunRes>;
    let mut run_problem = None::<String>;
    let mut missing = vec![];
    for c in checks {
        let row = match c {
            Check::Pattern { name, regex, say } => {
                let ok = Regex::new(regex).map(|r| r.is_match(code)).unwrap_or(false);
                CheckRow { name: name.clone(), ok, say: if ok { None } else { say.clone() } }
            }
            Check::Runs { name } => {
                let r = run("", "");
                let p = explain_run(&r, lang, t);
                first_output.get_or_insert(r.clone());
                missing = r.missing.clone();
                if p.is_some() { run_problem.get_or_insert(p.clone().unwrap()); }
                CheckRow { name: name.clone(), ok: p.is_none(), say: p }
            }
            Check::Output { name, stdin, expect } => {
                let r = run("", stdin.as_deref().unwrap_or(""));
                first_output.get_or_insert(r.clone());
                missing = r.missing.clone();
                if let Some(p) = explain_run(&r, lang, t) {
                    run_problem.get_or_insert(p.clone());
                    CheckRow { name: name.clone(), ok: false, say: Some(p) }
                } else {
                    let got = norm(&r.stdout);
                    let want = norm(expect);
                    let ok = got == want;
                    let say = (!ok).then(|| {
                        if got.is_empty() { format!("Your program printed nothing. It should print:\n{want}") } else { format!("Your program printed:\n{got}\nIt should print:\n{want}") }
                    });
                    CheckRow { name: name.clone(), ok, say }
                }
            }
            Check::Probe { name, probe, expect, stdin, say } => {
                let r = run(probe, stdin.as_deref().unwrap_or(""));
                missing = r.missing.clone();
                if r.phase == "tools" || r.timed_out || r.exit != Some(0) {
                    // The probe failing usually means the name it reads doesn't exist yet.
                    let p = if r.phase == "tools" || r.timed_out { explain_run(&r, lang, t) } else {
                        Some(say.clone().unwrap_or_else(|| format!("Not there yet. {}", friendly_error(lang, &r.stderr))))
                    };
                    CheckRow { name: name.clone(), ok: false, say: p }
                } else {
                    let ok = probe_lines(&r.stdout) == norm(expect);
                    CheckRow { name: name.clone(), ok, say: if ok { None } else { say.clone() } }
                }
            }
        };
        rows.push(row);
    }
    let ok = rows.iter().all(|r| r.ok);
    let mistake = if ok { None } else {
        mistakes.iter().find(|m| Regex::new(&m.regex).map(|r| r.is_match(code)).unwrap_or(false)).map(|m| m.say.clone())
    };
    let say = if ok { None } else { mistake.or(run_problem).or_else(|| rows.iter().find(|r| !r.ok).and_then(|r| r.say.clone())) };
    let first = first_output.unwrap_or_default();
    CheckRes { ok, rows, say, output: first.stdout, error: if first.exit == Some(0) { String::new() } else { friendly_error(lang, &first.stderr) }, missing }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn g(code: &str, checks: Vec<Check>, mistakes: Vec<Mistake>) -> CheckRes {
        grade(&Tools::default(), "python", "main.py", code, &checks, &mistakes)
    }

    #[test]
    fn output_check_passes_and_explains_failures() {
        let c = || vec![Check::Output { name: "prints Ava".into(), stdin: None, expect: "Ava".into() }];
        assert!(g("print('Ava')", c(), vec![]).ok);
        let r = g("print('ava')", c(), vec![]);
        assert!(!r.ok);
        assert!(r.say.unwrap().contains("It should print:\nAva"));
    }

    #[test]
    fn probe_reads_a_variable() {
        let c = || vec![Check::Probe { name: "car holds RX-7".into(), probe: "print('@@' + repr(car))".into(), expect: "'RX-7'".into(), stdin: None, say: Some("Store the text RX-7 in car.".into()) }];
        assert!(g("car = \"RX-7\"", c(), vec![]).ok);
        let r = g("car = RX-7", c(), vec![]);
        assert!(!r.ok);
    }

    #[test]
    fn known_mistake_message_wins() {
        let r = g(
            "car = RX-7",
            vec![Check::Probe { name: "car".into(), probe: "print('@@' + repr(car))".into(), expect: "'RX-7'".into(), stdin: None, say: None }],
            vec![Mistake { regex: r"car\s*=\s*RX".into(), say: "Text needs quotes around it.".into() }],
        );
        assert_eq!(r.say.as_deref(), Some("Text needs quotes around it."));
    }

    #[test]
    fn python_errors_are_one_readable_line() {
        let e = "Traceback (most recent call last):\n  File \"/tmp/x/main.py\", line 2, in <module>\n    print(nam)\nNameError: name 'nam' is not defined\n";
        assert_eq!(friendly_error("python", e), "Line 2: NameError: name 'nam' is not defined");
    }
}
