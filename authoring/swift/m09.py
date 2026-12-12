# Swift Module 9: concurrency.
MOD[0] = 'sw-m09'

CONCEPTS.update({
    'sw.async': 'async/await and Task',
    'sw.structured': 'async let and task groups',
    'sw.actors': 'actors and data-race safety',
})

lesson(1, 'async/await', 18, ['sw.async'], [
    teach('Waiting without blocking', '''
        An `async` function can **suspend** while it waits (network, disk, timers), letting other work run. Call it with `await`:

        ```swift
        func fetchLap() async -> Int {
            try? await Task.sleep(nanoseconds: 100_000_000)   // 0.1 s
            return 58
        }
        let lap = await fetchLap()
        ```

        `await` marks every suspension point, like `try` marks failure points. `async throws` functions are called with `try await`. In `main.swift` you can `await` at the top level.
    '''),
    sread('Sequential awaits', [
        line('func load(_ name: String) async -> String {', ''),
        line('    try? await Task.sleep(nanoseconds: 10_000_000)', '10 ms pretend network delay.'),
        line('    return "\\(name) loaded"', ''),
        line('}', ''),
        line('print(await load("telemetry"))', ''),
        line('print(await load("setup"))', 'Runs after the first finishes.'),
    ], 'telemetry loaded\nsetup loaded'),
    teach('async throws', '''
        Combine them: `func fetch() async throws -> Data` and call with `try await`.
    '''),
    sread('try await', [
        line('enum NetError: Error { case offline }', ''),
        line('func fetchSetup(online: Bool) async throws -> String {', ''),
        line('    guard online else { throw NetError.offline }', ''),
        line('    return "setup v3"', ''),
        line('}', ''),
        line('do {', ''),
        line('    print(try await fetchSetup(online: true))', ''),
        line('    print(try await fetchSetup(online: false))', ''),
        line('} catch {', ''),
        line('    print("error:", error)', ''),
        line('}', ''),
    ], 'setup v3\nerror: offline'),
    quiz(
        ('What does `await` mark?', ['A point where the function may suspend', 'A thread'], 0, ''),
        ('How do you call an async throwing function?', ['try await', 'await try'], 0, ''),
    ),
    typealong('Telemetry fetch', '''
        ```
        fetching lap 1
        fetching lap 2
        laps: [58, 59]
        ```
    ''', ['sw.async', 'sw.loops', 'sw.arrays'], [
        W('An async function that returns a lap time after a short sleep', 'func fetchLap(_ n: Int) async -> Int {\n    print("fetching lap \\(n)")\n    try? await Task.sleep(nanoseconds: 5_000_000)\n    return 57 + n\n}',
          [pattern('async', r'func\s+fetchLap\s*\([^)]*\)\s*async', 'Mark it async.')]),
        W('Await two laps in order and print them', 'var laps: [Int] = []\nfor n in 1...2 {\n    laps.append(await fetchLap(n))\n}\nprint("laps: \\(laps)")',
          [out('laps', 'fetching lap 1\nfetching lap 2\nlaps: [58, 59]')]),
    ]),
    assignment('Async double', '''
        Write `func double(_ x: Int) async -> Int` and print `await double(21)`.
    ''', ['Prints `42`', 'Uses async'],
        'func double(_ x: Int) async -> Int {\n    x * 2\n}\n\nprint(await double(21))', ['sw.async'],
        [out('Prints `42`', '42'), pattern('Uses async', r'\)\s*async\s*->', 'Mark the function async.')], ['Top-level await works in main.swift.']),
], [('Why async/await?', 'To wait for slow work without blocking, with code that reads top to bottom.')])

