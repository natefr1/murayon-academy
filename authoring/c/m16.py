# C Module 16: computer architecture.
MOD[0] = 'c-m16'

CONCEPTS.update({
    'c.representation': "two's complement and floating point",
    'c.alignment': 'alignment and padding',
    'c.memory-hierarchy': 'caches and the memory hierarchy',
})

lesson(1, 'Number representation', 15, ['c.representation'], [
    teach("How numbers are stored", '''
        - **Two's complement** for signed integers: -1 is all ones (`0xFF` in 8 bits). Range of int8: -128..127.
        - **IEEE 754** floats: sign, exponent, mantissa. Most decimals (0.1) can't be represented exactly, so `0.1 + 0.2 != 0.3`.

        Consequences: never compare floats with `==`; never use floats for money; watch signed/unsigned mixing (`-1 < 1u` is false!).
    '''),
    cread("Two's complement", [
        line('int8_t x = -1;', ''),
        line('printf("%02X %d\\n", (uint8_t)x, (int8_t)0x80);', '', ('What prints?', ['`FF -128`', '`01 128`'], 0, '')),
    ], output='FF -128', inc=('stdint.h', 'stdio.h')),
    teach('Float comparison', '''
        Compare with a tolerance: `fabs(a - b) < 1e-9`. Integers in cents or milli-units avoid the problem entirely.
    '''),
    cread('0.1 + 0.2', [
        line('double s = 0.1 + 0.2;', ''),
        line('printf("%d %d %.17f\\n", s == 0.3, fabs(s - 0.3) < 1e-9, s);', '', ('What prints?', ['`0 1 0.30000000000000004`', '`1 1 0.3`'], 0, '')),
    ], output='0 1 0.30000000000000004', inc=('math.h', 'stdio.h')),
    quiz(
        ("-1 in 8-bit two's complement?", ['`0xFF`', '`0x81`'], 0, ''),
        ('Should money use double?', ['No: use integer cents', 'Yes'], 0, ''),
    ),
    typealong('Signed/unsigned trap', '''
        ```
        -1 < 1u is 0
        fixed: -1 < 1 is 1
        ```
    ''', ['c.representation', 'c.types'], [
        walk('Show that `-1 < 1u` is false (the -1 converts to a huge unsigned value), then fix it by casting', 'Compile with -Wextra and gcc warns about this comparison.', '', MAIN('int a = -1;\nunsigned b = 1u;\nprintf("-1 < 1u is %d\\n", (unsigned)a < b);\nprintf("fixed: -1 < 1 is %d\\n", a < (int)b);'), '',
             [out('trap', '-1 < 1u is 0\nfixed: -1 < 1 is 1')]),
    ], start=head('stdio.h')),
    assignment('Close enough', '''
        Write `int nearly_equal(double a, double b)` using `fabs(a - b) < 1e-9` and print `nearly_equal(0.1 + 0.2, 0.3)` and `nearly_equal(1.0, 1.1)`.
    ''', ['Prints `1` then `0`'],
        prog('int nearly_equal(double a, double b) {\n    return fabs(a - b) < 1e-9;\n}\n\n' + MAIN('printf("%d\\n", nearly_equal(0.1 + 0.2, 0.3));\nprintf("%d\\n", nearly_equal(1.0, 1.1));'), ('math.h', 'stdio.h')), ['c.representation'],
        [out('Prints `1` then `0`', '1\n0')], ['A tolerance compare.']),
], [('Why is 0.1 + 0.2 != 0.3 in floating point?', 'Most decimal fractions cannot be represented exactly in binary.')])

