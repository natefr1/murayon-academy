# Rust Module 2: fundamentals.
MOD[0] = 'rust-m02'

CONCEPTS.update({
    'rs.vars': 'let, mut, shadowing and basic types',
    'rs.control': 'if expressions and match',
    'rs.loops': 'loop, while, for and ranges',
    'rs.fns': 'functions and expressions',
})

lesson(1, 'Variables and types', 15, ['rs.vars'], [
    teach('Immutable by default', '''
        ```rust
        let hp = 255;          // immutable
        let mut laps = 0;      // mutable
        laps += 1;
        const MAX_RPM: u32 = 9000;
        ```

        Types: `i32`, `i64`, `u8`, `u32`, `usize` (indexes), `f64`, `bool`, `char`, `&str` (text slice), `String` (owned text). Mostly inferred. **Shadowing** reuses a name: `let secs = secs.trim();`.
    '''),
    rread('mut and shadowing', [
        line('let mut fuel = 60;', ''),
        line('fuel -= 8;', ''),
        line('let fuel = fuel as f64 / 2.0;', 'Shadowing: a new variable, even a new type. `as` converts.'),
        line('println!("{fuel}");', '', ('What prints?', ['`26`', '`26.0`'], 0, 'f64 26.0 prints as 26 with {}.')),
    ], output='26'),
    teach('No surprise conversions', '''
        Rust never converts numbers silently: `i32 + f64` won't compile. Convert with `as` (truncating) or `f64::from(x)`. Integer overflow panics in debug builds instead of wrapping silently.
    '''),
    rread('Integer division', [
        line('let total = 176;', ''),
        line('let laps = 3;', ''),
        line('println!("{} {:.2}", total / laps, total as f64 / laps as f64);', '', ('What prints?', ['`58 58.67`', '`58.67 58.67`'], 0, '')),
    ], output='58 58.67'),
    quiz(
        ('Are Rust variables mutable by default?', ['No', 'Yes'], 0, ''),
        ('Which type is used for indexes and lengths?', ['`usize`', '`i8`'], 0, ''),
    ),
    typealong('Car stats', '''
        ```
        RX-7 | 255 hp | 1260.5 kg | turbo: true
        ```
    ''', ['rs.vars', 'rs.main'], [
        walk('Declare `model: &str`, `hp: u32`, `kg: f64`, `turbo: bool` and print them', '', '',
             RMAIN('let model: &str = "RX-7";\nlet hp: u32 = 255;\nlet kg: f64 = 1260.5;\nlet turbo: bool = true;\nprintln!("{model} | {hp} hp | {kg} kg | turbo: {turbo}");'), '',
             [out('stats', 'RX-7 | 255 hp | 1260.5 kg | turbo: true')]),
    ]),
    assignment('Lap counter', '''
        Create `let mut laps = 0;`, add 1 three times, then print `Laps: 3`.
    ''', ['Prints `Laps: 3`', 'Uses mut'],
        rprog('', 'let mut laps = 0;\nlaps += 1;\nlaps += 1;\nlaps += 1;\nprintln!("Laps: {laps}");'), ['rs.vars'],
        [out('Prints `Laps: 3`', 'Laps: 3'), pattern('Uses mut', r'let\s+mut\s+laps', 'Declare with `let mut`.')], ['`+= 1`.']),
], [('What does `mut` do?', 'Allows a variable to be changed after it is set.')])

