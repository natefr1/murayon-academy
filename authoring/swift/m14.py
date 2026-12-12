# Swift Module 14: networking.
MOD[0] = 'sw-m14'

CONCEPTS.update({
    'sw.urls': 'URLs, URLComponents and requests',
    'sw.decoding': 'decoding JSON APIs',
    'sw.api-client': 'API clients and HTTP errors',
})

lesson(1, 'URLs and requests', 15, ['sw.urls'], [
    teach('URLSession', '''
        ```swift
        import Foundation

        let url = URL(string: "https://api.tms.dev/parts?make=mazda")!
        let (data, response) = try await URLSession.shared.data(from: url)
        guard let http = response as? HTTPURLResponse, http.statusCode == 200 else { throw APIError.badStatus }
        ```

        For POSTs build a `URLRequest`: set `httpMethod`, headers (`Content-Type: application/json`) and `httpBody`. iOS requires HTTPS by default (App Transport Security).

        Never glue query strings together by hand: user text with spaces or `&` breaks the URL. Use `URLComponents`.
    '''),
    sread('URLComponents', [
        line('import Foundation', ''),
        line('var c = URLComponents()', ''),
        line('c.scheme = "https"', ''),
        line('c.host = "api.tms.dev"', ''),
        line('c.path = "/parts"', ''),
        line('c.queryItems = [URLQueryItem(name: "make", value: "mazda"), URLQueryItem(name: "q", value: "rx 7")]', ''),
        line('print(c.url!.absoluteString)', 'The space is percent-encoded for you.', ('How is the space encoded?', ['`%20`', 'Left as a space'], 0, '')),
    ], 'https://api.tms.dev/parts?make=mazda&q=rx%207'),
    teach('Building a request', '''
        A `URLRequest` carries method, headers and body. You can build and inspect it without sending anything.
    '''),
    sread('A POST request', [
        line('import Foundation', ''),
        line('#if canImport(FoundationNetworking)', 'On Windows and Linux, URLRequest and URLSession live in FoundationNetworking.'),
        line('import FoundationNetworking', ''),
        line('#endif', ''),
        line('var req = URLRequest(url: URL(string: "https://api.tms.dev/orders")!)', ''),
        line('req.httpMethod = "POST"', ''),
        line('req.setValue("application/json", forHTTPHeaderField: "Content-Type")', ''),
        line('req.httpBody = #"{"part":"plugs","qty":4}"#.data(using: .utf8)', ''),
        line('print(req.httpMethod!, req.url!.path, req.value(forHTTPHeaderField: "Content-Type")!, req.httpBody!.count)', ''),
    ], 'POST /orders application/json 24'),
    quiz(
        ('Why use URLComponents?', ['It encodes query values correctly', 'It is faster'], 0, ''),
        ('Which protocol does iOS require by default?', ['HTTPS', 'HTTP'], 0, ''),
    ),
    typealong('Search URL builder', '''
        ```
        https://api.tms.dev/search?q=13b%20rotor&limit=5
        ```
    ''', ['sw.urls', 'sw.funcs'], [
        W('A function that builds a search URL', 'import Foundation\n\nfunc searchURL(query: String, limit: Int) -> URL {\n    var c = URLComponents()\n    c.scheme = "https"\n    c.host = "api.tms.dev"\n    c.path = "/search"\n    c.queryItems = [URLQueryItem(name: "q", value: query), URLQueryItem(name: "limit", value: String(limit))]\n    return c.url!\n}',
          [pattern('fn', r'func\s+searchURL', 'Write searchURL.')]),
        W('Print one', 'print(searchURL(query: "13b rotor", limit: 5).absoluteString)', [out('url', 'https://api.tms.dev/search?q=13b%20rotor&limit=5')]),
    ]),
    assignment('Host and path', '''
        Parse `URL(string: "https://murayon.dev/academy/swift")!` and print its host and path separated by a space.
    ''', ['Prints `murayon.dev /academy/swift`'],
        'import Foundation\n\nlet url = URL(string: "https://murayon.dev/academy/swift")!\nprint(url.host!, url.path)', ['sw.urls'],
        [out('Prints `murayon.dev /academy/swift`', 'murayon.dev /academy/swift')], ['`url.host` is optional.']),
], [('What does URLComponents do for you?', 'Builds URLs with correctly encoded paths and query items.')])

