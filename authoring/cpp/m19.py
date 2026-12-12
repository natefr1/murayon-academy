# C++ Module 19: optimization.
MOD[0] = 'cpp-m19'

CONCEPTS.update({
    'cpp.measure': 'measuring with std::chrono and complexity',
    'cpp.cache': 'cache-friendly data layouts',
    'cpp.allocs': 'avoiding allocations and copies',
})

lesson(1, 'Measure first', 15, ['cpp.measure'], [
    teach('Profile, don\'t guess', '''
        Optimisation starts with numbers:

        1. Build **Release** (`-O2`).
        2. Time the hot code with `std::chrono` or a profiler (perf, VTune, Visual Studio Profiler, Tracy for games).
        3. Fix the biggest cost: usually the **algorithm** (O(n²) → O(n log n)) before micro-tweaks.
        4. Measure again.

        ```cpp
        auto t0 = std::chrono::steady_clock::now();
        work();
        auto ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count();
        ```
    '''),
    cread('Counting operations', [
        line('long long ops = 0;', 'Count work instead of timing, so the result is the same on every machine.'),
        line('const int n = 1000;', ''),
        line('for (int i = 0; i < n; ++i) for (int j = i + 1; j < n; ++j) ++ops;', 'All pairs: O(n²).'),
        line('std::cout << ops << "\\n";', '', ('What prints?', ['`499500`', '`1000`'], 0, 'n(n−1)/2.')),
    ], output='499500'),
    teach('Big-O in practice', '''
        n = 1,000,000: O(n) ≈ a million steps (milliseconds); O(n log n) ≈ 20 million; O(n²) ≈ a trillion (hours). Picking the right structure (hash set, sort + binary search) beats any compiler flag.
    '''),
    cread('A timer helper', [
        line('Timer t;', ''),
        line('volatile long long s = 0;', '`volatile` stops the compiler deleting the loop.'),
        line('for (int i = 0; i < 1000; ++i) s = s + i;', ''),
        line('std::cout << (t.ms() >= 0 ? "timed" : "?") << "\\n";', 'Real timings vary; we just show the helper works.'),
    ], output='timed', inc=('chrono', 'iostream'),
       pre=[line('struct Timer { std::chrono::steady_clock::time_point t0 = std::chrono::steady_clock::now(); double ms() const { return std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count(); } };', '')]),
    quiz(
        ('First step in optimising?', ['Measure a Release build', 'Add inline everywhere'], 0, ''),
        ('Biggest wins usually come from...', ['better algorithms/data structures', 'micro-tweaks'], 0, ''),
    ),
    typealong('Duplicate check: O(n²) vs O(n)', '''
        ```
        slow: dup=1 ops=19900
        fast: dup=1 ops=200
        ```
    ''', ['cpp.measure', 'cpp.set', 'cpp.vector'], [
        walk('Write `bool slowHasDup(const std::vector<int>& v, long long& ops)` comparing all pairs', '', '',
             'bool slowHasDup(const std::vector<int>& v, long long& ops) {\n    bool found = false;\n    for (std::size_t i = 0; i < v.size(); ++i)\n        for (std::size_t j = i + 1; j < v.size(); ++j) {\n            ++ops;\n            if (v[i] == v[j]) found = true;\n        }\n    return found;\n}', '',
             [pattern('slow', r'bool\s+slowHasDup', 'Write slowHasDup.')]),
        walk('Write `bool fastHasDup(...)` with an `unordered_set`, then compare ops on 200 numbers with one duplicate', '', '',
             'bool fastHasDup(const std::vector<int>& v, long long& ops) {\n    std::unordered_set<int> seen;\n    bool found = false;\n    for (int x : v) {\n        ++ops;\n        if (!seen.insert(x).second) found = true;\n    }\n    return found;\n}\n\n' + MAIN('std::vector<int> v(200);\nfor (int i = 0; i < 200; ++i) v[i] = i;\nv[199] = 5;\nlong long a = 0, b = 0;\nbool d1 = slowHasDup(v, a);\nbool d2 = fastHasDup(v, b);\nstd::cout << "slow: dup=" << d1 << " ops=" << a << "\\n";\nstd::cout << "fast: dup=" << d2 << " ops=" << b << "\\n";'), '`insert(...).second` is false if it was already there.',
             [out('ops', 'slow: dup=1 ops=19900\nfast: dup=1 ops=200')]),
    ], start=head('iostream', 'unordered_set', 'vector')),
    assignment('Binary search count', '''
        Write `int binarySteps(const std::vector<int>& sorted, int target)` counting loop iterations of a binary search. For the vector `0..1023` and target `1023`, print the steps (`11`).
    ''', ['Prints `11`'],
        prog('int binarySteps(const std::vector<int>& sorted, int target) {\n    int lo = 0, hi = static_cast<int>(sorted.size()) - 1, steps = 0;\n    while (lo <= hi) {\n        ++steps;\n        int mid = lo + (hi - lo) / 2;\n        if (sorted[mid] == target) break;\n        if (sorted[mid] < target) lo = mid + 1;\n        else hi = mid - 1;\n    }\n    return steps;\n}\n\n' + MAIN('std::vector<int> v(1024);\nfor (int i = 0; i < 1024; ++i) v[i] = i;\nstd::cout << binarySteps(v, 1023) << "\\n";'), ('iostream', 'vector')),
        ['cpp.measure', 'cpp.vector'], [out('Prints `11`', '11')], ['`mid = lo + (hi - lo) / 2`.']),
], [('Why fix the algorithm before micro-optimising?', 'Complexity changes dwarf constant-factor tweaks.')])

