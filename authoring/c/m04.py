# C Module 4: pointers.
MOD[0] = 'c-m04'

CONCEPTS.update({
    'c.pointers': 'addresses, pointers and dereferencing',
    'c.out-params': 'pointers as out-parameters',
    'c.ptr-arith': 'pointer arithmetic and NULL',
})

lesson(1, 'Pointers', 15, ['c.pointers'], [
    teach('Addresses', '''
        Every variable lives at an address. `&x` gets it; a pointer stores it; `*p` reaches the value:

        ```c
        int hp = 255;
        int *p = &hp;
        *p += 50;          // hp is now 305
        ```

        Pointers are how C passes big data without copying, builds linked structures, and talks to hardware registers.
    '''),
    cread('Through a pointer', [
        line('int hp = 255;', ''),
        line('int *p = &hp;', ''),
        line('*p += 50;', ''),
        line('printf("%d %d\\n", hp, p == &hp);', '', ('What prints?', ['`305 1`', '`255 1`'], 0, '')),
    ], output='305 1'),
    teach('Printing addresses', '''
        `printf("%p\\n", (void *)p);` prints an address (different every run). `sizeof(int *)` is 8 on 64-bit systems: a pointer is just a number.
    '''),
    cread('Re-pointing', [
        line('int a = 58, b = 57;', ''),
        line('int *best = &a;', ''),
        line('if (b < *best) best = &b;', ''),
        line('printf("%d %zu\\n", *best, sizeof(int *));', '', ('What prints on 64-bit?', ['`57 8`', '`57 4`'], 0, '')),
    ], output='57 8'),
    quiz(
        ('`&x` gives...', ['the address of x', 'a copy of x'], 0, ''),
        ('`*p` gives...', ['the value p points at', 'the address'], 0, ''),
    ),
    typealong('Leader pointer', '''
        ```
        Leader: 57
        After penalty: 62
        ```
    ''', ['c.pointers', 'c.arrays'], [
        walk('Point at the smallest of three lap times, print it, then add 5 through the pointer and print the array element', '', '', MAIN('int laps[] = {58, 57, 61};\nint *leader = &laps[0];\nfor (size_t i = 1; i < 3; i++) {\n    if (laps[i] < *leader) leader = &laps[i];\n}\nprintf("Leader: %d\\n", *leader);\n*leader += 5;\nprintf("After penalty: %d\\n", laps[1]);'), '',
             [out('ptr', 'Leader: 57\nAfter penalty: 62')]),
    ], start=head('stdio.h')),
    assignment('Double via pointer', '''
        Write `void double_it(int *p)` and use it on `int fuel = 21;`, printing `42`.
    ''', ['Prints `42`', 'Takes an int *'],
        prog('void double_it(int *p) {\n    *p *= 2;\n}\n\n' + MAIN('int fuel = 21;\ndouble_it(&fuel);\nprintf("%d\\n", fuel);')), ['c.pointers', 'c.functions'],
        [out('Prints `42`', '42'), pattern('Takes an int *', r'void\s+double_it\s*\(\s*int\s*\*\s*p\s*\)', 'Take `int *p`.')], ['Pass &fuel.']),
], [('What is a pointer?', 'A variable holding a memory address.')])

lesson(2, 'Out-parameters', 12, ['c.out-params'], [
    teach('Returning several values', '''
        C functions return one value. To return more, pass pointers the function writes into:

        ```c
        void min_max(const int *a, size_t n, int *lo, int *hi);
        int lo, hi;
        min_max(laps, 4, &lo, &hi);
        ```

        A common pattern: return an error code (`0` = ok) and write results through pointers.
    '''),
    cread('min_max', [
        line('int laps[] = {58, 61, 57, 59};', ''),
        line('int lo, hi;', ''),
        line('min_max(laps, 4, &lo, &hi);', ''),
        line('printf("%d..%d\\n", lo, hi);', '', ('What prints?', ['`57..61`', '`58..59`'], 0, '')),
    ], output='57..61', pre=[line('void min_max(const int *a, size_t n, int *lo, int *hi) { *lo = *hi = a[0]; for (size_t i = 1; i < n; i++) { if (a[i] < *lo) *lo = a[i]; if (a[i] > *hi) *hi = a[i]; } }', '')]),
    teach('Error codes', '''
        ```c
        int parse_secs(const char *s, int *out) {   // returns 0 on success
            ...
        }
        ```

        The caller checks the return value before trusting `*out`.
    '''),
    cread('Swap', [
        line('int a = 58, b = 57;', ''),
        line('swap(&a, &b);', ''),
        line('printf("%d %d\\n", a, b);', '', ('What prints?', ['`57 58`', '`58 57`'], 0, '')),
    ], output='57 58', pre=[line('void swap(int *x, int *y) { int t = *x; *x = *y; *y = t; }', '')]),
    quiz(
        ('How does a C function return two results?', ['Via pointer out-parameters (or a struct)', 'It cannot'], 0, ''),
        ('Common error convention?', ['Return 0 on success, non-zero on error', 'Return -1 on success'], 0, ''),
    ),
    typealong('Split a time', '''
        ```
        118 s = 1:58
        error: negative time
        ```
    ''', ['c.out-params', 'c.functions'], [
        walk('Write `int split_time(int total, int *min, int *sec)` returning -1 for negative totals, else 0', '', '', 'int split_time(int total, int *min, int *sec) {\n    if (total < 0) return -1;\n    *min = total / 60;\n    *sec = total % 60;\n    return 0;\n}', '',
             [pattern('split', r'int\s+split_time\s*\(\s*int\s+total\s*,\s*int\s*\*\s*min\s*,\s*int\s*\*\s*sec\s*\)', 'Match the signature.')]),
        walk('Call it for 118 and -5, checking the return code', '', '', MAIN('int m, s;\nif (split_time(118, &m, &s) == 0) printf("118 s = %d:%02d\\n", m, s);\nif (split_time(-5, &m, &s) != 0) printf("error: negative time\\n");'), '',
             [out('split', '118 s = 1:58\nerror: negative time')]),
    ], start=head('stdio.h')),
    assignment('Sum and count', '''
        Write `void stats(const int *a, size_t n, int *sum, int *count_fast)` (fast = under 59). For `{58, 61, 57, 59}` print `sum 235, fast 2`.
    ''', ['Prints `sum 235, fast 2`'],
        prog('void stats(const int *a, size_t n, int *sum, int *count_fast) {\n    *sum = 0;\n    *count_fast = 0;\n    for (size_t i = 0; i < n; i++) {\n        *sum += a[i];\n        if (a[i] < 59) (*count_fast)++;\n    }\n}\n\n' + MAIN('int laps[] = {58, 61, 57, 59};\nint sum, fast;\nstats(laps, 4, &sum, &fast);\nprintf("sum %d, fast %d\\n", sum, fast);')), ['c.out-params'],
        [out('Prints `sum 235, fast 2`', 'sum 235, fast 2')], ['`(*count_fast)++` needs brackets.']),
], [('Why check the return code before reading an out-parameter?', 'On error, the out value may not have been written.')])

