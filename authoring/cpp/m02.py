# C++ Module 2: fundamentals.
MOD[0] = 'cpp-m02'

CONCEPTS.update({
    'cpp.types': 'variables and built-in types',
    'cpp.arith': 'arithmetic, integer division and casts',
    'cpp.if': 'if, else and switch',
    'cpp.loops': 'for and while loops',
})

lesson(1, 'Variables and types', 15, ['cpp.types'], [
    teach('Every variable has a fixed type', '''
        C++ is statically typed. Common types:

        | type | holds | example |
        |---|---|---|
        | `int` | whole numbers | `int laps = 12;` |
        | `double` | decimals | `double secs = 58.4;` |
        | `bool` | true/false | `bool racing = true;` |
        | `char` | one character | `char grade = 'A';` |
        | `std::string` | text | `std::string name = "Ava";` |

        `const` makes a value unchangeable: `const int MAX_RPM = 9000;`. Prefer `{}` initialisation, which refuses lossy conversions: `int x{58.4};` is an error.
    '''),
    cread('Typed variables', [
        line('const int maxRpm = 9000;', ''),
        line('double secs = 58.4;', ''),
        line('bool racing = true;', ''),
        line('std::cout << maxRpm << " " << secs << " " << racing << "\\n";', '`bool` prints as 1 or 0.', ('What prints?', ['`9000 58.4 1`', '`9000 58.4 true`'], 0, '')),
    ], output='9000 58.4 1'),
    teach('auto and sizes', '''
        `auto` lets the compiler infer: `auto hp = 255;` is an `int`. Each type has a size in bytes: `sizeof(int)` is usually 4, `sizeof(double)` 8. An `int` overflows past about 2.1 billion; use `long long` (8 bytes) for bigger numbers like money in cents.
    '''),
    cread('sizeof and auto', [
        line('auto hp = 255;', 'Inferred as int.'),
        line('long long cents = 5000000000LL;', '`LL` marks a long long literal.'),
        line('std::cout << sizeof(hp) << " " << sizeof(cents) << "\\n";', '', ('What prints (on typical machines)?', ['`4 8`', '`8 8`'], 0, '')),
    ], output='4 8'),
    quiz(
        ('Type for 58.4?', ['`double`', '`int`'], 0, ''),
        ('What does `const` do?', ['Prevents changes', 'Makes it faster'], 0, ''),
        ('Why prefer `{}` initialisation?', ['It rejects lossy conversions', 'It is shorter'], 0, ''),
    ),
    typealong('Car stats', '''
        ```
        RX-7 | 255 hp | 1260.5 kg | turbo: 1
        ```
    ''', ['cpp.types', 'cpp.main'], [
        walk('In `main` declare `std::string model{"RX-7"}`, `const int hp{255}`, `double kg{1260.5}`, `bool turbo{true}` and print them separated by ` | `', '', '',
             MAIN('std::string model{"RX-7"};\nconst int hp{255};\ndouble kg{1260.5};\nbool turbo{true};\nstd::cout << model << " | " << hp << " hp | " << kg << " kg | turbo: " << turbo << "\\n";'), '',
             [out('stats', 'RX-7 | 255 hp | 1260.5 kg | turbo: 1')]),
    ], start=head('iostream', 'string')),
    assignment('Driver stats', '''
        Declare `std::string name{"Ava"}`, `int wins{3}`, `double best{57.9}` and print `Ava: 3 wins, best 57.9`.
    ''', ['Prints `Ava: 3 wins, best 57.9`'],
        prog(MAIN('std::string name{"Ava"};\nint wins{3};\ndouble best{57.9};\nstd::cout << name << ": " << wins << " wins, best " << best << "\\n";'), ('iostream', 'string')), ['cpp.types'],
        [out('Prints `Ava: 3 wins, best 57.9`', 'Ava: 3 wins, best 57.9')], ['Include `<string>`.']),
], [('Name five built-in C++ types.', 'int, double, bool, char, std::string (plus long long, float...).')])

