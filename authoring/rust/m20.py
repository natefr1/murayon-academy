# Rust Module 20: reliability.
MOD[0] = 'rs-m20'

CONCEPTS.update({
    'rs.panic-policy': 'panics vs errors',
    'rs.invariants': 'types that make invalid states unrepresentable',
    'rs.property-tests': 'property tests and fuzzing',
})

lesson(1, 'Panics vs errors', 12, ['rs.panic-policy'], [
    teach('Two kinds of failure', '''
        - **Recoverable** (bad input, missing file, network down): return `Result` and let the caller decide.
        - **Bugs** (broken invariants, impossible states): `panic!`, `unreachable!`, `assert!`. A panic unwinds the thread and usually ends the program with a message.

        Libraries should almost never panic on user input. `unwrap()` is fine in tests and prototypes; in production prefer `?`, `expect("why this can't fail")` or real handling.
    '''),
    rread('catch_unwind (rarely needed)', [
        line('let r = panic::catch_unwind(|| { let v: Vec<u32> = vec![]; v[0] });', 'Indexing an empty Vec panics.'),
        line('println!("{}", if r.is_err() { "caught panic" } else { "ok" });', '', ('What is the last line?', ['`caught panic`', '`ok`'], 0, '')),
    ], output='caught panic', uses=('std::panic',)),
    teach('expect messages', '''
        `.expect("config validated at startup")` documents **why** a failure is impossible; if it ever happens, the message points straight at the broken assumption.
    '''),
    rread('Result for input', [
        line('for s in ["58", "x"] { match parse(s) { Ok(v) => println!("{v}"), Err(e) => println!("rejected: {e}") } }', ''),
    ], output='58\nrejected: invalid digit found in string', pre=[line('fn parse(s: &str) -> Result<u32, std::num::ParseIntError> { s.parse() }', 'Bad input is expected: return Result.')]),
    quiz(
        ('Bad user input should cause...', ['an Err returned to the caller', 'a panic'], 0, ''),
        ('When is panic appropriate?', ['For bugs and broken invariants', 'For a missing file'], 0, ''),
    ),
    typealong('Validated config', '''
        ```
        ok: rotors 2
        error: rotors must be 1-4, got 7
        ```
    ''', ['rs.panic-policy', 'rs.result'], [
        walk('Write `fn rotors(s: &str) -> Result<u8, String>` validating the range 1-4', '', '', 'fn rotors(s: &str) -> Result<u8, String> {\n    let n: u8 = s.parse().map_err(|_| format!("not a number: {s}"))?;\n    if !(1..=4).contains(&n) {\n        return Err(format!("rotors must be 1-4, got {n}"));\n    }\n    Ok(n)\n}', '',
             [pattern('res', r'->\s*Result\s*<\s*u8\s*,\s*String\s*>', 'Return Result<u8, String>.')]),
        walk('Check "2" and "7"', '', '', RMAIN('for s in ["2", "7"] {\n    match rotors(s) {\n        Ok(n) => println!("ok: rotors {n}"),\n        Err(e) => println!("error: {e}"),\n    }\n}'), '',
             [out('cfg', 'ok: rotors 2\nerror: rotors must be 1-4, got 7')]),
    ]),
    assignment('Percent', '''
        Write `fn percent(part: u32, whole: u32) -> Result<u32, String>` returning `Err("whole must be > 0")` for 0. Print `{:?}` for (45, 60) and (1, 0).
    ''', ['Prints `Ok(75)` then `Err("whole must be > 0")`'],
        rprog('fn percent(part: u32, whole: u32) -> Result<u32, String> {\n    if whole == 0 {\n        return Err("whole must be > 0".to_string());\n    }\n    Ok(part * 100 / whole)\n}', 'println!("{:?}", percent(45, 60));\nprintln!("{:?}", percent(1, 0));'), ['rs.panic-policy'],
        [out('Prints `Ok(75)` then `Err("whole must be > 0")`', 'Ok(75)\nErr("whole must be > 0")')], ['Never divide by zero.']),
], [('Result or panic for invalid user input?', 'Result.')])

