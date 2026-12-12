# C Module 2: fundamentals.
MOD[0] = 'c-m02'

CONCEPTS.update({
    'c.types': 'types, sizes and casts',
    'c.control': 'if, switch and loops',
    'c.functions': 'functions and prototypes',
})

lesson(1, 'Types', 15, ['c.types'], [
    teach('Sizes matter', '''
        | type | typical size | holds |
        |---|---|---|
        | `char` | 1 byte | a character / small int |
        | `int` | 4 bytes | whole numbers |
        | `long long` | 8 bytes | big whole numbers |
        | `double` | 8 bytes | decimals |
        | `_Bool` / `bool` | 1 | with `<stdbool.h>` |

        Sizes vary by platform; `<stdint.h>` gives exact ones: `int32_t`, `uint8_t`, `uint64_t`. `const` marks read-only values. Integer division truncates: `7 / 2 == 3`; cast with `(double)x`.
    '''),
    cread('sizeof and casts', [
        line('int total = 176, laps = 3;', ''),
        line('printf("%d %.2f %zu\\n", total / laps, (double)total / laps, sizeof(int32_t));', '`%zu` prints a size_t.', ('What prints?', ['`58 58.67 4`', '`58.67 58.67 4`'], 0, '')),
    ], output='58 58.67 4', inc=('stdint.h', 'stdio.h')),
    teach('Overflow', '''
        Signed overflow is undefined behaviour; unsigned wraps around (`uint8_t` 255 + 1 = 0). Use a wide enough type (`int64_t` for money in cents) and check before adding near limits.
    '''),
    cread('Unsigned wrap', [
        line('uint8_t x = 255;', ''),
        line('x = x + 1;', 'Wraps to 0: defined for unsigned types.'),
        line('printf("%d\\n", x);', '', ('What prints?', ['`0`', '`256`'], 0, '')),
    ], output='0', inc=('stdint.h', 'stdio.h')),
    quiz(
        ('Header for exact-width integers?', ['`<stdint.h>`', '`<stdio.h>`'], 0, ''),
        ('`7 / 2` in C?', ['`3`', '`3.5`'], 0, ''),
    ),
    typealong('Car stats', '''
        ```
        RX-7 | 255 hp | 1260.5 kg | turbo: 1
        ```
    ''', ['c.types', 'c.main'], [
        walk('Declare a `const char *model`, `int hp`, `double kg`, `bool turbo` and print them', '`const char *` points to text; `bool` needs <stdbool.h>.', '', MAIN('const char *model = "RX-7";\nint hp = 255;\ndouble kg = 1260.5;\nbool turbo = true;\nprintf("%s | %d hp | %.1f kg | turbo: %d\\n", model, hp, kg, turbo);'), '',
             [out('stats', 'RX-7 | 255 hp | 1260.5 kg | turbo: 1')]),
    ], start=head('stdbool.h', 'stdio.h')),
    assignment('Money in cents', '''
        Store `int64_t cents = 123456;` and print it as dollars: `$1234.56` (use `/ 100` and `% 100` with `%02lld`).
    ''', ['Prints `$1234.56`'],
        prog(MAIN('int64_t cents = 123456;\nprintf("$%lld.%02lld\\n", (long long)(cents / 100), (long long)(cents % 100));'), ('stdint.h', 'stdio.h')), ['c.types'],
        [out('Prints `$1234.56`', '$1234.56')], ['Cast to long long for %lld.']),
], [('Why use int64_t for money in cents?', 'Exact integers that won\'t overflow at large amounts.')])

