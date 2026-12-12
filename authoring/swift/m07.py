# Swift Module 7: memory management (ARC).
MOD[0] = 'sw-m07'

CONCEPTS.update({
    'sw.arc': 'automatic reference counting and deinit',
    'sw.weak': 'weak and unowned references',
    'sw.capture': 'closure capture lists',
})

lesson(1, 'ARC', 15, ['sw.arc'], [
    teach('Counting references', '''
        Class instances live on the heap. Swift uses **Automatic Reference Counting**: each strong reference adds 1, and when the count hits 0 the object is freed and its `deinit` runs, right away and predictably (no garbage collector pauses).

        Structs and enums are values: no reference counting needed.

        ```swift
        class Session {
            deinit { print("session closed") }
        }
        var s: Session? = Session()
        s = nil      // count 0 → "session closed"
        ```
    '''),
    sread('deinit runs at zero', [
        line('class Engine {', ''),
        line('    let name: String', ''),
        line('    init(name: String) { self.name = name; print("start \\(name)") }', ''),
        line('    deinit { print("stop \\(name)") }', ''),
        line('}', ''),
        line('var a: Engine? = Engine(name: "13B")', 'Count 1.'),
        line('var b = a', 'Count 2.'),
        line('a = nil', 'Count 1: still alive.'),
        line('print("still running")', ''),
        line('b = nil', 'Count 0: deinit runs now.', ('When does "stop 13B" print?', ['After "still running"', 'Before it'], 0, '')),
    ], 'start 13B\nstill running\nstop 13B'),
    teach('Scope ends references', '''
        A local constant's reference is released when its scope ends.
    '''),
    sread('Scopes', [
        line('class Tool {', ''),
        line('    let name = "wrench"', ''),
        line('    deinit { print("tool returned") }', ''),
        line('}', ''),
        line('func job() {', ''),
        line('    let t = Tool()', ''),
        line('    print("using", t.name)', ''),
        line('}', 'The reference dies when the function ends.'),
        line('job()', ''),
        line('print("done")', ''),
    ], 'using wrench\ntool returned\ndone'),
    quiz(
        ('When does deinit run?', ['When the strong reference count reaches 0', 'At program exit only'], 0, ''),
        ('Do structs use reference counting?', ['No, they are values', 'Yes'], 0, ''),
    ),
    typealong('Garage bay lifecycle', '''
        ```
        car in: RX-7
        servicing
        car out: RX-7
        ```
    ''', ['sw.arc', 'sw.classes', 'sw.optionals'], [
        W('A class that prints in init and deinit', 'final class Booking {\n    let car: String\n    init(car: String) {\n        self.car = car\n        print("car in: \\(car)")\n    }\n    deinit { print("car out: \\(car)") }\n}',
          [pattern('deinit', r'deinit\s*\{', 'Add a deinit.')]),
        W('Hold it in an optional var, work, then release it', 'var booking: Booking? = Booking(car: "RX-7")\nprint("servicing")\nbooking = nil',
          [out('life', 'car in: RX-7\nservicing\ncar out: RX-7')]),
    ]),
    assignment('Two owners', '''
        Create a class `Key` whose deinit prints `key destroyed`. Hold one instance in two optional vars, set the first to nil, print `one left`, then set the second to nil.
    ''', ['Prints `one left` then `key destroyed`'],
        'class Key {\n    deinit { print("key destroyed") }\n}\n\nvar first: Key? = Key()\nvar second = first\nfirst = nil\nprint("one left")\nsecond = nil', ['sw.arc'],
        [out('Prints `one left` then `key destroyed`', 'one left\nkey destroyed')], ['The object lives until both are nil.']),
], [('What is ARC?', 'Automatic Reference Counting: objects are freed when no strong references remain.')])

