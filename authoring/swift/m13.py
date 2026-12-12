# Swift Module 13: data management.
MOD[0] = 'sw-m13'

CONCEPTS.update({
    'sw.models': 'SwiftData models and queries',
    'sw.files': 'files with FileManager',
    'sw.secrets': 'secure storage and secrets',
})

lesson(1, 'Models and queries', 18, ['sw.models'], [
    teach('SwiftData', MAC('''
        SwiftData (iOS 17+) turns classes into a persistent database with one macro:

        ```swift
        import SwiftData

        @Model
        final class Car {
            var model: String
            var hp: Int
            init(model: String, hp: Int) { self.model = model; self.hp = hp }
        }

        struct GarageView: View {
            @Query(sort: \\Car.hp, order: .reverse) var cars: [Car]
            @Environment(\\.modelContext) private var context
            var body: some View {
                List(cars) { Text("\\($0.model) \\($0.hp) hp") }
                Button("Add") { context.insert(Car(model: "RX-8", hp: 232)) }
            }
        }
        ```

        `@Query` re-runs when data changes. Underneath it's sorting and filtering with **key paths** like `\\Car.hp`, which you can use in plain Swift too.
    ''')),
    sread('Key paths', [
        line('struct Car { let model: String; let hp: Int; let year: Int }', ''),
        line('let cars = [Car(model: "RX-7", hp: 255, year: 1992), Car(model: "Miata", hp: 116, year: 1990), Car(model: "RX-8", hp: 232, year: 2004)]', ''),
        line('let hpPath = \\Car.hp', 'A key path: a reference to a property, not its value.'),
        line('print(cars[0][keyPath: hpPath])', ''),
        line('print(cars.map(\\.model))', 'Key paths work as functions.'),
        line('print(cars.sorted { $0[keyPath: \\.year] < $1[keyPath: \\.year] }.map(\\.model))', ''),
    ], '255\n["RX-7", "Miata", "RX-8"]\n["Miata", "RX-7", "RX-8"]'),
    teach('A repository', '''
        Hide storage behind a small type with `insert`, `fetch(where:sortedBy:)` and `delete`. Views and tests use the same API whether the data lives in SwiftData, a file or memory.
    '''),
    sread('Generic sort by key path', [
        line('struct Part { let name: String; let price: Int }', ''),
        line('func sorted<T, V: Comparable>(_ items: [T], by key: KeyPath<T, V>) -> [T] {', ''),
        line('    items.sorted { $0[keyPath: key] < $1[keyPath: key] }', ''),
        line('}', ''),
        line('let parts = [Part(name: "turbo", price: 900), Part(name: "plugs", price: 40), Part(name: "filter", price: 25)]', ''),
        line('print(sorted(parts, by: \\.price).map(\\.name))', ''),
        line('print(sorted(parts, by: \\.name).map(\\.name))', ''),
    ], '["filter", "plugs", "turbo"]\n["filter", "plugs", "turbo"]'),
    quiz(
        ('What does `\\Car.hp` represent?', ['A key path to the hp property', 'The value of hp'], 0, ''),
        ('What does @Query do in SwiftData?', ['Fetches models and refreshes when data changes', 'Creates tables by hand'], 0, ''),
    ),
    typealong('In-memory store', '''
        ```
        3 cars
        over 200 hp: ["RX-7", "RX-8"]
        after delete: 2
        ```
    ''', ['sw.models', 'sw.generics', 'sw.closures'], [
        W('A generic Store with insert, fetch and delete', 'struct Store<T> {\n    private(set) var rows: [T] = []\n    mutating func insert(_ x: T) { rows.append(x) }\n    func fetch(where keep: (T) -> Bool = { _ in true }) -> [T] { rows.filter(keep) }\n    mutating func delete(where drop: (T) -> Bool) { rows.removeAll(where: drop) }\n}',
          [pattern('store', r'struct\s+Store\s*<\s*T\s*>', 'Make the Store generic.')]),
        W('Insert three cars and query', 'struct Car {\n    let model: String\n    let hp: Int\n}\n\nvar store = Store<Car>()\nstore.insert(Car(model: "RX-7", hp: 255))\nstore.insert(Car(model: "Miata", hp: 116))\nstore.insert(Car(model: "RX-8", hp: 232))\nprint("\\(store.fetch().count) cars")\nprint("over 200 hp: \\(store.fetch { $0.hp > 200 }.map(\\.model))")',
          [out('query', '3 cars\nover 200 hp: ["RX-7", "RX-8"]')]),
        W('Delete the Miata', 'store.delete { $0.model == "Miata" }\nprint("after delete: \\(store.fetch().count)")', [out('delete', '3 cars\nover 200 hp: ["RX-7", "RX-8"]\nafter delete: 2')]),
    ]),
    assignment('Max by key path', '''
        Print the model with the most hp from `[("RX-7", 255), ("RX-8", 232)]` modelled as `struct Car { let model: String; let hp: Int }`, using `max(by:)` with `\\.hp` key-path access.
    ''', ['Prints `RX-7`', 'Uses a key path'],
        'struct Car {\n    let model: String\n    let hp: Int\n}\n\nlet cars = [Car(model: "RX-7", hp: 255), Car(model: "RX-8", hp: 232)]\nlet best = cars.max { $0[keyPath: \\.hp] < $1[keyPath: \\.hp] }!\nprint(best.model)', ['sw.models'],
        [out('Prints `RX-7`', 'RX-7'), pattern('Uses a key path', r'\\\.hp|\\Car\.hp', 'Use the `\\.hp` key path.')], ['`max(by:)` takes a less-than closure.']),
], [('What is a key path?', 'A typed reference to a property, like `\\Car.hp`, usable for sorting and queries.')])

