# C Module 12: operating-system concepts.
MOD[0] = 'c-m12'

CONCEPTS.update({
    'c.args-env': 'argc/argv, environment and exit codes',
    'c.processes': 'processes, memory layout and system calls',
    'c.time': 'time and clocks',
})

lesson(1, 'Arguments, environment, exit codes', 15, ['c.args-env'], [
    teach('How the OS talks to your program', '''
        ```c
        int main(int argc, char *argv[]) {
            // argv[0] = program name, argv[1..argc-1] = arguments
            const char *home = getenv("HOME");     // NULL if unset
            return argc > 1 ? 0 : 2;               // exit code
        }
        ```

        Exit code 0 = success; scripts, CI and other programs check it. `EXIT_SUCCESS` / `EXIT_FAILURE` in `<stdlib.h>` name them.
    '''),
    cread('getenv', [
        line('const char *v = getenv("MURAYON_NOT_SET");', ''),
        line('printf("%s\\n", v ? v : "(unset)");', 'Always handle NULL.', ('What prints?', ['`(unset)`', 'A crash'], 0, '')),
    ], output='(unset)', inc=('stdio.h', 'stdlib.h')),
    teach('Parsing argv', '''
        Loop over `argv`, match flags with `strcmp`, convert values with `strtol`. Print usage to `stderr` (`fprintf(stderr, ...)`) and return a non-zero code on bad input.
    '''),
    cread('Simulated argv', [
        line('const char *argv[] = {"spintech", "--rotors", "3"};', 'Stands in for real arguments.'),
        line('int rotors = 2;', ''),
        line('for (int i = 1; i + 1 < 3; i += 2) if (strcmp(argv[i], "--rotors") == 0) rotors = atoi(argv[i + 1]);', ''),
        line('printf("rotors %d\\n", rotors);', '', ('What prints?', ['`rotors 3`', '`rotors 2`'], 0, '')),
    ], output='rotors 3', inc=('stdio.h', 'stdlib.h', 'string.h')),
    quiz(
        ('What is argv[0]?', ['The program name', 'The first user argument'], 0, ''),
        ('Exit code meaning success?', ['0', '1'], 0, ''),
    ),
    typealong('Flag parser', '''
        ```
        ok: rotors 3, boost 1.4
        error: unknown flag --nitro
        ```
    ''', ['c.args-env', 'c.errno', 'c.structs'], [
        walk('Write `typedef struct { int rotors; double boost; } Config;` and `int parse(int argc, const char *argv[], Config *c)` returning 0 or -1 (printing the error)', '', '', 'typedef struct {\n    int rotors;\n    double boost;\n} Config;\n\nint parse(int argc, const char *argv[], Config *c) {\n    c->rotors = 2;\n    c->boost = 1.0;\n    for (int i = 1; i < argc; i += 2) {\n        if (i + 1 >= argc) {\n            printf("error: missing value for %s\\n", argv[i]);\n            return -1;\n        }\n        if (strcmp(argv[i], "--rotors") == 0) c->rotors = atoi(argv[i + 1]);\n        else if (strcmp(argv[i], "--boost") == 0) c->boost = atof(argv[i + 1]);\n        else {\n            printf("error: unknown flag %s\\n", argv[i]);\n            return -1;\n        }\n    }\n    return 0;\n}', '',
             [pattern('parse', r'int\s+parse\s*\(\s*int\s+argc', 'Take argc and argv.')]),
        walk('Parse two simulated argument lists', '', '', MAIN('const char *good[] = {"spintech", "--rotors", "3", "--boost", "1.4"};\nconst char *bad[] = {"spintech", "--nitro", "1"};\nConfig c;\nif (parse(5, good, &c) == 0) printf("ok: rotors %d, boost %.1f\\n", c.rotors, c.boost);\nparse(3, bad, &c);'), '',
             [out('flags', 'ok: rotors 3, boost 1.4\nerror: unknown flag --nitro')]),
    ], start=head('stdio.h', 'stdlib.h', 'string.h')),
    assignment('Env with default', '''
        Write `const char *env_or(const char *name, const char *fallback)` and print `port ` + `env_or("MURAYON_PORT_UNSET", "8080")`.
    ''', ['Prints `port 8080`'],
        prog('const char *env_or(const char *name, const char *fallback) {\n    const char *v = getenv(name);\n    return v ? v : fallback;\n}\n\n' + MAIN('printf("port %s\\n", env_or("MURAYON_PORT_UNSET", "8080"));'), ('stdio.h', 'stdlib.h')), ['c.args-env'],
        [out('Prints `port 8080`', 'port 8080')], ['getenv returns NULL when unset.']),
], [('How does a C program report success to the shell?', 'By returning 0 from main (exit code).')])

