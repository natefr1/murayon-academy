# Rust Module 19: performance.
MOD[0] = 'rs-m19'

CONCEPTS.update({
    'rs.measure': 'measuring: release builds, Instant and complexity',
    'rs.alloc': 'avoiding allocations and clones',
    'rs.layout': 'cache-friendly data layout',
})

lesson(1, 'Measure first', 15, ['rs.measure'], [
    teach('Release builds and benchmarks', '''
        Debug builds can be 10-50× slower. Always measure `cargo build --release` (or `cargo run --release`).

        ```rust
        let t = std::time::Instant::now();
        work();
        println!("{:?}", t.elapsed());
        ```

        For real benchmarks use **criterion** (statistics, warm-up) and profilers (`perf`, `cargo flamegraph`, Tracy for games). Fix the algorithm before micro-tuning.
    '''),
    rread('Counting work', [
        line('let n: u64 = 1000;', ''),
        line('let mut ops = 0u64;', 'Counting gives the same answer on every machine.'),
        line('for i in 0..n { for _ in (i + 1)..n { ops += 1; } }', 'All pairs: O(n²).'),
        line('println!("{ops}");', '', ('What prints?', ['`499500`', '`1000`'], 0, '')),
    ], output='499500'),
    teach('Instant', '''
        `Instant` is monotonic (never jumps with clock changes). `std::hint::black_box(x)` stops the optimiser deleting code whose result you ignore in a quick timing.
    '''),
    rread('Timing', [
        line('let t = Instant::now();', ''),
        line('let s: u64 = (0..1000u64).map(black_box).sum();', ''),
        line('println!("{} {}", s, t.elapsed().as_nanos() < u128::MAX);', 'Real durations vary; this just shows the API.'),
    ], output='499500 true', uses=('std::hint::black_box', 'std::time::Instant')),
    quiz(
        ('Which build should you benchmark?', ['--release', 'debug'], 0, ''),
        ('Best crate for statistically sound benchmarks?', ['criterion', 'serde'], 0, ''),
    ),
    typealong('O(n²) vs O(n)', '''
        ```
        slow: dup=true ops=19900
        fast: dup=true ops=200
        ```
    ''', ['rs.measure', 'rs.sets'], [
        walk('Write `fn slow_dup(v: &[u32], ops: &mut u64) -> bool` checking all pairs', '', '', 'fn slow_dup(v: &[u32], ops: &mut u64) -> bool {\n    let mut found = false;\n    for i in 0..v.len() {\n        for j in (i + 1)..v.len() {\n            *ops += 1;\n            if v[i] == v[j] {\n                found = true;\n            }\n        }\n    }\n    found\n}', '',
             [pattern('slow', r'fn\s+slow_dup', 'Write slow_dup.')]),
        walk('Write `fn fast_dup` with a HashSet and compare on 200 numbers with one duplicate', '', '', 'fn fast_dup(v: &[u32], ops: &mut u64) -> bool {\n    let mut seen = HashSet::new();\n    let mut found = false;\n    for &x in v {\n        *ops += 1;\n        if !seen.insert(x) {\n            found = true;\n        }\n    }\n    found\n}\n\n' + RMAIN('let mut v: Vec<u32> = (0..200).collect();\nv[199] = 5;\nlet (mut a, mut b) = (0, 0);\nlet d1 = slow_dup(&v, &mut a);\nlet d2 = fast_dup(&v, &mut b);\nprintln!("slow: dup={d1} ops={a}");\nprintln!("fast: dup={d2} ops={b}");'), '',
             [out('ops', 'slow: dup=true ops=19900\nfast: dup=true ops=200')]),
    ], start=rstart('std::collections::HashSet')),
    assignment('Binary search steps', '''
        Write `fn steps(v: &[u32], target: u32) -> u32` counting binary-search iterations. For `0..1024` and target 1023, print `11`.
    ''', ['Prints `11`'],
        rprog('fn steps(v: &[u32], target: u32) -> u32 {\n    let (mut lo, mut hi) = (0i64, v.len() as i64 - 1);\n    let mut n = 0;\n    while lo <= hi {\n        n += 1;\n        let mid = ((lo + hi) / 2) as usize;\n        if v[mid] == target {\n            break;\n        }\n        if v[mid] < target {\n            lo = mid as i64 + 1;\n        } else {\n            hi = mid as i64 - 1;\n        }\n    }\n    n\n}', 'let v: Vec<u32> = (0..1024).collect();\nprintln!("{}", steps(&v, 1023));'), ['rs.measure'],
        [out('Prints `11`', '11')], ['Signed bounds avoid underflow.']),
], [('First rule of optimisation?', 'Measure a release build, then fix the algorithm.')])

