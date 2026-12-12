# C++ Module 8: object-oriented design.
MOD[0] = 'cpp-m08'

CONCEPTS.update({
    'cpp.inherit': 'inheritance',
    'cpp.virtual': 'virtual functions and polymorphism',
    'cpp.abstract': 'abstract interfaces',
    'cpp.composition': 'composition over inheritance',
})

lesson(1, 'Inheritance', 12, ['cpp.inherit'], [
    teach('is-a relationships', '''
        A **derived** class extends a **base** class and inherits its members:

        ```cpp
        class Vehicle {
        protected:
            std::string name;
        public:
            explicit Vehicle(std::string n) : name(std::move(n)) {}
            std::string getName() const { return name; }
        };
        class Car : public Vehicle {
            int doors;
        public:
            Car(std::string n, int d) : Vehicle(std::move(n)), doors(d) {}
        };
        ```

        `protected` members are visible to derived classes but not outsiders. The derived constructor calls the base constructor first.
    '''),
    cread('Inherited member', [
        line('Car c{"RX-7", 2};', ''),
        line('std::cout << c.getName() << " " << c.getDoors() << "\\n";', '', ('What prints?', ['`RX-7 2`', 'An error'], 0, '')),
    ], output='RX-7 2', inc=('iostream', 'string'),
       pre=[line('class Vehicle { protected: std::string name; public: Vehicle(std::string n) : name(n) {} std::string getName() const { return name; } };', ''),
            line('class Car : public Vehicle { int doors; public: Car(std::string n, int d) : Vehicle(n), doors(d) {} int getDoors() const { return doors; } };', '')]),
    teach('Use it sparingly', '''
        Inheritance is the tightest coupling there is: change the base and every derived class is affected. Use it for genuine is-a relationships with shared behaviour, mainly to implement **interfaces** (next lessons).
    '''),
    cread('Construction order', [
        line('D d;', ''),
    ], output='base\nderived', pre=[line('struct B { B() { std::cout << "base\\n"; } };', ''), line('struct D : B { D() { std::cout << "derived\\n"; } };', 'The base part is built first.')]),
    quiz(
        ('`protected` members are visible to...', ['the class and derived classes', 'everyone'], 0, ''),
        ('Which constructor runs first?', ['Base', 'Derived'], 0, ''),
    ),
    typealong('Vehicles', '''
        ```
        Hayabusa: 2 wheels
        RX-7: 4 wheels, 2 doors
        ```
    ''', ['cpp.inherit', 'cpp.ctor', 'cpp.class'], [
        walk('Write `class Vehicle` with protected `name` and `wheels`, a constructor, and `std::string info() const`', '', '',
             'class Vehicle {\nprotected:\n    std::string name;\n    int wheels;\npublic:\n    Vehicle(std::string n, int w) : name(std::move(n)), wheels(w) {}\n    std::string info() const { return name + ": " + std::to_string(wheels) + " wheels"; }\n};', '',
             [pattern('base', r'class\s+Vehicle[\s\S]*protected\s*:', 'Use protected members.')]),
        walk('Write `class Car : public Vehicle` with `doors` and `std::string carInfo() const` adding `, N doors`', '', '',
             'class Car : public Vehicle {\n    int doors;\npublic:\n    Car(std::string n, int d) : Vehicle(std::move(n), 4), doors(d) {}\n    std::string carInfo() const { return info() + ", " + std::to_string(doors) + " doors"; }\n};', '',
             [pattern('derived', r'class\s+Car\s*:\s*public\s+Vehicle', 'Inherit publicly.')]),
        walk('Print a `Vehicle{"Hayabusa", 2}` and a `Car{"RX-7", 2}`', '', '', MAIN('Vehicle bike{"Hayabusa", 2};\nCar rx7{"RX-7", 2};\nstd::cout << bike.info() << "\\n" << rx7.carInfo() << "\\n";'), '',
             [out('vehicles', 'Hayabusa: 2 wheels\nRX-7: 4 wheels, 2 doors')]),
    ], start=head('iostream', 'string', 'utility')),
    assignment('Employee', '''
        Write `class Person` (protected `name`, constructor, `std::string hello() const` returning `Hi, I'm NAME`) and `class Mechanic : public Person` adding `std::string speciality` and `std::string intro() const` returning `hello() + ", rotary specialist"` style text. Print `Mechanic{"Jonathan", "rotary"}.intro()` → `Hi, I'm Jonathan, rotary specialist`.
    ''', ["Prints `Hi, I'm Jonathan, rotary specialist`"],
        prog('class Person {\nprotected:\n    std::string name;\npublic:\n    explicit Person(std::string n) : name(n) {}\n    std::string hello() const { return "Hi, I\'m " + name; }\n};\n\nclass Mechanic : public Person {\n    std::string speciality;\npublic:\n    Mechanic(std::string n, std::string s) : Person(n), speciality(s) {}\n    std::string intro() const { return hello() + ", " + speciality + " specialist"; }\n};\n\n' + MAIN('std::cout << Mechanic{"Jonathan", "rotary"}.intro() << "\\n";'), ('iostream', 'string')),
        ['cpp.inherit', 'cpp.ctor'], [out("Prints `Hi, I'm Jonathan, rotary specialist`", "Hi, I'm Jonathan, rotary specialist")], ['Call the base constructor in the initialiser list.']),
], [('What does a derived class get from its base?', 'Its public and protected members.')])

