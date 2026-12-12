# C++ Module 4: arrays and strings.
MOD[0] = 'cpp-m04'

CONCEPTS.update({
    'cpp.array': 'std::array and raw arrays',
    'cpp.vector': 'std::vector',
    'cpp.string': 'std::string operations',
    'cpp.string-view': 'std::string_view',
})

lesson(1, 'Arrays', 12, ['cpp.array'], [
    teach('Fixed-size collections', '''
        `std::array<T, N>` holds exactly N values, stored side by side:

        ```cpp
        std::array<int, 4> laps{58, 61, 57, 59};
        laps[0];          // 58
        laps.size();      // 4
        ```

        Indexes start at 0. `laps[4]` is **out of bounds**: undefined behaviour, no error message. `laps.at(4)` checks and throws instead. Raw C arrays (`int laps[4]`) exist but don't know their size; prefer `std::array`.
    '''),
    cread('Range-for', [
        line('std::array<int, 4> laps{58, 61, 57, 59};', ''),
        line('int total = 0;', ''),
        line('for (int t : laps) total += t;', 'Range-based for visits each element.'),
        line('std::cout << total << " over " << laps.size() << "\\n";', '', ('What prints?', ['`235 over 4`', '`235 over 3`'], 0, '')),
    ], output='235 over 4', inc=('iostream', 'array')),
    teach('Indexes when you need them', '''
        Use a classic `for` when you need the position:

        ```cpp
        for (std::size_t i = 0; i < laps.size(); ++i)
            std::cout << "Lap " << i + 1 << ": " << laps[i] << "\\n";
        ```

        `std::size_t` is the unsigned type sizes use.
    '''),
    cread('Indexed loop', [
        line('std::array<int, 3> laps{58, 61, 57};', ''),
        line('for (std::size_t i = 0; i < laps.size(); ++i)', ''),
        line('    std::cout << i + 1 << ":" << laps[i] << " ";', ''),
        line('std::cout << "\\n";', '', ('What prints?', ['`1:58 2:61 3:57`', '`0:58 1:61 2:57`'], 0, '')),
    ], output='1:58 2:61 3:57', inc=('iostream', 'array')),
    quiz(
        ('First index of an array?', ['0', '1'], 0, ''),
        ('`a.at(i)` vs `a[i]`?', ['at() checks bounds', 'Identical'], 0, ''),
    ),
    typealong('Sector times', '''
        ```
        Sectors: 19 21 18
        Lap: 58
        Slowest: sector 2
        ```
    ''', ['cpp.array', 'cpp.loops'], [
        walk('In main: an `std::array<int, 3> sectors{19, 21, 18}`; print them, the total, and the 1-based index of the largest', '', '',
             MAIN('std::array<int, 3> sectors{19, 21, 18};\nstd::cout << "Sectors:";\nint total = 0;\nstd::size_t slow = 0;\nfor (std::size_t i = 0; i < sectors.size(); ++i) {\n    std::cout << " " << sectors[i];\n    total += sectors[i];\n    if (sectors[i] > sectors[slow]) slow = i;\n}\nstd::cout << "\\nLap: " << total << "\\n";\nstd::cout << "Slowest: sector " << slow + 1 << "\\n";'), '',
             [out('sectors', 'Sectors: 19 21 18\nLap: 58\nSlowest: sector 2')]),
    ], start=head('iostream', 'array')),
    assignment('Gear ratios', '''
        Store `std::array<double, 5> ratios{3.48, 2.02, 1.39, 1.0, 0.72}` and print how many are greater than 1 as `Underdrive gears: N`.
    ''', ['Prints `Underdrive gears: 3`'],
        prog(MAIN('std::array<double, 5> ratios{3.48, 2.02, 1.39, 1.0, 0.72};\nint n = 0;\nfor (double r : ratios) {\n    if (r > 1) ++n;\n}\nstd::cout << "Underdrive gears: " << n << "\\n";'), ('iostream', 'array')), ['cpp.array', 'cpp.loops'],
        [out('Prints `Underdrive gears: 3`', 'Underdrive gears: 3')], ['Count with a range-for.']),
], [('Why prefer std::array over a raw array?', 'It knows its size and offers bounds-checked at().')])

