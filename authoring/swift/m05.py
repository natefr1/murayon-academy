# Swift Module 5: structs, classes and enums.
MOD[0] = 'sw-m05'

CONCEPTS.update({
    'sw.structs': 'structs, properties and methods',
    'sw.classes': 'classes, reference semantics and inheritance',
    'sw.enums': 'enums with associated values',
})

lesson(1, 'Structs', 18, ['sw.structs'], [
    teach('Your own value types', '''
        ```swift
        struct Car {
            let model: String
            var hp: Int
            var hpPerTonne: Double { Double(hp) / 1.25 }   // computed property

            mutating func tune(gain: Int) { hp += gain }
        }
        var car = Car(model: "RX-7", hp: 255)   // free memberwise init
        ```

        Structs are **values**: copies are independent. Methods that change `self` must be marked `mutating`, and you can only call them on a `var`.
    '''),
    sread('A struct', [
        line('struct Car {', ''),
        line('    let model: String', ''),
        line('    var hp: Int', ''),
        line('    mutating func tune(gain: Int) { hp += gain }', ''),
        line('}', ''),
        line('var car = Car(model: "RX-7", hp: 255)', 'Memberwise initializer, generated for you.'),
        line('var twin = car', 'A copy.'),
        line('twin.tune(gain: 50)', ''),
        line('print(car.hp, twin.hp)', '', ('What prints?', ['`255 305`', '`305 305`'], 0, 'Structs copy.')),
    ], '255 305'),
    teach('Computed properties and init', '''
        A **computed property** calculates its value every time. You can also write your own `init`; `self.x = x` sets stored properties.
    '''),
    sread('Computed property', [
        line('struct Lap {', ''),
        line('    let seconds: Int', ''),
        line('    var text: String { "\\(seconds / 60):\\(seconds % 60)" }', ''),
        line('    init(minutes: Int, seconds: Int) { self.seconds = minutes * 60 + seconds }', 'A custom init replaces the memberwise one.'),
        line('}', ''),
        line('let lap = Lap(minutes: 1, seconds: 35)', ''),
        line('print(lap.seconds, lap.text)', '', ('What prints?', ['`95 1:35`', '`1 35`'], 0, '')),
    ], '95 1:35'),
    quiz(
        ('What keyword lets a struct method change its properties?', ['mutating', 'var'], 0, ''),
        ('Assigning a struct to a new variable...', ['Copies it', 'Shares it'], 0, ''),
    ),
    typealong('Fuel tank', '''
        ```
        45.0 L, 100%
        30.0 L, 67%
        ```
    ''', ['sw.structs', 'sw.ops'], [
        W('A Tank struct with capacity, level and a computed percent', 'struct Tank {\n    let capacity: Double\n    var level: Double\n    var percent: Int { Int((level / capacity * 100).rounded()) }\n    var summary: String { "\\(level) L, \\(percent)%" }\n}',
          [pattern('tank', r'var\s+percent\s*:\s*Int\s*\{', 'Add a computed `percent`.')]),
        W('A mutating burn method', 'extension Tank {\n    mutating func burn(_ litres: Double) {\n        level = max(0, level - litres)\n    }\n}',
          [pattern('burn', r'mutating\s+func\s+burn', 'Mark burn `mutating`.')], 'An extension adds methods to a type (module 6).'),
        W('Fill, print, burn 15, print', 'var tank = Tank(capacity: 45, level: 45)\nprint(tank.summary)\ntank.burn(15)\nprint(tank.summary)', [out('tank', '45.0 L, 100%\n30.0 L, 67%')]),
    ]),
    assignment('Rectangle area', '''
        Write `struct Panel` with `width` and `height` (Double) and a computed `area`. Print the area of a 2.5 × 4 panel.
    ''', ['Prints `10.0`', 'Uses a computed property'],
        'struct Panel {\n    let width: Double\n    let height: Double\n    var area: Double { width * height }\n}\n\nprint(Panel(width: 2.5, height: 4).area)', ['sw.structs'],
        [out('Prints `10.0`', '10.0'), pattern('Uses a computed property', r'var\s+area\s*:\s*Double\s*\{', 'Make `area` computed.')], ['`var area: Double { width * height }`']),
], [('Struct vs class, in one word?', 'Value (struct) vs reference (class).')])