lesson(2, 'Structured concurrency', 18, ['sw.structured'], [
    teach('Doing things at the same time', '''
        **`async let`** starts work in parallel and waits later:

        ```swift
        async let a = fetch("engine")
        async let b = fetch("tyres")
        let both = await [a, b]
        ```

        **Task groups** run a dynamic number of child tasks:

        ```swift
        let total = await withTaskGroup(of: Int.self) { group in
            for n in 1...3 { group.addTask { await work(n) } }
            var sum = 0
            for await r in group { sum += r }
            return sum
        }
        ```

        "Structured": children can't outlive their parent scope, and cancellation flows down. Results from a group arrive in **completion order**, so sort when order matters.
    '''),
    sread('async let', [
        line('func fetch(_ part: String, ms: UInt64) async -> String {', ''),
        line('    try? await Task.sleep(nanoseconds: ms * 1_000_000)', ''),
        line('    return part', ''),
        line('}', ''),
        line('func loadBoth() async -> [String] {', ''),
        line('    async let engine = fetch("engine", ms: 30)', 'Starts now.'),
        line('    async let tyres = fetch("tyres", ms: 10)', 'Also starts now, in parallel.'),
        line('    return await [engine, tyres]', 'Total wait ≈ 30 ms, not 40.'),
        line('}', ''),
        line('print(await loadBoth())', ''),
    ], '["engine", "tyres"]'),
    teach('Task groups', '''
        Collect results, then sort for a stable order.
    '''),
    sread('withTaskGroup', [
        line('func square(_ n: Int) async -> Int { n * n }', ''),
        line('let squares = await withTaskGroup(of: Int.self) { group in', ''),
        line('    for n in 1...4 { group.addTask { await square(n) } }', ''),
        line('    var out: [Int] = []', ''),
        line('    for await s in group { out.append(s) }', 'Completion order: could be any.'),
        line('    return out.sorted()', ''),
        line('}', ''),
        line('print(squares)', ''),
    ], '[1, 4, 9, 16]'),
    quiz(
        ('What does `async let` do?', ['Starts a child task now; you await it later', 'Waits immediately'], 0, ''),
        ('In what order do task-group results arrive?', ['Completion order', 'Always the order added'], 0, ''),
    ),
    typealong('Parallel parts check', '''
        ```
        3 suppliers checked
        cheapest: 410
        ```
    ''', ['sw.structured', 'sw.async'], [
        W('A pretend supplier query', 'func quote(_ supplier: Int) async -> Int {\n    try? await Task.sleep(nanoseconds: UInt64(supplier) * 3_000_000)\n    return [450, 410, 480][supplier]\n}',
          [pattern('quote', r'func\s+quote', 'Write quote().')]),
        W('Query all three in a task group and keep the cheapest', 'let quotes = await withTaskGroup(of: Int.self) { group in\n    for s in 0..<3 { group.addTask { await quote(s) } }\n    var all: [Int] = []\n    for await q in group { all.append(q) }\n    return all\n}\nprint("\\(quotes.count) suppliers checked")\nprint("cheapest: \\(quotes.min()!)")',
          [out('group', '3 suppliers checked\ncheapest: 410')]),
    ]),
    assignment('Two at once', '''
        Write `func value(_ x: Int) async -> Int { x }` and `func sum() async -> Int` that starts `async let a = value(20)` and `async let b = value(22)` and returns `await a + b`. Print `await sum()`.
    ''', ['Prints `42`', 'Uses async let'],
        'func value(_ x: Int) async -> Int {\n    x\n}\n\nfunc sum() async -> Int {\n    async let a = value(20)\n    async let b = value(22)\n    return await a + b\n}\n\nprint(await sum())', ['sw.structured'],
        [out('Prints `42`', '42'), pattern('Uses async let', r'async\s+let', 'Use async let.')], ['One await covers both.']),
], [('What makes concurrency "structured"?', 'Child tasks are scoped to their parent: they finish (or are cancelled) before it returns.')])

