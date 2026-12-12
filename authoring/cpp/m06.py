# C++ Module 6: memory management.
MOD[0] = 'cpp-m06'

CONCEPTS.update({
    'cpp.stack-heap': 'stack vs heap, new and delete',
    'cpp.raii': 'RAII: destructors free resources',
    'cpp.unique-ptr': 'std::unique_ptr',
    'cpp.shared-ptr': 'std::shared_ptr and weak_ptr',
})

lesson(1, 'Stack and heap', 15, ['cpp.stack-heap'], [
    teach('Two places for data', '''
        - **Stack**: local variables. Fast, automatic: freed when the function returns. Limited size.
        - **Heap** (free store): memory you request at run time with `new` and must return with `delete`.

        ```cpp
        int* big = new int[1'000'000];   // heap
        ...
        delete[] big;                    // you must free it
        ```

        Forget `delete` → **memory leak**. Delete twice → crash. Use after delete → **dangling pointer**. These bugs are why modern C++ avoids raw `new`/`delete` (next lessons).
    '''),
    cread('new and delete', [
        line('int* hp = new int(255);', 'One int on the heap.'),
        line('*hp += 50;', ''),
        line('std::cout << *hp << "\\n";', ''),
        line('delete hp;', 'Give it back. hp now dangles: never use it again.'),
        line('hp = nullptr;', '', ('What prints?', ['`305`', '`255`'], 0, '')),
    ], output='305'),
    teach('Lifetimes', '''
        A stack object dies at the end of its scope `{ }`. Returning a pointer or reference to a local is a dangling-pointer bug:

        ```cpp
        int* bad() { int x = 5; return &x; }   // x is gone after return
        ```
    '''),
    cread('Scope ends lifetime', [
        line('int total = 0;', ''),
        line('{', ''),
        line('    int lap = 58;', 'lap lives only inside these braces.'),
        line('    total += lap;', ''),
        line('}', ''),
        line('std::cout << total << "\\n";', '', ('What prints?', ['`58`', 'An error'], 0, '')),
    ], output='58'),
    quiz(
        ('Who frees stack variables?', ['The compiler, automatically at scope end', 'You, with delete'], 0, ''),
        ('`new` without `delete` causes...', ['a memory leak', 'a compile error'], 0, ''),
        ('Returning `&local` gives...', ['a dangling pointer', 'a safe copy'], 0, ''),
    ),
    typealong('Heap buffer', '''
        ```
        Buffer of 5: 0 2 4 6 8
        ```
    ''', ['cpp.stack-heap', 'cpp.ptr-arith'], [
        walk('In main, allocate `new int[5]`, fill with `i * 2`, print, then `delete[]` it', 'Arrays from `new[]` need `delete[]`.', '',
             MAIN('int n = 5;\nint* buf = new int[n];\nfor (int i = 0; i < n; ++i) buf[i] = i * 2;\nstd::cout << "Buffer of " << n << ":";\nfor (int i = 0; i < n; ++i) std::cout << " " << buf[i];\nstd::cout << "\\n";\ndelete[] buf;'), '',
             [out('buf', 'Buffer of 5: 0 2 4 6 8'), pattern('freed', r'delete\s*\[\s*\]\s*buf', 'Free it with `delete[] buf;`.')]),
    ], start=head('iostream')),
    assignment('Heap counter', '''
        Allocate one `int` on the heap with `new int(0)`, add 1 to it three times through the pointer, print it, then `delete` it.
    ''', ['Prints `3`', 'Deletes the int'],
        prog(MAIN('int* count = new int(0);\nfor (int i = 0; i < 3; ++i) ++*count;\nstd::cout << *count << "\\n";\ndelete count;')), ['cpp.stack-heap', 'cpp.pointers'],
        [out('Prints `3`', '3'), pattern('Deletes the int', r'delete\s+count', 'Free it with `delete count;`.')], ['`++*count`.']),
], [('Stack vs heap?', 'Stack: automatic, scoped. Heap: manual new/delete, lives until freed.')])

