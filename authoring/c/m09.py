# C Module 9: function pointers.
MOD[0] = 'c-m09'

CONCEPTS.update({
    'c.fnptr': 'function pointers',
    'c.callbacks': 'callbacks and qsort',
    'c.dispatch': 'dispatch tables and vtables in C',
})

lesson(1, 'Function pointers', 15, ['c.fnptr'], [
    teach('Functions as values', '''
        A function has an address too. Store it in a pointer and call through it:

        ```c
        int boost(int hp) { return hp + 50; }
        int (*op)(int) = boost;         // pointer to "function taking int, returning int"
        op(255);                         // 305
        ```

        A `typedef` makes the syntax readable: `typedef int (*IntOp)(int);`.
    '''),
    cread('Calling through a pointer', [
        line('IntOp ops[] = {boost, halve};', ''),
        line('for (size_t i = 0; i < 2; i++) printf("%d ", ops[i](256));', ''),
        line('printf("\\n");', '', ('What prints?', ['`306 128`', '`256 256`'], 0, '')),
    ], output='306 128', pre=[line('typedef int (*IntOp)(int);', ''), line('int boost(int hp) { return hp + 50; }', ''), line('int halve(int x) { return x / 2; }', '')]),
    teach('Passing behaviour', '''
        Functions can take function pointers, letting the caller decide part of the logic: `int count_if(const int *a, size_t n, bool (*pred)(int))`. That's C's version of lambdas (without captures; pass a `void *ctx` for extra data).
    '''),
    cread('A predicate parameter', [
        line('int laps[] = {58, 61, 57, 59};', ''),
        line('printf("%d\\n", count_if(laps, 4, is_fast));', '', ('What prints?', ['`2`', '`4`'], 0, '')),
    ], output='2', inc=('stdbool.h', 'stdio.h'), pre=[line('bool is_fast(int t) { return t < 59; }', ''), line('int count_if(const int *a, size_t n, bool (*pred)(int)) { int c = 0; for (size_t i = 0; i < n; i++) if (pred(a[i])) c++; return c; }', '')]),
    quiz(
        ('`int (*f)(int)` declares...', ['a pointer to a function taking int and returning int', 'a function returning a pointer'], 0, ''),
        ('How do C callbacks get extra data?', ['A `void *` context parameter', 'Captures'], 0, ''),
    ),
    typealong('Unit converters', '''
        ```
        kmh: 160.9
        kw: 74.6
        ```
    ''', ['c.fnptr', 'c.structs'], [
        walk('Write `double to_kmh(double)` and `double to_kw(double)` plus `typedef double (*Conv)(double);`', '', '', 'typedef double (*Conv)(double);\n\ndouble to_kmh(double mph) {\n    return mph * 1.609;\n}\n\ndouble to_kw(double hp) {\n    return hp * 0.7457;\n}', '',
             [pattern('typedef', r'typedef\s+double\s*\(\s*\*\s*Conv\s*\)\s*\(\s*double\s*\)', 'Typedef the function pointer.')]),
        walk('Build a table of `{name, Conv}` structs and apply each to 100', '', '', MAIN('struct { const char *name; Conv fn; } table[] = {{"kmh", to_kmh}, {"kw", to_kw}};\nfor (size_t i = 0; i < 2; i++) printf("%s: %.1f\\n", table[i].name, table[i].fn(100));'), '',
             [out('conv', 'kmh: 160.9\nkw: 74.6')]),
    ], start=head('stdio.h')),
    assignment('Apply twice', '''
        Write `int apply_twice(int (*f)(int), int x)` and print `apply_twice(add_ten, 5)` where `add_ten` adds 10.
    ''', ['Prints `25`'],
        prog('int add_ten(int x) {\n    return x + 10;\n}\n\nint apply_twice(int (*f)(int), int x) {\n    return f(f(x));\n}\n\n' + MAIN('printf("%d\\n", apply_twice(add_ten, 5));')), ['c.fnptr'],
        [out('Prints `25`', '25')], ['Call f on f(x).']),
], [('What is a function pointer?', 'A variable holding a function\'s address so it can be called indirectly.')])

