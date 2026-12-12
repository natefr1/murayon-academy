# C++ Module 9: modern C++.
MOD[0] = 'cpp-m09'

CONCEPTS.update({
    'cpp.lambda': 'lambdas and captures',
    'cpp.move': 'move semantics',
    'cpp.optional': 'std::optional and std::variant',
    'cpp.bindings': 'structured bindings and auto',
})

lesson(1, 'Lambdas', 15, ['cpp.lambda'], [
    teach('Functions as values', '''
        A **lambda** is an unnamed function you can store or pass:

        ```cpp
        auto isFast = [](int secs) { return secs < 58; };
        isFast(57);   // true
        ```

        The `[]` **capture list** brings outside variables in: `[limit]` copies, `[&total]` refers to the original. Lambdas power the standard algorithms (Module 10).
    '''),
    cread('Captures', [
        line('int limit = 58;', ''),
        line('int count = 0;', ''),
        line('auto check = [limit, &count](int t) { if (t < limit) ++count; };', 'limit copied, count by reference.'),
        line('check(57); check(60); check(55);', ''),
        line('std::cout << count << "\\n";', '', ('What prints?', ['`2`', '`0`'], 0, '')),
    ], output='2'),
    teach('Passing lambdas', '''
        Take a callable with a template parameter or `std::function<int(int)>` (from `<functional>`; flexible but a bit slower):

        ```cpp
        int applyTwice(const std::function<int(int)>& f, int x) { return f(f(x)); }
        ```
    '''),
    cread('std::function', [
        line('std::function<int(int)> boost = [](int hp) { return hp + 50; };', ''),
        line('std::cout << boost(boost(255)) << "\\n";', '', ('What prints?', ['`355`', '`305`'], 0, '')),
    ], output='355', inc=('iostream', 'functional')),
    quiz(
        ('`[&x]` captures x...', ['by reference', 'by copy'], 0, ''),
        ('Type that can hold any callable `int(int)`?', ['`std::function<int(int)>`', '`auto*`'], 0, ''),
    ),
    typealong('Lap filters', '''
        ```
        fast laps: 2
        slow laps: 1
        ```
    ''', ['cpp.lambda', 'cpp.vector', 'cpp.refs'], [
        walk('Write `int countIf(const std::vector<int>& v, const std::function<bool(int)>& pred)`', '', '',
             'int countIf(const std::vector<int>& v, const std::function<bool(int)>& pred) {\n    int n = 0;\n    for (int x : v) {\n        if (pred(x)) ++n;\n    }\n    return n;\n}', '',
             [pattern('fn', r'std::function\s*<\s*bool\s*\(\s*int\s*\)\s*>', 'Take a std::function<bool(int)>.')]),
        walk('In main, count laps under a captured `target` and over 60 with lambdas', '', '',
             MAIN('std::vector<int> laps{57, 58, 61};\nint target = 59;\nstd::cout << "fast laps: " << countIf(laps, [target](int t) { return t < target; }) << "\\n";\nstd::cout << "slow laps: " << countIf(laps, [](int t) { return t > 60; }) << "\\n";'), '',
             [out('filters', 'fast laps: 2\nslow laps: 1')]),
    ], start=head('iostream', 'functional', 'vector')),
    assignment('Running total', '''
        In main, create `int total = 0;` and a lambda `add` capturing `total` by reference that adds its argument. Call it with 900, 300 and 150 and print `total`.
    ''', ['Prints `1350`', 'Captures by reference'],
        prog(MAIN('int total = 0;\nauto add = [&total](int x) { total += x; };\nadd(900);\nadd(300);\nadd(150);\nstd::cout << total << "\\n";')), ['cpp.lambda'],
        [out('Prints `1350`', '1350'), pattern('Captures by reference', r'\[\s*&\s*total\s*\]', 'Capture `[&total]`.')], ['`[&total]`.']),
], [('What is a lambda capture?', 'How a lambda brings outside variables in: by copy or by reference.')])

