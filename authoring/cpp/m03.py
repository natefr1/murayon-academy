# C++ Module 3: functions.
MOD[0] = 'cpp-m03'

CONCEPTS.update({
    'cpp.functions': 'defining and calling functions',
    'cpp.refs': 'pass by value, by reference and by const reference',
    'cpp.overload': 'overloading and default arguments',
    'cpp.recursion': 'recursion',
})

lesson(1, 'Functions', 15, ['cpp.functions'], [
    teach('Return type, name, parameters', '''
        ```cpp
        double kmh(double mph) {
            return mph * 1.609;
        }
        ```

        Every parameter has a type, and the return type comes first. `void` means "returns nothing". Define (or declare) a function above where it's used.
    '''),
    cread('Calling', [
        line('std::cout << kmh(100) << "\\n";', '', ('What prints?', ['`160.9`', '`100`'], 0, '')),
    ], output='160.9', pre=[line('double kmh(double mph) { return mph * 1.609; }', 'A one-line function.')]),
    teach('Small and named', '''
        A good function does one thing and is named for it: `fuelNeeded`, `isPitLap`, `formatTime`. `main` should read like a summary of the program.
    '''),
    cread('void', [
        line('banner("Qualifying");', ''),
    ], output='== Qualifying ==', pre=[line('#include <string>', ''), line('void banner(const std::string& title) { std::cout << "== " << title << " ==\\n"; }', '`void`: prints, returns nothing.')]),
    quiz(
        ('What does `void` mean as a return type?', ['No value returned', 'Any type'], 0, ''),
        ('Where must a function appear?', ['Declared before its first use', 'Anywhere'], 0, ''),
    ),
    typealong('Fuel functions', '''
        ```
        Fuel: 30 L
        Pit needed: 1
        ```
    ''', ['cpp.functions', 'cpp.main'], [
        walk('Write `int fuelNeeded(int laps, int perLap)` returning the product', '', '', 'int fuelNeeded(int laps, int perLap) {\n    return laps * perLap;\n}', '',
             [pattern('fuel', r'int\s+fuelNeeded\s*\(\s*int\s+laps\s*,\s*int\s+perLap\s*\)', 'Match the signature.')]),
        walk('Write `bool needsPit(int fuel, int tank)` returning `fuel > tank`', '', '', 'bool needsPit(int fuel, int tank) {\n    return fuel > tank;\n}', '',
             [pattern('pit', r'bool\s+needsPit\s*\(', 'Write needsPit.')]),
        walk('In `main`, compute fuel for 10 laps at 3 L and check against a 25 L tank', '', '',
             MAIN('int fuel = fuelNeeded(10, 3);\nstd::cout << "Fuel: " << fuel << " L\\n";\nstd::cout << "Pit needed: " << needsPit(fuel, 25) << "\\n";'), '',
             [out('fuel', 'Fuel: 30 L\nPit needed: 1')]),
    ], start=head('iostream')),
    assignment('Area function', '''
        Write `double area(double w, double h)` and print `area(2.5, 4)`.
    ''', ['Prints `10`'],
        prog('double area(double w, double h) {\n    return w * h;\n}\n\n' + MAIN('std::cout << area(2.5, 4) << "\\n";')), ['cpp.functions'],
        [out('Prints `10`', '10')], ['Define it above main.']),
], [('What are the parts of a function signature?', 'Return type, name, typed parameters.')])