lesson(2, 'Files', 15, ['sw.files'], [
    teach('FileManager', '''
        Apps get their own sandboxed folders: **Documents** (user data, backed up), **Caches** (can be deleted by the system), **tmp**.

        ```swift
        import Foundation
        let url = FileManager.default.temporaryDirectory.appendingPathComponent("laps.csv")
        try "58,61,57".write(to: url, atomically: true, encoding: .utf8)
        let text = try String(contentsOf: url, encoding: .utf8)
        ```

        `atomically: true` writes to a temp file then renames it, so a crash never leaves half a file. Use `URL`s, not string paths.
    '''),
    sread('Write, read, delete', [
        line('import Foundation', ''),
        line('let fm = FileManager.default', ''),
        line('let url = fm.temporaryDirectory.appendingPathComponent("academy-laps.csv")', ''),
        line('try! "58,61,57".write(to: url, atomically: true, encoding: .utf8)', ''),
        line('let laps = try! String(contentsOf: url, encoding: .utf8).split(separator: ",").compactMap { Int($0) }', ''),
        line('print(laps, fm.fileExists(atPath: url.path))', ''),
        line('try! fm.removeItem(at: url)', ''),
        line('print(fm.fileExists(atPath: url.path))', ''),
    ], '[58, 61, 57] true\nfalse'),
    teach('Line-by-line formats', '''
        Plain text formats (CSV, JSON Lines) are easy to append to and inspect. Parse defensively: skip blank and bad lines.
    '''),
    sread('Parsing a log', [
        line('let log = "lap,seconds\\n1,58\\n2,bad\\n3,57\\n"', '`\\n` inside a Swift string is a newline.'),
        line('let rows = log.split(separator: "\\n").dropFirst()', 'Skip the header.'),
        line('let secs = rows.compactMap { row -> Int? in', ''),
        line('    let cols = row.split(separator: ",")', ''),
        line('    return cols.count == 2 ? Int(cols[1]) : nil', ''),
        line('}', ''),
        line('print(secs)', ''),
    ], '[58, 57]'),
    quiz(
        ('Which folder can the system clear?', ['Caches', 'Documents'], 0, ''),
        ('What does `atomically: true` protect against?', ['Half-written files after a crash', 'Slow writes'], 0, ''),
    ),
    typealong('Lap log file', '''
        ```
        wrote 3 laps
        best 57, avg 58.67
        ```
    ''', ['sw.files', 'sw.try-variants', 'sw.ops'], [
        W('Write three laps to a temp file', 'import Foundation\n\nlet url = FileManager.default.temporaryDirectory.appendingPathComponent("academy-stint.txt")\nlet laps = [58, 61, 57]\ntry! laps.map(String.init).joined(separator: "\\n").write(to: url, atomically: true, encoding: .utf8)\nprint("wrote \\(laps.count) laps")',
          [out('write', 'wrote 3 laps')]),
        W('Read it back and summarise, then delete the file', 'let loaded = try! String(contentsOf: url, encoding: .utf8).split(separator: "\\n").compactMap { Int($0) }\nlet avg = Double(loaded.reduce(0, +)) / Double(loaded.count)\nprint("best \\(loaded.min()!), avg \\((avg * 100).rounded() / 100)")\ntry? FileManager.default.removeItem(at: url)',
          [out('read', 'wrote 3 laps\nbest 57, avg 58.67')]),
    ]),
    assignment('Line count', '''
        Write `"a\\nb\\nc"` to a temp file named `academy-lines.txt`, read it back, and print how many lines it has.
    ''', ['Prints `3`', 'Uses FileManager'],
        'import Foundation\n\nlet url = FileManager.default.temporaryDirectory.appendingPathComponent("academy-lines.txt")\ntry! "a\\nb\\nc".write(to: url, atomically: true, encoding: .utf8)\nlet text = try! String(contentsOf: url, encoding: .utf8)\nprint(text.split(separator: "\\n").count)\ntry? FileManager.default.removeItem(at: url)', ['sw.files'],
        [out('Prints `3`', '3'), pattern('Uses FileManager', r'FileManager', 'Use FileManager for the temp folder.')], ['Split on newlines.']),
], [('Documents vs Caches?', 'Documents holds user data and is backed up; Caches can be cleared by the system.')])

