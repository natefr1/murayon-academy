# Swift Module 10: SwiftUI views, layout and navigation.
MOD[0] = 'sw-m10'

CONCEPTS.update({
    'sw.views': 'SwiftUI views and modifiers',
    'sw.builders': 'result builders and stacks',
    'sw.navigation': 'navigation stacks and routes',
})

lesson(1, 'Views and modifiers', 18, ['sw.views'], [
    teach('Describing UI with values', MAC('''
        SwiftUI describes the screen as a tree of small **view structs**. Each has a `body` that returns other views:

        ```swift
        import SwiftUI

        struct LapRow: View {
            let lap: Int
            let seconds: Double
            var body: some View {
                Text("Lap \\(lap): \\(seconds, specifier: "%.1f")s")
                    .font(.headline)
                    .foregroundStyle(.orange)
                    .padding()
            }
        }
        ```

        **Modifiers** (`.font`, `.padding`) don't change a view: each returns a **new view** wrapping the old one, so order matters (`.padding().background(.red)` ≠ `.background(.red).padding()`). Views are cheap values that SwiftUI rebuilds whenever state changes.
    ''')),
    sread('How modifiers wrap', [
        line('protocol View { func render() -> String }', 'A tiny stand-in for SwiftUI\'s View protocol.'),
        line('struct Text: View {', ''),
        line('    let s: String', ''),
        line('    init(_ s: String) { self.s = s }', ''),
        line('    func render() -> String { s }', ''),
        line('}', ''),
        line('struct Padded<Content: View>: View {', 'A modifier is a view that wraps another view.'),
        line('    let content: Content', ''),
        line('    func render() -> String { "[ " + content.render() + " ]" }', ''),
        line('}', ''),
        line('extension View { func padding() -> Padded<Self> { Padded(content: self) } }', ''),
        line('print(Text("RX-7").padding().render())', ''),
        line('print(type(of: Text("RX-7").padding().padding()))', 'Each modifier adds a layer to the type.', ('What type is it?', ['`Padded<Padded<Text>>`', '`Text`'], 0, '')),
    ], '[ RX-7 ]\nPadded<Padded<Text>>'),
    teach('some View', '''
        `var body: some View` means "one specific view type, which the compiler knows but you don't have to spell out", because types like `Padded<Padded<Text>>` get long fast. That's an **opaque return type**.
    '''),
    sread('Opaque return types', [
        line('protocol Shape { func area() -> Double }', ''),
        line('struct Square: Shape { let side: Double; func area() -> Double { side * side } }', ''),
        line('func badge() -> some Shape { Square(side: 3) }', 'Callers only know "some Shape".'),
        line('print(badge().area())', ''),
    ], '9.0'),
    quiz(
        ('What does a SwiftUI modifier return?', ['A new view wrapping the old one', 'The same view, changed'], 0, ''),
        ('What does `some View` mean?', ['One concrete View type the compiler knows', 'Any view at runtime'], 0, ''),
    ),
    typealong('Mini view tree', '''
        ```
        ** Lap 3 **
        <orange>** Lap 3 **</orange>
        ```
    ''', ['sw.views', 'sw.protocols', 'sw.generics', 'sw.extensions'], [
        W('A View protocol and a Text view', 'protocol View {\n    func render() -> String\n}\n\nstruct Text: View {\n    let value: String\n    init(_ value: String) { self.value = value }\n    func render() -> String { value }\n}',
          [pattern('text', r'struct\s+Text\s*:\s*View', 'Conform Text to View.')]),
        W('Two modifier views: Bold and Colored', 'struct Bold<Content: View>: View {\n    let content: Content\n    func render() -> String { "** " + content.render() + " **" }\n}\n\nstruct Colored<Content: View>: View {\n    let content: Content\n    let color: String\n    func render() -> String { "<\\(color)>" + content.render() + "</\\(color)>" }\n}',
          [pattern('mods', r'struct\s+Colored\s*<\s*Content\s*:\s*View\s*>', 'Make Colored generic over Content.')]),
        W('Modifier methods in a View extension, then render', 'extension View {\n    func bold() -> Bold<Self> { Bold(content: self) }\n    func color(_ c: String) -> Colored<Self> { Colored(content: self, color: c) }\n}\n\nlet row = Text("Lap 3").bold()\nprint(row.render())\nprint(row.color("orange").render())',
          [out('render', '** Lap 3 **\n<orange>** Lap 3 **</orange>')]),
    ]),
    assignment('Uppercase modifier', '''
        Using a `View` protocol with `render() -> String` and a `Text` view, add a generic `Upper<Content: View>` modifier and an extension method `upper()`. Print `Text("drift").upper().render()`.
    ''', ['Prints `DRIFT`', 'Uses a generic modifier'],
        'protocol View {\n    func render() -> String\n}\n\nstruct Text: View {\n    let value: String\n    init(_ value: String) { self.value = value }\n    func render() -> String { value }\n}\n\nstruct Upper<Content: View>: View {\n    let content: Content\n    func render() -> String { content.render().uppercased() }\n}\n\nextension View {\n    func upper() -> Upper<Self> { Upper(content: self) }\n}\n\nprint(Text("drift").upper().render())', ['sw.views'],
        [out('Prints `DRIFT`', 'DRIFT'), pattern('Uses a generic modifier', r'struct\s+Upper\s*<', 'Make Upper generic.')], ['`uppercased()` on the content\'s render.']),
], [('Why are SwiftUI views structs?', 'They are cheap descriptions that SwiftUI recreates whenever state changes.')])