lesson(2, 'RAII', 15, ['cpp.raii'], [
    teach('Tie resources to object lifetime', '''
        **RAII** (Resource Acquisition Is Initialisation) is the core idea of C++: a class acquires a resource in its **constructor** and releases it in its **destructor** (`~Name()`), which runs automatically when the object goes out of scope, even if an exception is thrown.

        ```cpp
        class Buffer {
            int* data;
        public:
            Buffer(int n) : data(new int[n]) {}
            ~Buffer() { delete[] data; }
        };
        ```

        `std::vector`, `std::string`, files and locks all work this way. You never write `delete` yourself.
    '''),
    cread('Destructor runs at scope end', [
        line('{', ''),
        line('    Tracer t("engine");', ''),
        line('    std::cout << "working\\n";', ''),
        line('}', 'Here t is destroyed.'),
        line('std::cout << "after\\n";', '', ('What is the third line?', ['`free engine`', '`after`'], 0, '')),
    ], output='open engine\nworking\nfree engine\nafter', inc=('iostream', 'string'),
       pre=[line('struct Tracer {', ''), line('    std::string name;', ''), line('    Tracer(std::string n) : name(n) { std::cout << "open " << name << "\\n"; }', 'Constructor.'), line('    ~Tracer() { std::cout << "free " << name << "\\n"; }', 'Destructor.'), line('};', '')]),
    teach('Reverse order', '''
        Objects are destroyed in **reverse** order of creation. That's exactly right for dependent resources: a file closes before the lock protecting it is released.
    '''),
    cread('Order', [
        line('Tracer a("first");', ''),
        line('Tracer b("second");', ''),
    ], output='open first\nopen second\nfree second\nfree first', inc=('iostream', 'string'),
       pre=[line('struct Tracer {', ''), line('    std::string name;', ''), line('    Tracer(std::string n) : name(n) { std::cout << "open " << name << "\\n"; }', ''), line('    ~Tracer() { std::cout << "free " << name << "\\n"; }', ''), line('};', '')]),
    quiz(
        ('When does a destructor run?', ['When the object goes out of scope', 'Only if you call it'], 0, ''),
        ('Destruction order?', ['Reverse of creation', 'Same as creation'], 0, ''),
    ),
    typealong('RAII buffer', '''
        ```
        alloc 3
        sum 6
        release 3
        ```
    ''', ['cpp.raii', 'cpp.stack-heap'], [
        walk('Write `class Buffer` owning `int* data` and `int n`: constructor allocates and prints `alloc n`; destructor prints `release n` and frees; `int& at(int i)`', '', '',
             'class Buffer {\n    int* data;\n    int n;\npublic:\n    explicit Buffer(int size) : data(new int[size]{}), n(size) {\n        std::cout << "alloc " << n << "\\n";\n    }\n    ~Buffer() {\n        std::cout << "release " << n << "\\n";\n        delete[] data;\n    }\n    int& at(int i) { return data[i]; }\n    int size() const { return n; }\n};', '`new int[size]{}` zero-fills.',
             [pattern('dtor', r'~Buffer\s*\(\s*\)', 'Write the destructor.')]),
        walk('In main, create `Buffer b(3)`, fill with 1, 2, 3, and print the sum (no delete!)', '', '',
             MAIN('Buffer b(3);\nfor (int i = 0; i < b.size(); ++i) b.at(i) = i + 1;\nint s = 0;\nfor (int i = 0; i < b.size(); ++i) s += b.at(i);\nstd::cout << "sum " << s << "\\n";'), 'The destructor frees memory when main ends.',
             [out('raii', 'alloc 3\nsum 6\nrelease 3')]),
    ], start=head('iostream')),
    assignment('Scope guard', '''
        Write `struct Guard { std::string name; Guard(std::string n); ~Guard(); }` that prints `enter NAME` and `leave NAME`. In main, create `Guard g("pit")` inside braces, print `inside`, then print `outside` after the braces.
    ''', ['Prints `enter pit`, `inside`, `leave pit`, `outside`'],
        prog('struct Guard {\n    std::string name;\n    Guard(std::string n) : name(n) { std::cout << "enter " << name << "\\n"; }\n    ~Guard() { std::cout << "leave " << name << "\\n"; }\n};\n\n' + MAIN('{\n    Guard g("pit");\n    std::cout << "inside\\n";\n}\nstd::cout << "outside\\n";'), ('iostream', 'string')),
        ['cpp.raii'], [out('Prints `enter pit`, `inside`, `leave pit`, `outside`', 'enter pit\ninside\nleave pit\noutside')], ['Same as Tracer.']),
], [('What is RAII?', 'Acquiring resources in constructors and releasing them in destructors.')])

