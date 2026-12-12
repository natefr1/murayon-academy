# Swift Module 16: UIKit interoperability.
MOD[0] = 'sw-m16'

CONCEPTS.update({
    'sw.delegates': 'the delegate pattern',
    'sw.datasource': 'data sources and cell reuse',
    'sw.bridging': 'bridging UIKit into SwiftUI with coordinators',
})

lesson(1, 'Delegates', 15, ['sw.delegates'], [
    teach('How UIKit talks back', MAC('''
        UIKit (the older, still-everywhere UI framework) reports events through **delegates**: an object you hand to a control, which it calls at the right moments.

        ```swift
        final class SearchVC: UIViewController, UITextFieldDelegate {
            let field = UITextField()
            override func viewDidLoad() {
                super.viewDidLoad()
                field.delegate = self
            }
            func textFieldShouldReturn(_ tf: UITextField) -> Bool {
                search(tf.text ?? "")
                return true
            }
        }
        ```

        The control holds its delegate **weakly** (otherwise view controller → field → delegate → view controller is a cycle), so delegate protocols are class-only (`AnyObject`).
    ''')),
    sread('A delegate protocol', [
        line('protocol TimerDelegate: AnyObject {', '`AnyObject`: only classes can conform, so `weak` works.'),
        line('    func timer(_ t: LapTimer, didFinishLap seconds: Int)', ''),
        line('}', ''),
        line('final class LapTimer {', ''),
        line('    weak var delegate: TimerDelegate?', ''),
        line('    func finish(_ s: Int) { delegate?.timer(self, didFinishLap: s) }', ''),
        line('}', ''),
        line('final class Dashboard: TimerDelegate {', ''),
        line('    func timer(_ t: LapTimer, didFinishLap seconds: Int) { print("dash shows \\(seconds)s") }', ''),
        line('}', ''),
        line('let timer = LapTimer()', ''),
        line('let dash = Dashboard()', ''),
        line('timer.delegate = dash', ''),
        line('timer.finish(58)', ''),
    ], 'dash shows 58s'),
    teach('Should / did / will', '''
        Delegate methods follow naming conventions: `should…` asks permission (returns Bool), `will…` is about to happen, `did…` already happened.
    '''),
    sread('Asking the delegate', [
        line('protocol FieldDelegate: AnyObject { func shouldAccept(_ text: String) -> Bool }', ''),
        line('final class Field {', ''),
        line('    weak var delegate: FieldDelegate?', ''),
        line('    var text = ""', ''),
        line('    func enter(_ s: String) { if delegate?.shouldAccept(s) ?? true { text = s } }', 'No delegate: accept by default.'),
        line('}', ''),
        line('final class DigitsOnly: FieldDelegate {', ''),
        line('    func shouldAccept(_ text: String) -> Bool { Int(text) != nil }', ''),
        line('}', ''),
        line('let f = Field(); let rule = DigitsOnly(); f.delegate = rule', ''),
        line('f.enter("7200"); f.enter("fast")', ''),
        line('print(f.text)', '', ('What prints?', ['`7200`', '`fast`'], 0, '')),
    ], '7200'),
    quiz(
        ('Why are delegates usually weak?', ['To avoid retain cycles', 'For speed'], 0, ''),
        ('A `should…` delegate method usually returns...', ['A Bool permission', 'Nothing'], 0, ''),
    ),
    typealong('Download delegate', '''
        ```
        progress 50%
        progress 100%
        finished parts.json
        ```
    ''', ['sw.delegates', 'sw.weak', 'sw.protocols'], [
        W('A class-only delegate protocol', 'protocol DownloadDelegate: AnyObject {\n    func progress(_ percent: Int)\n    func finished(_ file: String)\n}',
          [pattern('proto', r'protocol\s+DownloadDelegate\s*:\s*AnyObject', 'Make it class-only.')]),
        W('A Downloader that reports to a weak delegate', 'final class Downloader {\n    weak var delegate: DownloadDelegate?\n    func run(_ file: String) {\n        for p in [50, 100] { delegate?.progress(p) }\n        delegate?.finished(file)\n    }\n}',
          [pattern('weak', r'weak\s+var\s+delegate', 'Hold the delegate weakly.')]),
        W('A screen that conforms, then run', 'final class Screen: DownloadDelegate {\n    func progress(_ percent: Int) { print("progress \\(percent)%") }\n    func finished(_ file: String) { print("finished \\(file)") }\n}\n\nlet screen = Screen()\nlet downloader = Downloader()\ndownloader.delegate = screen\ndownloader.run("parts.json")',
          [out('dl', 'progress 50%\nprogress 100%\nfinished parts.json')]),
    ]),
    assignment('No delegate, no crash', '''
        With `protocol Ping: AnyObject { func ping() }` and `final class Source { weak var delegate: Ping?; func fire() { delegate?.ping() } }`, call `fire()` with no delegate set, then print `safe`.
    ''', ['Prints `safe`'],
        'protocol Ping: AnyObject {\n    func ping()\n}\n\nfinal class Source {\n    weak var delegate: Ping?\n    func fire() { delegate?.ping() }\n}\n\nSource().fire()\nprint("safe")', ['sw.delegates'],
        [out('Prints `safe`', 'safe')], ['Optional chaining does nothing when nil.']),
], [('What is the delegate pattern?', 'An object hands event callbacks to another object that conforms to a protocol, held weakly.')])

