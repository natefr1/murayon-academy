# C Module 19: debugging.
MOD[0] = 'c-m19'

CONCEPTS.update({
    'c.gdb': 'debuggers: breakpoints, stepping, backtraces',
    'c.sanitizers': 'AddressSanitizer and UBSan',
    'c.assert': 'assert and defensive checks',
})

lesson(1, 'Using a debugger', 15, ['c.gdb'], [
    teach('gdb in five commands', '''
        Build with `-g -O0`, then `gdb ./prog`:

        | command | does |
        |---|---|
        | `break main` / `b file.c:42` | stop there |
        | `run` | start |
        | `next` / `step` | over / into a call |
        | `print x` | show a value |
        | `bt` | backtrace after a crash |

        On Windows, Visual Studio or VS Code's C debugger gives the same features with a GUI. A **backtrace** after a crash is the single most useful thing: it shows the exact line and the call chain.
    '''),
    cread('Trace prints as a quick debugger', [
        line('#define TRACE(x) fprintf(stderr, "%s:%d %s = %d\\n", __FILE__, __LINE__, #x, (x))', 'Goes to stderr, so stdout stays clean.'),
        line('int laps = 3;', ''),
        line('TRACE(laps * 2);', ''),
        line('printf("done\\n");', '', ('What appears on stdout?', ['`done`', 'The trace line'], 0, '')),
    ], output='done'),
    teach('Reading a crash', '''
        A segfault backtrace like:

        ```
        #0 strlen ()
        #1 print_name (p=0x0) at main.c:12
        #2 main () at main.c:20
        ```

        reads bottom-up: main called print_name with a **NULL** pointer (`p=0x0`), which passed it to strlen. The bug is at line 20, not inside strlen.
    '''),
    cread('Guarding against NULL', [
        line('const char *name = NULL;', ''),
        line('printf("%zu\\n", safe_len(name));', '', ('What prints?', ['`0`', 'A crash'], 0, '')),
    ], output='0', inc=('stdio.h', 'string.h'), pre=[line('size_t safe_len(const char *s) { return s ? strlen(s) : 0; }', '')]),
    quiz(
        ('Which gdb command shows the call chain after a crash?', ['`bt`', '`run`'], 0, ''),
        ('`p=0x0` in a backtrace means?', ['A NULL pointer was passed', 'p was zero-initialised correctly'], 0, ''),
    ),
    typealong('Bisect with prints', '''
        ```
        step 1 ok
        step 2 ok
        bug: average of empty list
        ```
    ''', ['c.gdb', 'c.functions'], [
        walk('Write `int average(const int *a, int n, int *out)` that refuses n == 0 (returns -1)', 'Dividing by zero was the crash being hunted.', '', 'int average(const int *a, int n, int *out) {\n    if (n == 0) return -1;\n    int s = 0;\n    for (int i = 0; i < n; i++) s += a[i];\n    *out = s / n;\n    return 0;\n}', '',
             [pattern('guard', r'if\s*\(\s*n\s*==\s*0\s*\)', 'Guard n == 0.')]),
        walk('Run three steps, printing progress, and report the failing one', '', '', MAIN('int a[] = {4, 6}, avg;\nif (average(a, 2, &avg) == 0) printf("step 1 ok\\n");\nif (average(a, 1, &avg) == 0) printf("step 2 ok\\n");\nif (average(a, 0, &avg) != 0) printf("bug: average of empty list\\n");'), '',
             [out('bisect', 'step 1 ok\nstep 2 ok\nbug: average of empty list')]),
    ], start=head('stdio.h')),
    assignment('Safe first char', '''
        Write `char first(const char *s)` returning `'?'` for NULL or empty strings, else `s[0]`. Print `first(NULL)`, `first("")`, `first("RX7")` as `? ? R`.
    ''', ['Prints `? ? R`'],
        prog("char first(const char *s) {\n    if (!s || !*s) return '?';\n    return s[0];\n}\n\n" + MAIN('printf("%c %c %c\\n", first(NULL), first(""), first("RX7"));')), ['c.gdb'],
        [out('Prints `? ? R`', '? ? R')], ['Check NULL before dereferencing.']),
], [('How do you read a backtrace?', 'From the bottom up: it shows which call led to the crash.')])