lesson(2, 'Processes and memory layout', 15, ['c.processes'], [
    teach('Your program in memory', '''
        A running program is a **process** with its own virtual address space:

        ```text
        high  [ stack      ]  locals, return addresses (grows down)
              [   ...      ]
              [ heap       ]  malloc (grows up)
              [ data / bss ]  globals and statics
        low   [ text       ]  machine code
        ```

        Each process is isolated; the OS maps virtual addresses to physical RAM. **System calls** (`read`, `write`, `open`, `fork`) are how a process asks the kernel for anything outside its box. `printf` ends in a `write` syscall.
    '''),
    cread('Where things live', [
        line('static int counter = 0;', 'Data segment: lives for the whole program.'),
        line('int local = 1;', 'Stack.'),
        line('int *heap = malloc(sizeof *heap);', 'Heap.'),
        line('if (!heap) return 1;', ''),
        line('*heap = 2; counter += local + *heap;', ''),
        line('printf("%d\\n", counter);', ''),
        line('free(heap);', '', ('What prints?', ['`3`', '`0`'], 0, '')),
    ], output='3', inc=('stdio.h', 'stdlib.h')),
    teach('Processes on Linux and Windows', '''
        POSIX: `fork()` copies the process, `exec*()` replaces it with another program, `waitpid()` waits. Windows: `CreateProcess`. Portable C has `system("cmd")` (simple but shell-injection-prone with user input).
    '''),
    read('fork/exec (POSIX reference)', [
        line('pid_t pid = fork();', 'Now two processes run this code.'),
        line('if (pid == 0) { execlp("ls", "ls", "-l", (char *)NULL); _exit(127); }', 'Child: become ls.'),
        line('int status; waitpid(pid, &status, 0);', 'Parent: wait for it.'),
    ], intro='Read along (POSIX only).'),
    quiz(
        ('What is a system call?', ['A request from a process to the kernel', 'A function in your program'], 0, ''),
        ('Where do global variables live?', ['The data segment', 'The stack'], 0, ''),
    ),
    typealong('Static vs stack lifetime', '''
        ```
        calls: 1 2 3
        ```
    ''', ['c.processes', 'c.functions'], [
        walk('Write `int next_call(void)` using a `static int count` that persists between calls', 'A static local keeps its value across calls.', '', 'int next_call(void) {\n    static int count = 0;\n    return ++count;\n}', '',
             [pattern('static', r'static\s+int\s+count', 'Use a static local.')]),
        walk('Call it three times and print', '', '', MAIN('printf("calls:");\nfor (int i = 0; i < 3; i++) printf(" %d", next_call());\nprintf("\\n");'), '',
             [out('static', 'calls: 1 2 3')]),
    ], start=head('stdio.h')),
    assignment('Stack depth', '''
        Write recursive `int depth(int n)` returning `n == 0 ? 0 : 1 + depth(n - 1)` and print `depth(1000)` (each call uses a stack frame).
    ''', ['Prints `1000`'],
        prog('int depth(int n) {\n    return n == 0 ? 0 : 1 + depth(n - 1);\n}\n\n' + MAIN('printf("%d\\n", depth(1000));')), ['c.processes'],
        [out('Prints `1000`', '1000')], ['Base case 0.']),
], [('Name the main regions of a process\'s memory.', 'Text (code), data/bss, heap and stack.')])

