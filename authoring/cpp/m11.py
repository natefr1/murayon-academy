# C++ Module 11: generic programming.
MOD[0] = 'cpp-m11'

CONCEPTS.update({
    'cpp.fn-template': 'function templates',
    'cpp.class-template': 'class templates',
    'cpp.concepts': 'C++20 concepts',
})

lesson(1, 'Function templates', 15, ['cpp.fn-template'], [
    teach('Write once, any type', '''
        A **template** is a recipe the compiler fills in per type:

        ```cpp
        template <typename T>
        T biggest(const T& a, const T& b) {
            return a > b ? a : b;
        }
        biggest(3, 7);           // T = int
        biggest(2.5, 1.5);       // T = double
        ```

        Each type used generates its own compiled function, so there's no run-time cost. The whole standard library (`vector<T>`, `sort`) is templates.
    '''),
    cread('Deduction', [
        line('std::cout << biggest(3, 7) << " " << biggest(std::string("RX-7"), std::string("S13")) << "\\n";', 'Strings compare alphabetically.', ('What prints?', ['`7 S13`', '`7 RX-7`'], 0, '')),
    ], output='7 S13', inc=('iostream', 'string'), pre=[line('template <typename T>', ''), line('T biggest(const T& a, const T& b) { return a > b ? a : b; }', '')]),
    teach('Templates live in headers', '''
        The compiler needs the template's full body wherever it's used, so templates are defined in headers, not `.cpp` files. Error messages can be long; read the first error line.
    '''),
    cread('Generic sum', [
        line('std::vector<double> boost{0.8, 1.2};', ''),
        line('std::cout << sum(boost) << " " << sum(std::vector<int>{1, 2, 3}) << "\\n";', '', ('What prints?', ['`2 6`', '`2.0 6`'], 0, '')),
    ], output='2 6', inc=('iostream', 'vector'), pre=[line('template <typename T>', ''), line('T sum(const std::vector<T>& v) { T s{}; for (const T& x : v) s += x; return s; }', '`T s{}` starts at zero for numbers.')]),
    quiz(
        ('When are templates instantiated?', ['At compile time, per type used', 'At run time'], 0, ''),
        ('Where do template definitions go?', ['Headers', 'Only .cpp files'], 0, ''),
    ),
    typealong('Generic helpers', '''
        ```
        7 2.5 S13
        3
        ```
    ''', ['cpp.fn-template', 'cpp.vector'], [
        walk('Write `template <typename T> T clampTo(T v, T lo, T hi)`', '', '', 'template <typename T>\nT clampTo(T v, T lo, T hi) {\n    if (v < lo) return lo;\n    if (v > hi) return hi;\n    return v;\n}', '',
             [pattern('tmpl', r'template\s*<\s*typename\s+T\s*>\s*T\s+clampTo', 'Declare the template.')]),
        walk('Write `template <typename T> int countEq(const std::vector<T>& v, const T& x)`', '', '', 'template <typename T>\nint countEq(const std::vector<T>& v, const T& x) {\n    int n = 0;\n    for (const T& e : v) {\n        if (e == x) ++n;\n    }\n    return n;\n}', '',
             [pattern('count', r'int\s+countEq\s*\(\s*const\s+std::vector\s*<\s*T\s*>\s*&', 'Take a vector of T.')]),
        walk('Use them with int, double and string', '', '', MAIN('std::cout << clampTo(9, 0, 7) << " " << clampTo(2.5, 0.0, 3.0) << " " << clampTo(std::string("S13"), std::string("A"), std::string("Z")) << "\\n";\nstd::cout << countEq(std::vector<int>{1, 7, 7, 3, 7}, 7) << "\\n";'), '',
             [out('tmpl', '7 2.5 S13\n3')]),
    ], start=head('iostream', 'string', 'vector')),
    assignment('Generic swap-if', '''
        Write `template <typename T> void sortTwo(T& a, T& b)` that swaps them if `b < a`. Use it on ints 9, 4 and strings `"sam"`, `"ava"`, printing `4 9 ava sam`.
    ''', ['Prints `4 9 ava sam`'],
        prog('template <typename T>\nvoid sortTwo(T& a, T& b) {\n    if (b < a) {\n        T t = a;\n        a = b;\n        b = t;\n    }\n}\n\n' + MAIN('int x = 9, y = 4;\nstd::string p = "sam", q = "ava";\nsortTwo(x, y);\nsortTwo(p, q);\nstd::cout << x << " " << y << " " << p << " " << q << "\\n";'), ('iostream', 'string')),
        ['cpp.fn-template'], [out('Prints `4 9 ava sam`', '4 9 ava sam')], ['Take both by reference.']),
], [('What is a function template?', 'A recipe the compiler turns into a function for each type used.')])

