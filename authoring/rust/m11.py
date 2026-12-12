# Rust Module 11: functional patterns.
MOD[0] = 'rs-m11'

CONCEPTS.update({
    'rs.closures': 'closures and Fn traits',
    'rs.iterators': 'iterator adapters',
    'rs.impl-iterator': 'implementing Iterator',
})

lesson(1, 'Closures', 12, ['rs.closures'], [
    teach('Functions that capture', '''
        ```rust
        let limit = 59;
        let is_fast = |secs: u32| secs < limit;     // captures limit
        is_fast(57);
        ```

        Closures implement `Fn` (reads captures), `FnMut` (mutates them) or `FnOnce` (consumes them). `move |...|` takes ownership of captures (needed for threads). Accept them generically: `fn apply<F: Fn(u32) -> bool>(f: F)`.
    '''),
    rread('FnMut', [
        line('let mut total = 0;', ''),
        line('let mut add = |x: u32| total += x;', 'Mutates a capture: FnMut.'),
        line('add(900); add(300);', ''),
        line('println!("{total}");', '', ('What prints?', ['`1200`', '`0`'], 0, '')),
    ], output='1200'),
    teach('Returning closures', '''
        `fn multiplier(k: u32) -> impl Fn(u32) -> u32 { move |x| x * k }` builds functions on the fly. `move` copies `k` into the closure so it outlives the call.
    '''),
    rread('Factory', [
        line('let double = multiplier(2);', ''),
        line('println!("{} {}", double(21), multiplier(10)(5));', '', ('What prints?', ['`42 50`', '`21 5`'], 0, '')),
    ], output='42 50', pre=[line('fn multiplier(k: u32) -> impl Fn(u32) -> u32 { move |x| x * k }', '')]),
    quiz(
        ('A closure that changes a captured variable is...', ['FnMut', 'Fn'], 0, ''),
        ('What does `move` do?', ['Moves captured values into the closure', 'Makes it faster'], 0, ''),
    ),
    typealong('Lap rules', '''
        ```
        57: fast
        61: slow
        ```
    ''', ['rs.closures', 'rs.fns'], [
        walk('Write `fn classify<F: Fn(u32) -> bool>(secs: u32, is_fast: F) -> &\'static str`', '', '', "fn classify<F: Fn(u32) -> bool>(secs: u32, is_fast: F) -> &'static str {\n    if is_fast(secs) { \"fast\" } else { \"slow\" }\n}", '',
             [pattern('fn', r'F\s*:\s*Fn\s*\(\s*u32\s*\)\s*->\s*bool', 'Bound F by Fn(u32) -> bool.')]),
        walk('Classify 57 and 61 with a closure capturing `target = 59`', '', '', RMAIN('let target = 59;\nfor t in [57, 61] {\n    println!("{t}: {}", classify(t, |s| s < target));\n}'), '',
             [out('rules', '57: fast\n61: slow')]),
    ]),
    assignment('Adder factory', '''
        Write `fn adder(n: i32) -> impl Fn(i32) -> i32` returning `move |x| x + n`. Print `adder(5)(10)`.
    ''', ['Prints `15`'],
        rprog('fn adder(n: i32) -> impl Fn(i32) -> i32 {\n    move |x| x + n\n}', 'println!("{}", adder(5)(10));'), ['rs.closures'],
        [out('Prints `15`', '15')], ['`move` captures n.']),
], [('Fn vs FnMut vs FnOnce?', 'Fn reads captures, FnMut mutates them, FnOnce consumes them.')])

lesson(2, 'Iterators', 15, ['rs.iterators'], [
    teach('Lazy pipelines', '''
        ```rust
        let fast: Vec<&str> = laps.iter()
            .filter(|l| l.secs < 59)
            .map(|l| l.driver.as_str())
            .collect();
        let total: u32 = laps.iter().map(|l| l.secs).sum();
        ```

        Adapters (`map`, `filter`, `enumerate`, `zip`, `take`, `skip`, `rev`, `chain`) are lazy; consumers (`collect`, `sum`, `count`, `max`, `fold`, `any`, `all`, `find`) run them. They compile to loops as fast as hand-written ones.
    '''),
    rread('A pipeline', [
        line('let laps = [58, 61, 57, 59];', ''),
        line('let ms: Vec<u32> = laps.iter().filter(|&&t| t < 60).map(|t| t * 1000).collect();', ''),
        line('println!("{:?}", ms);', '', ('What prints?', ['`[58000, 57000, 59000]`', '`[58, 57, 59]`'], 0, '')),
    ], output='[58000, 57000, 59000]'),
    teach('iter, iter_mut, into_iter', '''
        `iter()` borrows items (`&T`), `iter_mut()` borrows mutably, `into_iter()` consumes the collection and yields owned items. `zip` pairs two iterators; `fold` accumulates.
    '''),
    rread('zip and fold', [
        line('let names = ["Ava", "Sam"];', ''),
        line('let times = [58, 57];', ''),
        line('let line = names.iter().zip(times.iter()).fold(String::new(), |acc, (n, t)| acc + &format!("{n}={t} "));', ''),
        line('println!("{}", line.trim());', '', ('What prints?', ['`Ava=58 Sam=57`', '`Ava Sam`'], 0, '')),
    ], output='Ava=58 Sam=57'),
    quiz(
        ('When does an iterator pipeline run?', ['When a consumer like collect/sum is called', 'At map()'], 0, ''),
        ('`into_iter()` on a Vec...', ['consumes it, yielding owned items', 'borrows it'], 0, ''),
    ),
    typealong('Session report', '''
        ```
        fast: Ava, Sam, Ava
        total: 231
        best: Ava 56
        ```
    ''', ['rs.iterators', 'rs.structs', 'rs.option'], [
        walk('Declare `struct Lap { driver: &\'static str, secs: u32 }`', '', '', "struct Lap {\n    driver: &'static str,\n    secs: u32,\n}", '',
             [pattern('lap', r'struct\s+Lap', 'Declare Lap.')]),
        walk('With iterators: names under 59 joined, total secs, and the min lap with `min_by_key`', '', '', RMAIN('let laps = [\n    Lap { driver: "Ava", secs: 58 },\n    Lap { driver: "Sam", secs: 57 },\n    Lap { driver: "Lee", secs: 60 },\n    Lap { driver: "Ava", secs: 56 },\n];\nlet fast: Vec<&str> = laps.iter().filter(|l| l.secs < 59).map(|l| l.driver).collect();\nprintln!("fast: {}", fast.join(", "));\nprintln!("total: {}", laps.iter().map(|l| l.secs).sum::<u32>());\nif let Some(b) = laps.iter().min_by_key(|l| l.secs) {\n    println!("best: {} {}", b.driver, b.secs);\n}'), '',
             [out('report', 'fast: Ava, Sam, Ava\ntotal: 231\nbest: Ava 56')]),
    ]),
    assignment('Even squares', '''
        Using `(1..=10)`, keep even numbers, square them, and print them joined by spaces: `4 16 36 64 100`.
    ''', ['Prints `4 16 36 64 100`'],
        rprog('', 'let v: Vec<String> = (1..=10).filter(|n| n % 2 == 0).map(|n| (n * n).to_string()).collect();\nprintln!("{}", v.join(" "));'), ['rs.iterators'],
        [out('Prints `4 16 36 64 100`', '4 16 36 64 100')], ['Map to String, then join.']),
], [('Are Rust iterators slower than loops?', 'No: they compile to equivalent loops (zero-cost).')])

