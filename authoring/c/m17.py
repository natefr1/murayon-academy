# C Module 17: secure C.
MOD[0] = 'c-m17'

CONCEPTS.update({
    'c.bounds': 'bounds checking and buffer overflows',
    'c.int-overflow': 'integer overflow in size calculations',
    'c.format-strings': 'format string and input validation bugs',
})

lesson(1, 'Buffer overflows', 15, ['c.bounds'], [
    teach('The classic exploit', '''
        Writing past a buffer overwrites neighbouring memory: other variables, return addresses. Attackers craft input to take over the program. Defences:

        - Track lengths everywhere; check `index < len` before every write.
        - Use bounded functions: `snprintf`, `fgets`, `memcpy` with checked sizes. Avoid `gets`, `strcpy`, `strcat`, `sprintf`.
        - Compile with `-fsanitize=address` in tests, `-D_FORTIFY_SOURCE=2 -fstack-protector-strong` in production.
    '''),
    cread('Checked copy', [
        line('char dst[8];', ''),
        line('const char *src = "Mazda RX-7 FC3S";', ''),
        line('int ok = copy_str(dst, sizeof dst, src);', ''),
        line('printf("%d \'%s\'\\n", ok, dst);', 'Refused to overflow; truncated safely.', ('What prints?', ["`0 'Mazda R'`", "`1 'Mazda RX-7 FC3S'`"], 0, '')),
    ], output="0 'Mazda R'", inc=('stdio.h', 'string.h'),
       pre=[line('int copy_str(char *dst, size_t cap, const char *src) { size_t n = strlen(src); if (cap == 0) return 0; size_t k = n < cap ? n : cap - 1; memcpy(dst, src, k); dst[k] = \'\\0\'; return n < cap; }', 'Returns 1 only if everything fit.')]),
    teach('Validate indexes from outside', '''
        Any index or length that arrives from a file, network or user must be checked against the real buffer size before use. "Trust nothing from outside" is the whole of secure C in one sentence.
    '''),
    cread('Checked index', [
        line('int table[4] = {10, 20, 30, 40};', ''),
        line('int requests[] = {2, 7, -1};', 'From an untrusted source.'),
        line('for (int i = 0; i < 3; i++) { int r = requests[i]; if (r >= 0 && r < 4) printf("%d ", table[r]); else printf("reject(%d) ", r); }', ''),
        line('printf("\\n");', '', ('What prints?', ['`30 reject(7) reject(-1)`', '`30 0 0`'], 0, '')),
    ], output='30 reject(7) reject(-1)'),
    quiz(
        ('Which function is unsafe and removed from C11?', ['gets', 'fgets'], 0, ''),
        ('What must you check for indexes from input?', ['That they are within the buffer bounds', 'Nothing'], 0, ''),
    ),
    typealong('Safe append', '''
        ```
        log: lap 1; lap 2; lap 3;
        refused: buffer full
        ```
    ''', ['c.bounds', 'c.safe-strings'], [
        walk('Write `int append(char *buf, size_t cap, const char *s)` that appends only if it fits (returns 0 if not)', '', '', 'int append(char *buf, size_t cap, const char *s) {\n    size_t used = strlen(buf), n = strlen(s);\n    if (used + n + 1 > cap) return 0;\n    memcpy(buf + used, s, n + 1);\n    return 1;\n}', '',
             [pattern('append', r'if\s*\(\s*used\s*\+\s*n\s*\+\s*1\s*>\s*cap\s*\)', 'Check the space first.')]),
        walk('Append laps into a 24-byte buffer until one is refused', '', '', MAIN('char log[24] = "";\nconst char *items[] = {"lap 1; ", "lap 2; ", "lap 3;", " lap 4;"};\nfor (int i = 0; i < 4; i++) {\n    if (!append(log, sizeof log, items[i])) {\n        printf("log: %s\\nrefused: buffer full\\n", log);\n        return 0;\n    }\n}\nprintf("log: %s\\n", log);'), '',
             [out('append', 'log: lap 1; lap 2; lap 3;\nrefused: buffer full')]),
    ], start=head('stdio.h', 'string.h')),
    assignment('Bounded get', '''
        Write `int get(const int *a, size_t len, long i, int *out)` returning 0 and writing `a[i]` only when `0 <= i < len`, else -1. For `{5, 6, 7}`, print `6` for i=1 and `out of range` for i=3.
    ''', ['Prints `6` then `out of range`'],
        prog('int get(const int *a, size_t len, long i, int *out) {\n    if (i < 0 || (size_t)i >= len) return -1;\n    *out = a[i];\n    return 0;\n}\n\n' + MAIN('int a[] = {5, 6, 7};\nint v;\nif (get(a, 3, 1, &v) == 0) printf("%d\\n", v);\nif (get(a, 3, 3, &v) != 0) printf("out of range\\n");')), ['c.bounds'],
        [out('Prints `6` then `out of range`', '6\nout of range')], ['Check negative first, then cast.']),
], [('What is a buffer overflow?', 'Writing past the end of a buffer into neighbouring memory.')])

