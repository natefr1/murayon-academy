# Swift Module 15: advanced interfaces.
MOD[0] = 'sw-m15'

CONCEPTS.update({
    'sw.animation': 'animation and easing',
    'sw.gestures': 'gestures as state machines',
    'sw.a11y-layout': 'accessibility and adaptive layout',
})

lesson(1, 'Animation', 15, ['sw.animation'], [
    teach('Animating state changes', MAC('''
        In SwiftUI you animate **state**, not views:

        ```swift
        @State private var expanded = false

        Button("Specs") {
            withAnimation(.easeInOut(duration: 0.3)) { expanded.toggle() }
        }
        .scaleEffect(expanded ? 1.2 : 1.0)
        ```

        SwiftUI interpolates every animatable value between the old and new state. An **easing curve** maps time (0→1) to progress (0→1): linear, ease-in, ease-out, ease-in-out, spring. Use motion to explain changes, and respect Reduce Motion.
    ''')),
    sread('Easing curves', [
        line('func linear(_ t: Double) -> Double { t }', ''),
        line('func pow3(_ x: Double) -> Double { x * x * x }', ''),
        line('func easeInOut(_ t: Double) -> Double {', 'Cubic ease-in-out.'),
        line('    t < 0.5 ? 4 * t * t * t : 1 - pow3(-2 * t + 2) / 2', ''),
        line('}', ''),
        line('for t in [0.25, 0.5, 0.75] { print(t, linear(t), easeInOut(t)) }', 'Slow start, fast middle, slow end.'),
    ], '0.25 0.25 0.0625\n0.5 0.5 0.5\n0.75 0.75 0.9375'),
    teach('Interpolation', '''
        Every animated value is `start + (end - start) * curve(t)`.
    '''),
    sread('Moving a gauge needle', [
        line('func lerp(_ a: Double, _ b: Double, _ p: Double) -> Double { a + (b - a) * p }', ''),
        line('func ease(_ t: Double) -> Double { t < 0.5 ? 4 * t * t * t : 1 - (2 - 2 * t) * (2 - 2 * t) * (2 - 2 * t) / 2 }', ''),
        line('let frames = [0.0, 0.25, 0.5, 0.75, 1.0].map { lerp(0, 200, ease($0)) }', 'Needle from 0° to 200°.'),
        line('print(frames)', ''),
    ], '[0.0, 12.5, 100.0, 187.5, 200.0]'),
    quiz(
        ('What does SwiftUI animate?', ['Changes in state', 'Views directly'], 0, ''),
        ('What does an easing curve map?', ['Time to progress', 'Colour to size'], 0, ''),
    ),
    typealong('Tachometer sweep', '''
        ```
        0 rpm
        500 rpm
        4000 rpm
        7500 rpm
        8000 rpm
        ```
    ''', ['sw.animation', 'sw.funcs', 'sw.loops'], [
        W('Easing and lerp helpers', 'func ease(_ t: Double) -> Double {\n    t < 0.5 ? 4 * t * t * t : 1 - (2 - 2 * t) * (2 - 2 * t) * (2 - 2 * t) / 2\n}\n\nfunc lerp(_ a: Double, _ b: Double, _ p: Double) -> Double {\n    a + (b - a) * p\n}',
          [pattern('ease', r'func\s+ease', 'Write ease().')]),
        W('Sweep the needle 0 → 8000 rpm in five frames', 'for frame in 0...4 {\n    let t = Double(frame) / 4\n    print("\\(Int(lerp(0, 8000, ease(t)))) rpm")\n}',
          [out('sweep', '0 rpm\n500 rpm\n4000 rpm\n7500 rpm\n8000 rpm')], '0.0625 × 8000 = 500.'),
    ]),
    assignment('Midpoint', '''
        Write `func lerp(_ a: Double, _ b: Double, _ t: Double) -> Double` and print `lerp(10, 30, 0.5)`.
    ''', ['Prints `20.0`'],
        'func lerp(_ a: Double, _ b: Double, _ t: Double) -> Double {\n    a + (b - a) * t\n}\n\nprint(lerp(10, 30, 0.5))', ['sw.animation'],
        [out('Prints `20.0`', '20.0')], ['start + (end − start) × t']),
], [('How does SwiftUI animate?', 'It interpolates animatable values between the old and new state along an easing curve.')])

