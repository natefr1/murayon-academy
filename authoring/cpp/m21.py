# C++ Module 21: architecture.
MOD[0] = 'cpp-m21'

CONCEPTS.update({
    'cpp.strong-types': 'strong types and value semantics',
    'cpp.pimpl': 'PIMPL and stable interfaces',
    'cpp.layers': 'layering and dependency inversion',
})

lesson(1, 'Strong types', 15, ['cpp.strong-types'], [
    teach('Make wrong code not compile', '''
        `void setBoost(double psi, double rpm)` invites swapped arguments. Wrap units in tiny types:

        ```cpp
        struct Psi { double v; };
        struct Rpm { double v; };
        void setBoost(Psi p, Rpm r);
        setBoost(Psi{14.7}, Rpm{6500});   // setBoost(Rpm{..}, Psi{..}) won't compile
        ```

        They cost nothing at run time. Value types (copyable, comparable, no identity) are the easiest code to reason about.
    '''),
    cread('Units that can\'t mix', [
        line('Metres d{1609};', ''),
        line('std::cout << toMiles(d).v << "\\n";', '`toMiles(Seconds{..})` would not compile.', ('What prints?', ['`1`', '`1609`'], 0, '')),
    ], output='1', pre=[line('struct Metres { double v; };', ''), line('struct Miles { double v; };', ''), line('Miles toMiles(Metres m) { return {m.v / 1609}; }', '')]),
    teach('Comparisons for free', '''
        C++20 can generate all comparison operators: `auto operator<=>(const Lap&) const = default;` plus `bool operator==(const Lap&) const = default;`. Value types then sort and compare naturally.
    '''),
    cread('Defaulted comparison', [
        line('std::cout << (LapTime{57} < LapTime{58}) << (LapTime{58} == LapTime{58}) << "\\n";', '', ('What prints?', ['`11`', '`10`'], 0, '')),
    ], output='11', inc=('compare', 'iostream'), pre=[line('struct LapTime { int ms; auto operator<=>(const LapTime&) const = default; };', 'Gives <, >, <=, >=, == and !=.')]),
    quiz(
        ('Run-time cost of a struct wrapping a double?', ['None after optimisation', 'A heap allocation'], 0, ''),
        ('What does `<=> = default` give?', ['All comparison operators', 'Only ==' ], 0, ''),
    ),
    typealong('Typed money', '''
        ```
        $12.50 + $7.25 = $19.75
        ```
    ''', ['cpp.strong-types', 'cpp.operators'], [
        walk('Write `struct Cents { long long v; }` with `operator+` and `operator<<` printing dollars with 2 decimals', 'Money in integer cents avoids float rounding.', '',
             'struct Cents {\n    long long v;\n    Cents operator+(Cents o) const { return {v + o.v}; }\n    auto operator<=>(const Cents&) const = default;\n};\n\nstd::ostream& operator<<(std::ostream& os, Cents c) {\n    return os << "$" << c.v / 100 << "." << std::setw(2) << std::setfill(\'0\') << c.v % 100;\n}', '',
             [pattern('cents', r'struct\s+Cents', 'Write Cents.')]),
        walk('Print `Cents{1250} + Cents{725}` in a sentence', '', '', MAIN('Cents a{1250}, b{725};\nstd::cout << a << " + " << b << " = " << a + b << "\\n";'), '',
             [out('money', '$12.50 + $7.25 = $19.75')]),
    ], start=head('compare', 'iomanip', 'iostream')),
    assignment('Kilograms', '''
        Write `struct Kg { double v; auto operator<=>(const Kg&) const = default; };` and `Kg heavier(Kg a, Kg b)` returning the larger. Print `heavier(Kg{1260.5}, Kg{1240}).v`.
    ''', ['Prints `1260.5`'],
        prog('struct Kg {\n    double v;\n    auto operator<=>(const Kg&) const = default;\n};\n\nKg heavier(Kg a, Kg b) {\n    return a > b ? a : b;\n}\n\n' + MAIN('std::cout << heavier(Kg{1260.5}, Kg{1240}).v << "\\n";'), ('compare', 'iostream')),
        ['cpp.strong-types'], [out('Prints `1260.5`', '1260.5')], ['Defaulted <=> gives >.']),
], [('What is a strong type?', 'A distinct wrapper type so values with different meanings can\'t be mixed.')])

