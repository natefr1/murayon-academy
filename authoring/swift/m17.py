# Swift Module 17: testing.
MOD[0] = 'sw-m17'

CONCEPTS.update({
    'sw.unit-tests': 'unit tests and assertions',
    'sw.doubles': 'dependency injection and test doubles',
    'sw.integration': 'integration and UI flow tests',
})

lesson(1, 'Unit tests', 18, ['sw.unit-tests'], [
    teach('XCTest and Swift Testing', '''
        Xcode projects have a test target. The classic framework is **XCTest**:

        ```swift
        import XCTest
        @testable import Garage

        final class LapTests: XCTestCase {
            func testFormat() {
                XCTAssertEqual(format(95), "1:35")
            }
        }
        ```

        The newer **Swift Testing** (Swift 6) is shorter and runs tests in parallel:

        ```swift
        import Testing
        @Test func format95() { #expect(format(95) == "1:35") }
        @Test(arguments: [(58, "0:58"), (121, "2:01")])
        func formats(seconds: Int, text: String) { #expect(format(seconds) == text) }
        ```

        Run with ⌘U in Xcode or `swift test` in a package (works on Windows). A good unit test is **fast, isolated and deterministic**, and checks one behaviour.

        To learn the idea in one file, we'll write a tiny `expect` helper.
    '''),
    sread('A tiny test runner', [
        line('var passed = 0, failed = 0', ''),
        line('func expect<T: Equatable>(_ actual: T, _ expected: T, _ name: String) {', ''),
        line('    if actual == expected { passed += 1 } else { failed += 1; print("FAIL \\(name): got \\(actual), expected \\(expected)") }', ''),
        line('}', ''),
        line('func format(_ s: Int) -> String { "\\(s / 60):" + (s % 60 < 10 ? "0" : "") + "\\(s % 60)" }', 'The code under test.'),
        line('expect(format(95), "1:35", "minutes")', ''),
        line('expect(format(61), "1:01", "padding")', ''),
        line('expect(format(59), "0:59", "under a minute")', ''),
        line('print("\\(passed) passed, \\(failed) failed")', ''),
    ], '3 passed, 0 failed'),
    teach('Arrange, act, assert', '''
        Structure each test in three parts: set up the inputs, call the code, check the result. Table-driven tests (`arguments:` in Swift Testing) cover many cases with one test.
    '''),
    sread('Table-driven', [
        line('func gear(for speed: Int) -> Int { min(6, max(1, speed / 30 + 1)) }', ''),
        line('let cases = [(0, 1), (29, 1), (30, 2), (95, 4), (300, 6)]', '(input, expected)'),
        line('let failures = cases.filter { gear(for: $0.0) != $0.1 }', ''),
        line('print(failures.isEmpty ? "all \\(cases.count) cases pass" : "failures: \\(failures)")', ''),
    ], 'all 5 cases pass'),
    quiz(
        ('Three qualities of a good unit test?', ['Fast, isolated, deterministic', 'Long, thorough, slow'], 0, ''),
        ('Swift Testing\'s assertion macro is...', ['#expect', 'XCTAssert'], 0, ''),
    ),
    typealong('Testing a validator', '''
        ```
        FAIL negative: got true, expected false
        3 passed, 1 failed
        ```
    ''', ['sw.unit-tests', 'sw.generics', 'sw.funcs'], [
        W('The expect helper', 'var passed = 0\nvar failed = 0\n\nfunc expect<T: Equatable>(_ actual: T, _ expected: T, _ name: String) {\n    if actual == expected {\n        passed += 1\n    } else {\n        failed += 1\n        print("FAIL \\(name): got \\(actual), expected \\(expected)")\n    }\n}',
          [pattern('expect', r'func\s+expect\s*<\s*T\s*:\s*Equatable\s*>', 'Make expect generic over Equatable.')]),
        W('A buggy validator and four tests', 'func validBoost(_ psi: Int) -> Bool {\n    psi <= 20\n}\n\nexpect(validBoost(14), true, "normal")\nexpect(validBoost(20), true, "limit")\nexpect(validBoost(25), false, "too high")\nexpect(validBoost(-3), false, "negative")\nprint("\\(passed) passed, \\(failed) failed")',
          [out('run', 'FAIL negative: got true, expected false\n3 passed, 1 failed')], 'The test found a real bug: negative boost is accepted.'),
    ]),
    assignment('Fix the bug', '''
        Fix `validBoost` so it requires `0...20`, then run the same four checks and print the summary. Use an `expect` helper.
    ''', ['Prints `4 passed, 0 failed`', 'Uses expect'],
        'var passed = 0\nvar failed = 0\n\nfunc expect<T: Equatable>(_ actual: T, _ expected: T, _ name: String) {\n    if actual == expected {\n        passed += 1\n    } else {\n        failed += 1\n        print("FAIL \\(name)")\n    }\n}\n\nfunc validBoost(_ psi: Int) -> Bool {\n    (0...20).contains(psi)\n}\n\nexpect(validBoost(14), true, "normal")\nexpect(validBoost(20), true, "limit")\nexpect(validBoost(25), false, "too high")\nexpect(validBoost(-3), false, "negative")\nprint("\\(passed) passed, \\(failed) failed")', ['sw.unit-tests'],
        [out('Prints `4 passed, 0 failed`', '4 passed, 0 failed'), pattern('Uses expect', r'expect\(', 'Check with expect.')], ['`(0...20).contains(psi)`']),
], [('What makes a unit test useful?', 'It is fast, isolated, deterministic and checks one behaviour.')])