lesson(2, 'Virtual functions', 15, ['cpp.virtual'], [
    teach('One call, many behaviours', '''
        A `virtual` function can be **overridden**; calling it through a base pointer or reference runs the derived version:

        ```cpp
        struct Shape {
            virtual double area() const { return 0; }
            virtual ~Shape() = default;     // always, for base classes
        };
        struct Circle : Shape {
            double r;
            double area() const override { return 3.14159 * r * r; }
        };
        ```

        `override` makes the compiler check you really override something. A base class with virtual functions needs a **virtual destructor**.
    '''),
    cread('Polymorphism', [
        line('std::vector<std::unique_ptr<Sound>> engines;', ''),
        line('engines.push_back(std::make_unique<Rotary>());', ''),
        line('engines.push_back(std::make_unique<V8>());', ''),
        line('for (const auto& e : engines) std::cout << e->noise() << "\\n";', 'Each call picks the right override at run time.', ('First line?', ['`brap`', '`...`'], 0, '')),
    ], output='brap\nrumble', inc=('iostream', 'memory', 'string', 'vector'),
       pre=[line('struct Sound { virtual std::string noise() const { return "..."; } virtual ~Sound() = default; };', ''),
            line('struct Rotary : Sound { std::string noise() const override { return "brap"; } };', ''),
            line('struct V8 : Sound { std::string noise() const override { return "rumble"; } };', '')]),
    teach('How it works', '''
        Each polymorphic object carries a hidden pointer to a **vtable**, a table of function pointers. A virtual call costs one extra indirection: tiny, but it blocks inlining in hot loops (Module 19).
    '''),
    cread('Without virtual', [
        line('Derived d;', ''),
        line('Base& b = d;', ''),
        line('std::cout << b.who() << "\\n";', 'who() is not virtual, so the Base version runs.', ('What prints?', ['`base`', '`derived`'], 0, '')),
    ], output='base', inc=('iostream', 'string'),
       pre=[line('struct Base { std::string who() const { return "base"; } };', ''), line('struct Derived : Base { std::string who() const { return "derived"; } };', 'Hides, does not override.')]),
    quiz(
        ('What does `override` do?', ['Asks the compiler to check it overrides a virtual', 'Makes it virtual'], 0, ''),
        ('Why a virtual destructor in base classes?', ['So deleting via a base pointer destroys the derived object properly', 'Speed'], 0, ''),
    ),
    typealong('Shapes', '''
        ```
        circle 12.57
        rect 6.00
        total 18.57
        ```
    ''', ['cpp.virtual', 'cpp.inherit', 'cpp.unique-ptr', 'cpp.vector'], [
        walk('Write base `struct Shape` with virtual `area()`, virtual `name()`, and a virtual destructor', '', '',
             'struct Shape {\n    virtual double area() const = 0;\n    virtual std::string name() const = 0;\n    virtual ~Shape() = default;\n};', '`= 0` means derived classes must provide it (next lesson).',
             [pattern('virtual', r'virtual\s+~Shape', 'Add a virtual destructor.')]),
        walk('Write `Circle` and `Rect` overriding both', '', '',
             'struct Circle : Shape {\n    double r;\n    explicit Circle(double radius) : r(radius) {}\n    double area() const override { return 3.14159265 * r * r; }\n    std::string name() const override { return "circle"; }\n};\n\nstruct Rect : Shape {\n    double w, h;\n    Rect(double width, double height) : w(width), h(height) {}\n    double area() const override { return w * h; }\n    std::string name() const override { return "rect"; }\n};', '',
             [pattern('override', r'override', 'Mark overrides with `override`.')]),
        walk('Store both in `std::vector<std::unique_ptr<Shape>>`, print each area (2 decimals) and the total', '', '',
             MAIN('std::vector<std::unique_ptr<Shape>> shapes;\nshapes.push_back(std::make_unique<Circle>(2));\nshapes.push_back(std::make_unique<Rect>(2, 3));\ndouble total = 0;\nstd::cout << std::fixed << std::setprecision(2);\nfor (const auto& s : shapes) {\n    std::cout << s->name() << " " << s->area() << "\\n";\n    total += s->area();\n}\nstd::cout << "total " << total << "\\n";'), '',
             [out('shapes', 'circle 12.57\nrect 6.00\ntotal 18.57')]),
    ], start=head('iostream', 'iomanip', 'memory', 'string', 'vector')),
    assignment('Payments', '''
        Write `struct Payment { virtual int fee(int amount) const = 0; virtual ~Payment() = default; };`, `Card` (3% rounded down: `amount * 3 / 100`) and `Cash` (0). Using a `std::vector<std::unique_ptr<Payment>>`, print each fee for 900 on one line: `27 0`.
    ''', ['Prints `27 0`'],
        prog('struct Payment {\n    virtual int fee(int amount) const = 0;\n    virtual ~Payment() = default;\n};\n\nstruct Card : Payment {\n    int fee(int amount) const override { return amount * 3 / 100; }\n};\n\nstruct Cash : Payment {\n    int fee(int) const override { return 0; }\n};\n\n' + MAIN('std::vector<std::unique_ptr<Payment>> ps;\nps.push_back(std::make_unique<Card>());\nps.push_back(std::make_unique<Cash>());\nstd::cout << ps[0]->fee(900) << " " << ps[1]->fee(900) << "\\n";'), ('iostream', 'memory', 'vector')),
        ['cpp.virtual', 'cpp.inherit', 'cpp.unique-ptr'], [out('Prints `27 0`', '27 0')], ['Same shape as Shape.']),
], [('What makes a call polymorphic in C++?', 'A virtual function called through a base pointer or reference.')])

