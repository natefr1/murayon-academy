# Rust Module 1: Rust tooling.
MOD[0] = 'rust-m01'

CONCEPTS.update({
    'rs.main': 'fn main and println!',
    'rs.cargo': 'cargo, rustc and compiler errors',
    'rs.input': 'reading input from stdin',
})

lesson(1, 'Your first program', 15, ['rs.main'], [
    teach('Safe and fast', '''
        Rust compiles to native code like C++, but its compiler **proves** memory safety: no dangling pointers, no data races, no null. That's why it's used for browsers, game engines, trading systems and the Linux kernel.

        ```rust
        fn main() {
            println!("Hello, MURAYON");
        }
        ```

        `println!` is a **macro** (note the `!`). `{}` inside the string is replaced by values: `println!("{} hp", 255);`.
    '''),
    rread('Hello', [
        line('println!("Hello, MURAYON");', ''),
        line('println!("RX-7: {} hp", 255);', '`{}` is a placeholder.', ('What does the second line show?', ['`RX-7: 255 hp`', '`RX-7: {} hp`'], 0, '')),
    ], output='Hello, MURAYON\nRX-7: 255 hp'),
    teach('Named and formatted', '''
        ```rust
        let hp = 255;
        println!("{hp} hp");          // inline variable
        println!("{:.2}", 58.333);    // 2 decimals
        println!("{:>5}|", 42);       // right-align in 5 chars
        ```
    '''),
    rread('Formatting', [
        line('let secs = 175.0 / 3.0;', ''),
        line('let laps = 3;', ''),
        line('println!("{laps} laps, avg {:.2}s", secs);', '', ('What prints?', ['`3 laps, avg 58.33s`', '`3 laps, avg 58.333333s`'], 0, '')),
    ], output='3 laps, avg 58.33s'),
    quiz(
        ('Why does println have a `!`?', ['It is a macro', 'It is unsafe'], 0, ''),
        ('`{:.2}` formats a number with...', ['2 decimal places', '2 characters'], 0, ''),
    ),
    typealong('Garage sign', '''
        ```
        MURAYON Garage
        Bays: 4
        ```
    ''', ['rs.main'], [
        walk('Write `main` printing the sign, using `{}` for the 4', '', '', RMAIN('println!("MURAYON Garage");\nprintln!("Bays: {}", 4);'), '',
             [out('sign', 'MURAYON Garage\nBays: 4')]),
    ]),
    assignment('Car card', '''
        Print:

        ```
        Model: RX-7
        Power: 255 hp
        ```

        Put 255 in a variable and use `{}`.
    ''', ['Prints both lines exactly', 'Uses a placeholder'],
        rprog('', 'let hp = 255;\nprintln!("Model: RX-7");\nprintln!("Power: {} hp", hp);'), ['rs.main'],
        [out('Prints both lines exactly', 'Model: RX-7\nPower: 255 hp'), pattern('Uses a placeholder', r'\{\w*\}', 'Use `{}` in the string.')], ['`let hp = 255;`']),
], [('What does `{}` do in println!?', 'It is replaced by the next argument\'s value.')])

lesson(2, 'Cargo and the compiler', 15, ['rs.cargo'], [
    teach('Cargo runs everything', '''
        **Cargo** is Rust's build tool and package manager:

        ```text
        cargo new spintech     # create a project (Cargo.toml + src/main.rs)
        cargo run              # build and run
        cargo build --release  # optimised build
        cargo test             # run tests
        cargo add serde        # add a dependency (crate)
        ```

        Under the hood it calls `rustc`. Libraries are **crates** from crates.io.
    '''),
    read('Cargo.toml', [
        line('[package]', ''),
        line('name = "spintech"', ''),
        line('version = "0.1.0"', ''),
        line('edition = "2021"', 'The language edition.'),
        line('[dependencies]', ''),
        line('serde = { version = "1", features = ["derive"] }', 'A dependency from crates.io.'),
    ], intro='Read along.'),
    teach('The compiler is your mentor', '''
        Rust's error messages explain the problem, point at the exact code and often suggest the fix (`help: consider borrowing here: &name`). Read them fully. Fighting the compiler early saves debugging crashes later. `cargo clippy` adds extra lint advice; `cargo fmt` formats code.
    '''),
    rread('Types are checked', [
        line('let laps: i32 = 12;', '`i32` is a 32-bit integer.'),
        line('let total: i32 = laps * 58;', ''),
        line('println!("{total}");', 'Writing `laps * 58.0` would be a compile error: no mixing ints and floats.', ('What prints?', ['`696`', '`696.0`'], 0, '')),
    ], output='696'),
    quiz(
        ('Command to build and run a project?', ['`cargo run`', '`cargo go`'], 0, ''),
        ('What is a crate?', ['A Rust package/library', 'A compiler'], 0, ''),
        ('`cargo clippy` gives...', ['extra lint advice', 'a release build'], 0, ''),
    ),
    typealong('Build info', '''
        ```
        Built with Rust
        Edition: 2021
        ```
    ''', ['rs.cargo', 'rs.main'], [
        walk('Store the edition in `let edition: u32 = 2021;` and print both lines', '`u32` is an unsigned 32-bit integer.', '', RMAIN('let edition: u32 = 2021;\nprintln!("Built with Rust");\nprintln!("Edition: {edition}");'), '',
             [out('info', 'Built with Rust\nEdition: 2021')]),
    ]),
    assignment('Typed total', '''
        Declare `let laps: i32 = 3;` and `let per_lap: i32 = 58;` and print `Total: 174`.
    ''', ['Prints `Total: 174`'],
        rprog('', 'let laps: i32 = 3;\nlet per_lap: i32 = 58;\nprintln!("Total: {}", laps * per_lap);'), ['rs.cargo'],
        [out('Prints `Total: 174`', 'Total: 174')], ['Rust names use snake_case.']),
], [('What does Cargo do?', 'Creates projects, builds, runs, tests and manages dependencies.')])