lesson(2, 'Move semantics', 15, ['cpp.move'], [
    teach('Steal instead of copy', '''
        Copying a big vector copies every element. **Moving** transfers its buffer pointer and leaves the source empty, which is O(1):

        ```cpp
        std::vector<int> a(1'000'000, 1);
        std::vector<int> b = std::move(a);   // a is now empty (valid but unspecified)
        ```

        `std::move` doesn't move anything itself; it says "you may steal from this". Returning local objects by value is moved (or elided) automatically.
    '''),
    cread('After a move', [
        line('std::string a = "Mazda RX-7 FC3S convertible";', ''),
        line('std::string b = std::move(a);', ''),
        line('std::cout << b.size() << " " << a.empty() << "\\n";', 'In practice a moved-from string is empty.', ('What prints?', ['`27 1`', '`27 0`'], 0, '')),
    ], output='27 1', inc=('iostream', 'string', 'utility')),
    teach('Rule of zero', '''
        If your class only holds members that manage themselves (`std::string`, `std::vector`, `std::unique_ptr`), you write **no** copy/move/destructor functions: the compiler generates correct ones. That's the **rule of zero**, and the goal for almost every class.
    '''),
    cread('Sink parameters', [
        line('Garage g;', ''),
        line('std::string name = "S13";', ''),
        line('g.add(std::move(name));', 'Caller hands the string over.'),
        line('std::cout << g.cars.size() << " " << g.cars[0] << "\\n";', '', ('What prints?', ['`1 S13`', '`1 `'], 0, '')),
    ], output='1 S13', inc=('iostream', 'string', 'utility', 'vector'),
       pre=[line('struct Garage { std::vector<std::string> cars; void add(std::string c) { cars.push_back(std::move(c)); } };', 'Take by value, then move into place.')]),
    quiz(
        ('What does `std::move` actually do?', ['Marks an object as safe to steal from', 'Copies memory'], 0, ''),
        ('Rule of zero means...', ['Let members manage resources; write no special functions', 'Never use classes'], 0, ''),
    ),
    typealong('Moving buffers', '''
        ```
        source 0, dest 3
        built 1000 readings
        ```
    ''', ['cpp.move', 'cpp.vector'], [
        walk('Write `std::vector<int> readings(int n)` building and returning a vector of n zeros', 'Returned by value: moved, not copied.', '', 'std::vector<int> readings(int n) {\n    std::vector<int> v(n, 0);\n    return v;\n}', '',
             [pattern('ret', r'std::vector\s*<\s*int\s*>\s+readings\s*\(\s*int\s+n\s*\)', 'Return a vector by value.')]),
        walk('In main, move a 3-element vector and print both sizes, then call `readings(1000)`', '', '',
             MAIN('std::vector<int> source{58, 61, 57};\nstd::vector<int> dest = std::move(source);\nstd::cout << "source " << source.size() << ", dest " << dest.size() << "\\n";\nauto r = readings(1000);\nstd::cout << "built " << r.size() << " readings\\n";'), '',
             [out('move', 'source 0, dest 3\nbuilt 1000 readings')]),
    ], start=head('iostream', 'utility', 'vector')),
    assignment('Sink a name', '''
        Write `struct Roster { std::vector<std::string> names; void add(std::string n) { names.push_back(std::move(n)); } };`. In main, add `"Matthew"` via a moved variable and print `names.size()` and `names[0]`.
    ''', ['Prints `1 Matthew`', 'Moves into the vector'],
        prog('struct Roster {\n    std::vector<std::string> names;\n    void add(std::string n) { names.push_back(std::move(n)); }\n};\n\n' + MAIN('Roster r;\nstd::string who = "Matthew";\nr.add(std::move(who));\nstd::cout << r.names.size() << " " << r.names[0] << "\\n";'), ('iostream', 'string', 'utility', 'vector')),
        ['cpp.move', 'cpp.vector'], [out('Prints `1 Matthew`', '1 Matthew'), pattern('Moves into the vector', r'push_back\s*\(\s*std::move', 'Use `std::move` into push_back.')], ['Same as Garage.']),
], [('Why is moving faster than copying?', 'It transfers ownership of internal buffers instead of duplicating them.')])