lesson(2, 'Control flow', 15, ['c.control'], [
    teach('if, switch, loops', '''
        ```c
        if (rpm >= 7000) { ... } else if (rpm < 2000) { ... } else { ... }

        switch (gear) {
            case 1: printf("first\\n"); break;
            default: printf("other\\n");
        }

        for (int lap = 1; lap <= 3; lap++) { ... }
        while (fuel > 0) { fuel -= 3; }
        ```

        In C, any non-zero value is true. Forgetting `break` in a switch falls through to the next case.
    '''),
    cread('Fuel loop', [
        line('int fuel = 10, laps = 0;', ''),
        line('while (fuel >= 3) { fuel -= 3; laps++; }', ''),
        line('printf("%d laps, %d L left\\n", laps, fuel);', '', ('What prints?', ['`3 laps, 1 L left`', '`4 laps, -2 L left`'], 0, '')),
    ], output='3 laps, 1 L left'),
    teach('Truthiness traps', '''
        `if (x = 5)` assigns (always true). Compile with `-Wall` to get a warning; some write `if (5 == x)` to make the typo a compile error.
    '''),
    cread('switch', [
        line("char flag = 'Y';", ''),
        line("switch (flag) { case 'G': printf(\"race\\n\"); break; case 'Y': printf(\"slow\\n\"); break; default: printf(\"stop\\n\"); }", '', ('What prints?', ['`slow`', '`slow` and `stop`'], 0, '')),
    ], output='slow'),
    quiz(
        ('What counts as true in C?', ['Any non-zero value', 'Only 1'], 0, ''),
        ('Missing `break` in a case causes...', ['fall-through', 'a compile error'], 0, ''),
    ),
    typealong('Best lap', '''
        Input `4 58 61 57 59`, output:

        ```
        Best: 57 (lap 3)
        ```
    ''', ['c.control', 'c.scanf'], [
        walk('Read n, loop reading times, track the smallest and its lap', '', '', MAIN('int n;\nif (scanf("%d", &n) != 1) return 1;\nint best = 0, best_lap = 0;\nfor (int lap = 1; lap <= n; lap++) {\n    int t;\n    if (scanf("%d", &t) != 1) return 1;\n    if (lap == 1 || t < best) {\n        best = t;\n        best_lap = lap;\n    }\n}\nprintf("Best: %d (lap %d)\\n", best, best_lap);'), '',
             [out('best', 'Best: 57 (lap 3)', stdin='4 58 61 57 59\n')]),
    ], start=head('stdio.h')),
    assignment('Speed check', '''
        Read a speed and print `ok` (≤ 65), `warning` (≤ 80) or `ticket`. Input `72` prints `warning`.
    ''', ['Prints `warning` for 72'],
        prog(MAIN('int speed;\nif (scanf("%d", &speed) != 1) return 1;\nif (speed <= 65) {\n    printf("ok\\n");\n} else if (speed <= 80) {\n    printf("warning\\n");\n} else {\n    printf("ticket\\n");\n}')), ['c.control', 'c.scanf'],
        [out('Prints `warning` for 72', 'warning', stdin='72\n')], ['if / else if / else.']),
], [('What does `if (x = 5)` do?', 'Assigns 5 and is always true: a classic bug.')])

lesson(3, 'Functions', 15, ['c.functions'], [
    teach('Prototypes and definitions', '''
        ```c
        int fuel_for(int laps, int per_lap);      // prototype (declaration)

        int main(void) { printf("%d\\n", fuel_for(10, 3)); }

        int fuel_for(int laps, int per_lap) {     // definition
            return laps * per_lap;
        }
        ```

        C passes arguments **by value** (copies). To let a function change a caller's variable, pass a pointer (Module 4). `static` on a file-level function makes it private to that file.
    '''),
    cread('Prototype first', [
        line('printf("%d\\n", boost(255));', '', ('What prints?', ['`305`', 'An error'], 0, '')),
    ], output='305', pre=[line('int boost(int hp);', 'Prototype.')], post=[line('int boost(int hp) { return hp + 50; }', 'Definition after main.')]),
    teach('Headers', '''
        Prototypes go in a header (`engine.h`) with an include guard:

        ```c
        #ifndef ENGINE_H
        #define ENGINE_H
        int boost(int hp);
        #endif
        ```
    '''),
    cread('Pass by value', [
        line('int hp = 255;', ''),
        line('try_change(hp);', 'Changes a copy only.'),
        line('printf("%d\\n", hp);', '', ('What prints?', ['`255`', '`999`'], 0, '')),
    ], output='255', pre=[line('void try_change(int x) { x = 999; }', '')]),
    quiz(
        ('C passes arguments...', ['by value', 'by reference'], 0, ''),
        ('What does an include guard prevent?', ['Including a header twice', 'Linking errors'], 0, ''),
    ),
    typealong('Fuel functions', '''
        ```
        Fuel: 30 L
        Pit needed: 1
        ```
    ''', ['c.functions', 'c.types'], [
        walk('Write prototypes `int fuel_for(int laps, int per_lap);` and `bool needs_pit(int fuel, int tank);`', '', '', 'int fuel_for(int laps, int per_lap);\nbool needs_pit(int fuel, int tank);', '',
             [pattern('proto', r'int\s+fuel_for\s*\([^)]*\)\s*;', 'Write the prototypes.')]),
        walk('Write `main` using them', 'It compiles but does not link yet.', '', MAIN('int fuel = fuel_for(10, 3);\nprintf("Fuel: %d L\\n", fuel);\nprintf("Pit needed: %d\\n", needs_pit(fuel, 25));'), '',
             [pattern('main', r'needs_pit\s*\(\s*fuel', 'Call needs_pit.')]),
        walk('Define both functions after main', '', '', 'int fuel_for(int laps, int per_lap) {\n    return laps * per_lap;\n}\n\nbool needs_pit(int fuel, int tank) {\n    return fuel > tank;\n}', '',
             [out('fuel', 'Fuel: 30 L\nPit needed: 1')]),
    ], start=head('stdbool.h', 'stdio.h')),
    assignment('Area', '''
        Write `double area(double w, double h)` above main and print `area(2.5, 4)` with `%.1f`.
    ''', ['Prints `10.0`'],
        prog('double area(double w, double h) {\n    return w * h;\n}\n\n' + MAIN('printf("%.1f\\n", area(2.5, 4));')), ['c.functions'],
        [out('Prints `10.0`', '10.0')], ['Define before use.']),
], [('How do you let a C function change the caller\'s variable?', 'Pass a pointer to it.')])
