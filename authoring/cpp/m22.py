# C++ Module 22: production C++.
MOD[0] = 'cpp-m22'

CONCEPTS.update({
    'cpp.testing': 'unit testing C++',
    'cpp.config': 'configuration and command-line arguments',
    'cpp.shipping': 'warnings, CI and shipping',
})

lesson(1, 'Testing C++', 15, ['cpp.testing'], [
    teach('Tests keep fast code correct', '''
        Real projects use **GoogleTest**, **Catch2** or **doctest**:

        ```cpp
        TEST_CASE("best lap") {
            CHECK(best({58, 57, 61}) == 57);
        }
        ```

        Run tests in CI on every push, with sanitizers on. Here you'll build a tiny macro-based framework to see how they work.
    '''),
    cread('A CHECK macro', [
        line('CHECK(2 + 2 == 4);', ''),
        line('CHECK(1 > 2);', ''),
        line('std::cout << failures << " failure(s)\\n";', '', ('What is the last line?', ['`1 failure(s)`', '`0 failure(s)`'], 0, '')),
    ], output='FAIL line 6: 1 > 2\n1 failure(s)',
       pre=[line('int failures = 0;', ''), line('#define CHECK(cond) do { if (!(cond)) { ++failures; std::cout << "FAIL line " << __LINE__ << ": " #cond "\\n"; } } while (0)', '`#cond` turns the expression into text; `__LINE__` is the line number.')]),
    teach('What to test', '''
        Edge cases: empty input, one element, maximum values, negative numbers, invalid input (expect an exception). A bug fix always comes with a test that would have caught it.
    '''),
    cread('Expecting an exception', [
        line('bool threw = false;', ''),
        line('try { std::vector<int>{}.at(0); } catch (const std::out_of_range&) { threw = true; }', ''),
        line('std::cout << (threw ? "pass" : "fail") << "\\n";', '', ('What prints?', ['`pass`', '`fail`'], 0, '')),
    ], output='pass', inc=('iostream', 'stdexcept', 'vector')),
    quiz(
        ('Name a C++ test framework.', ['GoogleTest / Catch2 / doctest', 'npm'], 0, ''),
        ('A bug fix should come with...', ['a test that reproduces the bug', 'a comment'], 0, ''),
    ),
    typealong('Tested gear calculator', '''
        ```
        5 passed, 0 failed
        ```
    ''', ['cpp.testing', 'cpp.preprocessor', 'cpp.exceptions'], [
        walk('Write `int gearFor(int kmh)` (1 under 30, 2 under 60, 3 under 90, 4 under 130, else 5; throws `std::invalid_argument` for negatives)', '', '',
             'int gearFor(int kmh) {\n    if (kmh < 0) throw std::invalid_argument("negative speed");\n    if (kmh < 30) return 1;\n    if (kmh < 60) return 2;\n    if (kmh < 90) return 3;\n    if (kmh < 130) return 4;\n    return 5;\n}', '',
             [pattern('fn', r'int\s+gearFor\s*\(\s*int\s+kmh\s*\)', 'Write gearFor.')]),
        walk('Write a `CHECK` macro counting passes and failures, check 4 boundaries and the exception, then print the summary', '', '',
             'int passed = 0, failed = 0;\n#define CHECK(cond) do { if (cond) ++passed; else { ++failed; std::cout << "FAIL: " #cond "\\n"; } } while (0)\n\n' + MAIN('CHECK(gearFor(0) == 1);\nCHECK(gearFor(30) == 2);\nCHECK(gearFor(129) == 4);\nCHECK(gearFor(200) == 5);\nbool threw = false;\ntry {\n    gearFor(-1);\n} catch (const std::invalid_argument&) {\n    threw = true;\n}\nCHECK(threw);\nstd::cout << passed << " passed, " << failed << " failed\\n";'), '',
             [out('tests', '5 passed, 0 failed')]),
    ], start=head('iostream', 'stdexcept')),
    assignment('Test clamp', '''
        Write `int clampTo(int v, int lo, int hi)` and a `CHECK` macro like the walkthrough's. Check `clampTo(5, 0, 10) == 5`, `clampTo(-3, 0, 10) == 0`, `clampTo(99, 0, 10) == 10`, then print `3 passed, 0 failed`.
    ''', ['Prints `3 passed, 0 failed`'],
        prog('int clampTo(int v, int lo, int hi) {\n    if (v < lo) return lo;\n    if (v > hi) return hi;\n    return v;\n}\n\nint passed = 0, failed = 0;\n#define CHECK(cond) do { if (cond) ++passed; else { ++failed; std::cout << "FAIL: " #cond "\\n"; } } while (0)\n\n' + MAIN('CHECK(clampTo(5, 0, 10) == 5);\nCHECK(clampTo(-3, 0, 10) == 0);\nCHECK(clampTo(99, 0, 10) == 10);\nstd::cout << passed << " passed, " << failed << " failed\\n";')),
        ['cpp.testing', 'cpp.preprocessor'], [out('Prints `3 passed, 0 failed`', '3 passed, 0 failed')], ['Copy the CHECK macro.']),
], [('Why test edge cases?', 'Bugs cluster at boundaries: empty, max, negative, invalid.')])

