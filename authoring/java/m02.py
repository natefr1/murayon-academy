# Java Module 2: fundamentals.
MOD[0] = 'java-m02'

CONCEPTS.update({
    'java.types': 'primitive types, String and var',
    'java.if': 'if, else and switch expressions',
    'java.loops': 'for, while and arrays',
})

lesson(1, 'Types and variables', 15, ['java.types'], [
    teach('Primitives and String', '''
        | type | holds | example |
        |---|---|---|
        | `int` | whole numbers | `int laps = 12;` |
        | `long` | big whole numbers | `long cents = 5_000_000_000L;` |
        | `double` | decimals | `double secs = 58.4;` |
        | `boolean` | true/false | `boolean racing = true;` |
        | `char` | one character | `char grade = 'A';` |
        | `String` | text (an object) | `String name = "Ava";` |

        `final` makes a variable unchangeable. `var` lets the compiler infer the type: `var hp = 255;`. Integer division truncates: `7 / 2` is 3.
    '''),
    jread('Typed values', [
        line('final int maxRpm = 9000;', ''),
        line('var secs = 175.0 / 3;', 'var infers double.'),
        line('System.out.println(maxRpm + " " + (7 / 2) + " " + String.format("%.2f", secs));', '`String.format("%.2f", x)` gives 2 decimals.', ('What prints?', ['`9000 3 58.33`', '`9000 3.5 58.33`'], 0, '')),
    ], output='9000 3 58.33'),
    teach('Strings are objects', '''
        Compare strings with `.equals`, **never** `==` (which compares references):

        ```java
        name.equals("Ava")
        name.length(); name.toUpperCase(); name.contains("v");
        ```

        Convert: `Integer.parseInt("255")`, `String.valueOf(255)`.
    '''),
    jread('equals', [
        line('String a = "RX-7";', ''),
        line('String b = new String("RX-7");', 'A separate object with the same text.'),
        line('System.out.println((a == b) + " " + a.equals(b) + " " + (Integer.parseInt("255") + 1));', '', ('What prints?', ['`false true 256`', '`true true 2551`'], 0, '')),
    ], output='false true 256'),
    quiz(
        ('How do you compare two Strings\' text?', ['`a.equals(b)`', '`a == b`'], 0, ''),
        ('`7 / 2` in Java?', ['`3`', '`3.5`'], 0, ''),
    ),
    typealong('Car stats', '''
        ```
        RX-7 | 255 hp | 1260.5 kg | turbo: true
        ```
    ''', ['java.types', 'java.main'], [
        walk('Declare `String model`, `final int hp`, `double kg`, `boolean turbo` and print them', '', '',
             JMAIN('String model = "RX-7";\nfinal int hp = 255;\ndouble kg = 1260.5;\nboolean turbo = true;\nSystem.out.println(model + " | " + hp + " hp | " + kg + " kg | turbo: " + turbo);'), '',
             [out('stats', 'RX-7 | 255 hp | 1260.5 kg | turbo: true')]),
    ], start=jstart()),
    assignment('Average lap', '''
        Given `int total = 176; int laps = 3;`, print the average with 2 decimals using `String.format`: `Average: 58.67`.
    ''', ['Prints `Average: 58.67`'],
        jprog('', 'int total = 176;\nint laps = 3;\nSystem.out.println("Average: " + String.format("%.2f", (double) total / laps));'), ['java.types'],
        [out('Prints `Average: 58.67`', 'Average: 58.67')], ['Cast with `(double)` before dividing.']),
], [('Why use .equals for Strings?', '== compares object references, not text.')])

