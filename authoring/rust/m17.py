# Rust Module 17: foreign interfaces.
MOD[0] = 'rs-m17'

CONCEPTS.update({
    'rs.ffi-call': 'calling C functions with extern "C"',
    'rs.repr-c': '#[repr(C)] and C-compatible types',
    'rs.ffi-export': 'exporting Rust to other languages',
})

lesson(1, 'Calling C', 15, ['rs.ffi-call'], [
    teach('extern "C"', '''
        Rust can call any C library (OpenSSL, SQLite, game SDKs, OS APIs):

        ```rust
        unsafe extern "C" {
            fn abs(x: i32) -> i32;
            fn strlen(s: *const std::ffi::c_char) -> usize;
        }
        let n = unsafe { abs(-5) };
        ```

        Calls are `unsafe` because the compiler can't check the C side. Real projects generate bindings with **bindgen** and wrap them in a safe API.
    '''),
    rread('libc abs', [
        line('println!("{}", unsafe { abs(-42) });', '', ('What prints?', ['`42`', '`-42`'], 0, '')),
    ], output='42', pre=[line('unsafe extern "C" { fn abs(x: i32) -> i32; }', 'Declared, provided by the C library.')]),
    teach('Strings across the boundary', '''
        C strings are NUL-terminated bytes. `CString::new("RX-7")?` makes one; `.as_ptr()` passes it. `CStr::from_ptr(p)` reads one back. Rust `&str` is **not** NUL-terminated, so never pass it directly.
    '''),
    rread('CString and strlen', [
        line('let s = CString::new("Mazda RX-7").unwrap();', ''),
        line('println!("{}", unsafe { strlen(s.as_ptr()) });', '', ('What prints?', ['`10`', '`11`'], 0, 'strlen does not count the NUL.')),
    ], output='10', uses=('std::ffi::{c_char, CString}',), pre=[line('unsafe extern "C" { fn strlen(s: *const c_char) -> usize; }', '')]),
    quiz(
        ('Why are FFI calls unsafe?', ['The compiler can\'t verify the C side', 'They are slow'], 0, ''),
        ('How do you pass a Rust string to C?', ['Via CString::as_ptr()', 'Pass &str directly'], 0, ''),
    ),
    typealong('Safe wrapper', '''
        ```
        len("turbo") = 5
        abs(-9000) = 9000
        ```
    ''', ['rs.ffi-call', 'rs.safe-abstraction'], [
        walk('Declare `abs` and `strlen` in an `unsafe extern "C"` block', '', '', 'unsafe extern "C" {\n    fn abs(x: i32) -> i32;\n    fn strlen(s: *const c_char) -> usize;\n}', '',
             [pattern('extern', r'extern\s+"C"', 'Use extern "C".')]),
        walk('Write safe wrappers `fn c_len(s: &str) -> usize` and `fn c_abs(x: i32) -> i32`, then call them', '', '', 'fn c_len(s: &str) -> usize {\n    let c = CString::new(s).expect("no interior NUL");\n    // SAFETY: c is a valid NUL-terminated string for the duration of the call\n    unsafe { strlen(c.as_ptr()) }\n}\n\nfn c_abs(x: i32) -> i32 {\n    // SAFETY: abs has no preconditions for values other than i32::MIN\n    unsafe { abs(x) }\n}\n\n' + RMAIN('println!("len(\\"turbo\\") = {}", c_len("turbo"));\nprintln!("abs(-9000) = {}", c_abs(-9000));'), '',
             [out('ffi', 'len("turbo") = 5\nabs(-9000) = 9000')]),
    ], start=rstart('std::ffi::{c_char, CString}')),
    assignment('Call labs', '''
        Declare `fn labs(x: std::ffi::c_long) -> std::ffi::c_long;` in an extern block and print `unsafe { labs(-123) }`.
    ''', ['Prints `123`'],
        rprog('unsafe extern "C" {\n    fn labs(x: std::ffi::c_long) -> std::ffi::c_long;\n}', 'println!("{}", unsafe { labs(-123) });'), ['rs.ffi-call'],
        [out('Prints `123`', '123')], ['Same as abs.']),
], [('What tool generates Rust bindings for C headers?', 'bindgen.')])

