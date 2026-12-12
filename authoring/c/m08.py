# C Module 8: preprocessor.
MOD[0] = 'c-m08'

CONCEPTS.update({
    'c.macros': 'macros and their pitfalls',
    'c.conditional': 'conditional compilation',
    'c.headers': 'headers, include guards and static inline',
})

lesson(1, 'Macros', 15, ['c.macros'], [
    teach('Text substitution', '''
        `#define` replaces text before compilation:

        ```c
        #define MAX_RPM 9000
        #define SQUARE(x) ((x) * (x))
        ```

        Pitfalls: macros ignore types and scope, and arguments may be evaluated twice: `SQUARE(i++)` increments twice. Always bracket parameters and the whole body. Prefer `enum`/`const` for constants and `static inline` functions for code.
    '''),
    cread('Brackets matter', [
        line('printf("%d %d\\n", BAD(1 + 2), GOOD(1 + 2));', 'BAD expands to 1 + 2 * 1 + 2.', ('What prints?', ['`5 9`', '`9 9`'], 0, '')),
    ], output='5 9', pre=[line('#define BAD(x) x * x', ''), line('#define GOOD(x) ((x) * (x))', '')]),
    teach('Useful macros', '''
        `#define ARRAY_LEN(a) (sizeof(a) / sizeof((a)[0]))` is common. `#x` turns an argument into a string, `a##b` pastes tokens. `__FILE__` and `__LINE__` give the location, perfect for logging.
    '''),
    cread('ARRAY_LEN and stringify', [
        line('int laps[] = {58, 61, 57};', ''),
        line('printf("%zu %s\\n", ARRAY_LEN(laps), NAME(laps));', '', ('What prints?', ['`3 laps`', '`12 laps`'], 0, '')),
    ], output='3 laps', pre=[line('#define ARRAY_LEN(a) (sizeof(a) / sizeof((a)[0]))', ''), line('#define NAME(x) #x', '`#x` makes "x".')]),
    quiz(
        ('Why bracket macro parameters?', ['To keep operator precedence correct', 'Style only'], 0, ''),
        ('Safer alternative to function-like macros?', ['`static inline` functions', 'goto'], 0, ''),
    ),
    typealong('Debug log macro', '''
        ```
        [main.c] boost=1.2
        [main.c] rpm=7000
        ```
    ''', ['c.macros'], [
        walk('Define `#define LOG_INT(v) printf("[%s] %s=%d\\n", __FILE__, #v, (v))` and a `LOG_DBL` twin with `%.1f`', '', '', '#define LOG_INT(v) printf("[%s] %s=%d\\n", __FILE__, #v, (v))\n#define LOG_DBL(v) printf("[%s] %s=%.1f\\n", __FILE__, #v, (v))', '',
             [pattern('log', r'#define\s+LOG_INT\s*\(\s*v\s*\)', 'Define LOG_INT.')]),
        walk('Log a `double boost` and an `int rpm`', '', '', MAIN('double boost = 1.2;\nint rpm = 7000;\nLOG_DBL(boost);\nLOG_INT(rpm);'), '',
             [out('log', '[main.c] boost=1.2\n[main.c] rpm=7000')]),
    ], start=head('stdio.h')),
    assignment('Clamp macro', '''
        Define `#define CLAMP(x, lo, hi) ((x) < (lo) ? (lo) : (x) > (hi) ? (hi) : (x))` and print `CLAMP(9500, 0, 9000)` and `CLAMP(-3, 0, 9000)`.
    ''', ['Prints `9000` then `0`'],
        prog('#define CLAMP(x, lo, hi) ((x) < (lo) ? (lo) : (x) > (hi) ? (hi) : (x))\n\n' + MAIN('printf("%d\\n", CLAMP(9500, 0, 9000));\nprintf("%d\\n", CLAMP(-3, 0, 9000));')), ['c.macros'],
        [out('Prints `9000` then `0`', '9000\n0')], ['Bracket everything.']),
], [('Biggest risk with function-like macros?', 'Arguments evaluated more than once and precedence surprises.')])