lesson(2, 'Cache-friendly data', 15, ['cpp.cache'], [
    teach('Memory is the bottleneck', '''
        A CPU can do hundreds of operations in the time one RAM read takes. Caches help when you access memory **sequentially**: each fetch brings in a 64-byte line.

        - `std::vector` (contiguous) beats `std::list` (scattered nodes) for almost everything.
        - Loop over 2D arrays row by row (the order they're stored).
        - **Structure of arrays** (SoA): if a system only needs positions, store positions together instead of whole objects.
    '''),
    cread('Row-major order', [
        line('const int n = 3;', ''),
        line('int grid[n][n] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};', 'Stored as 1 2 3 4 5 6 7 8 9.'),
        line('int* flat = &grid[0][0];', ''),
        line('std::cout << flat[4] << " " << grid[1][1] << "\\n";', '', ('What prints?', ['`5 5`', '`4 5`'], 0, '')),
    ], output='5 5'),
    teach('AoS vs SoA', '''
        ```cpp
        struct Particle { Vec3 pos, vel; Color c; float life; };   // AoS
        std::vector<Particle> ps;

        struct Particles { std::vector<float> x, y, z; ... };       // SoA
        ```

        A physics update touching only x, y, z streams through tight arrays with SoA; the CPU can also vectorise (SIMD) it.
    '''),
    cread('Bytes touched', [
        line('std::cout << sizeof(Particle) << " vs " << sizeof(float) * 3 << "\\n";', 'AoS loads 48 bytes per particle when the system needs 12.', ('What prints?', ['`48 vs 12`', '`12 vs 48`'], 0, '')),
    ], output='48 vs 12', pre=[line('struct Particle { float x, y, z, vx, vy, vz, r, g, b, a, life, size; };', '12 floats.')]),
    quiz(
        ('Why is std::vector usually faster than std::list?', ['Contiguous memory is cache-friendly', 'Fewer features'], 0, ''),
        ('SoA helps when...', ['systems touch only a few fields of many objects', 'objects are always used whole'], 0, ''),
    ),
    typealong('SoA particles', '''
        ```
        1000 particles, mean x 1.5
        ```
    ''', ['cpp.cache', 'cpp.vector', 'cpp.class'], [
        walk('Write `struct Particles` with separate `std::vector<float> x, vx` and `void add(float px, float pvx)` and `void step(float dt)`', '', '',
             'struct Particles {\n    std::vector<float> x, vx;\n    void add(float px, float pvx) {\n        x.push_back(px);\n        vx.push_back(pvx);\n    }\n    void step(float dt) {\n        for (std::size_t i = 0; i < x.size(); ++i) x[i] += vx[i] * dt;\n    }\n};', 'step() streams through two tight arrays.',
             [pattern('soa', r'std::vector\s*<\s*float\s*>\s+x\s*,\s*vx', 'Separate arrays per field.')]),
        walk('Add 1000 particles at x=0 with vx=1, step 3 times by 0.5, print the mean x', '', '',
             MAIN('Particles p;\nfor (int i = 0; i < 1000; ++i) p.add(0.0f, 1.0f);\nfor (int s = 0; s < 3; ++s) p.step(0.5f);\ndouble sum = 0;\nfor (float v : p.x) sum += v;\nstd::cout << p.x.size() << " particles, mean x " << sum / p.x.size() << "\\n";'), '',
             [out('soa', '1000 particles, mean x 1.5')]),
    ], start=head('iostream', 'vector')),
    assignment('Column sum', '''
        For `int grid[3][4] = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};`, compute the total by looping rows in the outer loop (cache-friendly) and print `78`.
    ''', ['Prints `78`'],
        prog(MAIN('int grid[3][4] = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};\nint total = 0;\nfor (int r = 0; r < 3; ++r)\n    for (int c = 0; c < 4; ++c) total += grid[r][c];\nstd::cout << total << "\\n";')), ['cpp.cache'],
        [out('Prints `78`', '78')], ['Rows outside, columns inside.']),
], [('What is structure of arrays?', 'Storing each field in its own contiguous array.')])

