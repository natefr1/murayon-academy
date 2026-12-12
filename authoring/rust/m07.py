# Rust Module 7: error handling.
MOD[0] = 'rs-m07'

CONCEPTS.update({
    'rs.option': 'Option<T>',
    'rs.result': 'Result<T, E> and the ? operator',
    'rs.custom-errors': 'custom error types',
})

lesson(1, 'Option', 15, ['rs.option'], [
    teach('No null', '''
        Rust has no null. A maybe-missing value is `Option<T>`: `Some(value)` or `None`. You must handle both before using the value:

        ```rust
        let best: Option<&u32> = laps.iter().min();
        match best {
            Some(t) => println!("best {t}"),
            None => println!("no laps"),
        }
        best.copied().unwrap_or(0);
        if let Some(t) = best { ... }
        ```
    '''),
    rread('Some and None', [
        line('let laps: Vec<u32> = vec![];', ''),
        line('println!("{:?} {}", laps.first(), laps.first().copied().unwrap_or(0));', '', ('What prints?', ['`None 0`', 'A crash'], 0, '')),
    ], output='None 0'),
    teach('Combinators', '''
        `map`, `and_then`, `unwrap_or`, `ok_or`, `filter`. `.unwrap()` panics on None: fine in quick experiments and tests, avoid in real code.
    '''),
    rread('if let', [
        line('let tank: Option<u32> = Some(45);', ''),
        line('if let Some(l) = tank { println!("{l} L"); }', ''),
        line('println!("{}", tank.map(|l| l * 2).unwrap_or(0));', '', ('What is the second line?', ['`90`', '`0`'], 0, '')),
    ], output='45 L\n90'),
    quiz(
        ('What replaces null in Rust?', ['Option<T>', 'nil'], 0, ''),
        ('`unwrap()` on None...', ['panics', 'returns 0'], 0, ''),
    ),
    typealong('Find a driver', '''
        ```
        Sam: 57
        Lee: no laps
        ```
    ''', ['rs.option', 'rs.fns'], [
        walk('Write `fn time_of(names: &[&str], times: &[u32], who: &str) -> Option<u32>`', '', '',
             'fn time_of(names: &[&str], times: &[u32], who: &str) -> Option<u32> {\n    let i = names.iter().position(|n| *n == who)?;\n    Some(times[i])\n}', '`?` on an Option returns None early.',
             [pattern('opt', r'->\s*Option\s*<\s*u32\s*>', 'Return Option<u32>.')]),
        walk('Look up Sam and Lee with match', '', '', RMAIN('let names = ["Ava", "Sam"];\nlet times = [58, 57];\nfor who in ["Sam", "Lee"] {\n    match time_of(&names, &times, who) {\n        Some(t) => println!("{who}: {t}"),\n        None => println!("{who}: no laps"),\n    }\n}'), '',
             [out('find', 'Sam: 57\nLee: no laps')]),
    ]),
    assignment('Price lookup', '''
        Write `fn price_of(part: &str) -> Option<u32>` (turbo 900, seat 300, else None). Print `price_of("seat").unwrap_or(0)` and `price_of("wing").unwrap_or(0)`.
    ''', ['Prints `300` then `0`'],
        rprog('fn price_of(part: &str) -> Option<u32> {\n    match part {\n        "turbo" => Some(900),\n        "seat" => Some(300),\n        _ => None,\n    }\n}', 'println!("{}", price_of("seat").unwrap_or(0));\nprintln!("{}", price_of("wing").unwrap_or(0));'), ['rs.option'],
        [out('Prints `300` then `0`', '300\n0')], ['match on the part.']),
], [('How do you safely get a value out of an Option?', 'match / if let / unwrap_or, handling None.')])

