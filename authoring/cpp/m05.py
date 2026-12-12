# C++ Module 5: pointers.
MOD[0] = 'cpp-m05'

CONCEPTS.update({
    'cpp.pointers': 'addresses, pointers and dereferencing',
    'cpp.nullptr': 'nullptr and checking pointers',
    'cpp.ptr-arith': 'pointers and arrays',
    'cpp.const-ptr': 'const with pointers',
})

lesson(1, 'Addresses and pointers', 15, ['cpp.pointers'], [
    teach('Every variable lives somewhere', '''
        Memory is a long row of numbered bytes. `&x` gives the **address** of `x`. A **pointer** stores an address:

        ```cpp
        int hp = 255;
        int* p = &hp;     // p points at hp
        *p = 300;         // * dereferences: changes hp
        ```

        `int*` reads "pointer to int". References (Module 3) are safer pointers that can't be null or re-pointed; use pointers when you need those abilities.
    '''),
    cread('Through a pointer', [
        line('int hp = 255;', ''),
        line('int* p = &hp;', ''),
        line('*p += 50;', 'Changing what p points at.'),
        line('std::cout << hp << " " << (p == &hp) << "\\n";', '', ('What prints?', ['`305 1`', '`255 1`'], 0, '')),
    ], output='305 1'),
    teach('Pointers can be re-pointed', '''
        ```cpp
        int a = 1, b = 2;
        int* p = &a;
        p = &b;          // now points at b
        ```

        A reference can't do that. Pointers are how C++ builds linked structures, talks to hardware, and passes optional objects.
    '''),
    cread('Re-pointing', [
        line('int a = 58, b = 57;', ''),
        line('int* best = &a;', ''),
        line('if (b < *best) best = &b;', ''),
        line('std::cout << *best << "\\n";', '', ('What prints?', ['`57`', '`58`'], 0, '')),
    ], output='57'),
    quiz(
        ('What does `&x` give?', ['The address of x', 'A copy of x'], 0, ''),
        ('What does `*p` do?', ['Accesses the value p points to', 'Multiplies'], 0, ''),
    ),
    typealong('Pointer to the leader', '''
        ```
        Leader: 57
        After penalty: 62
        ```
    ''', ['cpp.pointers', 'cpp.array'], [
        walk('In main, keep a pointer to the smallest of three lap times; print it, then add a 5 s penalty through the pointer and print it again', '', '',
             MAIN('std::array<int, 3> laps{58, 57, 61};\nint* leader = &laps[0];\nfor (int& t : laps) {\n    if (t < *leader) leader = &t;\n}\nstd::cout << "Leader: " << *leader << "\\n";\n*leader += 5;\nstd::cout << "After penalty: " << laps[1] << "\\n";'), 'The penalty changed laps[1] itself.',
             [out('ptr', 'Leader: 57\nAfter penalty: 62')]),
    ], start=head('iostream', 'array')),
    assignment('Double through a pointer', '''
        Write `void doubleIt(int* p)` that doubles the value p points at. In main call it on `int fuel = 21;` and print `fuel`.
    ''', ['Prints `42`', 'Takes an int*'],
        prog('void doubleIt(int* p) {\n    *p *= 2;\n}\n\n' + MAIN('int fuel = 21;\ndoubleIt(&fuel);\nstd::cout << fuel << "\\n";')), ['cpp.pointers', 'cpp.functions'],
        [out('Prints `42`', '42'), pattern('Takes an int*', r'void\s+doubleIt\s*\(\s*int\s*\*\s*p\s*\)', 'Take `int* p`.')], ['Pass `&fuel`.']),
], [('What is a pointer?', 'A variable holding the address of another value.')])