lesson(3, 'Time', 12, ['c.time'], [
    teach('Clocks', '''
        - `time(NULL)`: seconds since 1970 (wall clock; can jump when the system clock changes).
        - `clock()`: CPU time used by the process.
        - `timespec_get(&ts, TIME_UTC)` (C11): seconds + nanoseconds.
        - POSIX `clock_gettime(CLOCK_MONOTONIC, ...)`: never jumps; best for measuring durations.

        `strftime` formats dates. Store times in UTC; convert for display.
    '''),
    cread('Formatting a fixed date', [
        line('struct tm t = {0};', ''),
        line('t.tm_year = 2026 - 1900; t.tm_mon = 11; t.tm_mday = 12;', 'Years since 1900; months from 0.'),
        line('char buf[32];', ''),
        line('strftime(buf, sizeof buf, "%Y-%m-%d", &t);', ''),
        line('printf("%s\\n", buf);', '', ('What prints?', ['`2026-12-12`', '`126-11-12`'], 0, '')),
    ], output='2026-12-12', inc=('stdio.h', 'time.h')),
    teach('Measuring code', '''
        Take a timestamp before and after, subtract. Repeat the work many times for short functions, and compare optimised builds.
    '''),
    cread('clock()', [
        line('clock_t start = clock();', ''),
        line('volatile long long s = 0; for (long long i = 0; i < 100000; i++) s += i;', '`volatile` stops the loop being optimised away.'),
        line('double secs = (double)(clock() - start) / CLOCKS_PER_SEC;', ''),
        line('printf("%lld %s\\n", (long long)s, secs >= 0 ? "measured" : "?");', 'Real durations vary by machine.'),
    ], output='4999950000 measured', inc=('stdio.h', 'time.h')),
    quiz(
        ('Which clock should measure durations?', ['A monotonic clock', 'time(NULL)'], 0, ''),
        ('`tm_mon = 0` means...', ['January', 'February'], 0, ''),
    ),
    typealong('Lap timer formatting', '''
        ```
        118250 ms = 1:58.250
        ```
    ''', ['c.time', 'c.out-params'], [
        walk('Write `void fmt_ms(long ms, char *out, size_t n)` producing `M:SS.mmm` with snprintf', '', '', 'void fmt_ms(long ms, char *out, size_t n) {\n    snprintf(out, n, "%ld:%02ld.%03ld", ms / 60000, (ms / 1000) % 60, ms % 1000);\n}', '',
             [pattern('fmt', r'void\s+fmt_ms', 'Write fmt_ms.')]),
        walk('Format 118250 ms', '', '', MAIN('char buf[16];\nfmt_ms(118250, buf, sizeof buf);\nprintf("118250 ms = %s\\n", buf);'), '',
             [out('fmt', '118250 ms = 1:58.250')]),
    ], start=head('stdio.h')),
    assignment('Day of year', '''
        Build `struct tm` for 2026-12-12 (as in the read-along) and print it with `strftime` format `"%d %b %Y"`: `12 Dec 2026`.
    ''', ['Prints `12 Dec 2026`'],
        prog(MAIN('struct tm t = {0};\nt.tm_year = 2026 - 1900;\nt.tm_mon = 11;\nt.tm_mday = 12;\nchar buf[32];\nstrftime(buf, sizeof buf, "%d %b %Y", &t);\nprintf("%s\\n", buf);'), ('stdio.h', 'time.h')), ['c.time'],
        [out('Prints `12 Dec 2026`', '12 Dec 2026')], ['%b is the short month name.']),
], [('Why use a monotonic clock for durations?', 'It never jumps when the wall clock is adjusted.')])
