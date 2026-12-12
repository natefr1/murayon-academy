# C++ Module 10: standard library.
MOD[0] = 'cpp-m10'

CONCEPTS.update({
    'cpp.map': 'std::map and std::unordered_map',
    'cpp.algorithms': 'sort, find_if, count_if, accumulate',
    'cpp.set': 'std::set and std::unordered_set',
    'cpp.ranges': 'C++20 ranges and views',
})

lesson(1, 'Maps', 15, ['cpp.map'], [
    teach('Key → value', '''
        - `std::map<K, V>`: sorted by key (a balanced tree), O(log n).
        - `std::unordered_map<K, V>`: hash table, O(1) on average, no order.

        ```cpp
        std::map<std::string, int> best;
        best["Ava"] = 58;           // insert or overwrite
        best.contains("Sam");       // C++20
        for (const auto& [name, t] : best) ...
        ```

        Careful: `m[key]` **inserts** a default value if the key is missing. Use `find` or `contains` to just check.
    '''),
    cread('Sorted iteration', [
        line('std::map<std::string, int> best{{"Sam", 57}, {"Ava", 58}};', ''),
        line('best["Lee"] = 60;', ''),
        line('for (const auto& [name, t] : best) std::cout << name << " ";', 'std::map iterates in key order.'),
        line('std::cout << "\\n";', '', ('What prints?', ['`Ava Lee Sam`', '`Sam Ava Lee`'], 0, '')),
    ], output='Ava Lee Sam', inc=('iostream', 'map', 'string')),
    teach('Counting with maps', '''
        `++counts[word];` works because a missing key starts at 0. Perfect for tallies: parts sold, errors by type, words in a log.
    '''),
    cread('Tally', [
        line('std::unordered_map<std::string, int> sold;', ''),
        line('for (std::string p : {"turbo", "seat", "turbo"}) ++sold[p];', ''),
        line('std::cout << sold["turbo"] << " " << sold.size() << "\\n";', '', ('What prints?', ['`2 2`', '`2 3`'], 0, '')),
    ], output='2 2', inc=('iostream', 'string', 'unordered_map')),
    quiz(
        ('Which map keeps keys sorted?', ['`std::map`', '`std::unordered_map`'], 0, ''),
        ('Danger of `m[key]` on a missing key?', ['It inserts a default value', 'It throws'], 0, ''),
    ),
    typealong('Best laps by driver', '''
        Input `5 Ava 58 Sam 57 Ava 56 Lee 60 Sam 59`, output:

        ```
        Ava 56
        Lee 60
        Sam 57
        ```
    ''', ['cpp.map', 'cpp.bindings', 'cpp.cin'], [
        walk('Read n (name, secs) pairs; keep the minimum per driver in a `std::map`; print in order', '', '',
             MAIN('int n;\nstd::cin >> n;\nstd::map<std::string, int> best;\nfor (int i = 0; i < n; ++i) {\n    std::string name;\n    int t;\n    std::cin >> name >> t;\n    auto it = best.find(name);\n    if (it == best.end() || t < it->second) best[name] = t;\n}\nfor (const auto& [name, t] : best) std::cout << name << " " << t << "\\n";'), '',
             [out('best', 'Ava 56\nLee 60\nSam 57', stdin='5 Ava 58 Sam 57 Ava 56 Lee 60 Sam 59\n')]),
    ], start=head('iostream', 'map', 'string')),
    assignment('Word count', '''
        Read n words and print how many times each appears, in alphabetical order (`word count`). Input `4 rx7 s13 rx7 fd` prints `fd 1`, `rx7 2`, `s13 1`.
    ''', ['Prints the counts in key order'],
        prog(MAIN('int n;\nstd::cin >> n;\nstd::map<std::string, int> counts;\nfor (int i = 0; i < n; ++i) {\n    std::string w;\n    std::cin >> w;\n    ++counts[w];\n}\nfor (const auto& [w, c] : counts) std::cout << w << " " << c << "\\n";'), ('iostream', 'map', 'string')),
        ['cpp.map', 'cpp.bindings', 'cpp.cin'], [out('Prints the counts in key order', 'fd 1\nrx7 2\ns13 1', stdin='4 rx7 s13 rx7 fd\n')], ['`++counts[w]`.']),
], [('map vs unordered_map?', 'map: sorted tree, O(log n). unordered_map: hash table, O(1) average.')])

