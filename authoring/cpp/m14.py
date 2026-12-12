# C++ Module 14: multithreading.
MOD[0] = 'cpp-m14'

CONCEPTS.update({
    'cpp.thread': 'std::thread and std::jthread',
    'cpp.mutex': 'data races, mutexes and lock_guard',
    'cpp.atomic': 'std::atomic',
})

lesson(1, 'Threads', 15, ['cpp.thread'], [
    teach('Doing work in parallel', '''
        A **thread** runs a function at the same time as others. Your CPU has several cores; threads use them:

        ```cpp
        #include <thread>
        std::thread t([] { crunch(); });
        t.join();          // wait for it to finish
        ```

        A `std::thread` must be joined before it's destroyed, or the program aborts. C++20 `std::jthread` joins automatically in its destructor (RAII). Prefer `jthread`.
    '''),
    cread('Join', [
        line('int result = 0;', ''),
        line('std::thread t([&result] { result = 6 * 7; });', ''),
        line('t.join();', 'After join, the thread\'s work is complete and visible.'),
        line('std::cout << result << "\\n";', '', ('What prints?', ['`42`', '`0`'], 0, '')),
    ], output='42', inc=('iostream', 'thread')),
    teach('Splitting work', '''
        Give each thread its own slice and its own result slot, then combine after joining. No shared writes means no data races:

        ```cpp
        std::vector<long long> partial(4);
        // thread i sums slice i into partial[i]
        ```
    '''),
    cread('jthread', [
        line('std::vector<int> out(3);', ''),
        line('{', ''),
        line('    std::vector<std::jthread> workers;', ''),
        line('    for (int i = 0; i < 3; ++i) workers.emplace_back([&out, i] { out[i] = i * i; });', 'Each writes only its own slot.'),
        line('}', 'jthreads join here.'),
        line('std::cout << out[0] + out[1] + out[2] << "\\n";', '', ('What prints?', ['`5`', '`0`'], 0, '')),
    ], output='5', inc=('iostream', 'thread', 'vector')),
    quiz(
        ('What does `join()` do?', ['Waits for the thread to finish', 'Starts it'], 0, ''),
        ('Advantage of jthread?', ['Joins automatically (RAII)', 'Faster'], 0, ''),
    ),
    typealong('Parallel sum', '''
        ```
        sum 5000050000 with 4 threads
        ```
    ''', ['cpp.thread', 'cpp.vector', 'cpp.lambda'], [
        walk('In main, split 1..100000 into 4 slices, sum each in its own `std::jthread` into `partial[i]`, join, and add up', '', '',
             MAIN('const long long n = 100000;\nconst int k = 4;\nstd::vector<long long> partial(k);\n{\n    std::vector<std::jthread> pool;\n    for (int i = 0; i < k; ++i) {\n        pool.emplace_back([&partial, i, n, k] {\n            long long lo = i * n / k + 1, hi = (i + 1) * n / k;\n            for (long long x = lo; x <= hi; ++x) partial[i] += x;\n        });\n    }\n}\nlong long total = 0;\nfor (long long p : partial) total += p;\nstd::cout << "sum " << total << " with " << k << " threads\\n";'), '',
             [out('sum', 'sum 5000050000 with 4 threads')]),
    ], start=head('iostream', 'thread', 'vector')),
    assignment('Two workers', '''
        Start two `std::jthread`s: one sets `a = 255`, the other `b = 205` (captured by reference). After they finish (end of a scope), print `a + b`.
    ''', ['Prints `460`', 'Uses jthread'],
        prog(MAIN('int a = 0, b = 0;\n{\n    std::jthread t1([&a] { a = 255; });\n    std::jthread t2([&b] { b = 205; });\n}\nstd::cout << a + b << "\\n";'), ('iostream', 'thread')),
        ['cpp.thread', 'cpp.lambda'], [out('Prints `460`', '460'), pattern('Uses jthread', r'std::jthread', 'Use std::jthread.')], ['Braces make them join.']),
], [('What must happen before a std::thread is destroyed?', 'It must be joined (or detached).')])

