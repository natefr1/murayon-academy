# Rust Module 16: unsafe Rust.
MOD[0] = 'rs-m16'

CONCEPTS.update({
    'rs.raw-ptr': 'raw pointers and unsafe blocks',
    'rs.unsafe-contract': 'unsafe functions and safety contracts',
    'rs.safe-abstraction': 'safe abstractions over unsafe code',
})

lesson(1, 'Raw pointers', 15, ['rs.raw-ptr'], [
    teach('Opting out of some checks', '''
        `unsafe` unlocks five abilities, chiefly **dereferencing raw pointers** (`*const T`, `*mut T`) and calling unsafe functions. Everything else (borrow checking, types) still applies.

        ```rust
        let mut hp = 255;
        let p = &mut hp as *mut i32;     // creating raw pointers is safe
        unsafe { *p += 50; }             // dereferencing is not
        ```

        `unsafe` means "I, the programmer, guarantee this is valid". Used for FFI, hardware, and high-performance data structures.
    '''),
    rread('Dereferencing', [
        line('let mut hp = 255;', ''),
        line('let p = &mut hp as *mut i32;', ''),
        line('unsafe { *p += 50; }', ''),
        line('println!("{hp}");', '', ('What prints?', ['`305`', '`255`'], 0, '')),
    ], output='305'),
    teach('What can go wrong', '''
        Raw pointers can be null, dangling or misaligned, and can alias mutable data: all **undefined behaviour** if dereferenced wrongly. Tools: `cargo miri test` detects UB in unsafe code.
    '''),
    rread('Pointer arithmetic', [
        line('let laps = [58, 61, 57];', ''),
        line('let p = laps.as_ptr();', ''),
        line('let third = unsafe { *p.add(2) };', '`add` moves by whole elements; staying in bounds is your job.'),
        line('println!("{third}");', '', ('What prints?', ['`57`', '`61`'], 0, '')),
    ], output='57'),
    quiz(
        ('Is creating a raw pointer unsafe?', ['No, dereferencing is', 'Yes'], 0, ''),
        ('Does unsafe turn off the borrow checker?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Swap through pointers', '''
        ```
        57 58
        ```
    ''', ['rs.raw-ptr'], [
        walk('In main, take two `*mut i32` to `a` and `b` and swap via `std::ptr::swap` inside unsafe', '', '', RMAIN('let mut a = 58;\nlet mut b = 57;\nlet pa = &mut a as *mut i32;\nlet pb = &mut b as *mut i32;\nunsafe {\n    std::ptr::swap(pa, pb);\n}\nprintln!("{a} {b}");'), 'Safe code would just use std::mem::swap(&mut a, &mut b).',
             [out('swap', '57 58')]),
    ]),
    assignment('Read via pointer', '''
        Get `as_ptr()` of `[6500, 9000, 7200]` and print the second element read with `unsafe { *p.add(1) }`.
    ''', ['Prints `9000`', 'Uses unsafe'],
        rprog('', 'let rpm = [6500, 9000, 7200];\nlet p = rpm.as_ptr();\nlet second = unsafe { *p.add(1) };\nprintln!("{second}");'), ['rs.raw-ptr'],
        [out('Prints `9000`', '9000'), pattern('Uses unsafe', r'unsafe\s*\{', 'Wrap the dereference in unsafe.')], ['`p.add(1)`.']),
], [('What does unsafe let you do?', 'Dereference raw pointers and call unsafe functions, among a few other things.')])

lesson(2, 'Safety contracts', 12, ['rs.unsafe-contract'], [
    teach('Document the promise', '''
        An `unsafe fn` has preconditions the compiler can't check. Write them in a `# Safety` doc section; callers must uphold them:

        ```rust
        /// # Safety
        /// `i` must be less than `v.len()`.
        unsafe fn get_fast(v: &[u32], i: usize) -> u32 {
            unsafe { *v.get_unchecked(i) }
        }
        ```

        Every `unsafe { }` block should have a `// SAFETY:` comment explaining why it's sound.
    '''),
    rread('Calling an unsafe fn', [
        line('let v = [58, 61, 57];', ''),
        line('// SAFETY: 2 < v.len()', ''),
        line('println!("{}", unsafe { get_fast(&v, 2) });', '', ('What prints?', ['`57`', 'UB'], 0, '')),
    ], output='57', pre=[line('/// # Safety', ''), line('/// `i` must be less than `v.len()`.', ''), line('unsafe fn get_fast(v: &[u32], i: usize) -> u32 { unsafe { *v.get_unchecked(i) } }', '`get_unchecked` skips the bounds check.')]),
    teach('Keep unsafe tiny', '''
        The smaller the unsafe region, the easier the audit. Most projects never need it; libraries like `std` use it internally so you don't have to.
    '''),
    rread('Checked wrapper', [
        line('println!("{:?} {:?}", safe_get(&[1, 2, 3], 1), safe_get(&[1, 2, 3], 9));', '', ('What prints?', ['`Some(2) None`', 'A crash'], 0, '')),
    ], output='Some(2) None', pre=[line('fn safe_get(v: &[u32], i: usize) -> Option<u32> { if i < v.len() { Some(unsafe { *v.get_unchecked(i) }) } else { None } }', 'The check makes the unsafe call sound.')]),
    quiz(
        ('Where do you document an unsafe fn\'s requirements?', ['A `# Safety` doc section', 'Nowhere'], 0, ''),
        ('Who must guarantee an unsafe fn\'s preconditions?', ['The caller', 'The compiler'], 0, ''),
    ),
    typealong('Fast sum with contract', '''
        ```
        sum of first 3: 176
        ```
    ''', ['rs.unsafe-contract', 'rs.raw-ptr'], [
        walk('Write `/// # Safety` documented `unsafe fn sum_first(v: &[u32], n: usize) -> u32` using `get_unchecked`', '', '', '/// Sums the first `n` elements without bounds checks.\n///\n/// # Safety\n/// `n` must be at most `v.len()`.\nunsafe fn sum_first(v: &[u32], n: usize) -> u32 {\n    let mut s = 0;\n    for i in 0..n {\n        s += unsafe { *v.get_unchecked(i) };\n    }\n    s\n}', '',
             [pattern('safety', r'#\s*Safety', 'Add a # Safety section.')]),
        walk('Call it with a SAFETY comment', '', '', RMAIN('let laps = [58, 61, 57, 59];\n// SAFETY: 3 <= laps.len()\nlet s = unsafe { sum_first(&laps, 3) };\nprintln!("sum of first 3: {s}");'), '',
             [out('sum', 'sum of first 3: 176')]),
    ]),
    assignment('Unchecked first', '''
        Write `/// # Safety` documented `unsafe fn first(v: &[i32]) -> i32` (v must be non-empty) using `get_unchecked(0)`, and print `unsafe { first(&[7, 8]) }`.
    ''', ['Prints `7`', 'Documents safety'],
        rprog('/// # Safety\n/// `v` must not be empty.\nunsafe fn first(v: &[i32]) -> i32 {\n    unsafe { *v.get_unchecked(0) }\n}', '// SAFETY: the slice has two elements\nprintln!("{}", unsafe { first(&[7, 8]) });'), ['rs.unsafe-contract'],
        [out('Prints `7`', '7'), pattern('Documents safety', r'#\s*Safety', 'Add a # Safety section.')], ['Same pattern as sum_first.']),
], [('What should every unsafe block carry?', 'A SAFETY comment explaining why it is sound.')])

lesson(3, 'Safe abstractions', 15, ['rs.safe-abstraction'], [
    teach('Wrap unsafe in a safe API', '''
        The goal: a **safe** function or type whose public interface makes misuse impossible, with a small audited unsafe core. `Vec`, `String` and `Mutex` are built exactly this way.

        ```rust
        pub fn split_halves(v: &mut [u32]) -> (&mut [u32], &mut [u32]) {
            let mid = v.len() / 2;
            v.split_at_mut(mid)       // std's safe API over unsafe pointer code
        }
        ```
    '''),
    rread('split_at_mut', [
        line('let mut laps = [58, 61, 57, 59];', ''),
        line('let (a, b) = laps.split_at_mut(2);', 'Two non-overlapping &mut slices: safe.'),
        line('a[0] += 5; b[0] += 5;', ''),
        line('println!("{:?}", laps);', '', ('What prints?', ['`[63, 61, 62, 59]`', 'A compile error'], 0, '')),
    ], output='[63, 61, 62, 59]'),
    teach('Invariants', '''
        A safe wrapper keeps an **invariant** (e.g. "len ≤ capacity") in private fields. Because outsiders can't touch the fields, the unsafe code can rely on it.
    '''),
    rread('Fixed buffer with invariant', [
        line('let mut b = Buf { data: [0; 4], len: 0 };', ''),
        line('b.push(58); b.push(61);', ''),
        line('println!("{:?}", b.as_slice());', '', ('What prints?', ['`[58, 61]`', '`[58, 61, 0, 0]`'], 0, '')),
    ], output='[58, 61]', pre=[line('struct Buf { data: [u32; 4], len: usize }', 'Invariant: len <= 4.'),
                              line('impl Buf {', ''),
                              line('    fn push(&mut self, x: u32) { if self.len < 4 { self.data[self.len] = x; self.len += 1; } }', 'Keeps the invariant.'),
                              line('    fn as_slice(&self) -> &[u32] { unsafe { self.data.get_unchecked(..self.len) } }', 'Sound because len <= 4 always.'),
                              line('}', '')]),
    quiz(
        ('Goal when using unsafe?', ['Expose a safe API around a small audited core', 'Use it everywhere for speed'], 0, ''),
        ('Why keep invariant fields private?', ['So outside code can\'t break what unsafe code relies on', 'Style'], 0, ''),
    ),
    typealong('Stack buffer', '''
        ```
        [6500, 7200, 9000]
        full: true
        ```
    ''', ['rs.safe-abstraction', 'rs.unsafe-contract', 'rs.structs'], [
        walk('Write `struct Stack3 { data: [u32; 3], len: usize }` with `new`, `push -> bool` and `as_slice` (unsafe `get_unchecked` justified by the invariant)', '', '',
             'struct Stack3 {\n    data: [u32; 3],\n    len: usize,\n}\n\nimpl Stack3 {\n    fn new() -> Self {\n        Stack3 { data: [0; 3], len: 0 }\n    }\n\n    fn push(&mut self, x: u32) -> bool {\n        if self.len == 3 {\n            return false;\n        }\n        self.data[self.len] = x;\n        self.len += 1;\n        true\n    }\n\n    fn as_slice(&self) -> &[u32] {\n        // SAFETY: push never lets len exceed 3\n        unsafe { self.data.get_unchecked(..self.len) }\n    }\n}', '',
             [pattern('safe', r'SAFETY', 'Justify the unsafe block.')]),
        walk('Push four values (the last is refused) and print', '', '', RMAIN('let mut s = Stack3::new();\nfor rpm in [6500, 7200, 9000] {\n    s.push(rpm);\n}\nlet accepted = s.push(9500);\nprintln!("{:?}", s.as_slice());\nprintln!("full: {}", !accepted);'), '',
             [out('stack', '[6500, 7200, 9000]\nfull: true')]),
    ]),
    assignment('Split and tune', '''
        Use `split_at_mut(1)` on `[255, 205]` to add 50 to the first half's element and 20 to the second's, then print `[305, 225]`.
    ''', ['Prints `[305, 225]`'],
        rprog('', 'let mut hp = [255, 205];\nlet (a, b) = hp.split_at_mut(1);\na[0] += 50;\nb[0] += 20;\nprintln!("{:?}", hp);'), ['rs.safe-abstraction'],
        [out('Prints `[305, 225]`', '[305, 225]')], ['Two disjoint &mut slices.']),
], [('How is Vec safe despite using unsafe inside?', 'Its public API maintains invariants that the unsafe core relies on.')])