lesson(2, 'Data sources and reuse', 15, ['sw.datasource'], [
    teach('Tables ask for cells', MAC('''
        `UITableView` doesn't own your data. It asks a **data source**: "how many rows?", "give me the cell for row 7". Cells are **reused**: only enough for the screen exist, and scrolling recycles them.

        ```swift
        func tableView(_ tv: UITableView, numberOfRowsInSection s: Int) -> Int { cars.count }
        func tableView(_ tv: UITableView, cellForRowAt ip: IndexPath) -> UITableViewCell {
            let cell = tv.dequeueReusableCell(withIdentifier: "car", for: ip)
            cell.textLabel?.text = cars[ip.row]
            return cell
        }
        ```

        Because cells are reused, always reset every field you set: stale data from a previous row is a classic bug. Modern code uses diffable data sources.
    ''')),
    sread('A data source protocol', [
        line('protocol ListDataSource { func count() -> Int; func title(at row: Int) -> String }', ''),
        line('struct Cars: ListDataSource {', ''),
        line('    let names: [String]', ''),
        line('    func count() -> Int { names.count }', ''),
        line('    func title(at row: Int) -> String { "\\(row + 1). \\(names[row])" }', ''),
        line('}', ''),
        line('func render(_ ds: ListDataSource) { for r in 0..<ds.count() { print(ds.title(at: r)) } }', 'The "table" only asks questions.'),
        line('render(Cars(names: ["RX-7", "Miata"]))', ''),
    ], '1. RX-7\n2. Miata'),
    teach('Reuse', '''
        A pool of cells recycled as rows scroll past: 1000 rows, a handful of cell objects.
    '''),
    sread('Reuse pool', [
        line('final class Cell { var text = "" }', ''),
        line('var pool: [Cell] = []', ''),
        line('var created = 0', ''),
        line('func dequeue() -> Cell {', ''),
        line('    if let c = pool.popLast() { return c }', ''),
        line('    created += 1', ''),
        line('    return Cell()', ''),
        line('}', ''),
        line('var visible: [Cell] = []', ''),
        line('for row in 0..<1000 {', ''),
        line('    let c = dequeue(); c.text = "row \\(row)"; visible.append(c)', ''),
        line('    if visible.count > 8 { pool.append(visible.removeFirst()) }', 'Scrolled off-screen: back to the pool.'),
        line('}', ''),
        line('print(created, "cells for 1000 rows")', ''),
    ], '9 cells for 1000 rows'),
    quiz(
        ('Who owns the data shown in a UITableView?', ['Your data source', 'The table'], 0, ''),
        ('Why reset every field when configuring a reused cell?', ['It may still show an old row\'s data', 'For speed'], 0, ''),
    ),
    typealong('Sectioned parts list', '''
        ```
        [engine]
          turbo
          plugs
        [brakes]
          pads
        ```
    ''', ['sw.datasource', 'sw.protocols', 'sw.loops'], [
        W('A sectioned data source protocol', 'protocol SectionedSource {\n    var sectionCount: Int { get }\n    func header(_ section: Int) -> String\n    func rows(in section: Int) -> [String]\n}',
          [pattern('proto', r'protocol\s+SectionedSource', 'Declare the protocol.')]),
        W('A conforming catalog', 'struct Catalog: SectionedSource {\n    let sections: [(String, [String])]\n    var sectionCount: Int { sections.count }\n    func header(_ s: Int) -> String { sections[s].0 }\n    func rows(in s: Int) -> [String] { sections[s].1 }\n}',
          [pattern('cat', r'struct\s+Catalog\s*:\s*SectionedSource', 'Conform Catalog.')]),
        W('A "table" that renders any SectionedSource', 'func render(_ ds: SectionedSource) {\n    for s in 0..<ds.sectionCount {\n        print("[\\(ds.header(s))]")\n        for row in ds.rows(in: s) { print("  \\(row)") }\n    }\n}\n\nrender(Catalog(sections: [("engine", ["turbo", "plugs"]), ("brakes", ["pads"])]))',
          [out('table', '[engine]\n  turbo\n  plugs\n[brakes]\n  pads')]),
    ]),
    assignment('Row count', '''
        Write `struct Laps { let times: [Int]; func numberOfRows() -> Int }` and print the row count for `[58, 61, 57, 59]`.
    ''', ['Prints `4`'],
        'struct Laps {\n    let times: [Int]\n    func numberOfRows() -> Int { times.count }\n}\n\nprint(Laps(times: [58, 61, 57, 59]).numberOfRows())', ['sw.datasource'],
        [out('Prints `4`', '4')], ['Return the array count.']),
], [('What is cell reuse?', 'Recycling the few cell objects that fit on screen instead of creating one per row.')])