lesson(2, 'Test doubles', 18, ['sw.doubles'], [
    teach('Replacing dependencies', '''
        Code that calls the network, the clock or the disk is hard to test. **Inject** the dependency through a protocol and pass a double in tests:

        - **stub**: returns canned answers
        - **spy**: records how it was called
        - **fake**: a working lightweight version (in-memory store)
        - **mock**: a spy with built-in expectations

        ```swift
        protocol Clock { var now: Int { get } }
        struct Timer { let clock: Clock; ... }
        ```
    '''),
    sread('Injecting a clock', [
        line('protocol Clock { var now: Double { get } }', ''),
        line('struct FixedClock: Clock { var now: Double }', 'A stub: time stands still.'),
        line('struct LapTimer {', ''),
        line('    let clock: Clock', ''),
        line('    let start: Double', ''),
        line('    var elapsed: Double { clock.now - start }', ''),
        line('}', ''),
        line('let timer = LapTimer(clock: FixedClock(now: 160.5), start: 100)', ''),
        line('print(timer.elapsed)', 'Deterministic: no waiting, no flakiness.'),
    ], '60.5'),
    teach('Spies', '''
        A spy records calls so the test can check that the right thing happened.
    '''),
    sread('A spy notifier', [
        line('protocol Notifier { func send(_ msg: String) }', ''),
        line('final class SpyNotifier: Notifier {', 'A class, so the test can read what was recorded.'),
        line('    private(set) var sent: [String] = []', ''),
        line('    func send(_ msg: String) { sent.append(msg) }', ''),
        line('}', ''),
        line('func checkOil(temp: Int, notifier: Notifier) { if temp > 120 { notifier.send("Oil hot: \\(temp)") } }', ''),
        line('let spy = SpyNotifier()', ''),
        line('checkOil(temp: 110, notifier: spy)', ''),
        line('checkOil(temp: 125, notifier: spy)', ''),
        line('print(spy.sent)', ''),
    ], '["Oil hot: 125"]'),
    quiz(
        ('What does a spy do?', ['Records how it was called', 'Returns random data'], 0, ''),
        ('Why inject a Clock instead of reading the real time?', ['So tests are deterministic', 'It is faster in production'], 0, ''),
    ),
    typealong('Testing a price service', '''
        ```
        quote: 990
        fetched: ["turbo"]
        ```
    ''', ['sw.doubles', 'sw.protocols', 'sw.classes'], [
        W('A PriceSource protocol and a stub that records lookups', 'protocol PriceSource {\n    func price(of part: String) -> Int\n}\n\nfinal class StubPrices: PriceSource {\n    private(set) var fetched: [String] = []\n    func price(of part: String) -> Int {\n        fetched.append(part)\n        return 900\n    }\n}',
          [pattern('stub', r'class\s+StubPrices\s*:\s*PriceSource', 'Conform the stub.')]),
        W('A Quoter that adds 10% and uses the injected source', 'struct Quoter {\n    let source: PriceSource\n    func quote(_ part: String) -> Int { source.price(of: part) * 110 / 100 }\n}\n\nlet stub = StubPrices()\nprint("quote: \\(Quoter(source: stub).quote("turbo"))")\nprint("fetched: \\(stub.fetched)")',
          [out('quote', 'quote: 990\nfetched: ["turbo"]')]),
    ]),
    assignment('Fake store', '''
        Write `protocol Store { mutating func save(_ s: String); var all: [String] { get } }` and `struct MemoryStore: Store`. Save `"a"` and `"b"` and print `all`.
    ''', ['Prints `["a", "b"]`'],
        'protocol Store {\n    mutating func save(_ s: String)\n    var all: [String] { get }\n}\n\nstruct MemoryStore: Store {\n    private(set) var all: [String] = []\n    mutating func save(_ s: String) { all.append(s) }\n}\n\nvar store = MemoryStore()\nstore.save("a")\nstore.save("b")\nprint(store.all)', ['sw.doubles'],
        [out('Prints `["a", "b"]`', '["a", "b"]')], ['A fake is a real, simple implementation.']),
], [('Stub vs spy?', 'A stub returns canned answers; a spy records the calls it received.')])

