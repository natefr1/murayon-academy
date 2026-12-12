# C++ Module 12: error management.
MOD[0] = 'cpp-m12'

CONCEPTS.update({
    'cpp.exceptions': 'throw, try and catch',
    'cpp.exception-safety': 'exception safety and noexcept',
    'cpp.error-values': 'error values: optional, error codes, assertions',
})

lesson(1, 'Exceptions', 15, ['cpp.exceptions'], [
    teach('throw and catch', '''
        ```cpp
        #include <stdexcept>
        double average(const std::vector<int>& v) {
            if (v.empty()) throw std::invalid_argument("no laps");
            ...
        }
        try {
            average({});
        } catch (const std::exception& e) {
            std::cerr << e.what();
        }
        ```

        Throw standard types (`std::invalid_argument`, `std::runtime_error`, `std::out_of_range`) or your own classes derived from `std::exception`. Catch by `const&`.
    '''),
    cread('Catching', [
        line('try {', ''),
        line('    std::vector<int> v{1, 2};', ''),
        line('    std::cout << v.at(5);', 'at() throws std::out_of_range.'),
        line('} catch (const std::out_of_range& e) {', ''),
        line('    std::cout << "out of range\\n";', ''),
        line('}', '', ('What prints?', ['`out of range`', 'A crash'], 0, '')),
    ], output='out of range', inc=('iostream', 'stdexcept', 'vector')),
    teach('Custom exceptions', '''
        ```cpp
        class PartNotFound : public std::runtime_error {
        public:
            explicit PartNotFound(const std::string& p) : std::runtime_error("no part: " + p) {}
        };
        ```

        Catch the most specific types first. An uncaught exception terminates the program.
    '''),
    cread('Most specific first', [
        line('try { throw PartNotFound("wing"); }', ''),
        line('catch (const PartNotFound& e) { std::cout << "specific: " << e.what() << "\\n"; }', ''),
        line('catch (const std::exception& e) { std::cout << "general\\n"; }', '', ('What prints?', ['`specific: no part: wing`', '`general`'], 0, '')),
    ], output='specific: no part: wing', inc=('iostream', 'stdexcept', 'string'),
       pre=[line('struct PartNotFound : std::runtime_error { explicit PartNotFound(const std::string& p) : std::runtime_error("no part: " + p) {} };', '')]),
    quiz(
        ('How should you catch exceptions?', ['By const reference', 'By value'], 0, ''),
        ('Which catch block goes first?', ['The most specific type', 'std::exception'], 0, ''),
    ),
    typealong('Safe average', '''
        ```
        58
        error: no laps
        ```
    ''', ['cpp.exceptions', 'cpp.vector'], [
        walk('Write `double average(const std::vector<int>& v)` throwing `std::invalid_argument("no laps")` when empty', '', '',
             'double average(const std::vector<int>& v) {\n    if (v.empty()) throw std::invalid_argument("no laps");\n    double s = 0;\n    for (int x : v) s += x;\n    return s / v.size();\n}', '',
             [pattern('throw', r'throw\s+std::invalid_argument', 'Throw std::invalid_argument.')]),
        walk('Call it on `{57, 59}` and `{}` inside try/catch, printing the result or `error: …`', '', '',
             MAIN('for (const std::vector<int>& laps : {std::vector<int>{57, 59}, std::vector<int>{}}) {\n    try {\n        std::cout << average(laps) << "\\n";\n    } catch (const std::exception& e) {\n        std::cout << "error: " << e.what() << "\\n";\n    }\n}'), '',
             [out('avg', '58\nerror: no laps')]),
    ], start=head('iostream', 'stdexcept', 'vector')),
    assignment('Checked withdraw', '''
        Write `int withdraw(int balance, int amount)` that throws `std::runtime_error("insufficient funds")` if amount > balance, else returns the new balance. Print `withdraw(100, 30)`, then catch and print the message from `withdraw(100, 300)`.
    ''', ['Prints `70` then `insufficient funds`'],
        prog('int withdraw(int balance, int amount) {\n    if (amount > balance) throw std::runtime_error("insufficient funds");\n    return balance - amount;\n}\n\n' + MAIN('std::cout << withdraw(100, 30) << "\\n";\ntry {\n    withdraw(100, 300);\n} catch (const std::exception& e) {\n    std::cout << e.what() << "\\n";\n}'), ('iostream', 'stdexcept')),
        ['cpp.exceptions'], [out('Prints `70` then `insufficient funds`', '70\ninsufficient funds')], ['`e.what()`.']),
], [('What does e.what() return?', 'The exception\'s message.')])

