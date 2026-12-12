# Rust Module 3: ownership.
MOD[0] = 'rust-m03'

CONCEPTS.update({
    'rs.ownership': 'ownership and moves',
    'rs.clone-copy': 'Clone and Copy',
    'rs.string': 'String vs &str',
})

lesson(1, 'Ownership', 15, ['rs.ownership'], [
    teach('Every value has one owner', '''
        Rust's core rule:

        1. Each value has exactly **one owner** (a variable).
        2. When the owner goes out of scope, the value is **dropped** (freed).
        3. Assigning or passing a heap value **moves** ownership; the old variable can't be used.

        ```rust
        let a = String::from("RX-7");
        let b = a;              // moved
        // println!("{a}");     // error: value used after move
        ```

        No garbage collector, no manual free, no double free.
    '''),
    rread('A move', [
        line('let a = String::from("RX-7");', ''),
        line('let b = a;', 'Ownership moves to b.'),
        line('println!("{b}");', 'Using a here would not compile.', ('What prints?', ['`RX-7`', 'A compile error'], 0, '')),
    ], output='RX-7'),
    teach('Moving into functions', '''
        Passing a `String` to a function moves it in; the function owns it and drops it at its end. To give it back, return it, or (better) **borrow** it (next module).
    '''),
    rread('Taking ownership', [
        line('let name = String::from("Ava");', ''),
        line('let n = consume(name);', 'name is moved in; consume returns a length.'),
        line('println!("{n}");', '', ('What prints?', ['`3`', '`Ava`'], 0, '')),
    ], output='3', pre=[line('fn consume(s: String) -> usize { s.len() }', 's is dropped when consume returns.')]),
    quiz(
        ('How many owners can a value have?', ['One', 'Any number'], 0, ''),
        ('After `let b = a;` (a is a String), can you use a?', ['No: it was moved', 'Yes'], 0, ''),
        ('When is a value freed?', ['When its owner goes out of scope', 'When the GC runs'], 0, ''),
    ),
    typealong('Ownership hand-off', '''
        ```
        built RX-7
        garage has 1 car: RX-7
        ```
    ''', ['rs.ownership', 'rs.fns'], [
        walk('Write `fn build(model: &str) -> String` that prints `built …` and returns an owned String', '', '', 'fn build(model: &str) -> String {\n    println!("built {model}");\n    String::from(model)\n}', '',
             [pattern('build', r'fn\s+build\s*\([^)]*\)\s*->\s*String', 'Return a String.')]),
        walk('In main, move the car into a `Vec<String>` and print it', '', '', RMAIN('let car = build("RX-7");\nlet mut garage: Vec<String> = Vec::new();\ngarage.push(car);\nprintln!("garage has {} car: {}", garage.len(), garage[0]);'), '`push(car)` moves car into the vector.',
             [out('own', 'built RX-7\ngarage has 1 car: RX-7')]),
    ]),
    assignment('Give it back', '''
        Write `fn shout(s: String) -> String` returning `s.to_uppercase()`. In main, move `String::from("drift")` in and print the returned value.
    ''', ['Prints `DRIFT`'],
        rprog('fn shout(s: String) -> String {\n    s.to_uppercase()\n}', 'let word = String::from("drift");\nlet loud = shout(word);\nprintln!("{loud}");'), ['rs.ownership', 'rs.fns'],
        [out('Prints `DRIFT`', 'DRIFT')], ['Return the new String.']),
], [('What are Rust\'s three ownership rules?', 'One owner; dropped when the owner leaves scope; assignment moves ownership.')])

