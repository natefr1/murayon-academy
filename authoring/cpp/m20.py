# C++ Module 20: debugging.
MOD[0] = 'cpp-m20'

CONCEPTS.update({
    'cpp.ub': 'undefined behaviour and common crashes',
    'cpp.sanitizers': 'sanitizers and debuggers',
    'cpp.invariants': 'checking invariants and debug logging',
})

lesson(1, 'Undefined behaviour', 15, ['cpp.ub'], [
    teach('When anything can happen', '''
        **Undefined behaviour** (UB) means the language makes no promises: it may work today, crash tomorrow, or be "optimised" into nonsense. The usual suspects:

        - Reading past an array's end (buffer overflow).
        - Using memory after `delete` (dangling pointer) or deleting twice.
        - Dereferencing `nullptr`.
        - Uninitialised variables.
        - Signed integer overflow (`INT_MAX + 1`).
        - Data races.

        A **segmentation fault** is the OS stopping you touching memory you don't own: almost always one of these.
    '''),
    cread('Safe alternatives', [
        line('std::vector<int> v{1, 2, 3};', ''),
        line('try { v.at(3); } catch (const std::out_of_range&) { std::cout << "caught overflow\\n"; }', '`v[3]` would be UB; `at` checks.'),
        line('int x{};', '`{}` zero-initialises: never read garbage.'),
        line('std::cout << x << "\\n";', '', ('Second line?', ['`0`', 'Garbage'], 0, '')),
    ], output='caught overflow\n0', inc=('iostream', 'stdexcept', 'vector')),
    teach('Overflow', '''
        Signed overflow is UB; unsigned wraps around. Use a wider type (`long long`) or check before adding: `if (a > INT_MAX - b) ...`.
    '''),
    cread('Checking before adding', [
        line('int a = std::numeric_limits<int>::max(), b = 1;', ''),
        line('if (a > std::numeric_limits<int>::max() - b) std::cout << "would overflow\\n";', ''),
        line('else std::cout << a + b << "\\n";', '', ('What prints?', ['`would overflow`', '`-2147483648`'], 0, '')),
    ], output='would overflow', inc=('iostream', 'limits')),
    quiz(
        ('Which is UB?', ['Reading past the end of an array', 'Calling v.at(i) out of range'], 0, 'at() throws, which is defined behaviour.'),
        ('Unsigned overflow...', ['wraps around (defined)', 'is UB'], 0, ''),
    ),
    typealong('Fixing three bugs', '''
        ```
        last lap 57
        total 176
        best 57
        ```
    ''', ['cpp.ub', 'cpp.vector'], [
        walk('Write `int lastLap(const std::vector<int>& v)` that correctly uses `v.size() - 1` (not `v.size()`) and handles empty with 0', 'The classic off-by-one.', '',
             'int lastLap(const std::vector<int>& v) {\n    if (v.empty()) return 0;\n    return v[v.size() - 1];\n}', '',
             [pattern('last', r'v\.size\(\)\s*-\s*1', 'Index with size() - 1.')]),
        walk('Write `int total(const std::vector<int>& v)` with an initialised accumulator', 'An uninitialised `int t;` is UB.', '',
             'int total(const std::vector<int>& v) {\n    int t = 0;\n    for (int x : v) t += x;\n    return t;\n}', '',
             [pattern('init', r'int\s+t\s*=\s*0', 'Initialise t to 0.')]),
        walk('Write `int best(const std::vector<int>& v)` returning a value (not a reference to a local); print all three for `{58, 61, 57}`', '', '',
             'int best(const std::vector<int>& v) {\n    int b = v[0];\n    for (int x : v) {\n        if (x < b) b = x;\n    }\n    return b;\n}\n\n' + MAIN('std::vector<int> laps{58, 61, 57};\nstd::cout << "last lap " << lastLap(laps) << "\\n";\nstd::cout << "total " << total(laps) << "\\n";\nstd::cout << "best " << best(laps) << "\\n";'), '',
             [out('fixed', 'last lap 57\ntotal 176\nbest 57')]),
    ], start=head('iostream', 'vector')),
    assignment('Safe get', '''
        Write `int safeGet(const std::vector<int>& v, std::size_t i, int fallback)` that returns `fallback` instead of reading out of bounds. Print `safeGet({1, 2, 3}, 1, -1)` and `safeGet({1, 2, 3}, 9, -1)`.
    ''', ['Prints `2` then `-1`'],
        prog('int safeGet(const std::vector<int>& v, std::size_t i, int fallback) {\n    return i < v.size() ? v[i] : fallback;\n}\n\n' + MAIN('std::cout << safeGet({1, 2, 3}, 1, -1) << "\\n" << safeGet({1, 2, 3}, 9, -1) << "\\n";'), ('iostream', 'vector')),
        ['cpp.ub', 'cpp.vector'], [out('Prints `2` then `-1`', '2\n-1')], ['Compare i with size().']),
], [('What is undefined behaviour?', 'Code the language gives no guarantees for: it may do anything.')])

