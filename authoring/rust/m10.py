# Rust Module 10: modules.
MOD[0] = 'rs-m10'

CONCEPTS.update({
    'rs.mod': 'mod, pub and use',
    'rs.crates': 'crates, workspaces and dependencies',
    'rs.docs-tests': 'doc comments and unit tests',
})

lesson(1, 'Modules', 15, ['rs.mod'], [
    teach('Organising code', '''
        Modules group code and control visibility:

        ```rust
        mod engine {
            pub struct Engine { pub hp: u32, code: String }   // code is private
            impl Engine {
                pub fn new(code: &str, hp: u32) -> Self { Engine { hp, code: code.into() } }
            }
            fn helper() {}            // private to the module
        }
        use engine::Engine;
        ```

        Everything is private by default; `pub` exposes it. In a project, `mod engine;` loads `src/engine.rs`.
    '''),
    rread('pub and use', [
        line('let e = units::kmh(100.0);', ''),
        line('println!("{e}");', '', ('What prints?', ['`160.9`', 'A compile error'], 0, '')),
    ], output='160.9', pre=[line('mod units {', ''), line('    pub fn kmh(mph: f64) -> f64 { round1(mph * 1.609) }', 'Public.'), line('    fn round1(x: f64) -> f64 { (x * 10.0).round() / 10.0 }', 'Private helper.'), line('}', '')]),
    teach('Paths', '''
        `crate::engine::Engine` (absolute), `super::helper` (parent module), `self::x`. `pub(crate)` makes something visible within the crate but not to outside users.
    '''),
    rread('Nested modules', [
        line('println!("{}", murayon::telemetry::peak(&[4000, 9000, 7000]));', '', ('What prints?', ['`9000`', '`4000`'], 0, '')),
    ], output='9000', pre=[line('mod murayon { pub mod telemetry { pub fn peak(v: &[u32]) -> u32 { *v.iter().max().unwrap() } } }', '')]),
    quiz(
        ('Default visibility in Rust?', ['Private', 'Public'], 0, ''),
        ('`mod engine;` in main.rs loads...', ['src/engine.rs', 'a crate from crates.io'], 0, ''),
    ),
    typealong('Units module', '''
        ```
        100 mph = 160.9 km/h
        255 hp = 190.2 kW
        ```
    ''', ['rs.mod', 'rs.fns'], [
        walk('Write `mod units` with public `kmh` and `kw` (×0.7457) and a private `round1`', '', '',
             'mod units {\n    fn round1(x: f64) -> f64 {\n        (x * 10.0).round() / 10.0\n    }\n\n    pub fn kmh(mph: f64) -> f64 {\n        round1(mph * 1.609)\n    }\n\n    pub fn kw(hp: f64) -> f64 {\n        round1(hp * 0.7457)\n    }\n}', '',
             [pattern('mod', r'mod\s+units\s*\{[\s\S]*pub\s+fn\s+kmh', 'Make kmh pub.')]),
        walk('`use units::{kmh, kw};` and print both conversions', '', '', 'use units::{kmh, kw};\n\n' + RMAIN('println!("100 mph = {} km/h", kmh(100.0));\nprintln!("255 hp = {} kW", kw(255.0));'), '',
             [out('units', '100 mph = 160.9 km/h\n255 hp = 190.2 kW')]),
    ]),
    assignment('Garage module', '''
        Write `mod garage { pub fn bays() -> u32 { 4 } }` and print `bays: 4` by calling `garage::bays()`.
    ''', ['Prints `bays: 4`'],
        rprog('mod garage {\n    pub fn bays() -> u32 {\n        4\n    }\n}', 'println!("bays: {}", garage::bays());'), ['rs.mod'],
        [out('Prints `bays: 4`', 'bays: 4')], ['Needs `pub`.']),
], [('How do you expose an item from a module?', 'Mark it `pub`.')])