lesson(3, 'Pointer arithmetic and NULL', 15, ['c.ptr-arith'], [
    teach('Moving through memory', '''
        `p + 1` moves to the next **element**, not the next byte. Array indexing is pointer arithmetic: `a[i]` is `*(a + i)`.

        ```c
        for (const int *p = laps; p != laps + n; p++) total += *p;
        ```

        `NULL` means "points nowhere". Dereferencing NULL crashes (segfault). Functions like `strchr` and `malloc` return NULL to signal "not found" / "failed": always check.
    '''),
    cread('Walking with a pointer', [
        line('int laps[] = {58, 61, 57, 59};', ''),
        line('int total = 0;', ''),
        line('for (const int *p = laps; p != laps + 4; p++) total += *p;', '`laps + 4` is one past the end: compare, never dereference.'),
        line('printf("%d %d\\n", total, *(laps + 2));', '', ('What prints?', ['`235 57`', '`235 61`'], 0, '')),
    ], output='235 57'),
    teach('Pointer difference', '''
        Subtracting two pointers into the same array gives the number of elements between them (`ptrdiff_t`, printed with `%td`).
    '''),
    cread('Find index', [
        line('int laps[] = {58, 61, 57};', ''),
        line('const int *hit = find(laps, 3, 57);', ''),
        line('if (hit) printf("at %td\\n", hit - laps); else printf("none\\n");', '', ('What prints?', ['`at 2`', '`none`'], 0, '')),
    ], output='at 2', inc=('stddef.h', 'stdio.h'), pre=[line('const int *find(const int *a, size_t n, int x) { for (size_t i = 0; i < n; i++) if (a[i] == x) return a + i; return NULL; }', 'NULL when not found.')]),
    quiz(
        ('`a[i]` is the same as...', ['`*(a + i)`', '`a + i`'], 0, ''),
        ('Dereferencing NULL causes...', ['a crash (undefined behaviour)', 'zero'], 0, ''),
    ),
    typealong('Search and report', '''
        ```
        Sam: 57
        Lee: not found
        ```
    ''', ['c.ptr-arith', 'c.strings'], [
        walk('Write `const int *time_of(const char *names[], const int times[], size_t n, const char *who)` returning a pointer into times or NULL', '', '', 'const int *time_of(const char *names[], const int times[], size_t n, const char *who) {\n    for (size_t i = 0; i < n; i++) {\n        if (strcmp(names[i], who) == 0) return &times[i];\n    }\n    return NULL;\n}', '',
             [pattern('null', r'return\s+NULL', 'Return NULL when missing.')]),
        walk('Look up Sam and Lee, checking for NULL', '', '', MAIN('const char *names[] = {"Ava", "Sam"};\nint times[] = {58, 57};\nconst char *who[] = {"Sam", "Lee"};\nfor (size_t i = 0; i < 2; i++) {\n    const int *t = time_of(names, times, 2, who[i]);\n    if (t) printf("%s: %d\\n", who[i], *t);\n    else printf("%s: not found\\n", who[i]);\n}'), '',
             [out('find', 'Sam: 57\nLee: not found')]),
    ], start=head('stdio.h', 'string.h')),
    assignment('Max by pointers', '''
        Write `int max_of(const int *first, const int *last)` walking from first to last, and print it for `int rpm[] = {6500, 9000, 7200, 8100};` using `rpm` and `rpm + 4`.
    ''', ['Prints `9000`'],
        prog('int max_of(const int *first, const int *last) {\n    int m = *first;\n    for (const int *p = first; p != last; p++) {\n        if (*p > m) m = *p;\n    }\n    return m;\n}\n\n' + MAIN('int rpm[] = {6500, 9000, 7200, 8100};\nprintf("%d\\n", max_of(rpm, rpm + 4));')), ['c.ptr-arith'],
        [out('Prints `9000`', '9000')], ['Loop until p == last.']),
], [('What does `p + 1` do for an int pointer?', 'Moves to the next int (sizeof(int) bytes later).')])