lesson(2, 'Classes', 18, ['sw.classes'], [
    teach('Reference types', '''
        Classes are **shared**: two variables can point at the same object. They need an `init` (no memberwise one), support **inheritance**, and don't need `mutating`.

        ```swift
        class Engine {
            var rpm = 0
            func rev(to r: Int) { rpm = r }
        }
        let a = Engine()
        let b = a          // same object
        b.rev(to: 7000)
        a.rpm              // 7000
        ```

        `===` checks whether two references are the same object.
    '''),
    sread('Shared objects', [
        line('class Engine {', ''),
        line('    var rpm = 0', ''),
        line('}', ''),
        line('let a = Engine()', ''),
        line('let b = a', 'Both point to one object.'),
        line('b.rpm = 7000', 'Allowed: `let` fixes the reference, not the object.'),
        line('print(a.rpm, a === b)', '', ('What prints?', ['`7000 true`', '`0 false`'], 0, '')),
    ], '7000 true'),
    teach('Inheritance and override', '''
        ```swift
        class Vehicle {
            let name: String
            init(name: String) { self.name = name }
            func describe() -> String { "vehicle \\(name)" }
        }
        class RaceCar: Vehicle {
            override func describe() -> String { "race car \\(name)" }
        }
        ```

        `final class` forbids subclassing. Prefer structs + protocols; use classes when you need shared identity.
    '''),
    sread('Override', [
        line('class Vehicle {', ''),
        line('    let name: String', ''),
        line('    init(name: String) { self.name = name }', ''),
        line('    func describe() -> String { "vehicle \\(name)" }', ''),
        line('}', ''),
        line('class RaceCar: Vehicle {', ''),
        line('    override func describe() -> String { "race car \\(name)" }', ''),
        line('}', ''),
        line('let garage: [Vehicle] = [Vehicle(name: "van"), RaceCar(name: "RX-7")]', ''),
        line('for v in garage { print(v.describe()) }', 'Dynamic dispatch picks the subclass method.', ('Second line?', ['`race car RX-7`', '`vehicle RX-7`'], 0, '')),
    ], 'vehicle van\nrace car RX-7'),
    quiz(
        ('Can you change a property of a class instance held in a `let`?', ['Yes, if the property is var', 'No'], 0, ''),
        ('What does `===` compare?', ['Object identity', 'Property values'], 0, ''),
    ),
    typealong('Shared lap counter', '''
        ```
        laps: 2
        ```
    ''', ['sw.classes', 'sw.funcs'], [
        W('A Counter class with a count and an increment method', 'final class Counter {\n    var count = 0\n    func increment() { count += 1 }\n}',
          [pattern('class', r'class\s+Counter', 'Declare the class.')]),
        W('Hand the same counter to two "sensors" and increment through each', 'let counter = Counter()\nlet sensorA = counter\nlet sensorB = counter\nsensorA.increment()\nsensorB.increment()\nprint("laps: \\(counter.count)")',
          [out('shared', 'laps: 2')], 'One object, three names.'),
    ]),
    assignment('Subclass', '''
        Write `class Part { func label() -> String { "part" } }` and `class Turbo: Part` overriding `label()` to return `"turbo"`. Print the label of a `Turbo()` stored in a `let p: Part`.
    ''', ['Prints `turbo`', 'Uses override'],
        'class Part {\n    func label() -> String { "part" }\n}\n\nclass Turbo: Part {\n    override func label() -> String { "turbo" }\n}\n\nlet p: Part = Turbo()\nprint(p.label())', ['sw.classes'],
        [out('Prints `turbo`', 'turbo'), pattern('Uses override', r'override\s+func\s+label', 'Override label().')], ['The subclass method wins at runtime.']),
], [('When use a class over a struct?', 'When you need shared identity or inheritance.')])