lesson(3, 'Actors', 18, ['sw.actors'], [
    teach('Safe shared state', '''
        Two tasks changing the same variable at once is a **data race**. An **actor** is a reference type whose state can only be touched by one task at a time; calls from outside are `await`ed:

        ```swift
        actor Inventory {
            var stock = 10
            func take() -> Bool {
                guard stock > 0 else { return false }
                stock -= 1
                return true
            }
        }
        let inv = Inventory()
        await inv.take()
        ```

        Swift 6's strict concurrency checking uses actors and `Sendable` (types safe to pass between tasks) to reject data races at compile time. `@MainActor` marks UI code that must run on the main thread.
    '''),
    sread('An actor under load', [
        line('actor Counter {', ''),
        line('    private(set) var value = 0', ''),
        line('    func increment() { value += 1 }', 'Only one task inside at a time.'),
        line('}', ''),
        line('func hammer() async -> Int {', ''),
        line('    let counter = Counter()', ''),
        line('    await withTaskGroup(of: Void.self) { group in', ''),
        line('        for _ in 0..<1000 { group.addTask { await counter.increment() } }', '1000 concurrent increments.'),
        line('    }', ''),
        line('    return await counter.value', 'Reading actor state from outside needs await.'),
        line('}', ''),
        line('print(await hammer())', '', ('What prints?', ['`1000`', 'Something less'], 0, 'No race: the actor serializes access.')),
    ], '1000'),
    teach('Actor methods return values', '''
        Keep the check-and-update inside one actor method so no other task can sneak in between.
    '''),
    sread('No overselling', [
        line('actor Stock {', ''),
        line('    var left = 3', ''),
        line('    func buy() -> Bool {', ''),
        line('        guard left > 0 else { return false }', ''),
        line('        left -= 1', ''),
        line('        return true', ''),
        line('    }', ''),
        line('}', ''),
        line('func rush(_ stock: Stock) async -> Int {', ''),
        line('    await withTaskGroup(of: Bool.self) { group in', ''),
        line('        for _ in 0..<10 { group.addTask { await stock.buy() } }', '10 buyers at once.'),
        line('        var n = 0', ''),
        line('        for await ok in group where ok { n += 1 }', ''),
        line('        return n', ''),
        line('    }', ''),
        line('}', ''),
        line('let stock = Stock()', ''),
        line('let sold = await rush(stock)', ''),
        line('print(sold, await stock.left)', '', ('How many sold?', ['3', '10'], 0, '')),
    ], '3 0'),
    quiz(
        ('What does an actor guarantee?', ['One task at a time touches its state', 'Faster code'], 0, ''),
        ('Calling an actor method from outside needs...', ['await', 'try'], 0, ''),
    ),
    typealong('Pit lane log', '''
        ```
        5 entries
        first: car 0
        ```
    ''', ['sw.actors', 'sw.structured'], [
        W('An actor that records pit stops', 'actor PitLog {\n    private var entries: [Int] = []\n    func record(car: Int) { entries.append(car) }\n    func all() -> [Int] { entries.sorted() }\n}',
          [pattern('actor', r'actor\s+PitLog', 'Declare an actor.')]),
        W('Record five cars concurrently, then read the sorted log', 'func recordAll(_ log: PitLog) async {\n    await withTaskGroup(of: Void.self) { group in\n        for car in 0..<5 {\n            group.addTask { await log.record(car: car) }\n        }\n    }\n}\n\nlet log = PitLog()\nawait recordAll(log)\nlet entries = await log.all()\nprint("\\(entries.count) entries")\nprint("first: car \\(entries[0])")',
          [out('log', '5 entries\nfirst: car 0')]),
    ]),
    assignment('Bank of tyres', '''
        Write `actor Tyres { var sets = 2; func take() -> Bool }` returning false when empty. Call `take()` three times sequentially with await and print the three results on one line.
    ''', ['Prints `true true false`', 'Uses an actor'],
        'actor Tyres {\n    var sets = 2\n    func take() -> Bool {\n        guard sets > 0 else { return false }\n        sets -= 1\n        return true\n    }\n}\n\nlet tyres = Tyres()\nlet a = await tyres.take()\nlet b = await tyres.take()\nlet c = await tyres.take()\nprint(a, b, c)', ['sw.actors'],
        [out('Prints `true true false`', 'true true false'), pattern('Uses an actor', r'actor\s+Tyres', 'Declare an actor.')], ['Guard on the count.']),
], [('What problem do actors solve?', 'Data races on shared mutable state.')])