lesson(2, 'Stacks and result builders', 18, ['sw.builders'], [
    teach('Layout', MAC('''
        ```swift
        VStack(alignment: .leading, spacing: 8) {
            Text("RX-7 FC").font(.title)
            HStack {
                Text("255 hp")
                Spacer()                 // pushes siblings apart
                Text("2800 lb")
            }
            Image(systemName: "car.fill")
                .frame(width: 44, height: 44)
        }
        ```

        `VStack` (vertical), `HStack` (horizontal), `ZStack` (layered), `Spacer`, `.frame`, `List`, `Grid`, `LazyVStack` for long lists. The braces are a **result builder** (`@ViewBuilder`): each line becomes a child view, and plain `if` works inside.
    ''')),
    sread('Building your own builder', [
        line('@resultBuilder', 'Turns a block of expressions into one value.'),
        line('struct LinesBuilder {', ''),
        line('    static func buildBlock(_ parts: String...) -> [String] { parts }', 'Each line in the block becomes one part.'),
        line('}', ''),
        line('func vstack(@LinesBuilder _ content: () -> [String]) -> String {', ''),
        line('    content().joined(separator: "\\n")', ''),
        line('}', ''),
        line('print(vstack {', ''),
        line('    "RX-7 FC"', 'No commas, no array brackets: the builder collects them.'),
        line('    "255 hp"', ''),
        line('})', ''),
    ], 'RX-7 FC\n255 hp'),
    teach('if inside a builder', '''
        `buildOptional` and `buildEither` let `if` statements work inside the block, exactly how `@ViewBuilder` supports conditional views.
    '''),
    sread('Conditional lines', [
        line('@resultBuilder', ''),
        line('struct ListBuilder {', ''),
        line('    static func buildBlock(_ parts: [String]...) -> [String] { parts.flatMap { $0 } }', ''),
        line('    static func buildExpression(_ s: String) -> [String] { [s] }', 'Each String becomes a one-item array.'),
        line('    static func buildOptional(_ part: [String]?) -> [String] { part ?? [] }', 'Supports `if` without else.'),
        line('}', ''),
        line('func card(boosted: Bool, @ListBuilder _ content: (Bool) -> [String]) -> [String] { content(boosted) }', ''),
        line('let lines = card(boosted: true) { b in', ''),
        line('    "RX-7"', ''),
        line('    if b { "turbo: 14 psi" }', ''),
        line('}', ''),
        line('print(lines)', ''),
    ], '["RX-7", "turbo: 14 psi"]'),
    quiz(
        ('What powers SwiftUI\'s `VStack { ... }` syntax?', ['A result builder (@ViewBuilder)', 'An array literal'], 0, ''),
        ('What does `Spacer()` do in an HStack?', ['Takes up free space, pushing views apart', 'Adds a fixed gap'], 0, ''),
    ),
    typealong('Text layout engine', '''
        ```
        +----------+
        |RX-7      |
        |255 hp    |
        +----------+
        ```
    ''', ['sw.builders', 'sw.funcs', 'sw.closures'], [
        W('A result builder that collects lines', '@resultBuilder\nstruct Lines {\n    static func buildBlock(_ parts: String...) -> [String] { parts }\n}',
          [pattern('builder', r'@resultBuilder', 'Mark it @resultBuilder.')]),
        W('A `box(width:)` function that frames the lines', 'func box(width: Int, @Lines _ content: () -> [String]) -> String {\n    let edge = "+" + String(repeating: "-", count: width) + "+"\n    let rows = content().map { "|" + $0 + String(repeating: " ", count: max(0, width - $0.count)) + "|" }\n    return ([edge] + rows + [edge]).joined(separator: "\\n")\n}',
          [pattern('box', r'func\s+box\s*\(\s*width', 'Write box(width:).')], 'Padding each row to the width, like a fixed `.frame`.'),
        W('Lay out a card', 'print(box(width: 10) {\n    "RX-7"\n    "255 hp"\n})',
          [out('card', '+----------+\n|RX-7      |\n|255 hp    |\n+----------+')]),
    ]),
    assignment('Comma row', '''
        Write a result builder `Row` with `buildBlock(_ parts: String...) -> String` returning the parts joined by `" | "`, and `func hstack(@Row _ c: () -> String) -> String { c() }`. Print an hstack of `"255 hp"` and `"2800 lb"`.
    ''', ['Prints `255 hp | 2800 lb`', 'Uses @resultBuilder'],
        '@resultBuilder\nstruct Row {\n    static func buildBlock(_ parts: String...) -> String {\n        parts.joined(separator: " | ")\n    }\n}\n\nfunc hstack(@Row _ c: () -> String) -> String {\n    c()\n}\n\nprint(hstack {\n    "255 hp"\n    "2800 lb"\n})', ['sw.builders'],
        [out('Prints `255 hp | 2800 lb`', '255 hp | 2800 lb'), pattern('Uses @resultBuilder', r'@resultBuilder', 'Declare a result builder.')], ['buildBlock can return any type.']),
], [('What is a result builder?', 'A type that turns a block of statements into one value; SwiftUI uses @ViewBuilder.')])