lesson(2, 'Sanitizers and debuggers', 15, ['cpp.sanitizers'], [
    teach('Let tools find the bug', '''
        Compile a debug build with **sanitizers** and run your tests:

        ```text
        g++ -std=c++20 -g -fsanitize=address,undefined main.cpp -o app
        g++ -std=c++20 -g -fsanitize=thread main.cpp -o app   # data races
        ```

        AddressSanitizer reports overflows, use-after-free and leaks **at the exact line**, with a stack trace. On Windows, Visual Studio supports `/fsanitize=address`.
    '''),
    read('An ASan report (abridged)', [
        line('ERROR: AddressSanitizer: heap-buffer-overflow on address 0x602000000014', 'What went wrong.'),
        line('READ of size 4 at 0x602000000014 thread T0', ''),
        line('    #0 0x401234 in average(std::vector<int> const&) main.cpp:9', 'Where: file and line.'),
        line('    #1 0x401456 in main main.cpp:15', 'Who called it.'),
    ], intro='Read along.'),
    teach('Debuggers', '''
        `gdb ./app` (or the VS / VS Code debugger): set a **breakpoint** (`break main.cpp:9`), `run`, `print v.size()`, step with `next`/`step`, and `bt` for a backtrace after a crash. Build with `-g` so the debugger knows names and lines.
    '''),
    read('A gdb session', [
        line('$ gdb ./app', ''),
        line('(gdb) break main.cpp:9', 'Pause at line 9.'),
        line('(gdb) run', ''),
        line('(gdb) print i', 'Inspect a variable.'),
        line('(gdb) next', 'Run one line.'),
        line('(gdb) bt', 'Backtrace: the call stack.'),
    ], intro='Read along.'),
    quiz(
        ('Which sanitizer finds use-after-free?', ['AddressSanitizer', 'ThreadSanitizer'], 0, ''),
        ('What flag adds debug info?', ['`-g`', '`-O3`'], 0, ''),
        ('`bt` in gdb shows...', ['the call stack', 'the build time'], 0, ''),
    ),
    typealong('Instrumented binary search', '''
        ```
        lo=0 hi=6 mid=3
        lo=4 hi=6 mid=5
        found at 5
        ```
    ''', ['cpp.sanitizers', 'cpp.vector'], [
        walk('Write `int find(const std::vector<int>& v, int target)` printing `lo hi mid` each iteration (poor man\'s debugger), returning the index or -1', 'Trace output shows exactly how the search moves.', '',
             'int find(const std::vector<int>& v, int target) {\n    int lo = 0, hi = static_cast<int>(v.size()) - 1;\n    while (lo <= hi) {\n        int mid = lo + (hi - lo) / 2;\n        std::cout << "lo=" << lo << " hi=" << hi << " mid=" << mid << "\\n";\n        if (v[mid] == target) return mid;\n        if (v[mid] < target) lo = mid + 1;\n        else hi = mid - 1;\n    }\n    return -1;\n}', '',
             [pattern('trace', r'"lo="', 'Print lo, hi and mid.')]),
        walk('Search `{2, 4, 6, 8, 10, 12, 14}` for 12 and print the result', '', '', MAIN('std::vector<int> v{2, 4, 6, 8, 10, 12, 14};\nint at = find(v, 12);\nstd::cout << "found at " << at << "\\n";'), '',
             [out('trace', 'lo=0 hi=6 mid=3\nlo=4 hi=6 mid=5\nfound at 5')]),
    ], start=head('iostream', 'vector')),
    assignment('Trace a loop', '''
        Print a trace line `i=N sum=S` for each step of summing 1..3, then `done 6`.
    ''', ['Prints the three trace lines then `done 6`'],
        prog(MAIN('int sum = 0;\nfor (int i = 1; i <= 3; ++i) {\n    sum += i;\n    std::cout << "i=" << i << " sum=" << sum << "\\n";\n}\nstd::cout << "done " << sum << "\\n";')), ['cpp.sanitizers'],
        [out('Prints the three trace lines then `done 6`', 'i=1 sum=1\ni=2 sum=3\ni=3 sum=6\ndone 6')], ['Print after adding.']),
], [('What does AddressSanitizer catch?', 'Buffer overflows, use-after-free and leaks, at the exact line.')])

