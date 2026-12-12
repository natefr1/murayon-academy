# C Module 11: files.
MOD[0] = 'c-m11'

CONCEPTS.update({
    'c.fileio': 'fopen, fprintf, fgets and fclose',
    'c.binary-io': 'binary files with fread and fwrite',
    'c.errno': 'errno, perror and robust error handling',
})

lesson(1, 'Text files', 15, ['c.fileio'], [
    teach('FILE *', '''
        ```c
        FILE *f = fopen("laps.txt", "w");      // "r" read, "w" write, "a" append
        if (!f) { perror("fopen"); return 1; }
        fprintf(f, "%d\\n", 58);
        fclose(f);

        f = fopen("laps.txt", "r");
        char line[64];
        while (fgets(line, sizeof line, f)) { ... }
        fclose(f);
        ```

        Every successful `fopen` needs an `fclose` (it also flushes buffered output).
    '''),
    cread('Write then read', [
        line('FILE *f = fopen("laps.txt", "w");', ''),
        line('if (!f) return 1;', ''),
        line('fprintf(f, "58\\n61\\n57\\n");', ''),
        line('fclose(f);', ''),
        line('f = fopen("laps.txt", "r");', ''),
        line('if (!f) return 1;', ''),
        line('int t, sum = 0;', ''),
        line('while (fscanf(f, "%d", &t) == 1) sum += t;', ''),
        line('fclose(f);', ''),
        line('printf("%d\\n", sum);', '', ('What prints?', ['`176`', '`0`'], 0, '')),
    ], output='176'),
    teach('Line-based parsing', '''
        Read with `fgets`, then parse each line with `sscanf(line, "%15[^,],%d", name, &secs)`: `%[^,]` reads up to a comma. Check the count `sscanf` returns to skip bad lines.
    '''),
    cread('sscanf a CSV line', [
        line('char name[16]; int secs;', ''),
        line('int n = sscanf("Ava,58", "%15[^,],%d", name, &secs);', ''),
        line('printf("%d %s %d\\n", n, name, secs);', '', ('What prints?', ['`2 Ava 58`', '`1 Ava,58 0`'], 0, '')),
    ], output='2 Ava 58'),
    quiz(
        ('Mode to add to the end of a file?', ['"a"', '"w"'], 0, ''),
        ('What does fclose also do?', ['Flushes buffered writes', 'Deletes the file'], 0, ''),
    ),
    typealong('Session file', '''
        ```
        line 3: bad row 'Lee,fast'
        2 laps, best Sam 57
        ```
    ''', ['c.fileio', 'c.strings'], [
        walk('Write `session.csv` with three rows (one bad)', '', '', 'int write_session(const char *path) {\n    FILE *f = fopen(path, "w");\n    if (!f) return -1;\n    fprintf(f, "Ava,58\\nSam,57\\nLee,fast\\n");\n    fclose(f);\n    return 0;\n}', '',
             [pattern('write', r'fopen\s*\(\s*path\s*,\s*"w"\s*\)', 'Open for writing.')]),
        walk('Read it line by line with fgets + sscanf, report bad rows, track the best', '', '', MAIN('if (write_session("session.csv") != 0) return 1;\nFILE *f = fopen("session.csv", "r");\nif (!f) return 1;\nchar line[64], best_name[16] = "";\nint best = 1 << 30, count = 0, n = 0;\nwhile (fgets(line, sizeof line, f)) {\n    n++;\n    line[strcspn(line, "\\n")] = \'\\0\';\n    char name[16];\n    int secs;\n    if (sscanf(line, "%15[^,],%d", name, &secs) != 2) {\n        printf("line %d: bad row \'%s\'\\n", n, line);\n        continue;\n    }\n    count++;\n    if (secs < best) {\n        best = secs;\n        snprintf(best_name, sizeof best_name, "%s", name);\n    }\n}\nfclose(f);\nprintf("%d laps, best %s %d\\n", count, best_name, best);'), '',
             [out('file', "line 3: bad row 'Lee,fast'\n2 laps, best Sam 57")]),
    ], start=head('stdio.h', 'string.h')),
    assignment('Line counter', '''
        Write `"a\\nb\\nc\\n"` to `notes.txt`, then count lines with `fgets` and print `3 lines`.
    ''', ['Prints `3 lines`'],
        prog(MAIN('FILE *f = fopen("notes.txt", "w");\nif (!f) return 1;\nfputs("a\\nb\\nc\\n", f);\nfclose(f);\nf = fopen("notes.txt", "r");\nif (!f) return 1;\nchar line[32];\nint n = 0;\nwhile (fgets(line, sizeof line, f)) n++;\nfclose(f);\nprintf("%d lines\\n", n);')), ['c.fileio'],
        [out('Prints `3 lines`', '3 lines')], ['Close before reopening.']),
], [('How do you read a file line by line in C?', 'fgets in a loop until it returns NULL.')])

