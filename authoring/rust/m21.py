# Rust Module 21: production Rust.
MOD[0] = 'rs-m21'

CONCEPTS.update({
    'rs.cli': 'command-line arguments and configuration',
    'rs.observability': 'logging with tracing',
    'rs.shipping': 'release builds, CI and distribution',
})

lesson(1, 'CLIs and config', 15, ['rs.cli'], [
    teach('Arguments and environment', '''
        ```rust
        let args: Vec<String> = std::env::args().skip(1).collect();   // skip program name
        let port = std::env::var("PORT").unwrap_or_else(|_| "8080".into());
        ```

        Real tools use **clap** (derive a struct, get `--help` for free). Parse everything at startup into a typed `Config`, validate, and exit with a clear message and non-zero code on errors: `std::process::exit(2)`.
    '''),
    rread('Parsing flags', [
        line('let args = ["--rotors", "3", "--boost", "1.2"].map(String::from);', 'Stands in for env::args().'),
        line('let c = parse(&args).unwrap();', ''),
        line('println!("{} {}", c.rotors, c.boost);', '', ('What prints?', ['`3 1.2`', '`2 1`'], 0, '')),
    ], output='3 1.2', pre=[line('struct Config { rotors: u32, boost: f64 }', ''),
                           line('fn parse(a: &[String]) -> Result<Config, String> { let mut c = Config { rotors: 2, boost: 1.0 }; for p in a.chunks(2) { match p[0].as_str() { "--rotors" => c.rotors = p[1].parse().map_err(|_| "bad rotors")?, "--boost" => c.boost = p[1].parse().map_err(|_| "bad boost")?, f => return Err(format!("unknown flag {f}")) } } Ok(c) }', '')]),
    teach('Exit codes', '''
        0 = success; non-zero = failure (scripts and CI check it). Print errors to **stderr** with `eprintln!` so they don't mix with real output.
    '''),
    rread('env var with default', [
        line('let port = env::var("MURAYON_PORT_NOT_SET").unwrap_or_else(|_| "8080".to_string());', ''),
        line('println!("port {port}");', '', ('What prints?', ['`port 8080`', 'A panic'], 0, '')),
    ], output='port 8080', uses=('std::env',)),
    quiz(
        ('Why skip(1) on env::args()?', ['The first argument is the program name', 'It is always empty'], 0, ''),
        ('Where should error messages go?', ['stderr (eprintln!)', 'stdout'], 0, ''),
    ),
    typealong('spintech CLI', '''
        ```
        ok: 3 rotors at 1.4 bar
        error: unknown flag --nitro
        ```
    ''', ['rs.cli', 'rs.result', 'rs.structs'], [
        walk('Write `struct Config` and `fn parse(args: &[&str]) -> Result<Config, String>` handling `--rotors` and `--boost` pairs', '', '', 'struct Config {\n    rotors: u32,\n    boost: f64,\n}\n\nfn parse(args: &[&str]) -> Result<Config, String> {\n    let mut c = Config { rotors: 2, boost: 1.0 };\n    for pair in args.chunks(2) {\n        let value = pair.get(1).ok_or(format!("missing value for {}", pair[0]))?;\n        match pair[0] {\n            "--rotors" => c.rotors = value.parse().map_err(|_| "bad rotors".to_string())?,\n            "--boost" => c.boost = value.parse().map_err(|_| "bad boost".to_string())?,\n            other => return Err(format!("unknown flag {other}")),\n        }\n    }\n    Ok(c)\n}', '',
             [pattern('parse', r'fn\s+parse\s*\(\s*args\s*:\s*&\[&str\]\s*\)', 'Take &[&str].')]),
        walk('Parse a good and a bad argument list', '', '', RMAIN('let runs: [&[&str]; 2] = [&["--rotors", "3", "--boost", "1.4"], &["--nitro", "1"]];\nfor args in runs {\n    match parse(args) {\n        Ok(c) => println!("ok: {} rotors at {} bar", c.rotors, c.boost),\n        Err(e) => println!("error: {e}"),\n    }\n}'), '',
             [out('cli', 'ok: 3 rotors at 1.4 bar\nerror: unknown flag --nitro')]),
    ]),
    assignment('Version flag', '''
        Write `fn handle(args: &[&str]) -> String` returning `murayon 2.0.0` if any argument is `--version`, else `usage: murayon [--version]`. Print it for `["--version"]` and `[]`.
    ''', ['Prints the version then the usage line'],
        rprog('fn handle(args: &[&str]) -> String {\n    if args.contains(&"--version") {\n        "murayon 2.0.0".to_string()\n    } else {\n        "usage: murayon [--version]".to_string()\n    }\n}', 'println!("{}", handle(&["--version"]));\nprintln!("{}", handle(&[]));'), ['rs.cli'],
        [out('Prints the version then the usage line', 'murayon 2.0.0\nusage: murayon [--version]')], ['`contains(&"--version")`.']),
], [('Which crate builds CLIs from a struct?', 'clap.')])