lesson(2, 'Exception safety', 12, ['cpp.exception-safety'], [
    teach('RAII makes it safe', '''
        When an exception is thrown, the stack **unwinds**: destructors of every local object run. With RAII (Module 6) nothing leaks:

        ```cpp
        void save() {
            auto buf = std::make_unique<char[]>(1024);
            std::lock_guard lock(m);
            writeFile();          // throws?  buf freed, lock released
        }
        ```

        Raw `new`/`delete` and manual `unlock()` are where exception bugs hide.
    '''),
    cread('Unwinding', [
        line('try {', ''),
        line('    Tracer t("buffer");', ''),
        line('    throw std::runtime_error("disk full");', ''),
        line('} catch (const std::exception& e) {', ''),
        line('    std::cout << "caught " << e.what() << "\\n";', ''),
        line('}', '', ('Which comes first?', ['`free buffer`', '`caught disk full`'], 0, 'Destructors run before the handler.')),
    ], output='open buffer\nfree buffer\ncaught disk full', inc=('iostream', 'stdexcept', 'string'),
       pre=[line('struct Tracer { std::string n; Tracer(std::string s) : n(s) { std::cout << "open " << n << "\\n"; } ~Tracer() { std::cout << "free " << n << "\\n"; } };', '')]),
    teach('noexcept', '''
        Mark functions that can't throw `noexcept`: destructors (implicitly), move constructors, swaps. `std::vector` only uses your move constructor when growing if it's `noexcept`; otherwise it copies, which is slower.
    '''),
    cread('noexcept query', [
        line('std::cout << noexcept(safe()) << noexcept(risky()) << "\\n";', 'The noexcept operator checks at compile time.', ('What prints?', ['`10`', '`11`'], 0, '')),
    ], output='10', pre=[line('int safe() noexcept { return 1; }', ''), line('int risky() { return 2; }', '')]),
    quiz(
        ('What runs during stack unwinding?', ['Destructors of local objects', 'Nothing'], 0, ''),
        ('Why make move constructors noexcept?', ['So containers will use them when growing', 'Style'], 0, ''),
    ),
    typealong('Transaction rollback', '''
        ```
        begin
        rollback
        failed: card declined
        begin
        commit
        ```
    ''', ['cpp.exception-safety', 'cpp.exceptions', 'cpp.raii'], [
        walk('Write `class Transaction` that prints `begin`, has `commit()`, and prints `rollback` in its destructor if not committed', 'An RAII guard.', '',
             'class Transaction {\n    bool done = false;\npublic:\n    Transaction() { std::cout << "begin\\n"; }\n    void commit() {\n        done = true;\n        std::cout << "commit\\n";\n    }\n    ~Transaction() {\n        if (!done) std::cout << "rollback\\n";\n    }\n};', '',
             [pattern('guard', r'~Transaction\s*\(\s*\)', 'Write the destructor.')]),
        walk('Write `void pay(bool ok)` that opens a Transaction, throws `std::runtime_error("card declined")` if !ok, else commits; call it with false (catch) and true', '', '',
             'void pay(bool ok) {\n    Transaction tx;\n    if (!ok) throw std::runtime_error("card declined");\n    tx.commit();\n}\n\n' + MAIN('try {\n    pay(false);\n} catch (const std::exception& e) {\n    std::cout << "failed: " << e.what() << "\\n";\n}\npay(true);'), '',
             [out('tx', 'begin\nrollback\nfailed: card declined\nbegin\ncommit')]),
    ], start=head('iostream', 'stdexcept')),
    assignment('Lock guard', '''
        Write `struct Lock { Lock() { std::cout << "lock\\n"; } ~Lock() { std::cout << "unlock\\n"; } };` and a function `void work()` that creates a Lock then throws `std::runtime_error("boom")`. Call it in try/catch and print `caught boom`.
    ''', ['Prints `lock`, `unlock`, `caught boom`'],
        prog('struct Lock {\n    Lock() { std::cout << "lock\\n"; }\n    ~Lock() { std::cout << "unlock\\n"; }\n};\n\nvoid work() {\n    Lock l;\n    throw std::runtime_error("boom");\n}\n\n' + MAIN('try {\n    work();\n} catch (const std::exception& e) {\n    std::cout << "caught " << e.what() << "\\n";\n}'), ('iostream', 'stdexcept')),
        ['cpp.exception-safety', 'cpp.exceptions'], [out('Prints `lock`, `unlock`, `caught boom`', 'lock\nunlock\ncaught boom')], ['The destructor runs during unwinding.']),
], [('Why is RAII essential with exceptions?', 'Destructors run during unwinding, so resources are always released.')])