lesson(2, 'Binary files', 15, ['c.binary-io'], [
    teach('fread and fwrite', '''
        Binary files store raw bytes: compact and fast to load.

        ```c
        FILE *f = fopen("log.bin", "wb");
        fwrite(samples, sizeof samples[0], n, f);     // returns items written
        ...
        size_t got = fread(buf, sizeof buf[0], n, f);
        ```

        Use `"wb"` / `"rb"` (binary mode matters on Windows). For portable formats, write fixed-width fields in a fixed byte order (Module 7) rather than raw structs.
    '''),
    cread('Raw array round trip', [
        line('uint32_t out[3] = {4000, 6500, 9000}, in[3] = {0};', ''),
        line('FILE *f = fopen("rpm.bin", "wb"); if (!f) return 1;', ''),
        line('fwrite(out, sizeof out[0], 3, f); fclose(f);', ''),
        line('f = fopen("rpm.bin", "rb"); if (!f) return 1;', ''),
        line('size_t got = fread(in, sizeof in[0], 3, f); fclose(f);', ''),
        line('printf("%zu %u\\n", got, in[2]);', '', ('What prints?', ['`3 9000`', '`12 9000`'], 0, 'fread returns items, not bytes.')),
    ], output='3 9000', inc=('stdint.h', 'stdio.h')),
    teach('Headers in formats', '''
        Real binary formats start with a **magic number** and a version (`"MRYN"`, version 1) so readers can reject the wrong file and handle old versions.
    '''),
    cread('Magic check', [
        line('FILE *f = fopen("x.bin", "wb"); if (!f) return 1;', ''),
        line('fwrite("MRYN", 1, 4, f); fclose(f);', ''),
        line('char magic[4]; f = fopen("x.bin", "rb"); if (!f) return 1;', ''),
        line('size_t n = fread(magic, 1, 4, f); fclose(f);', ''),
        line('printf("%s\\n", n == 4 && memcmp(magic, "MRYN", 4) == 0 ? "valid" : "invalid");', '', ('What prints?', ['`valid`', '`invalid`'], 0, '')),
    ], output='valid', inc=('stdio.h', 'string.h')),
    quiz(
        ('What does fread return?', ['The number of items read', 'The number of bytes'], 0, ''),
        ('Why a magic number at the start of a file?', ['To recognise the format', 'Encryption'], 0, ''),
    ),
    typealong('Telemetry log', '''
        ```
        wrote 3 samples
        read 3: 4000@80 6500@120 9000@180
        ```
    ''', ['c.binary-io', 'c.endian'], [
        walk('Write `put_be32`/`get_be32` and `int save(const char *path, const uint32_t (*s)[2], size_t n)` writing a "MRYN" header then big-endian pairs', '', '', 'void put_be32(uint8_t out[4], uint32_t x) {\n    out[0] = (uint8_t)(x >> 24);\n    out[1] = (uint8_t)(x >> 16);\n    out[2] = (uint8_t)(x >> 8);\n    out[3] = (uint8_t)x;\n}\n\nuint32_t get_be32(const uint8_t in[4]) {\n    return (uint32_t)in[0] << 24 | (uint32_t)in[1] << 16 | (uint32_t)in[2] << 8 | in[3];\n}\n\nint save(const char *path, const uint32_t (*s)[2], size_t n) {\n    FILE *f = fopen(path, "wb");\n    if (!f) return -1;\n    fwrite("MRYN", 1, 4, f);\n    for (size_t i = 0; i < n; i++) {\n        uint8_t b[8];\n        put_be32(b, s[i][0]);\n        put_be32(b + 4, s[i][1]);\n        fwrite(b, 1, 8, f);\n    }\n    fclose(f);\n    return 0;\n}', '',
             [pattern('save', r'fopen\s*\(\s*path\s*,\s*"wb"\s*\)', 'Open with "wb".')]),
        walk('Save three samples, then read the header and records back and print them', '', '', MAIN('const uint32_t samples[3][2] = {{4000, 80}, {6500, 120}, {9000, 180}};\nif (save("log.bin", samples, 3) != 0) return 1;\nprintf("wrote 3 samples\\n");\nFILE *f = fopen("log.bin", "rb");\nif (!f) return 1;\nchar magic[4];\nif (fread(magic, 1, 4, f) != 4 || memcmp(magic, "MRYN", 4) != 0) {\n    fclose(f);\n    return 1;\n}\nuint8_t b[8];\nint n = 0;\nchar out[128] = "";\nwhile (fread(b, 1, 8, f) == 8) {\n    char item[32];\n    snprintf(item, sizeof item, " %u@%u", get_be32(b), get_be32(b + 4));\n    strncat(out, item, sizeof out - strlen(out) - 1);\n    n++;\n}\nfclose(f);\nprintf("read %d:%s\\n", n, out);'), '',
             [out('bin', 'wrote 3 samples\nread 3: 4000@80 6500@120 9000@180')]),
    ], start=head('stdint.h', 'stdio.h', 'string.h')),
    assignment('Count bytes', '''
        Write the 5 bytes `{1, 2, 3, 4, 5}` to `b.bin` with fwrite, read them back with `fread(buf, 1, sizeof buf, f)` into a 16-byte buffer, and print how many were read: `5`.
    ''', ['Prints `5`'],
        prog(MAIN('unsigned char data[5] = {1, 2, 3, 4, 5}, buf[16];\nFILE *f = fopen("b.bin", "wb");\nif (!f) return 1;\nfwrite(data, 1, 5, f);\nfclose(f);\nf = fopen("b.bin", "rb");\nif (!f) return 1;\nsize_t n = fread(buf, 1, sizeof buf, f);\nfclose(f);\nprintf("%zu\\n", n);')), ['c.binary-io'],
        [out('Prints `5`', '5')], ['fread stops at end of file.']),
], [('Why use "wb" and "rb"?', 'Binary mode avoids newline translation on Windows.')])