lesson(2, 'Algorithms', 15, ['cpp.algorithms'], [
    teach('Don\'t write the loop', '''
        `<algorithm>` and `<numeric>` hold tested, optimised loops:

        ```cpp
        std::sort(v.begin(), v.end());
        std::sort(v.begin(), v.end(), [](auto& a, auto& b) { return a.secs < b.secs; });
        auto it = std::find_if(v.begin(), v.end(), pred);
        int n = std::count_if(v.begin(), v.end(), pred);
        int sum = std::accumulate(v.begin(), v.end(), 0);
        ```

        They work on iterator pairs (begin, one-past-end), like pointers in Module 5.
    '''),
    cread('sort and accumulate', [
        line('std::vector<int> laps{58, 61, 57};', ''),
        line('std::sort(laps.begin(), laps.end());', ''),
        line('std::cout << laps[0] << " " << std::accumulate(laps.begin(), laps.end(), 0) << "\\n";', '', ('What prints?', ['`57 176`', '`58 176`'], 0, '')),
    ], output='57 176', inc=('algorithm', 'iostream', 'numeric', 'vector')),
    teach('Custom comparisons', '''
        Pass a lambda to sort by any field, descending, or by several keys. `std::max_element` / `std::min_element` return iterators to the best element.
    '''),
    cread('find_if', [
        line('std::vector<int> laps{58, 61, 57};', ''),
        line('auto it = std::find_if(laps.begin(), laps.end(), [](int t) { return t > 60; });', ''),
        line('std::cout << (it != laps.end() ? *it : 0) << " at " << (it - laps.begin()) << "\\n";', '', ('What prints?', ['`61 at 1`', '`61 at 2`'], 0, '')),
    ], output='61 at 1', inc=('algorithm', 'iostream', 'vector')),
    quiz(
        ('What does `std::accumulate` do?', ['Sums (folds) a range', 'Sorts'], 0, ''),
        ('find_if returns ... when nothing matches', ['the end iterator', 'nullptr'], 0, ''),
    ),
    typealong('Leaderboard', '''
        ```
        1. Sam 57
        2. Ava 58
        3. Lee 60
        fast: 2
        ```
    ''', ['cpp.algorithms', 'cpp.struct', 'cpp.lambda'], [
        walk('Declare `struct Lap { std::string driver; int secs; };`', '', '', 'struct Lap {\n    std::string driver;\n    int secs;\n};', '',
             [pattern('struct', r'struct\s+Lap', 'Declare Lap.')]),
        walk('In main, sort a vector of laps by secs, print ranked, and `count_if` those under 59', '', '',
             MAIN('std::vector<Lap> laps{{"Ava", 58}, {"Lee", 60}, {"Sam", 57}};\nstd::sort(laps.begin(), laps.end(), [](const Lap& a, const Lap& b) { return a.secs < b.secs; });\nfor (std::size_t i = 0; i < laps.size(); ++i) std::cout << i + 1 << ". " << laps[i].driver << " " << laps[i].secs << "\\n";\nauto fast = std::count_if(laps.begin(), laps.end(), [](const Lap& l) { return l.secs < 59; });\nstd::cout << "fast: " << fast << "\\n";'), '',
             [out('board', '1. Sam 57\n2. Ava 58\n3. Lee 60\nfast: 2')]),
    ], start=head('algorithm', 'iostream', 'string', 'vector')),
    assignment('Top price', '''
        Given `std::vector<int> prices{900, 300, 1200, 150}`, print the largest with `std::max_element` and the total with `std::accumulate`: `max 1200, total 2550`.
    ''', ['Prints `max 1200, total 2550`', 'Uses the algorithms'],
        prog(MAIN('std::vector<int> prices{900, 300, 1200, 150};\nstd::cout << "max " << *std::max_element(prices.begin(), prices.end()) << ", total " << std::accumulate(prices.begin(), prices.end(), 0) << "\\n";'), ('algorithm', 'iostream', 'numeric', 'vector')),
        ['cpp.algorithms'], [out('Prints `max 1200, total 2550`', 'max 1200, total 2550'), pattern('Uses the algorithms', r'max_element[\s\S]*accumulate', 'Use max_element and accumulate.')], ['Dereference max_element\'s iterator.']),
], [('Why prefer std algorithms over hand loops?', 'They\'re tested, optimised and say what they do.')])