lesson(2, 'Sanitizers', 15, ['c.sanitizers'], [
    teach('Bugs that announce themselves', '''
        Compile tests with:

        ```
        gcc -g -fsanitize=address,undefined main.c
        ```

        - **ASan** catches out-of-bounds reads/writes, use-after-free, double free, leaks, and prints the exact line.
        - **UBSan** catches signed overflow, bad shifts, misaligned access, NULL dereference.

        They slow the program 2×, so use them in tests and CI, not in release builds. Valgrind is the older alternative (no recompile, slower).
    '''),
    cread('Shift UB, fixed', [
        line('unsigned bits = 33;', 'Shifting a 32-bit int by ≥ 32 is undefined.'),
        line('uint64_t v = (bits < 64) ? (UINT64_C(1) << bits) : 0;', 'Use a 64-bit type and check the range.'),
        line('printf("%llu\\n", (unsigned long long)v);', '', ('What prints?', ['`8589934592`', '`2`'], 0, '')),
    ], output='8589934592', inc=('stdint.h', 'stdio.h')),
    teach('Use-after-free', '''
        After `free(p)`, set `p = NULL`. Then a later accidental use crashes immediately and clearly instead of silently corrupting memory.
    '''),
    cread('Free and null', [
        line('int *p = malloc(sizeof *p); *p = 7;', ''),
        line('free(p); p = NULL;', ''),
        line('printf("%s\\n", p ? "dangling" : "safe: pointer cleared");', '', ('What prints?', ['`safe: pointer cleared`', '`dangling`'], 0, '')),
    ], output='safe: pointer cleared', inc=('stdio.h', 'stdlib.h')),
    quiz(
        ('Which sanitizer catches use-after-free?', ['AddressSanitizer', 'UBSan'], 0, ''),
        ('Should sanitizers run in release builds?', ['No: tests and CI', 'Yes, always'], 0, ''),
    ),
    typealong('Free helper', '''
        ```
        freed, ptr is NULL
        second free is harmless
        ```
    ''', ['c.sanitizers', 'c.malloc'], [
        walk('Write a `FREE(p)` macro that frees and sets the pointer to NULL', '`free(NULL)` is defined to do nothing, so a double FREE is harmless.', '', '#define FREE(p) do { free(p); (p) = NULL; } while (0)', '',
             [pattern('macro', r'#define\s+FREE\(p\)', 'Define FREE.')]),
        walk('Free a buffer twice through the macro', '', '', MAIN('char *buf = malloc(16);\nFREE(buf);\nif (!buf) printf("freed, ptr is NULL\\n");\nFREE(buf);\nprintf("second free is harmless\\n");'), '',
             [out('free', 'freed, ptr is NULL\nsecond free is harmless')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Safe shift', '''
        Write `uint32_t bit(unsigned n)` returning `1u << n` for n < 32 and 0 otherwise. Print `bit(4)` and `bit(40)`: `16 0`.
    ''', ['Prints `16 0`'],
        prog('uint32_t bit(unsigned n) {\n    return n < 32 ? (UINT32_C(1) << n) : 0;\n}\n\n' + MAIN('printf("%u %u\\n", (unsigned)bit(4), (unsigned)bit(40));'), ('stdint.h', 'stdio.h')), ['c.sanitizers'],
        [out('Prints `16 0`', '16 0')], ['Range-check before shifting.']),
], [('What does -fsanitize=address catch?', 'Out-of-bounds access, use-after-free, double free and leaks.')])

lesson(3, 'assert and invariants', 12, ['c.assert'], [
    teach('Crash early, loudly', '''
        `assert(cond)` (from `<assert.h>`) aborts with the file and line if `cond` is false. It documents **invariants**: things that must be true if the code is correct.

        - Use `assert` for programmer errors (impossible states).
        - Use normal error handling for things that can legitimately fail (bad input, missing files).
        - Asserts disappear with `-DNDEBUG`, so never put side effects inside them.
        - `static_assert(sizeof(int) == 4, "...")` checks at compile time.
    '''),
    cread('assert passes silently', [
        line('int gear = 3;', ''),
        line('assert(gear >= 1 && gear <= 6);', 'True, so nothing happens.'),
        line('printf("gear %d ok\\n", gear);', '', ('What prints?', ['`gear 3 ok`', 'An assertion failure'], 0, '')),
    ], output='gear 3 ok', inc=('assert.h', 'stdio.h')),
    teach('static_assert', '''
        Compile-time checks cost nothing at runtime: perfect for struct sizes in binary protocols.
    '''),
    cread('Layout check', [
        line('struct Hdr { uint16_t id; uint16_t len; };', ''),
        line('static_assert(sizeof(struct Hdr) == 4, "header must be 4 bytes");', 'The build fails if this ever changes.'),
        line('printf("header %zu bytes\\n", sizeof(struct Hdr));', '', ('What prints?', ['`header 4 bytes`', '`header 8 bytes`'], 0, '')),
    ], output='header 4 bytes', inc=('assert.h', 'stdint.h', 'stdio.h'), pre=[]),
    quiz(
        ('What happens to assert with -DNDEBUG?', ['It is compiled out', 'It always aborts'], 0, ''),
        ('assert for bad user input?', ['No: handle it as a normal error', 'Yes'], 0, ''),
    ),
    typealong('Ring buffer invariant', '''
        ```
        count 2, invariant holds
        ```
    ''', ['c.assert', 'c.structs'], [
        walk('Declare `struct Ring { int head, tail, count, cap; }` and `void check(const struct Ring *r)` asserting `0 <= count <= cap`', '', '', 'struct Ring {\n    int head, tail, count, cap;\n};\n\nvoid check(const struct Ring *r) {\n    assert(r->count >= 0 && r->count <= r->cap);\n}', '',
             [pattern('check', r'assert\s*\(\s*r->count', 'Assert the invariant.')]),
        walk('Build a ring with count 2 of capacity 4, check it, report', '', '', MAIN('struct Ring r = {0, 2, 2, 4};\ncheck(&r);\nprintf("count %d, invariant holds\\n", r.count);'), '',
             [out('ring', 'count 2, invariant holds')]),
    ], start=head('assert.h', 'stdio.h')),
    assignment('Compile-time size', '''
        Add `static_assert(sizeof(uint32_t) == 4, "u32")` at file scope and print `u32 is 4 bytes`.
    ''', ['Prints `u32 is 4 bytes`'],
        prog('static_assert(sizeof(uint32_t) == 4, "u32");\n\n' + MAIN('printf("u32 is %zu bytes\\n", sizeof(uint32_t));'), ('assert.h', 'stdint.h', 'stdio.h')), ['c.assert'],
        [out('Prints `u32 is 4 bytes`', 'u32 is 4 bytes')], ['static_assert works outside functions.']),
], [('assert vs error handling?', 'assert for impossible states (bugs); error handling for things that can legitimately fail.')])
