# Swift Module 4: optionals.
MOD[0] = 'sw-m04'

CONCEPTS.update({
    'sw.optionals': 'optionals and nil',
    'sw.unwrap': 'if let, guard let and ??',
    'sw.chaining': 'optional chaining and map',
})

lesson(1, 'Optionals', 15, ['sw.optionals'], [
    teach('Maybe a value', '''
        An **optional** `Int?` holds either an `Int` or `nil`. Swift forces you to handle the `nil` case, so "null pointer" crashes can't sneak in.

        Optionals appear wherever a value might be missing:

        ```swift
        Int("42")          // Int?  → 42
        Int("turbo")       // Int?  → nil
        laps.first         // Int?  → nil for an empty array
        hp["Cosmo"]        // Int?  → nil when the key is missing
        ```

        `x ?? fallback` gives the value or a default. `x!` force-unwraps and **crashes** on nil: use it only when nil is impossible.
    '''),
    sread('Where optionals come from', [
        line('let good = Int("42")', ''),
        line('let bad = Int("turbo")', ''),
        line('print(good ?? 0, bad ?? 0)', '', ('What prints?', ['`42 0`', '`42 nil`'], 0, '')),
        line('print(bad == nil)', 'Compare with nil directly.'),
    ], '42 0\ntrue'),
    teach('Declaring optionals', '''
        Write `?` after the type. An optional `var` starts as `nil`.
    '''),
    sread('Optional variables', [
        line('var bestLap: Int?', 'Starts as nil.'),
        line('print(bestLap ?? -1)', ''),
        line('bestLap = 57', ''),
        line('print(bestLap ?? -1)', '', ('What prints second?', ['`57`', '`Optional(57)`'], 0, '`??` unwraps.')),
    ], '-1\n57'),
    quiz(
        ('What does `Int("abc")` return?', ['nil', '0'], 0, ''),
        ('What does `x!` do when x is nil?', ['Crashes', 'Returns 0'], 0, ''),
    ),
    typealong('Parsing user input', '''
        ```
        7200
        0
        total 7200
        ```
    ''', ['sw.optionals', 'sw.arrays'], [
        W('Parse two strings to Int? and print each with a fallback', 'let a = Int("7200")\nlet b = Int("redline")\nprint(a ?? 0)\nprint(b ?? 0)', [out('parse', '7200\n0')]),
        W('Add them using ?? inside the sum', 'print("total \\((a ?? 0) + (b ?? 0))")', [out('sum', '7200\n0\ntotal 7200')]),
    ]),
    assignment('First or default', '''
        Print the first element of an empty `[Int]` array, or `-1` if there is none, using `.first ?? -1`.
    ''', ['Prints `-1`', 'Uses ??'],
        'let laps: [Int] = []\nprint(laps.first ?? -1)', ['sw.optionals'],
        [out('Prints `-1`', '-1'), pattern('Uses ??', r'\?\?', 'Use the nil-coalescing operator `??`.')], ['`first` is an optional.']),
], [('What is an optional?', 'A value that is either something or nil, written `T?`.')])

lesson(2, 'Unwrapping safely', 15, ['sw.unwrap'], [
    teach('if let', '''
        `if let` runs a block only when the optional has a value, binding it to a non-optional name:

        ```swift
        if let rpm = Int(text) {
            print(rpm + 100)        // rpm is Int here
        } else {
            print("not a number")
        }
        ```

        Swift 5.7 shorthand: `if let rpm { ... }` re-binds a same-named optional.
    '''),
    sread('if let', [
        line('let inputs = ["7200", "fast", "6500"]', ''),
        line('for text in inputs {', ''),
        line('    if let rpm = Int(text) {', ''),
        line('        print(rpm + 100)', ''),
        line('    } else {', ''),
        line('        print("skip \\(text)")', ''),
        line('    }', ''),
        line('}', '', ('How many numbers print?', ['2', '3'], 0, '')),
    ], '7300\nskip fast\n6600'),
    teach('guard let', '''
        `guard` checks a condition and **must exit** (return, break, continue, throw) when it fails. After it, the unwrapped value stays in scope: great for early returns.

        ```swift
        func boostPSI(_ text: String) -> Int {
            guard let psi = Int(text), psi >= 0 else { return 0 }
            return psi
        }
        ```
    '''),
    sread('guard let', [
        line('func boostPSI(_ text: String) -> Int {', ''),
        line('    guard let psi = Int(text), psi >= 0 else { return 0 }', 'Several conditions separated by commas.'),
        line('    return psi', 'psi is a plain Int here.'),
        line('}', ''),
        line('print(boostPSI("14"), boostPSI("-3"), boostPSI("lots"))', '', ('What prints?', ['`14 0 0`', '`14 -3 0`'], 0, '')),
    ], '14 0 0'),
    quiz(
        ('What must a guard\'s else block do?', ['Exit the scope', 'Print an error'], 0, ''),
        ('Where is the value bound by `guard let` usable?', ['After the guard, in the rest of the scope', 'Only inside the guard'], 0, ''),
    ),
    typealong('Lap parser', '''
        ```
        57
        bad lap: DNF
        total 117
        ```
    ''', ['sw.unwrap', 'sw.optionals', 'sw.funcs', 'sw.loops'], [
        W('Write `func seconds(_ text: String) -> Int?` returning nil for non-numbers', 'func seconds(_ text: String) -> Int? {\n    guard let s = Int(text), s > 0 else { return nil }\n    return s\n}',
          [pattern('fn', r'func\s+seconds\s*\(\s*_\s+text\s*:\s*String\s*\)\s*->\s*Int\?', 'Return `Int?`.')]),
        W('Loop over inputs; print good laps and count bad ones with if let', 'var total = 0\nfor text in ["57", "DNF", "60"] {\n    if let s = seconds(text) {\n        total += s\n        if s < 60 { print(s) }\n    } else {\n        print("bad lap: \\(text)")\n    }\n}\nprint("total \\(total)")',
          [out('loop', '57\nbad lap: DNF\ntotal 117')]),
    ]),
    assignment('Safe divide', '''
        Write `func safeDivide(_ a: Int, _ b: Int) -> Int?` that returns nil when b is 0. Print `safeDivide(10, 2) ?? -1` and `safeDivide(1, 0) ?? -1` on one line.
    ''', ['Prints `5 -1`', 'Uses guard'],
        'func safeDivide(_ a: Int, _ b: Int) -> Int? {\n    guard b != 0 else { return nil }\n    return a / b\n}\n\nprint(safeDivide(10, 2) ?? -1, safeDivide(1, 0) ?? -1)', ['sw.unwrap', 'sw.optionals'],
        [out('Prints `5 -1`', '5 -1'), pattern('Uses guard', r'\bguard\b', 'Use `guard b != 0 else { return nil }`.')], ['Return type `Int?`.']),
], [('if let vs guard let?', 'if let scopes the value to its block; guard let exits early and keeps the value afterwards.')])