lesson(3, 'Sets', 12, ['cpp.set'], [
    teach('Unique values', '''
        `std::set<T>` keeps **unique**, sorted values; `std::unordered_set<T>` unique, hashed. Use them for membership checks and removing duplicates:

        ```cpp
        std::set<std::string> visited{"COTA", "Laguna"};
        visited.insert("COTA");      // ignored: already there
        visited.contains("Suzuka");  // false
        ```
    '''),
    cread('Dedupe', [
        line('std::vector<int> ids{7, 3, 7, 1, 3};', ''),
        line('std::set<int> unique(ids.begin(), ids.end());', ''),
        line('for (int x : unique) std::cout << x << " ";', ''),
        line('std::cout << "\\n";', '', ('What prints?', ['`1 3 7`', '`7 3 1`'], 0, '')),
    ], output='1 3 7', inc=('iostream', 'set', 'vector')),
    teach('Fast lookups', '''
        Checking `vector` membership is O(n) per lookup; a set is O(log n) or O(1). For "have we seen this?" inside a loop, a set turns O(n²) into O(n).
    '''),
    cread('Banned words', [
        line('std::unordered_set<std::string> banned{"spam", "scam"};', ''),
        line('int ok = 0;', ''),
        line('for (std::string w : {"race", "spam", "lap"}) if (!banned.contains(w)) ++ok;', ''),
        line('std::cout << ok << "\\n";', '', ('What prints?', ['`2`', '`3`'], 0, '')),
    ], output='2', inc=('iostream', 'string', 'unordered_set')),
    quiz(
        ('Inserting a duplicate into a set...', ['does nothing', 'adds a copy'], 0, ''),
        ('Why use a set for membership?', ['Fast lookups', 'Keeps duplicates'], 0, ''),
    ),
    typealong('Unique visitors', '''
        Input `6 ava sam ava lee sam ava`, output:

        ```
        3 unique: ava lee sam
        ```
    ''', ['cpp.set', 'cpp.cin'], [
        walk('Read n names into a `std::set` and print the count and the names', '', '',
             MAIN('int n;\nstd::cin >> n;\nstd::set<std::string> seen;\nfor (int i = 0; i < n; ++i) {\n    std::string s;\n    std::cin >> s;\n    seen.insert(s);\n}\nstd::cout << seen.size() << " unique:";\nfor (const auto& s : seen) std::cout << " " << s;\nstd::cout << "\\n";'), '',
             [out('unique', '3 unique: ava lee sam', stdin='6 ava sam ava lee sam ava\n')]),
    ], start=head('iostream', 'set', 'string')),
    assignment('First repeat', '''
        Read n numbers and print the first one that appears a second time (or `none`). Input `5 4 8 1 8 4` prints `8`.
    ''', ['Prints `8`'],
        prog(MAIN('int n;\nstd::cin >> n;\nstd::unordered_set<int> seen;\nfor (int i = 0; i < n; ++i) {\n    int x;\n    std::cin >> x;\n    if (seen.contains(x)) {\n        std::cout << x << "\\n";\n        return 0;\n    }\n    seen.insert(x);\n}\nstd::cout << "none\\n";'), ('iostream', 'unordered_set')),
        ['cpp.set', 'cpp.cin'], [out('Prints `8`', '8', stdin='5 4 8 1 8 4\n')], ['Check before inserting.']),
], [('What does std::set guarantee?', 'Unique, sorted elements.')])

