# C Module 3: arrays and strings.
MOD[0] = 'c-m03'

CONCEPTS.update({
    'c.arrays': 'arrays and their sizes',
    'c.strings': 'NUL-terminated strings and <string.h>',
    'c.safe-strings': 'safe string handling with snprintf',
})

lesson(1, 'Arrays', 15, ['c.arrays'], [
    teach('Fixed blocks of memory', '''
        ```c
        int laps[4] = {58, 61, 57, 59};
        size_t n = sizeof laps / sizeof laps[0];   // 4
        laps[0];                                    // first
        ```

        C does **no bounds checking**: `laps[4]` reads whatever memory comes next (undefined behaviour). When an array is passed to a function it becomes a pointer and forgets its size, so always pass the length too.
    '''),
    cread('Array length', [
        line('int laps[] = {58, 61, 57, 59};', 'Size inferred from the initialiser.'),
        line('size_t n = sizeof laps / sizeof laps[0];', ''),
        line('int total = 0;', ''),
        line('for (size_t i = 0; i < n; i++) total += laps[i];', ''),
        line('printf("%zu laps, total %d\\n", n, total);', '', ('What prints?', ['`4 laps, total 235`', '`16 laps, total 235`'], 0, '')),
    ], output='4 laps, total 235'),
    teach('Arrays into functions', '''
        ```c
        int best(const int *laps, size_t n);   // same as const int laps[]
        ```

        `const` promises the function won't modify the data.
    '''),
    cread('Passing an array', [
        line('int laps[] = {58, 61, 57};', ''),
        line('printf("%d\\n", best(laps, 3));', '', ('What prints?', ['`57`', '`58`'], 0, '')),
    ], output='57', pre=[line('int best(const int *a, size_t n) { int b = a[0]; for (size_t i = 1; i < n; i++) if (a[i] < b) b = a[i]; return b; }', '')]),
    quiz(
        ('Does C check array bounds?', ['No', 'Yes'], 0, ''),
        ('Why pass the length with an array?', ['The array decays to a pointer and loses its size', 'Style'], 0, ''),
    ),
    typealong('Sector times', '''
        ```
        Sectors: 19 21 18
        Lap: 58
        Slowest: sector 2
        ```
    ''', ['c.arrays', 'c.control'], [
        walk('In main, store `{19, 21, 18}`, print them, the total and the 1-based index of the slowest', '', '', MAIN('int sectors[] = {19, 21, 18};\nsize_t n = sizeof sectors / sizeof sectors[0];\nint total = 0;\nsize_t slow = 0;\nprintf("Sectors:");\nfor (size_t i = 0; i < n; i++) {\n    printf(" %d", sectors[i]);\n    total += sectors[i];\n    if (sectors[i] > sectors[slow]) slow = i;\n}\nprintf("\\nLap: %d\\n", total);\nprintf("Slowest: sector %zu\\n", slow + 1);'), '',
             [out('sectors', 'Sectors: 19 21 18\nLap: 58\nSlowest: sector 2')]),
    ], start=head('stdio.h')),
    assignment('Average function', '''
        Write `double average(const int *a, size_t n)` and print the average of `{57, 59, 58, 60}` with `%.2f`.
    ''', ['Prints `58.50`'],
        prog('double average(const int *a, size_t n) {\n    int s = 0;\n    for (size_t i = 0; i < n; i++) s += a[i];\n    return (double)s / n;\n}\n\n' + MAIN('int laps[] = {57, 59, 58, 60};\nprintf("%.2f\\n", average(laps, 4));')), ['c.arrays', 'c.functions'],
        [out('Prints `58.50`', '58.50')], ['Cast before dividing.']),
], [('How do you get an array\'s element count in the same scope?', 'sizeof arr / sizeof arr[0].')])

lesson(2, 'Strings', 15, ['c.strings'], [
    teach('Characters ending in \\0', '''
        A C string is a `char` array ending with a **NUL** byte `'\\0'`:

        ```c
        char model[] = "RX-7";        // 5 bytes: R X - 7 \\0
        strlen(model);                // 4 (doesn't count \\0)
        strcmp(a, b) == 0             // equal (never use == on strings)
        strchr(s, '-')                // pointer to first '-' or NULL
        ```

        `<string.h>` has the functions. Forgetting room for `\\0` is a classic overflow.
    '''),
    cread('strlen and strcmp', [
        line('char model[] = "RX-7";', ''),
        line('printf("%zu %zu %d\\n", strlen(model), sizeof model, strcmp(model, "RX-7") == 0);', '', ('What prints?', ['`4 5 1`', '`4 4 1`'], 0, 'sizeof includes the NUL.')),
    ], output='4 5 1', inc=('stdio.h', 'string.h')),
    teach('Walking characters', '''
        Loop until the NUL: `for (size_t i = 0; s[i] != '\\0'; i++)`. `<ctype.h>` has `toupper`, `isdigit`, `isspace` (cast chars to `unsigned char` first).
    '''),
    cread('Upper case in place', [
        line('char s[] = "drift";', ''),
        line("for (size_t i = 0; s[i] != '\\0'; i++) s[i] = (char)toupper((unsigned char)s[i]);", ''),
        line('printf("%s\\n", s);', '', ('What prints?', ['`DRIFT`', '`drift`'], 0, '')),
    ], output='DRIFT', inc=('ctype.h', 'stdio.h')),
    quiz(
        ('How do you compare two C strings?', ['`strcmp(a, b) == 0`', '`a == b`'], 0, ''),
        ('`strlen("abc")`?', ['3', '4'], 0, ''),
    ),
    typealong('Count digits', '''
        Input `S13Silvia180`, output:

        ```
        5 digits, 7 letters
        ```
    ''', ['c.strings', 'c.scanf'], [
        walk('Read a word and count digits and letters with `isdigit`/`isalpha`', '', '', MAIN('char s[64];\nif (scanf("%63s", s) != 1) return 1;\nint digits = 0, letters = 0;\nfor (size_t i = 0; s[i] != \'\\0\'; i++) {\n    unsigned char c = (unsigned char)s[i];\n    if (isdigit(c)) digits++;\n    else if (isalpha(c)) letters++;\n}\nprintf("%d digits, %d letters\\n", digits, letters);'), '',
             [out('count', '5 digits, 7 letters', stdin='S13Silvia180\n')]),
    ], start=head('ctype.h', 'stdio.h')),
    assignment('Find the dash', '''
        Use `strchr` on `"Mazda RX-7"` to find `-` and print the text from there with `%s`: `-7`.
    ''', ['Prints `-7`'],
        prog(MAIN('const char *car = "Mazda RX-7";\nconst char *dash = strchr(car, \'-\');\nif (dash) printf("%s\\n", dash);'), ('stdio.h', 'string.h')), ['c.strings'],
        [out('Prints `-7`', '-7')], ['strchr returns a pointer into the string.']),
], [('What ends every C string?', 'The NUL byte \'\\0\'.')])