lesson(2, 'Making invalid states unrepresentable', 15, ['rs.invariants'], [
    teach('Let types carry the rules', '''
        Instead of checking "is this email valid?" everywhere, create a type that can only hold valid emails:

        ```rust
        pub struct Email(String);            // field private
        impl Email {
            pub fn parse(s: &str) -> Result<Email, String> {
                if s.contains('@') { Ok(Email(s.into())) } else { Err("invalid email".into()) }
            }
        }
        ```

        Functions that take `Email` never re-validate. Same for `NonZeroU32`, enums for states, and newtypes for units.
    '''),
    rread('Parse, don\'t validate', [
        line('println!("{:?} {:?}", Email::parse("n@x.com").map(|e| e.0), Email::parse("nope").map(|e| e.0));', '', ('What prints?', ['`Ok("n@x.com") Err("invalid email")`', 'Both Ok'], 0, '')),
    ], output='Ok("n@x.com") Err("invalid email")', pre=[line('struct Email(String);', ''), line("impl Email { fn parse(s: &str) -> Result<Email, String> { if s.contains('@') { Ok(Email(s.into())) } else { Err(\"invalid email\".into()) } } }", '')]),
    teach('State machines in types', '''
        Encode states as types: `Order<Draft>` has `submit()` returning `Order<Submitted>`; there's no `ship()` on drafts, so shipping a draft won't compile. This is the **typestate** pattern.
    '''),
    rread('NonZero', [
        line('let laps = NonZeroU32::new(0);', 'Zero is rejected at construction.'),
        line('let ok = NonZeroU32::new(12).unwrap();', ''),
        line('println!("{:?} {}", laps, 600 / ok.get());', 'Dividing by a NonZero can never divide by zero.', ('What prints?', ['`None 50`', '`Some(0) 50`'], 0, '')),
    ], output='None 50', uses=('std::num::NonZeroU32',)),
    quiz(
        ('"Parse, don\'t validate" means...', ['Convert input into types that guarantee validity', 'Skip validation'], 0, ''),
        ('What is the typestate pattern?', ['Encoding states as types so invalid transitions don\'t compile', 'Storing state in a string'], 0, ''),
    ),
    typealong('Typestate order', '''
        ```
        draft order 7 with 2 items
        submitted order 7
        shipped order 7
        ```
    ''', ['rs.invariants', 'rs.structs', 'rs.generics'], [
        walk('Declare `struct Draft; struct Submitted; struct Order<S> { id: u32, items: u32, _state: std::marker::PhantomData<S> }`', '`PhantomData` marks the state without storing anything.', '', 'struct Draft;\nstruct Submitted;\n\nstruct Order<S> {\n    id: u32,\n    items: u32,\n    _state: std::marker::PhantomData<S>,\n}', '',
             [pattern('state', r'struct\s+Order\s*<\s*S\s*>', 'Make Order generic over its state.')]),
        walk('Implement `submit` only on `Order<Draft>` and `ship` only on `Order<Submitted>`; run the flow', '', '', 'impl Order<Draft> {\n    fn new(id: u32, items: u32) -> Self {\n        println!("draft order {id} with {items} items");\n        Order { id, items, _state: std::marker::PhantomData }\n    }\n\n    fn submit(self) -> Order<Submitted> {\n        println!("submitted order {}", self.id);\n        Order { id: self.id, items: self.items, _state: std::marker::PhantomData }\n    }\n}\n\nimpl Order<Submitted> {\n    fn ship(self) {\n        println!("shipped order {}", self.id);\n    }\n}\n\n' + RMAIN('let order = Order::new(7, 2);\nlet order = order.submit();\norder.ship();'), 'Calling ship() on a draft would not compile.',
             [out('typestate', 'draft order 7 with 2 items\nsubmitted order 7\nshipped order 7')]),
    ]),
    assignment('Positive price type', '''
        Write `struct Price(u32);` with `fn new(cents: u32) -> Option<Price>` (None for 0) and print `Price::new(0).is_none()` and `Price::new(900).map(|p| p.0)`.
    ''', ['Prints `true` then `Some(900)`'],
        rprog('struct Price(u32);\n\nimpl Price {\n    fn new(cents: u32) -> Option<Price> {\n        if cents == 0 { None } else { Some(Price(cents)) }\n    }\n}', 'println!("{}", Price::new(0).is_none());\nprintln!("{:?}", Price::new(900).map(|p| p.0));'), ['rs.invariants'],
        [out('Prints `true` then `Some(900)`', 'true\nSome(900)')], ['A smart constructor.']),
], [('Why encode rules in types?', 'Invalid states become impossible to construct, so they need no runtime checks later.')])