lesson(2, 'Callbacks and qsort', 12, ['c.callbacks'], [
    teach('qsort', '''
        The standard library's sort takes a **comparison callback**:

        ```c
        int cmp_int(const void *a, const void *b) {
            int x = *(const int *)a, y = *(const int *)b;
            return (x > y) - (x < y);      // -1, 0 or 1 without overflow
        }
        qsort(laps, n, sizeof laps[0], cmp_int);
        ```

        `void *` is a pointer to "anything": the callback casts it to the real type.
    '''),
    cread('Sorting ints', [
        line('int laps[] = {61, 57, 59, 58};', ''),
        line('qsort(laps, 4, sizeof laps[0], cmp_int);', ''),
        line('for (int i = 0; i < 4; i++) printf("%d ", laps[i]);', ''),
        line('printf("\\n");', '', ('What prints?', ['`57 58 59 61`', '`61 59 58 57`'], 0, '')),
    ], output='57 58 59 61', inc=('stdio.h', 'stdlib.h'), pre=[line('int cmp_int(const void *a, const void *b) { int x = *(const int *)a, y = *(const int *)b; return (x > y) - (x < y); }', '')]),
    teach('Sorting structs', '''
        The callback can compare any field: `const Lap *a = pa;` then compare `a->secs`. Ties can fall back to a second field. `bsearch` uses the same callback style to binary-search sorted arrays.
    '''),
    cread('bsearch', [
        line('int sorted[] = {57, 58, 59, 61};', ''),
        line('int key = 59;', ''),
        line('int *hit = bsearch(&key, sorted, 4, sizeof sorted[0], cmp_int);', ''),
        line('printf("%td\\n", hit ? hit - sorted : -1);', '', ('What prints?', ['`2`', '`-1`'], 0, '')),
    ], output='2', inc=('stddef.h', 'stdio.h', 'stdlib.h'), pre=[line('int cmp_int(const void *a, const void *b) { int x = *(const int *)a, y = *(const int *)b; return (x > y) - (x < y); }', '')]),
    quiz(
        ('What does qsort\'s callback return?', ['Negative, zero or positive', 'true or false'], 0, ''),
        ('Why `(x > y) - (x < y)` instead of `x - y`?', ['x - y can overflow', 'Style'], 0, ''),
    ),
    typealong('Leaderboard', '''
        ```
        1. Sam 57
        2. Ava 58
        3. Lee 60
        ```
    ''', ['c.callbacks', 'c.structs'], [
        walk('Declare `typedef struct { const char *driver; int secs; } Lap;` and `int cmp_lap(const void *pa, const void *pb)` comparing secs', '', '', 'typedef struct {\n    const char *driver;\n    int secs;\n} Lap;\n\nint cmp_lap(const void *pa, const void *pb) {\n    const Lap *a = pa, *b = pb;\n    return (a->secs > b->secs) - (a->secs < b->secs);\n}', '',
             [pattern('cmp', r'int\s+cmp_lap\s*\(\s*const\s+void\s*\*', 'Take const void *.')]),
        walk('Sort three laps with qsort and print ranked', '', '', MAIN('Lap laps[] = {{"Ava", 58}, {"Lee", 60}, {"Sam", 57}};\nqsort(laps, 3, sizeof laps[0], cmp_lap);\nfor (int i = 0; i < 3; i++) printf("%d. %s %d\\n", i + 1, laps[i].driver, laps[i].secs);'), '',
             [out('board', '1. Sam 57\n2. Ava 58\n3. Lee 60')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Descending sort', '''
        Write `int cmp_desc(const void *a, const void *b)` sorting ints from largest to smallest, sort `{6500, 9000, 7200}`, and print `9000 7200 6500`.
    ''', ['Prints `9000 7200 6500`'],
        prog('int cmp_desc(const void *a, const void *b) {\n    int x = *(const int *)a, y = *(const int *)b;\n    return (x < y) - (x > y);\n}\n\n' + MAIN('int rpm[] = {6500, 9000, 7200};\nqsort(rpm, 3, sizeof rpm[0], cmp_desc);\nprintf("%d %d %d\\n", rpm[0], rpm[1], rpm[2]);'), ('stdio.h', 'stdlib.h')), ['c.callbacks'],
        [out('Prints `9000 7200 6500`', '9000 7200 6500')], ['Swap the comparisons.']),
], [('How does qsort know how to compare your elements?', 'You pass a comparison callback.')])

lesson(3, 'Dispatch tables', 15, ['c.dispatch'], [
    teach('Polymorphism in C', '''
        A struct of function pointers is a **vtable**. The Linux kernel uses this everywhere (`struct file_operations`):

        ```c
        typedef struct {
            const char *name;
            int (*fee)(int amount);
        } PaymentOps;
        static const PaymentOps CARD = {"card", card_fee};
        static const PaymentOps CASH = {"cash", cash_fee};
        ```

        Code calls `ops->fee(900)` without knowing which implementation it has. C++ virtual functions compile to exactly this.
    '''),
    cread('A command table', [
        line('const char *cmds[] = {"start", "pit", "boost"};', ''),
        line('for (size_t i = 0; i < 3; i++) run(cmds[i]);', ''),
    ], output='engine started\nboxing this lap\nunknown command: boost', inc=('stdio.h', 'string.h'),
       pre=[line('void cmd_start(void) { printf("engine started\\n"); }', ''), line('void cmd_pit(void) { printf("boxing this lap\\n"); }', ''),
            line('static const struct { const char *name; void (*fn)(void); } CMDS[] = {{"start", cmd_start}, {"pit", cmd_pit}};', ''),
            line('void run(const char *c) { for (size_t i = 0; i < 2; i++) if (strcmp(CMDS[i].name, c) == 0) { CMDS[i].fn(); return; } printf("unknown command: %s\\n", c); }', '')]),
    teach('State machines', '''
        A table indexed by state → handler function is a clean, fast way to write state machines for embedded controllers and protocol parsers.
    '''),
    cread('State table', [
        line('State s = IDLE;', ''),
        line('for (int i = 0; i < 3; i++) s = STEP[s]();', ''),
        line('printf("final %d\\n", s);', '', ('After three steps from IDLE, which state number is final?', ['`1` (RACING)', '`2` (PIT)'], 0, 'IDLE → RACING → PIT → RACING.')),
    ], output='idle -> racing\nracing -> pit\npit -> racing\nfinal 1',
       pre=[line('typedef enum { IDLE, RACING, PIT } State;', ''),
            line('State on_idle(void) { printf("idle -> racing\\n"); return RACING; }', ''),
            line('State on_racing(void) { printf("racing -> pit\\n"); return PIT; }', ''),
            line('State on_pit(void) { printf("pit -> racing\\n"); return RACING; }', ''),
            line('static State (*const STEP[])(void) = {on_idle, on_racing, on_pit};', 'Indexed by state.')]),
    quiz(
        ('What is a vtable in C?', ['A struct of function pointers', 'A macro'], 0, ''),
        ('Advantage of a dispatch table over a long if/else chain?', ['Adding cases is just adding entries', 'It is shorter to type'], 0, ''),
    ),
    typealong('Payment vtable', '''
        ```
        card fee on $900: 27
        cash fee on $900: 0
        ```
    ''', ['c.dispatch', 'c.fnptr', 'c.structs'], [
        walk('Write `card_fee`, `cash_fee` and `typedef struct { const char *name; int (*fee)(int); } PaymentOps;` with two const instances', '', '', 'int card_fee(int amount) {\n    return amount * 3 / 100;\n}\n\nint cash_fee(int amount) {\n    (void)amount;\n    return 0;\n}\n\ntypedef struct {\n    const char *name;\n    int (*fee)(int amount);\n} PaymentOps;\n\nstatic const PaymentOps CARD = {"card", card_fee};\nstatic const PaymentOps CASH = {"cash", cash_fee};', '`(void)amount;` silences the unused-parameter warning.',
             [pattern('ops', r'int\s*\(\s*\*\s*fee\s*\)\s*\(\s*int', 'Store a fee function pointer.')]),
        walk('Write `void quote(const PaymentOps *p, int amount)` and call it for both', '', '', 'void quote(const PaymentOps *p, int amount) {\n    printf("%s fee on $%d: %d\\n", p->name, amount, p->fee(amount));\n}\n\n' + MAIN('quote(&CARD, 900);\nquote(&CASH, 900);'), '',
             [out('vtable', 'card fee on $900: 27\ncash fee on $900: 0')]),
    ], start=head('stdio.h')),
    assignment('Shape vtable', '''
        Write `typedef struct { const char *name; double (*area)(double); } ShapeOps;` with `circle_area(r)` (π r², use 3.14159265) and `square_area(s)`. Print each name and area for size 2 with `%.2f`: `circle 12.57`, `square 4.00`.
    ''', ['Prints `circle 12.57` then `square 4.00`'],
        prog('double circle_area(double r) {\n    return 3.14159265 * r * r;\n}\n\ndouble square_area(double s) {\n    return s * s;\n}\n\ntypedef struct {\n    const char *name;\n    double (*area)(double);\n} ShapeOps;\n\n' + MAIN('ShapeOps shapes[] = {{"circle", circle_area}, {"square", square_area}};\nfor (size_t i = 0; i < 2; i++) printf("%s %.2f\\n", shapes[i].name, shapes[i].area(2));')), ['c.dispatch', 'c.fnptr'],
        [out('Prints `circle 12.57` then `square 4.00`', 'circle 12.57\nsquare 4.00')], ['Same as PaymentOps.']),
], [('How do C programs get polymorphism?', 'Structs of function pointers (vtables).')])
