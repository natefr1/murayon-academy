# Rust Module 18: macros.
MOD[0] = 'rs-m18'

CONCEPTS.update({
    'rs.macro-rules': 'declarative macros with macro_rules!',
    'rs.macro-repeat': 'macro repetition',
    'rs.proc-macros': 'derive and procedural macros',
})

lesson(1, 'macro_rules!', 15, ['rs.macro-rules'], [
    teach('Code that writes code', '''
        Macros expand at compile time. You've used `println!`, `vec!`, `format!`, `assert_eq!`. Write your own:

        ```rust
        macro_rules! square {
            ($x:expr) => { $x * $x };
        }
        square!(7)   // 49
        ```

        Each rule matches a pattern of tokens (`$x:expr` = any expression, `$name:ident` = an identifier, `$t:ty` = a type) and produces code.
    '''),
    rread('A simple macro', [
        line('println!("{} {}", square!(7), square!(2 + 1));', 'Expands to (2 + 1) * (2 + 1) because $x:expr keeps grouping.', ('What prints?', ['`49 9`', '`49 5`'], 0, '')),
    ], output='49 9', pre=[line('macro_rules! square { ($x:expr) => { $x * $x }; }', '')]),
    teach('When to use macros', '''
        Prefer functions and generics. Use macros for things functions can't do: variable numbers of arguments, generating items (structs, impls), or compile-time checks. Debug expansions with `cargo expand`.
    '''),
    rread('Several rules', [
        line('println!("{} {}", max_of!(3), max_of!(3, 9));', '', ('What prints?', ['`3 9`', '`9 9`'], 0, '')),
    ], output='3 9', pre=[line('macro_rules! max_of {', ''), line('    ($x:expr) => { $x };', 'One argument.'), line('    ($x:expr, $y:expr) => { if $x > $y { $x } else { $y } };', 'Two arguments.'), line('}', '')]),
    quiz(
        ('When do macros expand?', ['At compile time', 'At run time'], 0, ''),
        ('`$x:expr` matches...', ['any expression', 'only identifiers'], 0, ''),
    ),
    typealong('Logging macro', '''
        ```
        [INFO] lap 3 recorded
        [WARN] coolant 105C
        ```
    ''', ['rs.macro-rules'], [
        walk('Write `macro_rules! log` with a rule `($level:ident, $($arg:tt)*)` printing `[LEVEL] ` then the formatted message', '`stringify!` turns the identifier into text; `$($arg)*` forwards everything to format!.', '',
             'macro_rules! log {\n    ($level:ident, $($arg:tt)*) => {\n        println!("[{}] {}", stringify!($level), format!($($arg)*))\n    };\n}', '',
             [pattern('macro', r'macro_rules!\s*log', 'Define the macro.')]),
        walk('Use it twice', '', '', RMAIN('let lap = 3;\nlog!(INFO, "lap {} recorded", lap);\nlog!(WARN, "coolant {}C", 105);'), '',
             [out('log', '[INFO] lap 3 recorded\n[WARN] coolant 105C')]),
    ]),
    assignment('Cube macro', '''
        Write `macro_rules! cube { ($x:expr) => { $x * $x * $x }; }` and print `cube!(3)` and `cube!(1 + 1)`.
    ''', ['Prints `27` then `8`'],
        rprog('macro_rules! cube {\n    ($x:expr) => {\n        $x * $x * $x\n    };\n}', 'println!("{}", cube!(3));\nprintln!("{}", cube!(1 + 1));'), ['rs.macro-rules'],
        [out('Prints `27` then `8`', '27\n8')], ['Same shape as square!.']),
], [('When should you write a macro instead of a function?', 'When a function can\'t express it: variadic arguments or generating items.')])