lesson(2, 'Class templates', 15, ['cpp.class-template'], [
    teach('Generic containers', '''
        ```cpp
        template <typename T, std::size_t N>
        class Ring {
            std::array<T, N> data{};
            std::size_t next = 0;
        public:
            void push(const T& x) { data[next] = x; next = (next + 1) % N; }
        };
        Ring<double, 8> rpmHistory;
        ```

        Template parameters can be types (`T`) or values (`N`). A ring buffer like this is how telemetry keeps the last N samples without allocating.
    '''),
    cread('A generic pair', [
        line('Box<int> a{255};', ''),
        line('Box<std::string> b{"RX-7"};', ''),
        line('std::cout << a.get() + 1 << " " << b.get() << "\\n";', '', ('What prints?', ['`256 RX-7`', 'An error'], 0, '')),
    ], output='256 RX-7', inc=('iostream', 'string'), pre=[line('template <typename T>', ''), line('class Box { T value; public: explicit Box(T v) : value(v) {} T get() const { return value; } };', '')]),
    teach('CTAD', '''
        Since C++17 the compiler can often deduce class template arguments: `std::vector v{1, 2, 3};` is `std::vector<int>`; `std::pair p{"Ava", 58};` too.
    '''),
    cread('Deduced', [
        line('std::vector v{58, 61, 57};', 'Deduced as std::vector<int>.'),
        line('std::pair p{"Ava", 58};', ''),
        line('std::cout << v.size() << " " << p.second << "\\n";', '', ('What prints?', ['`3 58`', 'An error'], 0, '')),
    ], output='3 58', inc=('iostream', 'utility', 'vector')),
    quiz(
        ('Can template parameters be values?', ['Yes, like `std::size_t N`', 'No'], 0, ''),
        ('What is CTAD?', ['Class template argument deduction', 'A container'], 0, ''),
    ),
    typealong('Telemetry ring buffer', '''
        ```
        avg of last 3: 7000
        ```
    ''', ['cpp.class-template', 'cpp.fn-template', 'cpp.array'], [
        walk('Write `template <typename T, std::size_t N> class Ring` with `push`, `size` and `average`', '', '',
             'template <typename T, std::size_t N>\nclass Ring {\n    std::array<T, N> data{};\n    std::size_t next = 0;\n    std::size_t count = 0;\npublic:\n    void push(const T& x) {\n        data[next] = x;\n        next = (next + 1) % N;\n        if (count < N) ++count;\n    }\n    std::size_t size() const { return count; }\n    T average() const {\n        T s{};\n        for (std::size_t i = 0; i < count; ++i) s += data[i];\n        return s / static_cast<T>(count);\n    }\n};', 'Older samples are overwritten.',
             [pattern('ring', r'template\s*<\s*typename\s+T\s*,\s*std::size_t\s+N\s*>', 'Template on type and size.')]),
        walk('Push 5 rpm values into a `Ring<int, 3>` and print the average of the last 3', '', '',
             MAIN('Ring<int, 3> rpm;\nfor (int r : {3000, 4000, 6500, 7000, 7500}) rpm.push(r);\nstd::cout << "avg of last " << rpm.size() << ": " << rpm.average() << "\\n";'), '(6500 + 7000 + 7500) / 3.',
             [out('ring', 'avg of last 3: 7000')]),
    ], start=head('array', 'cstddef', 'iostream')),
    assignment('Generic stack', '''
        Write `template <typename T> class Stack` using a `std::vector<T>` with `push`, `pop` (returns the top and removes it) and `empty`. Push 1, 2, 3 then pop everything, printing `3 2 1`.
    ''', ['Prints `3 2 1`'],
        prog('template <typename T>\nclass Stack {\n    std::vector<T> items;\npublic:\n    void push(const T& x) { items.push_back(x); }\n    T pop() {\n        T top = items.back();\n        items.pop_back();\n        return top;\n    }\n    bool empty() const { return items.empty(); }\n};\n\n' + MAIN('Stack<int> s;\nfor (int i = 1; i <= 3; ++i) s.push(i);\nbool first = true;\nwhile (!s.empty()) {\n    if (!first) std::cout << " ";\n    std::cout << s.pop();\n    first = false;\n}\nstd::cout << "\\n";'), ('iostream', 'vector')),
        ['cpp.class-template', 'cpp.vector'], [out('Prints `3 2 1`', '3 2 1')], ['Wrap a vector.']),
], [('Example of a non-type template parameter?', 'The size N in std::array<T, N>.')])