lesson(2, 'Decoding JSON APIs', 18, ['sw.decoding'], [
    teach('Matching the server\'s JSON', '''
        APIs rarely match Swift naming. Options:

        - `decoder.keyDecodingStrategy = .convertFromSnakeCase` turns `top_speed` into `topSpeed`
        - `CodingKeys` maps names explicitly
        - Optional properties for fields that may be missing
        - Nested types for nested objects

        Decode only what you need: extra JSON fields are ignored.
    '''),
    sread('snake_case and nesting', [
        line('import Foundation', ''),
        line('struct Part: Decodable {', ''),
        line('    let partNumber: String', ''),
        line('    let priceCents: Int', ''),
        line('    let supplier: Supplier', ''),
        line('    struct Supplier: Decodable { let name: String }', 'A nested type for the nested object.'),
        line('}', ''),
        line('let json = #"{"part_number": "N3H1-10-100", "price_cents": 12999, "supplier": {"name": "TMS"}, "extra": true}"#', '`extra` is ignored.'),
        line('let decoder = JSONDecoder()', ''),
        line('decoder.keyDecodingStrategy = .convertFromSnakeCase', ''),
        line('let p = try! decoder.decode(Part.self, from: Data(json.utf8))', ''),
        line('print(p.partNumber, p.priceCents, p.supplier.name)', ''),
    ], 'N3H1-10-100 12999 TMS'),
    teach('CodingKeys', '''
        When names differ in other ways, list them in a `CodingKeys` enum.
    '''),
    sread('Custom keys', [
        line('import Foundation', ''),
        line('struct Lap: Decodable {', ''),
        line('    let number: Int', ''),
        line('    let time: Double', ''),
        line('    enum CodingKeys: String, CodingKey {', ''),
        line('        case number = "lap"', 'JSON "lap" → number.'),
        line('        case time = "t"', ''),
        line('    }', ''),
        line('}', ''),
        line('let laps = try! JSONDecoder().decode([Lap].self, from: Data(#"[{"lap":1,"t":58.2},{"lap":2,"t":57.9}]"#.utf8))', 'Decode an array directly.'),
        line('print(laps.map(\\.time), laps.last!.number)', ''),
    ], '[58.2, 57.9] 2'),
    quiz(
        ('What does `.convertFromSnakeCase` do?', ['Maps `top_speed` to `topSpeed`', 'Lowercases keys'], 0, ''),
        ('What happens to JSON fields your struct doesn\'t declare?', ['They are ignored', 'Decoding fails'], 0, ''),
    ),
    typealong('Parts feed', '''
        ```
        2 parts, 1 in stock
        Coilovers $899.00
        ```
    ''', ['sw.decoding', 'sw.codable', 'sw.optionals'], [
        W('A Decodable Part with an optional stock count', 'import Foundation\n\nstruct Part: Decodable {\n    let name: String\n    let priceCents: Int\n    let stock: Int?\n}',
          [pattern('part', r'let\s+stock\s*:\s*Int\?', 'stock may be missing: make it optional.')]),
        W('Decode the feed with snake_case conversion', 'let feed = #"[{"name":"Coilovers","price_cents":89900,"stock":3},{"name":"Big turbo","price_cents":250000}]"#\nlet decoder = JSONDecoder()\ndecoder.keyDecodingStrategy = .convertFromSnakeCase\nlet parts = try! decoder.decode([Part].self, from: Data(feed.utf8))\nlet inStock = parts.filter { ($0.stock ?? 0) > 0 }\nprint("\\(parts.count) parts, \\(inStock.count) in stock")',
          [out('feed', '2 parts, 1 in stock')]),
        W('Format the first price as dollars', 'let p = parts[0]\nlet cents = p.priceCents % 100\nprint("\\(p.name) $\\(p.priceCents / 100).\\(cents < 10 ? "0" : "")\\(cents)")',
          [out('price', '2 parts, 1 in stock\nCoilovers $899.00')], 'Integer cents avoid floating-point money errors.'),
    ]),
    assignment('Decode a driver', '''
        Decode `{"first_name":"Ava","car_number":7}` into `struct Driver: Decodable { let firstName: String; let carNumber: Int }` with `.convertFromSnakeCase` and print `Ava #7`.
    ''', ['Prints `Ava #7`', 'Uses convertFromSnakeCase'],
        'import Foundation\n\nstruct Driver: Decodable {\n    let firstName: String\n    let carNumber: Int\n}\n\nlet decoder = JSONDecoder()\ndecoder.keyDecodingStrategy = .convertFromSnakeCase\nlet d = try! decoder.decode(Driver.self, from: Data(#"{"first_name":"Ava","car_number":7}"#.utf8))\nprint("\\(d.firstName) #\\(d.carNumber)")', ['sw.decoding'],
        [out('Prints `Ava #7`', 'Ava #7'), pattern('Uses convertFromSnakeCase', r'convertFromSnakeCase', 'Set the key strategy.')], ['Set the strategy before decoding.']),
], [('Two ways to map JSON names?', 'keyDecodingStrategy (e.g. convertFromSnakeCase) or explicit CodingKeys.')])