lesson(2, 'std::vector', 15, ['cpp.vector'], [
    teach('Growable arrays', '''
        `std::vector<T>` is the default container in C++: contiguous like an array, but it grows:

        ```cpp
        std::vector<int> laps;
        laps.push_back(58);
        laps.push_back(61);
        laps.size();     // 2
        laps.back();     // 61
        laps.pop_back();
        ```

        When it runs out of room it allocates a bigger block and moves elements. `reserve(n)` pre-allocates if you know the size.
    '''),
    cread('Growing', [
        line('std::vector<int> laps{58, 61};', ''),
        line('laps.push_back(57);', ''),
        line('std::cout << laps.size() << " " << laps.front() << " " << laps.back() << "\\n";', '', ('What prints?', ['`3 58 57`', '`2 58 61`'], 0, '')),
    ], output='3 58 57', inc=('iostream', 'vector')),
    teach('Passing vectors', '''
        Pass by `const std::vector<int>&` to read without copying, by `std::vector<int>&` to modify. Returning a vector by value is cheap (it's moved, Module 9).
    '''),
    cread('Vector function', [
        line('std::vector<int> laps{58, 61, 57};', ''),
        line('std::cout << sum(laps) << "\\n";', '', ('What prints?', ['`176`', '`3`'], 0, '')),
    ], output='176', inc=('iostream', 'vector'), pre=[line('int sum(const std::vector<int>& v) { int s = 0; for (int x : v) s += x; return s; }', 'const& avoids a copy.')]),
    quiz(
        ('Add to the end of a vector?', ['`push_back`', '`append`'], 0, ''),
        ('Best way to pass a vector you only read?', ['`const std::vector<T>&`', 'by value'], 0, ''),
    ),
    typealong('Lap log', '''
        Input `5 58 61 -1 57 59`, output:

        ```
        4 valid laps, best 57
        ```
    ''', ['cpp.vector', 'cpp.loops', 'cpp.refs', 'cpp.cin'], [
        walk('Write `int best(const std::vector<int>& v)` returning the minimum', '', '', 'int best(const std::vector<int>& v) {\n    int b = v[0];\n    for (int x : v) {\n        if (x < b) b = x;\n    }\n    return b;\n}', '',
             [pattern('best', r'int\s+best\s*\(\s*const\s+std::vector\s*<\s*int\s*>\s*&', 'Take the vector by const reference.')]),
        walk('In main read n values, `push_back` only positive ones, then print the count and best', '', '',
             MAIN('int n;\nstd::cin >> n;\nstd::vector<int> laps;\nfor (int i = 0; i < n; ++i) {\n    int t;\n    std::cin >> t;\n    if (t > 0) laps.push_back(t);\n}\nstd::cout << laps.size() << " valid laps, best " << best(laps) << "\\n";'), '',
             [out('log', '4 valid laps, best 57', stdin='5 58 61 -1 57 59\n')]),
    ], start=head('iostream', 'vector')),
    assignment('Parts total', '''
        Write `int total(const std::vector<int>& prices)`. In main build `std::vector<int> prices{900, 300}`, `push_back(150)`, and print `Items: 3, total: 1350`.
    ''', ['Prints `Items: 3, total: 1350`'],
        prog('int total(const std::vector<int>& prices) {\n    int s = 0;\n    for (int p : prices) s += p;\n    return s;\n}\n\n' + MAIN('std::vector<int> prices{900, 300};\nprices.push_back(150);\nstd::cout << "Items: " << prices.size() << ", total: " << total(prices) << "\\n";'), ('iostream', 'vector')),
        ['cpp.vector', 'cpp.refs', 'cpp.loops'], [out('Prints `Items: 3, total: 1350`', 'Items: 3, total: 1350')], ['Same as best().']),
], [('What is std::vector?', 'A contiguous, growable array: the default C++ container.')])

lesson(3, 'Strings', 15, ['cpp.string'], [
    teach('std::string', '''
        ```cpp
        std::string s = "RX-7 FC";
        s.size();            // 7
        s + " turbo";        // join
        s.find("FC");        // 5 (or std::string::npos if missing)
        s.substr(0, 4);      // "RX-7"
        s[0];                // 'R'
        ```

        Strings are mutable: `s += "!"; s[0] = 'r';`. Compare with `==`.
    '''),
    cread('find and substr', [
        line('std::string car = "Mazda RX-7";', ''),
        line('std::size_t space = car.find(" ");', ''),
        line('std::cout << car.substr(0, space) << " / " << car.substr(space + 1) << "\\n";', '', ('What prints?', ['`Mazda / RX-7`', '`Mazda RX-7 /`'], 0, '')),
    ], output='Mazda / RX-7', inc=('iostream', 'string')),
    teach('Characters', '''
        Loop over characters with `for (char c : s)`. `<cctype>` has `std::toupper`, `std::isdigit`, `std::isspace`. Numbers ↔ text: `std::to_string(255)`, `std::stoi("255")`.
    '''),
    cread('Upper case', [
        line('std::string s = "drift";', ''),
        line('for (char& c : s) c = static_cast<char>(std::toupper(c));', '`char&` changes each character in place.'),
        line('std::cout << s << " " << std::stoi("255") + 1 << "\\n";', '', ('What prints?', ['`DRIFT 256`', '`drift 2551`'], 0, '')),
    ], output='DRIFT 256', inc=('iostream', 'string', 'cctype')),
    quiz(
        ('What does `find` return when nothing matches?', ['`std::string::npos`', '`-1` as int'], 0, ''),
        ('Convert "58" to int?', ['`std::stoi("58")`', '`int("58")`'], 0, ''),
    ),
    typealong('Plate formatter', '''
        Input `rx7 fc`, output:

        ```
        RX7-FC (6 chars)
        ```
    ''', ['cpp.string', 'cpp.cin'], [
        walk('Read two words, join with `-`, upper-case every character, and print it with its length', '', '',
             MAIN('std::string a, b;\nstd::cin >> a >> b;\nstd::string plate = a + "-" + b;\nfor (char& c : plate) c = static_cast<char>(std::toupper(c));\nstd::cout << plate << " (" << plate.size() << " chars)\\n";'), '',
             [out('plate', 'RX7-FC (6 chars)', stdin='rx7 fc\n')]),
    ], start=head('iostream', 'string', 'cctype')),
    assignment('Count digits', '''
        Read one word and print how many characters are digits, like `3 digits` for `RX7FD3S9`... use input `S13Silvia180` which prints `5 digits`.
    ''', ['Prints `5 digits` for `S13Silvia180`'],
        prog(MAIN('std::string s;\nstd::cin >> s;\nint n = 0;\nfor (char c : s) {\n    if (std::isdigit(static_cast<unsigned char>(c))) ++n;\n}\nstd::cout << n << " digits\\n";'), ('iostream', 'string', 'cctype')), ['cpp.string', 'cpp.cin'],
        [out('Prints `5 digits` for `S13Silvia180`', '5 digits', stdin='S13Silvia180\n')], ['`std::isdigit` in a range-for.']),
], [('How do you get part of a string?', '`s.substr(start, length)`.')])