lesson(2, 'Observability', 12, ['rs.observability'], [
    teach('tracing', '''
        The **tracing** crate gives structured, levelled logs and spans:

        ```rust
        tracing_subscriber::fmt().json().init();
        tracing::info!(driver = "Ava", secs = 58, "lap recorded");
        let span = tracing::info_span!("request", id = 42);
        let _enter = span.enter();       // every log inside carries id=42
        ```

        JSON output feeds Grafana/Datadog; spans show where time goes. Never log secrets.
    '''),
    rread('A structured line by hand', [
        line('log("info", "lap recorded", &[("driver", "Ava"), ("secs", "58")]);', ''),
    ], output='{"level":"info","msg":"lap recorded","driver":"Ava","secs":"58"}', pre=[line('fn log(level: &str, msg: &str, fields: &[(&str, &str)]) {', ''), line('    let mut s = format!("{{\\"level\\":\\"{level}\\",\\"msg\\":\\"{msg}\\"");', '`{{` prints a literal brace.'), line('    for (k, v) in fields { s.push_str(&format!(",\\"{k}\\":\\"{v}\\"")); }', ''), line('    println!("{s}}}");', ''), line('}', '')]),
    teach('Levels', '''
        `error! > warn! > info! > debug! > trace!`. Set with `RUST_LOG=info,spintech=debug` to turn on detail for one module without code changes.
    '''),
    read('tracing setup (reference)', [
        line('tracing_subscriber::fmt()', ''),
        line('    .with_env_filter(EnvFilter::from_default_env())', 'Reads RUST_LOG.'),
        line('    .json()', ''),
        line('    .init();', ''),
    ], intro='Read along.'),
    quiz(
        ('What do tracing spans add?', ['Shared context and timing for a block of work', 'Colours'], 0, ''),
        ('How do you change log levels without recompiling?', ['RUST_LOG environment variable', 'Edit the code'], 0, ''),
    ),
    typealong('Levelled logger', '''
        ```
        {"level":"INFO","req":"r1","msg":"GET /laps"}
        {"level":"ERROR","req":"r1","msg":"db timeout"}
        ```
    ''', ['rs.observability', 'rs.enums', 'rs.structs'], [
        walk('Declare `#[derive(PartialEq, PartialOrd, Debug, Clone, Copy)] enum Level { Debug, Info, Error }` and `struct Logger { min: Level, req: &\'static str }` with `fn log(&self, level: Level, msg: &str)`', '', '', "#[derive(PartialEq, PartialOrd, Debug, Clone, Copy)]\nenum Level {\n    Debug,\n    Info,\n    Error,\n}\n\nstruct Logger {\n    min: Level,\n    req: &'static str,\n}\n\nimpl Logger {\n    fn log(&self, level: Level, msg: &str) {\n        if level < self.min {\n            return;\n        }\n        let name = format!(\"{:?}\", level).to_uppercase();\n        println!(\"{{\\\"level\\\":\\\"{name}\\\",\\\"req\\\":\\\"{}\\\",\\\"msg\\\":\\\"{msg}\\\"}}\", self.req);\n    }\n}", 'Derived PartialOrd orders variants by declaration.',
             [pattern('logger', r'struct\s+Logger', 'Write Logger.')]),
        walk('Log debug (hidden), info and error', '', '', RMAIN('let log = Logger { min: Level::Info, req: "r1" };\nlog.log(Level::Debug, "parsing body");\nlog.log(Level::Info, "GET /laps");\nlog.log(Level::Error, "db timeout");'), '',
             [out('log', '{"level":"INFO","req":"r1","msg":"GET /laps"}\n{"level":"ERROR","req":"r1","msg":"db timeout"}')]),
    ]),
    assignment('Redact', '''
        Write `fn redact(line: &str) -> String` replacing the value after `token=` (up to the next space or end) with `***`. Print it for `auth user=7 token=abc123 ok`.
    ''', ['Prints `auth user=7 token=*** ok`'],
        rprog('fn redact(line: &str) -> String {\n    line.split(\' \')\n        .map(|w| if w.starts_with("token=") { "token=***".to_string() } else { w.to_string() })\n        .collect::<Vec<_>>()\n        .join(" ")\n}', 'println!("{}", redact("auth user=7 token=abc123 ok"));'), ['rs.observability'],
        [out('Prints `auth user=7 token=*** ok`', 'auth user=7 token=*** ok')], ['Split on spaces, map, join.']),
], [('Why structured logs?', 'So log tools can filter and aggregate by field.')])