lesson(2, 'Gestures', 15, ['sw.gestures'], [
    teach('Gestures change state', MAC('''
        ```swift
        @GestureState private var drag = CGSize.zero
        @State private var offset = CGSize.zero

        Card()
            .offset(x: offset.width + drag.width)
            .gesture(
                DragGesture()
                    .updating($drag) { value, state, _ in state = value.translation }
                    .onEnded { value in
                        if abs(value.translation.width) > 120 { offset.width = value.translation.width > 0 ? 500 : -500 }
                    }
            )
        ```

        A gesture is a **state machine**: idle → began → changed… → ended (or cancelled). Thresholds decide what a swipe means. Always provide a non-gesture alternative (a button) for accessibility.
    ''')),
    sread('A swipe decider', [
        line('enum Swipe { case left, right, none }', ''),
        line('func decide(dx: Double, velocity: Double) -> Swipe {', ''),
        line('    if abs(dx) > 120 || abs(velocity) > 800 { return dx > 0 ? .right : .left }', 'Far enough, or fast enough.'),
        line('    return .none', 'Snap back.'),
        line('}', ''),
        line('print(decide(dx: 150, velocity: 0), decide(dx: -40, velocity: -900), decide(dx: 60, velocity: 100))', ''),
    ], 'right left none'),
    teach('Explicit states', '''
        Modelling the phases as an enum makes impossible states impossible.
    '''),
    sread('Long press machine', [
        line('enum Press { case idle, pressing(Double), fired }', ''),
        line('func step(_ s: Press, held dt: Double) -> Press {', ''),
        line('    switch s {', ''),
        line('    case .idle: return .pressing(dt)', ''),
        line('    case .pressing(let t): return t + dt >= 0.5 ? .fired : .pressing(t + dt)', 'Fire after 0.5 s.'),
        line('    case .fired: return .fired', ''),
        line('    }', ''),
        line('}', ''),
        line('var s = Press.idle', ''),
        line('for _ in 0..<4 { s = step(s, held: 0.2); print(s) }', ''),
    ], 'pressing(0.2)\npressing(0.4)\nfired\nfired'),
    quiz(
        ('What decides whether a drag counts as a swipe?', ['Distance or velocity thresholds', 'The colour'], 0, ''),
        ('Why offer a button too?', ['Not everyone can perform gestures', 'It looks nicer'], 0, ''),
    ),
    typealong('Swipe-to-delete row', '''
        ```
        drag 40: settle
        drag 90: reveal delete
        drag 200: delete
        ```
    ''', ['sw.gestures', 'sw.enums', 'sw.funcs'], [
        W('An outcome enum with a label', 'enum RowAction: String {\n    case settle\n    case reveal = "reveal delete"\n    case delete\n}',
          [pattern('enum', r'enum\s+RowAction\s*:\s*String', 'Use String raw values.')]),
        W('Decide based on drag distance and print each case', 'func action(for drag: Double) -> RowAction {\n    switch drag {\n    case ..<60: return .settle\n    case 60..<160: return .reveal\n    default: return .delete\n    }\n}\n\nfor d in [40.0, 90.0, 200.0] {\n    print("drag \\(Int(d)): \\(action(for: d).rawValue)")\n}',
          [out('rows', 'drag 40: settle\ndrag 90: reveal delete\ndrag 200: delete')]),
    ]),
    assignment('Pinch zoom clamp', '''
        Write `func zoom(_ current: Double, by factor: Double) -> Double` that multiplies and clamps to 1...4. Print `zoom(3, by: 2)` and `zoom(1, by: 0.5)`.
    ''', ['Prints `4.0 1.0`'],
        'func zoom(_ current: Double, by factor: Double) -> Double {\n    min(4, max(1, current * factor))\n}\n\nprint(zoom(3, by: 2), zoom(1, by: 0.5))', ['sw.gestures'],
        [out('Prints `4.0 1.0`', '4.0 1.0')], ['min/max clamp.']),
], [('How should you model a gesture?', 'As explicit states with thresholds that decide transitions.')])

