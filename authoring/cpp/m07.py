# C++ Module 7: classes.
MOD[0] = 'cpp-m07'

CONCEPTS.update({
    'cpp.struct': 'structs and member variables',
    'cpp.class': 'classes, private data and member functions',
    'cpp.ctor': 'constructors and initialiser lists',
    'cpp.const-member': 'const member functions and static members',
})

lesson(1, 'Structs', 12, ['cpp.struct'], [
    teach('Grouping data', '''
        A `struct` groups related values into one type:

        ```cpp
        struct Lap {
            std::string driver;
            int secs = 0;          // default member value
        };
        Lap l{"Ava", 58};
        l.secs += 1;
        ```

        Use `struct` for plain data bundles. Access members with `.` (or `->` through a pointer).
    '''),
    cread('A struct', [
        line('Lap best{"Sam", 57};', ''),
        line('Lap* p = &best;', ''),
        line('p->secs -= 1;', '`->` = dereference + member.'),
        line('std::cout << best.driver << " " << best.secs << "\\n";', '', ('What prints?', ['`Sam 56`', '`Sam 57`'], 0, '')),
    ], output='Sam 56', inc=('iostream', 'string'), pre=[line('struct Lap { std::string driver; int secs = 0; };', '')]),
    teach('Vectors of structs', '''
        `std::vector<Lap>` is the C++ version of a table: each element a row. Loop with `for (const Lap& l : laps)`.
    '''),
    cread('Table', [
        line('std::vector<Lap> laps{{"Ava", 58}, {"Sam", 57}};', ''),
        line('for (const Lap& l : laps) std::cout << l.driver << ":" << l.secs << " ";', ''),
        line('std::cout << "\\n";', '', ('What prints?', ['`Ava:58 Sam:57`', '`Ava Sam`'], 0, '')),
    ], output='Ava:58 Sam:57', inc=('iostream', 'string', 'vector'), pre=[line('struct Lap { std::string driver; int secs = 0; };', '')]),
    quiz(
        ('Access a member through a pointer?', ['`p->member`', '`p.member`'], 0, ''),
        ('What is a struct for?', ['Grouping related data into one type', 'Loops'], 0, ''),
    ),
    typealong('Parts list', '''
        ```
        turbo $900
        seat $300
        Total: $1200
        ```
    ''', ['cpp.struct', 'cpp.vector', 'cpp.string'], [
        walk('Declare `struct Part { std::string name; int price = 0; };`', '', '', 'struct Part {\n    std::string name;\n    int price = 0;\n};', '',
             [pattern('struct', r'struct\s+Part\s*\{', 'Declare the struct.')]),
        walk('In main, build a `std::vector<Part>`, print each and the total', '', '',
             MAIN('std::vector<Part> parts{{"turbo", 900}, {"seat", 300}};\nint total = 0;\nfor (const Part& p : parts) {\n    std::cout << p.name << " $" << p.price << "\\n";\n    total += p.price;\n}\nstd::cout << "Total: $" << total << "\\n";'), '',
             [out('parts', 'turbo $900\nseat $300\nTotal: $1200')]),
    ], start=head('iostream', 'string', 'vector')),
    assignment('Driver struct', '''
        Declare `struct Driver { std::string name; int wins = 0; };`. Build a vector with Ava (3) and Sam (5) and print the name with the most wins.
    ''', ['Prints `Sam`'],
        prog('struct Driver {\n    std::string name;\n    int wins = 0;\n};\n\n' + MAIN('std::vector<Driver> drivers{{"Ava", 3}, {"Sam", 5}};\nconst Driver* top = &drivers[0];\nfor (const Driver& d : drivers) {\n    if (d.wins > top->wins) top = &d;\n}\nstd::cout << top->name << "\\n";'), ('iostream', 'string', 'vector')),
        ['cpp.struct', 'cpp.vector'], [out('Prints `Sam`', 'Sam')], ['Track the best element.']),
], [('What is a struct?', 'A type that groups named member variables.')])