lesson(2, 'Conditional compilation', 12, ['c.conditional'], [
    teach('Different code per build', '''
        ```c
        #ifdef _WIN32
            #include <windows.h>
        #else
            #include <unistd.h>
        #endif

        #ifndef NDEBUG
            /* debug-only checks */
        #endif
        ```

        Build systems pass `-DNAME` / `-DNAME=value`. `assert` disappears when `NDEBUG` is defined (release builds).
    '''),
    cread('Platform switch', [
        line('#if defined(_WIN32)', ''),
        line('    printf("windows\\n");', ''),
        line('#else', ''),
        line('    printf("not windows\\n");', 'The checker runs on Linux.'),
        line('#endif', '', ('What prints here?', ['`not windows`', '`windows`'], 0, '')),
    ], output='not windows'),
    teach('Feature flags', '''
        `#if TELEMETRY_LEVEL >= 2` includes detailed logging only in builds that ask for it, costing nothing otherwise. Keep `#if` blocks small; heavy use makes code hard to test.
    '''),
    cread('Default values', [
        line('printf("%d\\n", LAPS);', '', ('What prints?', ['`10`', 'A compile error'], 0, '')),
    ], output='10', pre=[line('#ifndef LAPS', 'Use -DLAPS=20 to override at build time.'), line('#define LAPS 10', ''), line('#endif', '')]),
    quiz(
        ('What defines NDEBUG usually?', ['Release build flags (-DNDEBUG)', 'The OS'], 0, ''),
        ('How do you pass a macro from the command line?', ['`-DNAME=value`', '`--macro NAME`'], 0, ''),
    ),
    typealong('Build banner', '''
        ```
        spintech 1.4.0 (debug checks on)
        ```
    ''', ['c.conditional', 'c.macros'], [
        walk('Default `APP_VERSION` to "1.4.0" with `#ifndef`, and define `CHECKS` as "on" unless `NDEBUG` is defined', '', '', '#ifndef APP_VERSION\n#define APP_VERSION "1.4.0"\n#endif\n\n#ifdef NDEBUG\n#define CHECKS "off"\n#else\n#define CHECKS "on"\n#endif', '',
             [pattern('ifndef', r'#ifndef\s+APP_VERSION', 'Default the version.')]),
        walk('Print the banner', '', '', MAIN('printf("spintech %s (debug checks %s)\\n", APP_VERSION, CHECKS);'), '',
             [out('banner', 'spintech 1.4.0 (debug checks on)')]),
    ], start=head('stdio.h')),
    assignment('Feature flag', '''
        Define `#define TURBO 0` and in main print `boost on` inside `#if TURBO`, else `boost off`.
    ''', ['Prints `boost off`', 'Uses #if'],
        prog('#define TURBO 0\n\n' + MAIN('#if TURBO\nprintf("boost on\\n");\n#else\nprintf("boost off\\n");\n#endif')), ['c.conditional'],
        [out('Prints `boost off`', 'boost off'), pattern('Uses #if', r'#if\s+TURBO', 'Use #if TURBO.')], ['`#if` / `#else` / `#endif`.']),
], [('What happens to assert() when NDEBUG is defined?', 'It compiles to nothing.')])

lesson(3, 'Headers and static inline', 12, ['c.headers'], [
    teach('Interfaces in .h files', '''
        A header declares a module's public interface:

        ```c
        /* telemetry.h */
        #ifndef TELEMETRY_H
        #define TELEMETRY_H
        #include <stdint.h>
        typedef struct Telemetry Telemetry;     /* opaque: fields hidden */
        Telemetry *telemetry_create(void);
        void telemetry_record(Telemetry *t, uint32_t rpm);
        void telemetry_destroy(Telemetry *t);
        #endif
        ```

        The `.c` file defines the struct and functions. `static` functions in the `.c` file stay private.
    '''),
    read('Opaque struct (reference)', [
        line('/* telemetry.c */', ''),
        line('struct Telemetry { uint32_t *samples; size_t len, cap; };', 'Only this file knows the fields.'),
        line('static void grow(struct Telemetry *t) { ... }', 'Private helper.'),
    ], intro='Read along.'),
    teach('static inline', '''
        Small helpers used in many files go in headers as `static inline` functions: type-checked like functions, as fast as macros.
    '''),
    cread('static inline', [
        line('printf("%d %d\\n", clamp_rpm(9500), clamp_rpm(6000));', '', ('What prints?', ['`9000 6000`', '`9500 6000`'], 0, '')),
    ], output='9000 6000', pre=[line('static inline int clamp_rpm(int r) { return r > 9000 ? 9000 : r; }', 'Would live in a header.')]),
    quiz(
        ('What is an opaque struct?', ['A struct whose fields are hidden in the .c file', 'An empty struct'], 0, ''),
        ('Where do static inline helpers usually live?', ['Headers', 'Only main.c'], 0, ''),
    ),
    typealong('Opaque counter (one file)', '''
        ```
        count 3
        ```
    ''', ['c.headers', 'c.malloc', 'c.structs'], [
        walk('"Header" part: `typedef struct Counter Counter;` plus prototypes for create, add, get, destroy', '', '', 'typedef struct Counter Counter;\nCounter *counter_create(void);\nvoid counter_add(Counter *c);\nint counter_get(const Counter *c);\nvoid counter_destroy(Counter *c);', '',
             [pattern('opaque', r'typedef\s+struct\s+Counter\s+Counter\s*;', 'Declare the opaque type.')]),
        walk('"Source" part: define `struct Counter { int n; };` and the four functions; use them in main', '', '', 'struct Counter {\n    int n;\n};\n\nCounter *counter_create(void) {\n    return calloc(1, sizeof(Counter));\n}\n\nvoid counter_add(Counter *c) {\n    c->n++;\n}\n\nint counter_get(const Counter *c) {\n    return c->n;\n}\n\nvoid counter_destroy(Counter *c) {\n    free(c);\n}\n\n' + MAIN('Counter *c = counter_create();\nif (!c) return 1;\nfor (int i = 0; i < 3; i++) counter_add(c);\nprintf("count %d\\n", counter_get(c));\ncounter_destroy(c);'), '',
             [out('opaque', 'count 3')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Inline helper', '''
        Write `static inline double kmh(double mph) { return mph * 1.609; }` and print `kmh(100)` with `%.1f`.
    ''', ['Prints `160.9`'],
        prog('static inline double kmh(double mph) {\n    return mph * 1.609;\n}\n\n' + MAIN('printf("%.1f\\n", kmh(100));')), ['c.headers'],
        [out('Prints `160.9`', '160.9')], ['`static inline`.']),
], [('Why use opaque structs?', 'To hide implementation details so they can change without breaking callers.')])