lesson(3, 'optional and variant', 15, ['cpp.optional'], [
    teach('Maybe a value', '''
        `std::optional<T>` (in `<optional>`) holds a T **or nothing**, without pointers:

        ```cpp
        std::optional<int> parseHp(const std::string& s);
        if (auto hp = parseHp("255")) std::cout << *hp;
        hp.value_or(0);
        ```

        `std::variant<A, B>` holds **one of** several types: a type-safe union. Read it with `std::get_if` or `std::visit`.
    '''),
    cread('optional', [
        line('std::cout << half(10).value_or(-1) << " " << half(7).value_or(-1) << "\\n";', '', ('What prints?', ['`5 -1`', '`5 3`'], 0, '')),
    ], output='5 -1', inc=('iostream', 'optional'), pre=[line('std::optional<int> half(int n) { if (n % 2) return std::nullopt; return n / 2; }', '`std::nullopt` means "no value".')]),
    teach('variant for states', '''
        ```cpp
        struct Racing { int lap; };
        struct Pitting { int secs; };
        using State = std::variant<Racing, Pitting>;
        ```

        Like TypeScript's discriminated unions: one state at a time, each with its own data.
    '''),
    cread('get_if', [
        line('std::variant<int, std::string> v = std::string("DNF");', ''),
        line('if (auto* s = std::get_if<std::string>(&v)) std::cout << "text " << *s << "\\n";', 'get_if returns a pointer or nullptr.'),
        line('else std::cout << "number\\n";', '', ('What prints?', ['`text DNF`', '`number`'], 0, '')),
    ], output='text DNF', inc=('iostream', 'string', 'variant')),
    quiz(
        ('Empty optional value?', ['`std::nullopt`', '`nullptr`'], 0, ''),
        ('`std::variant<A, B>` holds...', ['exactly one of A or B', 'both'], 0, ''),
    ),
    typealong('Parse results', '''
        ```
        255
        invalid: 25x
        ```
    ''', ['cpp.optional', 'cpp.string'], [
        walk('Write `std::optional<int> parse(const std::string& s)` returning nullopt if any char isn\'t a digit', '', '',
             'std::optional<int> parse(const std::string& s) {\n    if (s.empty()) return std::nullopt;\n    for (char c : s) {\n        if (c < \'0\' || c > \'9\') return std::nullopt;\n    }\n    return std::stoi(s);\n}', '',
             [pattern('opt', r'std::optional\s*<\s*int\s*>\s+parse', 'Return std::optional<int>.')]),
        walk('In main, parse `"255"` and `"25x"`, printing the value or `invalid: …`', '', '',
             MAIN('for (std::string s : {"255", "25x"}) {\n    if (auto v = parse(s)) std::cout << *v << "\\n";\n    else std::cout << "invalid: " << s << "\\n";\n}'), '',
             [out('parse', '255\ninvalid: 25x')]),
    ], start=head('iostream', 'optional', 'string')),
    assignment('Find a part price', '''
        Write `std::optional<int> priceOf(const std::string& part)` returning 900 for `"turbo"`, 300 for `"seat"`, otherwise nullopt. Print `priceOf("seat").value_or(0)` and `priceOf("wing").value_or(0)`.
    ''', ['Prints `300` then `0`'],
        prog('std::optional<int> priceOf(const std::string& part) {\n    if (part == "turbo") return 900;\n    if (part == "seat") return 300;\n    return std::nullopt;\n}\n\n' + MAIN('std::cout << priceOf("seat").value_or(0) << "\\n" << priceOf("wing").value_or(0) << "\\n";'), ('iostream', 'optional', 'string')),
        ['cpp.optional'], [out('Prints `300` then `0`', '300\n0')], ['`value_or(0)`.']),
], [('optional vs nullptr pointer?', 'optional holds a value or nothing without any pointer or heap allocation.')])

