# Swift Module 11: application state.
MOD[0] = 'sw-m11'

CONCEPTS.update({
    'sw.state': '@State and property wrappers',
    'sw.observe': 'bindings and observable models',
    'sw.codable': 'Codable persistence',
})

lesson(1, '@State and property wrappers', 18, ['sw.state'], [
    teach('State drives the view', MAC('''
        ```swift
        struct BoostDial: View {
            @State private var psi = 10
            var body: some View {
                Stepper("Boost: \\(psi) psi", value: $psi, in: 0...20)
            }
        }
        ```

        `@State` stores a value **outside** the struct (SwiftUI owns it), so the view can be rebuilt without losing it. Changing it re-renders the body. `$psi` is a **Binding**: a two-way connection a child control can read and write.

        `@State` is a **property wrapper**: a type that wraps a property's storage and adds behaviour.
    ''')),
    sread('A property wrapper', [
        line('@propertyWrapper', ''),
        line('struct Clamped {', ''),
        line('    private var value: Int', ''),
        line('    let range: ClosedRange<Int>', ''),
        line('    init(wrappedValue: Int, _ range: ClosedRange<Int>) {', ''),
        line('        self.range = range', ''),
        line('        self.value = min(max(wrappedValue, range.lowerBound), range.upperBound)', ''),
        line('    }', ''),
        line('    var wrappedValue: Int {', 'Every read and write goes through here.'),
        line('        get { value }', ''),
        line('        set { value = min(max(newValue, range.lowerBound), range.upperBound) }', ''),
        line('    }', ''),
        line('}', ''),
        line('struct Turbo { @Clamped(0...20) var psi = 10 }', ''),
        line('var t = Turbo()', ''),
        line('t.psi = 35', ''),
        line('print(t.psi)', '', ('What prints?', ['`20`', '`35`'], 0, 'The wrapper clamps it.')),
    ], '20'),
    teach('projectedValue', '''
        A wrapper can also expose a `projectedValue`, reached with `$name`. That's how `$psi` gives a Binding for `@State var psi`.
    '''),
    sread('$ projections', [
        line('@propertyWrapper', ''),
        line('struct Logged {', ''),
        line('    var wrappedValue: Int { didSet { history.append(wrappedValue) } }', '`didSet` runs after every change.'),
        line('    var history: [Int] = []', ''),
        line('    var projectedValue: [Int] { history }', 'What `$name` returns.'),
        line('    init(wrappedValue: Int) { self.wrappedValue = wrappedValue }', ''),
        line('}', ''),
        line('struct Dial { @Logged var rpm = 800 }', ''),
        line('var d = Dial()', ''),
        line('d.rpm = 3000; d.rpm = 7200', ''),
        line('print(d.rpm, d.$rpm)', ''),
    ], '7200 [3000, 7200]'),
    quiz(
        ('Why can\'t a SwiftUI view just use `var psi = 10`?', ['The struct is recreated, so plain values would reset', 'Vars are not allowed'], 0, ''),
        ('What does `$psi` give for an `@State var psi`?', ['A Binding', 'A copy'], 0, ''),
    ),
    typealong('Validated field', '''
        ```
        Ava
        (empty name rejected)
        Ava
        ```
    ''', ['sw.state', 'sw.structs'], [
        W('A NonEmpty property wrapper that ignores empty strings', '@propertyWrapper\nstruct NonEmpty {\n    private var value: String\n    init(wrappedValue: String) { value = wrappedValue }\n    var wrappedValue: String {\n        get { value }\n        set {\n            if newValue.isEmpty {\n                print("(empty name rejected)")\n            } else {\n                value = newValue\n            }\n        }\n    }\n}',
          [pattern('wrapper', r'@propertyWrapper\s*\n\s*struct\s+NonEmpty', 'Declare the wrapper.')]),
        W('Use it on a Driver and try an empty name', 'struct Driver {\n    @NonEmpty var name = "Ava"\n}\n\nvar driver = Driver()\nprint(driver.name)\ndriver.name = ""\nprint(driver.name)',
          [out('field', 'Ava\n(empty name rejected)\nAva')]),
    ]),
    assignment('Uppercased wrapper', '''
        Write `@propertyWrapper struct Upper` that stores its string uppercased. Use it as `@Upper var code = "rx7"` in a struct and print the value.
    ''', ['Prints `RX7`', 'Uses @propertyWrapper'],
        '@propertyWrapper\nstruct Upper {\n    private var value = ""\n    init(wrappedValue: String) { value = wrappedValue.uppercased() }\n    var wrappedValue: String {\n        get { value }\n        set { value = newValue.uppercased() }\n    }\n}\n\nstruct Plate {\n    @Upper var code = "rx7"\n}\n\nprint(Plate().code)', ['sw.state'],
        [out('Prints `RX7`', 'RX7'), pattern('Uses @propertyWrapper', r'@propertyWrapper', 'Declare a property wrapper.')], ['Uppercase in init and in set.']),
], [('What is a property wrapper?', 'A type that manages a property\'s storage, like @State or @Clamped.')])