lesson(2, 'Configuration and arguments', 12, ['cpp.config'], [
    teach('main(argc, argv)', '''
        Command-line tools receive arguments:

        ```cpp
        int main(int argc, char* argv[]) {
            std::vector<std::string_view> args(argv + 1, argv + argc);
        }
        ```

        `spintech --rotors 2 --boost 1.2`. Parse once into a typed `Config` struct, validate it, and print a clear usage message on errors. Environment variables: `std::getenv("NAME")` (may return nullptr).
    '''),
    cread('Parsing a list of arguments', [
        line('std::vector<std::string> args{"--rotors", "3", "--boost", "1.2"};', 'Stands in for argv.'),
        line('Config c = parse(args);', ''),
        line('std::cout << c.rotors << " " << c.boost << "\\n";', '', ('What prints?', ['`3 1.2`', '`2 1`'], 0, '')),
    ], output='3 1.2', inc=('iostream', 'string', 'vector'),
       pre=[line('struct Config { int rotors = 2; double boost = 1.0; };', 'Defaults.'),
            line('Config parse(const std::vector<std::string>& a) { Config c; for (std::size_t i = 0; i + 1 < a.size(); i += 2) { if (a[i] == "--rotors") c.rotors = std::stoi(a[i + 1]); else if (a[i] == "--boost") c.boost = std::stod(a[i + 1]); } return c; }', '')]),
    teach('Fail fast', '''
        Unknown flags and bad values should stop the program at startup with a message and a non-zero exit code (`return 1;`), not misbehave later.
    '''),
    cread('getenv', [
        line('const char* home = std::getenv("MURAYON_NOT_SET");', ''),
        line('std::cout << (home ? home : "default") << "\\n";', 'Always handle nullptr.', ('What prints?', ['`default`', 'A crash'], 0, '')),
    ], output='default', inc=('cstdlib', 'iostream')),
    quiz(
        ('What is argv[0]?', ['The program name', 'The first user argument'], 0, ''),
        ('std::getenv returns ... when unset', ['nullptr', 'an empty string'], 0, ''),
    ),
    typealong('Validated config', '''
        ```
        ok: 2 rotors, 1.4 bar
        error: unknown flag --nitro
        ```
    ''', ['cpp.config', 'cpp.exceptions', 'cpp.struct'], [
        walk('Write `struct Config` and `Config parse(const std::vector<std::string>& a)` throwing `std::invalid_argument("unknown flag " + flag)`', '', '',
             'struct Config {\n    int rotors = 2;\n    double boost = 1.0;\n};\n\nConfig parse(const std::vector<std::string>& a) {\n    Config c;\n    for (std::size_t i = 0; i + 1 < a.size(); i += 2) {\n        if (a[i] == "--rotors") c.rotors = std::stoi(a[i + 1]);\n        else if (a[i] == "--boost") c.boost = std::stod(a[i + 1]);\n        else throw std::invalid_argument("unknown flag " + a[i]);\n    }\n    return c;\n}', '',
             [pattern('parse', r'throw\s+std::invalid_argument', 'Reject unknown flags.')]),
        walk('Parse a good and a bad argument list, printing the config or the error', '', '',
             MAIN('std::vector<std::vector<std::string>> runs{{"--boost", "1.4"}, {"--nitro", "1"}};\nfor (const auto& args : runs) {\n    try {\n        Config c = parse(args);\n        std::cout << "ok: " << c.rotors << " rotors, " << c.boost << " bar\\n";\n    } catch (const std::exception& e) {\n        std::cout << "error: " << e.what() << "\\n";\n    }\n}'), '',
             [out('cfg', 'ok: 2 rotors, 1.4 bar\nerror: unknown flag --nitro')]),
    ], start=head('iostream', 'stdexcept', 'string', 'vector')),
    assignment('Count flags', '''
        Write `int countFlags(const std::vector<std::string>& args)` counting arguments that start with `--`. Print it for `{"--rotors", "2", "--verbose"}`.
    ''', ['Prints `2`'],
        prog('int countFlags(const std::vector<std::string>& args) {\n    int n = 0;\n    for (const auto& a : args) {\n        if (a.starts_with("--")) ++n;\n    }\n    return n;\n}\n\n' + MAIN('std::cout << countFlags({"--rotors", "2", "--verbose"}) << "\\n";'), ('iostream', 'string', 'vector')),
        ['cpp.config', 'cpp.string'], [out('Prints `2`', '2')], ['`starts_with("--")`.']),
], [('How should a program react to a bad flag?', 'Print a clear error and exit non-zero at startup.')])

