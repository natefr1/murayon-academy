# C++ Module 15: advanced concurrency.
MOD[0] = 'cpp-m15'

CONCEPTS.update({
    'cpp.condvar': 'condition variables and producer/consumer queues',
    'cpp.future': 'std::async, futures and promises',
    'cpp.pool': 'thread pools',
})

lesson(1, 'Producer / consumer', 15, ['cpp.condvar'], [
    teach('Waiting without spinning', '''
        A consumer thread shouldn't loop checking "is there work yet?" and burn a core. A `std::condition_variable` lets it **sleep** until notified:

        ```cpp
        std::unique_lock lock(m);
        cv.wait(lock, [&] { return !queue.empty() || done; });
        ```

        The producer pushes under the lock, then calls `cv.notify_one()`. The predicate guards against spurious wake-ups. This is the core of every job queue, logger thread and network server.
    '''),
    cread('Waiting for a value', [
        line('std::mutex m; std::condition_variable cv; bool ready = false; int data = 0;', ''),
        line('std::jthread consumer([&] { std::unique_lock lock(m); cv.wait(lock, [&] { return ready; }); std::cout << "got " << data << "\\n"; });', 'Sleeps until ready is true.'),
        line('{ std::lock_guard lock(m); data = 58; ready = true; }', ''),
        line('cv.notify_one();', '', ('What prints?', ['`got 58`', '`got 0`'], 0, '')),
    ], output='got 58', inc=('condition_variable', 'iostream', 'mutex', 'thread')),
    teach('A blocking queue', '''
        Wrap the pattern in a class: `push` adds and notifies; `pop` waits and returns `std::optional<T>` (empty once closed and drained). Close it to tell consumers to finish.
    '''),
    read('BlockingQueue::pop (reference)', [
        line('std::optional<T> pop() {', ''),
        line('    std::unique_lock lock(m);', ''),
        line('    cv.wait(lock, [&] { return !q.empty() || closed; });', ''),
        line('    if (q.empty()) return std::nullopt;   // closed and drained', ''),
        line('    T x = std::move(q.front()); q.pop();', ''),
        line('    return x;', ''),
        line('}', ''),
    ], intro='Read along.'),
    quiz(
        ('Why the predicate in `cv.wait`?', ['To handle spurious wake-ups and missed notifications', 'Speed'], 0, ''),
        ('cv.wait needs which lock type?', ['`std::unique_lock`', '`std::lock_guard`'], 0, ''),
    ),
    typealong('Telemetry pipeline', '''
        ```
        consumed 5 samples, sum 30000
        ```
    ''', ['cpp.condvar', 'cpp.mutex', 'cpp.thread', 'cpp.optional'], [
        walk('Write `class BlockingQueue` (int) with `push`, `close` and `std::optional<int> pop()`', '', '',
             'class BlockingQueue {\n    std::mutex m;\n    std::condition_variable cv;\n    std::queue<int> q;\n    bool closed = false;\npublic:\n    void push(int x) {\n        { std::lock_guard lock(m); q.push(x); }\n        cv.notify_one();\n    }\n    void close() {\n        { std::lock_guard lock(m); closed = true; }\n        cv.notify_all();\n    }\n    std::optional<int> pop() {\n        std::unique_lock lock(m);\n        cv.wait(lock, [&] { return !q.empty() || closed; });\n        if (q.empty()) return std::nullopt;\n        int x = q.front();\n        q.pop();\n        return x;\n    }\n};', '',
             [pattern('queue', r'cv\.wait\s*\(\s*lock', 'Wait on the condition variable.')]),
        walk('Start a consumer jthread that sums until `pop` returns nullopt; produce 5 rpm samples, close, then print', '', '',
             MAIN('BlockingQueue q;\nint count = 0, sum = 0;\n{\n    std::jthread consumer([&] {\n        while (auto x = q.pop()) {\n            ++count;\n            sum += *x;\n        }\n    });\n    for (int rpm : {4000, 5000, 6000, 7000, 8000}) q.push(rpm);\n    q.close();\n}\nstd::cout << "consumed " << count << " samples, sum " << sum << "\\n";'), '',
             [out('pipe', 'consumed 5 samples, sum 30000')]),
    ], start=head('condition_variable', 'iostream', 'mutex', 'optional', 'queue', 'thread')),
    assignment('Ready signal', '''
        Using a mutex, a condition_variable and `bool go = false`, start a jthread that waits for `go` and then prints `green flag`. In main print `waiting`, set go under the lock, and notify.
    ''', ['Prints `waiting` then `green flag`'],
        prog(MAIN('std::mutex m;\nstd::condition_variable cv;\nbool go = false;\nstd::cout << "waiting\\n";\nstd::jthread racer([&] {\n    std::unique_lock lock(m);\n    cv.wait(lock, [&] { return go; });\n    std::cout << "green flag\\n";\n});\n{\n    std::lock_guard lock(m);\n    go = true;\n}\ncv.notify_one();'), ('condition_variable', 'iostream', 'mutex', 'thread')),
        ['cpp.condvar', 'cpp.thread'], [out('Prints `waiting` then `green flag`', 'waiting\ngreen flag')], ['Print `waiting` before starting the thread.']),
], [('What is a condition variable for?', 'Letting threads sleep until a condition becomes true.')])