lesson(2, 'Integer overflow', 15, ['c.int-overflow'], [
    teach('Small numbers, big holes', '''
        `malloc(count * size)` overflows if count is huge: it wraps to a small number, the allocation succeeds, and later writes overflow the heap. Check before multiplying:

        ```c
        if (count > SIZE_MAX / size) return NULL;   // would overflow
        void *p = malloc(count * size);
        ```

        (`calloc(count, size)` does this check for you.) GCC/Clang's `__builtin_mul_overflow` reports overflow directly.
    '''),
    cread('Detecting overflow', [
        line('size_t count = SIZE_MAX / 2 + 1, size = 4;', 'A malicious count from a file header.'),
        line('if (count > SIZE_MAX / size) printf("rejected: too large\\n");', ''),
        line('else printf("ok\\n");', '', ('What prints?', ['`rejected: too large`', '`ok`'], 0, '')),
    ], output='rejected: too large', inc=('stdint.h', 'stdio.h')),
    teach('Signed overflow is UB', '''
        `INT_MAX + 1` is undefined: the compiler may assume it never happens and delete your check! Check with `if (a > INT_MAX - b)` before adding, or do the maths in a wider or unsigned type.
    '''),
    cread('Checked add', [
        line('int a = INT_MAX - 5, b = 10;', ''),
        line('if (b > 0 && a > INT_MAX - b) printf("overflow avoided\\n"); else printf("%d\\n", a + b);', '', ('What prints?', ['`overflow avoided`', 'A negative number'], 0, '')),
    ], output='overflow avoided', inc=('limits.h', 'stdio.h')),
    quiz(
        ('Why is `malloc(count * size)` dangerous?', ['The product can overflow to a small value', 'malloc is slow'], 0, ''),
        ('Is signed integer overflow defined in C?', ['No, it is undefined behaviour', 'Yes, it wraps'], 0, ''),
    ),
    typealong('Safe array allocation', '''
        ```
        allocated 1000 samples
        rejected huge request
        ```
    ''', ['c.int-overflow', 'c.malloc'], [
        walk('Write `void *alloc_array(size_t count, size_t size)` returning NULL if `count * size` would overflow', '', '', 'void *alloc_array(size_t count, size_t size) {\n    if (size != 0 && count > SIZE_MAX / size) return NULL;\n    return malloc(count * size);\n}', '',
             [pattern('check', r'count\s*>\s*SIZE_MAX\s*/\s*size', 'Check before multiplying.')]),
        walk('Allocate 1000 doubles (ok) and SIZE_MAX/4 doubles (rejected)', '', '', MAIN('double *a = alloc_array(1000, sizeof *a);\nif (a) printf("allocated 1000 samples\\n");\nfree(a);\ndouble *b = alloc_array(SIZE_MAX / 4, sizeof *b);\nif (!b) printf("rejected huge request\\n");\nfree(b);'), '',
             [out('alloc', 'allocated 1000 samples\nrejected huge request')]),
    ], start=head('stdint.h', 'stdio.h', 'stdlib.h')),
    assignment('Checked multiply', '''
        Write `int mul_ok(unsigned a, unsigned b, unsigned *out)` that returns 0 (and writes nothing) when `a * b` would overflow `UINT_MAX`. Print the result for 70000 × 70000 (`overflow`) and 1000 × 1000 (`1000000`).
    ''', ['Prints `overflow` then `1000000`'],
        prog('int mul_ok(unsigned a, unsigned b, unsigned *out) {\n    if (b != 0 && a > UINT_MAX / b) return 0;\n    *out = a * b;\n    return 1;\n}\n\n' + MAIN('unsigned r;\nif (!mul_ok(70000, 70000, &r)) printf("overflow\\n");\nif (mul_ok(1000, 1000, &r)) printf("%u\\n", r);'), ('limits.h', 'stdio.h')), ['c.int-overflow'],
        [out('Prints `overflow` then `1000000`', 'overflow\n1000000')], ['Same check as alloc_array.']),
], [('How do you check a multiplication for overflow?', 'Before multiplying: a > MAX / b means it would overflow.')])

