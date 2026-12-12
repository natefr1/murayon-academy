# Rust Module 8: collections.
MOD[0] = 'rs-m08'

CONCEPTS.update({
    'rs.vec': 'Vec<T> in depth',
    'rs.hashmap': 'HashMap, BTreeMap and the entry API',
    'rs.sets': 'HashSet, BTreeSet and VecDeque',
})

lesson(1, 'Vec', 12, ['rs.vec'], [
    teach('The workhorse collection', '''
        ```rust
        let mut laps: Vec<u32> = Vec::with_capacity(10);
        laps.push(58);
        laps.extend([61, 57]);
        laps.sort();                    // in place
        laps.retain(|&t| t < 60);       // keep matching
        laps.get(9);                    // Option: no panic
        laps.iter().max();
        ```

        `v[i]` panics if out of range; `v.get(i)` returns `Option`.
    '''),
    rread('retain and sort', [
        line('let mut laps = vec![61, 57, 0, 58];', ''),
        line('laps.retain(|&t| t > 0);', ''),
        line('laps.sort();', ''),
        line('println!("{:?} {:?}", laps, laps.get(9));', '', ('What prints?', ['`[57, 58, 61] None`', 'A panic'], 0, '')),
    ], output='[57, 58, 61] None'),
    teach('Sorting structs', '''
        `v.sort_by_key(|l| l.secs)`; for floats use `v.sort_by(|a, b| a.partial_cmp(b).unwrap())` because NaN makes floats only partially ordered. `dedup()` removes consecutive duplicates.
    '''),
    rread('Sorting floats', [
        line('let mut t = vec![58.4, 57.9, 61.0];', ''),
        line('t.sort_by(|a, b| a.partial_cmp(b).unwrap());', ''),
        line('println!("{:?}", t);', '', ('What prints?', ['`[57.9, 58.4, 61.0]`', 'A compile error'], 0, '')),
    ], output='[57.9, 58.4, 61.0]'),
    quiz(
        ('Safe index access?', ['`v.get(i)`', '`v[i]`'], 0, ''),
        ('Why can\'t you `sort()` a Vec<f64> directly?', ['f64 is only partially ordered (NaN)', 'Vec is immutable'], 0, ''),
    ),
    typealong('Leaderboard', '''
        ```
        1. Sam 57
        2. Ava 58
        3. Lee 60
        ```
    ''', ['rs.vec', 'rs.structs', 'rs.derive'], [
        walk('Declare `#[derive(Debug)] struct Lap { driver: String, secs: u32 }`', '', '', '#[derive(Debug)]\nstruct Lap {\n    driver: String,\n    secs: u32,\n}', '',
             [pattern('lap', r'struct\s+Lap', 'Declare Lap.')]),
        walk('Build a Vec, `sort_by_key`, print ranked with `enumerate`', '', '', RMAIN('let mut laps = vec![\n    Lap { driver: "Ava".into(), secs: 58 },\n    Lap { driver: "Lee".into(), secs: 60 },\n    Lap { driver: "Sam".into(), secs: 57 },\n];\nlaps.sort_by_key(|l| l.secs);\nfor (i, l) in laps.iter().enumerate() {\n    println!("{}. {} {}", i + 1, l.driver, l.secs);\n}'), '`.into()` converts &str to String.',
             [out('board', '1. Sam 57\n2. Ava 58\n3. Lee 60')]),
    ]),
    assignment('Parts total', '''
        Start with `vec![900, 300]`, push 150, and print `Items: 3, total: 1350` using `iter().sum::<u32>()`.
    ''', ['Prints `Items: 3, total: 1350`'],
        rprog('', 'let mut prices: Vec<u32> = vec![900, 300];\nprices.push(150);\nprintln!("Items: {}, total: {}", prices.len(), prices.iter().sum::<u32>());'), ['rs.vec'],
        [out('Prints `Items: 3, total: 1350`', 'Items: 3, total: 1350')], ['`sum::<u32>()` needs the type.']),
], [('v[i] vs v.get(i)?', 'v[i] panics when out of range; get returns Option.')])