lesson(2, 'Clone and Copy', 12, ['rs.clone-copy'], [
    teach('Explicit copies', '''
        To keep using the original, make an explicit deep copy with `.clone()`:

        ```rust
        let a = String::from("RX-7");
        let b = a.clone();      // both valid, two heap buffers
        ```

        Simple stack types (`i32`, `f64`, `bool`, `char`, and tuples of them) are **Copy**: assignment copies them and the original stays usable.
    '''),
    rread('Copy types', [
        line('let x = 255;', ''),
        line('let y = x;', 'i32 is Copy: x is still valid.'),
        line('println!("{x} {y}");', '', ('What prints?', ['`255 255`', 'A compile error'], 0, '')),
    ], output='255 255'),
    teach('Clone is visible on purpose', '''
        Cloning a big vector is expensive, so Rust makes you write `.clone()`: the cost is visible in code review. Prefer borrowing; clone when you genuinely need a second owner.
    '''),
    rread('clone', [
        line('let laps = vec![58, 61, 57];', ''),
        line('let backup = laps.clone();', ''),
        line('println!("{} {}", laps.len(), backup.len());', '', ('What prints?', ['`3 3`', '`0 3`'], 0, '')),
    ], output='3 3'),
    quiz(
        ('Which type is Copy?', ['`i32`', '`String`'], 0, ''),
        ('Why must clone be written explicitly?', ['It can be expensive, so it should be visible', 'Syntax'], 0, ''),
    ),
    typealong('Keep a backup', '''
        ```
        setup: [32, 30, 1.2]
        backup: [32, 30, 1.2]
        tuned: [34, 30, 1.2]
        ```
    ''', ['rs.clone-copy', 'rs.ownership'], [
        walk('In main, make a `Vec<f64>` setup, clone it as `backup`, change the original\'s first value to 34, print all (use `{:?}`)', '`{:?}` is debug formatting for collections.', '',
             RMAIN('let mut setup = vec![32.0, 30.0, 1.2];\nlet backup = setup.clone();\nprintln!("setup: {:?}", setup);\nprintln!("backup: {:?}", backup);\nsetup[0] = 34.0;\nprintln!("tuned: {:?}", setup);'), '',
             [out('clone', 'setup: [32.0, 30.0, 1.2]\nbackup: [32.0, 30.0, 1.2]\ntuned: [34.0, 30.0, 1.2]')]),
    ]),
    assignment('Two owners', '''
        Create `let a = String::from("S13");`, `let b = a.clone();`, push `"!"` onto `b` with `push_str`, then print `a b` → `S13 S13!`.
    ''', ['Prints `S13 S13!`', 'Uses clone'],
        rprog('', 'let a = String::from("S13");\nlet mut b = a.clone();\nb.push_str("!");\nprintln!("{a} {b}");'), ['rs.clone-copy'],
        [out('Prints `S13 S13!`', 'S13 S13!'), pattern('Uses clone', r'\.clone\(\)', 'Use .clone().')], ['b needs `mut`.']),
], [('Clone vs Copy?', 'Copy is an implicit cheap bit-copy for simple types; clone is an explicit, possibly deep copy.')])

lesson(3, 'String and &str', 15, ['rs.string'], [
    teach('Owned vs borrowed text', '''
        - `String`: owned, growable, on the heap. `String::from("x")`, `format!(...)`, `.to_string()`.
        - `&str`: a borrowed **view** of text (string literals are `&'static str`).

        Take `&str` in function parameters (works with both); return `String` when you build new text.

        ```rust
        fn greet(name: &str) -> String { format!("Hi, {name}") }
        greet("Ava"); greet(&owned_string);
        ```
    '''),
    rread('format! and &str', [
        line('let owned = String::from("Nathan");', ''),
        line('println!("{} | {}", greet("Ava"), greet(&owned));', '`&owned` borrows the String as &str.', ('What prints?', ['`Hi, Ava | Hi, Nathan`', 'A compile error'], 0, '')),
    ], output='Hi, Ava | Hi, Nathan', pre=[line('fn greet(name: &str) -> String { format!("Hi, {name}") }', '`format!` builds a String.')]),
    teach('UTF-8', '''
        Strings are UTF-8, so `s[0]` isn't allowed (a character may be several bytes). Use `s.chars()`, `s.len()` (bytes), `s.chars().count()` (characters), `&s[0..4]` for byte ranges on ASCII text.
    '''),
    rread('chars', [
        line('let s = "RX-7 ロータリー";', ''),
        line('println!("{} bytes, {} chars", s.len(), s.chars().count());', '', ('What prints?', ['`23 bytes, 11 chars`', '`11 bytes, 11 chars`'], 0, 'Each Japanese character is 3 bytes.')),
    ], output='23 bytes, 11 chars'),
    quiz(
        ('Best parameter type for read-only text?', ['`&str`', '`String`'], 0, ''),
        ('Why is `s[0]` not allowed on strings?', ['UTF-8 characters can be several bytes', 'Strings are immutable'], 0, ''),
    ),
    typealong('Plate formatter', '''
        ```
        RX7-FC (6 chars)
        ```
    ''', ['rs.string', 'rs.fns'], [
        walk('Write `fn plate(a: &str, b: &str) -> String` joining with `-` and uppercasing', '', '', 'fn plate(a: &str, b: &str) -> String {\n    format!("{a}-{b}").to_uppercase()\n}', '',
             [pattern('plate', r'fn\s+plate\s*\(\s*a\s*:\s*&str\s*,\s*b\s*:\s*&str\s*\)\s*->\s*String', 'Take &str, return String.')]),
        walk('Print the plate and its character count', '', '', RMAIN('let p = plate("rx7", "fc");\nprintln!("{p} ({} chars)", p.chars().count());'), '',
             [out('plate', 'RX7-FC (6 chars)')]),
    ]),
    assignment('Count digits', '''
        Write `fn digits(s: &str) -> usize` counting characters where `c.is_ascii_digit()`. Print `digits("S13Silvia180")`.
    ''', ['Prints `5`'],
        rprog('fn digits(s: &str) -> usize {\n    s.chars().filter(|c| c.is_ascii_digit()).count()\n}', 'println!("{}", digits("S13Silvia180"));'), ['rs.string', 'rs.fns'],
        [out('Prints `5`', '5')], ['`chars().filter(...).count()`.']),
], [('String vs &str?', 'String owns heap text; &str borrows a view of text.')])
