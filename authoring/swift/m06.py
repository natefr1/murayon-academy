# Swift Module 6: protocols, extensions and generics.
MOD[0] = 'sw-m06'

CONCEPTS.update({
    'sw.protocols': 'protocols and conformance',
    'sw.extensions': 'extensions and default implementations',
    'sw.generics': 'generics and constraints',
})

lesson(1, 'Protocols', 18, ['sw.protocols'], [
    teach('A contract for types', '''
        A **protocol** lists requirements; any struct, class or enum can **conform**:

        ```swift
        protocol Timed {
            var seconds: Int { get }
            func label() -> String
        }
        struct Lap: Timed {
            let seconds: Int
            func label() -> String { "lap \\(seconds)s" }
        }
        ```

        Code can then work with "anything Timed". Standard protocols: `Equatable` (==), `Comparable` (<), `Hashable` (Set/Dictionary keys), `CustomStringConvertible` (how `print` shows it). Swift synthesizes `Equatable`/`Hashable` for simple structs.
    '''),
    sread('Conforming types', [
        line('protocol Timed {', ''),
        line('    var seconds: Int { get }', '`{ get }`: readable at least.'),
        line('}', ''),
        line('struct Lap: Timed { let seconds: Int }', ''),
        line('struct PitStop: Timed { let seconds: Int; let tyres: Bool }', ''),
        line('let events: [any Timed] = [Lap(seconds: 58), PitStop(seconds: 22, tyres: true), Lap(seconds: 57)]', '`any Timed` holds any conforming type.'),
        line('print(events.map { $0.seconds }.reduce(0, +))', '', ('What prints?', ['`137`', '`115`'], 0, '')),
    ], '137'),
    teach('CustomStringConvertible and Comparable', '''
        Implement `description` to control printing; implement `<` to get `sorted()`, `min()` and `max()` for free.
    '''),
    sread('Standard protocols', [
        line('struct Lap: Comparable, CustomStringConvertible {', ''),
        line('    let seconds: Int', ''),
        line('    var description: String { "\\(seconds)s" }', ''),
        line('    static func < (a: Lap, b: Lap) -> Bool { a.seconds < b.seconds }', 'Equatable == is synthesized.'),
        line('}', ''),
        line('let laps = [Lap(seconds: 61), Lap(seconds: 57), Lap(seconds: 59)]', ''),
        line('print(laps.sorted(), laps.min()!)', '', ('What prints?', ['`[57s, 59s, 61s] 57s`', '`[61s, 57s, 59s] 57s`'], 0, '')),
    ], '[57s, 59s, 61s] 57s'),
    quiz(
        ('Which protocol controls how print shows a value?', ['CustomStringConvertible', 'Equatable'], 0, ''),
        ('What does implementing `<` for Comparable give you?', ['sorted(), min(), max()', 'Nothing else'], 0, ''),
    ),
    typealong('Things that make power', '''
        ```
        RX-7 engine: 255 hp
        electric motor: 150 hp
        total 405 hp
        ```
    ''', ['sw.protocols', 'sw.structs', 'sw.loops'], [
        W('A protocol PowerSource with name and hp', 'protocol PowerSource {\n    var name: String { get }\n    var hp: Int { get }\n}',
          [pattern('proto', r'protocol\s+PowerSource', 'Declare the protocol.')]),
        W('Two conforming structs', 'struct Engine: PowerSource {\n    let name: String\n    let hp: Int\n}\n\nstruct Motor: PowerSource {\n    let kw: Int\n    var name: String { "electric motor" }\n    var hp: Int { Int(Double(kw) * 1.341) }\n}',
          [pattern('conf', r'struct\s+Motor\s*:\s*PowerSource', 'Conform Motor.')], 'A requirement can be met by a computed property.'),
        W('Print each source and the total', 'let sources: [any PowerSource] = [Engine(name: "RX-7 engine", hp: 255), Motor(kw: 112)]\nfor s in sources {\n    print("\\(s.name): \\(s.hp) hp")\n}\nprint("total \\(sources.map { $0.hp }.reduce(0, +)) hp")',
          [out('total', 'RX-7 engine: 255 hp\nelectric motor: 150 hp\ntotal 405 hp')], '112 kW × 1.341 = 150.2 → 150.'),
    ]),
    assignment('Describable', '''
        Make `struct Part: CustomStringConvertible` with a `name` and `price: Int` whose description is `"name ($price)"`. Print `Part(name: "turbo", price: 900)`.
    ''', ['Prints `turbo ($900)`'],
        'struct Part: CustomStringConvertible {\n    let name: String\n    let price: Int\n    var description: String { "\\(name) ($\\(price))" }\n}\n\nprint(Part(name: "turbo", price: 900))', ['sw.protocols'],
        [out('Prints `turbo ($900)`', 'turbo ($900)')], ['`"\\(name) ($\\(price))"`']),
], [('What is a protocol?', 'A set of requirements that types promise to meet.')])