lesson(2, 'Classes', 15, ['cpp.class'], [
    teach('Data plus rules', '''
        A `class` bundles data with the functions allowed to change it. Members are **private** by default:

        ```cpp
        class Tank {
            double litres = 0;             // private
        public:
            void fill(double l) { if (l > 0) litres += l; }
            double level() const { return litres; }
        };
        ```

        Outside code can't set `litres` to -50; it must go through `fill`, which enforces the rule. This is **encapsulation**. (`struct` and `class` differ only in default access.)
    '''),
    cread('Encapsulation', [
        line('Tank t;', ''),
        line('t.fill(40);', ''),
        line('t.fill(-10);', 'Rejected by the rule inside fill.'),
        line('std::cout << t.level() << "\\n";', '', ('What prints?', ['`40`', '`30`'], 0, '')),
    ], output='40', pre=[line('class Tank {', ''), line('    double litres = 0;', ''), line('public:', ''), line('    void fill(double l) { if (l > 0) litres += l; }', ''), line('    double level() const { return litres; }', ''), line('};', '')]),
    teach('Invariants', '''
        An **invariant** is something always true about an object ("litres is never negative", "capacity ≥ size"). Private data plus careful public functions keep invariants safe. That's the real reason for classes.
    '''),
    cread('Defining outside', [
        line('Counter c;', ''),
        line('c.add(); c.add();', ''),
        line('std::cout << c.get() << "\\n";', '', ('What prints?', ['`2`', '`0`'], 0, '')),
    ], output='2', pre=[line('class Counter { int n = 0; public: void add(); int get() const { return n; } };', ''), line('void Counter::add() { ++n; }', '`Counter::` defines a member outside the class (usual in .cpp files).')]),
    quiz(
        ('Default access in a class?', ['private', 'public'], 0, ''),
        ('Why make data private?', ['So rules (invariants) can\'t be bypassed', 'Speed'], 0, ''),
    ),
    typealong('Fuel tank class', '''
        ```
        level 45 / 60
        level 60 / 60
        level 52 / 60
        ```
    ''', ['cpp.class', 'cpp.functions'], [
        walk('Write `class FuelTank` with private `capacity` and `level`, and public `fill`, `burn` (never below 0 or above capacity) and `show()`', '', '',
             'class FuelTank {\n    double capacity = 60;\n    double level = 0;\npublic:\n    void fill(double l) {\n        level += l;\n        if (level > capacity) level = capacity;\n    }\n    void burn(double l) {\n        level -= l;\n        if (level < 0) level = 0;\n    }\n    void show() const {\n        std::cout << "level " << level << " / " << capacity << "\\n";\n    }\n};', '',
             [pattern('class', r'class\s+FuelTank[\s\S]*public\s*:', 'Private data, then public:.')]),
        walk('In main: fill 45, show; fill 30, show; burn 8, show', '', '',
             MAIN('FuelTank t;\nt.fill(45);\nt.show();\nt.fill(30);\nt.show();\nt.burn(8);\nt.show();'), '',
             [out('tank', 'level 45 / 60\nlevel 60 / 60\nlevel 52 / 60')]),
    ], start=head('iostream')),
    assignment('Bank of laps', '''
        Write `class LapTimer` with private `std::vector<int> laps` and public `void add(int secs)` (ignore secs ≤ 0), `int count() const`, `int best() const` (0 if empty). Add 58, -1, 57; print `count best` → `2 57`.
    ''', ['Prints `2 57`'],
        prog('class LapTimer {\n    std::vector<int> laps;\npublic:\n    void add(int secs) {\n        if (secs > 0) laps.push_back(secs);\n    }\n    int count() const { return static_cast<int>(laps.size()); }\n    int best() const {\n        if (laps.empty()) return 0;\n        int b = laps[0];\n        for (int t : laps) {\n            if (t < b) b = t;\n        }\n        return b;\n    }\n};\n\n' + MAIN('LapTimer t;\nt.add(58);\nt.add(-1);\nt.add(57);\nstd::cout << t.count() << " " << t.best() << "\\n";'), ('iostream', 'vector')),
        ['cpp.class', 'cpp.vector'], [out('Prints `2 57`', '2 57')], ['Rules inside add.']),
], [('What is encapsulation?', 'Keeping data private so only member functions can change it.')])