lesson(2, 'Mutexes', 15, ['cpp.mutex'], [
    teach('Data races', '''
        Two threads writing the same variable without coordination is a **data race**: undefined behaviour, wrong totals, rare crashes that only show up in production.

        A `std::mutex` lets one thread at a time into a **critical section**. Lock it with RAII:

        ```cpp
        std::mutex m;
        {
            std::lock_guard lock(m);   // locks
            ++shared;
        }                              // unlocks
        ```
    '''),
    cread('Protected counter', [
        line('int count = 0;', ''),
        line('std::mutex m;', ''),
        line('{', ''),
        line('    std::vector<std::jthread> ts;', ''),
        line('    for (int i = 0; i < 4; ++i) ts.emplace_back([&] { for (int j = 0; j < 10000; ++j) { std::lock_guard lock(m); ++count; } });', ''),
        line('}', ''),
        line('std::cout << count << "\\n";', 'Always exactly 40000 with the mutex.', ('What prints?', ['`40000`', 'Something random'], 0, '')),
    ], output='40000', inc=('iostream', 'mutex', 'thread', 'vector')),
    teach('Keep locks short; avoid deadlock', '''
        Hold a lock only while touching shared data. **Deadlock** happens when two threads each hold one lock and wait for the other's. Fix: always lock in the same order, or lock both at once with `std::scoped_lock lock(m1, m2);`.
    '''),
    cread('scoped_lock', [
        line('std::mutex a, b;', ''),
        line('int x = 0;', ''),
        line('{ std::scoped_lock lock(a, b); x = 1; }', 'Locks both without deadlock risk.'),
        line('std::cout << x << "\\n";', '', ('What prints?', ['`1`', '`0`'], 0, '')),
    ], output='1', inc=('iostream', 'mutex')),
    quiz(
        ('What is a data race?', ['Unsynchronised concurrent access with at least one write', 'A slow thread'], 0, ''),
        ('Lock a mutex RAII-style with...', ['`std::lock_guard`', '`m.lock()` alone'], 0, ''),
    ),
    typealong('Thread-safe log', '''
        ```
        entries: 300
        ```
    ''', ['cpp.mutex', 'cpp.thread', 'cpp.vector', 'cpp.class'], [
        walk('Write `class SafeLog` with a private mutex and vector, `void add(std::string s)` and `std::size_t size()` both locking', '', '',
             'class SafeLog {\n    std::mutex m;\n    std::vector<std::string> lines;\npublic:\n    void add(std::string s) {\n        std::lock_guard lock(m);\n        lines.push_back(std::move(s));\n    }\n    std::size_t size() {\n        std::lock_guard lock(m);\n        return lines.size();\n    }\n};', '',
             [pattern('lock', r'std::lock_guard', 'Lock with lock_guard.')]),
        walk('Have 3 jthreads each add 100 entries, then print the size', '', '',
             MAIN('SafeLog log;\n{\n    std::vector<std::jthread> ts;\n    for (int t = 0; t < 3; ++t) {\n        ts.emplace_back([&log, t] {\n            for (int i = 0; i < 100; ++i) log.add("thread " + std::to_string(t));\n        });\n    }\n}\nstd::cout << "entries: " << log.size() << "\\n";'), '',
             [out('log', 'entries: 300')]),
    ], start=head('iostream', 'mutex', 'string', 'thread', 'utility', 'vector')),
    assignment('Bank account', '''
        Write `class Account` with a mutex-protected `int balance` and `void deposit(int x)`, `int get()`. Have 4 jthreads each deposit 1, 1000 times; print the balance.
    ''', ['Prints `4000`'],
        prog('class Account {\n    std::mutex m;\n    int balance = 0;\npublic:\n    void deposit(int x) {\n        std::lock_guard lock(m);\n        balance += x;\n    }\n    int get() {\n        std::lock_guard lock(m);\n        return balance;\n    }\n};\n\n' + MAIN('Account acct;\n{\n    std::vector<std::jthread> ts;\n    for (int t = 0; t < 4; ++t) {\n        ts.emplace_back([&acct] {\n            for (int i = 0; i < 1000; ++i) acct.deposit(1);\n        });\n    }\n}\nstd::cout << acct.get() << "\\n";'), ('iostream', 'mutex', 'thread', 'vector')),
        ['cpp.mutex', 'cpp.thread'], [out('Prints `4000`', '4000')], ['Same as SafeLog.']),
], [('How do you prevent deadlock with two mutexes?', 'Lock them together with std::scoped_lock (or always in the same order).')])

