# Rust Module 5: lifetimes.
MOD[0] = 'rs-m05'

CONCEPTS.update({
    'rs.lifetimes': 'lifetime annotations',
    'rs.struct-refs': 'structs holding references',
    'rs.static': "'static and owning vs borrowing designs",
})

lesson(1, 'Lifetime annotations', 15, ['rs.lifetimes'], [
    teach('How long does a borrow live?', '''
        When a function returns a reference, the compiler must know which input it came from:

        ```rust
        fn longer<'a>(a: &'a str, b: &'a str) -> &'a str {
            if a.len() >= b.len() { a } else { b }
        }
        ```

        `'a` is a **lifetime parameter**: "the result lives as long as both inputs". It doesn't change how long anything lives; it describes the relationship so the compiler can reject dangling references.
    '''),
    rread('Returning a borrow', [
        line('let a = String::from("Jonathan");', ''),
        line('let b = String::from("Ava");', ''),
        line('println!("{}", longer(&a, &b));', '', ('What prints?', ['`Jonathan`', '`Ava`'], 0, '')),
    ], output='Jonathan', pre=[line("fn longer<'a>(a: &'a str, b: &'a str) -> &'a str { if a.len() >= b.len() { a } else { b } }", '')]),
    teach('Elision', '''
        Most of the time you write no lifetimes: with one reference input, the output borrows from it (`fn first_word(s: &str) -> &str`). With `&self` methods, the output borrows from `self`. Annotations are needed only when it's ambiguous.
    '''),
    rread('Elided', [
        line('println!("{}", first_word("Mazda RX-7"));', '', ('What prints?', ['`Mazda`', '`RX-7`'], 0, '')),
    ], output='Mazda', pre=[line('fn first_word(s: &str) -> &str { s.split(\' \').next().unwrap_or("") }', 'One input reference: no annotation needed.')]),
    quiz(
        ('Do lifetime annotations change how long values live?', ['No, they describe relationships', 'Yes'], 0, ''),
        ('When are annotations needed?', ['When the compiler can\'t tell which input a returned reference comes from', 'Always'], 0, ''),
    ),
    typealong('Fastest driver name', '''
        ```
        fastest: Sam
        ```
    ''', ['rs.lifetimes', 'rs.slices'], [
        walk("Write `fn fastest<'a>(names: &[&'a str], times: &[u32]) -> &'a str`", 'The returned name borrows from the names, not the times.', '',
             "fn fastest<'a>(names: &[&'a str], times: &[u32]) -> &'a str {\n    let mut best = 0;\n    for i in 1..times.len() {\n        if times[i] < times[best] {\n            best = i;\n        }\n    }\n    names[best]\n}", '',
             [pattern('lt', r"fn\s+fastest\s*<\s*'a\s*>", "Declare <'a>.")]),
        walk('Call it and print', '', '', RMAIN('let names = ["Ava", "Sam", "Lee"];\nlet times = [58, 57, 60];\nprintln!("fastest: {}", fastest(&names, &times));'), '',
             [out('fast', 'fastest: Sam')]),
    ]),
    assignment('Pick by flag', '''
        Write `fn pick<'a>(a: &'a str, b: &'a str, first: bool) -> &'a str` and print `pick("soft", "hard", false)`.
    ''', ['Prints `hard`'],
        rprog("fn pick<'a>(a: &'a str, b: &'a str, first: bool) -> &'a str {\n    if first { a } else { b }\n}", 'println!("{}", pick("soft", "hard", false));'), ['rs.lifetimes'],
        [out('Prints `hard`', 'hard')], ["Both inputs share 'a."]),
], [('What does `\'a` describe?', 'How long a returned reference is valid relative to its inputs.')])