lesson(2, 'Allocations and clones', 15, ['rs.alloc'], [
    teach('Hidden costs', '''
        - `Vec::with_capacity(n)` / `String::with_capacity(n)` avoid repeated growth.
        - Borrow (`&str`, `&[T]`) instead of cloning.
        - Reuse buffers: `buf.clear()` keeps capacity.
        - `Cow<str>` returns borrowed data when nothing changed, owned only when needed.
        - Avoid `format!` in hot loops; `write!` into an existing String.
    '''),
    rread('with_capacity', [
        line('let mut v: Vec<u32> = Vec::with_capacity(1000);', ''),
        line('let cap = v.capacity();', ''),
        line('for i in 0..1000 { v.push(i); }', ''),
        line('println!("{}", v.capacity() == cap);', 'No reallocation happened.', ('What prints?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    teach('Counting growth', '''
        A Vec doubles its capacity when full, so pushing 1000 items one by one reallocates about 10 times; each reallocation copies everything.
    '''),
    rread('Cow', [
        line('println!("{} {}", clean("RX-7"), clean("RX 7"));', '', ('What prints?', ['`RX-7 RX-7`', '`RX-7 RX 7`'], 0, '')),
    ], output='RX-7 RX-7', uses=('std::borrow::Cow',), pre=[line("fn clean(s: &str) -> Cow<'_, str> { if s.contains(' ') { Cow::Owned(s.replace(' ', \"-\")) } else { Cow::Borrowed(s) } }", 'Allocates only when a change is needed.')]),
    quiz(
        ('What does `buf.clear()` keep?', ['The allocated capacity', 'The elements'], 0, ''),
        ('When does Cow allocate?', ['Only when it needs an owned, changed value', 'Always'], 0, ''),
    ),
    typealong('Counting reallocations', '''
        ```
        without capacity: 9 growths
        with capacity: 0 growths
        ```
    ''', ['rs.alloc', 'rs.vec'], [
        walk('Write `fn growths(reserve: bool) -> u32` pushing 1000 items and counting capacity changes', '', '', 'fn growths(reserve: bool) -> u32 {\n    let mut v: Vec<u32> = if reserve { Vec::with_capacity(1000) } else { Vec::new() };\n    let mut cap = v.capacity();\n    let mut n = 0;\n    for i in 0..1000 {\n        v.push(i);\n        if v.capacity() != cap {\n            n += 1;\n            cap = v.capacity();\n        }\n    }\n    n\n}', '',
             [pattern('fn', r'fn\s+growths', 'Write growths.')]),
        walk('Print both', 'Rust\'s Vec starts at 4 then doubles: 4, 8, … 1024.', '', RMAIN('println!("without capacity: {} growths", growths(false));\nprintln!("with capacity: {} growths", growths(true));'), '',
             [out('growth', 'without capacity: 9 growths\nwith capacity: 0 growths')]),
    ]),
    assignment('Reuse a buffer', '''
        Create `let mut buf = String::with_capacity(64);`. In a loop over `["58", "61", "57"]`, `clear()` it, `push_str("lap ")`, `push_str(t)`, and print it. Then print whether the capacity is still at least 64 (`true`).
    ''', ['Prints the three lines then `true`'],
        rprog('', 'let mut buf = String::with_capacity(64);\nfor t in ["58", "61", "57"] {\n    buf.clear();\n    buf.push_str("lap ");\n    buf.push_str(t);\n    println!("{buf}");\n}\nprintln!("{}", buf.capacity() >= 64);'), ['rs.alloc'],
        [out('Prints the three lines then `true`', 'lap 58\nlap 61\nlap 57\ntrue')], ['clear keeps capacity.']),
], [('Why use with_capacity?', 'To allocate once instead of growing repeatedly.')])

lesson(3, 'Data layout', 15, ['rs.layout'], [
    teach('Memory is the bottleneck', '''
        CPUs fetch memory in 64-byte cache lines. Sequential access over contiguous data is fast; pointer chasing (linked lists, `Vec<Box<T>>`) is slow.

        - Prefer `Vec<T>` of values over `Vec<Box<T>>`.
        - **Struct of arrays** (separate `Vec<f32>` for x, y, z) when a hot loop touches only some fields.
        - Iterate 2D data row by row.
        - Smaller types (`f32`, `u16`) fit more per cache line.
    '''),
    rread('Sizes', [
        line('println!("{} vs {}", std::mem::size_of::<Particle>(), std::mem::size_of::<f32>() * 3);', 'A position-only loop loads 48 bytes per particle with AoS, 12 with SoA.', ('What prints?', ['`48 vs 12`', '`12 vs 48`'], 0, '')),
    ], output='48 vs 12', pre=[line('#[allow(dead_code)] struct Particle { pos: [f32; 3], vel: [f32; 3], color: [f32; 4], life: f32, size: f32 }', '12 floats.')]),
    teach('Let the compiler vectorise', '''
        Simple loops over slices (`for (a, b) in xs.iter_mut().zip(vs)`) compile to SIMD instructions in release builds. Bounds checks often disappear when iterating instead of indexing.
    '''),
    rread('Row-major', [
        line('let w = 4;', ''),
        line('let grid: Vec<u32> = (1..=12).collect();', '3 rows × 4 columns, stored row after row.'),
        line('let row1: u32 = grid[w..2 * w].iter().sum();', ''),
        line('println!("{row1}");', '', ('What prints?', ['`26`', '`15`'], 0, '5+6+7+8.')),
    ], output='26'),
    quiz(
        ('Faster to iterate?', ['Vec<T>', 'Vec<Box<T>>'], 0, ''),
        ('SoA helps when...', ['a hot loop uses only a few fields of many objects', 'objects are used whole'], 0, ''),
    ),
    typealong('SoA particles', '''
        ```
        1000 particles, mean x 1.5
        ```
    ''', ['rs.layout', 'rs.structs', 'rs.iterators'], [
        walk('Write `struct Particles { x: Vec<f32>, vx: Vec<f32> }` with `add` and `step(dt)` using `iter_mut().zip`', '', '', 'struct Particles {\n    x: Vec<f32>,\n    vx: Vec<f32>,\n}\n\nimpl Particles {\n    fn add(&mut self, x: f32, vx: f32) {\n        self.x.push(x);\n        self.vx.push(vx);\n    }\n\n    fn step(&mut self, dt: f32) {\n        for (x, v) in self.x.iter_mut().zip(&self.vx) {\n            *x += v * dt;\n        }\n    }\n}', '',
             [pattern('soa', r'x\s*:\s*Vec\s*<\s*f32\s*>\s*,\s*vx\s*:\s*Vec\s*<\s*f32\s*>', 'One Vec per field.')]),
        walk('Add 1000 particles, step 3 times by 0.5, print the mean x', '', '', RMAIN('let mut p = Particles { x: Vec::with_capacity(1000), vx: Vec::with_capacity(1000) };\nfor _ in 0..1000 {\n    p.add(0.0, 1.0);\n}\nfor _ in 0..3 {\n    p.step(0.5);\n}\nlet mean = p.x.iter().sum::<f32>() / p.x.len() as f32;\nprintln!("{} particles, mean x {}", p.x.len(), mean);'), '',
             [out('soa', '1000 particles, mean x 1.5')]),
    ]),
    assignment('Row sums', '''
        Store a 3×4 grid `1..=12` in one `Vec<u32>` (row-major) and print each row's sum on one line: `10 26 42`.
    ''', ['Prints `10 26 42`'],
        rprog('', 'let w = 4;\nlet grid: Vec<u32> = (1..=12).collect();\nlet sums: Vec<String> = grid.chunks(w).map(|r| r.iter().sum::<u32>().to_string()).collect();\nprintln!("{}", sums.join(" "));'), ['rs.layout'],
        [out('Prints `10 26 42`', '10 26 42')], ['`chunks(w)` gives rows.']),
], [('Why prefer contiguous data?', 'Sequential memory access uses CPU caches efficiently.')])