lesson(3, 'Allocations and copies', 12, ['cpp.allocs'], [
    teach('Hidden costs', '''
        Heap allocation is slow compared with arithmetic. Common fixes:

        - `v.reserve(n)` before a loop of `push_back`s.
        - Pass big objects by `const&`; return by value (moved).
        - `emplace_back(args...)` constructs in place.
        - Reuse buffers across frames instead of creating new vectors every frame.
        - `std::string_view` / `std::span` to view data without copying.
    '''),
    cread('reserve', [
        line('std::vector<int> v;', ''),
        line('v.reserve(1000);', 'One allocation up front.'),
        line('auto before = v.capacity();', ''),
        line('for (int i = 0; i < 1000; ++i) v.push_back(i);', ''),
        line('std::cout << (v.capacity() == before) << "\\n";', 'No reallocation happened.', ('What prints?', ['`1`', '`0`'], 0, '')),
    ], output='1', inc=('iostream', 'vector')),
    teach('std::span', '''
        `std::span<const int>` (C++20) is to arrays what string_view is to strings: a pointer + length that accepts vectors, arrays and C arrays without copying.
    '''),
    cread('span', [
        line('std::vector<int> v{58, 61, 57};', ''),
        line('int raw[2] = {1, 2};', ''),
        line('std::cout << sum(v) << " " << sum(raw) << "\\n";', 'One function, any contiguous data.', ('What prints?', ['`176 3`', 'An error'], 0, '')),
    ], output='176 3', inc=('iostream', 'span', 'vector'), pre=[line('int sum(std::span<const int> s) { int t = 0; for (int x : s) t += x; return t; }', '')]),
    quiz(
        ('What does reserve() avoid?', ['Repeated reallocations', 'Bounds checks'], 0, ''),
        ('std::span is...', ['a non-owning view of contiguous data', 'a container'], 0, ''),
    ),
    typealong('Counting reallocations', '''
        ```
        without reserve: 11 reallocations
        with reserve: 0 reallocations
        ```
    ''', ['cpp.allocs', 'cpp.vector', 'cpp.functions'], [
        walk('Write `int reallocs(bool reserveFirst)` that pushes 1000 ints and counts capacity changes', '', '',
             'int reallocs(bool reserveFirst) {\n    std::vector<int> v;\n    if (reserveFirst) v.reserve(1000);\n    int count = 0;\n    auto cap = v.capacity();\n    for (int i = 0; i < 1000; ++i) {\n        v.push_back(i);\n        if (v.capacity() != cap) {\n            ++count;\n            cap = v.capacity();\n        }\n    }\n    return count;\n}', '',
             [pattern('fn', r'int\s+reallocs\s*\(\s*bool', 'Write reallocs.')]),
        walk('Print both counts', 'libstdc++ doubles capacity: 1, 2, 4 … 1024 = 11 growths.', '', MAIN('std::cout << "without reserve: " << reallocs(false) << " reallocations\\n";\nstd::cout << "with reserve: " << reallocs(true) << " reallocations\\n";'), '',
             [out('realloc', 'without reserve: 11 reallocations\nwith reserve: 0 reallocations')]),
    ], start=head('iostream', 'vector')),
    assignment('Span average', '''
        Write `double average(std::span<const double> s)` and call it with a `std::vector<double>{1.0, 1.5, 2.0}` and a `double raw[2] = {4, 6};`, printing `1.5` and `5`.
    ''', ['Prints `1.5` then `5`', 'Takes a span'],
        prog('double average(std::span<const double> s) {\n    double t = 0;\n    for (double x : s) t += x;\n    return t / s.size();\n}\n\n' + MAIN('std::vector<double> v{1.0, 1.5, 2.0};\ndouble raw[2] = {4, 6};\nstd::cout << average(v) << "\\n" << average(raw) << "\\n";'), ('iostream', 'span', 'vector')),
        ['cpp.allocs'], [out('Prints `1.5` then `5`', '1.5\n5'), pattern('Takes a span', r'std::span\s*<\s*const\s+double\s*>', 'Take std::span<const double>.')], ['Same as sum().']),
], [('Name two ways to avoid allocations.', 'reserve() up front; reuse buffers; views like span/string_view.')])