lesson(2, 'Structs with references', 12, ['rs.struct-refs'], [
    teach('Borrowing inside structs', '''
        A struct can hold references if it declares a lifetime:

        ```rust
        struct Parser<'a> {
            input: &'a str,
            pos: usize,
        }
        ```

        The struct can't outlive the text it borrows. Great for zero-copy parsers; for long-lived data, prefer owned fields (`String`, `Vec`).
    '''),
    rread('A borrowing struct', [
        line('let text = String::from("Ava,58");', ''),
        line('let row = Row { line: &text };', ''),
        line('println!("{}", row.driver());', '', ('What prints?', ['`Ava`', '`58`'], 0, '')),
    ], output='Ava', pre=[line("struct Row<'a> { line: &'a str }", ''), line("impl<'a> Row<'a> { fn driver(&self) -> &'a str { self.line.split(',').next().unwrap() } }", '')]),
    teach('impl blocks', '''
        `impl Name { ... }` adds methods; `&self` borrows the struct. With lifetimes: `impl<'a> Row<'a>`. You'll use `impl` constantly from Module 6.
    '''),
    rread('Zero-copy split', [
        line('let csv = "Sam,57";', ''),
        line('let (d, t) = csv.split_once(\',\').unwrap();', 'Both parts borrow from csv: no allocation.'),
        line('println!("{d} {t}");', '', ('What prints?', ['`Sam 57`', '`Sam,57`'], 0, '')),
    ], output='Sam 57'),
    quiz(
        ("Why does `struct Parser<'a>` need a lifetime?", ['It holds a reference', 'It is generic over types'], 0, ''),
        ('When prefer owned fields?', ['For long-lived data', 'Never'], 0, ''),
    ),
    typealong('CSV row view', '''
        ```
        Ava ran 58
        ```
    ''', ['rs.struct-refs', 'rs.lifetimes', 'rs.string'], [
        walk("Write `struct Row<'a> { driver: &'a str, secs: &'a str }` and `fn parse(line: &str) -> Row`", '', '',
             "struct Row<'a> {\n    driver: &'a str,\n    secs: &'a str,\n}\n\nfn parse(line: &str) -> Row {\n    let (driver, secs) = line.split_once(',').unwrap();\n    Row { driver, secs }\n}", '',
             [pattern('row', r"struct\s+Row\s*<\s*'a\s*>", "Declare Row<'a>.")]),
        walk('Parse `"Ava,58"` and print the sentence', '', '', RMAIN('let line = String::from("Ava,58");\nlet r = parse(&line);\nprintln!("{} ran {}", r.driver, r.secs);'), '',
             [out('row', 'Ava ran 58')]),
    ]),
    assignment('Key/value view', '''
        Write `struct Pair<'a> { key: &'a str, value: &'a str }` and parse `"boost=1.2"` with `split_once('=')`. Print `boost -> 1.2`.
    ''', ['Prints `boost -> 1.2`'],
        rprog("struct Pair<'a> {\n    key: &'a str,\n    value: &'a str,\n}", 'let text = "boost=1.2";\nlet (key, value) = text.split_once(\'=\').unwrap();\nlet p = Pair { key, value };\nprintln!("{} -> {}", p.key, p.value);'), ['rs.struct-refs'],
        [out('Prints `boost -> 1.2`', 'boost -> 1.2')], ['Field init shorthand: `Pair { key, value }`.']),
], [('What constraint does a struct with references have?', 'It cannot outlive the data it borrows.')])

lesson(3, "'static and design choices", 12, ['rs.static'], [
    teach("'static", '''
        `'static` means "valid for the whole program": string literals (`&'static str`) and owned data you can move anywhere. Thread spawning needs `'static` data, so you move owned values into threads (Module 13).

        Design rule of thumb:

        - Short-lived processing (parsing, searching): borrow.
        - Data stored in structs, sent across threads or returned from APIs: own it.
    '''),
    rread('A static string', [
        line("let s: &'static str = TRACK;", ''),
        line('println!("{s}");', '', ('What prints?', ['`Circuit of the Americas`', 'A compile error'], 0, '')),
    ], output='Circuit of the Americas', pre=[line("const TRACK: &'static str = \"Circuit of the Americas\";", 'Literals live for the whole program.')]),
    teach('to_owned when needed', '''
        When a borrowed value needs to outlive its source, convert: `name.to_string()`, `slice.to_vec()`. The compiler error "borrowed value does not live long enough" usually means: own it.
    '''),
    rread('Owning a copy', [
        line('let owned: String;', ''),
        line('{ let temp = String::from("RX-7 FC"); owned = temp[0..4].to_string(); }', 'temp is dropped here; owned has its own copy.'),
        line('println!("{owned}");', '', ('What prints?', ['`RX-7`', 'A compile error'], 0, '')),
    ], output='RX-7'),
    quiz(
        ("What does `'static` mean?", ['Valid for the whole program', 'Stored in a static variable only'], 0, ''),
        ('"Borrowed value does not live long enough" usually means...', ['own the data instead', 'add more &'], 0, ''),
    ),
    typealong('Owned records', '''
        ```
        stored 2 drivers: Ava, Sam
        ```
    ''', ['rs.static', 'rs.ownership', 'rs.string'], [
        walk('Write `fn names_from(csv: &str) -> Vec<String>` returning owned names (first field of each line)', 'Owned Strings survive after csv is gone.', '',
             "fn names_from(csv: &str) -> Vec<String> {\n    csv.lines().map(|l| l.split(',').next().unwrap().to_string()).collect()\n}", '',
             [pattern('owned', r'->\s*Vec\s*<\s*String\s*>', 'Return Vec<String>.')]),
        walk('Build names inside a block from a temporary String, then print them after the block', '', '', RMAIN('let stored;\n{\n    let data = String::from("Ava,58\\nSam,57");\n    stored = names_from(&data);\n}\nprintln!("stored {} drivers: {}", stored.len(), stored.join(", "));'), '',
             [out('owned', 'stored 2 drivers: Ava, Sam')]),
    ]),
    assignment('Static label', '''
        Write `fn label(code: u8) -> &'static str` returning `"green"`, `"yellow"` or `"red"` for 0, 1, 2 (else `"unknown"`). Print `label(1)`.
    ''', ['Prints `yellow`'],
        rprog("fn label(code: u8) -> &'static str {\n    match code {\n        0 => \"green\",\n        1 => \"yellow\",\n        2 => \"red\",\n        _ => \"unknown\",\n    }\n}", 'println!("{}", label(1));'), ['rs.static', 'rs.control'],
        [out('Prints `yellow`', 'yellow')], ['Literals are \'static.']),
], [('When should a struct own its data?', 'When the data must be stored, returned or sent across threads.')])