lesson(2, 'if and match', 15, ['rs.control'], [
    teach('if is an expression', '''
        ```rust
        let advice = if rpm >= 7000 { "shift" } else { "hold" };
        ```

        **match** compares against patterns and must cover every case:

        ```rust
        let grip = match tyre {
            "soft" => 3,
            "medium" => 2,
            _ => 1,            // anything else
        };
        ```

        Ranges and multiple values work too: `0..=29 => 1`, `1 | 2 => ...`.
    '''),
    rread('match with ranges', [
        line('let kmh = 75;', ''),
        line('let gear = match kmh { 0..=29 => 1, 30..=59 => 2, 60..=89 => 3, _ => 4 };', ''),
        line('println!("gear {gear}");', '', ('What prints?', ['`gear 3`', '`gear 4`'], 0, '')),
    ], output='gear 3'),
    teach('Guards', '''
        `match x { n if n < 0 => "negative", 0 => "zero", _ => "positive" }`: an `if` guard adds a condition to a pattern.
    '''),
    rread('if expression', [
        line('let temp = 12;', ''),
        line('let use_tyre = if temp >= 35 { "hard" } else if temp >= 10 { "medium" } else { "soft" };', ''),
        line('println!("Use: {use_tyre}");', '', ('What prints?', ['`Use: medium`', '`Use: soft`'], 0, '')),
    ], output='Use: medium'),
    quiz(
        ('What does `_` mean in match?', ['Any other value', 'Nothing'], 0, ''),
        ('Must match cover every possible value?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Flag actions', '''
        Input `yellow`, output:

        ```
        yellow: slow
        ```
    ''', ['rs.control', 'rs.input'], [
        walk('Read a flag and `match` it (green → race, yellow → slow, red → stop, else unknown)', '', '',
             RMAIN('let mut line = String::new();\nio::stdin().read_line(&mut line).unwrap();\nlet flag = line.trim();\nlet action = match flag {\n    "green" => "race",\n    "yellow" => "slow",\n    "red" => "stop",\n    _ => "unknown",\n};\nprintln!("{flag}: {action}");'), '',
             [out('flag', 'yellow: slow', stdin='yellow\n')]),
    ], start=rstart('std::io')),
    assignment('Speed check', '''
        Read a speed (`u32`) and print `ok` (≤ 65), `warning` (≤ 80) or `ticket` using `match` with ranges. Input `72` prints `warning`.
    ''', ['Prints `warning` for 72', 'Uses match'],
        rprog('', 'let mut line = String::new();\nio::stdin().read_line(&mut line).unwrap();\nlet speed: u32 = line.trim().parse().unwrap();\nlet verdict = match speed {\n    0..=65 => "ok",\n    66..=80 => "warning",\n    _ => "ticket",\n};\nprintln!("{verdict}");', ('std::io',)), ['rs.control', 'rs.input'],
        [out('Prints `warning` for 72', 'warning', stdin='72\n'), pattern('Uses match', r'match\s+speed', 'Use match.')], ['Ranges with `..=`.']),
], [('Why is `if` called an expression in Rust?', 'It produces a value you can assign.')])

lesson(3, 'Loops', 15, ['rs.loops'], [
    teach('Three loops', '''
        ```rust
        for lap in 1..=3 { ... }          // range, inclusive
        for t in &laps { ... }            // over a collection
        while fuel > 0 { fuel -= 3; }
        let x = loop { break 42; };       // loop can return a value
        ```

        `1..4` excludes 4; `1..=4` includes it. `.iter().enumerate()` gives index and value.
    '''),
    rread('Ranges', [
        line('let mut total = 0;', ''),
        line('for i in 1..=4 { total += i; }', ''),
        line('println!("{total}");', '', ('What prints?', ['`10`', '`6`'], 0, '')),
    ], output='10'),
    teach('Arrays and vectors', '''
        `let laps = [58, 61, 57];` is a fixed array; `vec![58, 61, 57]` a growable `Vec`. Out-of-bounds indexing **panics** (a clean crash with a message), never reads garbage.
    '''),
    rread('enumerate', [
        line('let laps = [58, 61, 57];', ''),
        line('for (i, t) in laps.iter().enumerate() { print!("{}:{} ", i + 1, t); }', '`print!` has no newline.'),
        line('println!();', '', ('What prints?', ['`1:58 2:61 3:57`', '`0:58 1:61 2:57`'], 0, '')),
    ], output='1:58 2:61 3:57'),
    quiz(
        ('`0..3` produces...', ['0, 1, 2', '0, 1, 2, 3'], 0, ''),
        ('Out-of-bounds index in Rust...', ['panics', 'reads garbage'], 0, ''),
    ),
    typealong('Best lap', '''
        Input `4 58 61 57 59`, output:

        ```
        Best: 57 (lap 3)
        ```
    ''', ['rs.loops', 'rs.input', 'rs.vars'], [
        walk('Read all numbers, skip the count, and find the smallest with its 1-based lap number', '', '',
             RMAIN('let mut line = String::new();\nio::stdin().read_line(&mut line).unwrap();\nlet nums: Vec<u32> = line.split_whitespace().map(|s| s.parse().unwrap()).collect();\nlet laps = &nums[1..];\nlet mut best = 0;\nfor (i, &t) in laps.iter().enumerate() {\n    if t < laps[best] {\n        best = i;\n    }\n}\nprintln!("Best: {} (lap {})", laps[best], best + 1);'), '`&nums[1..]` is a slice skipping the first number.',
             [out('best', 'Best: 57 (lap 3)', stdin='4 58 61 57 59\n')]),
    ], start=rstart('std::io')),
    assignment('Countdown', '''
        Use `for i in (1..=3).rev()` to print `3 2 1 GO` on one line (`print!` then `println!`).
    ''', ['Prints `3 2 1 GO`'],
        rprog('', 'for i in (1..=3).rev() {\n    print!("{i} ");\n}\nprintln!("GO");'), ['rs.loops'],
        [out('Prints `3 2 1 GO`', '3 2 1 GO')], ['`.rev()` reverses a range.']),
], [('`1..=5` vs `1..5`?', '`..=` includes the end; `..` excludes it.')])

lesson(4, 'Functions', 12, ['rs.fns'], [
    teach('fn and the last expression', '''
        ```rust
        fn fuel_for(laps: u32, per_lap: u32) -> u32 {
            laps * per_lap          // no semicolon: this is the return value
        }
        ```

        Parameter types are required; the return type follows `->`. The final expression without `;` is returned. `return` exists for early exits. Functions can be defined after `main`.
    '''),
    rread('Expression return', [
        line('println!("{} {}", kmh(100.0), is_fast(57));', '', ('What prints?', ['`160.9 true`', '`100 true`'], 0, '')),
    ], output='160.9 true', pre=[line('fn kmh(mph: f64) -> f64 { (mph * 1.609 * 10.0).round() / 10.0 }', ''), line('fn is_fast(secs: u32) -> bool { secs < 58 }', '')]),
    teach('Statements vs expressions', '''
        Adding `;` turns an expression into a statement returning `()` (unit, "nothing"). A common error: "expected `u32`, found `()`" means you added a semicolon to the last line.
    '''),
    rread('Blocks are expressions', [
        line('let total = { let laps = 3; laps * 58 };', 'A block evaluates to its last expression.'),
        line('println!("{total}");', '', ('What prints?', ['`174`', '`()`'], 0, '')),
    ], output='174'),
    quiz(
        ('How does a function return its last value?', ['The final expression without `;`', 'It must use return'], 0, ''),
        ('What is `()`?', ['The unit type: no value', 'An empty tuple of numbers'], 0, ''),
    ),
    typealong('Fuel functions', '''
        ```
        Fuel: 30 L
        Pit needed: true
        ```
    ''', ['rs.fns', 'rs.main'], [
        walk('Write `fn fuel_for(laps: u32, per_lap: u32) -> u32`', '', '', 'fn fuel_for(laps: u32, per_lap: u32) -> u32 {\n    laps * per_lap\n}', '',
             [pattern('fuel', r'fn\s+fuel_for\s*\(\s*laps\s*:\s*u32\s*,\s*per_lap\s*:\s*u32\s*\)\s*->\s*u32', 'Match the signature.')]),
        walk('Write `fn needs_pit(fuel: u32, tank: u32) -> bool`', '', '', 'fn needs_pit(fuel: u32, tank: u32) -> bool {\n    fuel > tank\n}', '',
             [pattern('pit', r'fn\s+needs_pit', 'Write needs_pit.')]),
        walk('In main, compute for 10 laps × 3 L and a 25 L tank', '', '', RMAIN('let fuel = fuel_for(10, 3);\nprintln!("Fuel: {fuel} L");\nprintln!("Pit needed: {}", needs_pit(fuel, 25));'), '',
             [out('fuel', 'Fuel: 30 L\nPit needed: true')]),
    ]),
    assignment('Area', '''
        Write `fn area(w: f64, h: f64) -> f64` and print `area(2.5, 4.0)`.
    ''', ['Prints `10`'],
        rprog('fn area(w: f64, h: f64) -> f64 {\n    w * h\n}', 'println!("{}", area(2.5, 4.0));'), ['rs.fns'],
        [out('Prints `10`', '10')], ['No semicolon on the last line.']),
], [('What happens if you put `;` after the last expression?', 'The function returns `()` instead of the value.')])