lesson(3, 'unique_ptr', 15, ['cpp.unique-ptr'], [
    teach('One owner', '''
        `std::unique_ptr<T>` (in `<memory>`) owns a heap object and deletes it automatically. It can't be copied, only **moved**, so there's always exactly one owner:

        ```cpp
        auto engine = std::make_unique<Engine>(255);
        engine->start();                    // -> calls through a pointer
        auto other = std::move(engine);     // ownership transferred; engine is now null
        ```

        Default choice for heap objects. Never write `new` yourself; use `make_unique`.
    '''),
    cread('Automatic delete', [
        line('auto hp = std::make_unique<int>(255);', ''),
        line('*hp += 50;', ''),
        line('std::cout << *hp << "\\n";', 'No delete needed.', ('What prints?', ['`305`', '`255`'], 0, '')),
    ], output='305', inc=('iostream', 'memory')),
    teach('Ownership in signatures', '''
        - `void use(const Engine& e)`: borrow, no ownership.
        - `void take(std::unique_ptr<Engine> e)`: the function takes ownership (caller must `std::move`).
        - `std::unique_ptr<Engine> build()`: the caller receives ownership.

        Types now say who frees what.
    '''),
    cread('Moving ownership', [
        line('auto a = std::make_unique<int>(7);', ''),
        line('auto b = std::move(a);', ''),
        line('std::cout << (a == nullptr) << " " << *b << "\\n";', '', ('What prints?', ['`1 7`', '`0 7`'], 0, '')),
    ], output='1 7', inc=('iostream', 'memory')),
    quiz(
        ('Can you copy a unique_ptr?', ['No, only move it', 'Yes'], 0, ''),
        ('How should you create one?', ['`std::make_unique<T>(...)`', '`new`'], 0, ''),
    ),
    typealong('Garage of engines', '''
        ```
        built 255
        built 205
        total 460
        scrap 255
        scrap 205
        ```
    ''', ['cpp.unique-ptr', 'cpp.raii', 'cpp.vector'], [
        walk('Write `struct Engine { int hp; Engine(int h); ~Engine(); }` printing `built hp` and `scrap hp`', '', '',
             'struct Engine {\n    int hp;\n    explicit Engine(int h) : hp(h) { std::cout << "built " << hp << "\\n"; }\n    ~Engine() { std::cout << "scrap " << hp << "\\n"; }\n};', '',
             [pattern('engine', r'struct\s+Engine', 'Write the struct.')]),
        walk('In main, keep `std::vector<std::unique_ptr<Engine>>`, add two with `make_unique`, print the total hp', '', '',
             MAIN('std::vector<std::unique_ptr<Engine>> garage;\ngarage.push_back(std::make_unique<Engine>(255));\ngarage.push_back(std::make_unique<Engine>(205));\nint total = 0;\nfor (const auto& e : garage) total += e->hp;\nstd::cout << "total " << total << "\\n";'), 'When the vector dies it destroys its elements (front to back here), and each unique_ptr frees its engine.',
             [out('garage', 'built 255\nbuilt 205\ntotal 460\nscrap 255\nscrap 205')]),
    ], start=head('iostream', 'memory', 'vector')),
    assignment('Factory', '''
        Write `std::unique_ptr<int> makeTank(int litres)` returning `std::make_unique<int>(litres)`. In main take ownership, add 10 through it, and print the value.
    ''', ['Prints `60` for makeTank(50)', 'Uses make_unique'],
        prog('std::unique_ptr<int> makeTank(int litres) {\n    return std::make_unique<int>(litres);\n}\n\n' + MAIN('auto tank = makeTank(50);\n*tank += 10;\nstd::cout << *tank << "\\n";'), ('iostream', 'memory')),
        ['cpp.unique-ptr'], [out('Prints `60` for makeTank(50)', '60'), pattern('Uses make_unique', r'make_unique', 'Use std::make_unique.')], ['Return by value.']),
], [('What does unique_ptr guarantee?', 'Exactly one owner, which deletes the object automatically.')])