lesson(2, 'Retain cycles and weak', 18, ['sw.weak'], [
    teach('When counting fails', '''
        Two objects that strongly reference each other keep each other alive forever: a **retain cycle** (memory leak).

        Break it with **`weak`**: a reference that doesn't add to the count and becomes `nil` when the object dies. It must be an optional `var`.

        ```swift
        class Driver { var car: Car? }
        class Car { weak var driver: Driver? }
        ```

        **`unowned`** is like weak but non-optional: use it only when the other object always outlives this one (it crashes if accessed after).

        Rule of thumb: parents own children strongly; children point back weakly.
    '''),
    sread('A leak', [
        line('class Driver {', ''),
        line('    var car: Car?', ''),
        line('    deinit { print("driver freed") }', ''),
        line('}', ''),
        line('class Car {', ''),
        line('    var driver: Driver?', 'Strong back-reference: a cycle.'),
        line('    deinit { print("car freed") }', ''),
        line('}', ''),
        line('var d: Driver? = Driver()', ''),
        line('var c: Car? = Car()', ''),
        line('d!.car = c; c!.driver = d', ''),
        line('d = nil; c = nil', 'Each still holds the other.'),
        line('print("end")', '', ('Do the deinits print?', ['No: they leak', 'Yes'], 0, '')),
    ], 'end'),
    teach('Fixed with weak', '''
        Make the back-reference weak and both objects are freed.
    '''),
    sread('weak breaks the cycle', [
        line('class Team {', ''),
        line('    var mechanic: Mechanic?', ''),
        line('    deinit { print("team freed") }', ''),
        line('}', ''),
        line('class Mechanic {', ''),
        line('    weak var team: Team?', 'Doesn\'t keep the team alive.'),
        line('    deinit { print("mechanic freed") }', ''),
        line('}', ''),
        line('var t: Team? = Team()', ''),
        line('let m = Mechanic()', ''),
        line('t!.mechanic = m; m.team = t', ''),
        line('t = nil', 'Team count 0 → freed; m.team becomes nil.'),
        line('print(m.team == nil)', ''),
    ], 'team freed\ntrue'),
    quiz(
        ('What does a weak reference do to the count?', ['Nothing', 'Adds 1'], 0, ''),
        ('What happens to a weak var when its object is freed?', ['It becomes nil', 'It crashes'], 0, ''),
    ),
    typealong('Parent and child', '''
        ```
        Ava's garage has 1 car
        garage closed
        owner gone: true
        ```
    ''', ['sw.weak', 'sw.arc', 'sw.classes'], [
        W('Garage owns cars strongly; Car points back weakly', 'final class Garage {\n    let owner: String\n    var cars: [Car] = []\n    init(owner: String) { self.owner = owner }\n    deinit { print("garage closed") }\n}\n\nfinal class Car {\n    weak var garage: Garage?\n}',
          [pattern('weak', r'weak\s+var\s+garage\s*:\s*Garage\?', 'Make the back-reference weak.')]),
        W('Link them, drop the garage, check the car\'s reference', 'let car = Car()\nvar garage: Garage? = Garage(owner: "Ava")\ngarage!.cars.append(car)\ncar.garage = garage\nprint("\\(garage!.owner)\'s garage has \\(garage!.cars.count) car")\ngarage = nil\nprint("owner gone: \\(car.garage == nil)")',
          [out('cycle', "Ava's garage has 1 car\ngarage closed\nowner gone: true")]),
    ]),
    assignment('Spot the leak', '''
        Classes `A` and `B` each hold the other (`var other`). Make `B.other` weak so both deinits (`A freed`, `B freed`) print after setting both vars to nil. Set `a` to nil first.
    ''', ['Prints `A freed` then `B freed`', 'Uses weak'],
        'class A {\n    var other: B?\n    deinit { print("A freed") }\n}\n\nclass B {\n    weak var other: A?\n    deinit { print("B freed") }\n}\n\nvar a: A? = A()\nvar b: B? = B()\na!.other = b\nb!.other = a\na = nil\nb = nil', ['sw.weak'],
        [out('Prints `A freed` then `B freed`', 'A freed\nB freed'), pattern('Uses weak', r'weak\s+var\s+other', 'One side must be weak.')], ['A dies first because only weak references point at it.']),
], [('weak vs unowned?', 'weak is optional and becomes nil; unowned is non-optional and assumes the object outlives it.')])

