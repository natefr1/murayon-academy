# Swift Module 2: control flow, functions and closures.
MOD[0] = 'sw-m02'

CONCEPTS.update({
    'sw.if-switch': 'if, else and switch',
    'sw.loops': 'for-in, ranges and while',
    'sw.funcs': 'functions with argument labels',
    'sw.closures': 'closures, map, filter and reduce',
})

lesson(1, 'if and switch', 15, ['sw.if-switch'], [
    teach('Making decisions', '''
        ```swift
        if rpm > 9000 {
            print("limiter")
        } else if rpm > 7000 {
            print("shift")
        } else {
            print("ok")
        }
        ```

        No parentheses needed around the condition; braces are required. The condition must be a `Bool` (no "truthy" numbers).

        `switch` must be **exhaustive** and doesn't fall through. Cases can match ranges: `case 0..<3000:`.
    '''),
    sread('if / else', [
        line('let rpm = 7400', ''),
        line('if rpm > 9000 {', ''),
        line('    print("limiter")', ''),
        line('} else if rpm > 7000 {', ''),
        line('    print("shift")', ''),
        line('} else {', ''),
        line('    print("ok")', ''),
        line('}', '', ('What prints?', ['`shift`', '`ok`'], 0, '')),
    ], 'shift'),
    teach('switch with ranges', '''
        Each case ends by itself; `default` covers everything else.
    '''),
    sread('switch', [
        line('let boost = 12', ''),
        line('switch boost {', ''),
        line('case 0:', ''),
        line('    print("stock")', ''),
        line('case 1..<10:', '`1..<10` is 1 to 9.'),
        line('    print("mild")', ''),
        line('case 10...20:', '`10...20` includes 20.'),
        line('    print("spicy")', ''),
        line('default:', ''),
        line('    print("check the turbo")', ''),
        line('}', '', ('What prints?', ['`spicy`', '`mild`'], 0, '')),
    ], 'spicy'),
    quiz(
        ('Does a Swift switch fall through to the next case?', ['No', 'Yes'], 0, ''),
        ('`1...5` includes 5?', ['Yes', 'No'], 0, '`..<` excludes the end.'),
    ),
    typealong('Tyre advice', '''
        ```
        track 18 C
        medium
        ```
    ''', ['sw.if-switch', 'sw.print'], [
        W('Store a track temperature and print it', 'let temp = 18\nprint("track \\(temp) C")', [out('temp', 'track 18 C')]),
        W('Switch on ranges to pick a compound', 'switch temp {\ncase ..<10:\n    print("soft")\ncase 10..<25:\n    print("medium")\ndefault:\n    print("hard")\n}', [out('advice', 'track 18 C\nmedium')]),
    ]),
    assignment('Grade a lap', '''
        For `let gap = 0.4` (seconds behind the best lap), print `purple` if gap is 0, `green` if under 0.5, otherwise `yellow`. Use if/else.
    ''', ['Prints `green`'],
        'let gap = 0.4\nif gap == 0 {\n    print("purple")\n} else if gap < 0.5 {\n    print("green")\n} else {\n    print("yellow")\n}', ['sw.if-switch'],
        [out('Prints `green`', 'green')], ['Check the smallest case first.']),
], [('What must a switch be?', 'Exhaustive: every possible value handled, usually with `default`.')])

lesson(2, 'Loops', 15, ['sw.loops'], [
    teach('for-in and ranges', '''
        ```swift
        for lap in 1...3 { print(lap) }
        for i in stride(from: 0, to: 10, by: 5) { print(i) }   // 0, 5
        for car in ["RX-7", "Miata"] { print(car) }
        ```

        `while` repeats while a condition holds; `repeat { } while` runs at least once. `break` and `continue` work as usual. Use `_` when you don't need the loop variable.
    '''),
    sread('Ranges and stride', [
        line('for lap in 1...3 {', ''),
        line('    print("lap \\(lap)")', ''),
        line('}', ''),
        line('for rpm in stride(from: 3000, through: 9000, by: 3000) {', '`through:` includes the end; `to:` stops before it.'),
        line('    print(rpm)', ''),
        line('}', '', ('How many rpm lines?', ['3', '2'], 0, '3000, 6000, 9000.')),
    ], 'lap 1\nlap 2\nlap 3\n3000\n6000\n9000'),
    teach('while', '''
        Use `while` when you don't know the number of steps in advance.
    '''),
    sread('Countdown', [
        line('var fuel = 10', ''),
        line('var laps = 0', ''),
        line('while fuel >= 3 {', ''),
        line('    fuel -= 3', ''),
        line('    laps += 1', ''),
        line('}', ''),
        line('print(laps, fuel)', '', ('What prints?', ['`3 1`', '`4 -2`'], 0, '')),
    ], '3 1'),
    quiz(
        ('`for i in 0..<3` runs for...', ['0, 1, 2', '0, 1, 2, 3'], 0, ''),
        ('Which loop always runs at least once?', ['repeat-while', 'while'], 0, ''),
    ),
    typealong('Shift lights', '''
        ```
        6000 *
        7000 **
        8000 ***
        ```
    ''', ['sw.loops', 'sw.print'], [
        W('Loop rpm from 6000 through 8000 by 1000 and print it', 'for rpm in stride(from: 6000, through: 8000, by: 1000) {\n    let lights = (rpm - 5000) / 1000\n    print(rpm, String(repeating: "*", count: lights))\n}',
          [out('lights', '6000 *\n7000 **\n8000 ***')], '`String(repeating:count:)` repeats text.'),
    ]),
    assignment('Sum of laps', '''
        Use a `for` loop over `1...10` to add up the numbers and print `55`.
    ''', ['Prints `55`', 'Uses a for loop'],
        'var total = 0\nfor n in 1...10 {\n    total += n\n}\nprint(total)', ['sw.loops'],
        [out('Prints `55`', '55'), pattern('Uses a for loop', r'for\s+\w+\s+in', 'Use `for n in 1...10`.')], ['Keep a running total in a var.']),
], [('`...` vs `..<`?', '`a...b` includes b; `a..<b` stops before b.')])