lesson(2, 'Result and ?', 15, ['rs.result'], [
    teach('Errors are values', '''
        Operations that can fail return `Result<T, E>`: `Ok(value)` or `Err(error)`:

        ```rust
        fn parse_lap(s: &str) -> Result<u32, String> {
            let secs: u32 = s.trim().parse().map_err(|_| format!("bad lap: {s}"))?;
            if secs == 0 { return Err("lap must be positive".into()); }
            Ok(secs)
        }
        ```

        The **`?` operator** returns the error early if there is one, otherwise unwraps the value. No exceptions: every failure path is visible in the types.
    '''),
    rread('Ok and Err', [
        line('for s in ["58", "fast"] {', ''),
        line('    match s.parse::<u32>() { Ok(n) => println!("{}", n + 1), Err(e) => println!("error: {e}") }', '`::<u32>` tells parse the target type.'),
        line('}', '', ('Second line?', ['`error: invalid digit found in string`', '`0`'], 0, '')),
    ], output='59\nerror: invalid digit found in string'),
    teach('main can return Result', '''
        `fn main() -> Result<(), Box<dyn std::error::Error>>` lets you use `?` in main; an error is printed and the exit code is non-zero.
    '''),
    rread('? chaining', [
        line('println!("{:?} {:?}", total("58,61"), total("58,x"));', '', ('What prints?', ['`Ok(119) Err("bad: x")`', '`119 0`'], 0, '')),
    ], output='Ok(119) Err("bad: x")', pre=[line('fn total(csv: &str) -> Result<u32, String> {', ''), line('    let mut t = 0;', ''), line('    for p in csv.split(\',\') { t += p.parse::<u32>().map_err(|_| format!("bad: {p}"))?; }', '`?` stops at the first bad part.'), line('    Ok(t)', ''), line('}', '')]),
    quiz(
        ('What does `?` do on an Err?', ['Returns it from the function early', 'Panics'], 0, ''),
        ('Result\'s two variants?', ['Ok and Err', 'Some and None'], 0, ''),
    ),
    typealong('Validated laps', '''
        ```
        58
        error: bad lap: fast
        error: lap must be positive
        ```
    ''', ['rs.result', 'rs.fns'], [
        walk('Write `fn parse_lap(s: &str) -> Result<u32, String>` using `map_err` and `?`, rejecting 0', '', '',
             'fn parse_lap(s: &str) -> Result<u32, String> {\n    let secs: u32 = s.trim().parse().map_err(|_| format!("bad lap: {s}"))?;\n    if secs == 0 {\n        return Err("lap must be positive".to_string());\n    }\n    Ok(secs)\n}', '',
             [pattern('q', r'\?;', 'Use the ? operator.')]),
        walk('Parse three inputs and print the value or `error: …`', '', '', RMAIN('for s in ["58", "fast", "0"] {\n    match parse_lap(s) {\n        Ok(t) => println!("{t}"),\n        Err(e) => println!("error: {e}"),\n    }\n}'), '',
             [out('laps', '58\nerror: bad lap: fast\nerror: lap must be positive')]),
    ]),
    assignment('Checked withdraw', '''
        Write `fn withdraw(balance: u32, amount: u32) -> Result<u32, String>` returning `Err("insufficient funds")` when amount > balance. Print the result for (100, 30) and (100, 300) with `{:?}`.
    ''', ['Prints `Ok(70)` then `Err("insufficient funds")`'],
        rprog('fn withdraw(balance: u32, amount: u32) -> Result<u32, String> {\n    if amount > balance {\n        return Err("insufficient funds".to_string());\n    }\n    Ok(balance - amount)\n}', 'println!("{:?}", withdraw(100, 30));\nprintln!("{:?}", withdraw(100, 300));'), ['rs.result'],
        [out('Prints `Ok(70)` then `Err("insufficient funds")`', 'Ok(70)\nErr("insufficient funds")')], ['Early return with Err.']),
], [('Why does Rust use Result instead of exceptions?', 'Failure paths become visible in function types.')])