lesson(2, 'Decisions', 15, ['java.if'], [
    teach('if and switch', '''
        ```java
        if (rpm >= 7000) {
            System.out.println("Shift!");
        } else if (rpm < 2000) {
            System.out.println("Downshift");
        } else {
            System.out.println("Hold");
        }
        ```

        Modern Java has **switch expressions** that return a value, with no fall-through:

        ```java
        String action = switch (flag) {
            case "green" -> "race";
            case "yellow" -> "slow";
            default -> "stop";
        };
        ```
    '''),
    jread('Switch expression', [
        line('String tyre = "medium";', ''),
        line('int grip = switch (tyre) { case "soft" -> 3; case "medium" -> 2; default -> 1; };', ''),
        line('System.out.println(grip);', '', ('What prints?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    teach('Logic operators', '''
        `&&` and, `||` or, `!` not. The ternary `cond ? a : b` picks a value. `&&` and `||` short-circuit: the right side runs only if needed.
    '''),
    jread('Ternary', [
        line('int temp = 12;', ''),
        line('String use = temp >= 35 ? "hard" : temp >= 10 ? "medium" : "soft";', ''),
        line('System.out.println("Use: " + use);', '', ('What prints?', ['`Use: medium`', '`Use: soft`'], 0, '')),
    ], output='Use: medium'),
    quiz(
        ('Do switch expressions with `->` fall through?', ['No', 'Yes'], 0, ''),
        ('`a && b` evaluates b when...', ['a is true', 'always'], 0, ''),
    ),
    typealong('Flag actions', '''
        Input `yellow`, output:

        ```
        yellow: slow
        ```
    ''', ['java.if', 'java.input'], [
        walk('Read a flag and use a switch expression (green → race, yellow → slow, red → stop, else unknown)', '', '',
             JMAIN('Scanner in = new Scanner(System.in);\nString flag = in.next();\nString action = switch (flag) {\n    case "green" -> "race";\n    case "yellow" -> "slow";\n    case "red" -> "stop";\n    default -> "unknown";\n};\nSystem.out.println(flag + ": " + action);'), '',
             [out('flag', 'yellow: slow', stdin='yellow\n')]),
    ], start=jstart('java.util.Scanner')),
    assignment('Speed check', '''
        Read a speed (int). Print `ok` if ≤ 65, `warning` if ≤ 80, else `ticket`. Input `72` prints `warning`.
    ''', ['Prints `warning` for 72'],
        jprog('', 'Scanner in = new Scanner(System.in);\nint speed = in.nextInt();\nif (speed <= 65) {\n    System.out.println("ok");\n} else if (speed <= 80) {\n    System.out.println("warning");\n} else {\n    System.out.println("ticket");\n}', ('java.util.Scanner',)), ['java.if', 'java.input'],
        [out('Prints `warning` for 72', 'warning', stdin='72\n')], ['if / else if / else.']),
], [('What is a switch expression?', 'A switch with `->` cases that returns a value and never falls through.')])

lesson(3, 'Loops and arrays', 15, ['java.loops'], [
    teach('Arrays and loops', '''
        ```java
        int[] laps = {58, 61, 57};
        laps.length;              // 3 (a field, no brackets)
        for (int i = 0; i < laps.length; i++) { ... }
        for (int t : laps) { ... }   // enhanced for
        while (fuel > 0) { ... }
        ```

        Arrays have a fixed size. Going out of bounds throws `ArrayIndexOutOfBoundsException` (Java checks, unlike C++).
    '''),
    jread('Best lap', [
        line('int[] laps = {58, 61, 57, 59};', ''),
        line('int best = laps[0];', ''),
        line('for (int t : laps) if (t < best) best = t;', ''),
        line('System.out.println("Best " + best + " of " + laps.length);', '', ('What prints?', ['`Best 57 of 4`', '`Best 57 of 3`'], 0, '')),
    ], output='Best 57 of 4'),
    teach('Arrays utility', '''
        `java.util.Arrays` helps: `Arrays.sort(a)`, `Arrays.toString(a)` for printing, `Arrays.stream(a).sum()`.
    '''),
    jread('Sorting', [
        line('int[] laps = {61, 57, 58};', ''),
        line('Arrays.sort(laps);', ''),
        line('System.out.println(Arrays.toString(laps));', '', ('What prints?', ['`[57, 58, 61]`', '`[61, 57, 58]`'], 0, '')),
    ], output='[57, 58, 61]', imports=('java.util.Arrays',)),
    quiz(
        ('Length of an array `a`?', ['`a.length`', '`a.length()`'], 0, ''),
        ('Out-of-bounds index in Java...', ['throws an exception', 'reads garbage'], 0, ''),
    ),
    typealong('Lap totals', '''
        Input `4 58 61 57 59`, output:

        ```
        Total 235, best 57 (lap 3)
        ```
    ''', ['java.loops', 'java.input', 'java.if'], [
        walk('Read n into an `int[]`, then compute the total and the best lap with its number', '', '',
             JMAIN('Scanner in = new Scanner(System.in);\nint n = in.nextInt();\nint[] laps = new int[n];\nfor (int i = 0; i < n; i++) laps[i] = in.nextInt();\nint total = 0, best = 0;\nfor (int i = 0; i < n; i++) {\n    total += laps[i];\n    if (laps[i] < laps[best]) best = i;\n}\nSystem.out.println("Total " + total + ", best " + laps[best] + " (lap " + (best + 1) + ")");'), '',
             [out('laps', 'Total 235, best 57 (lap 3)', stdin='4 58 61 57 59\n')]),
    ], start=jstart('java.util.Scanner')),
    assignment('Count fast laps', '''
        Read n and n lap times; print how many are under 59: `Fast laps: N`. Input `5 58 61 57 59 55` prints `Fast laps: 3`.
    ''', ['Prints `Fast laps: 3`'],
        jprog('', 'Scanner in = new Scanner(System.in);\nint n = in.nextInt();\nint fast = 0;\nfor (int i = 0; i < n; i++) {\n    if (in.nextInt() < 59) fast++;\n}\nSystem.out.println("Fast laps: " + fast);', ('java.util.Scanner',)), ['java.loops', 'java.input'],
        [out('Prints `Fast laps: 3`', 'Fast laps: 3', stdin='5 58 61 57 59 55\n')], ['Count inside the loop.']),
], [('How do you print an array nicely?', '`Arrays.toString(a)`.')])