lesson(3, 'Constructors', 15, ['cpp.ctor'], [
    teach('Building valid objects', '''
        A **constructor** runs when an object is created and should leave it valid. Use the **member initialiser list**:

        ```cpp
        class Car {
            std::string model;
            int hp;
        public:
            Car(std::string m, int h) : model(std::move(m)), hp(h) {}
        };
        Car rx7{"RX-7", 255};
        ```

        Mark one-argument constructors `explicit` to stop surprise conversions.
    '''),
    cread('Initialiser list', [
        line('Car c{"S13", 205};', ''),
        line('std::cout << c.describe() << "\\n";', '', ('What prints?', ['`S13 (205 hp)`', '` (0 hp)`'], 0, '')),
    ], output='S13 (205 hp)', inc=('iostream', 'string'),
       pre=[line('class Car {', ''), line('    std::string model; int hp;', ''), line('public:', ''), line('    Car(std::string m, int h) : model(m), hp(h) {}', 'Initialise members directly.'), line('    std::string describe() const { return model + " (" + std::to_string(hp) + " hp)"; }', ''), line('};', '')]),
    teach('Validating in the constructor', '''
        If the arguments are invalid, throw (Module 12) so an invalid object can never exist. Several constructors can coexist (overloading), and one can delegate to another: `Car() : Car("unknown", 0) {}`.
    '''),
    cread('Delegating constructor', [
        line('Car a;', ''),
        line('std::cout << a.describe() << "\\n";', '', ('What prints?', ['`unknown (0 hp)`', 'An error'], 0, '')),
    ], output='unknown (0 hp)', inc=('iostream', 'string'),
       pre=[line('class Car {', ''), line('    std::string model; int hp;', ''), line('public:', ''), line('    Car(std::string m, int h) : model(m), hp(h) {}', ''), line('    Car() : Car("unknown", 0) {}', 'Delegates to the other constructor.'), line('    std::string describe() const { return model + " (" + std::to_string(hp) + " hp)"; }', ''), line('};', '')]),
    quiz(
        ('Preferred way to set members in a constructor?', ['Member initialiser list', 'Assignment in the body'], 0, ''),
        ('Why `explicit`?', ['Prevents accidental conversions', 'Makes it public'], 0, ''),
    ),
    typealong('Driver class', '''
        ```
        #7 Ava
        #0 Rookie
        ```
    ''', ['cpp.ctor', 'cpp.class', 'cpp.string'], [
        walk('Write `class Driver` with `int number` and `std::string name`, a two-argument constructor, a default constructor delegating to `(0, "Rookie")`, and `std::string tag() const`', '', '',
             'class Driver {\n    int number;\n    std::string name;\npublic:\n    Driver(int n, std::string nm) : number(n), name(std::move(nm)) {}\n    Driver() : Driver(0, "Rookie") {}\n    std::string tag() const { return "#" + std::to_string(number) + " " + name; }\n};', '`std::move` hands the string over instead of copying it.',
             [pattern('ctor', r'Driver\s*\(\s*\)\s*:\s*Driver\s*\(', 'Delegate from the default constructor.')]),
        walk('Print the tags of `Driver{7, "Ava"}` and `Driver{}`', '', '', MAIN('Driver a{7, "Ava"};\nDriver b;\nstd::cout << a.tag() << "\\n" << b.tag() << "\\n";'), '',
             [out('tags', '#7 Ava\n#0 Rookie')]),
    ], start=head('iostream', 'string', 'utility')),
    assignment('Part with constructor', '''
        Write `class Part` with private `name` and `price`, a constructor `Part(std::string n, int p)` using an initialiser list, and `std::string label() const` returning `name: $price`. Print `Part{"turbo", 900}.label()`.
    ''', ['Prints `turbo: $900`', 'Uses an initialiser list'],
        prog('class Part {\n    std::string name;\n    int price;\npublic:\n    Part(std::string n, int p) : name(n), price(p) {}\n    std::string label() const { return name + ": $" + std::to_string(price); }\n};\n\n' + MAIN('std::cout << Part{"turbo", 900}.label() << "\\n";'), ('iostream', 'string')),
        ['cpp.ctor', 'cpp.class'], [out('Prints `turbo: $900`', 'turbo: $900'), pattern('Uses an initialiser list', r'\)\s*:\s*name\s*\(', 'Use `: name(n), price(p)`.')], ['`std::to_string(price)`.']),
], [('What should a constructor guarantee?', 'That the new object is valid.')])