lesson(4, 'shared_ptr and weak_ptr', 12, ['cpp.shared-ptr'], [
    teach('Shared ownership', '''
        `std::shared_ptr<T>` keeps a **reference count**; the object is deleted when the last owner goes away:

        ```cpp
        auto track = std::make_shared<Track>("COTA");
        auto copy = track;           // count = 2
        track.use_count();           // 2
        ```

        Costs more than unique_ptr (atomic counting). Use it only when ownership is genuinely shared. Two objects holding shared_ptrs to each other **never** get freed (a cycle); break cycles with `std::weak_ptr`, a non-owning observer.
    '''),
    cread('Counting', [
        line('auto a = std::make_shared<int>(58);', ''),
        line('{', ''),
        line('    auto b = a;', ''),
        line('    std::cout << a.use_count() << " ";', ''),
        line('}', ''),
        line('std::cout << a.use_count() << "\\n";', '', ('What prints?', ['`2 1`', '`1 1`'], 0, '')),
    ], output='2 1', inc=('iostream', 'memory')),
    teach('weak_ptr', '''
        ```cpp
        std::weak_ptr<Car> watcher = car;
        if (auto c = watcher.lock()) { ... }   // still alive?
        ```

        `lock()` gives a shared_ptr if the object still exists, or null if it's gone.
    '''),
    cread('Expired', [
        line('std::weak_ptr<int> w;', ''),
        line('{', ''),
        line('    auto s = std::make_shared<int>(7);', ''),
        line('    w = s;', ''),
        line('    std::cout << (w.lock() ? "alive " : "gone ");', ''),
        line('}', ''),
        line('std::cout << (w.lock() ? "alive" : "gone") << "\\n";', '', ('What prints?', ['`alive gone`', '`alive alive`'], 0, '')),
    ], output='alive gone', inc=('iostream', 'memory')),
    quiz(
        ('When is a shared_ptr object deleted?', ['When the last owner is gone', 'Immediately'], 0, ''),
        ('What breaks reference cycles?', ['`std::weak_ptr`', 'More shared_ptrs'], 0, ''),
    ),
    typealong('Shared track', '''
        ```
        owners: 3
        owners: 1
        COTA still open
        ```
    ''', ['cpp.shared-ptr', 'cpp.string'], [
        walk('In main, make a shared `std::string` "COTA", copy it into two `std::shared_ptr` held in a vector, print the count, clear the vector, print again, then a weak_ptr check', '', '',
             MAIN('auto track = std::make_shared<std::string>("COTA");\nstd::vector<std::shared_ptr<std::string>> sessions{track, track};\nstd::cout << "owners: " << track.use_count() << "\\n";\nsessions.clear();\nstd::cout << "owners: " << track.use_count() << "\\n";\nstd::weak_ptr<std::string> watch = track;\nif (auto t = watch.lock()) std::cout << *t << " still open\\n";'), '',
             [out('shared', 'owners: 3\nowners: 1\nCOTA still open')]),
    ], start=head('iostream', 'memory', 'string', 'vector')),
    assignment('Watcher', '''
        Create `std::weak_ptr<int> w;`. Inside braces make `auto s = std::make_shared<int>(255);`, assign it to `w`, and print `*w.lock()`. After the braces print `expired` if `w.expired()`.
    ''', ['Prints `255` then `expired`'],
        prog(MAIN('std::weak_ptr<int> w;\n{\n    auto s = std::make_shared<int>(255);\n    w = s;\n    std::cout << *w.lock() << "\\n";\n}\nif (w.expired()) std::cout << "expired\\n";'), ('iostream', 'memory')), ['cpp.shared-ptr'],
        [out('Prints `255` then `expired`', '255\nexpired')], ['`w.expired()`.']),
], [('unique_ptr or shared_ptr by default?', 'unique_ptr; shared_ptr only for genuinely shared ownership.')])