lesson(2, 'Crates and workspaces', 12, ['rs.crates'], [
    teach('Packages of code', '''
        - A **crate** is a compilation unit: a binary (`src/main.rs`) or library (`src/lib.rs`).
        - A **package** (Cargo.toml) holds one or more crates.
        - A **workspace** groups packages sharing one `Cargo.lock` and `target/` (e.g. `spintech-core`, `spintech-cli`, `spintech-gui`).

        Add dependencies with `cargo add serde --features derive`. Popular crates: serde, tokio, clap, anyhow, rayon.
    '''),
    read('Workspace Cargo.toml', [
        line('[workspace]', ''),
        line('members = ["core", "cli", "gui"]', ''),
        line('resolver = "2"', ''),
        line('[workspace.dependencies]', ''),
        line('serde = { version = "1", features = ["derive"] }', 'Shared version for every member.'),
    ], intro='Read along.'),
    teach('Library API design', '''
        `lib.rs` re-exports the public API (`pub use crate::engine::Engine;`). Keep internals private so you can change them without a major version bump (semver applies to crates too).
    '''),
    read('Using a dependency (reference)', [
        line('use serde::{Deserialize, Serialize};', ''),
        line('#[derive(Serialize, Deserialize)]', 'serde generates JSON conversion code.'),
        line('struct Lap { driver: String, secs: u32 }', ''),
        line('let json = serde_json::to_string(&lap)?;', ''),
    ], intro='Read along.'),
    quiz(
        ('Binary crate root file?', ['src/main.rs', 'src/lib.rs'], 0, ''),
        ('What does a workspace share?', ['One Cargo.lock and target directory', 'One main function'], 0, ''),
    ),
    typealong('Semver check', '''
        ```
        1.4.2 -> 1.5.0: compatible
        1.4.2 -> 2.0.0: breaking
        ```
    ''', ['rs.crates', 'rs.string'], [
        walk('Write `fn major(v: &str) -> u32` parsing the first number', '', '', 'fn major(v: &str) -> u32 {\n    v.split(\'.\').next().unwrap().parse().unwrap()\n}', '',
             [pattern('major', r'fn\s+major', 'Write major().')]),
        walk('Compare `1.4.2` with two upgrades (same major = compatible)', '', '', RMAIN('for to in ["1.5.0", "2.0.0"] {\n    let verdict = if major("1.4.2") == major(to) { "compatible" } else { "breaking" };\n    println!("1.4.2 -> {to}: {verdict}");\n}'), '',
             [out('semver', '1.4.2 -> 1.5.0: compatible\n1.4.2 -> 2.0.0: breaking')]),
    ]),
    assignment('Crate name', '''
        Write `fn crate_name(dep: &str) -> &str` returning the part before ` = ` in a Cargo.toml line. Print it for `serde = "1"`.
    ''', ['Prints `serde`'],
        rprog('fn crate_name(dep: &str) -> &str {\n    dep.split(" = ").next().unwrap()\n}', 'println!("{}", crate_name("serde = \\"1\\""));'), ['rs.crates'],
        [out('Prints `serde`', 'serde')], ['split on " = ".']),
], [('Crate vs package?', 'A crate is one compilation unit; a package (Cargo.toml) holds crates.')])

lesson(3, 'Docs and tests', 15, ['rs.docs-tests'], [
    teach('Tests live next to code', '''
        ```rust
        /// Returns the fastest lap.          <- doc comment (cargo doc)
        pub fn best(laps: &[u32]) -> Option<u32> { laps.iter().copied().min() }

        #[cfg(test)]
        mod tests {
            use super::*;
            #[test]
            fn finds_fastest() { assert_eq!(best(&[58, 57]), Some(57)); }
        }
        ```

        `cargo test` runs them (and code examples inside doc comments). `assert!`, `assert_eq!`, `assert_ne!`, `#[should_panic]`.
    '''),
    rread('assert_eq!', [
        line('assert_eq!(best(&[58, 57, 61]), Some(57));', 'Panics with both values if they differ.'),
        line('assert_eq!(best(&[]), None);', ''),
        line('println!("2 checks passed");', '', ('What prints?', ['`2 checks passed`', 'A panic'], 0, '')),
    ], output='2 checks passed', pre=[line('/// Returns the fastest lap, if any.', 'A doc comment.'), line('fn best(laps: &[u32]) -> Option<u32> { laps.iter().copied().min() }', '')]),
    teach('Integration tests', '''
        Files in `tests/` test your crate's public API like an outside user. `cargo test -- --nocapture` shows printed output; `cargo test name` runs matching tests.
    '''),
    read('A test module (reference)', [
        line('#[cfg(test)]', 'Compiled only for `cargo test`.'),
        line('mod tests {', ''),
        line('    use super::*;', ''),
        line('    #[test]', ''),
        line('    fn empty_is_none() { assert_eq!(best(&[]), None); }', ''),
        line('}', ''),
    ], intro='Read along.'),
    quiz(
        ('Command to run tests?', ['`cargo test`', '`cargo check`'], 0, ''),
        ('`///` starts...', ['a doc comment', 'a test'], 0, ''),
    ),
    typealong('Self-checking gear table', '''
        ```
        6 assertions passed
        ```
    ''', ['rs.docs-tests', 'rs.control'], [
        walk('Write a documented `fn gear_for(kmh: u32) -> u32` (1 <30, 2 <60, 3 <90, 4 <130, else 5)', '', '',
             '/// Picks a gear for a road speed in km/h.\nfn gear_for(kmh: u32) -> u32 {\n    match kmh {\n        0..=29 => 1,\n        30..=59 => 2,\n        60..=89 => 3,\n        90..=129 => 4,\n        _ => 5,\n    }\n}', '',
             [pattern('doc', r'///', 'Add a doc comment.')]),
        walk('In main, `assert_eq!` six boundary cases, then print the count', '', '', RMAIN('let cases = [(0, 1), (29, 1), (30, 2), (89, 3), (129, 4), (130, 5)];\nfor (kmh, gear) in cases {\n    assert_eq!(gear_for(kmh), gear, "speed {kmh}");\n}\nprintln!("{} assertions passed", cases.len());'), '',
             [out('tests', '6 assertions passed')]),
    ]),
    assignment('Leap years', '''
        Write `fn leap(y: u32) -> bool` and in main `assert!` 2024 and 2000 are leap and `assert!(!...)` for 2026 and 1900, then print `ok`.
    ''', ['Prints `ok`'],
        rprog('fn leap(y: u32) -> bool {\n    (y % 4 == 0 && y % 100 != 0) || y % 400 == 0\n}', 'assert!(leap(2024));\nassert!(leap(2000));\nassert!(!leap(2026));\nassert!(!leap(1900));\nprintln!("ok");'), ['rs.docs-tests'],
        [out('Prints `ok`', 'ok')], ['Centuries need /400.']),
], [('Where do Rust unit tests usually live?', 'In a #[cfg(test)] mod tests inside the same file.')])