lesson(3, 'Concepts', 15, ['cpp.concepts'], [
    teach('Constraining templates', '''
        Unconstrained templates accept anything and fail with huge errors deep inside. C++20 **concepts** state requirements up front:

        ```cpp
        #include <concepts>
        template <std::integral T>
        T gcd(T a, T b) { ... }

        template <typename T>
        concept HasHp = requires(T t) { { t.hp } -> std::convertible_to<int>; };
        ```

        Calling with the wrong type gives one clear error: "constraints not satisfied".
    '''),
    cread('A standard concept', [
        line('std::cout << twice(21) << " " << twice(1.5) << "\\n";', 'twice accepts only integer and floating-point types.', ('What prints?', ['`42 3`', 'An error'], 0, '')),
    ], output='42 3', inc=('concepts', 'iostream'), pre=[line('template <typename T>', ''), line('    requires std::integral<T> || std::floating_point<T>', 'A requires-clause.'), line('T twice(T x) { return x * 2; }', '')]),
    teach('Your own concepts', '''
        ```cpp
        template <typename T>
        concept Vehicle = requires(const T& v) {
            { v.topSpeed() } -> std::convertible_to<int>;
        };
        void race(const Vehicle auto& a, const Vehicle auto& b);
        ```

        `Vehicle auto&` is shorthand for a constrained template parameter. Concepts give compile-time interfaces with zero run-time cost (unlike virtual functions).
    '''),
    cread('requires expression', [
        line('std::cout << describe(Car{250}) << "\\n";', '', ('What prints?', ['`top 250`', 'An error'], 0, '')),
    ], output='top 250', inc=('concepts', 'iostream', 'string'),
       pre=[line('template <typename T> concept Fast = requires(const T& v) { { v.top } -> std::convertible_to<int>; };', ''),
            line('struct Car { int top; };', ''),
            line('std::string describe(const Fast auto& v) { return "top " + std::to_string(v.top); }', '')]),
    quiz(
        ('What do concepts improve?', ['Error messages and documented requirements', 'Run-time speed'], 0, ''),
        ('Run-time cost of concepts?', ['None', 'A vtable lookup'], 0, ''),
    ),
    typealong('Constrained average', '''
        ```
        58
        1.25
        ```
    ''', ['cpp.concepts', 'cpp.fn-template', 'cpp.vector'], [
        walk('Declare `template <typename T> concept Number = std::integral<T> || std::floating_point<T>;`', '', '', 'template <typename T>\nconcept Number = std::integral<T> || std::floating_point<T>;', '',
             [pattern('concept', r'concept\s+Number\s*=', 'Declare the concept.')]),
        walk('Write `template <Number T> T average(const std::vector<T>& v)`', '', '', 'template <Number T>\nT average(const std::vector<T>& v) {\n    T s{};\n    for (const T& x : v) s += x;\n    return s / static_cast<T>(v.size());\n}', '`average(std::vector<std::string>{})` would now give a clear error.',
             [pattern('use', r'template\s*<\s*Number\s+T\s*>', 'Constrain T with Number.')]),
        walk('Print the average of `{57, 59}` and `{1.0, 1.5}`', '', '', MAIN('std::cout << average(std::vector<int>{57, 59}) << "\\n";\nstd::cout << average(std::vector<double>{1.0, 1.5}) << "\\n";'), '',
             [out('avg', '58\n1.25')]),
    ], start=head('concepts', 'iostream', 'vector')),
    assignment('Has a name', '''
        Declare `template <typename T> concept Named = requires(const T& x) { { x.name } -> std::convertible_to<std::string>; };` and `std::string hello(const Named auto& x)` returning `Hello, NAME`. Call it with `struct Driver { std::string name; };` for Ava.
    ''', ['Prints `Hello, Ava`', 'Uses a concept'],
        prog('template <typename T>\nconcept Named = requires(const T& x) {\n    { x.name } -> std::convertible_to<std::string>;\n};\n\nstruct Driver {\n    std::string name;\n};\n\nstd::string hello(const Named auto& x) {\n    return "Hello, " + x.name;\n}\n\n' + MAIN('std::cout << hello(Driver{"Ava"}) << "\\n";'), ('concepts', 'iostream', 'string')),
        ['cpp.concepts'], [out('Prints `Hello, Ava`', 'Hello, Ava'), pattern('Uses a concept', r'concept\s+Named', 'Declare the concept.')], ['`Named auto&` parameter.']),
], [('What is a C++20 concept?', 'A named compile-time requirement on template parameters.')])