lesson(2, 'Bindings and observable models', 18, ['sw.observe'], [
    teach('Sharing state', MAC('''
        ```swift
        @Observable
        final class Garage {
            var cars: [String] = []
        }

        struct GarageView: View {
            @State private var garage = Garage()
            var body: some View {
                List(garage.cars, id: \\.self) { Text($0) }
                AddCarButton(garage: garage)
            }
        }
        ```

        - `@Observable` classes (iOS 17+) let views track exactly the properties they read
        - `@Binding var value` in a child edits a parent's state
        - `@Environment` shares values down the tree

        Keep logic in the model (testable, runs anywhere) and keep views thin.
    ''')),
    sread('A binding is a getter and a setter', [
        line('struct Binding<Value> {', 'Simplified version of SwiftUI\'s Binding.'),
        line('    let getter: () -> Value', ''),
        line('    let setter: (Value) -> Void', ''),
        line('    var value: Value {', ''),
        line('        get { getter() }', ''),
        line('        nonmutating set { setter(newValue) }', '`nonmutating`: writing doesn\'t change the Binding itself.'),
        line('    }', ''),
        line('}', ''),
        line('final class Settings { var psi = 10 }', 'The real owner of the value.'),
        line('let settings = Settings()', ''),
        line('let psiBinding = Binding(getter: { settings.psi }, setter: { settings.psi = $0 })', ''),
        line('psiBinding.value = 14', 'A child control writes through the binding.'),
        line('print(settings.psi)', '', ('What prints?', ['`14`', '`10`'], 0, '')),
    ], '14'),
    teach('Observing changes', '''
        Observation boils down to "tell me when this property changes". `didSet` and a callback list are the hand-made version.
    '''),
    sread('didSet observers', [
        line('final class Garage {', ''),
        line('    var onChange: [(Int) -> Void] = []', ''),
        line('    var cars: [String] = [] {', ''),
        line('        didSet { onChange.forEach { $0(cars.count) } }', 'Notify every listener.'),
        line('    }', ''),
        line('}', ''),
        line('let garage = Garage()', ''),
        line('garage.onChange.append { print("badge:", $0) }', 'A "view" that shows a count badge.'),
        line('garage.cars.append("RX-7")', ''),
        line('garage.cars.append("Miata")', ''),
    ], 'badge: 1\nbadge: 2'),
    quiz(
        ('What does a Binding let a child view do?', ['Read and write a value owned by someone else', 'Own the value'], 0, ''),
        ('Where should most app logic live?', ['In models, not views', 'In view bodies'], 0, ''),
    ),
    typealong('Cart model', '''
        ```
        cart: 1 item, $120
        cart: 2 items, $1020
        cart: 1 item, $900
        ```
    ''', ['sw.observe', 'sw.classes', 'sw.closures'], [
        W('An observable Cart class with listeners', 'final class Cart {\n    private var listeners: [(Cart) -> Void] = []\n    private(set) var items: [(name: String, price: Int)] = [] {\n        didSet { listeners.forEach { $0(self) } }\n    }\n    var total: Int { items.reduce(0) { $0 + $1.price } }\n    func observe(_ f: @escaping (Cart) -> Void) { listeners.append(f) }\n    func add(_ name: String, _ price: Int) { items.append((name, price)) }\n    func remove(_ name: String) { items.removeAll { $0.name == name } }\n}',
          [pattern('cart', r'final\s+class\s+Cart', 'Write the Cart class.')], '`@escaping`: the closure is stored for later.'),
        W('A "view" that prints a summary on every change', 'let cart = Cart()\ncart.observe { c in\n    let n = c.items.count\n    print("cart: \\(n) item\\(n == 1 ? "" : "s"), $\\(c.total)")\n}\ncart.add("plugs", 120)\ncart.add("turbo", 900)\ncart.remove("plugs")',
          [out('cart', 'cart: 1 item, $120\ncart: 2 items, $1020\ncart: 1 item, $900')]),
    ]),
    assignment('Two-way toggle', '''
        Using a `Binding<Bool>` struct with `getter`/`setter` closures and a `nonmutating set` value, bind to `final class Prefs { var dark = false }`, set `binding.value = true`, and print `prefs.dark`.
    ''', ['Prints `true`'],
        'struct Binding<Value> {\n    let getter: () -> Value\n    let setter: (Value) -> Void\n    var value: Value {\n        get { getter() }\n        nonmutating set { setter(newValue) }\n    }\n}\n\nfinal class Prefs {\n    var dark = false\n}\n\nlet prefs = Prefs()\nlet binding = Binding(getter: { prefs.dark }, setter: { prefs.dark = $0 })\nbinding.value = true\nprint(prefs.dark)', ['sw.observe'],
        [out('Prints `true`', 'true')], ['The setter writes into prefs.']),
], [('@State vs @Binding?', '@State owns a value; @Binding reads and writes a value owned elsewhere.')])