lesson(2, 'Arithmetic and casts', 15, ['cpp.arith'], [
    teach('Integer division truncates', '''
        `+ - * /` and `%` (remainder). The trap: **int / int is int**:

        ```cpp
        7 / 2      // 3, not 3.5
        7 % 2      // 1
        7.0 / 2    // 3.5
        ```

        Convert explicitly with `static_cast<double>(x)`. Shortcuts: `x += 5;`, `++laps;`.
    '''),
    cread('Division', [
        line('int total = 175, laps = 3;', ''),
        line('std::cout << total / laps << "\\n";', 'Integer division.'),
        line('std::cout << static_cast<double>(total) / laps << "\\n";', '', ('What does the second line show?', ['`58.3333`', '`58`'], 0, '`std::cout` shows 6 significant digits by default.')),
    ], output='58\n58.3333'),
    teach('Fixed decimals', '''
        For money and lap times, format with `<iomanip>`:

        ```cpp
        std::cout << std::fixed << std::setprecision(2) << 58.333;   // 58.33
        ```

        `std::fixed` stays on for later numbers too.
    '''),
    cread('setprecision', [
        line('double avg = 175.0 / 3;', ''),
        line('std::cout << std::fixed << std::setprecision(2) << avg << "\\n";', '', ('What prints?', ['`58.33`', '`58.3333`'], 0, '')),
    ], output='58.33', inc=('iostream', 'iomanip')),
    quiz(
        ('`9 / 4` in C++?', ['`2`', '`2.25`'], 0, ''),
        ('How do you convert an int to double explicitly?', ['`static_cast<double>(x)`', '`double(x)!`'], 0, ''),
    ),
    typealong('Average lap', '''
        Input `3 58 61 57`, output:

        ```
        Average: 58.67s
        ```
    ''', ['cpp.arith', 'cpp.cin', 'cpp.types'], [
        walk('Read `n` and three lap times, sum them, and print the average with 2 decimals', '', '',
             MAIN('int n, a, b, c;\nstd::cin >> n >> a >> b >> c;\nint total = a + b + c;\ndouble avg = static_cast<double>(total) / n;\nstd::cout << "Average: " << std::fixed << std::setprecision(2) << avg << "s\\n";'), '',
             [out('avg', 'Average: 58.67s', stdin='3 58 61 57\n')]),
    ], start=head('iostream', 'iomanip')),
    assignment('Split the bill', '''
        Read a total in dollars (int) and a number of people (int). Print each share with 2 decimals, like `Each pays: 33.33` for input `100 3`.
    ''', ['Prints `Each pays: 33.33` for `100 3`'],
        prog(MAIN('int total, people;\nstd::cin >> total >> people;\nstd::cout << "Each pays: " << std::fixed << std::setprecision(2) << static_cast<double>(total) / people << "\\n";'), ('iostream', 'iomanip')), ['cpp.arith', 'cpp.cin'],
        [out('Prints `Each pays: 33.33` for `100 3`', 'Each pays: 33.33', stdin='100 3\n')], ['Cast before dividing.']),
], [('Why is 7 / 2 equal to 3 in C++?', 'Both are ints, so the result is truncated to an int.')])

lesson(3, 'Decisions', 15, ['cpp.if'], [
    teach('if / else if / else', '''
        ```cpp
        if (rpm >= 7000) {
            std::cout << "Shift!\\n";
        } else if (rpm < 2000) {
            std::cout << "Downshift\\n";
        } else {
            std::cout << "Hold\\n";
        }
        ```

        Comparisons: `== != < > <= >=`. Combine with `&&` (and), `||` (or), `!` (not). Note `==` compares; `=` assigns.
    '''),
    cread('Shift light', [
        line('int rpm = 7200;', ''),
        line('if (rpm >= 7000) std::cout << "Shift!\\n";', 'One statement can skip the braces (but braces are safer).'),
        line('else std::cout << "Hold\\n";', '', ('What prints?', ['`Shift!`', '`Hold`'], 0, '')),
    ], output='Shift!'),
    teach('switch', '''
        For one integer or char matched against constants:

        ```cpp
        switch (gear) {
            case 1: std::cout << "first"; break;
            case 2: std::cout << "second"; break;
            default: std::cout << "other";
        }
        ```

        Without `break`, execution **falls through** into the next case. Forgetting it is a classic bug.
    '''),
    cread('Gear names', [
        line("char flag = 'Y';", ''),
        line('switch (flag) {', ''),
        line("    case 'G': std::cout << \"race\\n\"; break;", ''),
        line("    case 'Y': std::cout << \"slow\\n\"; break;", ''),
        line('    default: std::cout << "stop\\n";', ''),
        line('}', '', ('What prints?', ['`slow`', '`slow` then `stop`'], 0, 'break stops the fall-through.')),
    ], output='slow'),
    quiz(
        ('`if (x = 5)` does what?', ['Assigns 5 (a bug)', 'Compares'], 0, ''),
        ('What happens without `break` in a case?', ['Falls through to the next case', 'Error'], 0, ''),
    ),
    typealong('Tyre advice', '''
        Input `12` (track temp °C), output:

        ```
        Use: medium
        ```
    ''', ['cpp.if', 'cpp.cin'], [
        walk('Read `temp`; print `hard` if ≥ 35, `medium` if ≥ 10, else `soft` (with `Use: ` in front)', '', '',
             MAIN('int temp;\nstd::cin >> temp;\nstd::cout << "Use: ";\nif (temp >= 35) {\n    std::cout << "hard\\n";\n} else if (temp >= 10) {\n    std::cout << "medium\\n";\n} else {\n    std::cout << "soft\\n";\n}'), '',
             [out('tyre', 'Use: medium', stdin='12\n')]),
    ], start=head('iostream')),
    assignment('Speed check', '''
        Read a speed (int). Print `ok` if ≤ 65, `warning` if ≤ 80, otherwise `ticket`. Input `72` prints `warning`.
    ''', ['Prints `warning` for 72'],
        prog(MAIN('int speed;\nstd::cin >> speed;\nif (speed <= 65) {\n    std::cout << "ok\\n";\n} else if (speed <= 80) {\n    std::cout << "warning\\n";\n} else {\n    std::cout << "ticket\\n";\n}')), ['cpp.if', 'cpp.cin'],
        [out('Prints `warning` for 72', 'warning', stdin='72\n')], ['if / else if / else.']),
], [('`=` vs `==`?', '`=` assigns, `==` compares.')])