lesson(2, 'Futures and async', 12, ['cpp.future'], [
    teach('Tasks that return values', '''
        `std::async` runs a function (possibly on another thread) and gives back a `std::future<T>`; `get()` waits for the result:

        ```cpp
        auto f = std::async(std::launch::async, [] { return simulateLap(); });
        // ... do other work ...
        double t = f.get();
        ```

        Exceptions thrown inside the task are re-thrown by `get()`. `std::promise` lets you set a future's value manually.
    '''),
    cread('Two tasks', [
        line('auto a = std::async(std::launch::async, [] { return 255; });', ''),
        line('auto b = std::async(std::launch::async, [] { return 205; });', ''),
        line('std::cout << a.get() + b.get() << "\\n";', '', ('What prints?', ['`460`', '`0`'], 0, '')),
    ], output='460', inc=('future', 'iostream')),
    teach('get() once', '''
        A `std::future` can be read only once. Use `std::shared_future` if several threads need the result.
    '''),
    cread('Exceptions travel', [
        line('auto f = std::async(std::launch::async, []() -> int { throw std::runtime_error("sensor offline"); });', ''),
        line('try { f.get(); } catch (const std::exception& e) { std::cout << e.what() << "\\n"; }', '', ('What prints?', ['`sensor offline`', 'A crash'], 0, '')),
    ], output='sensor offline', inc=('future', 'iostream', 'stdexcept')),
    quiz(
        ('What does `future.get()` do?', ['Waits and returns the result (or rethrows)', 'Starts the task'], 0, ''),
        ('How many times can you get() a std::future?', ['Once', 'Any'], 0, ''),
    ),
    typealong('Parallel simulations', '''
        ```
        best of 3: 57.5
        ```
    ''', ['cpp.future', 'cpp.lambda', 'cpp.vector'], [
        walk('Write `double simulate(double setup)` returning `60 - setup * 2.5`', '', '', 'double simulate(double setup) {\n    return 60 - setup * 2.5;\n}', '',
             [pattern('sim', r'double\s+simulate\s*\(\s*double\s+setup\s*\)', 'Write simulate.')]),
        walk('Launch three `std::async` tasks for setups 0, 1, 0.4, collect futures in a vector, and print the minimum', '', '',
             MAIN('std::vector<std::future<double>> runs;\nfor (double s : {0.0, 1.0, 0.4}) {\n    runs.push_back(std::async(std::launch::async, [s] { return simulate(s); }));\n}\ndouble best = 1e9;\nfor (auto& f : runs) {\n    double t = f.get();\n    if (t < best) best = t;\n}\nstd::cout << "best of 3: " << best << "\\n";'), '',
             [out('async', 'best of 3: 57.5')]),
    ], start=head('future', 'iostream', 'vector')),
    assignment('Async square', '''
        Use `std::async(std::launch::async, ...)` to compute `12 * 12` and print the result from `get()`.
    ''', ['Prints `144`', 'Uses std::async'],
        prog(MAIN('auto f = std::async(std::launch::async, [] { return 12 * 12; });\nstd::cout << f.get() << "\\n";'), ('future', 'iostream')), ['cpp.future'],
        [out('Prints `144`', '144'), pattern('Uses std::async', r'std::async', 'Use std::async.')], ['`.get()`.']),
], [('What is a future?', 'A handle to a result that will be available later.')])