lesson(3, 'Format strings and input', 12, ['c.format-strings'], [
    teach('Never let input become a format', '''
        `printf(user_input)` is a security hole: `%x %x %n` in the input reads or even writes memory. Always:

        ```c
        printf("%s", user_input);
        ```

        Compile with `-Wformat=2` / `-Wformat-security` to catch it. The same principle applies to SQL, shell commands and HTML: data must never be interpreted as code.
    '''),
    cread('Data stays data', [
        line('const char *name = "Ava %d %s";', 'Pretend this came from a user.'),
        line('printf("%s\\n", name);', 'Printed literally, never interpreted.', ('What prints?', ['`Ava %d %s`', 'Garbage'], 0, '')),
    ], output='Ava %d %s'),
    teach('Allow-lists', '''
        Validate input against what's allowed (letters, digits, a max length) rather than trying to block bad characters. Reject early with a clear error.
    '''),
    cread('Allow-list check', [
        line('const char *names[] = {"Ava_7", "rm -rf /", "Sam"};', ''),
        line('for (int i = 0; i < 3; i++) printf("%s: %s\\n", names[i], valid_name(names[i]) ? "ok" : "rejected");', ''),
    ], output='Ava_7: ok\nrm -rf /: rejected\nSam: ok', inc=('ctype.h', 'stdio.h', 'string.h'),
       pre=[line('int valid_name(const char *s) { size_t n = strlen(s); if (n == 0 || n > 16) return 0; for (size_t i = 0; i < n; i++) if (!isalnum((unsigned char)s[i]) && s[i] != \'_\') return 0; return 1; }', '')]),
    quiz(
        ('What is wrong with `printf(user_input)`?', ['Input becomes a format string attackers control', 'Nothing'], 0, ''),
        ('Allow-list or block-list?', ['Allow-list: accept only known-good input', 'Block-list'], 0, ''),
    ),
    typealong('Username validator', '''
        ```
        nathan_19: accepted
        <script>: rejected
        a_very_long_username_here: rejected
        ```
    ''', ['c.format-strings', 'c.strings'], [
        walk('Write `int valid_user(const char *s)`: 3..16 chars of letters, digits or `_`', '', '', 'int valid_user(const char *s) {\n    size_t n = strlen(s);\n    if (n < 3 || n > 16) return 0;\n    for (size_t i = 0; i < n; i++) {\n        unsigned char c = (unsigned char)s[i];\n        if (!isalnum(c) && c != \'_\') return 0;\n    }\n    return 1;\n}', '',
             [pattern('valid', r'int\s+valid_user', 'Write valid_user.')]),
        walk('Check three inputs, always printing them with `%s`', '', '', MAIN('const char *inputs[] = {"nathan_19", "<script>", "a_very_long_username_here"};\nfor (int i = 0; i < 3; i++) printf("%s: %s\\n", inputs[i], valid_user(inputs[i]) ? "accepted" : "rejected");'), '',
             [out('users', 'nathan_19: accepted\n<script>: rejected\na_very_long_username_here: rejected')]),
    ], start=head('ctype.h', 'stdio.h', 'string.h')),
    assignment('Digits only', '''
        Write `int all_digits(const char *s)` (non-empty, only `isdigit`) and print it for `"2026"` and `"20x6"`.
    ''', ['Prints `1` then `0`'],
        prog('int all_digits(const char *s) {\n    if (!*s) return 0;\n    for (; *s; s++) {\n        if (!isdigit((unsigned char)*s)) return 0;\n    }\n    return 1;\n}\n\n' + MAIN('printf("%d\\n", all_digits("2026"));\nprintf("%d\\n", all_digits("20x6"));'), ('ctype.h', 'stdio.h')), ['c.format-strings'],
        [out('Prints `1` then `0`', '1\n0')], ['Empty strings are invalid.']),
], [('Golden rule of secure input handling?', 'Data must never be interpreted as code or format.')])