lesson(4, 'Ranges', 12, ['cpp.ranges'], [
    teach('C++20 ranges', '''
        `<ranges>` lets algorithms take whole containers and chain lazy **views** with `|`:

        ```cpp
        std::ranges::sort(laps);
        auto fast = laps | std::views::filter([](int t) { return t < 58; })
                         | std::views::transform([](int t) { return t * 1000; });
        ```

        Views compute on demand, without building intermediate vectors.
    '''),
    cread('A pipeline', [
        line('std::vector<int> laps{58, 61, 57, 59};', ''),
        line('for (int ms : laps | std::views::filter([](int t) { return t < 60; }) | std::views::transform([](int t) { return t * 1000; }))', ''),
        line('    std::cout << ms << " ";', ''),
        line('std::cout << "\\n";', '', ('What prints?', ['`58000 57000 59000`', '`58 57 59`'], 0, '')),
    ], output='58000 57000 59000', inc=('iostream', 'ranges', 'vector')),
    teach('Handy views', '''
        `std::views::iota(1, 6)` counts 1..5; `views::take(n)`, `views::drop(n)`, `views::reverse`. `std::ranges::max`, `find`, `count_if` all accept containers directly.
    '''),
    cread('iota and reverse', [
        line('for (int i : std::views::iota(1, 4) | std::views::reverse) std::cout << i << " ";', ''),
        line('std::cout << "GO\\n";', '', ('What prints?', ['`3 2 1 GO`', '`1 2 3 GO`'], 0, '')),
    ], output='3 2 1 GO', inc=('iostream', 'ranges')),
    quiz(
        ('Are views computed eagerly?', ['No, lazily on demand', 'Yes'], 0, ''),
        ('`std::ranges::sort(v)` vs `std::sort`?', ['Takes the container directly', 'Slower'], 0, ''),
    ),
    typealong('Top three', '''
        ```
        top: 57 58 59
        ```
    ''', ['cpp.ranges', 'cpp.algorithms', 'cpp.lambda'], [
        walk('Sort with `std::ranges::sort`, then print the first three with `views::take(3)`', '', '',
             MAIN('std::vector<int> laps{61, 58, 63, 57, 59};\nstd::ranges::sort(laps);\nstd::cout << "top:";\nfor (int t : laps | std::views::take(3)) std::cout << " " << t;\nstd::cout << "\\n";'), '',
             [out('top', 'top: 57 58 59')]),
    ], start=head('algorithm', 'iostream', 'ranges', 'vector')),
    assignment('Even squares', '''
        Print the squares of the even numbers from 1 to 10 using `std::views::iota(1, 11)`, `filter` and `transform`, separated by spaces: `4 16 36 64 100`.
    ''', ['Prints `4 16 36 64 100`', 'Uses views'],
        prog(MAIN('bool first = true;\nfor (int x : std::views::iota(1, 11) | std::views::filter([](int n) { return n % 2 == 0; }) | std::views::transform([](int n) { return n * n; })) {\n    if (!first) std::cout << " ";\n    std::cout << x;\n    first = false;\n}\nstd::cout << "\\n";'), ('iostream', 'ranges')),
        ['cpp.ranges', 'cpp.lambda'], [out('Prints `4 16 36 64 100`', '4 16 36 64 100'), pattern('Uses views', r'views::filter[\s\S]*views::transform', 'Chain filter and transform.')], ['Track the first element for spacing.']),
], [('What is a view?', 'A lazy, non-owning range adaptor like filter or transform.')])