lesson(2, 'Repetition', 15, ['rs.macro-repeat'], [
    teach('$( ... ),*', '''
        `$( $x:expr ),*` matches a comma-separated list; the same `$( ... )*` in the output repeats per item:

        ```rust
        macro_rules! sum {
            ( $( $x:expr ),* ) => { 0 $( + $x )* };
        }
        sum!(58, 61, 57)   // 0 + 58 + 61 + 57
        ```

        `*` = zero or more, `+` = one or more. This is how `vec![...]` works.
    '''),
    rread('sum!', [
        line('println!("{} {}", sum!(58, 61, 57), sum!());', '', ('What prints?', ['`176 0`', 'A compile error'], 0, '')),
    ], output='176 0', pre=[line('macro_rules! sum { ( $( $x:expr ),* ) => { 0 $( + $x )* }; }', '')]),
    teach('Generating items', '''
        Macros can generate structs, impls and functions: e.g. one `unit!(Psi)`, `unit!(Rpm)` line per strong type instead of repeating boilerplate.
    '''),
    rread('Generating types', [
        line('let p = Psi(14.7); let r = Rpm(6500.0);', ''),
        line('println!("{} {}", p.value(), r.value());', '', ('What prints?', ['`14.7 6500`', 'A compile error'], 0, '')),
    ], output='14.7 6500', pre=[line('macro_rules! unit { ($name:ident) => { struct $name(f64); impl $name { fn value(&self) -> f64 { self.0 } } }; }', ''), line('unit!(Psi);', ''), line('unit!(Rpm);', '')]),
    quiz(
        ('`$( ... ),*` matches...', ['a comma-separated list (zero or more)', 'exactly one item'], 0, ''),
        ('Can macros generate structs?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Map literal', '''
        ```
        {"seat": 300, "turbo": 900}
        ```
    ''', ['rs.macro-repeat', 'rs.hashmap'], [
        walk('Write `macro_rules! map` taking `$( $k:expr => $v:expr ),*` and building a `BTreeMap`', '', '',
             'macro_rules! map {\n    ( $( $k:expr => $v:expr ),* ) => {{\n        let mut m = BTreeMap::new();\n        $( m.insert($k, $v); )*\n        m\n    }};\n}', 'Double braces make the expansion a block expression.',
             [pattern('rep', r'\$\(\s*\$k\s*:\s*expr\s*=>\s*\$v\s*:\s*expr\s*\)\s*,\s*\*', 'Match key => value pairs.')]),
        walk('Build a price map and print it', '', '', RMAIN('let prices = map!("turbo" => 900, "seat" => 300);\nprintln!("{:?}", prices);'), '',
             [out('map', '{"seat": 300, "turbo": 900}')]),
    ], start=rstart('std::collections::BTreeMap')),
    assignment('Max of many', '''
        Write `macro_rules! max_all { ($first:expr $(, $rest:expr)*) => {{ let mut m = $first; $( if $rest > m { m = $rest; } )* m }}; }` and print `max_all!(58, 61, 57)`.
    ''', ['Prints `61`'],
        rprog('macro_rules! max_all {\n    ($first:expr $(, $rest:expr)*) => {{\n        let mut m = $first;\n        $( if $rest > m { m = $rest; } )*\n        m\n    }};\n}', 'println!("{}", max_all!(58, 61, 57));'), ['rs.macro-repeat'],
        [out('Prints `61`', '61')], ['Repeat an if per extra argument.']),
], [('How does vec![...] accept any number of items?', 'With macro repetition $( ... ),*.')])

lesson(3, 'Procedural macros', 12, ['rs.proc-macros'], [
    teach('derive and attributes', '''
        **Procedural macros** are Rust functions that run at compile time on your code's tokens:

        - **derive**: `#[derive(Serialize, Deserialize)]` (serde), `#[derive(Parser)]` (clap).
        - **attribute**: `#[tokio::main]`, `#[test]`, `#[get("/laps")]`.
        - **function-like**: `sqlx::query!("SELECT ...")` (checks SQL at compile time!).

        They live in their own crate (`proc-macro = true`) using `syn` and `quote`. You'll mostly **use** them; write one when a pattern repeats across many types.
    '''),
    read('clap derive (reference)', [
        line('#[derive(Parser)]', 'Generates a full command-line parser.'),
        line('struct Args {', ''),
        line('    #[arg(long, default_value_t = 2)]', ''),
        line('    rotors: u32,', ''),
        line('    #[arg(long)]', ''),
        line('    boost: f64,', ''),
        line('}', ''),
        line('let args = Args::parse();   // --rotors 3 --boost 1.2, with --help for free', ''),
    ], intro='Read along.'),
    teach('Built-in derives you already use', '''
        `Debug`, `Clone`, `Copy`, `PartialEq`, `Eq`, `Hash`, `PartialOrd`, `Ord`, `Default` are derive macros shipped with the compiler.
    '''),
    rread('Hash derive for map keys', [
        line('let mut best: HashMap<Track, u32> = HashMap::new();', ''),
        line('best.insert(Track::Cota, 128);', ''),
        line('println!("{:?}", best.get(&Track::Cota));', '', ('What prints?', ['`Some(128)`', 'A compile error'], 0, '')),
    ], output='Some(128)', uses=('std::collections::HashMap',), pre=[line('#[derive(Debug, PartialEq, Eq, Hash)]', 'Required for HashMap keys.'), line('enum Track { Cota, Laguna }', '')]),
    quiz(
        ('Which kind is `#[tokio::main]`?', ['An attribute macro', 'A derive macro'], 0, ''),
        ('Where do proc macros live?', ['In a separate proc-macro crate', 'In main.rs'], 0, ''),
    ),
    typealong('Derived keys', '''
        ```
        Laguna: 2 laps
        Cota: 1 laps
        ```
    ''', ['rs.proc-macros', 'rs.derive', 'rs.hashmap'], [
        walk('Declare `#[derive(Debug, PartialEq, Eq, Hash, PartialOrd, Ord, Clone, Copy)] enum Track { Laguna, Cota }`', 'Ord lets it be a BTreeMap key; order follows declaration.', '', '#[derive(Debug, PartialEq, Eq, Hash, PartialOrd, Ord, Clone, Copy)]\nenum Track {\n    Laguna,\n    Cota,\n}', '',
             [pattern('derive', r'#\[derive\([^)]*Hash[^)]*\)\]', 'Derive Hash among others.')]),
        walk('Count laps per track in a `BTreeMap<Track, u32>` and print', '', '', RMAIN('let laps = [Track::Laguna, Track::Cota, Track::Laguna];\nlet mut counts: BTreeMap<Track, u32> = BTreeMap::new();\nfor t in laps {\n    *counts.entry(t).or_insert(0) += 1;\n}\nfor (t, n) in &counts {\n    println!("{:?}: {} laps", t, n);\n}'), '',
             [out('derive', 'Laguna: 2 laps\nCota: 1 laps')]),
    ], start=rstart('std::collections::BTreeMap')),
    assignment('Ordered results', '''
        Declare `#[derive(Debug, PartialEq, Eq, PartialOrd, Ord)] struct Time(u32);`, sort `vec![Time(61), Time(57)]`, and print it with `{:?}`.
    ''', ['Prints `[Time(57), Time(61)]`'],
        rprog('#[derive(Debug, PartialEq, Eq, PartialOrd, Ord)]\nstruct Time(u32);', 'let mut v = vec![Time(61), Time(57)];\nv.sort();\nprintln!("{:?}", v);'), ['rs.proc-macros', 'rs.derive'],
        [out('Prints `[Time(57), Time(61)]`', '[Time(57), Time(61)]')], ['Ord comes from derive.']),
], [('Name three kinds of procedural macros.', 'Derive, attribute and function-like.')])
