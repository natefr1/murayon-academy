# C Module 20: systems architecture.
MOD[0] = 'c-m20'

CONCEPTS.update({
    'c.modules': 'modules: headers, opaque types and APIs',
    'c.errors-design': 'error-handling conventions for libraries',
    'c.capstone': 'putting a small C system together',
})

lesson(1, 'Modules and opaque types', 15, ['c.modules'], [
    teach('Designing a C library', '''
        A module is a `.h` (the public API) plus a `.c` (the private implementation). The best C APIs hide their structs:

        ```c
        // telemetry.h
        typedef struct Telemetry Telemetry;          // opaque: callers can't see inside
        Telemetry *tm_create(int capacity);
        int        tm_push(Telemetry *t, double v);
        double     tm_mean(const Telemetry *t);
        void       tm_destroy(Telemetry *t);
        ```

        Callers can only use the functions, so you can change the struct freely. Prefix every name (`tm_`) because C has one global namespace. Pair every `create` with a `destroy`.
    '''),
    cread('Using an opaque API', [
        line('Telemetry *t = tm_create(4);', ''),
        line('tm_push(t, 7000); tm_push(t, 7500);', ''),
        line('printf("mean rpm %.0f\\n", tm_mean(t));', '', ('What prints?', ['`mean rpm 7250`', '`mean rpm 0`'], 0, '')),
        line('tm_destroy(t);', ''),
    ], output='mean rpm 7250', inc=('stdio.h', 'stdlib.h'),
       pre=[line('typedef struct Telemetry Telemetry;', 'The header part.'),
            line('struct Telemetry { int cap, n; double *v; };', 'In real code this lives only in telemetry.c.'),
            line('Telemetry *tm_create(int cap) { Telemetry *t = malloc(sizeof *t); t->cap = cap; t->n = 0; t->v = malloc(cap * sizeof *t->v); return t; }', ''),
            line('int tm_push(Telemetry *t, double x) { if (t->n == t->cap) return -1; t->v[t->n++] = x; return 0; }', ''),
            line('double tm_mean(const Telemetry *t) { double s = 0; for (int i = 0; i < t->n; i++) s += t->v[i]; return t->n ? s / t->n : 0; }', ''),
            line('void tm_destroy(Telemetry *t) { if (t) { free(t->v); free(t); } }', '')]),
    teach('Layers', '''
        Systems are layers: hardware/OS → platform wrappers (files, sockets, threads) → core logic (pure, testable) → application. Keep core logic free of I/O so it's easy to test.
    '''),
    cread('Pure core function', [
        line('printf("%d\\n", shift_point(7600, 7500));', 'No I/O inside: easy to test.', ('What prints?', ['`1`', '`0`'], 0, '')),
    ], output='1', pre=[line('int shift_point(int rpm, int redline) { return rpm >= redline; }', '')]),
    quiz(
        ('Why hide the struct behind a typedef?', ['Callers cannot depend on internals', 'It is faster'], 0, ''),
        ('Why prefix names like `tm_`?', ['C has one global namespace', 'Required by the compiler'], 0, ''),
    ),
    typealong('A counter module', '''
        ```
        laps: 3
        ```
    ''', ['c.modules', 'c.malloc'], [
        walk('Write an opaque `Counter` with `ctr_new`, `ctr_inc`, `ctr_get` and `ctr_free`', '', '', 'typedef struct Counter Counter;\nstruct Counter {\n    int n;\n};\n\nCounter *ctr_new(void) {\n    Counter *c = malloc(sizeof *c);\n    if (c) c->n = 0;\n    return c;\n}\n\nvoid ctr_inc(Counter *c) { c->n++; }\nint ctr_get(const Counter *c) { return c->n; }\nvoid ctr_free(Counter *c) { free(c); }', '',
             [pattern('api', r'Counter\s*\*\s*ctr_new[\s\S]*ctr_free', 'Write the four functions.')]),
        walk('Count three laps through the API only', '', '', MAIN('Counter *c = ctr_new();\nfor (int i = 0; i < 3; i++) ctr_inc(c);\nprintf("laps: %d\\n", ctr_get(c));\nctr_free(c);'), '',
             [out('counter', 'laps: 3')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Stack module', '''
        Write an opaque fixed-capacity int stack: `Stack *st_new(int cap)`, `int st_push(Stack *, int)`, `int st_pop(Stack *, int *out)`, `void st_free(Stack *)`. Push 1, 2, 3 and pop all, printing `3 2 1`.
    ''', ['Prints `3 2 1`'],
        prog('typedef struct Stack Stack;\nstruct Stack {\n    int cap, n;\n    int *v;\n};\n\nStack *st_new(int cap) {\n    Stack *s = malloc(sizeof *s);\n    s->cap = cap;\n    s->n = 0;\n    s->v = malloc(cap * sizeof *s->v);\n    return s;\n}\n\nint st_push(Stack *s, int x) {\n    if (s->n == s->cap) return -1;\n    s->v[s->n++] = x;\n    return 0;\n}\n\nint st_pop(Stack *s, int *out) {\n    if (s->n == 0) return -1;\n    *out = s->v[--s->n];\n    return 0;\n}\n\nvoid st_free(Stack *s) {\n    if (s) {\n        free(s->v);\n        free(s);\n    }\n}\n\n' + MAIN('Stack *s = st_new(4);\nfor (int i = 1; i <= 3; i++) st_push(s, i);\nint x;\nwhile (st_pop(s, &x) == 0) printf("%d ", x);\nprintf("\\n");\nst_free(s);'), ('stdio.h', 'stdlib.h')), ['c.modules'],
        [out('Prints `3 2 1`', '3 2 1')], ['Free the array, then the struct.']),
], [('What is an opaque type?', 'A struct declared in the header but defined only in the .c file.')])

lesson(2, 'Error conventions', 15, ['c.errors-design'], [
    teach('Pick one and stick to it', '''
        C has no exceptions. Common conventions:

        - Return `0` for success, negative error codes for failure; results go through out-parameters.
        - Return `NULL` for failed constructors.
        - Define an `enum` of error codes and a `*_strerror` function for messages.
        - `goto cleanup` for freeing resources on every error path.
    '''),
    cread('Error enum and message', [
        line('printf("%s\\n", err_str(ERR_RANGE));', '', ('What prints?', ['`value out of range`', '`2`'], 0, '')),
    ], output='value out of range',
       pre=[line('typedef enum { OK = 0, ERR_NOMEM = -1, ERR_RANGE = -2 } Err;', ''),
            line('const char *err_str(Err e) { switch (e) { case OK: return "ok"; case ERR_NOMEM: return "out of memory"; case ERR_RANGE: return "value out of range"; } return "unknown"; }', '')]),
    teach('goto cleanup', '''
        One exit path that frees everything, in reverse order of acquisition: the C equivalent of destructors.

        ```c
        int rc = -1;
        char *a = malloc(..); if (!a) goto out;
        char *b = malloc(..); if (!b) goto out_a;
        rc = 0;
        free(b);
        out_a: free(a);
        out: return rc;
        ```
    '''),
    cread('Single cleanup path', [
        line('printf("rc %d\\n", work(1));', '', ('What prints?', ['`rc -2`', '`rc 0`'], 0, '')),
    ], output='rc -2', inc=('stdio.h', 'stdlib.h'),
       pre=[line('int work(int fail) { int rc = 0; char *a = malloc(8); if (!a) return -1; if (fail) { rc = -2; goto out; } a[0] = 1; out: free(a); return rc; }', '')]),
    quiz(
        ('How do C functions usually return results when they also return error codes?', ['Through out-parameters', 'Through globals'], 0, ''),
        ('Why `goto cleanup`?', ['One place frees resources on every path', 'It is faster'], 0, ''),
    ),
    typealong('Parse a gear', '''
        ```
        gear 4
        error: value out of range
        error: not a number
        ```
    ''', ['c.errors-design', 'c.enums'], [
        walk('Define `Err` with `OK`, `ERR_PARSE`, `ERR_RANGE` and `err_str`', '', '', 'typedef enum { OK = 0, ERR_PARSE = -1, ERR_RANGE = -2 } Err;\n\nconst char *err_str(Err e) {\n    switch (e) {\n    case OK: return "ok";\n    case ERR_PARSE: return "not a number";\n    case ERR_RANGE: return "value out of range";\n    }\n    return "unknown";\n}', '',
             [pattern('enum', r'typedef\s+enum[\s\S]*err_str', 'Define the enum and err_str.')]),
        walk('Write `Err parse_gear(const char *s, int *out)` using strtol and test three inputs', '', '', 'Err parse_gear(const char *s, int *out) {\n    char *end;\n    long v = strtol(s, &end, 10);\n    if (end == s || *end) return ERR_PARSE;\n    if (v < 1 || v > 6) return ERR_RANGE;\n    *out = (int)v;\n    return OK;\n}\n\n' + MAIN('const char *in[] = {"4", "9", "x"};\nfor (int i = 0; i < 3; i++) {\n    int g;\n    Err e = parse_gear(in[i], &g);\n    if (e == OK) printf("gear %d\\n", g);\n    else printf("error: %s\\n", err_str(e));\n}'), '',
             [out('parse', 'gear 4\nerror: value out of range\nerror: not a number')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Checked divide', '''
        Write `int divide(int a, int b, int *out)` returning -1 when b is 0. Print `7` for 21/3 and `error: divide by zero` for 1/0.
    ''', ['Prints `7` then `error: divide by zero`'],
        prog('int divide(int a, int b, int *out) {\n    if (b == 0) return -1;\n    *out = a / b;\n    return 0;\n}\n\n' + MAIN('int r;\nif (divide(21, 3, &r) == 0) printf("%d\\n", r);\nif (divide(1, 0, &r) != 0) printf("error: divide by zero\\n");')), ['c.errors-design'],
        [out('Prints `7` then `error: divide by zero`', '7\nerror: divide by zero')], ['Result through *out.']),
], [('Common C error convention?', 'Return 0 or a negative code; results through out-parameters.')])

lesson(3, 'Capstone: a lap logger', 20, ['c.capstone'], [
    teach('Everything together', '''
        This final lesson combines the course: an opaque module, dynamic memory, error codes, parsing, sorting and output. The system reads lap lines like `lap 3 61.42`, stores them, and reports the best lap and the average.
    '''),
    cread('Parsing one line with sscanf', [
        line('int lap; double t;', ''),
        line('int n = sscanf("lap 3 61.42", "lap %d %lf", &lap, &t);', 'sscanf returns how many fields matched.'),
        line('printf("%d fields: lap %d in %.2f\\n", n, lap, t);', '', ('What prints?', ['`2 fields: lap 3 in 61.42`', '`3 fields`'], 0, '')),
    ], output='2 fields: lap 3 in 61.42'),
    teach('Growing storage', '''
        The log doesn't know how many laps will arrive, so it doubles its capacity with `realloc` when full: amortised O(1) per push.
    '''),
    cread('Doubling capacity', [
        line('int cap = 1, grows = 0;', ''),
        line('for (int n = 0; n < 10; n++) if (n == cap) { cap *= 2; grows++; }', ''),
        line('printf("cap %d after %d grows\\n", cap, grows);', '', ('What prints?', ['`cap 16 after 4 grows`', '`cap 10 after 9 grows`'], 0, '')),
    ], output='cap 16 after 4 grows'),
    quiz(
        ('What does sscanf return?', ['The number of fields matched', 'The string length'], 0, ''),
        ('Why double capacity instead of +1?', ['Amortised O(1) appends', 'Uses less memory'], 0, ''),
    ),
    typealong('Lap logger', '''
        ```
        3 laps, best lap 2 (60.95), average 61.39
        rejected: bad line
        ```
    ''', ['c.capstone', 'c.modules', 'c.errors-design', 'c.realloc'], [
        walk('Define the opaque `LapLog` (laps + times arrays, n, cap) with `ll_new` and `ll_free`', '', '', 'typedef struct LapLog LapLog;\nstruct LapLog {\n    int *lap;\n    double *t;\n    int n, cap;\n};\n\nLapLog *ll_new(void) {\n    LapLog *g = calloc(1, sizeof *g);\n    return g;\n}\n\nvoid ll_free(LapLog *g) {\n    if (g) {\n        free(g->lap);\n        free(g->t);\n        free(g);\n    }\n}', '',
             [pattern('loglog', r'LapLog\s*\*\s*ll_new[\s\S]*ll_free', 'Write ll_new and ll_free.')]),
        walk('Write `int ll_add_line(LapLog *g, const char *line)`: parse with sscanf (-1 if bad), grow with realloc when full', '', '', 'int ll_add_line(LapLog *g, const char *line) {\n    int lap;\n    double t;\n    if (sscanf(line, "lap %d %lf", &lap, &t) != 2) return -1;\n    if (g->n == g->cap) {\n        int nc = g->cap ? g->cap * 2 : 4;\n        int *nl = realloc(g->lap, nc * sizeof *nl);\n        if (!nl) return -2;\n        g->lap = nl;\n        double *nt = realloc(g->t, nc * sizeof *nt);\n        if (!nt) return -2;\n        g->t = nt;\n        g->cap = nc;\n    }\n    g->lap[g->n] = lap;\n    g->t[g->n] = t;\n    g->n++;\n    return 0;\n}', '',
             [pattern('add', r'sscanf\s*\(\s*line[\s\S]*realloc', 'Parse, then grow.')]),
        walk('Write `void ll_report(const LapLog *g)` printing count, best lap and average', '', '', 'void ll_report(const LapLog *g) {\n    if (g->n == 0) {\n        printf("no laps\\n");\n        return;\n    }\n    int best = 0;\n    double sum = 0;\n    for (int i = 0; i < g->n; i++) {\n        sum += g->t[i];\n        if (g->t[i] < g->t[best]) best = i;\n    }\n    printf("%d laps, best lap %d (%.2f), average %.2f\\n", g->n, g->lap[best], g->t[best], sum / g->n);\n}', '',
             [pattern('report', r'void\s+ll_report', 'Write ll_report.')]),
        walk('Feed four lines (one malformed), report, free', '', '', MAIN('const char *lines[] = {"lap 1 61.80", "lap 2 60.95", "garbage", "lap 3 61.42"};\nLapLog *g = ll_new();\nint bad = 0;\nfor (int i = 0; i < 4; i++) {\n    if (ll_add_line(g, lines[i]) != 0) bad = 1;\n}\nll_report(g);\nif (bad) printf("rejected: bad line\\n");\nll_free(g);'), '',
             [out('logger', '3 laps, best lap 2 (60.95), average 61.39\nrejected: bad line')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Slowest lap', '''
        Using `sscanf` and an array, parse `{"lap 1 62.0", "lap 2 63.5", "lap 3 61.0"}` and print `slowest: lap 2 (63.50)`.
    ''', ['Prints `slowest: lap 2 (63.50)`'],
        prog(MAIN('const char *lines[] = {"lap 1 62.0", "lap 2 63.5", "lap 3 61.0"};\nint worst_lap = 0;\ndouble worst = -1;\nfor (int i = 0; i < 3; i++) {\n    int lap;\n    double t;\n    if (sscanf(lines[i], "lap %d %lf", &lap, &t) == 2 && t > worst) {\n        worst = t;\n        worst_lap = lap;\n    }\n}\nprintf("slowest: lap %d (%.2f)\\n", worst_lap, worst);')), ['c.capstone'],
        [out('Prints `slowest: lap 2 (63.50)`', 'slowest: lap 2 (63.50)')], ['Track the max as you parse.']),
], [('What does this capstone combine?', 'Opaque modules, dynamic memory, error codes, parsing and reporting.')])