lesson(3, 'Accessibility and adaptive layout', 18, ['sw.a11y-layout'], [
    teach('Everyone uses your app', MAC('''
        ```swift
        Image(systemName: "gauge")
            .accessibilityLabel("Boost")
            .accessibilityValue("14 psi")
        Text("RX-7").font(.headline)            // scales with Dynamic Type
        ViewThatFits { WideLayout(); NarrowLayout() }
        @Environment(\\.horizontalSizeClass) var sizeClass
        ```

        - VoiceOver reads **labels** and **values**: give icons a label, combine related elements
        - **Dynamic Type**: use text styles, not fixed point sizes
        - Contrast and Reduce Motion
        - **Adaptive layout**: pick columns from available width/size class instead of device checks
    ''')),
    sread('Spoken descriptions', [
        line('struct Gauge { let name: String; let value: Double; let unit: String; let warning: Bool }', ''),
        line('func accessibilityText(_ g: Gauge) -> String {', ''),
        line('    let v = g.value == g.value.rounded() ? "\\(Int(g.value))" : "\\(g.value)"', 'Say "14", not "14.0".'),
        line('    return "\\(g.name), \\(v) \\(g.unit)" + (g.warning ? ", warning" : "")', ''),
        line('}', ''),
        line('print(accessibilityText(Gauge(name: "Boost", value: 14, unit: "psi", warning: false)))', ''),
        line('print(accessibilityText(Gauge(name: "Oil temp", value: 121.5, unit: "degrees", warning: true)))', ''),
    ], 'Boost, 14 psi\nOil temp, 121.5 degrees, warning'),
    teach('Columns from width', '''
        Compute the layout from the space you actually have.
    '''),
    sread('Adaptive grid', [
        line('func columns(width: Double, minCell: Double = 160) -> Int { max(1, Int(width / minCell)) }', ''),
        line('for w in [320.0, 768.0, 1366.0] { print(Int(w), "->", columns(width: w)) }', 'Phone, tablet portrait, laptop.'),
    ], '320 -> 2\n768 -> 4\n1366 -> 8'),
    quiz(
        ('What does an image-only button need for VoiceOver?', ['An accessibility label', 'A bigger icon'], 0, ''),
        ('How should layouts adapt?', ['To available space / size class', 'To specific device models'], 0, ''),
    ),
    typealong('Dashboard layout', '''
        ```
        compact: 1 column, 6 rows
        regular: 3 columns, 2 rows
        ```
    ''', ['sw.a11y-layout', 'sw.enums', 'sw.ops'], [
        W('A size-class enum with a column count', 'enum SizeClass: String {\n    case compact, regular\n    var columns: Int { self == .compact ? 1 : 3 }\n}',
          [pattern('size', r'enum\s+SizeClass', 'Declare SizeClass.')]),
        W('Compute rows for six gauges in each size class', 'let gauges = 6\nfor sc in [SizeClass.compact, .regular] {\n    let rows = (gauges + sc.columns - 1) / sc.columns\n    let cols = sc.columns == 1 ? "1 column" : "\\(sc.columns) columns"\n    print("\\(sc.rawValue): \\(cols), \\(rows) rows")\n}',
          [out('layout', 'compact: 1 column, 6 rows\nregular: 3 columns, 2 rows')], 'Ceiling division: (n + c − 1) / c.'),
    ]),
    assignment('Label a button', '''
        Write `func label(icon: String) -> String` mapping `"trash"` to `"Delete"`, `"plus"` to `"Add"`, anything else to the icon name. Print the labels for `["trash", "plus", "gear"]`.
    ''', ['Prints `["Delete", "Add", "gear"]`'],
        'func label(icon: String) -> String {\n    switch icon {\n    case "trash": return "Delete"\n    case "plus": return "Add"\n    default: return icon\n    }\n}\n\nprint(["trash", "plus", "gear"].map { label(icon: $0) })', ['sw.a11y-layout'],
        [out('Prints `["Delete", "Add", "gear"]`', '["Delete", "Add", "gear"]')], ['switch on strings.']),
], [('Name two accessibility essentials.', 'Labels for VoiceOver and Dynamic Type text styles.')])