lesson(3, 'Interfaces', 12, ['cpp.abstract'], [
    teach('Pure virtual = contract', '''
        A class with only **pure virtual** functions (`= 0`) is an **interface**: it can't be created, only implemented:

        ```cpp
        class Logger {
        public:
            virtual void log(const std::string& msg) = 0;
            virtual ~Logger() = default;
        };
        ```

        Code depends on `Logger&`, and you pass a `ConsoleLogger`, `FileLogger`, or `TestLogger`. That's dependency injection in C++.
    '''),
    cread('Depending on an interface', [
        line('MemoryLog m;', ''),
        line('race(m);', ''),
        line('std::cout << m.lines.size() << "\\n";', '', ('What prints?', ['`2`', '`0`'], 0, '')),
    ], output='2', inc=('iostream', 'string', 'vector'),
       pre=[line('struct Log { virtual void write(const std::string&) = 0; virtual ~Log() = default; };', ''),
            line('struct MemoryLog : Log { std::vector<std::string> lines; void write(const std::string& s) override { lines.push_back(s); } };', ''),
            line('void race(Log& log) { log.write("start"); log.write("finish"); }', 'race only knows the interface.')]),
    teach('Testing with fakes', '''
        Because `race` takes `Log&`, a test passes a `MemoryLog` and checks what was written. No files, no console. Interfaces make C++ code testable.
    '''),
    cread('Cannot instantiate', [
        line('// Log l;  // error: Log is abstract', 'Uncommenting this line fails to compile.'),
        line('std::cout << "interfaces can\'t be created\\n";', ''),
    ], output="interfaces can't be created"),
    quiz(
        ('What makes a class abstract?', ['At least one pure virtual function', 'A private constructor'], 0, ''),
        ('Why depend on interfaces?', ['To swap implementations (tests, files, network)', 'Speed'], 0, ''),
    ),
    typealong('Notifier interface', '''
        ```
        [sms] pit now
        [test] captured: pit now
        ```
    ''', ['cpp.abstract', 'cpp.virtual', 'cpp.refs'], [
        walk('Write `struct Notifier` with pure virtual `void send(const std::string& msg)` and a virtual destructor', '', '',
             'struct Notifier {\n    virtual void send(const std::string& msg) = 0;\n    virtual ~Notifier() = default;\n};', '',
             [pattern('iface', r'virtual\s+void\s+send\s*\([^)]*\)\s*=\s*0', 'Make send pure virtual.')]),
        walk('Write `SmsNotifier` (prints `[sms] msg`) and `TestNotifier` (stores `last`)', '', '',
             'struct SmsNotifier : Notifier {\n    void send(const std::string& msg) override { std::cout << "[sms] " << msg << "\\n"; }\n};\n\nstruct TestNotifier : Notifier {\n    std::string last;\n    void send(const std::string& msg) override { last = msg; }\n};', '',
             [pattern('impls', r'struct\s+TestNotifier\s*:\s*Notifier', 'Implement TestNotifier.')]),
        walk('Write `void callPit(Notifier& n)` sending `pit now`; call it with both', '', '',
             'void callPit(Notifier& n) {\n    n.send("pit now");\n}\n\n' + MAIN('SmsNotifier sms;\ncallPit(sms);\nTestNotifier test;\ncallPit(test);\nstd::cout << "[test] captured: " << test.last << "\\n";'), '',
             [out('notify', '[sms] pit now\n[test] captured: pit now')]),
    ], start=head('iostream', 'string')),
    assignment('Clock interface', '''
        Write `struct Clock { virtual int hour() const = 0; virtual ~Clock() = default; };`, `struct FixedClock : Clock` (constructor sets the hour), and `std::string greet(const Clock& c)` returning `Morning` if hour < 12 else `Evening`. Print greet for hours 9 and 20.
    ''', ['Prints `Morning` then `Evening`'],
        prog('struct Clock {\n    virtual int hour() const = 0;\n    virtual ~Clock() = default;\n};\n\nstruct FixedClock : Clock {\n    int h;\n    explicit FixedClock(int hour) : h(hour) {}\n    int hour() const override { return h; }\n};\n\nstd::string greet(const Clock& c) {\n    return c.hour() < 12 ? "Morning" : "Evening";\n}\n\n' + MAIN('std::cout << greet(FixedClock{9}) << "\\n" << greet(FixedClock{20}) << "\\n";'), ('iostream', 'string')),
        ['cpp.abstract', 'cpp.virtual'], [out('Prints `Morning` then `Evening`', 'Morning\nEvening')], ['Take `const Clock&`.']),
], [('What is an interface in C++?', 'An abstract class of pure virtual functions.')])

