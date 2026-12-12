# C++ Module 13: build systems.
MOD[0] = 'cpp-m13'

CONCEPTS.update({
    'cpp.namespaces': 'namespaces and linkage',
    'cpp.preprocessor': 'the preprocessor and build configurations',
    'cpp.cmake': 'CMake projects',
})

lesson(1, 'Namespaces and linkage', 12, ['cpp.namespaces'], [
    teach('Avoiding name clashes', '''
        Big projects and libraries put their names in a **namespace**:

        ```cpp
        namespace murayon::telemetry {
            double average(const std::vector<double>& v);
        }
        murayon::telemetry::average(samples);
        ```

        Never write `using namespace std;` in a header: it leaks every std name into every file that includes it.

        **Linkage**: a function in an unnamed namespace (or marked `static`) is private to its `.cpp` file, so two files can each have a helper called `clamp` without a link error.
    '''),
    cread('Namespaces', [
        line('std::cout << metric::toKm(100) << " " << imperial::toKm(100) << "\\n";', 'Same function name, different namespaces.', ('What prints?', ['`100 160.9`', '`160.9 160.9`'], 0, '')),
    ], output='100 160.9', pre=[line('namespace metric { double toKm(double km) { return km; } }', ''), line('namespace imperial { double toKm(double mi) { return mi * 1.609; } }', '')]),
    teach('Aliases and inline', '''
        `namespace tel = murayon::telemetry;` shortens long names. `inline` functions and variables may be defined in headers without breaking the "one definition rule" across files.
    '''),
    cread('Namespace alias', [
        line('namespace eng = murayon::engine;', ''),
        line('std::cout << eng::redline << "\\n";', '', ('What prints?', ['`9000`', 'An error'], 0, '')),
    ], output='9000', pre=[line('namespace murayon::engine { inline constexpr int redline = 9000; }', '`inline constexpr`: a header-safe constant.')]),
    quiz(
        ('Why avoid `using namespace std;` in headers?', ['It leaks names into every includer', 'It is slow'], 0, ''),
        ('Unnamed namespace functions are visible...', ['only in that .cpp file', 'everywhere'], 0, ''),
    ),
    typealong('Units library', '''
        ```
        100 mph = 160.9 km/h
        255 hp = 190.2 kW
        ```
    ''', ['cpp.namespaces', 'cpp.functions'], [
        walk('Write `namespace murayon::units` with `kmh(double mph)` and `kw(double hp)` (×0.7457), and a private helper in an unnamed namespace that rounds to 1 decimal', '', '',
             'namespace {\ndouble round1(double x) {\n    return static_cast<long long>(x * 10 + 0.5) / 10.0;\n}\n}\n\nnamespace murayon::units {\ndouble kmh(double mph) { return round1(mph * 1.609); }\ndouble kw(double hp) { return round1(hp * 0.7457); }\n}', '',
             [pattern('ns', r'namespace\s+murayon::units', 'Declare the namespace.')]),
        walk('Use a namespace alias `u` in main to print both conversions', '', '',
             MAIN('namespace u = murayon::units;\nstd::cout << "100 mph = " << u::kmh(100) << " km/h\\n";\nstd::cout << "255 hp = " << u::kw(255) << " kW\\n";'), '',
             [out('units', '100 mph = 160.9 km/h\n255 hp = 190.2 kW')]),
    ], start=head('iostream')),
    assignment('Two namespaces', '''
        Write `namespace race { int points(int pos) { return pos == 1 ? 25 : 18; } }` and `namespace drift { int points(int pos) { return pos == 1 ? 100 : 80; } }`. Print `race::points(1) + drift::points(2)`.
    ''', ['Prints `105`'],
        prog('namespace race {\nint points(int pos) { return pos == 1 ? 25 : 18; }\n}\n\nnamespace drift {\nint points(int pos) { return pos == 1 ? 100 : 80; }\n}\n\n' + MAIN('std::cout << race::points(1) + drift::points(2) << "\\n";')), ['cpp.namespaces'],
        [out('Prints `105`', '105')], ['25 + 80.']),
], [('What is a namespace for?', 'Grouping names to avoid clashes between libraries.')])

