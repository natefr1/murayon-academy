# Swift Module 8: error handling.
MOD[0] = 'sw-m08'

CONCEPTS.update({
    'sw.throws': 'Error types, throw and do/catch',
    'sw.try-variants': 'try?, try! and defer',
    'sw.result': 'Result and recovery strategies',
})

lesson(1, 'Throwing errors', 18, ['sw.throws'], [
    teach('throw, try, catch', '''
        Errors are values of a type that conforms to `Error`, usually an enum:

        ```swift
        enum TuneError: Error {
            case tooMuchBoost(psi: Int)
            case unknownCar
        }

        func setBoost(_ psi: Int) throws -> Int {
            guard psi <= 20 else { throw TuneError.tooMuchBoost(psi: psi) }
            return psi
        }

        do {
            let b = try setBoost(25)
        } catch TuneError.tooMuchBoost(let psi) {
            print("\\(psi) psi is too much")
        } catch {
            print("other error: \\(error)")
        }
        ```

        `try` marks every call that can throw, so you can see the failure points when reading.
    '''),
    sread('do / catch', [
        line('enum TuneError: Error { case tooMuchBoost(psi: Int) }', ''),
        line('func setBoost(_ psi: Int) throws -> Int {', ''),
        line('    guard psi <= 20 else { throw TuneError.tooMuchBoost(psi: psi) }', ''),
        line('    return psi', ''),
        line('}', ''),
        line('for psi in [14, 25] {', ''),
        line('    do {', ''),
        line('        let set = try setBoost(psi)', ''),
        line('        print("set", set)', ''),
        line('    } catch TuneError.tooMuchBoost(let p) {', 'Match a specific case.'),
        line('        print("\\(p) psi rejected")', ''),
        line('    } catch {', 'Catch-all: `error` is bound automatically.'),
        line('        print(error)', ''),
        line('    }', ''),
        line('}', '', ('Second line?', ['`25 psi rejected`', '`set 25`'], 0, '')),
    ], 'set 14\n25 psi rejected'),
    teach('Propagating', '''
        A throwing function can call another with `try` and let the error pass up: no catch needed until someone wants to handle it.
    '''),
    sread('Errors travel up', [
        line('enum PartError: Error { case outOfStock(String) }', ''),
        line('func pick(_ part: String) throws -> String {', ''),
        line('    if part == "turbo" { throw PartError.outOfStock(part) }', ''),
        line('    return part', ''),
        line('}', ''),
        line('func buildKit() throws -> [String] {', ''),
        line('    try [pick("gasket"), pick("turbo")]', 'One `try` covers the whole expression; the second throw leaves buildKit too.'),
        line('}', ''),
        line('do { print(try buildKit()) } catch { print("kit failed:", error) }', ''),
    ], 'kit failed: outOfStock("turbo")'),
    quiz(
        ('What must mark a call to a throwing function?', ['try', 'catch'], 0, ''),
        ('Inside a bare `catch {}`, the error is named...', ['error', 'e'], 0, ''),
    ),
    typealong('Order validator', '''
        ```
        ok: 2 x filter
        error: quantity must be 1-10, got 0
        error: unknown part brakes
        ```
    ''', ['sw.throws', 'sw.enums', 'sw.loops'], [
        W('An OrderError enum', 'enum OrderError: Error {\n    case badQuantity(Int)\n    case unknownPart(String)\n}',
          [pattern('enum', r'enum\s+OrderError\s*:\s*Error', 'Conform to Error.')]),
        W('A throwing validate function', 'func validate(part: String, qty: Int) throws -> String {\n    guard (1...10).contains(qty) else { throw OrderError.badQuantity(qty) }\n    guard ["filter", "plugs"].contains(part) else { throw OrderError.unknownPart(part) }\n    return "\\(qty) x \\(part)"\n}',
          [pattern('throws', r'func\s+validate\s*\([^)]*\)\s*throws', 'Mark it `throws`.')]),
        W('Validate three orders, catching each case', 'for (part, qty) in [("filter", 2), ("plugs", 0), ("brakes", 1)] {\n    do {\n        let order = try validate(part: part, qty: qty)\n        print("ok: \\(order)")\n    } catch OrderError.badQuantity(let q) {\n        print("error: quantity must be 1-10, got \\(q)")\n    } catch OrderError.unknownPart(let p) {\n        print("error: unknown part \\(p)")\n    } catch {\n        print(error)\n    }\n}',
          [out('orders', 'ok: 2 x filter\nerror: quantity must be 1-10, got 0\nerror: unknown part brakes')]),
    ]),
    assignment('Parse or throw', '''
        Write `enum ParseError: Error { case notANumber }` and `func parse(_ s: String) throws -> Int`. In a do/catch, print `parse("42")` and, on failure of `parse("x")`, print `not a number`.
    ''', ['Prints `42` then `not a number`'],
        'enum ParseError: Error {\n    case notANumber\n}\n\nfunc parse(_ s: String) throws -> Int {\n    guard let n = Int(s) else { throw ParseError.notANumber }\n    return n\n}\n\ndo {\n    print(try parse("42"))\n    print(try parse("x"))\n} catch {\n    print("not a number")\n}', ['sw.throws'],
        [out('Prints `42` then `not a number`', '42\nnot a number')], ['The second try jumps to catch.']),
], [('How do Swift errors work?', 'Functions marked throws throw Error values; callers use try inside do/catch or propagate.')])