lesson(3, 'Safe string handling', 15, ['c.safe-strings'], [
    teach('Never overflow a buffer', '''
        Buffer overflows are the #1 historic source of security holes. Rules:

        - Never use `gets` or `strcpy`/`strcat` into a fixed buffer without checking sizes.
        - Build strings with `snprintf(buf, sizeof buf, ...)`: it never writes past the end and always NUL-terminates.
        - Read lines with `fgets(buf, sizeof buf, stdin)`.

        ```c
        char label[16];
        snprintf(label, sizeof label, "%s #%d", name, number);
        ```
    '''),
    cread('snprintf truncates safely', [
        line('char buf[8];', ''),
        line('int needed = snprintf(buf, sizeof buf, "%s", "Mazda RX-7 FC");', 'Returns the length it wanted to write.'),
        line('printf("%s %d\\n", buf, needed);', '', ('What prints?', ['`Mazda R 13`', '`Mazda RX-7 FC 13`'], 0, '7 chars + NUL fit.')),
    ], output='Mazda R 13'),
    teach('fgets', '''
        `fgets` reads a whole line including spaces (and the newline, which you usually strip with `buf[strcspn(buf, "\\n")] = '\\0';`).
    '''),
    cread('Reading a line', [
        line('char line[64];', ''),
        line('if (!fgets(line, sizeof line, stdin)) return 1;', ''),
        line("line[strcspn(line, \"\\n\")] = '\\0';", 'Strip the newline.'),
        line('printf("[%s]\\n", line);', '', ('Input `Circuit of the Americas`: what prints?', ['`[Circuit of the Americas]`', '`[Circuit]`'], 0, '')),
    ], output='[Circuit of the Americas]', inc=('stdio.h', 'string.h'), stdin='Circuit of the Americas\n'),
    quiz(
        ('Safe way to build a formatted string?', ['`snprintf(buf, sizeof buf, ...)`', '`sprintf(buf, ...)`'], 0, ''),
        ('What does fgets read?', ['A line, up to the buffer size', 'One word'], 0, ''),
    ),
    typealong('Plate formatter', '''
        Input `rx7 fc`, output:

        ```
        RX7-FC (6 chars)
        ```
    ''', ['c.safe-strings', 'c.strings', 'c.scanf'], [
        walk('Read two words, join them with `snprintf` into a 16-byte buffer, upper-case, and print with its length', '', '', MAIN('char a[8], b[8], plate[16];\nif (scanf("%7s %7s", a, b) != 2) return 1;\nsnprintf(plate, sizeof plate, "%s-%s", a, b);\nfor (size_t i = 0; plate[i] != \'\\0\'; i++) plate[i] = (char)toupper((unsigned char)plate[i]);\nprintf("%s (%zu chars)\\n", plate, strlen(plate));'), '',
             [out('plate', 'RX7-FC (6 chars)', stdin='rx7 fc\n')]),
    ], start=head('ctype.h', 'stdio.h', 'string.h')),
    assignment('Safe label', '''
        Into `char label[12]`, `snprintf` the text `"#%d %s"` with 7 and `"Ava Muraya"`, then print the label (it will be truncated): `#7 Ava Mura`.
    ''', ['Prints `#7 Ava Mura`', 'Uses snprintf'],
        prog(MAIN('char label[12];\nsnprintf(label, sizeof label, "#%d %s", 7, "Ava Muraya");\nprintf("%s\\n", label);')), ['c.safe-strings'],
        [out('Prints `#7 Ava Mura`', '#7 Ava Mura'), pattern('Uses snprintf', r'snprintf\s*\(\s*label\s*,\s*sizeof', 'Use snprintf with sizeof label.')], ['11 characters + NUL.']),
], [('Why prefer snprintf over sprintf?', 'It never writes past the buffer and always NUL-terminates.')])
