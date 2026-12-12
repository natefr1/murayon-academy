# C Module 1: C toolchain.
MOD[0] = 'c-m01'

CONCEPTS.update({
    'c.main': 'main, #include and printf',
    'c.compile': 'compiling, linking and warnings',
    'c.scanf': 'reading input with scanf',
})

lesson(1, 'Your first program', 15, ['c.main'], [
    teach('The language under everything', '''
        Operating systems, embedded ECUs, Python's interpreter and most drivers are written in C. It's small, fast and close to the hardware.

        ```c
        #include <stdio.h>

        int main(void) {
            printf("Hello, MURAYON\\n");
            return 0;
        }
        ```

        `printf` prints using a **format string**: `%d` int, `%f` double, `%s` string, `%c` char. `\\n` is a newline.
    '''),
    cread('Hello', [
        line('printf("Hello, MURAYON\\n");', ''),
        line('printf("RX-7: %d hp\\n", 255);', '`%d` is replaced by the next argument.', ('What does the second line show?', ['`RX-7: 255 hp`', '`RX-7: %d hp`'], 0, '')),
    ], output='Hello, MURAYON\nRX-7: 255 hp'),
    teach('Format specifiers', '''
        ```c
        printf("%d laps, %.2f s avg, driver %s\\n", 3, 58.333, "Ava");
        ```

        `%.2f` = 2 decimals, `%5d` = width 5, `%%` = a literal percent sign. The types must match the specifiers; a mismatch is a bug the compiler can warn about with `-Wall`.
    '''),
    cread('Several values', [
        line('printf("%d laps, %.2f s avg, driver %s\\n", 3, 175.0 / 3, "Ava");', '', ('What prints?', ['`3 laps, 58.33 s avg, driver Ava`', '`3 laps, 58.333333 s avg, driver Ava`'], 0, '')),
    ], output='3 laps, 58.33 s avg, driver Ava'),
    quiz(
        ('Which specifier prints an int?', ['`%d`', '`%s`'], 0, ''),
        ('What does `return 0;` in main mean?', ['Success', 'Error'], 0, ''),
    ),
    typealong('Garage sign', '''
        ```
        MURAYON Garage
        Bays: 4
        ```
    ''', ['c.main'], [
        walk('Write `main` printing the sign with `%d` for 4', '', '', MAIN('printf("MURAYON Garage\\n");\nprintf("Bays: %d\\n", 4);'), '',
             [out('sign', 'MURAYON Garage\nBays: 4')]),
    ], start=head('stdio.h')),
    assignment('Car card', '''
        Write a full program printing:

        ```
        Model: RX-7
        Power: 255 hp
        ```

        Use `%s` for the model and `%d` for the power.
    ''', ['Prints both lines exactly', 'Uses format specifiers'],
        prog(MAIN('printf("Model: %s\\n", "RX-7");\nprintf("Power: %d hp\\n", 255);')), ['c.main'],
        [out('Prints both lines exactly', 'Model: RX-7\nPower: 255 hp'), pattern('Uses format specifiers', r'%s[\s\S]*%d', 'Use %s and %d.')], ['Two printf calls.']),
], [('What does printf\'s first argument contain?', 'The format string with specifiers like %d.')])

