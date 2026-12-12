# C++ Module 1: compilation.
MOD[0] = 'cpp-m01'

CONCEPTS.update({
    'cpp.main': 'main, #include and std::cout',
    'cpp.compile': 'compiling and linking',
    'cpp.cin': 'reading input with std::cin',
    'cpp.headers': 'headers, declarations and definitions',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Your first program', 15, ['cpp.main'], [
    teach('From text to machine code', '''
        C++ is **compiled**: a compiler turns your source file into a native executable the CPU runs directly. That's why it powers game engines, trading systems and car ECUs.

        Every program has a `main` function, where execution starts:

        ```cpp
        #include <iostream>

        int main() {
            std::cout << "Hello, MURAYON\\n";
        }
        ```

        `#include <iostream>` brings in input/output. `std::cout <<` sends text to the screen. `\\n` ends the line. Statements end with `;`.
    '''),
    cread('Hello', [
        line('std::cout << "Hello, MURAYON\\n";', '`<<` pushes the text into the output stream.'),
    ], output='Hello, MURAYON'),
    teach('Chaining output', '''
        `<<` can be chained to print several things, including numbers:

        ```cpp
        std::cout << "RX-7: " << 255 << " hp\\n";
        ```

        `main` returning without a `return` statement means success (exit code 0).
    '''),
    cread('Chained output', [
        line('std::cout << "Laps: " << 12 << "\\n";', ''),
        line('std::cout << 3 + 4 << "\\n";', 'Expressions are computed first.', ('What does the second line show?', ['`7`', '`3 + 4`'], 0, '')),
    ], output='Laps: 12\n7'),
    quiz(
        ('Where does a C++ program start?', ['`main`', 'The first line'], 0, ''),
        ('What does `#include <iostream>` give you?', ['Input/output like std::cout', 'A compiler'], 0, ''),
        ('What ends a statement?', ['`;`', 'A new line'], 0, ''),
    ),
    typealong('Garage sign', '''
        ```
        MURAYON Garage
        Bays: 4
        ```
    ''', ['cpp.main'], [
        walk('Write `main` printing `MURAYON Garage` and `Bays: ` followed by the number 4', '', '',
             MAIN('std::cout << "MURAYON Garage\\n";\nstd::cout << "Bays: " << 4 << "\\n";'), '',
             [out('sign', 'MURAYON Garage\nBays: 4')]),
    ], start=head('iostream')),
    assignment('Car card', '''
        Write a full program (with `#include <iostream>` and `main`) that prints:

        ```
        Model: RX-7
        Power: 255 hp
        ```

        Print the 255 as a number, not inside the text.
    ''', ['Prints both lines exactly', 'Prints 255 as a number'],
        prog(MAIN('std::cout << "Model: RX-7\\n";\nstd::cout << "Power: " << 255 << " hp\\n";')), ['cpp.main'],
        [out('Prints both lines exactly', 'Model: RX-7\nPower: 255 hp'), pattern('Prints 255 as a number', r'<<\s*255\s*<<', 'Chain `<< 255 <<`.')],
        ['`std::cout << "Power: " << 255 << " hp\\n";`']),
], [('Where does execution begin in C++?', 'In `int main()`.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Compiling and linking', 15, ['cpp.compile'], [
    teach('Three stages', '''
        Building a C++ program has stages:

        1. **Preprocess**: `#include` pastes headers in.
        2. **Compile**: each `.cpp` becomes an object file (`.o`) of machine code.
        3. **Link**: object files and libraries are joined into one executable.

        ```text
        g++ -std=c++20 -Wall -Wextra main.cpp -o garage
        ./garage
        ```

        `-Wall -Wextra` turn on warnings. Treat every warning as a bug.
    '''),
    read('Commands', [
        line('g++ -std=c++20 -Wall -Wextra -c engine.cpp', '`-c` compiles only, producing engine.o.'),
        line('g++ -std=c++20 -Wall -Wextra -c main.cpp', ''),
        line('g++ main.o engine.o -o app', 'Link step: join the object files.'),
        line('./app', 'Run it (app.exe on Windows).'),
    ], intro='Terminal commands: read along.'),
    teach('Compile errors vs link errors', '''
        - **Compile error**: bad syntax or types in one file (`expected ';'`). The compiler names the line.
        - **Link error**: something declared but never defined (`undefined reference to 'boost()'`). Every file compiled; joining them failed.

        Knowing which stage failed tells you where to look.
    '''),
    cread('Warnings help', [
        line('int laps = 12;', ''),
        line('int unused = 0;', 'With -Wall the compiler warns: unused variable. It still builds.'),
        line('std::cout << laps << "\\n";', '', ('What prints?', ['`12`', 'Nothing: it fails to build'], 0, 'Warnings don\'t stop the build; errors do.')),
    ], output='12'),
    quiz(
        ('Which stage joins object files?', ['Linking', 'Preprocessing'], 0, ''),
        ('"undefined reference" is a...', ['link error', 'syntax error'], 0, ''),
        ('What does `-Wall` do?', ['Turns on warnings', 'Builds faster'], 0, ''),
    ),
    typealong('Lap counter', '''
        ```
        Lap 1
        Lap 2
        Lap 3
        Done
        ```
    ''', ['cpp.main', 'cpp.compile'], [
        walk('Write `main` that prints `Lap 1` to `Lap 3` (three statements) then `Done`', 'Each statement is compiled to machine instructions.', '',
             MAIN('std::cout << "Lap " << 1 << "\\n";\nstd::cout << "Lap " << 2 << "\\n";\nstd::cout << "Lap " << 3 << "\\n";\nstd::cout << "Done\\n";'), '',
             [out('laps', 'Lap 1\nLap 2\nLap 3\nDone')]),
    ], start=head('iostream')),
    assignment('Build info', '''
        Write a program printing `Built with C++` and then `Standard: ` followed by the number `20`.
    ''', ['Prints `Built with C++` then `Standard: 20`'],
        prog(MAIN('std::cout << "Built with C++\\n";\nstd::cout << "Standard: " << 20 << "\\n";')), ['cpp.main'],
        [out('Prints `Built with C++` then `Standard: 20`', 'Built with C++\nStandard: 20')], ['Two cout statements.']),
], [('Compile error vs link error?', 'Compile: a problem inside one file. Link: something declared but never defined.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Reading input', 12, ['cpp.cin'], [
    teach('std::cin', '''
        `std::cin >>` reads from the keyboard into a variable:

        ```cpp
        int laps;
        std::cin >> laps;
        ```

        `>>` skips spaces and reads one word or number. To read a whole line (with spaces) use `std::getline(std::cin, text)` with `#include <string>`.
    '''),
    cread('Reading a number', [
        line('int laps;', 'A variable to hold a whole number.'),
        line('std::cin >> laps;', 'Reads one number from input.'),
        line('std::cout << laps * 2 << " laps total\\n";', '', ('If the input is 6, what prints?', ['`12 laps total`', '`6 laps total`'], 0, '')),
    ], output='12 laps total', stdin='6\n'),
    teach('Several values', '''
        One `>>` chain reads several values in order:

        ```cpp
        std::string name;
        int secs;
        std::cin >> name >> secs;
        ```
    '''),
    cread('Two values', [
        line('std::string name;', '`std::string` holds text.'),
        line('int secs;', ''),
        line('std::cin >> name >> secs;', ''),
        line('std::cout << name << ": " << secs << "s\\n";', '', ('Input `Ava 58`: what prints?', ['`Ava: 58s`', '`Ava 58`'], 0, '')),
    ], output='Ava: 58s', inc=('iostream', 'string'), stdin='Ava 58\n'),
    quiz(
        ('Which reads input?', ['`std::cin >> x`', '`std::cout >> x`'], 0, ''),
        ('How do you read a line with spaces?', ['`std::getline(std::cin, s)`', '`std::cin >> s`'], 0, ''),
    ),
    typealong('Fuel estimate', '''
        Input `10 3`, output:

        ```
        Fuel needed: 30 L
        ```
    ''', ['cpp.cin', 'cpp.main'], [
        walk('In `main`, read `laps` and `perLap` (ints) and print `Fuel needed: ` + their product + ` L`', '', '',
             MAIN('int laps;\nint perLap;\nstd::cin >> laps >> perLap;\nstd::cout << "Fuel needed: " << laps * perLap << " L\\n";'), '',
             [out('fuel', 'Fuel needed: 30 L', stdin='10 3\n')]),
    ], start=head('iostream')),
    assignment('Greeting', '''
        Read a name and an age (`std::string`, `int`) and print `` Hi NAME, next year you'll be AGE+1 ``. For input `Nathan 19` print `Hi Nathan, next year you'll be 20`.
    ''', ["Prints `Hi Nathan, next year you'll be 20` for input `Nathan 19`"],
        prog(MAIN('std::string name;\nint age;\nstd::cin >> name >> age;\nstd::cout << "Hi " << name << ", next year you\'ll be " << age + 1 << "\\n";'), ('iostream', 'string')), ['cpp.cin', 'cpp.main'],
        [out("Prints `Hi Nathan, next year you'll be 20` for input `Nathan 19`", "Hi Nathan, next year you'll be 20", stdin='Nathan 19\n')],
        ['Include `<string>`.', '`std::cin >> name >> age;`']),
], [('How do you read a number in C++?', '`std::cin >> variable;`')])

# ---------------------------------------------------------------- 4
lesson(4, 'Declarations and headers', 15, ['cpp.headers'], [
    teach('Declare before use', '''
        The compiler reads top to bottom. A function must be **declared** before it's called. A declaration (prototype) gives the signature; the **definition** gives the body:

        ```cpp
        int boost(int hp);          // declaration
        int main() { std::cout << boost(255); }
        int boost(int hp) { return hp + 50; }   // definition
        ```

        In real projects, declarations live in **header files** (`engine.h`) that other files `#include`.
    '''),
    cread('Prototype first', [
        line('std::cout << boost(255) << "\\n";', 'Works because boost was declared above main.', ('What prints?', ['`305`', 'An error'], 0, '')),
    ], output='305', pre=[line('int boost(int hp);', 'Declaration: the signature only.')],
          post=[line('int boost(int hp) { return hp + 50; }', 'Definition: the body, after main.')]),
    teach('Header files', '''
        ```cpp
        // engine.h
        #pragma once
        int boost(int hp);

        // engine.cpp
        #include "engine.h"
        int boost(int hp) { return hp + 50; }

        // main.cpp
        #include "engine.h"
        ```

        `#pragma once` stops a header being pasted twice. Your own headers use quotes; standard ones use `< >`. Forgetting `engine.cpp` when linking gives "undefined reference to boost".
    '''),
    read('A header (reference)', [
        line('#pragma once', 'Include this header at most once per file.'),
        line('#include <string>', ''),
        line('std::string describe(int hp);', 'Declarations only: no bodies.'),
        line('int boost(int hp);', ''),
    ], intro='engine.h: read along.'),
    quiz(
        ('A declaration contains...', ['the signature only', 'the body'], 0, ''),
        ('What does `#pragma once` do?', ['Prevents double inclusion', 'Runs code once'], 0, ''),
        ('Your own headers are included with...', ['quotes "engine.h"', 'angle brackets'], 0, ''),
    ),
    typealong('Declare, use, define', '''
        ```
        Stock: 255 hp
        Tuned: 305 hp
        ```
    ''', ['cpp.headers', 'cpp.main'], [
        walk('Declare `int boost(int hp);`', 'Like a header would.', '', 'int boost(int hp);', '',
             [pattern('decl', r'int\s+boost\s*\(\s*int\s+hp\s*\)\s*;', 'Write the declaration ending in `;`.')]),
        walk('Write `main` printing stock and tuned power using `boost(255)`', '', '',
             MAIN('std::cout << "Stock: " << 255 << " hp\\n";\nstd::cout << "Tuned: " << boost(255) << " hp\\n";'), 'It compiles but won\'t link yet: boost has no body.',
             [pattern('main', r'boost\s*\(\s*255\s*\)', 'Call boost(255).')]),
        walk('Define `boost` below main, returning `hp + 50`', '', '', 'int boost(int hp) {\n    return hp + 50;\n}', 'Now it links and runs.',
             [out('runs', 'Stock: 255 hp\nTuned: 305 hp')]),
    ], start=head('iostream')),
    assignment('Declared helper', '''
        Declare `int doubleIt(int n);` above `main`, call it in `main` to print `doubleIt(21)`, and define it below `main`.
    ''', ['Prints `42`', 'Declares before main and defines after'],
        prog('int doubleIt(int n);\n\n' + MAIN('std::cout << doubleIt(21) << "\\n";') + '\n\nint doubleIt(int n) {\n    return n * 2;\n}'), ['cpp.headers', 'cpp.main'],
        [out('Prints `42`', '42'), pattern('Declares before main and defines after', r'int\s+doubleIt\s*\(\s*int\s+n\s*\)\s*;[\s\S]*int\s+main[\s\S]*int\s+doubleIt\s*\(\s*int\s+n\s*\)\s*\{', 'Declaration above main, definition below.')],
        ['Same pattern as boost.']),
], [('Why do headers exist?', 'To share declarations between .cpp files.')])