lesson(2, 'The preprocessor', 12, ['cpp.preprocessor'], [
    teach('Text before compilation', '''
        Lines starting with `#` run before the compiler sees the code:

        - `#include` pastes a file.
        - `#define NAME value` defines a macro (prefer `constexpr` for constants).
        - `#ifdef` / `#if` include code conditionally: debug-only logging, platform differences.

        ```cpp
        #ifdef _WIN32
            // Windows-only code
        #else
            // Linux / macOS
        #endif
        ```

        Build tools pass `-DNAME` (or `/DNAME` on MSVC) to define macros per build.
    '''),
    cread('Conditional code', [
        line('#ifdef VERBOSE', ''),
        line('    std::cout << "debug info\\n";', 'Not compiled: VERBOSE is not defined.'),
        line('#endif', ''),
        line('std::cout << "ready\\n";', '', ('What prints?', ['`ready`', '`debug info` and `ready`'], 0, '')),
    ], output='ready'),
    teach('Debug vs release', '''
        A **Debug** build has `-g -O0` (symbols, no optimisation, asserts on). **Release** has `-O2 -DNDEBUG` (fast, asserts off). Always benchmark Release; always debug Debug.
    '''),
    cread('constexpr over #define', [
        line('constexpr int laps = LAPS * 2;', '`constexpr` is computed at compile time and type-checked.'),
        line('std::cout << laps << "\\n";', '', ('What prints?', ['`20`', '`10`'], 0, '')),
    ], output='20', pre=[line('#define LAPS 10', 'A macro: plain text substitution.')]),
    quiz(
        ('When do `#` directives run?', ['Before compilation', 'At run time'], 0, ''),
        ('Prefer for constants?', ['`constexpr`', '`#define`'], 0, ''),
    ),
    typealong('Platform banner', '''
        ```
        MURAYON tools
        build: release
        ```
    ''', ['cpp.preprocessor', 'cpp.main'], [
        walk('Define `#define BUILD_RELEASE 1` and use `#if BUILD_RELEASE` / `#else` to choose the build label', '', '',
             '#define BUILD_RELEASE 1\n\n' + MAIN('std::cout << "MURAYON tools\\n";\n#if BUILD_RELEASE\nstd::cout << "build: release\\n";\n#else\nstd::cout << "build: debug\\n";\n#endif'), '',
             [out('banner', 'MURAYON tools\nbuild: release')]),
    ], start=head('iostream')),
    assignment('Feature flag', '''
        Define `#define TURBO 0`. In main, print `boost on` inside `#if TURBO`, otherwise `boost off`.
    ''', ['Prints `boost off`', 'Uses #if'],
        prog('#define TURBO 0\n\n' + MAIN('#if TURBO\nstd::cout << "boost on\\n";\n#else\nstd::cout << "boost off\\n";\n#endif')), ['cpp.preprocessor'],
        [out('Prints `boost off`', 'boost off'), pattern('Uses #if', r'#if\s+TURBO', 'Use `#if TURBO`.')], ['`#if` / `#else` / `#endif`.']),
], [('Debug vs Release build?', 'Debug: symbols, no optimisation, asserts. Release: optimised, NDEBUG.')])

lesson(3, 'CMake', 15, ['cpp.cmake'], [
    teach('Describing a project', '''
        Real C++ projects use **CMake** to generate builds for any compiler and IDE (Visual Studio, Ninja, Make):

        ```cmake
        cmake_minimum_required(VERSION 3.24)
        project(Spintech CXX)
        set(CMAKE_CXX_STANDARD 20)

        add_library(engine src/engine.cpp)
        target_include_directories(engine PUBLIC include)

        add_executable(spintech src/main.cpp)
        target_link_libraries(spintech PRIVATE engine)
        ```

        Targets (libraries, executables) carry their own include paths and flags.
    '''),
    read('Building', [
        line('cmake -S . -B build -DCMAKE_BUILD_TYPE=Release', 'Configure into a separate build folder.'),
        line('cmake --build build -j', 'Compile using all cores.'),
        line('./build/spintech', 'Run (build\\Release\\spintech.exe with Visual Studio).'),
    ], intro='Terminal commands: read along.'),
    teach('Dependencies', '''
        `FetchContent` or **vcpkg** pull libraries (fmt, GoogleTest, SDL). `target_compile_options(app PRIVATE -Wall -Wextra)` turns on warnings per target. Keep `include/` for public headers and `src/` for code.
    '''),
    read('Project layout', [
        line('spintech/', ''),
        line('  CMakeLists.txt', ''),
        line('  include/spintech/engine.h   // public headers', ''),
        line('  src/engine.cpp', ''),
        line('  src/main.cpp', ''),
        line('  tests/engine_test.cpp', ''),
    ], intro='A typical layout: read along.'),
    quiz(
        ('What does CMake produce?', ['Build files for your compiler/IDE', 'An executable directly'], 0, ''),
        ('How do you link a library target?', ['`target_link_libraries`', '`#include`'], 0, ''),
    ),
    typealong('Library + app in one file', '''
        ```
        displacement 1.3 L, 2 rotors
        ```
    ''', ['cpp.cmake', 'cpp.namespaces', 'cpp.headers'], [
        walk('Write the "header" part: declare `namespace spintech { double displacement(int rotors, double perRotor); }`', 'In a real project this is include/spintech/engine.h.', '',
             'namespace spintech {\ndouble displacement(int rotors, double perRotor);\n}', '',
             [pattern('decl', r'double\s+displacement\s*\(\s*int\s+rotors\s*,\s*double\s+perRotor\s*\)\s*;', 'Declare it.')]),
        walk('Write the "library" part: define it (rounded to 1 decimal)', 'src/engine.cpp.', '',
             'double spintech::displacement(int rotors, double perRotor) {\n    return static_cast<long long>(rotors * perRotor * 10 + 0.5) / 10.0;\n}', '',
             [pattern('def', r'double\s+spintech::displacement', 'Define it with `spintech::`.')]),
        walk('Write the "app" part: print the 13B displacement (2 rotors, 0.654 L)', 'src/main.cpp.', '',
             MAIN('std::cout << "displacement " << spintech::displacement(2, 0.654) << " L, 2 rotors\\n";'), '',
             [out('app', 'displacement 1.3 L, 2 rotors')]),
    ], start=head('iostream')),
    assignment('Split by role', '''
        In one file: declare `namespace garage { int bays(); }`, define `int garage::bays() { return 4; }` after it, and in main print `bays: 4`.
    ''', ['Prints `bays: 4`'],
        prog('namespace garage {\nint bays();\n}\n\nint garage::bays() { return 4; }\n\n' + MAIN('std::cout << "bays: " << garage::bays() << "\\n";')), ['cpp.namespaces', 'cpp.headers'],
        [out('Prints `bays: 4`', 'bays: 4')], ['Declaration, definition, use.']),
], [('What is a CMake target?', 'A library or executable with its own sources, includes and links.')])