lesson(4, 'Composition', 12, ['cpp.composition'], [
    teach('has-a beats is-a', '''
        Most designs are better as **composition**: an object *has* parts rather than *being* a kind of something.

        ```cpp
        class Car {
            Engine engine;
            Gearbox gearbox;
            std::array<Wheel, 4> wheels;
        };
        ```

        Parts can be swapped, tested alone and reused. Game engines take this to the extreme with entity-component systems (Module 18).
    '''),
    cread('Parts working together', [
        line('Car c;', ''),
        line('std::cout << c.speedAt(6000) << " km/h\\n";', '', ('What prints?', ['`120 km/h`', '`6000 km/h`'], 0, '6000 / 50.')),
    ], output='120 km/h', pre=[line('struct Engine { int rpmToWheel(int rpm) const { return rpm / 50; } };', ''), line('struct Car { Engine engine; int speedAt(int rpm) const { return engine.rpmToWheel(rpm); } };', 'Car delegates to its part.')]),
    teach('Delegation', '''
        The car doesn't inherit from Engine; it forwards the question to its engine. Changing engines means changing a member, not a class hierarchy.
    '''),
    cread('Swapping a part', [
        line('Car c{Engine{20}};', ''),
        line('std::cout << c.speedAt(6000) << "\\n";', '', ('What prints?', ['`300`', '`120`'], 0, '')),
    ], output='300', pre=[line('struct Engine { int ratio; int rpmToWheel(int rpm) const { return rpm / ratio; } };', ''), line('struct Car { Engine engine; int speedAt(int rpm) const { return engine.rpmToWheel(rpm); } };', '')]),
    quiz(
        ('Composition models...', ['has-a', 'is-a'], 0, ''),
        ('Why prefer composition?', ['Looser coupling and easier swapping', 'Fewer lines always'], 0, ''),
    ),
    typealong('Car from parts', '''
        ```
        RX-7: 255 hp, 5 gears, top 250 km/h
        ```
    ''', ['cpp.composition', 'cpp.class', 'cpp.ctor'], [
        walk('Write `struct Engine { int hp; };` and `struct Gearbox { int gears; int topSpeed; };`', '', '', 'struct Engine {\n    int hp;\n};\n\nstruct Gearbox {\n    int gears;\n    int topSpeed;\n};', '',
             [pattern('parts', r'struct\s+Engine[\s\S]*struct\s+Gearbox', 'Write both parts.')]),
        walk('Write `class Car` holding a name, an Engine and a Gearbox, with `std::string spec() const`', '', '',
             'class Car {\n    std::string name;\n    Engine engine;\n    Gearbox box;\npublic:\n    Car(std::string n, Engine e, Gearbox g) : name(std::move(n)), engine(e), box(g) {}\n    std::string spec() const {\n        return name + ": " + std::to_string(engine.hp) + " hp, " + std::to_string(box.gears) + " gears, top " + std::to_string(box.topSpeed) + " km/h";\n    }\n};', '',
             [pattern('car', r'Engine\s+engine\s*;[\s\S]*Gearbox\s+box\s*;', 'Hold the parts as members.')]),
        walk('Build and print the RX-7', '', '', MAIN('Car rx7{"RX-7", Engine{255}, Gearbox{5, 250}};\nstd::cout << rx7.spec() << "\\n";'), '',
             [out('car', 'RX-7: 255 hp, 5 gears, top 250 km/h')]),
    ], start=head('iostream', 'string', 'utility')),
    assignment('Phone with battery', '''
        Write `struct Battery { int percent; bool low() const { return percent < 20; } };` and `class Phone` holding a Battery with `std::string status() const` returning `charge me` if low else `ok`. Print status for 15% and 80%.
    ''', ['Prints `charge me` then `ok`'],
        prog('struct Battery {\n    int percent;\n    bool low() const { return percent < 20; }\n};\n\nclass Phone {\n    Battery battery;\npublic:\n    explicit Phone(Battery b) : battery(b) {}\n    std::string status() const { return battery.low() ? "charge me" : "ok"; }\n};\n\n' + MAIN('std::cout << Phone{Battery{15}}.status() << "\\n" << Phone{Battery{80}}.status() << "\\n";'), ('iostream', 'string')),
        ['cpp.composition', 'cpp.class'], [out('Prints `charge me` then `ok`', 'charge me\nok')], ['Delegate to battery.low().']),
], [('Composition or inheritance by default?', 'Composition.')])