lesson(3, 'API clients', 18, ['sw.api-client'], [
    teach('One place for networking', '''
        Wrap networking in a client type with typed errors, and hide the transport behind a protocol so tests and previews can use fake data:

        ```swift
        protocol Transport {
            func get(_ path: String) async throws -> (Int, Data)   // status, body
        }

        struct PartsAPI {
            let transport: Transport
            func parts() async throws -> [Part] {
                let (status, data) = try await transport.get("/parts")
                guard (200..<300).contains(status) else { throw APIError.status(status) }
                return try JSONDecoder().decode([Part].self, from: data)
            }
        }
        ```

        The real `Transport` uses URLSession; the fake returns canned JSON.
    '''),
    sread('Mapping status codes', [
        line('enum APIError: Error, Equatable { case unauthorized, notFound, server(Int), other(Int) }', ''),
        line('func check(_ status: Int) -> APIError? {', ''),
        line('    switch status {', ''),
        line('    case 200..<300: return nil', ''),
        line('    case 401: return .unauthorized', ''),
        line('    case 404: return .notFound', ''),
        line('    case 500..<600: return .server(status)', ''),
        line('    default: return .other(status)', ''),
        line('    }', ''),
        line('}', ''),
        line('print([200, 401, 404, 503].map { check($0) == nil ? "ok" : "\\(check($0)!)" })', ''),
    ], '["ok", "unauthorized", "notFound", "server(503)"]'),
    teach('Fakes for testing', '''
        A fake transport makes the client run instantly and deterministically, with no network at all.
    '''),
    sread('A fake transport', [
        line('import Foundation', ''),
        line('protocol Transport { func get(_ path: String) async throws -> (Int, Data) }', ''),
        line('struct FakeTransport: Transport {', ''),
        line('    let routes: [String: (Int, String)]', ''),
        line('    func get(_ path: String) async throws -> (Int, Data) {', ''),
        line('        let (status, body) = routes[path] ?? (404, "")', ''),
        line('        return (status, Data(body.utf8))', ''),
        line('    }', ''),
        line('}', ''),
        line('let fake = FakeTransport(routes: ["/ping": (200, "pong")])', ''),
        line('let (s1, d1) = try! await fake.get("/ping")', ''),
        line('let (s2, _) = try! await fake.get("/nope")', ''),
        line('print(s1, String(decoding: d1, as: UTF8.self), s2)', ''),
    ], '200 pong 404'),
    quiz(
        ('Why put the transport behind a protocol?', ['So tests can use a fake without the network', 'For speed'], 0, ''),
        ('Which status range means success?', ['200..<300', '100..<200'], 0, ''),
    ),
    typealong('Parts client', '''
        ```
        2 parts
        error: unauthorized
        ```
    ''', ['sw.api-client', 'sw.decoding', 'sw.async', 'sw.protocols'], [
        W('Transport protocol, a fake, and an error type', 'import Foundation\n\nprotocol Transport {\n    func get(_ path: String) async throws -> (Int, Data)\n}\n\nstruct Fake: Transport {\n    let status: Int\n    let body: String\n    func get(_ path: String) async throws -> (Int, Data) { (status, Data(body.utf8)) }\n}\n\nenum APIError: Error {\n    case unauthorized\n    case status(Int)\n}',
          [pattern('proto', r'protocol\s+Transport', 'Declare Transport.')]),
        W('A PartsAPI client that checks status then decodes', 'struct Part: Decodable {\n    let name: String\n}\n\nstruct PartsAPI {\n    let transport: Transport\n    func parts() async throws -> [Part] {\n        let (status, data) = try await transport.get("/parts")\n        if status == 401 { throw APIError.unauthorized }\n        guard (200..<300).contains(status) else { throw APIError.status(status) }\n        return try JSONDecoder().decode([Part].self, from: data)\n    }\n}',
          [pattern('client', r'struct\s+PartsAPI', 'Write the client.')]),
        W('Call it with a good and a 401 fake', 'for fake in [Fake(status: 200, body: #"[{"name":"plugs"},{"name":"filter"}]"#), Fake(status: 401, body: "")] {\n    do {\n        let parts = try await PartsAPI(transport: fake).parts()\n        print("\\(parts.count) parts")\n    } catch {\n        print("error: \\(error)")\n    }\n}',
          [out('client', '2 parts\nerror: unauthorized')]),
    ]),
    assignment('Retryable?', '''
        Write `func retryable(_ status: Int) -> Bool` returning true for 429 and any 5xx. Print the results for 200, 429 and 503 on one line.
    ''', ['Prints `false true true`'],
        'func retryable(_ status: Int) -> Bool {\n    status == 429 || (500..<600).contains(status)\n}\n\nprint(retryable(200), retryable(429), retryable(503))', ['sw.api-client'],
        [out('Prints `false true true`', 'false true true')], ['429 means "too many requests".']),
], [('Why wrap networking in a client type?', 'One place for errors, decoding and auth, and easy to fake in tests.')])