lesson(2, 'Compiling', 15, ['c.compile'], [
    teach('From source to executable', '''
        ```text
        gcc -std=c17 -Wall -Wextra -g main.c -o garage
        ./garage
        ```

        Stages: **preprocess** (`#include` pastes headers) → **compile** (to machine code, `.o`) → **link** (join objects and libraries like `-lm` for maths). On Windows, use MinGW gcc, clang, or MSVC (`cl main.c`).

        `-Wall -Wextra` enable warnings: treat them as bugs.
    '''),
    read('Multi-file build', [
        line('gcc -c engine.c -o engine.o', 'Compile only.'),
        line('gcc -c main.c -o main.o', ''),
        line('gcc main.o engine.o -o app -lm', 'Link, plus the maths library.'),
    ], intro='Terminal commands: read along.'),
    teach('Undefined behaviour', '''
        C trusts you completely. Reading uninitialised variables, overflowing signed ints or going past an array's end is **undefined behaviour**: no error, just wrong results or crashes, sometimes only on other machines. Warnings and sanitizers (`-fsanitize=address,undefined`) catch many of these.
    '''),
    cread('Always initialise', [
        line('int laps = 0;', 'Without = 0 the value would be garbage.'),
        line('laps += 12;', ''),
        line('printf("%d\\n", laps);', '', ('What prints?', ['`12`', 'Garbage'], 0, '')),
    ], output='12'),
    quiz(
        ('What does `-lm` add?', ['The maths library at link time', 'More warnings'], 0, ''),
        ('Reading an uninitialised variable is...', ['undefined behaviour', 'always 0'], 0, ''),
    ),
    typealong('Lap counter', '''
        ```
        Lap 1
        Lap 2
        Lap 3
        Done
        ```
    ''', ['c.compile', 'c.main'], [
        walk('Print three lap lines with `%d` and then `Done`', '', '', MAIN('printf("Lap %d\\n", 1);\nprintf("Lap %d\\n", 2);\nprintf("Lap %d\\n", 3);\nprintf("Done\\n");'), '',
             [out('laps', 'Lap 1\nLap 2\nLap 3\nDone')]),
    ], start=head('stdio.h')),
    assignment('Square root', '''
        Include `<math.h>` and print `sqrt(2.0)` with 3 decimals: `1.414`.
    ''', ['Prints `1.414`', 'Uses sqrt'],
        prog(MAIN('printf("%.3f\\n", sqrt(2.0));'), ('math.h', 'stdio.h')), ['c.compile', 'c.main'],
        [out('Prints `1.414`', '1.414'), pattern('Uses sqrt', r'sqrt\s*\(', 'Call sqrt.')], ['`%.3f`.']),
], [('Three stages of building a C program?', 'Preprocess, compile, link.')])

lesson(3, 'Reading input', 12, ['c.scanf'], [
    teach('scanf', '''
        ```c
        int laps;
        scanf("%d", &laps);       // & = address of laps
        double secs;
        char name[32];
        scanf("%31s %lf", name, &secs);
        ```

        `scanf` needs the **address** of each variable (`&`), except arrays, which already are addresses. Use a width (`%31s`) so long input can't overflow the buffer. `%lf` reads a double. It returns how many values it read: check it.
    '''),
    cread('Reading numbers', [
        line('int laps, per_lap;', ''),
        line('if (scanf("%d %d", &laps, &per_lap) != 2) return 1;', 'Check that both values were read.'),
        line('printf("Fuel: %d L\\n", laps * per_lap);', '', ('Input `10 3`: what prints?', ['`Fuel: 30 L`', '`Fuel: 103 L`'], 0, '')),
    ], output='Fuel: 30 L', stdin='10 3\n'),
    teach('Strings are char arrays', '''
        `char name[32];` holds up to 31 characters plus the terminating `\\0`. `%s` reads one word. Next modules explain arrays and strings properly.
    '''),
    cread('Name and time', [
        line('char name[32];', ''),
        line('double secs;', ''),
        line('if (scanf("%31s %lf", name, &secs) != 2) return 1;', ''),
        line('printf("%s: %.1fs\\n", name, secs);', '', ('Input `Ava 58.4`: what prints?', ['`Ava: 58.4s`', '`Ava 58.4`'], 0, '')),
    ], output='Ava: 58.4s', stdin='Ava 58.4\n'),
    quiz(
        ('Why `&laps` in scanf?', ['scanf needs the address to write into', 'Style'], 0, ''),
        ('Specifier to read a double?', ['`%lf`', '`%d`'], 0, ''),
    ),
    typealong('Greeting', '''
        Input `Nathan 19`, output:

        ```
        Hi Nathan, next year you'll be 20
        ```
    ''', ['c.scanf', 'c.main'], [
        walk('Read a name (`%31s`) and an age, check scanf\'s result, and print the greeting', '', '', MAIN('char name[32];\nint age;\nif (scanf("%31s %d", name, &age) != 2) return 1;\nprintf("Hi %s, next year you\'ll be %d\\n", name, age + 1);'), '',
             [out('greet', "Hi Nathan, next year you'll be 20", stdin='Nathan 19\n')]),
    ], start=head('stdio.h')),
    assignment('Split the bill', '''
        Read a total (double) and people (int) and print `Each pays: X.XX`. Input `100 3` prints `Each pays: 33.33`.
    ''', ['Prints `Each pays: 33.33`'],
        prog(MAIN('double total;\nint people;\nif (scanf("%lf %d", &total, &people) != 2) return 1;\nprintf("Each pays: %.2f\\n", total / people);')), ['c.scanf'],
        [out('Prints `Each pays: 33.33`', 'Each pays: 33.33', stdin='100 3\n')], ['`%lf` for doubles.']),
], [('What does scanf return?', 'How many values it successfully read.')])