lesson(2, 'nullptr', 12, ['cpp.nullptr'], [
    teach('Pointing at nothing', '''
        A pointer can be `nullptr`: it points at nothing. Dereferencing it **crashes** (segmentation fault). Always check when null is possible:

        ```cpp
        Car* found = findCar("RX-7");
        if (found) { ... }      // same as found != nullptr
        ```

        An **uninitialised** pointer is worse: it holds garbage. Always initialise pointers, to `nullptr` if nothing else.
    '''),
    cread('Optional result', [
        line('std::array<int, 3> laps{58, 61, 57};', ''),
        line('int* under = find(laps, 50);', ''),
        line('std::cout << (under ? "found" : "none") << "\\n";', '', ('What prints?', ['`none`', '`found`'], 0, '')),
    ], output='none', inc=('iostream', 'array'), pre=[line('int* find(std::array<int, 3>& a, int limit) {', ''), line('    for (int& x : a) if (x < limit) return &x;', ''), line('    return nullptr;', 'Nothing matched.'), line('}', '')]),
    teach('Modern alternative', '''
        `std::optional<int>` (Module 9) expresses "maybe a value" without pointers. Use pointers for "maybe an object that lives elsewhere".
    '''),
    cread('Safe deref helper', [
        line('int* p = nullptr;', ''),
        line('std::cout << (p ? *p : -1) << "\\n";', 'Check before dereferencing.', ('What prints?', ['`-1`', 'A crash'], 0, '')),
    ], output='-1'),
    quiz(
        ('Dereferencing nullptr causes...', ['a crash (undefined behaviour)', 'zero'], 0, ''),
        ('How should you initialise a pointer with no target yet?', ['`nullptr`', 'Leave it'], 0, ''),
    ),
    typealong('Find a driver', '''
        ```
        Sam: 57
        Lee: not found
        ```
    ''', ['cpp.nullptr', 'cpp.pointers', 'cpp.vector', 'cpp.string'], [
        walk('Write `const int* timeOf(const std::vector<std::string>& names, const std::vector<int>& times, const std::string& who)` returning a pointer into `times` or `nullptr`', '', '',
             'const int* timeOf(const std::vector<std::string>& names, const std::vector<int>& times, const std::string& who) {\n    for (std::size_t i = 0; i < names.size(); ++i) {\n        if (names[i] == who) return &times[i];\n    }\n    return nullptr;\n}', '',
             [pattern('nullptr', r'return\s+nullptr', 'Return nullptr when missing.')]),
        walk('In main, look up Sam and Lee and print the time or `not found`', '', '',
             MAIN('std::vector<std::string> names{"Ava", "Sam"};\nstd::vector<int> times{58, 57};\nfor (std::string who : {"Sam", "Lee"}) {\n    const int* t = timeOf(names, times, who);\n    if (t) std::cout << who << ": " << *t << "\\n";\n    else std::cout << who << ": not found\\n";\n}'), '',
             [out('find', 'Sam: 57\nLee: not found')]),
    ], start=head('iostream', 'string', 'vector')),
    assignment('First negative', '''
        Write `int* firstNegative(std::vector<int>& v)` returning a pointer to the first negative value or `nullptr`. In main, set the first negative in `{3, -2, 5}` to 0 through the pointer and print the vector separated by spaces; then print `none` for `{1, 2}`.
    ''', ['Prints `3 0 5` then `none`'],
        prog('int* firstNegative(std::vector<int>& v) {\n    for (int& x : v) {\n        if (x < 0) return &x;\n    }\n    return nullptr;\n}\n\n' + MAIN('std::vector<int> a{3, -2, 5};\nif (int* p = firstNegative(a)) *p = 0;\nstd::cout << a[0] << " " << a[1] << " " << a[2] << "\\n";\nstd::vector<int> b{1, 2};\nif (!firstNegative(b)) std::cout << "none\\n";'), ('iostream', 'vector')),
        ['cpp.nullptr', 'cpp.pointers', 'cpp.vector'], [out('Prints `3 0 5` then `none`', '3 0 5\nnone')], ['`if (int* p = ...)` declares and checks.']),
], [('What is nullptr?', 'A pointer value meaning "points at nothing".')])

lesson(3, 'Pointers and arrays', 12, ['cpp.ptr-arith'], [
    teach('Arrays decay to pointers', '''
        A raw array name turns into a pointer to its first element. Adding 1 to a pointer moves it by **one element** (not one byte):

        ```cpp
        int laps[3] = {58, 61, 57};
        int* p = laps;       // &laps[0]
        *(p + 2);            // 57, same as laps[2]
        ```

        `v.data()` gives the same raw pointer for a `std::vector`, for passing to C APIs. Going past the end is undefined behaviour.
    '''),
    cread('Walking a buffer', [
        line('int laps[4] = {58, 61, 57, 59};', ''),
        line('int total = 0;', ''),
        line('for (int* p = laps; p != laps + 4; ++p) total += *p;', '`laps + 4` is one past the end: fine to compare, never dereference.'),
        line('std::cout << total << "\\n";', '', ('What prints?', ['`235`', '`58`'], 0, '')),
    ], output='235'),
    teach('Begin and end', '''
        "Pointer to first, pointer to one-past-last" is exactly how STL **iterators** work: `v.begin()`, `v.end()`. Algorithms in Module 10 take these pairs.
    '''),
    cread('data()', [
        line('std::vector<double> rpm{3000, 6500, 9000};', ''),
        line('const double* raw = rpm.data();', ''),
        line('std::cout << raw[2] - raw[0] << "\\n";', 'Pointers support [] too.', ('What prints?', ['`6000`', '`3`'], 0, '')),
    ], output='6000', inc=('iostream', 'vector')),
    quiz(
        ('`p + 1` on an int* moves by...', ['one int', 'one byte'], 0, ''),
        ('May you dereference one-past-the-end?', ['No', 'Yes'], 0, ''),
    ),
    typealong('C-style average', '''
        ```
        Average: 58.75
        ```
    ''', ['cpp.ptr-arith', 'cpp.pointers', 'cpp.vector'], [
        walk('Write `double average(const int* first, const int* last)` walking from first to last', '', '',
             'double average(const int* first, const int* last) {\n    int sum = 0;\n    for (const int* p = first; p != last; ++p) sum += *p;\n    return static_cast<double>(sum) / (last - first);\n}', '`last - first` is the number of elements.',
             [pattern('avg', r'double\s+average\s*\(\s*const\s+int\s*\*\s*first\s*,\s*const\s+int\s*\*\s*last\s*\)', 'Take two const int*.')]),
        walk('Call it on a vector `{58, 61, 57, 59}` using `data()` and `data() + size()`', '', '',
             MAIN('std::vector<int> laps{58, 61, 57, 59};\nstd::cout << "Average: " << average(laps.data(), laps.data() + laps.size()) << "\\n";'), '',
             [out('avg', 'Average: 58.75')]),
    ], start=head('iostream', 'vector')),
    assignment('Max by pointers', '''
        Write `int maxOf(const int* first, const int* last)` and print it for the raw array `int rpm[4] = {6500, 9000, 7200, 8100};` using `rpm` and `rpm + 4`.
    ''', ['Prints `9000`'],
        prog('int maxOf(const int* first, const int* last) {\n    int m = *first;\n    for (const int* p = first; p != last; ++p) {\n        if (*p > m) m = *p;\n    }\n    return m;\n}\n\n' + MAIN('int rpm[4] = {6500, 9000, 7200, 8100};\nstd::cout << maxOf(rpm, rpm + 4) << "\\n";')), ['cpp.ptr-arith', 'cpp.pointers'],
        [out('Prints `9000`', '9000')], ['Same loop as average.']),
], [('What is pointer arithmetic?', 'Moving a pointer by whole elements with + and -.')])

