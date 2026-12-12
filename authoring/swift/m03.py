# Swift Module 3: collections.
MOD[0] = 'sw-m03'

CONCEPTS.update({
    'sw.arrays': 'arrays',
    'sw.dicts': 'dictionaries',
    'sw.sets': 'sets',
})

lesson(1, 'Arrays', 15, ['sw.arrays'], [
    teach('Ordered lists', '''
        ```swift
        var laps: [Int] = [61, 58, 63]
        laps.append(57)
        laps[0] = 60
        laps.count, laps.isEmpty, laps.first, laps.contains(58)
        ```

        Arrays are **values**: assigning one to another copies it (cheaply, copy-on-write). A `let` array can't change at all. Indexing out of range **crashes**; `first`/`last` return optionals (module 4).
    '''),
    sread('Array basics', [
        line('var laps = [61, 58, 63]', ''),
        line('laps.append(57)', ''),
        line('laps[0] = 60', ''),
        line('laps.remove(at: 2)', 'Removes 63.'),
        line('print(laps, laps.count, laps.contains(58))', '', ('What prints?', ['`[60, 58, 57] 3 true`', '`[60, 58, 63, 57] 4 true`'], 0, '')),
    ], '[60, 58, 57] 3 true'),
    teach('Value semantics', '''
        Changing a copy never changes the original:
    '''),
    sread('Copies are independent', [
        line('let original = ["RX-7", "Miata"]', ''),
        line('var copy = original', ''),
        line('copy.append("RX-8")', ''),
        line('print(original.count, copy.count)', '', ('What prints?', ['`2 3`', '`3 3`'], 0, 'Arrays are values in Swift.')),
        line('for (i, car) in copy.enumerated() {', '`enumerated()` gives (index, element) pairs.'),
        line('    print(i, car)', ''),
        line('}', ''),
    ], '2 3\n0 RX-7\n1 Miata\n2 RX-8'),
    quiz(
        ('Assigning an array to a new var...', ['Copies it', 'Shares it'], 0, ''),
        ('What happens on `laps[99]` for a 3-element array?', ['A crash', 'It returns nil'], 0, ''),
    ),
    typealong('Stint log', '''
        ```
        [58, 57, 59]
        best 57 of 3 laps
        ```
    ''', ['sw.arrays', 'sw.print'], [
        W('An empty typed array, then append three laps', 'var stint: [Int] = []\nstint.append(58)\nstint.append(57)\nstint.append(59)\nprint(stint)', [out('log', '[58, 57, 59]')]),
        W('Print the best and the count', 'print("best \\(stint.min()!) of \\(stint.count) laps")', [out('best', '[58, 57, 59]\nbest 57 of 3 laps')], '`min()` returns an optional; `!` unwraps it (module 4).'),
    ]),
    assignment('Reverse order', '''
        Print `[3, 2, 1]` by reversing `[1, 2, 3]` with `.reversed()` wrapped in `Array(...)`.
    ''', ['Prints `[3, 2, 1]`'],
        'print(Array([1, 2, 3].reversed()))', ['sw.arrays'], [out('Prints `[3, 2, 1]`', '[3, 2, 1]')], ['`reversed()` returns a lazy view.']),
], [('Are Swift arrays reference or value types?', 'Values: assignment copies (with copy-on-write).')])