lesson(3, 'Persistence with Codable', 18, ['sw.codable'], [
    teach('Saving state', '''
        `Codable` types convert to and from JSON with `JSONEncoder`/`JSONDecoder` (Foundation). Swift synthesizes the code when every property is Codable:

        ```swift
        struct Settings: Codable {
            var psi: Int
            var units: String
        }
        let data = try JSONEncoder().encode(settings)
        let back = try JSONDecoder().decode(Settings.self, from: data)
        ```

        In SwiftUI, `@AppStorage("key")` persists small values (UserDefaults); bigger data goes to files or SwiftData (module 13).
    '''),
    sread('Round trip', [
        line('import Foundation', 'JSONEncoder lives in Foundation.'),
        line('struct Settings: Codable, Equatable {', ''),
        line('    var psi: Int', ''),
        line('    var units: String', ''),
        line('}', ''),
        line('let encoder = JSONEncoder()', ''),
        line('encoder.outputFormatting = [.sortedKeys]', 'Stable key order.'),
        line('let s = Settings(psi: 14, units: "metric")', ''),
        line('let data = try! encoder.encode(s)', ''),
        line('print(String(data: data, encoding: .utf8)!)', ''),
        line('let back = try! JSONDecoder().decode(Settings.self, from: data)', ''),
        line('print(back == s)', '', ('Does the round trip preserve the value?', ['Yes', 'No'], 0, '')),
    ], '{"psi":14,"units":"metric"}\ntrue'),
    teach('Versioning saved data', '''
        Apps change. Make new properties optional (or give them defaults in a custom `init(from:)`) so old saved JSON still decodes.
    '''),
    sread('Old data, new model', [
        line('import Foundation', ''),
        line('struct Settings: Codable {', ''),
        line('    var psi: Int', ''),
        line('    var theme: String?', 'Added in v2: optional, so v1 JSON still works.'),
        line('}', ''),
        line('let v1 = #"{"psi": 12}"#.data(using: .utf8)!', '`#"..."#` raw string: quotes need no escaping.'),
        line('let s = try! JSONDecoder().decode(Settings.self, from: v1)', ''),
        line('print(s.psi, s.theme ?? "default")', ''),
    ], '12 default'),
    quiz(
        ('What does Codable synthesize?', ['Encoding and decoding code', 'A database'], 0, ''),
        ('How do you keep old saved JSON decodable after adding a property?', ['Make it optional or give it a default', 'You can\'t'], 0, ''),
    ),
    typealong('Save and load a garage', '''
        ```
        {"cars":[{"hp":255,"model":"RX-7"},{"hp":116,"model":"Miata"}],"owner":"Ava"}
        loaded 2 cars, total 371 hp
        ```
    ''', ['sw.codable', 'sw.structs', 'sw.try-variants'], [
        W('Codable Car and Garage structs', 'import Foundation\n\nstruct Car: Codable {\n    let model: String\n    let hp: Int\n}\n\nstruct Garage: Codable {\n    let owner: String\n    let cars: [Car]\n}',
          [pattern('codable', r'struct\s+Garage\s*:\s*Codable', 'Make Garage Codable.')]),
        W('Encode with sorted keys and print the JSON', 'let garage = Garage(owner: "Ava", cars: [Car(model: "RX-7", hp: 255), Car(model: "Miata", hp: 116)])\nlet encoder = JSONEncoder()\nencoder.outputFormatting = [.sortedKeys]\nlet json = try! encoder.encode(garage)\nprint(String(data: json, encoding: .utf8)!)',
          [out('json', '{"cars":[{"hp":255,"model":"RX-7"},{"hp":116,"model":"Miata"}],"owner":"Ava"}')]),
        W('Decode it back and summarise', 'let loaded = try! JSONDecoder().decode(Garage.self, from: json)\nprint("loaded \\(loaded.cars.count) cars, total \\(loaded.cars.map { $0.hp }.reduce(0, +)) hp")',
          [out('load', '{"cars":[{"hp":255,"model":"RX-7"},{"hp":116,"model":"Miata"}],"owner":"Ava"}\nloaded 2 cars, total 371 hp')]),
    ]),
    assignment('Decode a lap', '''
        Decode `{"lap": 3, "seconds": 57.9}` into `struct Lap: Codable { let lap: Int; let seconds: Double }` and print `lap 3: 57.9`.
    ''', ['Prints `lap 3: 57.9`', 'Uses JSONDecoder'],
        'import Foundation\n\nstruct Lap: Codable {\n    let lap: Int\n    let seconds: Double\n}\n\nlet data = #"{"lap": 3, "seconds": 57.9}"#.data(using: .utf8)!\nlet lap = try! JSONDecoder().decode(Lap.self, from: data)\nprint("lap \\(lap.lap): \\(lap.seconds)")', ['sw.codable'],
        [out('Prints `lap 3: 57.9`', 'lap 3: 57.9'), pattern('Uses JSONDecoder', r'JSONDecoder', 'Decode with JSONDecoder.')], ['Use a raw string for the JSON.']),
], [('How does Swift persist a struct as JSON?', 'Conform to Codable and use JSONEncoder / JSONDecoder.')])