lesson(3, 'Integration and UI tests', 15, ['sw.integration'], [
    teach('Testing flows', '''
        - **Integration tests** run several real parts together (model + store + decoder) with only the edges faked
        - **UI tests** (`XCUIApplication`) launch the app and tap through it like a user: slow, so keep a few for critical paths

        ```swift
        func testAddCar() {
            let app = XCUIApplication()
            app.launch()
            app.buttons["Add car"].tap()
            app.textFields["Model"].typeText("RX-7")
            app.buttons["Save"].tap()
            XCTAssertTrue(app.staticTexts["RX-7"].exists)
        }
        ```

        The testing pyramid: many unit tests, some integration tests, few UI tests. A view model you can drive in code gives UI-level coverage at unit-test speed.
    '''),
    sread('Driving a view model', [
        line('final class AddCarModel {', ''),
        line('    var model = "", hpText = ""', ''),
        line('    private(set) var cars: [String] = []', ''),
        line('    var canSave: Bool { !model.isEmpty && Int(hpText) != nil }', 'Drives the Save button\'s enabled state.'),
        line('    func save() { guard canSave else { return }; cars.append("\\(model) \\(hpText)hp"); model = ""; hpText = "" }', ''),
        line('}', ''),
        line('let vm = AddCarModel()', ''),
        line('vm.model = "RX-7"; print(vm.canSave)', ''),
        line('vm.hpText = "255"; print(vm.canSave)', ''),
        line('vm.save(); print(vm.cars, vm.model.isEmpty)', 'Form cleared after saving.'),
    ], 'false\ntrue\n["RX-7 255hp"] true'),
    teach('Golden paths', '''
        Write the user's main journey as one test: each step asserts what the screen would show.
    '''),
    sread('A checkout journey', [
        line('struct Cart { var items: [Int] = []; var total: Int { items.reduce(0, +) } }', ''),
        line('var cart = Cart()', ''),
        line('var log: [String] = []', ''),
        line('cart.items.append(120); log.append("added plugs: \\(cart.total)")', ''),
        line('cart.items.append(900); log.append("added turbo: \\(cart.total)")', ''),
        line('let paid = cart.total == 1020', ''),
        line('log.append(paid ? "checkout ok" : "checkout wrong total")', ''),
        line('print(log.joined(separator: " | "))', ''),
    ], 'added plugs: 120 | added turbo: 1020 | checkout ok'),
    quiz(
        ('Which tests should you have the most of?', ['Unit tests', 'UI tests'], 0, ''),
        ('Why test a view model instead of tapping the UI?', ['Same logic, much faster and more reliable', 'UI tests are impossible'], 0, ''),
    ),
    typealong('Sign-up flow test', '''
        ```
        step 1: button disabled
        step 2: button enabled
        step 3: welcome Ava
        PASS signup flow
        ```
    ''', ['sw.integration', 'sw.unit-tests', 'sw.classes'], [
        W('A sign-up view model', 'final class SignUp {\n    var name = ""\n    var agreed = false\n    private(set) var welcome: String?\n    var canSubmit: Bool { !name.isEmpty && agreed }\n    func submit() { if canSubmit { welcome = "welcome \\(name)" } }\n}',
          [pattern('vm', r'final\s+class\s+SignUp', 'Write the view model.')]),
        W('Drive the flow step by step, asserting each screen state', 'let flow = SignUp()\nvar ok = true\nflow.name = "Ava"\nprint("step 1: button \\(flow.canSubmit ? "enabled" : "disabled")")\nok = ok && !flow.canSubmit\nflow.agreed = true\nprint("step 2: button \\(flow.canSubmit ? "enabled" : "disabled")")\nok = ok && flow.canSubmit\nflow.submit()\nprint("step 3: \\(flow.welcome ?? "nothing")")\nok = ok && flow.welcome == "welcome Ava"\nprint(ok ? "PASS signup flow" : "FAIL signup flow")',
          [out('flow', 'step 1: button disabled\nstep 2: button enabled\nstep 3: welcome Ava\nPASS signup flow')]),
    ]),
    assignment('Counter flow', '''
        Write `final class Counter { private(set) var value = 0; func tap() { value += 1 }; func reset() { value = 0 } }`. Tap twice, record the value, reset, record again, and print both values on one line.
    ''', ['Prints `2 0`'],
        'final class Counter {\n    private(set) var value = 0\n    func tap() { value += 1 }\n    func reset() { value = 0 }\n}\n\nlet c = Counter()\nc.tap()\nc.tap()\nlet before = c.value\nc.reset()\nprint(before, c.value)', ['sw.integration'],
        [out('Prints `2 0`', '2 0')], ['Record before resetting.']),
], [('What is the testing pyramid?', 'Many unit tests, some integration tests, few slow UI tests.')])
