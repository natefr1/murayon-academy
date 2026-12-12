# Rust Module 4: borrowing.
MOD[0] = 'rust-m04'

CONCEPTS.update({
    'rs.borrow': 'shared references &T',
    'rs.mut-borrow': 'mutable references &mut T and the borrowing rules',
    'rs.slices': 'slices',
})

lesson(1, 'References', 15, ['rs.borrow'], [
    teach('Borrow instead of move', '''
        A **reference** `&T` lets a function use a value without taking ownership:

        ```rust
        fn total(laps: &Vec<u32>) -> u32 { laps.iter().sum() }
        let laps = vec![58, 61, 57];
        let t = total(&laps);     // borrow
        println!("{:?}", laps);    // still ours
        ```

        References are guaranteed valid: the compiler won't let one outlive the value it points to (no dangling pointers).
    '''),
    rread('Borrowing', [
        line('let laps = vec![58, 61, 57];', ''),
        line('let n = count(&laps);', ''),
        line('println!("{n} laps: {:?}", laps);', 'laps is still usable: it was only borrowed.', ('What prints?', ['`3 laps: [58, 61, 57]`', 'A compile error'], 0, '')),
    ], output='3 laps: [58, 61, 57]', pre=[line('fn count(v: &Vec<u32>) -> usize { v.len() }', '')]),
    teach('Many readers', '''
        You can have **any number** of shared references `&T` at once. They're read-only: no changes through them.
    '''),
    rread('Several borrows', [
        line('let car = String::from("RX-7");', ''),
        line('let a = &car;', ''),
        line('let b = &car;', 'Two shared borrows at once: fine.'),
        line('println!("{a} {b} {}", car.len());', '', ('What prints?', ['`RX-7 RX-7 4`', 'A compile error'], 0, '')),
    ], output='RX-7 RX-7 4'),
    quiz(
        ('What does `&laps` create?', ['A shared reference (borrow)', 'A copy'], 0, ''),
        ('How many shared borrows may exist at once?', ['Any number', 'One'], 0, ''),
    ),
    typealong('Stats without moving', '''
        ```
        best 57, avg 58.67
        still have 3 laps
        ```
    ''', ['rs.borrow', 'rs.fns'], [
        walk('Write `fn best(v: &[u32]) -> u32` and `fn avg(v: &[u32]) -> f64`', '`&[u32]` accepts a borrowed Vec or array.', '',
             'fn best(v: &[u32]) -> u32 {\n    *v.iter().min().unwrap()\n}\n\nfn avg(v: &[u32]) -> f64 {\n    v.iter().sum::<u32>() as f64 / v.len() as f64\n}', '`*` dereferences the &u32 that min() returns.',
             [pattern('refs', r'fn\s+best\s*\(\s*v\s*:\s*&\[u32\]\s*\)', 'Take &[u32].')]),
        walk('Call both with `&laps` and then use laps again', '', '', RMAIN('let laps = vec![58, 61, 57];\nprintln!("best {}, avg {:.2}", best(&laps), avg(&laps));\nprintln!("still have {} laps", laps.len());'), '',
             [out('borrow', 'best 57, avg 58.67\nstill have 3 laps')]),
    ]),
    assignment('Longest name', '''
        Write `fn longest(names: &[&str]) -> usize` returning the length of the longest name. Print it for `["Ava", "Jonathan", "Sam"]`.
    ''', ['Prints `8`'],
        rprog('fn longest(names: &[&str]) -> usize {\n    names.iter().map(|n| n.len()).max().unwrap_or(0)\n}', 'let names = ["Ava", "Jonathan", "Sam"];\nprintln!("{}", longest(&names));'), ['rs.borrow'],
        [out('Prints `8`', '8')], ['map to lengths, then max.']),
], [('What does borrowing avoid?', 'Moving ownership just to read a value.')])