lesson(2, 'C-compatible types', 12, ['rs.repr-c'], [
    teach('#[repr(C)]', '''
        Rust may reorder struct fields for efficiency. To share a struct with C (or a binary file format), fix the layout:

        ```rust
        #[repr(C)]
        struct Sample { rpm: u32, gear: u8, speed: f32 }
        ```

        Now fields are in declared order with C's padding rules. Use C types from `std::ffi` (`c_int`, `c_char`, `c_double`) in signatures.
    '''),
    rread('Layout', [
        line('println!("{} {}", std::mem::size_of::<Sample>(), std::mem::align_of::<Sample>());', '', ('What prints?', ['`12 4`', '`9 1`'], 0, 'u32 (4) + u8 (1) + 3 padding + f32 (4).')),
    ], output='12 4', pre=[line('#[repr(C)]', ''), line('#[allow(dead_code)] struct Sample { rpm: u32, gear: u8, speed: f32 }', '')]),
    teach('Callbacks', '''
        C APIs often take function pointers: `extern "C" fn on_event(code: c_int)`. A Rust function declared `extern "C"` has the C calling convention and can be passed as `Option<extern "C" fn(c_int)>`.
    '''),
    rread('extern "C" fn pointer', [
        line('let cb: extern "C" fn(i32) -> i32 = double;', ''),
        line('println!("{}", cb(21));', '', ('What prints?', ['`42`', '`21`'], 0, '')),
    ], output='42', pre=[line('extern "C" fn double(x: i32) -> i32 { x * 2 }', 'C calling convention.')]),
    quiz(
        ('What does #[repr(C)] guarantee?', ['C-compatible field order and padding', 'Faster code'], 0, ''),
        ('Function type with the C calling convention?', ['`extern "C" fn(...)`', '`fn(...)`'], 0, ''),
    ),
    typealong('qsort from C', '''
        ```
        sorted: [57, 58, 59, 61]
        ```
    ''', ['rs.repr-c', 'rs.ffi-call'], [
        walk('Declare libc `qsort` and write an `extern "C" fn cmp(a: *const c_void, b: *const c_void) -> c_int` comparing i32s', '', '',
             'unsafe extern "C" {\n    fn qsort(base: *mut c_void, n: usize, size: usize, cmp: extern "C" fn(*const c_void, *const c_void) -> c_int);\n}\n\nextern "C" fn cmp(a: *const c_void, b: *const c_void) -> c_int {\n    // SAFETY: qsort only passes pointers to elements of our i32 array\n    let (a, b) = unsafe { (*(a as *const i32), *(b as *const i32)) };\n    a.cmp(&b) as c_int\n}', '`Ordering as c_int` gives -1, 0 or 1.',
             [pattern('qsort', r'fn\s+qsort', 'Declare qsort.')]),
        walk('Sort `[61, 57, 59, 58]` with qsort and print', '', '', RMAIN('let mut laps = [61i32, 57, 59, 58];\n// SAFETY: base, count and element size describe laps exactly\nunsafe {\n    qsort(laps.as_mut_ptr() as *mut c_void, laps.len(), std::mem::size_of::<i32>(), cmp);\n}\nprintln!("sorted: {:?}", laps);'), 'In Rust you\'d just call laps.sort(); this shows real C interop.',
             [out('qsort', 'sorted: [57, 58, 59, 61]')]),
    ], start=rstart('std::ffi::{c_int, c_void}')),
    assignment('Struct size', '''
        Declare `#[repr(C)] struct Pair { a: u8, b: u32 }` (add `#[allow(dead_code)]`) and print `std::mem::size_of::<Pair>()`.
    ''', ['Prints `8`'],
        rprog('#[repr(C)]\n#[allow(dead_code)]\nstruct Pair {\n    a: u8,\n    b: u32,\n}', 'println!("{}", std::mem::size_of::<Pair>());'), ['rs.repr-c'],
        [out('Prints `8`', '8')], ['1 + 3 padding + 4.']),
], [('Why use #[repr(C)]?', 'To give a struct a predictable C-compatible layout.')])

