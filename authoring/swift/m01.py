# Swift Module 1: fundamentals.
MOD[0] = 'sw-m01'

CONCEPTS.update({
    'sw.print': 'print and string interpolation',
    'sw.vars': 'let, var and type inference',
    'sw.ops': 'numeric types and operators',
})

lesson(1, 'Your first Swift program', 12, ['sw.print'], [
    teach('Hello, Swift', '''
        Swift is Apple's language for iOS and macOS apps, and it also runs on Windows and Linux. A Swift file named `main.swift` runs from top to bottom: no `main` function needed.

        ```swift
        print("Hello, garage")
        ```

        `print` writes a line. Give it several values and it separates them with spaces.
    '''),
    sread('Printing', [
        line('print("MURAYON Academy")', 'Text goes in double quotes.'),
        line('print("RX-7", 1992, true)', 'Several values: separated by spaces.', ('What prints?', ['`RX-7 1992 true`', '`RX-71992true`'], 0, '')),
    ], 'MURAYON Academy\nRX-7 1992 true'),
    teach('String interpolation', '''
        Put any value inside a string with `\\(...)`:

        ```swift
        let hp = 255
        print("Power: \\(hp) hp")
        ```

        Anything can go in the parentheses, even arithmetic: `"\\(hp * 2)"`.
    '''),
    sread('Interpolation', [
        line('let car = "RX-7"', ''),
        line('let hp = 255', ''),
        line('print("The \\(car) makes \\(hp) hp")', ''),
        line('print("Doubled: \\(hp * 2)")', '', ('What prints?', ['`Doubled: 510`', '`Doubled: hp * 2`'], 0, '')),
    ], 'The RX-7 makes 255 hp\nDoubled: 510'),
    quiz(
        ('Where does a `main.swift` program start?', ['At the top of the file', 'In `func main()`'], 0, ''),
        ('How do you put a value inside a string?', ['`"\\(value)"`', '`"{value}"`'], 0, ''),
    ),
    typealong('Garage sign', '''
        ```
        Welcome to the garage
        Bay 3: Miata
        ```
    ''', ['sw.print'], [
        W('Print the welcome line', 'print("Welcome to the garage")', [out('welcome', 'Welcome to the garage')]),
        W('Store the bay and car, then print them with interpolation', 'let bay = 3\nlet car = "Miata"\nprint("Bay \\(bay): \\(car)")',
          [out('bay', 'Welcome to the garage\nBay 3: Miata')], '`let` makes a constant; next lesson covers it.'),
    ]),
    assignment('Lap card', '''
        Store a driver name `"Ava"` and a lap number `12`, then print `Ava is on lap 12` using interpolation.
    ''', ['Prints `Ava is on lap 12`', 'Uses interpolation'],
        'let driver = "Ava"\nlet lap = 12\nprint("\\(driver) is on lap \\(lap)")', ['sw.print'],
        [out('Prints `Ava is on lap 12`', 'Ava is on lap 12'), pattern('Uses interpolation', r'\\\(', 'Use `\\(...)` inside the string.')],
        ['`"\\(driver) is on lap \\(lap)"`']),
], [('How does Swift interpolate?', '`\\(expression)` inside a string literal.')])