lesson(2, 'try?, try! and defer', 15, ['sw.try-variants'], [
    teach('Shortcuts', '''
        - `try?` turns an error into `nil`: `let n = try? parse(text)` is `Int?`
        - `try!` asserts "this can't fail": crashes if it does
        - `defer { ... }` runs when the scope exits, however it exits (return or throw): perfect for cleanup

        ```swift
        func work() throws {
            print("open")
            defer { print("close") }
            try risky()
        }
        ```
    '''),
    sread('try?', [
        line('enum E: Error { case bad }', ''),
        line('func parse(_ s: String) throws -> Int {', ''),
        line('    guard let n = Int(s) else { throw E.bad }', ''),
        line('    return n', ''),
        line('}', ''),
        line('let values = ["5", "x", "7"].map { try? parse($0) }', 'Each is Int?.'),
        line('print(values.compactMap { $0 }, (try? parse("x")) ?? -1)', '', ('What prints?', ['`[5, 7] -1`', '`[5, nil, 7] -1`'], 0, '')),
    ], '[5, 7] -1'),
    teach('defer', '''
        Defers run in reverse order of declaration when the scope ends.
    '''),
    sread('defer for cleanup', [
        line('enum E: Error { case jam }', ''),
        line('func press(fail: Bool) throws {', ''),
        line('    print("clamp")', ''),
        line('    defer { print("release") }', 'Runs on the way out, success or failure.'),
        line('    if fail { throw E.jam }', ''),
        line('    print("pressed")', ''),
        line('}', ''),
        line('try? press(fail: false)', ''),
        line('try? press(fail: true)', '', ('Does "release" print after the jam?', ['Yes', 'No'], 0, '')),
    ], 'clamp\npressed\nrelease\nclamp\nrelease'),
    quiz(
        ('What type is `try? parse(s)` when parse returns Int?', ['Int?', 'Int'], 0, ''),
        ('When does a defer block run?', ['When the scope exits, by any path', 'Immediately'], 0, ''),
    ),
    typealong('Config loader', '''
        ```
        reading config
        done reading
        redline 9000
        reading config
        done reading
        redline default 7000
        ```
    ''', ['sw.try-variants', 'sw.throws', 'sw.funcs'], [
        W('A throwing loader with defer', 'enum ConfigError: Error { case missing }\n\nfunc loadRedline(_ text: String) throws -> Int {\n    print("reading config")\n    defer { print("done reading") }\n    guard let v = Int(text) else { throw ConfigError.missing }\n    return v\n}',
          [pattern('defer', r'defer\s*\{', 'Use defer.')]),
        W('Use try? with a default for two configs', 'if let r = try? loadRedline("9000") {\n    print("redline \\(r)")\n}\nlet fallback = (try? loadRedline("")) ?? 7000\nprint("redline default \\(fallback)")',
          [out('config', 'reading config\ndone reading\nredline 9000\nreading config\ndone reading\nredline default 7000')]),
    ]),
    assignment('Defer order', '''
        In a function, declare `defer { print("A") }` then `defer { print("B") }`, then `print("body")`. Call it.
    ''', ['Prints `body`, `B`, `A`'],
        'func demo() {\n    defer { print("A") }\n    defer { print("B") }\n    print("body")\n}\n\ndemo()', ['sw.try-variants'],
        [out('Prints `body`, `B`, `A`', 'body\nB\nA')], ['Defers run last-in, first-out.']),
], [('try? vs try!?', 'try? converts errors to nil; try! crashes on error.')])