lesson(2, 'PIMPL', 15, ['cpp.pimpl'], [
    teach('Hiding implementation', '''
        Changing a class's private members forces every file including its header to recompile, and breaks binary compatibility for libraries. **PIMPL** ("pointer to implementation") hides them:

        ```cpp
        // engine.h
        class Engine {
        public:
            Engine(); ~Engine();
            int hp() const;
        private:
            struct Impl;
            std::unique_ptr<Impl> impl;
        };
        // engine.cpp defines struct Engine::Impl { ... }
        ```

        The header never changes when internals do.
    '''),
    cread('PIMPL in one file', [
        line('Engine e;', ''),
        line('std::cout << e.hp() << "\\n";', '', ('What prints?', ['`255`', '`0`'], 0, '')),
    ], output='255', inc=('iostream', 'memory'),
       pre=[line('class Engine { public: Engine(); ~Engine(); int hp() const; private: struct Impl; std::unique_ptr<Impl> impl; };', 'The "header" part.'),
            line('struct Engine::Impl { int rotors = 2; int perRotor = 127; };', 'The "cpp" part: free to change.'),
            line('Engine::Engine() : impl(std::make_unique<Impl>()) {}', ''),
            line('Engine::~Engine() = default;', 'Defined where Impl is complete.'),
            line('int Engine::hp() const { return impl->rotors * impl->perRotor + 1; }', '')]),
    teach('Costs', '''
        One heap allocation and one indirection per call. Worth it for library boundaries and heavy headers; not for tiny hot value types.
    '''),
    cread('Why the destructor is out-of-line', [
        line('std::cout << "unique_ptr<Impl> needs Impl complete where it is destroyed\\n";', 'So ~Engine() is defined in the .cpp, after Impl.'),
    ], output='unique_ptr<Impl> needs Impl complete where it is destroyed'),
    quiz(
        ('What does PIMPL buy you?', ['Stable headers and faster rebuilds', 'Faster calls'], 0, ''),
        ('Why define the destructor in the .cpp?', ['Impl must be complete there', 'Style'], 0, ''),
    ),
    typealong('Telemetry facade', '''
        ```
        samples 3, peak 9000
        ```
    ''', ['cpp.pimpl', 'cpp.unique-ptr', 'cpp.vector'], [
        walk('Write the "header": `class Telemetry` with constructor, destructor, `record(int)`, `summary()` and a `std::unique_ptr<Impl>`', '', '',
             'class Telemetry {\npublic:\n    Telemetry();\n    ~Telemetry();\n    void record(int rpm);\n    std::string summary() const;\nprivate:\n    struct Impl;\n    std::unique_ptr<Impl> impl;\n};', '',
             [pattern('hdr', r'struct\s+Impl\s*;[\s\S]*std::unique_ptr\s*<\s*Impl\s*>', 'Forward-declare Impl and hold it.')]),
        walk('Write the "cpp": define `Impl` with a vector, the special members and both functions; use it in main', '', '',
             'struct Telemetry::Impl {\n    std::vector<int> samples;\n};\n\nTelemetry::Telemetry() : impl(std::make_unique<Impl>()) {}\nTelemetry::~Telemetry() = default;\n\nvoid Telemetry::record(int rpm) {\n    impl->samples.push_back(rpm);\n}\n\nstd::string Telemetry::summary() const {\n    int peak = 0;\n    for (int r : impl->samples) peak = std::max(peak, r);\n    return "samples " + std::to_string(impl->samples.size()) + ", peak " + std::to_string(peak);\n}\n\n' + MAIN('Telemetry t;\nfor (int r : {4000, 9000, 7000}) t.record(r);\nstd::cout << t.summary() << "\\n";'), '',
             [out('pimpl', 'samples 3, peak 9000')]),
    ], start=head('algorithm', 'iostream', 'memory', 'string', 'vector')),
    assignment('Hidden counter', '''
        Write `class Counter` using PIMPL (`struct Impl { int n = 0; };`) with `add()` and `int get() const`. Add three times and print `3`.
    ''', ['Prints `3`', 'Uses PIMPL'],
        prog('class Counter {\npublic:\n    Counter();\n    ~Counter();\n    void add();\n    int get() const;\nprivate:\n    struct Impl;\n    std::unique_ptr<Impl> impl;\n};\n\nstruct Counter::Impl {\n    int n = 0;\n};\n\nCounter::Counter() : impl(std::make_unique<Impl>()) {}\nCounter::~Counter() = default;\nvoid Counter::add() { ++impl->n; }\nint Counter::get() const { return impl->n; }\n\n' + MAIN('Counter c;\nc.add();\nc.add();\nc.add();\nstd::cout << c.get() << "\\n";'), ('iostream', 'memory')),
        ['cpp.pimpl', 'cpp.unique-ptr'], [out('Prints `3`', '3'), pattern('Uses PIMPL', r'struct\s+Impl\s*;', 'Forward-declare Impl.')], ['Mirror Telemetry.']),
], [('What is PIMPL?', 'Hiding a class\'s private members behind a pointer to an implementation struct.')])