lesson(3, 'Optional chaining', 15, ['sw.chaining'], [
    teach('Reaching through nil', '''
        `a?.b?.c` stops and returns `nil` as soon as any link is nil, so the result is always optional:

        ```swift
        let name = garage.cars.first?.owner?.name   // String?
        ```

        `map` transforms an optional's value if there is one: `Int(text).map { $0 * 2 }`. `compactMap` on arrays drops the nils.
    '''),
    sread('Chaining through structs', [
        line('struct Owner { let name: String }', ''),
        line('struct Car { let model: String; let owner: Owner? }', ''),
        line('let cars = [Car(model: "RX-7", owner: Owner(name: "Ava")), Car(model: "Miata", owner: nil)]', ''),
        line('print(cars[0].owner?.name ?? "none", cars[1].owner?.name ?? "none")', '', ('What prints?', ['`Ava none`', '`Ava nil`'], 0, '')),
        line('print(cars.last?.model.count ?? 0)', '`last` is optional, so the chain is too.'),
    ], 'Ava none\n5'),
    teach('compactMap', '''
        `compactMap` maps and throws away the `nil` results: perfect for parsing.
    '''),
    sread('compactMap', [
        line('let raw = ["58", "DNF", "61", "", "57"]', ''),
        line('let laps = raw.compactMap { Int($0) }', ''),
        line('print(laps, laps.count)', '', ('What prints?', ['`[58, 61, 57] 3`', '`[58, 0, 61, 0, 57] 5`'], 0, '')),
        line('print(Int("21").map { $0 * 2 } ?? 0)', 'Optional.map.'),
    ], '[58, 61, 57] 3\n42'),
    quiz(
        ('What type does `a?.b` have when b is a String?', ['String?', 'String'], 0, ''),
        ('What does compactMap remove?', ['nil results', 'duplicates'], 0, ''),
    ),
    typealong('Who owns what', '''
        ```
        Ava: RX-7
        unowned: Miata
        ```
    ''', ['sw.chaining', 'sw.unwrap', 'sw.loops'], [
        W('Two structs: Owner(name) and Car(model, owner: Owner?)', 'struct Owner {\n    let name: String\n}\n\nstruct Car {\n    let model: String\n    let owner: Owner?\n}',
          [pattern('structs', r'let\s+owner\s*:\s*Owner\?', 'owner is optional.')], 'Structs come in module 5; here they just hold fields.'),
        W('Print each car with its owner name or "unowned"', 'let cars = [Car(model: "RX-7", owner: Owner(name: "Ava")), Car(model: "Miata", owner: nil)]\nfor car in cars {\n    print("\\(car.owner?.name ?? "unowned"): \\(car.model)")\n}',
          [out('owners', 'Ava: RX-7\nunowned: Miata')]),
    ]),
    assignment('Sum the valid ones', '''
        Use `compactMap` to parse `["10", "x", "20", "30"]` into Ints and print their sum.
    ''', ['Prints `60`', 'Uses compactMap'],
        'let values = ["10", "x", "20", "30"].compactMap { Int($0) }\nprint(values.reduce(0, +))', ['sw.chaining'],
        [out('Prints `60`', '60'), pattern('Uses compactMap', r'compactMap', 'Use compactMap.')], ['Then reduce with +.']),
], [('What does optional chaining return?', 'An optional: nil if any link in the chain is nil.')])
