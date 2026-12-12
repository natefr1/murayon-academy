# C Module 5: manual memory.
MOD[0] = 'c-m05'

CONCEPTS.update({
    'c.malloc': 'malloc, free and the heap',
    'c.realloc': 'growing buffers with realloc',
    'c.ownership': 'ownership conventions, leaks and dangling pointers',
})

lesson(1, 'malloc and free', 15, ['c.malloc'], [
    teach('Memory you manage', '''
        Locals live on the **stack** and vanish when the function returns. For data whose size is known only at run time, or that must outlive the function, use the **heap**:

        ```c
        int *laps = malloc(n * sizeof *laps);   // may return NULL
        if (!laps) { /* out of memory */ }
        ...
        free(laps);
        laps = NULL;                            // avoid a dangling pointer
        ```

        Every `malloc` needs exactly one `free`. `calloc(n, size)` also zeroes the memory.
    '''),
    cread('Heap array', [
        line('size_t n = 4;', ''),
        line('int *laps = malloc(n * sizeof *laps);', '`sizeof *laps` stays right if the type changes.'),
        line('if (!laps) return 1;', ''),
        line('for (size_t i = 0; i < n; i++) laps[i] = 57 + (int)i;', ''),
        line('printf("%d %d\\n", laps[0], laps[3]);', ''),
        line('free(laps);', '', ('What prints?', ['`57 60`', '`0 0`'], 0, '')),
    ], output='57 60', inc=('stdio.h', 'stdlib.h')),
    teach('Classic bugs', '''
        - **Leak**: forgetting `free` (memory grows until the program dies).
        - **Use-after-free**: using a pointer after `free`.
        - **Double free**: freeing twice.

        Compile with `-fsanitize=address` during development: it reports each at the exact line.
    '''),
    cread('calloc zeroes', [
        line('int *counts = calloc(3, sizeof *counts);', ''),
        line('if (!counts) return 1;', ''),
        line('counts[1] += 2;', ''),
        line('printf("%d %d %d\\n", counts[0], counts[1], counts[2]);', ''),
        line('free(counts);', '', ('What prints?', ['`0 2 0`', 'Garbage'], 0, '')),
    ], output='0 2 0', inc=('stdio.h', 'stdlib.h')),
    quiz(
        ('What must you check after malloc?', ['That it did not return NULL', 'Nothing'], 0, ''),
        ('Using memory after free is...', ['undefined behaviour', 'fine until the next malloc'], 0, ''),
    ),
    typealong('Lap buffer', '''
        Input `3 58 61 57`, output:

        ```
        stored 3 laps, best 57
        ```
    ''', ['c.malloc', 'c.scanf', 'c.arrays'], [
        walk('Read n, malloc an int array, fill it, find the best, free it', '', '', MAIN('size_t n;\nif (scanf("%zu", &n) != 1 || n == 0) return 1;\nint *laps = malloc(n * sizeof *laps);\nif (!laps) return 1;\nfor (size_t i = 0; i < n; i++) {\n    if (scanf("%d", &laps[i]) != 1) {\n        free(laps);\n        return 1;\n    }\n}\nint best = laps[0];\nfor (size_t i = 1; i < n; i++) {\n    if (laps[i] < best) best = laps[i];\n}\nprintf("stored %zu laps, best %d\\n", n, best);\nfree(laps);'), 'Even the error path frees the buffer.',
             [out('heap', 'stored 3 laps, best 57', stdin='3 58 61 57\n'), pattern('free', r'free\s*\(\s*laps\s*\)', 'Free the buffer.')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Squares on the heap', '''
        `malloc` space for 5 ints, store `i * i` for i = 0..4, print them separated by spaces, then `free`.
    ''', ['Prints `0 1 4 9 16`', 'Frees the memory'],
        prog(MAIN('int *sq = malloc(5 * sizeof *sq);\nif (!sq) return 1;\nfor (int i = 0; i < 5; i++) sq[i] = i * i;\nfor (int i = 0; i < 5; i++) printf(i ? " %d" : "%d", sq[i]);\nprintf("\\n");\nfree(sq);'), ('stdio.h', 'stdlib.h')), ['c.malloc'],
        [out('Prints `0 1 4 9 16`', '0 1 4 9 16'), pattern('Frees the memory', r'free\s*\(\s*sq\s*\)', 'Call free.')], ['Check for NULL.']),
], [('Stack vs heap?', 'Stack: automatic, freed on return. Heap: malloc/free, lives until freed.')])

lesson(2, 'Growing with realloc', 15, ['c.realloc'], [
    teach('A dynamic array by hand', '''
        C has no vector, so you build one: a pointer, a length and a capacity. When full, double the capacity with `realloc`:

        ```c
        int *bigger = realloc(v->data, new_cap * sizeof *bigger);
        if (!bigger) return -1;      // the old block is still valid!
        v->data = bigger;
        ```

        Never write `p = realloc(p, ...)`: on failure you'd lose (leak) the original block.
    '''),
    cread('Doubling', [
        line('size_t cap = 2, len = 0;', ''),
        line('int *v = malloc(cap * sizeof *v);', ''),
        line('if (!v) return 1;', ''),
        line('for (int x = 1; x <= 5; x++) { if (len == cap) { int *b = realloc(v, 2 * cap * sizeof *b); if (!b) { free(v); return 1; } v = b; cap *= 2; } v[len++] = x; }', ''),
        line('printf("len %zu cap %zu last %d\\n", len, cap, v[len - 1]);', ''),
        line('free(v);', '', ('What prints?', ['`len 5 cap 8 last 5`', '`len 5 cap 5 last 5`'], 0, '2 → 4 → 8.')),
    ], output='len 5 cap 8 last 5', inc=('stdio.h', 'stdlib.h')),
    teach('Amortised cost', '''
        Doubling means each element is copied a small constant number of times on average: pushes are O(1) amortised. Growing by +1 each time would be O(n²).
    '''),
    read('A vector API (reference)', [
        line('typedef struct { int *data; size_t len, cap; } IntVec;', ''),
        line('int  vec_push(IntVec *v, int x);   // 0 = ok, -1 = out of memory', ''),
        line('void vec_free(IntVec *v);', ''),
    ], intro='Read along: you will build this in the walkthrough.'),
    quiz(
        ('Why not `p = realloc(p, n)`?', ['On failure the original block leaks', 'It is slower'], 0, ''),
        ('Why double the capacity?', ['Amortised O(1) pushes', 'To waste memory'], 0, ''),
    ),
    typealong('IntVec', '''
        ```
        len 6 cap 8: 58 61 57 59 60 56
        ```
    ''', ['c.realloc', 'c.malloc', 'c.out-params'], [
        walk('Declare `typedef struct { int *data; size_t len, cap; } IntVec;` and `int vec_push(IntVec *v, int x)` that grows by doubling (start at 4)', '`v->data` accesses a field through a pointer (Module 6).', '',
             'typedef struct {\n    int *data;\n    size_t len, cap;\n} IntVec;\n\nint vec_push(IntVec *v, int x) {\n    if (v->len == v->cap) {\n        size_t cap = v->cap ? v->cap * 2 : 4;\n        int *bigger = realloc(v->data, cap * sizeof *bigger);\n        if (!bigger) return -1;\n        v->data = bigger;\n        v->cap = cap;\n    }\n    v->data[v->len++] = x;\n    return 0;\n}', '',
             [pattern('realloc', r'int\s*\*\s*bigger\s*=\s*realloc', 'Assign realloc to a temporary.')]),
        walk('Push six laps, print, and free', '', '', MAIN('IntVec v = {0};\nint laps[] = {58, 61, 57, 59, 60, 56};\nfor (size_t i = 0; i < 6; i++) {\n    if (vec_push(&v, laps[i]) != 0) return 1;\n}\nprintf("len %zu cap %zu:", v.len, v.cap);\nfor (size_t i = 0; i < v.len; i++) printf(" %d", v.data[i]);\nprintf("\\n");\nfree(v.data);'), '`{0}` zero-initialises the struct.',
             [out('vec', 'len 6 cap 8: 58 61 57 59 60 56')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Grow a string', '''
        Start with `char *s = malloc(4); strcpy(s, "RX");`, then grow it with a temporary `realloc` to 16 bytes and `strcat(s, "-7 FC")`. Print `RX-7 FC` and free.
    ''', ['Prints `RX-7 FC`', 'Uses a temporary for realloc'],
        prog(MAIN('char *s = malloc(4);\nif (!s) return 1;\nstrcpy(s, "RX");\nchar *bigger = realloc(s, 16);\nif (!bigger) {\n    free(s);\n    return 1;\n}\ns = bigger;\nstrcat(s, "-7 FC");\nprintf("%s\\n", s);\nfree(s);'), ('stdio.h', 'stdlib.h', 'string.h')), ['c.realloc', 'c.malloc'],
        [out('Prints `RX-7 FC`', 'RX-7 FC'), pattern('Uses a temporary for realloc', r'\*\s*bigger\s*=\s*realloc', 'Assign realloc to a temporary pointer.')], ['Check for NULL.']),
], [('How do you grow a malloc\'d block safely?', 'realloc into a temporary, check for NULL, then assign.')])

lesson(3, 'Ownership conventions', 12, ['c.ownership'], [
    teach('Who frees what?', '''
        C has no ownership system, so APIs document it:

        - "Returns a newly allocated string; **caller must free**."
        - "Takes ownership of `buf`" vs "borrows `buf` (does not free)".
        - Pair constructors and destructors: `engine_create()` / `engine_destroy()`.

        Single exit cleanup with `goto` is idiomatic in C for releasing several resources on error.
    '''),
    cread('Caller frees', [
        line('char *label = make_label("Ava", 7);', ''),
        line('if (!label) return 1;', ''),
        line('printf("%s\\n", label);', ''),
        line('free(label);', 'The documented contract: caller frees.', ('What prints?', ['`#7 Ava`', '`Ava`'], 0, '')),
    ], output='#7 Ava', inc=('stdio.h', 'stdlib.h'),
       pre=[line('/* Returns a new string; the caller must free it. */', ''), line('char *make_label(const char *name, int n) { char *s = malloc(32); if (s) snprintf(s, 32, "#%d %s", n, name); return s; }', '')]),
    teach('goto cleanup', '''
        ```c
        FILE *f = NULL; char *buf = NULL; int rc = -1;
        f = fopen(path, "r"); if (!f) goto done;
        buf = malloc(4096);  if (!buf) goto done;
        ... rc = 0;
        done:
            free(buf);
            if (f) fclose(f);
            return rc;
        ```

        `free(NULL)` is allowed, which keeps cleanup simple.
    '''),
    cread('free(NULL) is safe', [
        line('char *p = NULL;', ''),
        line('free(p);', 'Does nothing.'),
        line('printf("ok\\n");', '', ('What prints?', ['`ok`', 'A crash'], 0, '')),
    ], output='ok', inc=('stdio.h', 'stdlib.h')),
    quiz(
        ('How does C document memory ownership?', ['In comments/API docs and naming conventions', 'The compiler enforces it'], 0, ''),
        ('Is `free(NULL)` allowed?', ['Yes, it does nothing', 'No, it crashes'], 0, ''),
    ),
    typealong('Create / destroy pair', '''
        ```
        Garage RX-7 with 3 slots
        freed
        ```
    ''', ['c.ownership', 'c.malloc'], [
        walk('Declare `typedef struct { char name[16]; int *slots; size_t n; } Garage;` with `Garage *garage_create(const char *name, size_t n)` and `void garage_destroy(Garage *g)`', '', '',
             'typedef struct {\n    char name[16];\n    int *slots;\n    size_t n;\n} Garage;\n\nGarage *garage_create(const char *name, size_t n) {\n    Garage *g = malloc(sizeof *g);\n    if (!g) return NULL;\n    g->slots = calloc(n, sizeof *g->slots);\n    if (!g->slots) {\n        free(g);\n        return NULL;\n    }\n    snprintf(g->name, sizeof g->name, "%s", name);\n    g->n = n;\n    return g;\n}\n\nvoid garage_destroy(Garage *g) {\n    if (!g) return;\n    free(g->slots);\n    free(g);\n}', 'Free inner allocations before the struct itself.',
             [pattern('pair', r'garage_create[\s\S]*garage_destroy', 'Write both functions.')]),
        walk('Create one, print it, destroy it', '', '', MAIN('Garage *g = garage_create("RX-7", 3);\nif (!g) return 1;\nprintf("Garage %s with %zu slots\\n", g->name, g->n);\ngarage_destroy(g);\nprintf("freed\\n");'), '',
             [out('garage', 'Garage RX-7 with 3 slots\nfreed')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Duplicate a string', '''
        Write `char *dup(const char *s)` that mallocs `strlen(s) + 1` bytes and copies with `memcpy` (caller frees). Print `dup("S13 Silvia")` and free it.
    ''', ['Prints `S13 Silvia`'],
        prog('/* Returns a copy of s; the caller must free it. */\nchar *dup(const char *s) {\n    size_t n = strlen(s) + 1;\n    char *copy = malloc(n);\n    if (copy) memcpy(copy, s, n);\n    return copy;\n}\n\n' + MAIN('char *d = dup("S13 Silvia");\nif (!d) return 1;\nprintf("%s\\n", d);\nfree(d);'), ('stdio.h', 'stdlib.h', 'string.h')), ['c.ownership', 'c.malloc'],
        [out('Prints `S13 Silvia`', 'S13 Silvia')], ['+1 for the NUL.']),
], [('What is a create/destroy pair?', 'Matching functions that allocate and free an object, documenting ownership.')])