lesson(3, 'Invariants and logging', 12, ['cpp.invariants'], [
    teach('Fail close to the cause', '''
        A bug found far from its cause is expensive. Check **invariants** where they must hold:

        ```cpp
        void Tank::burn(double l) {
            assert(l >= 0 && "burn amount must be non-negative");
            level = std::max(0.0, level - l);
            assert(level >= 0 && level <= capacity);
        }
        ```

        Use `std::cerr` (unbuffered, separate from normal output) for debug logs, and guard noisy logs behind a debug flag.
    '''),
    cread('Checked class', [
        line('Tank t;', ''),
        line('t.fill(80);', ''),
        line('std::cout << t.level << "\\n";', 'fill() clamps, and the assert confirms the invariant.', ('What prints?', ['`60`', '`80`'], 0, '')),
    ], output='60', inc=('algorithm', 'cassert', 'iostream'),
       pre=[line('struct Tank {', ''), line('    double level = 0, capacity = 60;', ''), line('    void fill(double l) { assert(l >= 0); level = std::min(capacity, level + l); assert(level <= capacity); }', ''), line('};', '')]),
    teach('Bisecting', '''
        When something broke "recently", `git bisect` binary-searches your history for the first bad commit. Combined with a test that reproduces the bug, it finds the cause in a handful of builds.
    '''),
    read('git bisect', [
        line('git bisect start', ''),
        line('git bisect bad              # current commit is broken', ''),
        line('git bisect good v0.4.0      # this tag worked', ''),
        line('# build + test, then: git bisect good / git bisect bad ... until it names the commit', ''),
        line('git bisect reset', ''),
    ], intro='Read along.'),
    quiz(
        ('Where should debug logs go?', ['std::cerr', 'Mixed into normal output'], 0, ''),
        ('What does git bisect find?', ['The first bad commit', 'Merge conflicts'], 0, ''),
    ),
    typealong('Self-checking ring buffer', '''
        ```
        size 3 ok
        ```
    ''', ['cpp.invariants', 'cpp.class', 'cpp.array'], [
        walk('Write `class Ring3` with `std::array<int, 3> data`, `std::size_t count`, `push`, and a private `check()` asserting `count <= 3`, called at the end of push', '', '',
             'class Ring3 {\n    std::array<int, 3> data{};\n    std::size_t next = 0, count = 0;\n    void check() const { assert(count <= data.size() && next < data.size()); }\npublic:\n    void push(int x) {\n        data[next] = x;\n        next = (next + 1) % data.size();\n        if (count < data.size()) ++count;\n        check();\n    }\n    std::size_t size() const { return count; }\n};', '',
             [pattern('check', r'assert\s*\(', 'Assert the invariant.')]),
        walk('Push 5 values and print `size N ok`', '', '', MAIN('Ring3 r;\nfor (int i = 0; i < 5; ++i) r.push(i);\nstd::cout << "size " << r.size() << " ok\\n";'), '',
             [out('ring', 'size 3 ok')]),
    ], start=head('array', 'cassert', 'iostream')),
    assignment('Checked percent', '''
        Write `int percent(int part, int whole)` that asserts `whole > 0` and `part <= whole`, returning `part * 100 / whole`. Print `percent(45, 60)`.
    ''', ['Prints `75`', 'Uses assert'],
        prog('int percent(int part, int whole) {\n    assert(whole > 0 && part <= whole);\n    return part * 100 / whole;\n}\n\n' + MAIN('std::cout << percent(45, 60) << "\\n";'), ('cassert', 'iostream')),
        ['cpp.invariants'], [out('Prints `75`', '75'), pattern('Uses assert', r'assert\s*\(', 'Assert the preconditions.')], ['Integer maths.']),
], [('What is an invariant?', 'A condition that must always hold for an object or algorithm.')])