lesson(3, 'Exporting Rust', 12, ['rs.ffi-export'], [
    teach('Rust as a library for others', '''
        Build a shared library other languages can load:

        ```rust
        #[unsafe(no_mangle)]
        pub extern "C" fn spintech_hp(rotors: u32, per_rotor: f64) -> f64 { ... }
        ```

        In Cargo.toml: `crate-type = ["cdylib"]`. Then C/C++ link it, Python loads it with `ctypes` (or use **PyO3** for native Python modules), C# with P/Invoke, Node with napi-rs. `#[no_mangle]` keeps the symbol name readable.
    '''),
    rread('An exported function', [
        line('println!("{}", spintech_hp(2, 127.5));', 'Callable from Rust too.', ('What prints?', ['`255`', '`127.5`'], 0, '')),
    ], output='255', pre=[line('#[unsafe(no_mangle)]', ''), line('pub extern "C" fn spintech_hp(rotors: u32, per_rotor: f64) -> f64 { rotors as f64 * per_rotor }', '')]),
    teach('Rules at the boundary', '''
        - Only C types cross: numbers, pointers, `#[repr(C)]` structs.
        - Never let a panic unwind into C: catch with `std::panic::catch_unwind` or return error codes.
        - Document who frees memory (provide `free_*` functions).
    '''),
    read('Python via ctypes (reference)', [
        line('import ctypes', ''),
        line('lib = ctypes.CDLL("./target/release/libspintech.so")', ''),
        line('lib.spintech_hp.restype = ctypes.c_double', ''),
        line('print(lib.spintech_hp(2, ctypes.c_double(127.5)))   # 255.0', ''),
    ], intro='Read along.'),
    quiz(
        ('What crate-type builds a C-loadable library?', ['cdylib', 'bin'], 0, ''),
        ('Why must panics not cross into C?', ['Unwinding into C is undefined behaviour', 'C has no strings'], 0, ''),
    ),
    typealong('Error codes at the boundary', '''
        ```
        ok: 255
        error code -1
        ```
    ''', ['rs.ffi-export', 'rs.repr-c'], [
        walk('Write `#[unsafe(no_mangle)] pub extern "C" fn hp(rotors: u32, per_rotor: f64, out: *mut f64) -> i32` returning -1 for invalid input (null `out` or 0 rotors), else writing the result and returning 0', '', '',
             '#[unsafe(no_mangle)]\npub extern "C" fn hp(rotors: u32, per_rotor: f64, out: *mut f64) -> i32 {\n    if out.is_null() || rotors == 0 {\n        return -1;\n    }\n    // SAFETY: out was checked for null; the caller provides a valid f64 slot\n    unsafe {\n        *out = rotors as f64 * per_rotor;\n    }\n    0\n}', 'Results come back through an out-pointer, status through the return code.',
             [pattern('export', r'pub\s+extern\s+"C"\s+fn\s+hp', 'Export hp.')]),
        walk('Call it like C would: valid, then with 0 rotors', '', '', RMAIN('let mut result = 0.0;\nif hp(2, 127.5, &mut result) == 0 {\n    println!("ok: {result}");\n}\nlet code = hp(0, 127.5, &mut result);\nprintln!("error code {code}");'), '',
             [out('codes', 'ok: 255\nerror code -1')]),
    ]),
    assignment('Exported add', '''
        Write `#[unsafe(no_mangle)] pub extern "C" fn add_laps(a: u32, b: u32) -> u32` and print `add_laps(58, 61)`.
    ''', ['Prints `119`'],
        rprog('#[unsafe(no_mangle)]\npub extern "C" fn add_laps(a: u32, b: u32) -> u32 {\n    a + b\n}', 'println!("{}", add_laps(58, 61));'), ['rs.ffi-export'],
        [out('Prints `119`', '119')], ['`#[unsafe(no_mangle)]` then `pub extern "C" fn`.']),
], [('How do Python apps use Rust code?', 'Via a cdylib loaded with ctypes, or a PyO3 native module.')])