lesson(4, 'Structured bindings', 12, ['cpp.bindings'], [
    teach('Unpacking', '''
        **Structured bindings** unpack pairs, tuples, arrays and structs:

        ```cpp
        auto [name, secs] = std::pair{"Ava", 58};
        for (const auto& [driver, best] : bestLaps) { ... }   // maps (Module 10)
        ```

        Return several values from a function with a struct or `std::pair`/`std::tuple` and unpack at the call site.
    '''),
    cread('Unpack a struct', [
        line('auto [lo, hi] = range({58, 61, 57});', ''),
        line('std::cout << lo << ".." << hi << "\\n";', '', ('What prints?', ['`57..61`', '`58..57`'], 0, '')),
    ], output='57..61', inc=('iostream', 'vector'),
       pre=[line('struct Range { int lo, hi; };', ''), line('Range range(const std::vector<int>& v) { Range r{v[0], v[0]}; for (int x : v) { if (x < r.lo) r.lo = x; if (x > r.hi) r.hi = x; } return r; }', '')]),
    teach('auto with care', '''
        `auto` removes noise (`auto it = map.find(k)`), but `auto x = someRef;` makes a **copy**. Write `const auto&` to avoid copying in loops over big objects.
    '''),
    cread('pair', [
        line('std::pair<std::string, int> best{"Sam", 57};', ''),
        line('auto& [who, t] = best;', 'References into best.'),
        line('t -= 1;', ''),
        line('std::cout << best.first << " " << best.second << "\\n";', '', ('What prints?', ['`Sam 56`', '`Sam 57`'], 0, '')),
    ], output='Sam 56', inc=('iostream', 'string', 'utility')),
    quiz(
        ('`auto [a, b] = p;` does what?', ['Unpacks p into a and b', 'Creates an array'], 0, ''),
        ('Loop over big objects without copying?', ['`for (const auto& x : v)`', '`for (auto x : v)`'], 0, ''),
    ),
    typealong('Min and max', '''
        ```
        best 57, worst 61, spread 4
        ```
    ''', ['cpp.bindings', 'cpp.struct', 'cpp.vector'], [
        walk('Write `std::pair<int, int> minMax(const std::vector<int>& v)`', '', '',
             'std::pair<int, int> minMax(const std::vector<int>& v) {\n    int lo = v[0], hi = v[0];\n    for (int x : v) {\n        if (x < lo) lo = x;\n        if (x > hi) hi = x;\n    }\n    return {lo, hi};\n}', '',
             [pattern('pair', r'std::pair\s*<\s*int\s*,\s*int\s*>\s+minMax', 'Return a pair.')]),
        walk('Unpack it with `auto [best, worst]` and print', '', '', MAIN('auto [best, worst] = minMax({58, 61, 57, 59});\nstd::cout << "best " << best << ", worst " << worst << ", spread " << worst - best << "\\n";'), '',
             [out('minmax', 'best 57, worst 61, spread 4')]),
    ], start=head('iostream', 'utility', 'vector')),
    assignment('Split a time', '''
        Write `std::pair<int, int> split(int totalSecs)` returning minutes and seconds. Unpack `split(118)` and print `1:58`.
    ''', ['Prints `1:58`', 'Uses a structured binding'],
        prog('std::pair<int, int> split(int totalSecs) {\n    return {totalSecs / 60, totalSecs % 60};\n}\n\n' + MAIN('auto [m, s] = split(118);\nstd::cout << m << ":" << s << "\\n";'), ('iostream', 'utility')),
        ['cpp.bindings'], [out('Prints `1:58`', '1:58'), pattern('Uses a structured binding', r'auto\s*\[\s*\w+\s*,\s*\w+\s*\]', 'Use `auto [m, s]`.')], ['`/ 60` and `% 60`.']),
], [('What are structured bindings?', 'Unpacking a pair, tuple, array or struct into named variables.')])