lesson(3, 'Thread pools', 15, ['cpp.pool'], [
    teach('Reuse threads', '''
        Creating a thread costs microseconds. Servers and engines keep a **pool**: N worker threads (often `std::thread::hardware_concurrency()`) pulling tasks from a shared queue.

        ```text
        submit(task) → [queue] → worker 1
                              → worker 2
                              → worker N
        ```

        Each task is a `std::function<void()>`. Destroying the pool closes the queue and joins the workers.
    '''),
    cread('Cores', [
        line('unsigned n = std::thread::hardware_concurrency();', 'May be 0 if unknown.'),
        line('std::cout << (n >= 1 ? "has cores" : "unknown") << "\\n";', '', ('What prints on any normal machine?', ['`has cores`', '`unknown`'], 0, '')),
    ], output='has cores', inc=('iostream', 'thread')),
    teach('Tasks, not threads', '''
        Think in **tasks** ("simulate this setup", "render this tile") and let the pool map them to cores. Libraries: Intel TBB, BS::thread_pool, or C++26 `std::execution`.
    '''),
    read('Pool worker loop (reference)', [
        line('while (auto task = queue.pop()) {   // optional<function<void()>>', ''),
        line('    (*task)();                       // run it', ''),
        line('}                                    // pop returns nullopt when closed', ''),
    ], intro='Read along.'),
    quiz(
        ('Why use a thread pool?', ['Avoid creating threads per task', 'To use one core'], 0, ''),
        ('Typical worker count?', ['About the number of hardware threads', '1000'], 0, ''),
    ),
    typealong('Mini thread pool', '''
        ```
        tasks done: 20, total 210
        ```
    ''', ['cpp.pool', 'cpp.condvar', 'cpp.atomic', 'cpp.lambda'], [
        walk('Write `class Pool` with a task queue (mutex + condition_variable), `submit(std::function<void()>)`, worker jthreads, and a destructor that closes and joins', '', '',
             'class Pool {\n    std::mutex m;\n    std::condition_variable cv;\n    std::queue<std::function<void()>> tasks;\n    bool closed = false;\n    std::vector<std::jthread> workers;\npublic:\n    explicit Pool(int n) {\n        for (int i = 0; i < n; ++i) {\n            workers.emplace_back([this] {\n                while (true) {\n                    std::function<void()> task;\n                    {\n                        std::unique_lock lock(m);\n                        cv.wait(lock, [this] { return closed || !tasks.empty(); });\n                        if (tasks.empty()) return;\n                        task = std::move(tasks.front());\n                        tasks.pop();\n                    }\n                    task();\n                }\n            });\n        }\n    }\n    void submit(std::function<void()> f) {\n        { std::lock_guard lock(m); tasks.push(std::move(f)); }\n        cv.notify_one();\n    }\n    ~Pool() {\n        { std::lock_guard lock(m); closed = true; }\n        cv.notify_all();\n    }\n};', 'Members are destroyed after the destructor body, so workers are joined after close.',
             [pattern('pool', r'class\s+Pool', 'Write the pool.')]),
        walk('Submit 20 tasks adding i to an atomic total, then print once the pool is gone', '', '',
             MAIN('std::atomic<int> done{0}, total{0};\n{\n    Pool pool(4);\n    for (int i = 1; i <= 20; ++i) {\n        pool.submit([&done, &total, i] {\n            total += i;\n            ++done;\n        });\n    }\n}\nstd::cout << "tasks done: " << done << ", total " << total << "\\n";'), '',
             [out('pool', 'tasks done: 20, total 210')]),
    ], start=head('atomic', 'condition_variable', 'functional', 'iostream', 'mutex', 'queue', 'thread', 'utility', 'vector')),
    assignment('Count cores', '''
        Print `workers: N` where N is `std::max(1u, std::thread::hardware_concurrency())` compared to 1: print `workers: ok` if N ≥ 1.
    ''', ['Prints `workers: ok`'],
        prog(MAIN('unsigned n = std::max(1u, std::thread::hardware_concurrency());\nstd::cout << "workers: " << (n >= 1 ? "ok" : "none") << "\\n";'), ('algorithm', 'iostream', 'thread')), ['cpp.pool'],
        [out('Prints `workers: ok`', 'workers: ok')], ['`std::max(1u, ...)`.']),
], [('What is a thread pool?', 'A fixed set of worker threads running tasks from a shared queue.')])