lesson(2, 'Maps', 15, ['rs.hashmap'], [
    teach('HashMap and BTreeMap', '''
        ```rust
        use std::collections::HashMap;
        let mut best: HashMap<String, u32> = HashMap::new();
        best.insert("Ava".to_string(), 58);
        best.get("Ava");                          // Option<&u32>
        *best.entry("Sam".into()).or_insert(0) += 1;   // the entry API
        ```

        `BTreeMap` keeps keys sorted (handy for printing). The **entry API** does insert-or-update in one lookup.
    '''),
    rread('Counting with entry', [
        line('let mut sold: BTreeMap<&str, u32> = BTreeMap::new();', ''),
        line('for p in ["turbo", "seat", "turbo"] { *sold.entry(p).or_insert(0) += 1; }', ''),
        line('println!("{:?}", sold);', '', ('What prints?', ['`{"seat": 1, "turbo": 2}`', '`{"turbo": 2, "seat": 1}`'], 0, '')),
    ], output='{"seat": 1, "turbo": 2}', uses=('std::collections::BTreeMap',)),
    teach('Ownership and maps', '''
        Inserting a `String` key moves it into the map. Looking up with `&str` works because `String` borrows as `str`. Iterate with `for (k, v) in &map`.
    '''),
    rread('Min per key', [
        line('let mut best: BTreeMap<&str, u32> = BTreeMap::new();', ''),
        line('for (d, t) in [("Ava", 58), ("Sam", 57), ("Ava", 56)] { let e = best.entry(d).or_insert(t); *e = (*e).min(t); }', ''),
        line('println!("{:?}", best);', '', ('What prints?', ['`{"Ava": 56, "Sam": 57}`', '`{"Ava": 58, "Sam": 57}`'], 0, '')),
    ], output='{"Ava": 56, "Sam": 57}', uses=('std::collections::BTreeMap',)),
    quiz(
        ('Which map keeps keys sorted?', ['BTreeMap', 'HashMap'], 0, ''),
        ('`map.get(k)` returns...', ['Option<&V>', 'V'], 0, ''),
    ),
    typealong('Word count', '''
        Input `rx7 s13 rx7 fd`, output:

        ```
        fd 1
        rx7 2
        s13 1
        ```
    ''', ['rs.hashmap', 'rs.input'], [
        walk('Read a line, count words with a BTreeMap and the entry API, print in order', '', '', RMAIN('let mut line = String::new();\nio::stdin().read_line(&mut line).unwrap();\nlet mut counts: BTreeMap<&str, u32> = BTreeMap::new();\nfor w in line.split_whitespace() {\n    *counts.entry(w).or_insert(0) += 1;\n}\nfor (w, c) in &counts {\n    println!("{w} {c}");\n}'), '',
             [out('words', 'fd 1\nrx7 2\ns13 1', stdin='rx7 s13 rx7 fd\n')]),
    ], start=rstart('std::collections::BTreeMap', 'std::io')),
    assignment('Price table', '''
        Build a `HashMap<&str, u32>` with turbo 900 and seat 300, then print `seat 300` using `get` and `wing missing` using `get(...).is_none()`.
    ''', ['Prints `seat 300` then `wing missing`'],
        rprog('', 'let mut prices: HashMap<&str, u32> = HashMap::new();\nprices.insert("turbo", 900);\nprices.insert("seat", 300);\nif let Some(p) = prices.get("seat") {\n    println!("seat {p}");\n}\nif prices.get("wing").is_none() {\n    println!("wing missing");\n}', ('std::collections::HashMap',)), ['rs.hashmap', 'rs.option'],
        [out('Prints `seat 300` then `wing missing`', 'seat 300\nwing missing')], ['get returns an Option.']),
], [('What does the entry API do?', 'Insert-or-update a key with a single lookup.')])

lesson(3, 'Sets and deques', 12, ['rs.sets'], [
    teach('More collections', '''
        - `HashSet<T>` / `BTreeSet<T>`: unique values, fast `contains`.
        - `VecDeque<T>`: queue / ring buffer (`push_back`, `pop_front`).
        - `BinaryHeap<T>`: always pop the largest (wrap in `Reverse` for smallest).

        `insert` on a set returns `false` if the value was already there.
    '''),
    rread('BTreeSet', [
        line('let names: BTreeSet<&str> = ["ava", "sam", "ava", "lee"].into_iter().collect();', ''),
        line('println!("{:?} {}", names, names.contains("sam"));', '', ('What prints?', ['`{"ava", "lee", "sam"} true`', '`["ava", "sam", "ava", "lee"] true`'], 0, '')),
    ], output='{"ava", "lee", "sam"} true', uses=('std::collections::BTreeSet',)),
    teach('Queues', '''
        A `VecDeque` makes a fixed-size history: push new samples at the back, pop old ones from the front.
    '''),
    rread('VecDeque history', [
        line('let mut hist: VecDeque<u32> = VecDeque::new();', ''),
        line('for rpm in [4000, 5000, 6000, 7000] { hist.push_back(rpm); if hist.len() > 3 { hist.pop_front(); } }', ''),
        line('println!("{:?}", hist);', '', ('What prints?', ['`[5000, 6000, 7000]`', '`[4000, 5000, 6000]`'], 0, '')),
    ], output='[5000, 6000, 7000]', uses=('std::collections::VecDeque',)),
    quiz(
        ('`set.insert(x)` returns false when...', ['x was already present', 'the set is full'], 0, ''),
        ('Best structure for a queue?', ['VecDeque', 'Vec with remove(0)'], 0, ''),
    ),
    typealong('First repeat', '''
        Input `4 8 1 8 4`, output:

        ```
        first repeat: 8
        ```
    ''', ['rs.sets', 'rs.input'], [
        walk('Read numbers and use a `HashSet` to find the first repeated one', '', '', RMAIN('let mut line = String::new();\nio::stdin().read_line(&mut line).unwrap();\nlet mut seen = HashSet::new();\nfor n in line.split_whitespace().map(|s| s.parse::<i32>().unwrap()) {\n    if !seen.insert(n) {\n        println!("first repeat: {n}");\n        return;\n    }\n}\nprintln!("no repeats");'), '',
             [out('repeat', 'first repeat: 8', stdin='4 8 1 8 4\n')]),
    ], start=rstart('std::collections::HashSet', 'std::io')),
    assignment('Unique visitors', '''
        Collect `["ava", "sam", "ava", "lee", "sam"]` into a `BTreeSet` and print the count and the set: `3 {"ava", "lee", "sam"}`.
    ''', ['Prints `3 {"ava", "lee", "sam"}`'],
        rprog('', 'let set: BTreeSet<&str> = ["ava", "sam", "ava", "lee", "sam"].into_iter().collect();\nprintln!("{} {:?}", set.len(), set);', ('std::collections::BTreeSet',)), ['rs.sets'],
        [out('Prints `3 {"ava", "lee", "sam"}`', '3 {"ava", "lee", "sam"}')], ['`collect()` into a BTreeSet.']),
], [('When use VecDeque?', 'For queues and ring buffers with cheap push/pop at both ends.')])