lesson(2, 'Alignment and padding', 15, ['c.alignment'], [
    teach('Where fields land', '''
        CPUs read data fastest (or only) at addresses aligned to its size: a 4-byte int at a multiple of 4. The compiler inserts **padding** in structs to keep fields aligned:

        ```c
        struct A { char c; int i; char d; };   // 12 bytes: 1 + 3 pad + 4 + 1 + 3 pad
        struct B { int i; char c; char d; };   //  8 bytes: reordered
        ```

        Ordering fields from largest to smallest saves memory, which matters for millions of particles or packets. `offsetof` and `_Alignof` let you inspect layouts.
    '''),
    cread('Reordering fields', [
        line('printf("%zu %zu\\n", sizeof(struct A), sizeof(struct B));', '', ('What prints (typical)?', ['`12 8`', '`6 6`'], 0, '')),
    ], output='12 8', pre=[line('struct A { char c; int i; char d; };', ''), line('struct B { int i; char c; char d; };', '')]),
    teach('offsetof', '''
        `offsetof(struct A, i)` gives the byte offset of a field (in `<stddef.h>`): essential when parsing binary formats or talking to hardware.
    '''),
    cread('Offsets', [
        line('printf("%zu %zu %zu\\n", offsetof(struct A, c), offsetof(struct A, i), offsetof(struct A, d));', '', ('What prints?', ['`0 4 8`', '`0 1 5`'], 0, '')),
    ], output='0 4 8', inc=('stddef.h', 'stdio.h'), pre=[line('struct A { char c; int i; char d; };', '')]),
    quiz(
        ('Why does the compiler add padding?', ['To keep fields aligned for fast access', 'For security'], 0, ''),
        ('How do you usually shrink a struct?', ['Order fields from largest to smallest', 'Use more chars'], 0, ''),
    ),
    typealong('Packet layout', '''
        ```
        loose: 24 bytes
        tight: 16 bytes
        saved for 1M samples: 8000000 bytes
        ```
    ''', ['c.alignment', 'c.structs'], [
        walk('Declare `struct Loose { uint8_t gear; double speed; uint16_t rpm; uint8_t flags; }` and a reordered `struct Tight`', '', '', 'struct Loose {\n    uint8_t gear;\n    double speed;\n    uint16_t rpm;\n    uint8_t flags;\n};\n\nstruct Tight {\n    double speed;\n    uint16_t rpm;\n    uint8_t gear;\n    uint8_t flags;\n};', '',
             [pattern('structs', r'struct\s+Loose[\s\S]*struct\s+Tight', 'Declare both.')]),
        walk('Print both sizes and the saving for a million samples', '', '', MAIN('printf("loose: %zu bytes\\n", sizeof(struct Loose));\nprintf("tight: %zu bytes\\n", sizeof(struct Tight));\nprintf("saved for 1M samples: %zu bytes\\n", (sizeof(struct Loose) - sizeof(struct Tight)) * 1000000u);'), '',
             [out('layout', 'loose: 24 bytes\ntight: 16 bytes\nsaved for 1M samples: 8000000 bytes')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('Alignment of double', '''
        Print `_Alignof(double)` and `sizeof(struct { char c; double d; })` on one line: `8 16`.
    ''', ['Prints `8 16`'],
        prog('struct S {\n    char c;\n    double d;\n};\n\n' + MAIN('printf("%zu %zu\\n", _Alignof(double), sizeof(struct S));')), ['c.alignment'],
        [out('Prints `8 16`', '8 16')], ['7 bytes of padding after c.']),
], [('What is struct padding?', 'Unused bytes the compiler inserts to keep fields aligned.')])

lesson(3, 'The memory hierarchy', 15, ['c.memory-hierarchy'], [
    teach('Fast and small, slow and big', '''
        | level | size | latency |
        |---|---|---|
        | registers | bytes | ~0 cycles |
        | L1 cache | ~32 KB | ~4 cycles |
        | L2 / L3 | MB | 12-40 cycles |
        | RAM | GB | ~200 cycles |
        | SSD | TB | ~100,000 cycles |

        Caches load 64-byte **lines**. Programs that walk memory sequentially use every byte fetched; programs that jump around waste most of each line. That's why arrays beat linked lists and why loop order matters.
    '''),
    cread('Row-major order', [
        line('static int grid[3][4] = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};', 'Stored row after row.'),
        line('int *flat = &grid[0][0];', ''),
        line('printf("%d %d\\n", flat[5], grid[1][1]);', 'Element 5 in memory is row 1, column 1.', ('What prints?', ['`6 6`', '`5 6`'], 0, '')),
    ], output='6 6'),
    teach('Loop order', '''
        For `grid[row][col]`, put `row` in the outer loop and `col` in the inner loop so you move through memory sequentially. Swapping them can be several times slower on large arrays, with identical results.
    '''),
    cread('Counting cache lines touched', [
        line('const int line = 64 / (int)sizeof(int);', '16 ints per 64-byte line.'),
        line('int seq_lines = 1000 / line + (1000 % line != 0);', 'Sequential: neighbours share lines.'),
        line('printf("%d ints per line, ~%d lines for 1000 sequential ints\\n", line, seq_lines);', ''),
    ], output='16 ints per line, ~63 lines for 1000 sequential ints'),
    quiz(
        ('How big is a typical cache line?', ['64 bytes', '4 KB'], 0, ''),
        ('Why are arrays faster than linked lists to traverse?', ['Sequential memory uses cache lines fully', 'Fewer instructions'], 0, ''),
    ),
    typealong('Same result, better order', '''
        ```
        row-major sum 78, column-major sum 78
        ```
    ''', ['c.memory-hierarchy', 'c.arrays'], [
        walk('Write `long sum_rows(int g[3][4])` (rows outer) and `long sum_cols(int g[3][4])` (columns outer)', 'Both give the same answer; on large grids row order is much faster.', '', 'long sum_rows(int g[3][4]) {\n    long s = 0;\n    for (int r = 0; r < 3; r++)\n        for (int c = 0; c < 4; c++) s += g[r][c];\n    return s;\n}\n\nlong sum_cols(int g[3][4]) {\n    long s = 0;\n    for (int c = 0; c < 4; c++)\n        for (int r = 0; r < 3; r++) s += g[r][c];\n    return s;\n}', '',
             [pattern('both', r'long\s+sum_rows[\s\S]*long\s+sum_cols', 'Write both.')]),
        walk('Call both on a 3×4 grid of 1..12', '', '', MAIN('int g[3][4] = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};\nprintf("row-major sum %ld, column-major sum %ld\\n", sum_rows(g), sum_cols(g));'), '',
             [out('order', 'row-major sum 78, column-major sum 78')]),
    ], start=head('stdio.h')),
    assignment('Flat index', '''
        For a 3×4 grid stored in a flat `int g[12]` (values 1..12), write `int at(const int *g, int r, int c)` returning `g[r * 4 + c]` and print `at(g, 2, 3)`.
    ''', ['Prints `12`'],
        prog('int at(const int *g, int r, int c) {\n    return g[r * 4 + c];\n}\n\n' + MAIN('int g[12];\nfor (int i = 0; i < 12; i++) g[i] = i + 1;\nprintf("%d\\n", at(g, 2, 3));')), ['c.memory-hierarchy'],
        [out('Prints `12`', '12')], ['row * width + col.']),
], [('Why does loop order matter for 2D arrays?', 'Iterating in storage order uses each cache line fully.')])