lesson(2, 'Mutable references', 15, ['rs.mut-borrow'], [
    teach('One writer OR many readers', '''
        `&mut T` lets a function change the borrowed value:

        ```rust
        fn add_lap(laps: &mut Vec<u32>, t: u32) { laps.push(t); }
        add_lap(&mut laps, 58);
        ```

        **The borrowing rule**: at any moment you may have either **one** `&mut` **or** any number of `&` to a value, never both. This rule is what makes data races impossible in safe Rust.
    '''),
    rread('&mut', [
        line('let mut hp = 255;', ''),
        line('tune(&mut hp, 50);', ''),
        line('println!("{hp}");', '', ('What prints?', ['`305`', '`255`'], 0, '')),
    ], output='305', pre=[line('fn tune(hp: &mut u32, gain: u32) { *hp += gain; }', '`*hp` reaches the value behind the reference.')]),
    teach('Scopes end borrows', '''
        A borrow lasts until its last use (non-lexical lifetimes). This compiles because `first` is no longer used when we push:

        ```rust
        let first = &v[0];
        println!("{first}");
        v.push(9);
        ```

        Swap the last two lines and it won't: pushing could reallocate and leave `first` dangling.
    '''),
    rread('Borrow ends at last use', [
        line('let mut v = vec![1, 2];', ''),
        line('let first = &v[0];', ''),
        line('println!("{first}");', 'Last use of first.'),
        line('v.push(3);', 'Now a mutable borrow is allowed.'),
        line('println!("{:?}", v);', '', ('What is the second line?', ['`[1, 2, 3]`', 'A compile error'], 0, '')),
    ], output='1\n[1, 2, 3]'),
    quiz(
        ('Can you have a `&mut` and a `&` to the same value at the same time?', ['No', 'Yes'], 0, ''),
        ('What does the rule prevent?', ['Data races and dangling references', 'Slow code'], 0, ''),
    ),
    typealong('Lap logger', '''
        ```
        [58, 57]
        penalised: [63, 57]
        ```
    ''', ['rs.mut-borrow', 'rs.fns', 'rs.loops'], [
        walk('Write `fn record(laps: &mut Vec<u32>, t: u32)` that only pushes positive times', '', '', 'fn record(laps: &mut Vec<u32>, t: u32) {\n    if t > 0 {\n        laps.push(t);\n    }\n}', '',
             [pattern('rec', r'fn\s+record\s*\(\s*laps\s*:\s*&mut\s+Vec<u32>', 'Take &mut Vec<u32>.')]),
        walk('Write `fn penalise(laps: &mut [u32], i: usize, secs: u32)` adding secs to one lap', '', '', 'fn penalise(laps: &mut [u32], i: usize, secs: u32) {\n    laps[i] += secs;\n}', '',
             [pattern('pen', r'fn\s+penalise\s*\(\s*laps\s*:\s*&mut\s*\[u32\]', 'Take &mut [u32].')]),
        walk('In main record 58, 0, 57; print; penalise lap 0 by 5; print', '', '', RMAIN('let mut laps = Vec::new();\nfor t in [58, 0, 57] {\n    record(&mut laps, t);\n}\nprintln!("{:?}", laps);\npenalise(&mut laps, 0, 5);\nprintln!("penalised: {:?}", laps);'), '',
             [out('mut', '[58, 57]\npenalised: [63, 57]')]),
    ]),
    assignment('Clamp in place', '''
        Write `fn clamp_all(rpm: &mut [u32], limit: u32)` that sets every value above limit to limit. Clamp `[6500, 9500, 7200]` to 9000 and print it.
    ''', ['Prints `[6500, 9000, 7200]`', 'Uses &mut'],
        rprog('fn clamp_all(rpm: &mut [u32], limit: u32) {\n    for r in rpm.iter_mut() {\n        if *r > limit {\n            *r = limit;\n        }\n    }\n}', 'let mut rpm = [6500, 9500, 7200];\nclamp_all(&mut rpm, 9000);\nprintln!("{:?}", rpm);'), ['rs.mut-borrow'],
        [out('Prints `[6500, 9000, 7200]`', '[6500, 9000, 7200]'), pattern('Uses &mut', r'&mut\s*\[u32\]', 'Take &mut [u32].')], ['`iter_mut()` and `*r`.']),
], [('State the borrowing rule.', 'One mutable reference or any number of shared references, never both at once.')])