lesson(2, 'References', 15, ['cpp.refs'], [
    teach('Copies vs references', '''
        By default, arguments are **copied**: changing a parameter doesn't affect the caller. A **reference** (`&`) is another name for the caller's variable:

        ```cpp
        void addLap(int& laps) { ++laps; }   // changes the caller's variable
        ```

        For large objects you only read, use **const reference** to avoid a copy: `void show(const std::string& name)`.
    '''),
    cread('Value vs reference', [
        line('int a = 1, b = 1;', ''),
        line('byValue(a);', ''),
        line('byRef(b);', ''),
        line('std::cout << a << " " << b << "\\n";', '', ('What prints?', ['`1 2`', '`2 2`'], 0, 'Only the reference changes the original.')),
    ], output='1 2', pre=[line('void byValue(int x) { ++x; }', 'Changes a copy.'), line('void byRef(int& x) { ++x; }', 'Changes the original.')]),
    teach('Which to use', '''
        - Small types (`int`, `double`) you only read: by value.
        - Big types (`std::string`, `std::vector`) you only read: `const T&`.
        - Anything you need to modify: `T&`.

        This rule alone fixes many C++ performance problems.
    '''),
    cread('const reference', [
        line('std::string driver = "Nathan";', ''),
        line('std::cout << initials(driver) << "\\n";', 'No copy of the string is made.', ('What prints?', ['`N`', '`Nathan`'], 0, '')),
    ], output='N', inc=('iostream', 'string'), pre=[line('char initials(const std::string& s) { return s[0]; }', '`s[0]` is the first character.')]),
    quiz(
        ('`void f(int& x)` can...', ['change the caller\'s variable', 'only read a copy'], 0, ''),
        ('Best way to pass a string you only read?', ['`const std::string&`', '`std::string`'], 0, ''),
    ),
    typealong('Swap and tune', '''
        ```
        57 58
        305
        ```
    ''', ['cpp.refs', 'cpp.functions'], [
        walk('Write `void swapLaps(int& a, int& b)` swapping them', '', '', 'void swapLaps(int& a, int& b) {\n    int t = a;\n    a = b;\n    b = t;\n}', '',
             [pattern('swap', r'void\s+swapLaps\s*\(\s*int\s*&\s*a\s*,\s*int\s*&\s*b\s*\)', 'Take both by reference.')]),
        walk('Write `void tune(int& hp, int gain)` adding gain', '', '', 'void tune(int& hp, int gain) {\n    hp += gain;\n}', '',
             [pattern('tune', r'void\s+tune\s*\(\s*int\s*&\s*hp', 'Take hp by reference.')]),
        walk('In main, swap 58 and 57 and print them; tune 255 by 50 and print', '', '',
             MAIN('int x = 58, y = 57;\nswapLaps(x, y);\nstd::cout << x << " " << y << "\\n";\nint hp = 255;\ntune(hp, 50);\nstd::cout << hp << "\\n";'), '',
             [out('refs', '57 58\n305')]),
    ], start=head('iostream')),
    assignment('Clamp in place', '''
        Write `void clampRpm(int& rpm, int limit)` that sets `rpm` to `limit` if it's higher. In main, clamp 9500 to 9000 and print it.
    ''', ['Prints `9000`', 'Uses a reference parameter'],
        prog('void clampRpm(int& rpm, int limit) {\n    if (rpm > limit) rpm = limit;\n}\n\n' + MAIN('int rpm = 9500;\nclampRpm(rpm, 9000);\nstd::cout << rpm << "\\n";')), ['cpp.refs', 'cpp.functions'],
        [out('Prints `9000`', '9000'), pattern('Uses a reference parameter', r'int\s*&\s*rpm', 'Take rpm by reference.')], ['`int& rpm`.']),
], [('When do you pass by const reference?', 'For big objects you only read.')])

lesson(3, 'Overloading and defaults', 12, ['cpp.overload'], [
    teach('Same name, different parameters', '''
        **Overloads** share a name but differ in parameter types or count; the compiler picks the best match:

        ```cpp
        double area(double r);              // circle
        double area(double w, double h);    // rectangle
        ```

        **Default arguments** fill in missing values: `int fuel(int laps, int perLap = 3);`. Defaults go in the declaration and must be at the end.
    '''),
    cread('Overloads', [
        line('std::cout << describe(255) << " / " << describe(58.4) << "\\n";', '', ('What prints?', ['`int / double`', '`int / int`'], 0, '')),
    ], output='int / double', inc=('iostream', 'string'), pre=[line('std::string describe(int) { return "int"; }', 'Unnamed parameter: only the type matters here.'), line('std::string describe(double) { return "double"; }', '')]),
    teach('Ambiguity', '''
        If two overloads match equally well, the call is an error ("ambiguous"). Keep overload sets obvious; when they'd confuse readers, use different names instead.
    '''),
    cread('Default argument', [
        line('std::cout << fuel(10) << " " << fuel(10, 4) << "\\n";', '', ('What prints?', ['`30 40`', '`10 40`'], 0, '')),
    ], output='30 40', pre=[line('int fuel(int laps, int perLap = 3) { return laps * perLap; }', '')]),
    quiz(
        ('What must overloads differ in?', ['Parameter types or count', 'Return type only'], 0, ''),
        ('Where do default arguments go?', ['At the end of the parameter list', 'Anywhere'], 0, ''),
    ),
    typealong('Formatting overloads', '''
        ```
        58s
        58.40s
        Lap 3: 58s
        ```
    ''', ['cpp.overload', 'cpp.functions', 'cpp.arith'], [
        walk('Write `std::string fmt(int secs)` and `std::string fmt(double secs)` (2 decimals using `std::to_string` trimmed: use an `std::ostringstream` with `setprecision`)', '', '',
             'std::string fmt(int secs) {\n    return std::to_string(secs) + "s";\n}\n\nstd::string fmt(double secs) {\n    std::ostringstream out;\n    out << std::fixed << std::setprecision(2) << secs << "s";\n    return out.str();\n}', '`ostringstream` is a cout that writes into a string.',
             [pattern('overloads', r'std::string\s+fmt\s*\(\s*int[\s\S]*std::string\s+fmt\s*\(\s*double', 'Write both overloads.')]),
        walk('Write `std::string lapLine(int secs, int lap = 1)` returning `Lap N: ` + fmt(secs)', '', '', 'std::string lapLine(int secs, int lap = 1) {\n    return "Lap " + std::to_string(lap) + ": " + fmt(secs);\n}', '',
             [pattern('default', r'int\s+lap\s*=\s*1', 'Default lap to 1.')]),
        walk('Print `fmt(58)`, `fmt(58.4)`, `lapLine(58, 3)`', '', '', MAIN('std::cout << fmt(58) << "\\n";\nstd::cout << fmt(58.4) << "\\n";\nstd::cout << lapLine(58, 3) << "\\n";'), '',
             [out('fmt', '58s\n58.40s\nLap 3: 58s')]),
    ], start=head('iostream', 'string', 'sstream', 'iomanip')),
    assignment('Greet overloads', '''
        Write `std::string greet(const std::string& name)` returning `Hi NAME` and `std::string greet(const std::string& name, int times)` repeating `Hi NAME ` `times` times (trailing space trimmed is not needed: build `Hi Ava Hi Ava`). Print `greet("Ava")` and `greet("Ava", 2)`.
    ''', ['Prints `Hi Ava` then `Hi Ava Hi Ava`'],
        prog('std::string greet(const std::string& name) {\n    return "Hi " + name;\n}\n\nstd::string greet(const std::string& name, int times) {\n    std::string out;\n    for (int i = 0; i < times; ++i) {\n        if (i > 0) out += " ";\n        out += greet(name);\n    }\n    return out;\n}\n\n' + MAIN('std::cout << greet("Ava") << "\\n";\nstd::cout << greet("Ava", 2) << "\\n";'), ('iostream', 'string')),
        ['cpp.overload', 'cpp.functions'], [out('Prints `Hi Ava` then `Hi Ava Hi Ava`', 'Hi Ava\nHi Ava Hi Ava')], ['The second can call the first.']),
], [('What is function overloading?', 'Several functions with one name but different parameter lists.')])