lesson(3, 'Enums', 18, ['sw.enums'], [
    teach('A fixed set of cases', '''
        ```swift
        enum Compound { case soft, medium, hard }
        let c: Compound = .medium        // type known: just .medium
        ```

        `switch` over an enum must cover every case, so adding a case later shows you every place to update. Enums can have **raw values** (`enum Flag: String { case green, red }`) and methods.

        **Associated values** attach data to a case:

        ```swift
        enum Penalty {
            case warning
            case seconds(Int)
            case driveThrough(lap: Int)
        }
        ```
    '''),
    sread('Enum with switch', [
        line('enum Compound: String {', ''),
        line('    case soft, medium, hard', ''),
        line('    var laps: Int {', 'Enums can have computed properties.'),
        line('        switch self {', ''),
        line('        case .soft: return 15', ''),
        line('        case .medium: return 25', ''),
        line('        case .hard: return 40', ''),
        line('        }', ''),
        line('    }', ''),
        line('}', ''),
        line('let c = Compound.medium', ''),
        line('print(c, c.rawValue, c.laps, Compound(rawValue: "wet") == nil)', '`init(rawValue:)` is failable.', ('What does `c.laps` print?', ['`25`', '`15`'], 0, '')),
    ], 'medium medium 25 true'),
    teach('Associated values', '''
        Pull the data out in a `switch` with `let`.
    '''),
    sread('Penalties', [
        line('enum Penalty {', ''),
        line('    case warning', ''),
        line('    case seconds(Int)', ''),
        line('    case driveThrough(lap: Int)', ''),
        line('}', ''),
        line('func describe(_ p: Penalty) -> String {', ''),
        line('    switch p {', ''),
        line('    case .warning: return "warning"', ''),
        line('    case .seconds(let s): return "+\\(s)s"', 'Bind the associated value.'),
        line('    case .driveThrough(let lap): return "drive-through by lap \\(lap)"', ''),
        line('    }', ''),
        line('}', ''),
        line('print([Penalty.warning, .seconds(5), .driveThrough(lap: 12)].map(describe))', ''),
    ], '["warning", "+5s", "drive-through by lap 12"]'),
    quiz(
        ('What happens if a switch misses an enum case?', ['Compile error', 'Runtime crash'], 0, ''),
        ('What are associated values?', ['Data attached to a specific case', 'Raw values'], 0, ''),
    ),
    typealong('Race flags', '''
        ```
        green: racing
        yellow: no overtaking
        black: car 7 to the pits
        ```
    ''', ['sw.enums', 'sw.funcs', 'sw.loops'], [
        W('An enum Flag with green, yellow and black(car: Int)', 'enum Flag {\n    case green\n    case yellow\n    case black(car: Int)\n}',
          [pattern('enum', r'case\s+black\s*\(\s*car\s*:\s*Int\s*\)', 'Add the associated value.')]),
        W('A function that describes a flag with a switch', 'func meaning(_ f: Flag) -> String {\n    switch f {\n    case .green: return "green: racing"\n    case .yellow: return "yellow: no overtaking"\n    case .black(let car): return "black: car \\(car) to the pits"\n    }\n}',
          [pattern('switch', r'case\s+\.black\s*\(\s*let\s+car\s*\)', 'Bind the car number.')]),
        W('Print the meaning of each flag', 'for f in [Flag.green, .yellow, .black(car: 7)] {\n    print(meaning(f))\n}', [out('flags', 'green: racing\nyellow: no overtaking\nblack: car 7 to the pits')]),
    ]),
    assignment('Gear enum', '''
        Write `enum Gear: Int { case reverse = -1, neutral = 0, first = 1, second = 2 }` and print `Gear.second.rawValue + Gear.first.rawValue`.
    ''', ['Prints `3`'],
        'enum Gear: Int {\n    case reverse = -1, neutral = 0, first = 1, second = 2\n}\n\nprint(Gear.second.rawValue + Gear.first.rawValue)', ['sw.enums'],
        [out('Prints `3`', '3')], ['`.rawValue` gives the Int.']),
], [('What are enums with associated values good for?', 'Modelling a value that is one of several shapes, each with its own data.')])