lesson(3, 'Shipping', 12, ['cpp.shipping'], [
    teach('A production checklist', '''
        - Build with `-Wall -Wextra -Werror` (MSVC `/W4 /WX`): warnings become errors.
        - Format with **clang-format**; lint with **clang-tidy**.
        - CI (GitHub Actions) builds Debug + sanitizers and runs tests on Linux and Windows.
        - Release builds `-O2`, with symbols kept separately for crash reports.
        - Version the binary (`--version`) and tag releases.
        - Benchmark before and after performance changes.
    '''),
    read('CI job (reference)', [
        line('- run: cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug -DSANITIZE=ON', ''),
        line('- run: cmake --build build -j', ''),
        line('- run: ctest --test-dir build --output-on-failure', 'Runs every registered test.'),
    ], intro='.github/workflows/ci.yml steps: read along.'),
    teach('Versioning a binary', '''
        Bake the version in at build time (`-DAPP_VERSION="1.4.0"` from CMake's `project(VERSION ...)`) and print it with `--version`. Crash reports then tell you exactly which build failed.
    '''),
    cread('Version string', [
        line('std::cout << "spintech " << APP_VERSION << "\\n";', '', ('What prints?', ['`spintech 1.4.0`', '`spintech APP_VERSION`'], 0, '')),
    ], output='spintech 1.4.0', pre=[line('#ifndef APP_VERSION', 'A build system would pass -DAPP_VERSION.'), line('#define APP_VERSION "1.4.0"', ''), line('#endif', '')]),
    quiz(
        ('What does `-Werror` do?', ['Treats warnings as errors', 'Hides errors'], 0, ''),
        ('Which tool formats C++ code?', ['clang-format', 'gdb'], 0, ''),
    ),
    typealong('Release banner', '''
        ```
        spintech 1.4.0 (release)
        checks: 3/3
        ```
    ''', ['cpp.shipping', 'cpp.preprocessor', 'cpp.testing'], [
        walk('Define `APP_VERSION` (with `#ifndef`) and `BUILD_KIND` as `"release"`', '', '', '#ifndef APP_VERSION\n#define APP_VERSION "1.4.0"\n#endif\nconstexpr const char* BUILD_KIND = "release";', '',
             [pattern('ver', r'#define\s+APP_VERSION', 'Define the version.')]),
        walk('In main print the banner and run three smoke checks (1 + 1 == 2, a non-empty version, sizeof(int) >= 4), printing `checks: N/3`', '', '',
             MAIN('std::cout << "spintech " << APP_VERSION << " (" << BUILD_KIND << ")\\n";\nint ok = 0;\nok += (1 + 1 == 2);\nok += (std::string(APP_VERSION).size() > 0);\nok += (sizeof(int) >= 4);\nstd::cout << "checks: " << ok << "/3\\n";'), '',
             [out('banner', 'spintech 1.4.0 (release)\nchecks: 3/3')]),
    ], start=head('iostream', 'string')),
    assignment('--version flag', '''
        Write `std::string handle(const std::vector<std::string>& args)` returning `"murayon 2.0.0"` if any argument is `--version`, else `"usage: murayon [--version]"`. Print it for `{"--version"}` and `{}`.
    ''', ['Prints the version then the usage line'],
        prog('std::string handle(const std::vector<std::string>& args) {\n    for (const auto& a : args) {\n        if (a == "--version") return "murayon 2.0.0";\n    }\n    return "usage: murayon [--version]";\n}\n\n' + MAIN('std::cout << handle({"--version"}) << "\\n" << handle({}) << "\\n";'), ('iostream', 'string', 'vector')),
        ['cpp.shipping'], [out('Prints the version then the usage line', 'murayon 2.0.0\nusage: murayon [--version]')], ['Loop over args.']),
], [('Name three things in a C++ release checklist.', 'Warnings as errors, sanitizer CI tests, versioned release builds.')])