lesson(2, 'Dictionaries', 15, ['sw.dicts'], [
    teach('Key-value lookup', '''
        ```swift
        var hp: [String: Int] = ["RX-7": 255, "Miata": 116]
        hp["RX-8"] = 232            // add
        hp["Miata"]                 // Optional(116)
        hp["Cosmo", default: 0]     // 0
        hp["RX-8"] = nil            // remove
        ```

        Lookups return an **optional** because the key might be missing. Dictionaries are **unordered**: sort the keys when you print.
    '''),
    sread('Dictionary basics', [
        line('var hp = ["RX-7": 255, "Miata": 116]', ''),
        line('hp["RX-8"] = 232', ''),
        line('print(hp["RX-7"]!, hp["Cosmo", default: 0], hp.count)', '`!` unwraps the found value.', ('What prints?', ['`255 0 3`', '`255 nil 3`'], 0, '')),
        line('for name in hp.keys.sorted() {', 'Sort for a stable order.'),
        line('    print(name, hp[name]!)', ''),
        line('}', ''),
    ], '255 0 3\nMiata 116\nRX-7 255\nRX-8 232'),
    teach('Counting with default', '''
        `counts[key, default: 0] += 1` is the idiomatic counter.
    '''),
    sread('Counting', [
        line('let finishes = ["Ava", "Sam", "Ava", "Leo", "Ava"]', ''),
        line('var wins: [String: Int] = [:]', '`[:]` is an empty dictionary.'),
        line('for name in finishes {', ''),
        line('    wins[name, default: 0] += 1', ''),
        line('}', ''),
        line('print(wins["Ava"]!, wins["Sam"]!)', '', ('What prints?', ['`3 1`', '`1 1`'], 0, '')),
    ], '3 1'),
    quiz(
        ('What does `dict["missing"]` return?', ['nil', 'A crash'], 0, ''),
        ('Are dictionaries ordered?', ['No', 'Yes, by insertion'], 0, ''),
    ),
    typealong('Parts inventory', '''
        ```
        brakes: 4
        oil: 9
        ```
    ''', ['sw.dicts', 'sw.loops'], [
        W('Stock levels in a dictionary', 'var stock = ["oil": 6, "brakes": 4]', [pattern('dict', r'var\s+stock\s*=\s*\[', 'Declare `var stock = [...]`.')]),
        W('Receive 3 oil, then print a line per part in sorted order', 'stock["oil", default: 0] += 3\nfor part in stock.keys.sorted() {\n    print("\\(part): \\(stock[part]!)")\n}',
          [out('lines', 'brakes: 4\noil: 9')]),
    ], start=''),
    assignment('Word lengths', '''
        Build a dictionary from `["rotary", "turbo"]` mapping each word to its `count`, and print the value for `"turbo"` (unwrapped).
    ''', ['Prints `5`'],
        'var lengths: [String: Int] = [:]\nfor w in ["rotary", "turbo"] {\n    lengths[w] = w.count\n}\nprint(lengths["turbo"]!)', ['sw.dicts'],
        [out('Prints `5`', '5')], ['`w.count` is the number of characters.']),
], [('Why does a dictionary lookup return an optional?', 'The key might not be there.')])

lesson(3, 'Sets', 12, ['sw.sets'], [
    teach('Unique, unordered', '''
        A `Set` stores each value once and checks membership fast:

        ```swift
        var tags: Set = ["rotary", "jdm"]
        tags.insert("rotary")     // no change
        a.union(b), a.intersection(b), a.subtracting(b), a.isSubset(of: b)
        ```

        Like dictionaries, sets are unordered: `sorted()` gives a stable array.
    '''),
    sread('Set operations', [
        line('let mazda: Set = ["RX-7", "RX-8", "Miata"]', ''),
        line('let rotary: Set = ["RX-7", "RX-8", "Cosmo"]', ''),
        line('print(mazda.intersection(rotary).sorted())', ''),
        line('print(mazda.subtracting(rotary).sorted())', '', ('What prints?', ['`["Miata"]`', '`["Cosmo"]`'], 0, '')),
    ], '["RX-7", "RX-8"]\n["Miata"]'),
    teach('Removing duplicates', '''
        `Set(array)` drops duplicates; `insert` returns whether the value was new.
    '''),
    sread('Dedupe', [
        line('let visitors = ["Ava", "Sam", "Ava", "Leo", "Sam"]', ''),
        line('let unique = Set(visitors)', ''),
        line('print(unique.count, unique.sorted())', '', ('How many unique?', ['3', '5'], 0, '')),
    ], '3 ["Ava", "Leo", "Sam"]'),
    quiz(
        ('What does a set guarantee?', ['Each value appears once', 'Insertion order'], 0, ''),
        ('Fast operation on a set?', ['contains', 'indexing by position'], 0, ''),
    ),
    typealong('Shared parts', '''
        ```
        ["filter", "plugs"]
        ```
    ''', ['sw.sets', 'sw.arrays'], [
        W('Parts used by two builds', 'let buildA: Set = ["plugs", "filter", "turbo"]\nlet buildB: Set = ["filter", "plugs", "coilovers"]', [pattern('sets', r'let\s+buildB\s*:\s*Set', 'Declare both sets.')]),
        W('Print the shared parts sorted', 'print(buildA.intersection(buildB).sorted())', [out('shared', '["filter", "plugs"]')]),
    ]),
    assignment('Every tag', '''
        Print the sorted union of `Set(["jdm", "drift"])` and `Set(["drift", "track"])`.
    ''', ['Prints `["drift", "jdm", "track"]`'],
        'let a = Set(["jdm", "drift"])\nlet b = Set(["drift", "track"])\nprint(a.union(b).sorted())', ['sw.sets'],
        [out('Prints `["drift", "jdm", "track"]`', '["drift", "jdm", "track"]')], ['`union`, then `sorted()`.']),
], [('When pick a Set over an Array?', 'When you need uniqueness and fast membership, not order.')])