lesson(3, 'Atomics', 12, ['cpp.atomic'], [
    teach('Lock-free counters', '''
        For a single shared number, `std::atomic<T>` gives race-free operations without a mutex:

        ```cpp
        std::atomic<int> laps{0};
        ++laps;               // atomic increment
        laps.load();          // read
        laps.store(0);
        ```

        Atomics are perfect for counters and flags (`std::atomic<bool> running`). For anything bigger (a vector, two related fields), use a mutex.
    '''),
    cread('Atomic counter', [
        line('std::atomic<int> hits{0};', ''),
        line('{', ''),
        line('    std::vector<std::jthread> ts;', ''),
        line('    for (int i = 0; i < 4; ++i) ts.emplace_back([&hits] { for (int j = 0; j < 25000; ++j) ++hits; });', ''),
        line('}', ''),
        line('std::cout << hits.load() << "\\n";', '', ('What prints?', ['`100000`', 'Something random'], 0, '')),
    ], output='100000', inc=('atomic', 'iostream', 'thread', 'vector')),
    teach('Stop flags', '''
        ```cpp
        std::atomic<bool> stop{false};
        std::jthread worker([&] { while (!stop) poll(); });
        stop = true;
        ```

        `std::jthread` also has a built-in `stop_token` for exactly this.
    '''),
    cread('stop_token', [
        line('std::atomic<int> ticks{0};', ''),
        line('{', ''),
        line('    std::jthread w([&ticks](std::stop_token st) { while (!st.stop_requested() && ticks < 5) ++ticks; });', 'jthread passes its stop token if the lambda takes one.'),
        line('}', 'The destructor requests stop, then joins.'),
        line('std::cout << (ticks.load() <= 5) << "\\n";', '', ('What prints?', ['`1`', '`0`'], 0, '')),
    ], output='1', inc=('atomic', 'iostream', 'stop_token', 'thread')),
    quiz(
        ('Best fit for std::atomic?', ['A single counter or flag', 'A whole vector'], 0, ''),
        ('How does jthread signal stop?', ['Via its stop_token', 'By killing the thread'], 0, ''),
    ),
    typealong('Work counter', '''
        ```
        processed 800 items
        ```
    ''', ['cpp.atomic', 'cpp.thread', 'cpp.lambda'], [
        walk('Have 8 jthreads each "process" 100 items, incrementing a shared `std::atomic<int>`; print the total', '', '',
             MAIN('std::atomic<int> processed{0};\n{\n    std::vector<std::jthread> pool;\n    for (int w = 0; w < 8; ++w) {\n        pool.emplace_back([&processed] {\n            for (int i = 0; i < 100; ++i) processed.fetch_add(1);\n        });\n    }\n}\nstd::cout << "processed " << processed.load() << " items\\n";'), '`fetch_add` is the explicit form of ++.',
             [out('atomic', 'processed 800 items')]),
    ], start=head('atomic', 'iostream', 'thread', 'vector')),
    assignment('Atomic max', '''
        Use `std::atomic<long long> total{0};` and two jthreads adding 1..1000 (each adds the whole range). Print `total` (should be 1001000).
    ''', ['Prints `1001000`', 'Uses std::atomic'],
        prog(MAIN('std::atomic<long long> total{0};\n{\n    std::jthread a([&total] { for (int i = 1; i <= 1000; ++i) total += i; });\n    std::jthread b([&total] { for (int i = 1; i <= 1000; ++i) total += i; });\n}\nstd::cout << total.load() << "\\n";'), ('atomic', 'iostream', 'thread')),
        ['cpp.atomic', 'cpp.thread'], [out('Prints `1001000`', '1001000'), pattern('Uses std::atomic', r'std::atomic', 'Use std::atomic.')], ['2 × 500500.']),
], [('Atomic vs mutex?', 'Atomic for single values; mutex for anything larger.')])