lesson(3, 'Error values and assertions', 12, ['cpp.error-values'], [
    teach('Not every error is exceptional', '''
        Options:

        - **Exceptions**: rare failures far from where they're handled.
        - **std::optional** / a result struct: expected "no answer" cases (lookup misses, parse failures).
        - **Error codes**: hot paths, C APIs, games that disable exceptions.
        - **assert(cond)**: programmer bugs; checks in debug builds, removed with `-DNDEBUG`.

        Never use assert for user input: it vanishes in release builds.
    '''),
    cread('A result struct', [
        line('auto r = parseGear("R");', ''),
        line('std::cout << (r.ok ? "ok" : r.error) << "\\n";', '', ('What prints?', ['`gear must be 1-6`', '`ok`'], 0, '')),
    ], output='gear must be 1-6', inc=('iostream', 'string'),
       pre=[line('struct Result { bool ok; int value; std::string error; };', ''),
            line('Result parseGear(const std::string& s) { if (s.size() == 1 && s[0] >= \'1\' && s[0] <= \'6\') return {true, s[0] - \'0\', ""}; return {false, 0, "gear must be 1-6"}; }', '')]),
    teach('assert', '''
        ```cpp
        #include <cassert>
        assert(index < size && "index out of range");
        ```

        A failing assert stops the program and prints the condition and line: perfect for catching your own mistakes early.
    '''),
    cread('Assert passes', [
        line('int laps = 12;', ''),
        line('assert(laps > 0);', 'True, so nothing happens.'),
        line('std::cout << "ok\\n";', '', ('What prints?', ['`ok`', 'An assertion failure'], 0, '')),
    ], output='ok', inc=('cassert', 'iostream')),
    quiz(
        ('Should assert check user input?', ['No: it disappears in release builds', 'Yes'], 0, ''),
        ('Good fit for std::optional?', ['A lookup that may find nothing', 'Out of memory'], 0, ''),
    ),
    typealong('Validate a setup', '''
        ```
        ok: 32 psi
        error: pressure 80 out of range
        ```
    ''', ['cpp.error-values', 'cpp.struct', 'cpp.string'], [
        walk('Declare `struct Check { bool ok; std::string message; };` and `Check checkPressure(int psi)` (valid 20..45)', '', '',
             'struct Check {\n    bool ok;\n    std::string message;\n};\n\nCheck checkPressure(int psi) {\n    if (psi < 20 || psi > 45) return {false, "pressure " + std::to_string(psi) + " out of range"};\n    return {true, std::to_string(psi) + " psi"};\n}', '',
             [pattern('check', r'Check\s+checkPressure\s*\(\s*int\s+psi\s*\)', 'Return a Check.')]),
        walk('Check 32 and 80, printing `ok: …` or `error: …`', '', '', MAIN('for (int p : {32, 80}) {\n    Check c = checkPressure(p);\n    std::cout << (c.ok ? "ok: " : "error: ") << c.message << "\\n";\n}'), '',
             [out('psi', 'ok: 32 psi\nerror: pressure 80 out of range')]),
    ], start=head('iostream', 'string')),
    assignment('Safe divide', '''
        Write `std::optional<int> safeDiv(int a, int b)` returning nullopt when b is 0. Print `safeDiv(10, 2).value_or(-1)` and `safeDiv(1, 0).value_or(-1)`.
    ''', ['Prints `5` then `-1`'],
        prog('std::optional<int> safeDiv(int a, int b) {\n    if (b == 0) return std::nullopt;\n    return a / b;\n}\n\n' + MAIN('std::cout << safeDiv(10, 2).value_or(-1) << "\\n" << safeDiv(1, 0).value_or(-1) << "\\n";'), ('iostream', 'optional')),
        ['cpp.error-values', 'cpp.optional'], [out('Prints `5` then `-1`', '5\n-1')], ['Same as half() in Module 9.']),
], [('When use assert?', 'For programmer bugs during development, never for user input.')])