lesson(3, 'Implementing Iterator', 12, ['rs.impl-iterator'], [
    teach('Your own sequences', '''
        Implement one method and get every adapter for free:

        ```rust
        struct Countdown(u32);
        impl Iterator for Countdown {
            type Item = u32;
            fn next(&mut self) -> Option<u32> {
                if self.0 == 0 { None } else { self.0 -= 1; Some(self.0 + 1) }
            }
        }
        Countdown(3).collect::<Vec<_>>();   // [3, 2, 1]
        ```
    '''),
    rread('Custom iterator', [
        line('let v: Vec<u32> = Countdown(3).collect();', ''),
        line('println!("{:?} {}", v, Countdown(4).sum::<u32>());', '', ('What prints?', ['`[3, 2, 1] 10`', '`[1, 2, 3] 10`'], 0, '')),
    ], output='[3, 2, 1] 10', pre=[line('struct Countdown(u32);', ''), line('impl Iterator for Countdown { type Item = u32; fn next(&mut self) -> Option<u32> { if self.0 == 0 { None } else { self.0 -= 1; Some(self.0 + 1) } } }', '')]),
    teach('Infinite sequences', '''
        Iterators can be infinite (`(1..)`, `std::iter::successors`, your own). Bound them with `take(n)` or `take_while(...)`: laziness means only what's consumed is computed.
    '''),
    rread('successors', [
        line('let doubling: Vec<u32> = std::iter::successors(Some(1u32), |x| Some(x * 2)).take(6).collect();', ''),
        line('println!("{:?}", doubling);', '', ('What prints?', ['`[1, 2, 4, 8, 16, 32]`', 'It never ends'], 0, '')),
    ], output='[1, 2, 4, 8, 16, 32]'),
    quiz(
        ('Which method must an Iterator implement?', ['`next`', '`iter`'], 0, ''),
        ('How do you consume part of an infinite iterator?', ['`take(n)` / `take_while`', 'You can\'t'], 0, ''),
    ),
    typealong('Fibonacci iterator', '''
        ```
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        first over 1000: 1597
        ```
    ''', ['rs.impl-iterator', 'rs.iterators'], [
        walk('Write `struct Fib { a: u64, b: u64 }` implementing `Iterator<Item = u64>`', '', '', 'struct Fib {\n    a: u64,\n    b: u64,\n}\n\nimpl Iterator for Fib {\n    type Item = u64;\n    fn next(&mut self) -> Option<u64> {\n        let r = self.a;\n        self.a = self.b;\n        self.b += r;\n        Some(r)\n    }\n}', '',
             [pattern('iter', r'impl\s+Iterator\s+for\s+Fib', 'Implement Iterator.')]),
        walk('Print the first 10 and the first value over 1000 using `find`', '', '', RMAIN('let first: Vec<u64> = Fib { a: 0, b: 1 }.take(10).collect();\nprintln!("{:?}", first);\nprintln!("first over 1000: {}", Fib { a: 0, b: 1 }.find(|&x| x > 1000).unwrap());'), '',
             [out('fib', '[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]\nfirst over 1000: 1597')]),
    ]),
    assignment('Even numbers iterator', '''
        Write `struct Evens(u32)` whose `next` returns the current value then adds 2. Print the first 5 from `Evens(0)` with `take(5)` and `{:?}`.
    ''', ['Prints `[0, 2, 4, 6, 8]`'],
        rprog('struct Evens(u32);\n\nimpl Iterator for Evens {\n    type Item = u32;\n    fn next(&mut self) -> Option<u32> {\n        let r = self.0;\n        self.0 += 2;\n        Some(r)\n    }\n}', 'let v: Vec<u32> = Evens(0).take(5).collect();\nprintln!("{:?}", v);'), ['rs.impl-iterator'],
        [out('Prints `[0, 2, 4, 6, 8]`', '[0, 2, 4, 6, 8]')], ['Infinite, so take(5).']),
], [('What do you get by implementing next()?', 'Every iterator adapter and consumer for free.')])