lesson(3, 'Slices', 12, ['rs.slices'], [
    teach('Views into sequences', '''
        A **slice** `&[T]` (or `&str` for text) borrows part of an array, Vec or String:

        ```rust
        let laps = vec![58, 61, 57, 59];
        let first_two = &laps[0..2];     // [58, 61]
        let rest = &laps[1..];           // [61, 57, 59]
        ```

        Slices know their length and are bounds-checked. Functions that take `&[T]` work with arrays, Vecs and sub-ranges alike.
    '''),
    rread('Slicing', [
        line('let laps = [58, 61, 57, 59];', ''),
        line('let middle = &laps[1..3];', ''),
        line('println!("{:?} {}", middle, middle.len());', '', ('What prints?', ['`[61, 57] 2`', '`[61, 57, 59] 3`'], 0, '')),
    ], output='[61, 57] 2'),
    teach('Slice methods', '''
        `first()`, `last()` (return `Option`), `contains()`, `iter()`, `windows(2)` for neighbouring pairs, `chunks(n)`, `split_at(i)`, and `sort()` on `&mut [T]`.
    '''),
    rread('windows', [
        line('let laps = [58, 61, 57];', ''),
        line('let deltas: Vec<i32> = laps.windows(2).map(|w| w[1] - w[0]).collect();', 'Each window is a 2-element slice.'),
        line('println!("{:?}", deltas);', '', ('What prints?', ['`[3, -4]`', '`[58, 61]`'], 0, '')),
    ], output='[3, -4]'),
    quiz(
        ('`&v[2..]` gives...', ['elements from index 2 to the end', 'the first 2 elements'], 0, ''),
        ('Why take `&[T]` instead of `&Vec<T>`?', ['It accepts arrays, Vecs and sub-slices', 'It is faster to type'], 0, ''),
    ),
    typealong('Stint analysis', '''
        ```
        stint 1: [58, 61, 57] avg 58.67
        stint 2: [59, 60] avg 59.50
        ```
    ''', ['rs.slices', 'rs.borrow', 'rs.loops'], [
        walk('Write `fn avg(s: &[u32]) -> f64`', '', '', 'fn avg(s: &[u32]) -> f64 {\n    s.iter().sum::<u32>() as f64 / s.len() as f64\n}', '',
             [pattern('avg', r'fn\s+avg\s*\(\s*s\s*:\s*&\[u32\]\s*\)', 'Take a slice.')]),
        walk('Split 5 laps at the pit stop (index 3) with `split_at` and print each stint', '', '', RMAIN('let laps = [58, 61, 57, 59, 60];\nlet (a, b) = laps.split_at(3);\nfor (i, stint) in [a, b].iter().enumerate() {\n    println!("stint {}: {:?} avg {:.2}", i + 1, stint, avg(stint));\n}'), '',
             [out('stints', 'stint 1: [58, 61, 57] avg 58.67\nstint 2: [59, 60] avg 59.50')]),
    ]),
    assignment('Biggest jump', '''
        Write `fn biggest_jump(laps: &[i32]) -> i32` returning the largest increase between consecutive laps using `windows(2)`. Print it for `[58, 61, 57, 63]`.
    ''', ['Prints `6`'],
        rprog('fn biggest_jump(laps: &[i32]) -> i32 {\n    laps.windows(2).map(|w| w[1] - w[0]).max().unwrap_or(0)\n}', 'println!("{}", biggest_jump(&[58, 61, 57, 63]));'), ['rs.slices'],
        [out('Prints `6`', '6')], ['63 - 57.']),
], [('What is a slice?', 'A borrowed view of a contiguous part of an array, Vec or String.')])