lesson(3, 'Navigation', 15, ['sw.navigation'], [
    teach('NavigationStack', MAC('''
        ```swift
        enum Route: Hashable { case car(String), settings }

        struct ContentView: View {
            @State private var path: [Route] = []
            var body: some View {
                NavigationStack(path: $path) {
                    List(["RX-7", "Miata"], id: \\.self) { name in
                        NavigationLink(name, value: Route.car(name))
                    }
                    .navigationDestination(for: Route.self) { route in
                        switch route {
                        case .car(let name): Text(name)
                        case .settings: Text("Settings")
                        }
                    }
                }
            }
        }
        ```

        The **path** is plain data: an array of routes. Push by appending, pop with `removeLast()`, jump home with `removeAll()`. Data-driven navigation makes deep links and tests easy. `TabView` and `.sheet` cover tabs and modals.
    ''')),
    sread('Navigation as data', [
        line('enum Route: Hashable { case car(String), parts(String), settings }', ''),
        line('var path: [Route] = []', 'What NavigationStack(path:) binds to.'),
        line('path.append(.car("RX-7"))', 'Tap a car.'),
        line('path.append(.parts("RX-7"))', 'Tap "parts".'),
        line('print(path.count, path.last == .parts("RX-7"))', ''),
        line('path.removeLast()', 'Back button.'),
        line('print(path == [.car("RX-7")])', '', ('What screen is showing?', ['The RX-7 detail', 'Home'], 0, '')),
    ], '2 true\ntrue'),
    teach('Deep links', '''
        A URL like `garage://car/RX-7/parts` can be parsed straight into a path, and the whole stack appears at once.
    '''),
    sread('Parsing a deep link', [
        line('enum Route: Equatable { case car(String), parts(String) }', ''),
        line('func routes(for link: String) -> [Route] {', ''),
        line('    let parts = link.split(separator: "/").map(String.init)', '`garage:`, `car`, `RX-7`, `parts`'),
        line('    guard parts.count >= 3, parts[1] == "car" else { return [] }', ''),
        line('    var path = [Route.car(parts[2])]', ''),
        line('    if parts.count > 3 && parts[3] == "parts" { path.append(.parts(parts[2])) }', ''),
        line('    return path', ''),
        line('}', ''),
        line('print(routes(for: "garage://car/RX-7/parts").count, routes(for: "garage://home").count)', ''),
    ], '2 0'),
    quiz(
        ('What is a NavigationStack path?', ['An array of route values', 'A list of view controllers'], 0, ''),
        ('How do you go back one screen?', ['path.removeLast()', 'path.append(nil)'], 0, ''),
    ),
    typealong('Router', '''
        ```
        home > RX-7 > settings
        home > RX-7
        home
        ```
    ''', ['sw.navigation', 'sw.enums', 'sw.structs'], [
        W('A Route enum with a title', 'enum Route: Hashable {\n    case car(String)\n    case settings\n\n    var title: String {\n        switch self {\n        case .car(let name): return name\n        case .settings: return "settings"\n        }\n    }\n}',
          [pattern('route', r'enum\s+Route\s*:\s*Hashable', 'Make routes Hashable.')]),
        W('A Router struct with push, pop and a breadcrumb', 'struct Router {\n    private(set) var path: [Route] = []\n    mutating func push(_ r: Route) { path.append(r) }\n    mutating func pop() { if !path.isEmpty { path.removeLast() } }\n    var breadcrumb: String { (["home"] + path.map { $0.title }).joined(separator: " > ") }\n}',
          [pattern('router', r'struct\s+Router', 'Write the Router.')]),
        W('Navigate in, then back out', 'var router = Router()\nrouter.push(.car("RX-7"))\nrouter.push(.settings)\nprint(router.breadcrumb)\nrouter.pop()\nprint(router.breadcrumb)\nrouter.pop()\nprint(router.breadcrumb)',
          [out('crumbs', 'home > RX-7 > settings\nhome > RX-7\nhome')]),
    ]),
    assignment('Pop to root', '''
        Make `var path = ["list", "detail", "parts"]`, call `path.removeAll()`, and print `path.isEmpty`.
    ''', ['Prints `true`'],
        'var path = ["list", "detail", "parts"]\npath.removeAll()\nprint(path.isEmpty)', ['sw.navigation'],
        [out('Prints `true`', 'true')], ['removeAll empties the stack.']),
], [('Why drive navigation from data?', 'Deep links, restoration and tests just set the path array.')])