lesson(4, 'const members and static', 12, ['cpp.const-member'], [
    teach('const member functions', '''
        A member function marked `const` promises not to change the object:

        ```cpp
        int level() const { return litres; }
        ```

        Only `const` functions can be called on a `const` object or through a `const&`. Mark every getter `const`.

        **static** members belong to the class, not each object: `static int created;` counts all cars ever built.
    '''),
    cread('const object', [
        line('const Gauge g{88};', ''),
        line('std::cout << g.read() << "\\n";', 'read() is const, so this is allowed.', ('What prints?', ['`88`', 'An error'], 0, '')),
    ], output='88', pre=[line('struct Gauge { int value; int read() const { return value; } };', '')]),
    teach('static counters', '''
        ```cpp
        class Car {
        public:
            static inline int built = 0;   // C++17 inline static
            Car() { ++built; }
        };
        Car::built;
        ```
    '''),
    cread('Counting objects', [
        line('Car a, b, c;', ''),
        line('std::cout << Car::built << "\\n";', '', ('What prints?', ['`3`', '`1`'], 0, '')),
    ], output='3', pre=[line('struct Car { static inline int built = 0; Car() { ++built; } };', '')]),
    quiz(
        ('What may a const member function NOT do?', ['Modify the object', 'Return a value'], 0, ''),
        ('A static member belongs to...', ['the class', 'each object'], 0, ''),
    ),
    typealong('Ticket machine', '''
        ```
        ticket 1 for Ava
        ticket 2 for Sam
        issued 2
        ```
    ''', ['cpp.const-member', 'cpp.ctor', 'cpp.class'], [
        walk('Write `class Ticket` with `static inline int issued = 0;`, a constructor taking a name that assigns `id = ++issued`, and a const `print()`', '', '',
             'class Ticket {\n    int id;\n    std::string who;\npublic:\n    static inline int issued = 0;\n    explicit Ticket(std::string name) : id(++issued), who(std::move(name)) {}\n    void print() const { std::cout << "ticket " << id << " for " << who << "\\n"; }\n};', '',
             [pattern('static', r'static\s+inline\s+int\s+issued', 'Declare the static counter.')]),
        walk('Create two tickets, print them, then print `issued N`', '', '', MAIN('const Ticket a{"Ava"};\nconst Ticket b{"Sam"};\na.print();\nb.print();\nstd::cout << "issued " << Ticket::issued << "\\n";'), 'print() works on const objects because it is const.',
             [out('tickets', 'ticket 1 for Ava\nticket 2 for Sam\nissued 2')]),
    ], start=head('iostream', 'string', 'utility')),
    assignment('Const getter', '''
        Write `class Speedo` with private `int mph` (constructor sets it) and `int kmh() const` returning `mph * 1609 / 1000`. Create `const Speedo s{100};` and print `s.kmh()`.
    ''', ['Prints `160`', 'kmh is const'],
        prog('class Speedo {\n    int mph;\npublic:\n    explicit Speedo(int m) : mph(m) {}\n    int kmh() const { return mph * 1609 / 1000; }\n};\n\n' + MAIN('const Speedo s{100};\nstd::cout << s.kmh() << "\\n";')), ['cpp.const-member', 'cpp.ctor'],
        [out('Prints `160`', '160'), pattern('kmh is const', r'kmh\s*\(\s*\)\s*const', 'Mark kmh const.')], ['Integer maths.']),
], [('Why mark getters const?', 'So they can be used on const objects and promise not to modify.')])