lesson(4, 'Recursion', 12, ['cpp.recursion'], [
    teach('Functions that call themselves', '''
        A recursive function solves a problem using a smaller version of itself, and needs a **base case** to stop:

        ```cpp
        long long factorial(int n) {
            if (n <= 1) return 1;          // base case
            return n * factorial(n - 1);   // smaller problem
        }
        ```

        Each call uses stack memory; too deep (no base case) and you get a **stack overflow** crash.
    '''),
    cread('Factorial', [
        line('std::cout << factorial(10) << "\\n";', '', ('What prints?', ['`3628800`', '`10`'], 0, '')),
    ], output='3628800', pre=[line('long long factorial(int n) { return n <= 1 ? 1 : n * factorial(n - 1); }', '')]),
    teach('When recursion fits', '''
        Natural for trees and nested structures (folders, menus, game scene graphs) and divide-and-conquer (binary search, merge sort). For simple counting, a loop is clearer and avoids deep stacks.
    '''),
    cread('Digit sum', [
        line('std::cout << digitSum(2026) << "\\n";', '', ('What prints?', ['`10`', '`2026`'], 0, '2+0+2+6.')),
    ], output='10', pre=[line('int digitSum(int n) { return n < 10 ? n : n % 10 + digitSum(n / 10); }', '')]),
    quiz(
        ('What stops recursion?', ['A base case', 'A break statement'], 0, ''),
        ('Missing base case causes...', ['stack overflow', 'a compile error'], 0, ''),
    ),
    typealong('Power and countdown', '''
        ```
        1024
        3 2 1 launch
        ```
    ''', ['cpp.recursion', 'cpp.functions'], [
        walk('Write `long long power(int base, int exp)` recursively', '', '', 'long long power(int base, int exp) {\n    if (exp == 0) return 1;\n    return base * power(base, exp - 1);\n}', '',
             [pattern('power', r'power\s*\(\s*base\s*,\s*exp\s*-\s*1\s*\)', 'Recurse with exp - 1.')]),
        walk('Write `void countdown(int n)` printing `n ` and recursing, printing `launch` at 0', '', '', 'void countdown(int n) {\n    if (n == 0) {\n        std::cout << "launch\\n";\n        return;\n    }\n    std::cout << n << " ";\n    countdown(n - 1);\n}', '',
             [pattern('countdown', r'countdown\s*\(\s*n\s*-\s*1\s*\)', 'Recurse with n - 1.')]),
        walk('Print `power(2, 10)` and call `countdown(3)`', '', '', MAIN('std::cout << power(2, 10) << "\\n";\ncountdown(3);'), '',
             [out('rec', '1024\n3 2 1 launch')]),
    ], start=head('iostream')),
    assignment('Fibonacci', '''
        Write recursive `int fib(int n)` (fib(0)=0, fib(1)=1) and print `fib(15)`.
    ''', ['Prints `610`', 'Is recursive'],
        prog('int fib(int n) {\n    if (n < 2) return n;\n    return fib(n - 1) + fib(n - 2);\n}\n\n' + MAIN('std::cout << fib(15) << "\\n";')), ['cpp.recursion', 'cpp.functions'],
        [out('Prints `610`', '610'), pattern('Is recursive', r'fib\s*\(\s*n\s*-\s*1\s*\)', 'Call fib inside fib.')], ['Base case n < 2.']),
], [('What two parts does every recursive function need?', 'A base case and a smaller recursive call.')])
