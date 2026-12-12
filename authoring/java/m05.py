# Java Module 5: object-oriented design.
MOD[0] = 'java-m05'

CONCEPTS.update({
    'java.inherit': 'inheritance, abstract classes and @Override',
    'java.interface': 'interfaces and polymorphism',
    'java.sealed': 'sealed types and pattern matching',
})

lesson(1, 'Inheritance', 15, ['java.inherit'], [
    teach('extends', '''
        ```java
        static abstract class Vehicle {
            protected final String name;
            Vehicle(String name) { this.name = name; }
            abstract int wheels();                 // subclasses must implement
            String info() { return name + ": " + wheels() + " wheels"; }
        }
        static class Car extends Vehicle {
            Car(String name) { super(name); }      // call parent constructor
            @Override int wheels() { return 4; }
        }
        ```

        All non-static, non-final methods in Java are virtual: the subclass version runs even through a `Vehicle` reference. `@Override` asks the compiler to check you really override.
    '''),
    jread('Polymorphic call', [
        line('Vehicle[] all = { new Car("RX-7"), new Bike("Hayabusa") };', ''),
        line('for (Vehicle v : all) System.out.println(v.info());', ''),
    ], output='RX-7: 4 wheels\nHayabusa: 2 wheels',
       pre=[line('static abstract class Vehicle { protected final String name; Vehicle(String n) { name = n; } abstract int wheels(); String info() { return name + ": " + wheels() + " wheels"; } }', ''),
            line('static class Car extends Vehicle { Car(String n) { super(n); } @Override int wheels() { return 4; } }', ''),
            line('static class Bike extends Vehicle { Bike(String n) { super(n); } @Override int wheels() { return 2; } }', '')]),
    teach('Object, toString and equals', '''
        Every class extends `Object`. Override `toString()` for readable printing. Prefer composition and interfaces over deep inheritance chains.
    '''),
    jread('toString', [
        line('System.out.println(new Engine(255));', 'println calls toString().', ('What prints?', ['`Engine(255 hp)`', '`Engine@1b6d3586`'], 0, '')),
    ], output='Engine(255 hp)', pre=[line('static class Engine { int hp; Engine(int hp) { this.hp = hp; } @Override public String toString() { return "Engine(" + hp + " hp)"; } }', '')]),
    quiz(
        ('What does `super(name)` do?', ['Calls the parent constructor', 'Creates a superclass'], 0, ''),
        ('Can you instantiate an abstract class?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Payment types', '''
        ```
        card: fee 27
        cash: fee 0
        ```
    ''', ['java.inherit', 'java.class'], [
        walk('Write `static abstract class Payment` with a `name` field, constructor, `abstract int fee(int amount)` and `String describe(int amount)`', '', '',
             M('static abstract class Payment {\n    protected final String name;\n\n    Payment(String name) {\n        this.name = name;\n    }\n\n    abstract int fee(int amount);\n\n    String describe(int amount) {\n        return name + ": fee " + fee(amount);\n    }\n}'), '',
             [pattern('abstract', r'abstract\s+int\s+fee', 'Declare the abstract method.')]),
        walk('Write `Card` (3%) and `Cash` (0) subclasses with `@Override`', '', '',
             M('static class Card extends Payment {\n    Card() {\n        super("card");\n    }\n\n    @Override\n    int fee(int amount) {\n        return amount * 3 / 100;\n    }\n}\n\nstatic class Cash extends Payment {\n    Cash() {\n        super("cash");\n    }\n\n    @Override\n    int fee(int amount) {\n        return 0;\n    }\n}'), '',
             [pattern('override', r'@Override', 'Use @Override.')]),
        walk('Print `describe(900)` for both', '', '', JMAIN('Payment[] ps = { new Card(), new Cash() };\nfor (Payment p : ps) System.out.println(p.describe(900));'), '',
             [out('pay', 'card: fee 27\ncash: fee 0')]),
    ], start=jstart()),
    assignment('Shapes', '''
        Write `static abstract class Shape { abstract double area(); }`, `Circle` (radius, `Math.PI * r * r`) and `Rect` (w × h). Print the total area of a circle r=1 and a rect 2×3 with `String.format("%.2f", total)`.
    ''', ['Prints `9.14`'],
        jprog('static abstract class Shape {\n    abstract double area();\n}\n\nstatic class Circle extends Shape {\n    final double r;\n    Circle(double r) { this.r = r; }\n    @Override double area() { return Math.PI * r * r; }\n}\n\nstatic class Rect extends Shape {\n    final double w, h;\n    Rect(double w, double h) { this.w = w; this.h = h; }\n    @Override double area() { return w * h; }\n}', 'Shape[] shapes = { new Circle(1), new Rect(2, 3) };\ndouble total = 0;\nfor (Shape s : shapes) total += s.area();\nSystem.out.println(String.format("%.2f", total));'),
        ['java.inherit'], [out('Prints `9.14`', '9.14')], ['π + 6.']),
], [('What does @Override do?', 'Makes the compiler check the method really overrides a parent method.')])

lesson(2, 'Interfaces', 15, ['java.interface'], [
    teach('Contracts', '''
        An **interface** lists methods a class promises to provide. A class can implement many:

        ```java
        interface Notifier {
            void send(String msg);
        }
        static class SmsNotifier implements Notifier {
            public void send(String msg) { System.out.println("[sms] " + msg); }
        }
        ```

        Code that depends on `Notifier` works with SMS, email or a test fake. Interfaces can have `default` methods with a body.
    '''),
    jread('Depending on an interface', [
        line('Notifier n = new Console();', ''),
        line('alertPit(n);', ''),
    ], output='[console] pit now',
       pre=[line('interface Notifier { void send(String msg); }', ''),
            line('static class Console implements Notifier { public void send(String m) { System.out.println("[console] " + m); } }', 'Interface methods are public.'),
            line('static void alertPit(Notifier n) { n.send("pit now"); }', '')]),
    teach('Functional interfaces', '''
        An interface with one abstract method can be implemented by a **lambda**: `Notifier n = msg -> System.out.println(msg);`. `Comparator`, `Runnable` and `Function` are examples (Module 9).
    '''),
    jread('Lambda implementation', [
        line('Notifier quiet = msg -> System.out.println("(" + msg + ")");', ''),
        line('quiet.send("rain");', '', ('What prints?', ['`(rain)`', '`rain`'], 0, '')),
    ], output='(rain)', pre=[line('interface Notifier { void send(String msg); }', '')]),
    quiz(
        ('How many interfaces can a class implement?', ['Many', 'One'], 0, ''),
        ('A single-method interface can be implemented by...', ['a lambda', 'only a class'], 0, ''),
    ),
    typealong('Test fake', '''
        ```
        [sms] box box
        captured: box box
        ```
    ''', ['java.interface', 'java.class'], [
        walk('Declare `interface Notifier { void send(String msg); }`', '', '', M('interface Notifier {\n    void send(String msg);\n}'), '',
             [pattern('iface', r'interface\s+Notifier', 'Declare the interface.')]),
        walk('Write `SmsNotifier` and `FakeNotifier` (stores `last`)', '', '',
             M('static class SmsNotifier implements Notifier {\n    public void send(String msg) {\n        System.out.println("[sms] " + msg);\n    }\n}\n\nstatic class FakeNotifier implements Notifier {\n    String last = "";\n\n    public void send(String msg) {\n        last = msg;\n    }\n}'), '',
             [pattern('impls', r'implements\s+Notifier[\s\S]*implements\s+Notifier', 'Implement it twice.')]),
        walk('Write `static void callPit(Notifier n)` and use both', '', '',
             M('static void callPit(Notifier n) {\n    n.send("box box");\n}') + '\n\n' + JMAIN('callPit(new SmsNotifier());\nFakeNotifier fake = new FakeNotifier();\ncallPit(fake);\nSystem.out.println("captured: " + fake.last);'), '',
             [out('fake', '[sms] box box\ncaptured: box box')]),
    ], start=jstart()),
    assignment('Clock interface', '''
        Declare `interface Clock { int hour(); }` and `static String greet(Clock c)` returning `Morning` if hour < 12 else `Evening`. Call it with lambdas `() -> 9` and `() -> 20`.
    ''', ['Prints `Morning` then `Evening`'],
        jprog('interface Clock {\n    int hour();\n}\n\nstatic String greet(Clock c) {\n    return c.hour() < 12 ? "Morning" : "Evening";\n}', 'System.out.println(greet(() -> 9));\nSystem.out.println(greet(() -> 20));'), ['java.interface'],
        [out('Prints `Morning` then `Evening`', 'Morning\nEvening')], ['Lambdas implement Clock.']),
], [('Interface vs abstract class?', 'Interfaces are contracts a class can implement many of; a class extends only one class.')])

lesson(3, 'Sealed types and patterns', 15, ['java.sealed'], [
    teach('A closed set of variants', '''
        `sealed` lists exactly which types may implement an interface. Combined with records and **pattern matching** in `switch`, the compiler checks you handled every case:

        ```java
        sealed interface Event permits Paid, Refunded {}
        record Paid(int amount) implements Event {}
        record Refunded(int amount) implements Event {}

        String describe(Event e) {
            return switch (e) {
                case Paid p -> "paid " + p.amount();
                case Refunded r -> "refunded " + r.amount();
            };    // no default needed: the compiler knows all cases
        }
        ```
    '''),
    jread('Pattern switch', [
        line('Shape[] shapes = { new Circle(1), new Square(2) };', ''),
        line('for (Shape s : shapes) System.out.println(name(s));', ''),
    ], output='circle r=1.0\nsquare side=2.0',
       pre=[line('sealed interface Shape permits Circle, Square {}', ''),
            line('record Circle(double r) implements Shape {}', ''),
            line('record Square(double side) implements Shape {}', ''),
            line('static String name(Shape s) { return switch (s) { case Circle c -> "circle r=" + c.r(); case Square q -> "square side=" + q.side(); }; }', '')]),
    teach('instanceof patterns', '''
        `if (obj instanceof Paid p) { p.amount(); }` checks and casts in one step. Record patterns can even unpack: `case Paid(int amount) -> ...`.
    '''),
    jread('Record deconstruction', [
        line('Object o = new Point(3, 4);', ''),
        line('if (o instanceof Point(int x, int y)) System.out.println(x + y);', '', ('What prints?', ['`7`', 'Nothing'], 0, '')),
    ], output='7', pre=[line('record Point(int x, int y) {}', '')]),
    quiz(
        ('What does `sealed ... permits` do?', ['Lists every allowed subtype', 'Makes it final'], 0, ''),
        ('Why no `default` in a switch over a sealed type?', ['The compiler knows every case', 'It is a bug'], 0, ''),
    ),
    typealong('Payment events', '''
        ```
        paid $24
        refunded $9
        failed: card declined
        ```
    ''', ['java.sealed', 'java.record'], [
        walk('Declare `sealed interface Event permits Paid, Refunded, Failed {}` and three records', '', '',
             M('sealed interface Event permits Paid, Refunded, Failed {}\n\nrecord Paid(int amount) implements Event {}\n\nrecord Refunded(int amount) implements Event {}\n\nrecord Failed(String reason) implements Event {}'), '',
             [pattern('sealed', r'sealed\s+interface\s+Event\s+permits', 'Declare the sealed interface.')]),
        walk('Write `static String describe(Event e)` with a pattern switch and print three events', '', '',
             M('static String describe(Event e) {\n    return switch (e) {\n        case Paid p -> "paid $" + p.amount();\n        case Refunded r -> "refunded $" + r.amount();\n        case Failed f -> "failed: " + f.reason();\n    };\n}') + '\n\n' + JMAIN('Event[] events = { new Paid(24), new Refunded(9), new Failed("card declined") };\nfor (Event e : events) System.out.println(describe(e));'), '',
             [out('events', 'paid $24\nrefunded $9\nfailed: card declined')]),
    ], start=jstart()),
    assignment('Sensor readings', '''
        Declare `sealed interface Reading permits Temp, Boost {}`, `record Temp(int c)` and `record Boost(double bar)`. Write `static String show(Reading r)` with a pattern switch returning `90C` / `1.2 bar`. Print both.
    ''', ['Prints `90C` then `1.2 bar`'],
        jprog('sealed interface Reading permits Temp, Boost {}\n\nrecord Temp(int c) implements Reading {}\n\nrecord Boost(double bar) implements Reading {}\n\nstatic String show(Reading r) {\n    return switch (r) {\n        case Temp t -> t.c() + "C";\n        case Boost b -> b.bar() + " bar";\n    };\n}', 'System.out.println(show(new Temp(90)));\nSystem.out.println(show(new Boost(1.2)));'),
        ['java.sealed', 'java.record'], [out('Prints `90C` then `1.2 bar`', '90C\n1.2 bar')], ['Same shape as Event.']),
], [('What do sealed types + pattern switch give you?', 'Exhaustive, compiler-checked handling of every variant.')])
