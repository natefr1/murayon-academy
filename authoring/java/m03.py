# Java Module 3: methods.
MOD[0] = 'java-m03'

CONCEPTS.update({
    'java.methods': 'static methods, parameters and returns',
    'java.overload': 'overloading and pass-by-value',
    'java.recursion': 'recursion',
})

lesson(1, 'Methods', 15, ['java.methods'], [
    teach('Named, reusable code', '''
        ```java
        static int fuelFor(int laps, int perLap) {
            return laps * perLap;
        }
        ```

        `static` means it belongs to the class (no object needed). The return type comes first; `void` returns nothing. Methods can be called before or after their definition in the class.
    '''),
    jread('Calling methods', [
        line('System.out.println(kmh(100) + " " + isFast(57));', '', ('What prints?', ['`160.9 true`', '`100 true`'], 0, '')),
    ], output='160.9 true', pre=[line('static double kmh(double mph) { return Math.round(mph * 1.609 * 10) / 10.0; }', ''), line('static boolean isFast(int secs) { return secs < 58; }', '')]),
    teach('Small and named', '''
        One method, one job, named for it. `main` should read like a summary: `int fuel = fuelFor(laps, 3); if (needsPit(fuel)) ...`.
    '''),
    jread('void', [
        line('banner("Qualifying");', ''),
    ], output='== Qualifying ==', pre=[line('static void banner(String title) { System.out.println("== " + title + " =="); }', '')]),
    quiz(
        ('What does `static` mean on a method?', ['It belongs to the class; no object needed', 'It never changes'], 0, ''),
        ('Return type of a method that returns nothing?', ['`void`', '`null`'], 0, ''),
    ),
    typealong('Fuel methods', '''
        ```
        Fuel: 30 L
        Pit needed: true
        ```
    ''', ['java.methods', 'java.main'], [
        walk('Write `static int fuelFor(int laps, int perLap)`', '', '', M('static int fuelFor(int laps, int perLap) {\n    return laps * perLap;\n}'), '',
             [pattern('fuel', r'static\s+int\s+fuelFor\s*\(\s*int\s+laps\s*,\s*int\s+perLap\s*\)', 'Match the signature.')]),
        walk('Write `static boolean needsPit(int fuel, int tank)`', '', '', M('static boolean needsPit(int fuel, int tank) {\n    return fuel > tank;\n}'), '',
             [pattern('pit', r'static\s+boolean\s+needsPit', 'Write needsPit.')]),
        walk('In main, compute for 10 laps at 3 L with a 25 L tank', '', '', JMAIN('int fuel = fuelFor(10, 3);\nSystem.out.println("Fuel: " + fuel + " L");\nSystem.out.println("Pit needed: " + needsPit(fuel, 25));'), '',
             [out('fuel', 'Fuel: 30 L\nPit needed: true')]),
    ], start=jstart()),
    assignment('Area', '''
        Write `static double area(double w, double h)` and print `area(2.5, 4)`.
    ''', ['Prints `10.0`'],
        jprog('static double area(double w, double h) {\n    return w * h;\n}', 'System.out.println(area(2.5, 4));'), ['java.methods'],
        [out('Prints `10.0`', '10.0')], ['Doubles print with `.0`.']),
], [('What does a method signature contain?', 'Modifiers, return type, name and typed parameters.')])