lesson(3, 'UIKit inside SwiftUI', 18, ['sw.bridging'], [
    teach('UIViewRepresentable', MAC('''
        To use a UIKit view (a map, a camera preview, a legacy screen) inside SwiftUI:

        ```swift
        struct SearchField: UIViewRepresentable {
            @Binding var text: String

            func makeUIView(context: Context) -> UITextField {
                let tf = UITextField()
                tf.delegate = context.coordinator
                return tf
            }
            func updateUIView(_ tf: UITextField, context: Context) { tf.text = text }
            func makeCoordinator() -> Coordinator { Coordinator(text: $text) }

            final class Coordinator: NSObject, UITextFieldDelegate {
                var text: Binding<String>
                init(text: Binding<String>) { self.text = text }
                func textFieldDidChangeSelection(_ tf: UITextField) { text.wrappedValue = tf.text ?? "" }
            }
        }
        ```

        The **Coordinator** is the UIKit delegate and pushes changes back into SwiftUI state through a binding. `UIHostingController` goes the other way: SwiftUI inside UIKit.
    ''')),
    sread('A coordinator in miniature', [
        line('protocol SliderDelegate: AnyObject { func valueChanged(_ v: Int) }', 'The "UIKit" side.'),
        line('final class Slider { weak var delegate: SliderDelegate?; func drag(to v: Int) { delegate?.valueChanged(v) } }', ''),
        line('final class Coordinator: SliderDelegate {', 'Translates delegate calls into a closure.'),
        line('    let onChange: (Int) -> Void', ''),
        line('    init(onChange: @escaping (Int) -> Void) { self.onChange = onChange }', ''),
        line('    func valueChanged(_ v: Int) { onChange(v) }', ''),
        line('}', ''),
        line('var boost = 10', 'The "SwiftUI state".'),
        line('let slider = Slider()', ''),
        line('let coordinator = Coordinator { boost = $0 }', ''),
        line('slider.delegate = coordinator', ''),
        line('slider.drag(to: 14)', ''),
        line('print(boost)', ''),
    ], '14'),
    teach('Target-action', '''
        Older UIKit controls use **target-action** (`button.addTarget(self, action: #selector(tapped), for: .touchUpInside)`). Modern UIKit also accepts closures via `UIAction`, which is the same idea: register a callback for an event.
    '''),
    sread('Events to closures', [
        line('enum Event: Hashable { case tap, longPress }', ''),
        line('final class Button {', ''),
        line('    private var actions: [Event: [() -> Void]] = [:]', ''),
        line('    func add(_ e: Event, _ f: @escaping () -> Void) { actions[e, default: []].append(f) }', ''),
        line('    func send(_ e: Event) { actions[e]?.forEach { $0() } }', ''),
        line('}', ''),
        line('let b = Button()', ''),
        line('b.add(.tap) { print("start timer") }', ''),
        line('b.add(.longPress) { print("reset") }', ''),
        line('b.send(.tap); b.send(.longPress); b.send(.tap)', ''),
    ], 'start timer\nreset\nstart timer'),
    quiz(
        ('What does a UIViewRepresentable\'s Coordinator usually do?', ['Acts as the UIKit delegate and updates SwiftUI state', 'Draws the view'], 0, ''),
        ('How do you put SwiftUI inside UIKit?', ['UIHostingController', 'UIViewRepresentable'], 0, ''),
    ),
    typealong('Map bridge', '''
        ```
        map moved to 29.76, -95.37
        state: 29.76, -95.37
        ```
    ''', ['sw.bridging', 'sw.delegates', 'sw.closures'], [
        W('A "UIKit" map with a delegate', 'protocol MapDelegate: AnyObject {\n    func regionChanged(lat: Double, lon: Double)\n}\n\nfinal class MapView {\n    weak var delegate: MapDelegate?\n    func pan(lat: Double, lon: Double) {\n        print("map moved to \\(lat), \\(lon)")\n        delegate?.regionChanged(lat: lat, lon: lon)\n    }\n}',
          [pattern('map', r'final\s+class\s+MapView', 'Write MapView.')]),
        W('A Coordinator that forwards into state through a closure', 'final class MapCoordinator: MapDelegate {\n    let update: (Double, Double) -> Void\n    init(update: @escaping (Double, Double) -> Void) { self.update = update }\n    func regionChanged(lat: Double, lon: Double) { update(lat, lon) }\n}',
          [pattern('coord', r'class\s+MapCoordinator\s*:\s*MapDelegate', 'Conform to MapDelegate.')]),
        W('Wire them up and pan', 'var center = (lat: 0.0, lon: 0.0)\nlet map = MapView()\nlet coordinator = MapCoordinator { center = ($0, $1) }\nmap.delegate = coordinator\nmap.pan(lat: 29.76, lon: -95.37)\nprint("state: \\(center.lat), \\(center.lon)")',
          [out('bridge', 'map moved to 29.76, -95.37\nstate: 29.76, -95.37')]),
    ]),
    assignment('Closure button', '''
        Write `final class Button { var onTap: (() -> Void)?; func tap() { onTap?() } }`. Set `onTap` to increment a `var taps = 0`, tap three times, print `taps`.
    ''', ['Prints `3`'],
        'final class Button {\n    var onTap: (() -> Void)?\n    func tap() { onTap?() }\n}\n\nvar taps = 0\nlet button = Button()\nbutton.onTap = { taps += 1 }\nfor _ in 1...3 { button.tap() }\nprint(taps)', ['sw.bridging'],
        [out('Prints `3`', '3')], ['`onTap?()` calls it if set.']),
], [('How does UIKit get into SwiftUI?', 'UIViewRepresentable / UIViewControllerRepresentable with a Coordinator for delegate callbacks.')])