lesson(3, 'Result and recovery', 15, ['sw.result'], [
    teach('Errors as values', '''
        `Result<Success, Failure>` stores either a value or an error: handy for callbacks and for collecting outcomes.

        ```swift
        let r: Result<Int, Error> = Result { try parse(text) }
        switch r {
        case .success(let n): print(n)
        case .failure(let e): print(e)
        }
        let n = try r.get()   // back to throwing
        ```

        **Recovery strategies**: retry, fall back to a default, skip and log, or stop. Pick per error, and never silently swallow errors you don't understand.
    '''),
    sread('Result', [
        line('enum E: Error { case bad(String) }', ''),
        line('func parse(_ s: String) throws -> Int {', ''),
        line('    guard let n = Int(s) else { throw E.bad(s) }', ''),
        line('    return n', ''),
        line('}', ''),
        line('let results = ["58", "x"].map { s in Result { try parse(s) } }', '`Result { try ... }` captures either outcome.'),
        line('for r in results {', ''),
        line('    switch r {', ''),
        line('    case .success(let n): print("ok", n)', ''),
        line('    case .failure(let e): print("fail", e)', ''),
        line('    }', ''),
        line('}', ''),
    ], 'ok 58\nfail bad("x")'),
    teach('Retry', '''
        Some failures are temporary: retry a few times before giving up.
    '''),
    sread('Retry loop', [
        line('enum NetError: Error { case timeout }', ''),
        line('var attempts = 0', ''),
        line('func fetch() throws -> String {', ''),
        line('    attempts += 1', ''),
        line('    if attempts < 3 { throw NetError.timeout }', 'Fails twice, then works.'),
        line('    return "lap data"', ''),
        line('}', ''),
        line('var data: String?', ''),
        line('for _ in 1...5 {', ''),
        line('    if let d = try? fetch() { data = d; break }', ''),
        line('}', ''),
        line('print(data ?? "gave up", "after", attempts, "attempts")', ''),
    ], 'lap data after 3 attempts'),
    quiz(
        ('What does Result store?', ['A success value or a failure error', 'Both at once'], 0, ''),
        ('`try result.get()` does what?', ['Returns the value or throws the error', 'Always returns nil'], 0, ''),
    ),
    typealong('Batch import', '''
        ```
        imported 3, failed 1
        failed: row 3
        ```
    ''', ['sw.result', 'sw.throws', 'sw.closures'], [
        W('A throwing row parser', 'enum ImportError: Error { case badRow(Int) }\n\nfunc parseRow(_ i: Int, _ text: String) throws -> Int {\n    guard let v = Int(text) else { throw ImportError.badRow(i) }\n    return v\n}',
          [pattern('parse', r'func\s+parseRow', 'Write parseRow.')]),
        W('Map rows to Results and count outcomes', 'let rows = ["58", "61", "oops", "57"]\nlet results = rows.enumerated().map { i, t in Result { try parseRow(i + 1, t) } }\nvar ok = 0\nvar failures: [String] = []\nfor r in results {\n    switch r {\n    case .success: ok += 1\n    case .failure(ImportError.badRow(let i)): failures.append("row \\(i)")\n    case .failure: failures.append("unknown")\n    }\n}\nprint("imported \\(ok), failed \\(failures.count)")\nfor f in failures { print("failed: \\(f)") }',
          [out('import', 'imported 3, failed 1\nfailed: row 3')]),
    ]),
    assignment('Default on failure', '''
        Write `enum E: Error { case nope }` and a throwing `func parse(_ s: String) throws -> Int`. Store `Result { try parse("abc") }` in `let r`, then print `(try? r.get()) ?? 0`.
    ''', ['Prints `0`', 'Uses Result'],
        'enum E: Error {\n    case nope\n}\n\nfunc parse(_ s: String) throws -> Int {\n    guard let n = Int(s) else { throw E.nope }\n    return n\n}\n\nlet r = Result { try parse("abc") }\nprint((try? r.get()) ?? 0)', ['sw.result'],
        [out('Prints `0`', '0'), pattern('Uses Result', r'Result\s*\{', 'Use `Result { try ... }`.')], ['`get()` throws the stored error.']),
], [('When is Result useful?', 'When you need to store, pass around or collect outcomes instead of throwing immediately.')])
