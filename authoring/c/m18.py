# C Module 18: performance.
MOD[0] = 'c-m18'

CONCEPTS.update({
    'c.measure': 'measuring time with clock_gettime and clock',
    'c.algorithmic': 'algorithmic wins before micro-optimisation',
    'c.optimizer': 'compiler optimisation levels and inlining',
})

lesson(1, 'Measure first', 15, ['c.measure'], [
    teach('Never guess', '''
        The rule of performance work: **measure, change one thing, measure again**. Guesses about what's slow are usually wrong.

        - `clock()` from `<time.h>` measures CPU time; divide by `CLOCKS_PER_SEC`.
        - `timespec_get(&ts, TIME_UTC)` (C11) gives wall-clock time in seconds + nanoseconds.
        - For real profiling: `perf`, `gprof` (`-pg`), or Visual Studio's profiler on Windows.

        Timing output changes every run, so lessons print whether something finished rather than the exact time.
    '''),
    cread('Elapsed time helper', [
        line('struct timespec a, b;', ''),
        line('timespec_get(&a, TIME_UTC);', ''),
        line('volatile long s = 0; for (long i = 0; i < 1000000; i++) s += i;', '`volatile` stops the compiler deleting the loop.'),
        line('timespec_get(&b, TIME_UTC);', ''),
        line('double ms = (b.tv_sec - a.tv_sec) * 1e3 + (b.tv_nsec - a.tv_nsec) / 1e6;', ''),
        line('printf("sum %ld, took %s\\n", s, ms >= 0 ? "a measurable time" : "??");', '', ('What prints?', ['`sum 499999500000, took a measurable time`', '`sum 0`'], 0, '')),
    ], output='sum 499999500000, took a measurable time', inc=('stdio.h', 'time.h')),
    teach('Benchmark hygiene', '''
        - Build with optimisations (`-O2`) when measuring: debug builds lie.
        - Run several times and take the minimum or median.
        - Make sure the result is *used* (print it), or the optimiser may remove the work.
    '''),
    cread('Repeat and take the best', [
        line('double runs[5] = {12.4, 11.9, 15.2, 11.8, 12.1};', 'Pretend these are measured milliseconds.'),
        line('double best = runs[0]; for (int i = 1; i < 5; i++) if (runs[i] < best) best = runs[i];', ''),
        line('printf("best of 5: %.1f ms\\n", best);', '', ('What prints?', ['`best of 5: 11.8 ms`', '`best of 5: 12.7 ms`'], 0, '')),
    ], output='best of 5: 11.8 ms'),
    quiz(
        ('First step of any optimisation?', ['Measure', 'Rewrite in assembly'], 0, ''),
        ('Why print the result of benchmarked work?', ['So the optimiser cannot delete it', 'For style'], 0, ''),
    ),
    typealong('Median of runs', '''
        ```
        median: 12.1 ms
        ```
    ''', ['c.measure', 'c.callbacks'], [
        walk('Write a `cmp_double` comparator for qsort', '', '', 'int cmp_double(const void *a, const void *b) {\n    double x = *(const double *)a, y = *(const double *)b;\n    return (x > y) - (x < y);\n}', '',
             [pattern('cmp', r'int\s+cmp_double', 'Write the comparator.')]),
        walk('Sort five timings and print the middle one', 'The median ignores one-off slow runs (a background update, a cache miss storm).', '', MAIN('double runs[5] = {12.4, 11.9, 15.2, 11.8, 12.1};\nqsort(runs, 5, sizeof runs[0], cmp_double);\nprintf("median: %.1f ms\\n", runs[2]);'), '',
             [out('median', 'median: 12.1 ms')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Average speed', '''
        Write `double mean(const double *a, int n)` and print the mean of `{10.0, 12.0, 14.0}` as `mean: 12.0`.
    ''', ['Prints `mean: 12.0`'],
        prog('double mean(const double *a, int n) {\n    double s = 0;\n    for (int i = 0; i < n; i++) s += a[i];\n    return s / n;\n}\n\n' + MAIN('double a[] = {10.0, 12.0, 14.0};\nprintf("mean: %.1f\\n", mean(a, 3));')), ['c.measure'],
        [out('Prints `mean: 12.0`', 'mean: 12.0')], ['Sum then divide.']),
], [('Why use the median or minimum of several timing runs?', 'Single runs are noisy; background activity distorts them.')])

lesson(2, 'Better algorithms win', 15, ['c.algorithmic'], [
    teach('Big-O beats tricks', '''
        Switching an O(n²) loop for an O(n log n) or O(n) one beats any micro-optimisation once n is large. Typical wins:

        - nested search → sort + binary search, or a hash table
        - repeated `strlen` in a loop condition → compute once
        - recomputing sums → prefix sums
    '''),
    cread('Counting work', [
        line('long n = 10000;', ''),
        line('long quadratic = n * n, nlogn = n * 14;', 'log2(10000) ≈ 14.'),
        line('printf("%ld vs %ld steps\\n", quadratic, nlogn);', '', ('What prints?', ['`100000000 vs 140000 steps`', '`10000 vs 14 steps`'], 0, '')),
    ], output='100000000 vs 140000 steps'),
    teach('Prefix sums', '''
        `pre[i]` = sum of the first i elements. Any range sum `a[l..r)` is then `pre[r] - pre[l]`: O(1) per query instead of O(n).
    '''),
    cread('Range sums', [
        line('int a[] = {3, 1, 4, 1, 5, 9};', ''),
        line('int pre[7] = {0}; for (int i = 0; i < 6; i++) pre[i + 1] = pre[i] + a[i];', ''),
        line('printf("%d %d\\n", pre[4] - pre[1], pre[6] - pre[0]);', 'Sum of a[1..4) and of everything.', ('What prints?', ['`6 23`', '`8 23`'], 0, '')),
    ], output='6 23'),
    quiz(
        ('n = 1,000,000: roughly how many steps for O(n²)?', ['10^12', '10^6'], 0, ''),
        ('What does a prefix-sum array make O(1)?', ['Range sum queries', 'Sorting'], 0, ''),
    ),
    typealong('strlen in the loop condition', '''
        ```
        spaces: 3
        ```
    ''', ['c.algorithmic', 'c.strings'], [
        walk('Write `int count_spaces(const char *s)` that computes `strlen` once, not every iteration', '`for (i = 0; i < strlen(s); i++)` re-scans the string each time: O(n²).', '', 'int count_spaces(const char *s) {\n    size_t n = strlen(s);\n    int c = 0;\n    for (size_t i = 0; i < n; i++) {\n        if (s[i] == \' \') c++;\n    }\n    return c;\n}', '',
             [pattern('once', r'size_t\s+n\s*=\s*strlen', 'Hoist strlen out of the loop.')]),
        walk('Count the spaces in a sentence', '', '', MAIN('printf("spaces: %d\\n", count_spaces("lap one two three"));'), '',
             [out('spaces', 'spaces: 3')]),
    ], start=head('stdio.h', 'string.h')),
    assignment('Fastest lap window', '''
        With prefix sums over `{60, 58, 61, 57, 59}`, print the smallest total of any 2 consecutive laps: `best 2-lap: 116`.
    ''', ['Prints `best 2-lap: 116`'],
        prog(MAIN('int a[] = {60, 58, 61, 57, 59};\nint pre[6] = {0};\nfor (int i = 0; i < 5; i++) pre[i + 1] = pre[i] + a[i];\nint best = pre[2] - pre[0];\nfor (int i = 1; i + 2 <= 5; i++) {\n    int s = pre[i + 2] - pre[i];\n    if (s < best) best = s;\n}\nprintf("best 2-lap: %d\\n", best);')), ['c.algorithmic'],
        [out('Prints `best 2-lap: 116`', 'best 2-lap: 116')], ['pre[i+2] - pre[i] is laps i and i+1.']),
], [('Biggest performance lever?', 'A better algorithm or data structure.')])

lesson(3, 'Working with the optimiser', 12, ['c.optimizer'], [
    teach('Let the compiler help', '''
        | flag | meaning |
        |---|---|
        | `-O0` | no optimisation (debugging) |
        | `-O2` | standard release |
        | `-O3` | more aggressive (vectorisation) |
        | `-march=native` | use your CPU's instructions |
        | `-flto` | optimise across files |

        Help the optimiser: small `static` functions get inlined; `const` and `restrict` tell it pointers don't alias; avoid undefined behaviour (the optimiser assumes it never happens).
    '''),
    cread('restrict', [
        line('void add(int n, int *restrict dst, const int *restrict a, const int *restrict b) { for (int i = 0; i < n; i++) dst[i] = a[i] + b[i]; }', 'Promise: no overlap, so it can vectorise.'),
        line('int a[3] = {1, 2, 3}, b[3] = {10, 20, 30}, d[3];', ''),
        line('add(3, d, a, b); printf("%d %d %d\\n", d[0], d[1], d[2]);', '', ('What prints?', ['`11 22 33`', '`1 2 3`'], 0, '')),
    ], output='11 22 33', pre=[]),
    teach('static inline', '''
        `static inline` in a header gives each file its own copy of a tiny function, which the compiler can inline. Use it for small helpers like `clamp` or `min`, not for big functions.
    '''),
    cread('static inline clamp', [
        line('printf("%d %d %d\\n", clamp(-5, 0, 100), clamp(50, 0, 100), clamp(250, 0, 100));', '', ('What prints?', ['`0 50 100`', '`-5 50 250`'], 0, '')),
    ], output='0 50 100', pre=[line('static inline int clamp(int v, int lo, int hi) { return v < lo ? lo : v > hi ? hi : v; }', '')]),
    quiz(
        ('What does `restrict` promise?', ['The pointers do not overlap', 'The data is read-only'], 0, ''),
        ('Typical release optimisation level?', ['`-O2`', '`-O0`'], 0, ''),
    ),
    typealong('Inline helpers', '''
        ```
        throttle: 0 42 100
        ```
    ''', ['c.optimizer', 'c.functions'], [
        walk('Write `static inline int clamp_pct(int v)` limiting v to 0..100', '', '', 'static inline int clamp_pct(int v) {\n    return v < 0 ? 0 : v > 100 ? 100 : v;\n}', '',
             [pattern('inline', r'static\s+inline\s+int\s+clamp_pct', 'Use static inline.')]),
        walk('Clamp three raw throttle readings', '', '', MAIN('printf("throttle: %d %d %d\\n", clamp_pct(-3), clamp_pct(42), clamp_pct(117));'), '',
             [out('clamp', 'throttle: 0 42 100')]),
    ], start=head('stdio.h')),
    assignment('Scale in place', '''
        Write `void scale(int n, double *restrict v, double k)` multiplying each element by k, apply it to `{1.5, 2.0}` with k = 2, and print `3.0 4.0`.
    ''', ['Prints `3.0 4.0`'],
        prog('void scale(int n, double *restrict v, double k) {\n    for (int i = 0; i < n; i++) v[i] *= k;\n}\n\n' + MAIN('double v[] = {1.5, 2.0};\nscale(2, v, 2.0);\nprintf("%.1f %.1f\\n", v[0], v[1]);')), ['c.optimizer'],
        [out('Prints `3.0 4.0`', '3.0 4.0')], ['restrict goes after the *.']),
], [('What does -O2 do?', 'Enables the standard set of compiler optimisations.')])