lesson(2, 'Extensions', 15, ['sw.extensions'], [
    teach('Adding to existing types', '''
        An **extension** adds methods, computed properties, initializers and conformances to any type, even `Int` and `String`:

        ```swift
        extension Int {
            var kph: Double { Double(self) * 1.609 }
        }
        print(100.kph)
        ```

        **Protocol extensions** give every conforming type a default implementation. This is **protocol-oriented programming**: share behaviour without inheritance.
    '''),
    sread('Extending Int', [
        line('extension Int {', ''),
        line('    var squared: Int { self * self }', ''),
        line('    func times(_ action: () -> Void) {', 'Takes a closure.'),
        line('        for _ in 0..<self { action() }', ''),
        line('    }', ''),
        line('}', ''),
        line('print(9.squared)', ''),
        line('2.times { print("vroom") }', '', ('How many vrooms?', ['2', '9'], 0, '')),
    ], '81\nvroom\nvroom'),
    teach('Default implementations', '''
        Put the shared method in `extension Protocol { ... }`. A conforming type can still provide its own version.
    '''),
    sread('Protocol extension', [
        line('protocol Named { var name: String { get } }', ''),
        line('extension Named {', ''),
        line('    func greet() -> String { "Hello, \\(name)" }', 'Every Named type gets greet().'),
        line('}', ''),
        line('struct Driver: Named { let name: String }', ''),
        line('struct Team: Named {', ''),
        line('    let name: String', ''),
        line('    func greet() -> String { "Welcome, team \\(name)" }', 'Overrides the default.'),
        line('}', ''),
        line('print(Driver(name: "Ava").greet())', ''),
        line('print(Team(name: "TMS").greet())', ''),
    ], 'Hello, Ava\nWelcome, team TMS'),
    quiz(
        ('Can you extend `String` with your own method?', ['Yes', 'No'], 0, ''),
        ('What does a protocol extension provide?', ['Default implementations for conforming types', 'A subclass'], 0, ''),
    ),
    typealong('Unit helpers', '''
        ```
        14.7 psi = 1.01 bar
        2800 lb = 1270.06 kg
        ```
    ''', ['sw.extensions', 'sw.ops'], [
        W('Extend Double with a rounded(to:) helper', 'extension Double {\n    func rounded(to places: Int) -> Double {\n        var factor = 1.0\n        for _ in 0..<places { factor *= 10 }\n        return (self * factor).rounded() / factor\n    }\n}',
          [pattern('ext', r'extension\s+Double', 'Extend Double.')]),
        W('Add psi→bar and lb→kg conversions', 'extension Double {\n    var psiToBar: Double { self * 0.0689476 }\n    var lbToKg: Double { self * 0.45359237 }\n}',
          [pattern('conv', r'var\s+lbToKg', 'Add lbToKg.')]),
        W('Print both conversions', 'print("14.7 psi = \\(14.7.psiToBar.rounded(to: 2)) bar")\nprint("2800 lb = \\(2800.0.lbToKg.rounded(to: 2)) kg")',
          [out('units', '14.7 psi = 1.01 bar\n2800 lb = 1270.06 kg')]),
    ]),
    assignment('Is even', '''
        Extend `Int` with `var isEven: Bool` and print `[1, 2, 3, 4].filter { $0.isEven }`.
    ''', ['Prints `[2, 4]`', 'Uses an extension'],
        'extension Int {\n    var isEven: Bool { self % 2 == 0 }\n}\n\nprint([1, 2, 3, 4].filter { $0.isEven })', ['sw.extensions'],
        [out('Prints `[2, 4]`', '[2, 4]'), pattern('Uses an extension', r'extension\s+Int', 'Extend Int.')], ['`self % 2 == 0`']),
], [('What is protocol-oriented programming?', 'Sharing behaviour through protocols and protocol extensions instead of class inheritance.')])