lesson(3, 'Shipping Rust', 12, ['rs.shipping'], [
    teach('A release checklist', '''
        - `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test` in CI on Linux, Windows and macOS.
        - `cargo audit` / `cargo deny` for vulnerable or unwanted dependencies.
        - Release profile: `opt-level = 3`, `lto = "thin"`, `codegen-units = 1`, `strip = true`.
        - Cross-compile targets (`x86_64-pc-windows-msvc`, `aarch64-apple-darwin`) in CI; tools like `cargo-dist` build installers.
        - Version with semver; tag releases.
    '''),
    read('Cargo.toml release profile', [
        line('[profile.release]', ''),
        line('opt-level = 3', ''),
        line('lto = "thin"', 'Link-time optimisation across crates.'),
        line('codegen-units = 1', 'Slower build, faster binary.'),
        line('strip = true', 'Smaller binary.'),
        line('panic = "abort"', 'Optional: smaller and faster if you never catch panics.'),
    ], intro='Read along.'),
    teach('Version from Cargo', '''
        `env!("CARGO_PKG_VERSION")` bakes the package version into the binary at compile time, so `--version` can never drift from Cargo.toml. For a value your CI sets, use `option_env!("NAME")` with a fallback.
    '''),
    rread('Compile-time version', [
        line('let v = option_env!("SPINTECH_VERSION").unwrap_or("0.0.0-dev");', 'A CI pipeline would set SPINTECH_VERSION when building.'),
        line('println!("spintech {v}");', '', ('What prints when SPINTECH_VERSION is not set?', ['`spintech 0.0.0-dev`', 'A compile error'], 0, '')),
    ], output='spintech 0.0.0-dev'),
    quiz(
        ('Which command fails CI on lint warnings?', ['`cargo clippy -- -D warnings`', '`cargo build`'], 0, ''),
        ('What does `cargo audit` check?', ['Dependencies with known vulnerabilities', 'Formatting'], 0, ''),
    ),
    typealong('Release banner', '''
        ```
        spintech 0.0.0-dev (release checks: 3/3)
        ```
    ''', ['rs.shipping', 'rs.cli'], [
        walk('Write `fn smoke_checks() -> (u32, u32)` running three quick self-checks (maths, bytes round trip, parse) returning (passed, total)', '', '', 'fn smoke_checks() -> (u32, u32) {\n    let checks = [\n        1 + 1 == 2,\n        u32::from_le_bytes(6500u32.to_le_bytes()) == 6500,\n        "58".parse::<u32>() == Ok(58),\n    ];\n    (checks.iter().filter(|&&ok| ok).count() as u32, checks.len() as u32)\n}', '',
             [pattern('checks', r'fn\s+smoke_checks', 'Write smoke_checks.')]),
        walk('Print the banner with the compile-time version', '', '', RMAIN('let v = option_env!("SPINTECH_VERSION").unwrap_or("0.0.0-dev");\nlet (ok, total) = smoke_checks();\nprintln!("spintech {v} (release checks: {ok}/{total})");'), '',
             [out('banner', 'spintech 0.0.0-dev (release checks: 3/3)')]),
    ]),
    assignment('Next version', '''
        Write `fn next(v: &str, kind: &str) -> String` for `major`/`minor`/`patch` and print `next("1.4.2", "minor")` and `next("1.4.2", "major")`.
    ''', ['Prints `1.5.0` then `2.0.0`'],
        rprog('fn next(v: &str, kind: &str) -> String {\n    let p: Vec<u32> = v.split(\'.\').map(|x| x.parse().unwrap()).collect();\n    match kind {\n        "major" => format!("{}.0.0", p[0] + 1),\n        "minor" => format!("{}.{}.0", p[0], p[1] + 1),\n        _ => format!("{}.{}.{}", p[0], p[1], p[2] + 1),\n    }\n}', 'println!("{}", next("1.4.2", "minor"));\nprintln!("{}", next("1.4.2", "major"));'), ['rs.shipping'],
        [out('Prints `1.5.0` then `2.0.0`', '1.5.0\n2.0.0')], ['Split, parse, rebuild.']),
], [('Name three steps in a Rust release pipeline.', 'fmt/clippy/test in CI, cargo audit, optimised release profile and tagged versions.')])
