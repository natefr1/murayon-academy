//! Verifies academy-content with the same runner and checks the app uses:
//!   - structure: step order, short teach text, only-what-was-taught (`uses` ⊆ taught)
//!   - read-alongs: the program prints the output the lesson claims
//!   - type-alongs: each step's model line passes its checks, and the file before that line fails them
//!   - assignments: the reference solution passes every check, the starter fails
//! Usage: content-check [path-to-academy-content] [--strict] [--course python]
//! Without --strict, lessons whose toolchain is missing are skipped.

use std::path::PathBuf;

use academy::checks::grade;
use academy::content::{validate, Bundle, Step};
use academy::runner::{norm, run_files, DEFAULT_TIMEOUT};
use academy::tools::Tools;

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let strict = args.iter().any(|a| a == "--strict");
    let only = args.iter().position(|a| a == "--course").and_then(|i| args.get(i + 1)).cloned();
    let root = args.iter().find(|a| !a.starts_with("--") && Some(*a) != only.as_ref()).map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../academy-content"));
    let b = match Bundle::load(&root) {
        Ok(b) => b,
        Err(e) => {
            eprintln!("cannot load content: {e}");
            std::process::exit(1);
        }
    };
    let tools = Tools::with_svl(std::env::var("SVL_PATH").ok());
    let mut problems = 0;
    let mut verified = 0;
    let mut skipped = 0;
    let mut bad = |at: &str, msg: &str| {
        problems += 1;
        println!("  ✗ {at}: {msg}");
    };
    for e in &b.errors {
        bad("load", e);
    }
    for i in validate(&b) {
        bad(&i.at, &i.msg);
    }
    for c in b.courses.iter().filter(|c| only.as_ref().is_none_or(|o| *o == c.id)) {
        let ls = b.ordered(c);
        println!("{}  ({} lessons)", c.short, ls.len());
        for l in ls {
            // Read-alongs with an output run as a whole program, in the file the lesson's exercises use.
            let entry: Option<String> = l.steps.iter().find_map(|s| match s {
                Step::Type { file, .. } | Step::Assignment { file, .. } => Some(file.clone()),
                _ => None,
            });
            for (i, s) in l.steps.iter().enumerate() {
                let at = format!("{} step {}", l.id, i + 1);
                match s {
                    Step::Read { lines, output: Some(out), stdin, .. } => {
                        let code = lines.iter().map(|x| x.code.as_str()).collect::<Vec<_>>().join("\n");
                        let Some(file) = entry.as_deref() else { continue };
                        let r = run_files(&tools, &[(file.into(), code)], file, stdin.as_deref(), DEFAULT_TIMEOUT);
                        if r.phase == "tools" { skipped += 1; if strict { bad(&at, &r.stderr); } continue; }
                        if norm(&r.stdout) != norm(out) { bad(&at, &format!("read-along output is {:?}, lesson says {:?}", norm(&r.stdout), norm(out))); } else { verified += 1; }
                    }
                    Step::Type { file, start, steps, .. } => {
                        let mut code = start.clone();
                        for (j, ts) in steps.iter().enumerate() {
                            let before = code.clone();
                            if !code.is_empty() && !code.ends_with('\n') { code.push('\n'); }
                            code.push_str(&ts.line);
                            code.push('\n');
                            let r = grade(&tools, &l.lang, file, &code, &ts.checks, &ts.mistakes);
                            if !r.missing.is_empty() { skipped += 1; if strict { bad(&at, "toolchain missing"); } break; }
                            if !r.ok { bad(&format!("{at}.{}", j + 1), &format!("model line fails its check: {}", r.say.unwrap_or_default())); continue; }
                            if grade(&tools, &l.lang, file, &before, &ts.checks, &ts.mistakes).ok {
                                bad(&format!("{at}.{}", j + 1), "check already passes before this line is written");
                                continue;
                            }
                            verified += 1;
                        }
                    }
                    Step::Assignment { file, start, solution, checks, .. } => {
                        let r = grade(&tools, &l.lang, file, solution, checks, &[]);
                        if !r.missing.is_empty() { skipped += 1; if strict { bad(&at, "toolchain missing"); } continue; }
                        if !r.ok { bad(&at, &format!("solution fails: {}", r.say.unwrap_or_default())); continue; }
                        if grade(&tools, &l.lang, file, start, checks, &[]).ok { bad(&at, "starter already passes"); continue; }
                        verified += 1;
                    }
                    _ => {}
                }
            }
        }
    }
    println!("\n{verified} checks verified, {skipped} skipped (toolchain missing), {problems} problems. Content {}.", b.version);
    std::process::exit(if problems > 0 { 1 } else { 0 });
}