lesson(4, 'Loops', 15, ['cpp.loops'], [
    teach('for and while', '''
        ```cpp
        for (int lap = 1; lap <= 3; ++lap) {
            std::cout << "Lap " << lap << "\\n";
        }

        int fuel = 10;
        while (fuel > 0) {
            fuel -= 3;
        }
        ```

        `for` has start; condition; step. `break` leaves the loop; `continue` skips to the next round.
    '''),
    cread('Countdown', [
        line('for (int i = 3; i > 0; --i) {', ''),
        line('    std::cout << i << " ";', ''),
        line('}', ''),
        line('std::cout << "GO\\n";', '', ('What prints?', ['`3 2 1 GO`', '`3 2 1 0 GO`'], 0, '')),
    ], output='3 2 1 GO'),
    teach('Accumulating', '''
        A loop plus a running total is the most common pattern:

        ```cpp
        int total = 0;
        for (int i = 0; i < n; ++i) {
            int t;
            std::cin >> t;
            total += t;
        }
        ```
    '''),
    cread('Fuel loop', [
        line('int fuel = 10, laps = 0;', ''),
        line('while (fuel >= 3) {', ''),
        line('    fuel -= 3;', ''),
        line('    ++laps;', ''),
        line('}', ''),
        line('std::cout << laps << " laps, " << fuel << " L left\\n";', '', ('What prints?', ['`3 laps, 1 L left`', '`4 laps, -2 L left`'], 0, '')),
    ], output='3 laps, 1 L left'),
    quiz(
        ('Three parts of a for header?', ['start; condition; step', 'name; type; value'], 0, ''),
        ('What does `continue` do?', ['Skips to the next iteration', 'Ends the loop'], 0, ''),
    ),
    typealong('Best lap', '''
        Input `4 58 61 57 59`, output:

        ```
        Best: 57 (lap 3)
        ```
    ''', ['cpp.loops', 'cpp.cin', 'cpp.if'], [
        walk('Read `n`, then loop reading each time and track the smallest and its lap number; print the result', '', '',
             MAIN('int n;\nstd::cin >> n;\nint best = 0, bestLap = 0;\nfor (int lap = 1; lap <= n; ++lap) {\n    int t;\n    std::cin >> t;\n    if (lap == 1 || t < best) {\n        best = t;\n        bestLap = lap;\n    }\n}\nstd::cout << "Best: " << best << " (lap " << bestLap << ")\\n";'), '',
             [out('best', 'Best: 57 (lap 3)', stdin='4 58 61 57 59\n')]),
    ], start=head('iostream')),
    assignment('Total laps', '''
        Read `n` and then `n` lap times; print `Total: SUM`. Input `3 58 61 57` prints `Total: 176`.
    ''', ['Prints `Total: 176`'],
        prog(MAIN('int n;\nstd::cin >> n;\nint total = 0;\nfor (int i = 0; i < n; ++i) {\n    int t;\n    std::cin >> t;\n    total += t;\n}\nstd::cout << "Total: " << total << "\\n";')), ['cpp.loops', 'cpp.cin'],
        [out('Prints `Total: 176`', 'Total: 176', stdin='3 58 61 57\n')], ['A running total.']),
], [('When use while instead of for?', 'When you don\'t know the number of iterations up front.')])