lesson(4, 'const and pointers', 12, ['cpp.const-ptr'], [
    teach('Two kinds of const', '''
        Read right to left:

        ```cpp
        const int* p;        // pointer to const int: can't change *p
        int* const q = &x;   // const pointer: can't re-point q
        const int* const r;  // neither
        ```

        Parameters you only read should be `const T*` or `const T&`. The compiler then stops accidental writes, and callers know their data is safe.
    '''),
    cread('Read-only view', [
        line('int hp = 255;', ''),
        line('const int* view = &hp;', ''),
        line('hp = 300;', 'The variable can still change; only the view is read-only.'),
        line('std::cout << *view << "\\n";', '', ('What prints?', ['`300`', '`255`'], 0, '')),
    ], output='300'),
    teach('const correctness', '''
        Mark everything `const` that doesn't change: variables, parameters, member functions (Module 7). It documents intent and lets the compiler catch bugs. It's one of the strongest habits in professional C++.
    '''),
    cread('const pointer', [
        line('int a = 1, b = 2;', ''),
        line('int* const fixed = &a;', 'Can modify *fixed, cannot re-point it.'),
        line('*fixed = 10;', ''),
        line('std::cout << a + b << "\\n";', '', ('What prints?', ['`12`', '`3`'], 0, '')),
    ], output='12'),
    quiz(
        ('`const int* p` forbids...', ['changing *p', 're-pointing p'], 0, ''),
        ('`int* const p` forbids...', ['re-pointing p', 'changing *p'], 0, ''),
    ),
    typealong('Const-correct helpers', '''
        ```
        Total 176
        Cleared 0
        ```
    ''', ['cpp.const-ptr', 'cpp.ptr-arith'], [
        walk('Write `int sum(const int* data, int n)` (reads only)', '', '', 'int sum(const int* data, int n) {\n    int s = 0;\n    for (int i = 0; i < n; ++i) s += data[i];\n    return s;\n}', '',
             [pattern('sum', r'int\s+sum\s*\(\s*const\s+int\s*\*\s*data', 'Take `const int*`.')]),
        walk('Write `void clear(int* data, int n)` setting all to 0', '', '', 'void clear(int* data, int n) {\n    for (int i = 0; i < n; ++i) data[i] = 0;\n}', '',
             [pattern('clear', r'void\s+clear\s*\(\s*int\s*\*\s*data', 'Take `int*` (it writes).')]),
        walk('In main, use both on `int laps[3] = {58, 61, 57};`', '', '', MAIN('int laps[3] = {58, 61, 57};\nstd::cout << "Total " << sum(laps, 3) << "\\n";\nclear(laps, 3);\nstd::cout << "Cleared " << sum(laps, 3) << "\\n";'), '',
             [out('const', 'Total 176\nCleared 0')]),
    ], start=head('iostream')),
    assignment('Count above', '''
        Write `int countAbove(const double* data, int n, double limit)` and print it for `double boost[4] = {0.8, 1.2, 1.5, 0.9};` with limit 1.0.
    ''', ['Prints `2`', 'Uses a pointer-to-const parameter'],
        prog('int countAbove(const double* data, int n, double limit) {\n    int c = 0;\n    for (int i = 0; i < n; ++i) {\n        if (data[i] > limit) ++c;\n    }\n    return c;\n}\n\n' + MAIN('double boost[4] = {0.8, 1.2, 1.5, 0.9};\nstd::cout << countAbove(boost, 4, 1.0) << "\\n";')), ['cpp.const-ptr', 'cpp.ptr-arith'],
        [out('Prints `2`', '2'), pattern('Uses a pointer-to-const parameter', r'const\s+double\s*\*\s*data', 'Take `const double*`.')], ['Read-only, so const.']),
], [('How do you read `const int* p`?', 'p is a pointer to a const int: you can\'t change *p.')])