lesson(3, 'Layers and dependency inversion', 15, ['cpp.layers'], [
    teach('High-level code shouldn\'t know details', '''
        In a well-layered program:

        ```text
        app (main, UI)  →  domain (rules: lap timing, pricing)  ←  infrastructure (files, network, GPU)
        ```

        The **domain** defines interfaces it needs (`LapStore`, `Clock`); infrastructure implements them. Dependencies point **towards** the domain (dependency inversion). The domain then compiles and tests without any OS, file or network code.
    '''),
    cread('Domain owns the interface', [
        line('MemoryStore store;', 'Infrastructure.'),
        line('Timing timing(store);', 'Domain gets the interface.'),
        line('timing.record(58); timing.record(57);', ''),
        line('std::cout << store.saved.size() << " best " << timing.best() << "\\n";', '', ('What prints?', ['`2 best 57`', '`0 best 0`'], 0, '')),
    ], output='2 best 57', inc=('algorithm', 'iostream', 'vector'),
       pre=[line('struct LapStore { virtual void save(int) = 0; virtual ~LapStore() = default; };', 'Domain interface.'),
            line('class Timing { LapStore& store; int bestLap = 1 << 30; public: explicit Timing(LapStore& s) : store(s) {} void record(int t) { store.save(t); bestLap = std::min(bestLap, t); } int best() const { return bestLap; } };', 'Domain logic.'),
            line('struct MemoryStore : LapStore { std::vector<int> saved; void save(int t) override { saved.push_back(t); } };', 'Infrastructure detail.')]),
    teach('Modules of a real system', '''
        A turbo simulator might have `core/` (physics, units: no dependencies), `io/` (CSV, binary logs), `render/` (OpenGL/Vulkan), `app/`. Enforce the direction in CMake: `core` links to nothing.
    '''),
    read('CMake layering (reference)', [
        line('add_library(core src/core/turbo.cpp)          # no target_link_libraries', ''),
        line('add_library(io src/io/csv.cpp)', ''),
        line('target_link_libraries(io PUBLIC core)', ''),
        line('add_executable(sim src/app/main.cpp)', ''),
        line('target_link_libraries(sim PRIVATE core io)', ''),
    ], intro='Read along.'),
    quiz(
        ('Who defines the storage interface?', ['The domain (high-level) layer', 'The database code'], 0, ''),
        ('Benefit of a dependency-free core?', ['Testable and portable logic', 'Smaller binaries'], 0, ''),
    ),
    typealong('Turbo sim layers', '''
        ```
        logged: 1.0 bar @ 4000
        logged: 1.4 bar @ 6000
        peak 1.4 bar
        ```
    ''', ['cpp.layers', 'cpp.abstract', 'cpp.refs'], [
        walk('Domain: write `struct Sink { virtual void log(double bar, int rpm) = 0; virtual ~Sink() = default; };` and `class TurboModel` using a `Sink&` that computes boost = rpm / 5000 + 0.2 and tracks peak', '', '',
             'struct Sink {\n    virtual void log(double bar, int rpm) = 0;\n    virtual ~Sink() = default;\n};\n\nclass TurboModel {\n    Sink& sink;\n    double peak = 0;\npublic:\n    explicit TurboModel(Sink& s) : sink(s) {}\n    void step(int rpm) {\n        double bar = rpm / 5000.0 + 0.2;\n        peak = std::max(peak, bar);\n        sink.log(bar, rpm);\n    }\n    double peakBar() const { return peak; }\n};', '',
             [pattern('domain', r'class\s+TurboModel', 'Write the model.')]),
        walk('Infrastructure: `struct ConsoleSink : Sink` printing `logged: X bar @ RPM` (1 decimal); app: run 4000 and 6000 rpm, then print the peak', '', '',
             'struct ConsoleSink : Sink {\n    void log(double bar, int rpm) override {\n        std::cout << "logged: " << std::fixed << std::setprecision(1) << bar << " bar @ " << rpm << "\\n";\n    }\n};\n\n' + MAIN('ConsoleSink console;\nTurboModel model(console);\nmodel.step(4000);\nmodel.step(6000);\nstd::cout << "peak " << model.peakBar() << " bar\\n";'), '',
             [out('layers', 'logged: 1.0 bar @ 4000\nlogged: 1.4 bar @ 6000\npeak 1.4 bar')]),
    ], start=head('algorithm', 'iomanip', 'iostream')),
    assignment('Price rules with a tax port', '''
        Write `struct TaxPort { virtual double rate() const = 0; virtual ~TaxPort() = default; };`, `struct TexasTax : TaxPort` (0.0825), and `double total(double price, const TaxPort& tax)` returning `price * (1 + tax.rate())`. Print `total(100, TexasTax{})`.
    ''', ['Prints `108.25`'],
        prog('struct TaxPort {\n    virtual double rate() const = 0;\n    virtual ~TaxPort() = default;\n};\n\nstruct TexasTax : TaxPort {\n    double rate() const override { return 0.0825; }\n};\n\ndouble total(double price, const TaxPort& tax) {\n    return price * (1 + tax.rate());\n}\n\n' + MAIN('std::cout << total(100, TexasTax{}) << "\\n";')),
        ['cpp.layers', 'cpp.abstract'], [out('Prints `108.25`', '108.25')], ['The rule depends only on the interface.']),
], [('What is dependency inversion?', 'High-level code defines interfaces; low-level code implements them.')])