lesson(2, 'Overloading and pass-by-value', 12, ['java.overload'], [
    teach('Same name, different parameters', '''
        ```java
        static String fmt(int secs) { return secs + "s"; }
        static String fmt(double secs) { return String.format("%.2fs", secs); }
        ```

        Java is **always pass-by-value**: a method gets a copy of each argument. For objects, the copy is of the **reference**, so the method can change the object's contents but not make the caller's variable point elsewhere.
    '''),
    jread('Overloads', [
        line('System.out.println(fmt(58) + " " + fmt(58.4));', '', ('What prints?', ['`58s 58.40s`', '`58s 58.4s`'], 0, '')),
    ], output='58s 58.40s', pre=[line('static String fmt(int s) { return s + "s"; }', ''), line('static String fmt(double s) { return String.format("%.2fs", s); }', '')]),
    teach('Copies of references', '''
        ```java
        static void bump(int x) { x++; }            // caller unchanged
        static void bump(int[] a) { a[0]++; }       // caller's array changed
        ```
    '''),
    jread('What changes', [
        line('int n = 1;', ''),
        line('int[] arr = {1};', ''),
        line('bump(n); bumpArr(arr);', ''),
        line('System.out.println(n + " " + arr[0]);', '', ('What prints?', ['`1 2`', '`2 2`'], 0, '')),
    ], output='1 2', pre=[line('static void bump(int x) { x++; }', ''), line('static void bumpArr(int[] a) { a[0]++; }', '')]),
    quiz(
        ('Java passes arguments...', ['always by value', 'by reference for objects'], 0, ''),
        ('Can a method change an array\'s elements for the caller?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Tuning', '''
        ```
        58s
        58.40s
        [305, 255]
        ```
    ''', ['java.overload', 'java.methods', 'java.loops'], [
        walk('Write overloads `fmt(int)` and `fmt(double)`', '', '', M('static String fmt(int secs) {\n    return secs + "s";\n}\n\nstatic String fmt(double secs) {\n    return String.format("%.2fs", secs);\n}'), '',
             [pattern('ovl', r'fmt\s*\(\s*int[\s\S]*fmt\s*\(\s*double', 'Write both overloads.')]),
        walk('Write `static void tuneFirst(int[] hp)` adding 50 to `hp[0]`', '', '', M('static void tuneFirst(int[] hp) {\n    hp[0] += 50;\n}'), '',
             [pattern('tune', r'static\s+void\s+tuneFirst\s*\(\s*int\[\]\s+hp\s*\)', 'Take an int[].')]),
        walk('Print both formats, tune `{255, 255}` and print it with `Arrays.toString`', '', '',
             JMAIN('System.out.println(fmt(58));\nSystem.out.println(fmt(58.4));\nint[] hp = {255, 255};\ntuneFirst(hp);\nSystem.out.println(Arrays.toString(hp));'), '',
             [out('ovl', '58s\n58.40s\n[305, 255]')]),
    ], start=jstart('java.util.Arrays')),
    assignment('Max overloads', '''
        Write `static int max(int a, int b)` and `static int max(int a, int b, int c)` (the second calls the first). Print `max(3, 9)` and `max(4, 11, 7)`.
    ''', ['Prints `9` then `11`'],
        jprog('static int max(int a, int b) {\n    return a > b ? a : b;\n}\n\nstatic int max(int a, int b, int c) {\n    return max(max(a, b), c);\n}', 'System.out.println(max(3, 9));\nSystem.out.println(max(4, 11, 7));'), ['java.overload', 'java.methods'],
        [out('Prints `9` then `11`', '9\n11')], ['Reuse the two-argument version.']),
], [('Can a Java method reassign the caller\'s variable?', 'No: everything is passed by value (references are copied).')])

lesson(3, 'Recursion', 12, ['java.recursion'], [
    teach('Methods calling themselves', '''
        ```java
        static long factorial(int n) {
            if (n <= 1) return 1;            // base case
            return n * factorial(n - 1);
        }
        ```

        Without a base case you get `StackOverflowError`. Great for trees and divide-and-conquer; loops are better for simple counting.
    '''),
    jread('Factorial', [
        line('System.out.println(factorial(10));', '', ('What prints?', ['`3628800`', '`10`'], 0, '')),
    ], output='3628800', pre=[line('static long factorial(int n) { return n <= 1 ? 1 : n * factorial(n - 1); }', '')]),
    teach('Thinking recursively', '''
        Trust the smaller call: "the sum of digits of 2026 is 6 plus the sum of digits of 202". Write the base case, then one step.
    '''),
    jread('Digit sum', [
        line('System.out.println(digitSum(2026));', '', ('What prints?', ['`10`', '`2026`'], 0, '')),
    ], output='10', pre=[line('static int digitSum(int n) { return n < 10 ? n : n % 10 + digitSum(n / 10); }', '')]),
    quiz(
        ('Missing base case causes...', ['StackOverflowError', 'a compile error'], 0, ''),
        ('Every recursive method needs...', ['a base case and a smaller call', 'a loop'], 0, ''),
    ),
    typealong('Power and countdown', '''
        ```
        1024
        3 2 1 launch
        ```
    ''', ['java.recursion', 'java.methods'], [
        walk('Write `static long power(int base, int exp)` recursively', '', '', M('static long power(int base, int exp) {\n    if (exp == 0) return 1;\n    return base * power(base, exp - 1);\n}'), '',
             [pattern('power', r'power\s*\(\s*base\s*,\s*exp\s*-\s*1\s*\)', 'Recurse with exp - 1.')]),
        walk('Write `static void countdown(int n)` printing `n ` and `launch` at 0', '', '', M('static void countdown(int n) {\n    if (n == 0) {\n        System.out.println("launch");\n        return;\n    }\n    System.out.print(n + " ");\n    countdown(n - 1);\n}'), '',
             [pattern('cd', r'countdown\s*\(\s*n\s*-\s*1\s*\)', 'Recurse with n - 1.')]),
        walk('Print `power(2, 10)` and call `countdown(3)`', '', '', JMAIN('System.out.println(power(2, 10));\ncountdown(3);'), '',
             [out('rec', '1024\n3 2 1 launch')]),
    ], start=jstart()),
    assignment('Fibonacci', '''
        Write recursive `static int fib(int n)` (fib(0)=0, fib(1)=1) and print `fib(15)`.
    ''', ['Prints `610`', 'Is recursive'],
        jprog('static int fib(int n) {\n    if (n < 2) return n;\n    return fib(n - 1) + fib(n - 2);\n}', 'System.out.println(fib(15));'), ['java.recursion'],
        [out('Prints `610`', '610'), pattern('Is recursive', r'fib\s*\(\s*n\s*-\s*1\s*\)', 'Call fib inside fib.')], ['Base case n < 2.']),
], [('What error does infinite recursion cause in Java?', 'StackOverflowError.')])