lesson(3, 'Property tests and fuzzing', 12, ['rs.property-tests'], [
    teach('Test rules, not examples', '''
        A **property test** checks a rule against hundreds of generated inputs:

        ```rust
        proptest! {
            #[test]
            fn roundtrip(x: u32) { prop_assert_eq!(u32::from_le_bytes(x.to_le_bytes()), x); }
        }
        ```

        When it fails, proptest **shrinks** the input to the smallest failing case. **Fuzzing** (`cargo fuzz`) throws random bytes at parsers to find crashes. Both find bugs humans don't think to test.
    '''),
    rread('A hand-rolled property check', [
        line('let mut seed: u64 = 42;', 'A tiny deterministic random generator (xorshift).'),
        line('let mut fails = 0;', ''),
        line('for _ in 0..1000 { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; let x = seed as u32; if u32::from_le_bytes(x.to_le_bytes()) != x { fails += 1; } }', ''),
        line('println!("{fails} failures in 1000 cases");', '', ('What prints?', ['`0 failures in 1000 cases`', 'A random number'], 0, '')),
    ], output='0 failures in 1000 cases'),
    teach('Good properties', '''
        - Round trips: `decode(encode(x)) == x`.
        - Invariants: "sorted output is ordered and the same length".
        - Equivalence: "fast version == simple version".
        - Never panics on any input.
    '''),
    read('proptest (reference)', [
        line('proptest! {', ''),
        line('    #[test]', ''),
        line('    fn sort_keeps_len(mut v: Vec<i32>) {', ''),
        line('        let n = v.len(); v.sort();', ''),
        line('        prop_assert_eq!(v.len(), n);', ''),
        line('        prop_assert!(v.windows(2).all(|w| w[0] <= w[1]));', ''),
        line('    }', ''),
        line('}', ''),
    ], intro='Read along.'),
    quiz(
        ('What does shrinking do?', ['Finds the smallest failing input', 'Compresses test files'], 0, ''),
        ('Good property for an encoder?', ['decode(encode(x)) == x', 'encode is fast'], 0, ''),
    ),
    typealong('Fast vs simple', '''
        ```
        2000 cases: fast_sum matches simple_sum
        ```
    ''', ['rs.property-tests', 'rs.iterators'], [
        walk('Write `fn simple_sum(n: u64) -> u64` (loop) and `fn fast_sum(n: u64) -> u64` (n(n+1)/2)', '', '', 'fn simple_sum(n: u64) -> u64 {\n    (1..=n).sum()\n}\n\nfn fast_sum(n: u64) -> u64 {\n    n * (n + 1) / 2\n}', '',
             [pattern('both', r'fn\s+simple_sum[\s\S]*fn\s+fast_sum', 'Write both.')]),
        walk('Check 2000 generated n values (xorshift seed 7, n = seed % 5000) and print the verdict', '', '', RMAIN('let mut seed: u64 = 7;\nfor _ in 0..2000 {\n    seed ^= seed << 13;\n    seed ^= seed >> 7;\n    seed ^= seed << 17;\n    let n = seed % 5000;\n    assert_eq!(fast_sum(n), simple_sum(n), "n = {n}");\n}\nprintln!("2000 cases: fast_sum matches simple_sum");'), '',
             [out('prop', '2000 cases: fast_sum matches simple_sum')]),
    ]),
    assignment('Reverse twice', '''
        For 500 generated vectors (length `seed % 20`, values from the seed), assert that reversing twice gives the original. Print `ok`.
    ''', ['Prints `ok`'],
        rprog('', 'let mut seed: u64 = 99;\nfor _ in 0..500 {\n    seed ^= seed << 13;\n    seed ^= seed >> 7;\n    seed ^= seed << 17;\n    let v: Vec<u64> = (0..seed % 20).map(|i| seed.wrapping_mul(i + 1)).collect();\n    let mut w = v.clone();\n    w.reverse();\n    w.reverse();\n    assert_eq!(v, w);\n}\nprintln!("ok");'), ['rs.property-tests'],
        [out('Prints `ok`', 'ok')], ['Clone, reverse twice, compare.']),
], [('What is a property test?', 'A test that checks a general rule against many generated inputs.')])