lesson(3, 'Closures and capture', 15, ['sw.capture'], [
    teach('Closures hold on too', '''
        A closure **captures** the variables it uses, and for class instances that's a strong reference. An object that stores a closure which uses `self` forms a cycle:

        ```swift
        class Timer {
            var onTick: (() -> Void)?
            var ticks = 0
            func start() {
                onTick = { [weak self] in self?.ticks += 1 }   // capture list
            }
        }
        ```

        `[weak self]` captures weakly; `self?` handles the case where it's gone. A capture list can also copy a value at creation time: `[count]`.
    '''),
    sread('Closures capture variables', [
        line('func makeCounter() -> () -> Int {', ''),
        line('    var count = 0', ''),
        line('    return { count += 1; return count }', 'The closure keeps `count` alive.'),
        line('}', ''),
        line('let next = makeCounter()', ''),
        line('print(next(), next(), next())', '', ('What prints?', ['`1 2 3`', '`1 1 1`'], 0, '')),
    ], '1 2 3'),
    teach('Capture lists copy values', '''
        `[x]` copies x when the closure is created; without it, the closure sees later changes.
    '''),
    sread('Capture list', [
        line('var rpm = 3000', ''),
        line('let live = { print("live", rpm) }', ''),
        line('let snapshot = { [rpm] in print("snapshot", rpm) }', 'Copies 3000 now.'),
        line('rpm = 7000', ''),
        line('live()', ''),
        line('snapshot()', '', ('What does snapshot print?', ['`snapshot 3000`', '`snapshot 7000`'], 0, '')),
    ], 'live 7000\nsnapshot 3000'),
    quiz(
        ('Why use `[weak self]` in a stored closure?', ['To avoid a retain cycle', 'To make it faster'], 0, ''),
        ('What does `[x]` in a capture list do?', ['Copies x when the closure is created', 'Makes x weak'], 0, ''),
    ),
    typealong('Leak-free listener', '''
        ```
        received 2 events
        dashboard freed
        ```
    ''', ['sw.capture', 'sw.weak', 'sw.closures'], [
        W('A Bus that stores handler closures', 'final class Bus {\n    var handlers: [() -> Void] = []\n    func emit() { handlers.forEach { $0() } }\n}',
          [pattern('bus', r'var\s+handlers\s*:\s*\[\s*\(\s*\)\s*->\s*Void\s*\]', 'Store closures.')]),
        W('A Dashboard that subscribes with [weak self]', 'final class Dashboard {\n    var events = 0\n    init(bus: Bus) {\n        bus.handlers.append { [weak self] in self?.events += 1 }\n    }\n    deinit { print("dashboard freed") }\n}',
          [pattern('weak', r'\[\s*weak\s+self\s*\]', 'Capture self weakly.')]),
        W('Emit twice, report, then drop the dashboard', 'let bus = Bus()\nvar dash: Dashboard? = Dashboard(bus: bus)\nbus.emit()\nbus.emit()\nprint("received \\(dash!.events) events")\ndash = nil',
          [out('events', 'received 2 events\ndashboard freed')], 'Without [weak self], the bus would keep the dashboard alive.'),
    ]),
    assignment('Accumulator', '''
        Write `func makeAdder(start: Int) -> (Int) -> Int` returning a closure that adds its argument to a running total. Call it with 5 then 10 and print the second result.
    ''', ['Prints `25` for start 10'],
        'func makeAdder(start: Int) -> (Int) -> Int {\n    var total = start\n    return { n in\n        total += n\n        return total\n    }\n}\n\nlet add = makeAdder(start: 10)\n_ = add(5)\nprint(add(10))', ['sw.capture'],
        [out('Prints `25` for start 10', '25')], ['Capture `total` as a var.']),
], [('What makes a closure create a retain cycle?', 'An object stores a closure that strongly captures that same object.')])