lesson(3, 'Generics', 18, ['sw.generics'], [
    teach('Code for any type', '''
        A **generic** function works for many types while staying type-safe:

        ```swift
        func largest<T: Comparable>(_ items: [T]) -> T? {
            items.max()
        }
        largest([3, 9, 4])          // 9
        largest(["RX-7", "Miata"])  // "RX-7"
        ```

        `T: Comparable` is a **constraint**: T must support `<`. Generic types work the same way: `struct Stack<Element> { ... }`. `Array<Int>` is just a generic struct.

        `some Protocol` returns "one specific type that conforms", `any Protocol` stores "any conforming type".
    '''),
    sread('Generic function', [
        line('func pair<T>(_ a: T, _ b: T) -> [T] { [a, b] }', ''),
        line('func largest<T: Comparable>(_ items: [T]) -> T? { items.max() }', ''),
        line('print(pair(1, 2), pair("RX", "7"))', ''),
        line('print(largest([3, 9, 4]) ?? 0, largest(["RX-7", "Miata"]) ?? "")', '', ('Largest string?', ['`RX-7`', '`Miata`'], 0, '"R" sorts after "M".')),
    ], '[1, 2] ["RX", "7"]\n9 RX-7'),
    teach('A generic type', '''
        A stack works the same whatever it stores.
    '''),
    sread('Stack<Element>', [
        line('struct Stack<Element> {', ''),
        line('    private var items: [Element] = []', '`private`: only the struct can touch it.'),
        line('    mutating func push(_ x: Element) { items.append(x) }', ''),
        line('    mutating func pop() -> Element? { items.popLast() }', ''),
        line('    var count: Int { items.count }', ''),
        line('}', ''),
        line('var tools = Stack<String>()', ''),
        line('tools.push("wrench"); tools.push("socket")', ''),
        line('print(tools.pop() ?? "-", tools.count)', '', ('What prints?', ['`socket 1`', '`wrench 1`'], 0, 'Last in, first out.')),
    ], 'socket 1'),
    quiz(
        ('What does `<T: Comparable>` mean?', ['T must conform to Comparable', 'T is Comparable itself'], 0, ''),
        ('Is `Array` generic?', ['Yes, Array<Element>', 'No'], 0, ''),
    ),
    typealong('Generic ring buffer', '''
        ```
        [2, 3, 4]
        ["c", "d"]
        ```
    ''', ['sw.generics', 'sw.structs', 'sw.arrays'], [
        W('A RingBuffer<T> that keeps only the last `capacity` items', 'struct RingBuffer<T> {\n    let capacity: Int\n    private(set) var items: [T] = []\n\n    init(capacity: Int) { self.capacity = capacity }\n\n    mutating func add(_ x: T) {\n        items.append(x)\n        if items.count > capacity { items.removeFirst() }\n    }\n}',
          [pattern('ring', r'struct\s+RingBuffer\s*<\s*T\s*>', 'Make it generic.')], '`private(set)`: readable outside, writable only inside.'),
        W('Use it with Ints and Strings', 'var nums = RingBuffer<Int>(capacity: 3)\nfor n in 1...4 { nums.add(n) }\nprint(nums.items)\nvar letters = RingBuffer<String>(capacity: 2)\nfor s in ["a", "b", "c", "d"] { letters.add(s) }\nprint(letters.items)',
          [out('ring', '[2, 3, 4]\n["c", "d"]')]),
    ]),
    assignment('Count matches', '''
        Write `func count<T: Equatable>(_ items: [T], of target: T) -> Int` and print `count([1, 2, 1, 1], of: 1)`.
    ''', ['Prints `3`', 'Is generic'],
        'func count<T: Equatable>(_ items: [T], of target: T) -> Int {\n    items.filter { $0 == target }.count\n}\n\nprint(count([1, 2, 1, 1], of: 1))', ['sw.generics'],
        [out('Prints `3`', '3'), pattern('Is generic', r'func\s+count\s*<\s*T\s*:\s*Equatable\s*>', 'Constrain T to Equatable.')], ['Filter equal items, then count.']),
], [('Why generics?', 'One implementation that works for many types with full type safety.')])