lesson(3, 'Reading input', 12, ['rs.input'], [
    teach('stdin', '''
        ```rust
        use std::io;
        let mut line = String::new();
        io::stdin().read_line(&mut line).expect("read failed");
        let laps: i32 = line.trim().parse().expect("not a number");
        ```

        `trim()` removes the newline. `parse()` converts text, and returns a `Result` (Module 7); `.expect("...")` stops the program with that message if it fails.
    '''),
    rread('Read a number', [
        line('let mut line = String::new();', '`mut`: this variable can change.'),
        line('io::stdin().read_line(&mut line).expect("read failed");', ''),
        line('let laps: i32 = line.trim().parse().expect("not a number");', ''),
        line('println!("{} laps total", laps * 2);', '', ('Input `6`: what prints?', ['`12 laps total`', '`6 laps total`'], 0, '')),
    ], output='12 laps total', uses=('std::io',), stdin='6\n'),
    teach('Several values on a line', '''
        Split on whitespace and parse each:

        ```rust
        let nums: Vec<i32> = line.split_whitespace().map(|s| s.parse().unwrap()).collect();
        ```
    '''),
    rread('Two values', [
        line('let mut line = String::new();', ''),
        line('io::stdin().read_line(&mut line).unwrap();', ''),
        line('let mut parts = line.split_whitespace();', ''),
        line('let name = parts.next().unwrap();', ''),
        line('let secs: f64 = parts.next().unwrap().parse().unwrap();', ''),
        line('println!("{name}: {secs}s");', '', ('Input `Ava 58.4`: what prints?', ['`Ava: 58.4s`', '`Ava 58.4`'], 0, '')),
    ], output='Ava: 58.4s', uses=('std::io',), stdin='Ava 58.4\n'),
    quiz(
        ('Why `trim()` before parse?', ['To remove the newline', 'To lowercase'], 0, ''),
        ('What does `.expect("msg")` do on failure?', ['Stops the program with msg', 'Returns 0'], 0, ''),
    ),
    typealong('Fuel estimate', '''
        Input `10 3`, output:

        ```
        Fuel needed: 30 L
        ```
    ''', ['rs.input', 'rs.main'], [
        walk('Read a line, split it, parse two `i32`s and print their product', '', '',
             RMAIN('let mut line = String::new();\nio::stdin().read_line(&mut line).expect("read failed");\nlet nums: Vec<i32> = line.split_whitespace().map(|s| s.parse().unwrap()).collect();\nprintln!("Fuel needed: {} L", nums[0] * nums[1]);'), '',
             [out('fuel', 'Fuel needed: 30 L', stdin='10 3\n')]),
    ], start=rstart('std::io')),
    assignment('Greeting', '''
        Read `NAME AGE` and print `Hi NAME, next year you'll be AGE+1`. Input `Nathan 19` prints `Hi Nathan, next year you'll be 20`.
    ''', ["Prints `Hi Nathan, next year you'll be 20`"],
        rprog('', 'let mut line = String::new();\nio::stdin().read_line(&mut line).unwrap();\nlet mut parts = line.split_whitespace();\nlet name = parts.next().unwrap();\nlet age: u32 = parts.next().unwrap().parse().unwrap();\nprintln!("Hi {name}, next year you\'ll be {}", age + 1);', ('std::io',)), ['rs.input'],
        [out("Prints `Hi Nathan, next year you'll be 20`", "Hi Nathan, next year you'll be 20", stdin='Nathan 19\n')], ['`split_whitespace()` then `next()` twice.']),
], [('How do you turn text into a number?', '`text.trim().parse()` with a type annotation.')])