lesson(3, 'Secure storage', 15, ['sw.secrets'], [
    teach('The Keychain', MAC('''
        Passwords, tokens and keys go in the **Keychain**, encrypted by the OS, never in UserDefaults, files or source code:

        ```swift
        import Security

        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrAccount as String: "api-token",
            kSecValueData as String: Data(token.utf8),
            kSecAttrAccessible as String: kSecAttrAccessibleWhenUnlocked
        ]
        SecItemAdd(query as CFDictionary, nil)
        ```

        Rules: never log secrets, never commit them, show only masked versions in the UI, and request the narrowest accessibility class.
    ''')),
    sread('Masking a secret for display', [
        line('func masked(_ secret: String) -> String {', ''),
        line('    guard secret.count > 4 else { return String(repeating: "•", count: secret.count) }', ''),
        line('    return String(repeating: "•", count: secret.count - 4) + secret.suffix(4)', 'Show only the last 4.'),
        line('}', ''),
        line('print(masked("sk_live_9f3a2b7c"))', ''),
        line('print(masked("abc"))', ''),
    ], '••••••••••••2b7c\n•••'),
    teach('Keep secrets out of logs', '''
        Wrap secrets in a type whose `description` hides the value, so an accidental `print` can't leak it.
    '''),
    sread('A redacting type', [
        line('struct Secret: CustomStringConvertible {', ''),
        line('    private let value: String', ''),
        line('    init(_ value: String) { self.value = value }', ''),
        line('    var description: String { "Secret(redacted)" }', 'Printing never shows the value.'),
        line('    func reveal() -> String { value }', 'Explicit, searchable access.'),
        line('}', ''),
        line('let token = Secret("tok_123")', ''),
        line('print("using \\(token)")', ''),
        line('print(token.reveal().count)', ''),
    ], 'using Secret(redacted)\n7'),
    quiz(
        ('Where should an API token be stored on device?', ['The Keychain', 'UserDefaults'], 0, ''),
        ('How should a secret appear in logs?', ['Never, or redacted', 'In full for debugging'], 0, ''),
    ),
    typealong('Credential vault', '''
        ```
        stored: tms-api
        tms-api: ••••c9d1
        missing: none
        ```
    ''', ['sw.secrets', 'sw.dicts', 'sw.optionals'], [
        W('A Vault struct that stores secrets privately', 'struct Vault {\n    private var items: [String: String] = [:]\n    mutating func store(_ key: String, _ secret: String) {\n        items[key] = secret\n        print("stored: \\(key)")\n    }\n    func masked(_ key: String) -> String? {\n        guard let s = items[key] else { return nil }\n        return String(repeating: "•", count: max(0, s.count - 4)) + s.suffix(4)\n    }\n}',
          [pattern('vault', r'private\s+var\s+items', 'Keep the secrets private.')]),
        W('Store one, then show masked values', 'var vault = Vault()\nvault.store("tms-api", "a7b2c9d1")\nprint("tms-api: \\(vault.masked("tms-api") ?? "none")")\nprint("missing: \\(vault.masked("other") ?? "none")")',
          [out('vault', 'stored: tms-api\ntms-api: ••••c9d1\nmissing: none')]),
    ]),
    assignment('Last four', '''
        Print the last four characters of `"4111222233334444"` preceded by `"ending "`, using `suffix(4)`.
    ''', ['Prints `ending 4444`', 'Uses suffix'],
        'let number = "4111222233334444"\nprint("ending " + number.suffix(4))', ['sw.secrets'],
        [out('Prints `ending 4444`', 'ending 4444'), pattern('Uses suffix', r'suffix\(\s*4\s*\)', 'Use suffix(4).')], ['`suffix` returns a Substring; `+` with a String works.']),
], [('Why the Keychain?', 'It encrypts secrets with OS-managed keys and access control.')])