lesson(3, 'Custom errors', 15, ['rs.custom-errors'], [
    teach('An error enum', '''
        For libraries, model errors as an enum and implement `Display`:

        ```rust
        #[derive(Debug)]
        enum PartError { NotFound(String), OutOfStock(String) }

        impl std::fmt::Display for PartError {
            fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
                match self {
                    PartError::NotFound(p) => write!(f, "no part: {p}"),
                    PartError::OutOfStock(p) => write!(f, "out of stock: {p}"),
                }
            }
        }
        impl std::error::Error for PartError {}
        ```

        Callers can match on variants. Crates: `thiserror` (libraries) and `anyhow` (apps) remove the boilerplate.
    '''),
    rread('Display for an error', [
        line('let e = LapError::TooSlow(95);', ''),
        line('println!("{e}");', 'Uses our Display impl.', ('What prints?', ['`too slow: 95s`', '`TooSlow(95)`'], 0, '')),
    ], output='too slow: 95s', uses=('std::fmt',),
       pre=[line('#[derive(Debug)]', ''), line('enum LapError { TooSlow(u32) }', ''),
            line('impl fmt::Display for LapError { fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result { match self { LapError::TooSlow(s) => write!(f, "too slow: {s}s") } } }', '')]),
    teach('Converting errors', '''
        `impl From<ParseIntError> for MyError` lets `?` convert library errors into yours automatically.
    '''),
    rread('From conversion', [
        line('println!("{:?}", parse("x"));', '', ('What prints?', ['`Err(BadNumber)`', 'A panic'], 0, '')),
    ], output='Err(BadNumber)', uses=('std::num::ParseIntError',),
       pre=[line('#[derive(Debug)] enum AppError { BadNumber }', ''),
            line('impl From<ParseIntError> for AppError { fn from(_: ParseIntError) -> Self { AppError::BadNumber } }', ''),
            line('fn parse(s: &str) -> Result<u32, AppError> { Ok(s.parse::<u32>()?) }', '`?` converts ParseIntError into AppError.')]),
    quiz(
        ('Which trait gives an error a user-facing message?', ['Display', 'Clone'], 0, ''),
        ('`impl From<A> for B` lets `?`...', ['convert A errors into B', 'ignore errors'], 0, ''),
    ),
    typealong('Parts catalog', '''
        ```
        turbo: $900
        error: out of stock: wing
        error: no part: cape
        ```
    ''', ['rs.custom-errors', 'rs.result', 'rs.enums'], [
        walk('Declare `enum PartError { NotFound(String), OutOfStock(String) }` with `Display`', '', '',
             '#[derive(Debug)]\nenum PartError {\n    NotFound(String),\n    OutOfStock(String),\n}\n\nimpl fmt::Display for PartError {\n    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {\n        match self {\n            PartError::NotFound(p) => write!(f, "no part: {p}"),\n            PartError::OutOfStock(p) => write!(f, "out of stock: {p}"),\n        }\n    }\n}', '',
             [pattern('disp', r'impl\s+fmt::Display\s+for\s+PartError', 'Implement Display.')]),
        walk('Write `fn price(part: &str) -> Result<u32, PartError>` and look up three parts', '', '',
             'fn price(part: &str) -> Result<u32, PartError> {\n    match part {\n        "turbo" => Ok(900),\n        "wing" => Err(PartError::OutOfStock(part.to_string())),\n        _ => Err(PartError::NotFound(part.to_string())),\n    }\n}\n\n' + RMAIN('for p in ["turbo", "wing", "cape"] {\n    match price(p) {\n        Ok(v) => println!("{p}: ${v}"),\n        Err(e) => println!("error: {e}"),\n    }\n}'), '',
             [out('parts', 'turbo: $900\nerror: out of stock: wing\nerror: no part: cape')]),
    ], start=rstart('std::fmt')),
    assignment('Gear error', '''
        Declare `#[derive(Debug)] enum GearError { Invalid(u8) }` with `Display` printing `invalid gear N`, and `fn check(g: u8) -> Result<u8, GearError>` (valid 1..=6). Print `check(3)` with `{:?}` and the error from `check(9)` with `{}`.
    ''', ['Prints `Ok(3)` then `invalid gear 9`'],
        rprog('#[derive(Debug)]\nenum GearError {\n    Invalid(u8),\n}\n\nimpl fmt::Display for GearError {\n    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {\n        match self {\n            GearError::Invalid(g) => write!(f, "invalid gear {g}"),\n        }\n    }\n}\n\nfn check(g: u8) -> Result<u8, GearError> {\n    if (1..=6).contains(&g) { Ok(g) } else { Err(GearError::Invalid(g)) }\n}', 'println!("{:?}", check(3));\nif let Err(e) = check(9) {\n    println!("{e}");\n}', ('std::fmt',)),
        ['rs.custom-errors', 'rs.result'], [out('Prints `Ok(3)` then `invalid gear 9`', 'Ok(3)\ninvalid gear 9')], ['`(1..=6).contains(&g)`.']),
], [('Why define an error enum?', 'Callers can match on specific failures and get good messages.')])