lesson(3, 'errno and robust errors', 12, ['c.errno'], [
    teach('Why did it fail?', '''
        Many library calls set the global `errno` on failure. `perror("fopen")` prints a message like `fopen: No such file or directory`; `strerror(errno)` gives the text.

        Robust C checks **every** call that can fail (fopen, malloc, fwrite, fclose…) and cleans up on each error path. Return error codes upward; print near the top.
    '''),
    cread('Missing file', [
        line('FILE *f = fopen("does-not-exist.txt", "r");', ''),
        line('if (!f) printf("error: %s\\n", strerror(errno));', ''),
    ], output='error: No such file or directory', inc=('errno.h', 'stdio.h', 'string.h')),
    teach('strtol over atoi', '''
        `atoi("12x")` silently returns 12 and `atoi("x")` 0. `strtol(s, &end, 10)` tells you where parsing stopped and sets `errno = ERANGE` on overflow, so you can reject bad input.
    '''),
    cread('strtol validation', [
        line('const char *inputs[] = {"58", "5x8"};', ''),
        line('for (int i = 0; i < 2; i++) { char *end; errno = 0; long v = strtol(inputs[i], &end, 10); if (errno || *end != \'\\0\') printf("bad: %s\\n", inputs[i]); else printf("%ld\\n", v); }', ''),
    ], output='58\nbad: 5x8', inc=('errno.h', 'stdio.h', 'stdlib.h')),
    quiz(
        ('What does perror print?', ['Your prefix plus the errno message', 'A stack trace'], 0, ''),
        ('Why prefer strtol to atoi?', ['It reports where parsing stopped and overflow', 'It is shorter'], 0, ''),
    ),
    typealong('Safe number parser', '''
        ```
        58 -> ok 58
        -3 -> out of range
        fast -> not a number
        ```
    ''', ['c.errno', 'c.out-params'], [
        walk('Write `int parse_lap(const char *s, int *out)` returning 0 ok, 1 not a number, 2 out of range (valid 1..600)', '', '', 'int parse_lap(const char *s, int *out) {\n    char *end;\n    errno = 0;\n    long v = strtol(s, &end, 10);\n    if (end == s || *end != \'\\0\') return 1;\n    if (errno == ERANGE || v < 1 || v > 600) return 2;\n    *out = (int)v;\n    return 0;\n}', '',
             [pattern('strtol', r'strtol\s*\(', 'Use strtol.')]),
        walk('Parse three inputs and print each result', '', '', MAIN('const char *inputs[] = {"58", "-3", "fast"};\nfor (int i = 0; i < 3; i++) {\n    int v;\n    int rc = parse_lap(inputs[i], &v);\n    if (rc == 0) printf("%s -> ok %d\\n", inputs[i], v);\n    else if (rc == 2) printf("%s -> out of range\\n", inputs[i]);\n    else printf("%s -> not a number\\n", inputs[i]);\n}'), '',
             [out('parse', '58 -> ok 58\n-3 -> out of range\nfast -> not a number')]),
    ], start=head('errno.h', 'stdio.h', 'stdlib.h')),
    assignment('Open or explain', '''
        Try to open `missing.cfg` for reading; on failure print `cannot open missing.cfg: ` followed by `strerror(errno)`.
    ''', ['Prints `cannot open missing.cfg: No such file or directory`'],
        prog(MAIN('FILE *f = fopen("missing.cfg", "r");\nif (!f) {\n    printf("cannot open missing.cfg: %s\\n", strerror(errno));\n    return 0;\n}\nfclose(f);'), ('errno.h', 'stdio.h', 'string.h')), ['c.errno'],
        [out('Prints `cannot open missing.cfg: No such file or directory`', 'cannot open missing.cfg: No such file or directory')], ['strerror(errno).']),
], [('Where does C report why a call failed?', 'In errno (read via perror/strerror).')])