lesson(2, 'Constants and variables', 15, ['sw.vars'], [
    teach('let and var', '''
        - `let` declares a **constant**: set once, never changed
        - `var` declares a **variable**: can change

        Swift prefers `let`; the compiler warns when a `var` is never changed. Types are **inferred**, but you can write them:

        ```swift
        let make = "Mazda"          // String
        var rpm: Int = 800          // explicit
        rpm = 7200                  // fine: var
        ```

        Assigning to a `let` is a compile error, not a runtime surprise.
    '''),
    sread('let and var', [
        line('let make = "Mazda"', ''),
        line('var rpm = 800', ''),
        line('rpm = 7200', 'Changing a var is allowed.'),
        line('rpm += 300', '`+=` adds in place.'),
        line('print(make, rpm)', '', ('What prints?', ['`Mazda 7500`', '`Mazda 800`'], 0, '')),
    ], 'Mazda 7500'),
    teach('Type inference and annotations', '''
        `let x = 5` is an `Int`, `let y = 5.0` is a `Double`, `let s = "5"` is a `String`. Write the type when the literal alone would pick the wrong one:

        ```swift
        let boost: Double = 14      // 14.0, not Int
        ```

        `type(of:)` shows a value's type.
    '''),
    sread('Types', [
        line('let laps = 12', ''),
        line('let best = 57.9', ''),
        line('let boost: Double = 14', 'The annotation turns 14 into 14.0.'),
        line('print(type(of: laps), type(of: best), boost)', '', ('What prints?', ['`Int Double 14.0`', '`Int Double 14`'], 0, '')),
    ], 'Int Double 14.0'),
    quiz(
        ('Which keyword declares a value that never changes?', ['let', 'var'], 0, ''),
        ('`let y = 5.0` has type...', ['Double', 'Float'], 0, 'Decimal literals default to Double.'),
    ),
    typealong('Fuel tracker', '''
        ```
        fuel: 45.0
        fuel: 38.5
        ```
    ''', ['sw.vars', 'sw.print'], [
        W('A constant tank size and a variable fuel level, both Double', 'let tank: Double = 45\nvar fuel = tank\nprint("fuel: \\(fuel)")', [out('start', 'fuel: 45.0')]),
        W('Burn 6.5 and print again', 'fuel -= 6.5\nprint("fuel: \\(fuel)")', [out('burn', 'fuel: 45.0\nfuel: 38.5')]),
    ]),
    assignment('Odometer', '''
        Start a variable `miles` at `120000`, add `350` twice with `+=`, then print `miles: 120700`.
    ''', ['Prints `miles: 120700`', 'Uses var'],
        'var miles = 120000\nmiles += 350\nmiles += 350\nprint("miles: \\(miles)")', ['sw.vars'],
        [out('Prints `miles: 120700`', 'miles: 120700'), pattern('Uses var', r'\bvar\s+miles', 'Declare `miles` with `var`.')],
        ['`var miles = 120000`']),
], [('let vs var?', '`let` is a constant; `var` can change. Prefer `let`.')])

lesson(3, 'Numbers and operators', 15, ['sw.ops'], [
    teach('Int and Double', '''
        - `Int` for whole numbers, `Double` for decimals
        - `+ - * /` and `%` (remainder). **Int division drops the fraction**: `7 / 2 == 3`
        - Swift never mixes types silently: `Int + Double` is an error. Convert explicitly: `Double(laps)`
        - Integer overflow **traps** (crashes) instead of wrapping; `&+` wraps on purpose
    '''),
    sread('Division and conversion', [
        line('let laps = 7', ''),
        line('print(laps / 2, laps % 2)', 'Int division and remainder.', ('What prints?', ['`3 1`', '`3.5 1`'], 0, '')),
        line('print(Double(laps) / 2)', 'Convert to Double first.'),
    ], '3 1\n3.5'),
    teach('Comparison and Bool', '''
        `== != < > <= >=` produce a `Bool`. Combine with `&&`, `||` and `!`.

        Rounding: `x.rounded()`, and for two decimals `(x * 100).rounded() / 100`.
    '''),
    sread('Booleans and rounding', [
        line('let rpm = 7400', ''),
        line('print(rpm > 7000 && rpm < 9000)', ''),
        line('let avg = 175.0 / 3', ''),
        line('print((avg * 100).rounded() / 100)', 'Round to 2 decimals.', ('What prints?', ['`58.33`', '`58.333333333333336`'], 0, '')),
    ], 'true\n58.33'),
    quiz(
        ('`7 / 2` with Ints is...', ['3', '3.5'], 0, ''),
        ('Can you add an Int and a Double directly?', ['No, convert one first', 'Yes'], 0, ''),
    ),
    typealong('Power to weight', '''
        ```
        255 hp / 2800 lb
        0.0911 hp per lb
        ```
    ''', ['sw.ops', 'sw.vars', 'sw.print'], [
        W('Store hp and weight as Ints and print them', 'let hp = 255\nlet weight = 2800\nprint("\\(hp) hp / \\(weight) lb")', [out('vals', '255 hp / 2800 lb')]),
        W('Convert to Double, divide, round to 4 decimals', 'let ratio = Double(hp) / Double(weight)\nprint("\\((ratio * 10000).rounded() / 10000) hp per lb")',
          [out('ratio', '255 hp / 2800 lb\n0.0911 hp per lb')], '255 / 2800 = 0.09107...'),
    ]),
    assignment('Laps per tank', '''
        A tank holds `45` litres and a lap uses `2.6`. Print how many **whole** laps fit (use `Int(...)` to drop the fraction).
    ''', ['Prints `17`'],
        'let tank = 45.0\nlet perLap = 2.6\nprint(Int(tank / perLap))', ['sw.ops'],
        [out('Prints `17`', '17')], ['45 / 2.6 = 17.3; Int() truncates.']),
], [('How do you divide two Ints and keep the fraction?', 'Convert first: `Double(a) / Double(b)`.')])