lesson(3, 'Functions and closures', 18, ['sw.funcs', 'sw.closures'], [
    teach('Functions and labels', '''
        ```swift
        func power(hp: Int, gain: Int) -> Int {
            return hp + gain
        }
        power(hp: 255, gain: 50)
        ```

        Swift uses **argument labels** at the call site. Give a separate external label, or `_` for none:

        ```swift
        func lapTime(of seconds: Int) -> String { ... }   // lapTime(of: 95)
        func square(_ x: Int) -> Int { x * x }           // square(4)
        ```

        A one-expression body can drop `return`. Parameters can have defaults: `boost: Int = 0`.
    '''),
    sread('Labels and defaults', [
        line('func power(hp: Int, boost: Int = 0) -> Int {', ''),
        line('    hp + boost * 10', 'Single expression: implicit return.'),
        line('}', ''),
        line('func square(_ x: Int) -> Int { x * x }', ''),
        line('print(power(hp: 200), power(hp: 200, boost: 8), square(9))', '', ('What prints?', ['`200 280 81`', '`200 208 81`'], 0, '')),
    ], '200 280 81'),
    teach('Closures', '''
        A **closure** is an unnamed function: `{ (x: Int) -> Int in x * 2 }`. Swift infers types and offers shorthand `$0`, `$1`:

        ```swift
        laps.map { $0 * 2 }
        laps.filter { $0 < 60 }
        laps.reduce(0, +)
        laps.sorted { $0 > $1 }
        ```

        When the last argument is a closure, write it after the parentheses (**trailing closure**).
    '''),
    sread('map, filter, reduce', [
        line('let laps = [61, 58, 63, 57]', ''),
        line('let quick = laps.filter { $0 < 60 }', ''),
        line('let total = laps.reduce(0, +)', '`+` itself is a function.'),
        line('print(quick, total, laps.sorted { $0 > $1 })', '', ('What is `quick`?', ['`[58, 57]`', '`[61, 63]`'], 0, '')),
    ], '[58, 57] 239 [63, 61, 58, 57]'),
    quiz(
        ('What does `_` before a parameter name do?', ['Removes the argument label at the call site', 'Ignores the argument'], 0, ''),
        ('`$0` in a closure is...', ['The first argument', 'The return value'], 0, ''),
    ),
    typealong('Lap formatter', '''
        ```
        1:35
        ["1:35", "0:58", "2:01"]
        ```
    ''', ['sw.funcs', 'sw.closures', 'sw.ops'], [
        W('Write `func format(_ seconds: Int) -> String` returning m:ss', 'func format(_ seconds: Int) -> String {\n    let m = seconds / 60\n    let s = seconds % 60\n    return s < 10 ? "\\(m):0\\(s)" : "\\(m):\\(s)"\n}\nprint(format(95))',
          [out('one', '1:35')], '`cond ? a : b` is the ternary operator.'),
        W('Map a list of times through it', 'print([95, 58, 121].map(format))', [out('many', '1:35\n["1:35", "0:58", "2:01"]')], 'A function name can be passed where a closure is expected.'),
    ]),
    assignment('Fastest under limit', '''
        Write `func fastest(_ laps: [Int], under limit: Int) -> Int` that returns the smallest lap below `limit` (use `filter` then `min()!`). Print `fastest([61, 58, 63, 57], under: 60)`.
    ''', ['Prints `57`', 'Uses filter'],
        'func fastest(_ laps: [Int], under limit: Int) -> Int {\n    laps.filter { $0 < limit }.min()!\n}\n\nprint(fastest([61, 58, 63, 57], under: 60))', ['sw.funcs', 'sw.closures'],
        [out('Prints `57`', '57'), pattern('Uses filter', r'\.filter', 'Filter first.')], ['`under limit` gives an external label and an internal name.']),
], [('What is a trailing closure?', 'A closure written after the call\'s parentheses when it is the last argument.')])