lesson(4, 'string_view', 12, ['cpp.string-view'], [
    teach('Looking without copying', '''
        `std::string_view` (C++17) is a lightweight **view** of characters owned by someone else: a pointer plus a length. Passing one never copies:

        ```cpp
        bool isRotary(std::string_view model) {
            return model.starts_with("RX");   // C++20
        }
        isRotary("RX-8");            // works with literals
        isRotary(someStdString);     // and strings
        ```

        Danger: a view must not outlive the text it points to.
    '''),
    cread('Views of a string', [
        line('std::string full = "2026-12-12";', ''),
        line('std::string_view year = std::string_view(full).substr(0, 4);', 'substr on a view makes another view: no allocation.'),
        line('std::cout << year << " " << year.size() << "\\n";', '', ('What prints?', ['`2026 4`', '`2026-12-12 10`'], 0, '')),
    ], output='2026 4', inc=('iostream', 'string', 'string_view')),
    teach('Parameters', '''
        Rule of thumb for read-only text parameters: take `std::string_view` by value. Store data as `std::string` (owning). Never return a view of a local string.
    '''),
    cread('starts_with', [
        line('std::cout << isRotary("RX-7") << isRotary("S13") << "\\n";', '', ('What prints?', ['`10`', '`11`'], 0, '')),
    ], output='10', inc=('iostream', 'string_view'), pre=[line('bool isRotary(std::string_view m) { return m.starts_with("RX"); }', '')]),
    quiz(
        ('What does a string_view own?', ['Nothing: it views someone else\'s text', 'Its own copy'], 0, ''),
        ('Danger with string_view?', ['It can outlive the text it points to', 'It is slow'], 0, ''),
    ),
    typealong('Parse a time', '''
        ```
        minutes 1, seconds 58.4
        ```
    ''', ['cpp.string-view', 'cpp.string', 'cpp.functions'], [
        walk('Write `void parse(std::string_view t)` splitting on `:` with `find`/`substr`, converting each part with `std::stoi`/`std::stod` (via `std::string(...)`)', '', '',
             'void parse(std::string_view t) {\n    std::size_t colon = t.find(\':\');\n    int minutes = std::stoi(std::string(t.substr(0, colon)));\n    double seconds = std::stod(std::string(t.substr(colon + 1)));\n    std::cout << "minutes " << minutes << ", seconds " << seconds << "\\n";\n}', '`stoi` needs a std::string, so convert the view.',
             [pattern('view', r'void\s+parse\s*\(\s*std::string_view\s+t\s*\)', 'Take a string_view.')]),
        walk('Call `parse("1:58.4")` in main', '', '', MAIN('parse("1:58.4");'), '', [out('parse', 'minutes 1, seconds 58.4')]),
    ], start=head('iostream', 'string', 'string_view')),
    assignment('Extension check', '''
        Write `bool isCpp(std::string_view file)` returning `file.ends_with(".cpp")`. Print `isCpp("main.cpp")` and `isCpp("main.py")` on one line separated by a space.
    ''', ['Prints `1 0`', 'Takes a string_view'],
        prog('bool isCpp(std::string_view file) {\n    return file.ends_with(".cpp");\n}\n\n' + MAIN('std::cout << isCpp("main.cpp") << " " << isCpp("main.py") << "\\n";'), ('iostream', 'string_view')),
        ['cpp.string-view', 'cpp.functions'], [out('Prints `1 0`', '1 0'), pattern('Takes a string_view', r'std::string_view\s+file', 'Use std::string_view.')], ['`ends_with` is C++20.']),
], [('When use string_view?', 'For read-only text parameters, to avoid copying.')])
