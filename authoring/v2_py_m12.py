# Python Module 12: concurrency. Executed inside v2_python.py.
MOD[0] = 'py-m12'

CONCEPTS.update({
    'py.thread': 'threads: Thread, start, join',
    'py.lock': 'race conditions and Lock',
    'py.pool': 'ThreadPoolExecutor',
    'py.process': 'processes for CPU-heavy work',
    'py.async': 'async def and await',
    'py.gather': 'asyncio.gather: waiting on many things at once',
    'py.queue': 'queues: producer and consumer',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Threads', 15, ['py.thread'], [
    teach('Doing things at the same time', '''
        Normally a program does one thing at a time. A **thread** runs a function **alongside** the rest of the program, which helps when work involves **waiting** (downloads, disk, sensors).

        ```python
        import threading
        t = threading.Thread(target=download, args=("a.txt",))
        t.start()   # begins running
        t.join()    # wait for it to finish
        ```

        `args` is a tuple, so one argument needs a trailing comma: `("a.txt",)`.
    '''),
    read('Three waits in parallel', [
        line('import threading, time', ''),
        line('def wait():', ''),
        line('    time.sleep(0.3)', 'Pretend to wait 0.3 s for a network reply.'),
        line('start = time.time()', '`time.time()` is the current time in seconds.'),
        line('threads = [threading.Thread(target=wait) for _ in range(3)]', 'Three threads.'),
        line('for t in threads:', ''),
        line('    t.start()', 'All begin waiting at once.'),
        line('for t in threads:', ''),
        line('    t.join()', 'Wait for all to finish.'),
        line('print(time.time() - start < 0.6)', '', ('Did it take less than 0.6 s (instead of 0.9 s)?', ['`True`', '`False`'], 0, 'The waits overlapped.')),
    ], output='True'),
    teach('start vs join', '''
        `start()` returns immediately; the thread runs in the background. `join()` blocks until that thread is done.

        Forget `join` and your program may print results before the threads have produced them. Always join threads whose results you need.
    '''),
    read('Collecting results', [
        line('import threading', ''),
        line('results = []', ''),
        line('def work(n):', ''),
        line('    results.append(n * n)', 'Each thread adds its answer.'),
        line('ts = [threading.Thread(target=work, args=(n,)) for n in [1, 2, 3]]', ''),
        line('for t in ts:', ''),
        line('    t.start()', ''),
        line('for t in ts:', ''),
        line('    t.join()', ''),
        line('print(sorted(results))', 'Threads can finish in any order, so sort.', ('What does this show?', ['`[1, 4, 9]`', '`[]`'], 0, '')),
    ], output='[1, 4, 9]'),
    quiz(
        ('When do threads help most?', ['Heavy maths', 'Waiting (network, disk)'], 1, ''),
        ('What does `join()` do?', ['Starts the thread', 'Waits for the thread to finish'], 1, ''),
    ),
    typealong('Parallel pings', '''
        We'll "ping" three servers in parallel (each ping waits 0.2 s) and show the results:

        ```
        ['eu ok', 'jp ok', 'us ok']
        True
        ```
    ''', ['py.thread', 'py.import', 'py.append', 'py.comprehension', 'py.for-list', 'py.def', 'py.param', 'py.print'], [
        bwalk('Import `threading` and `time`; make `results = []`', '', '', 'import threading, time\nresults = []', '', [probe('results', 'results', '[]', 'Create `results = []`.')]),
        bwalk('Define `ping(region)` that sleeps `0.2` then appends `f"{region} ok"`', '', '', 'def ping(region):\n    time.sleep(0.2)\n    results.append(f"{region} ok")', '',
              [pattern('ping', r'def\s+ping\(\s*region\s*\)\s*:\s*\n\s+time\.sleep\(\s*0\.2\s*\)\s*\n\s+results\.append\(\s*f"\{region\} ok"\s*\)', 'Define `ping` as described.')]),
        bwalk('Record `start = time.time()`; make threads for `"us"`, `"eu"`, `"jp"`; start them all, then join them all', '', '',
              'start = time.time()\nts = [threading.Thread(target=ping, args=(r,)) for r in ["us", "eu", "jp"]]\nfor t in ts:\n    t.start()\nfor t in ts:\n    t.join()', '',
              [probe('all done', 'sorted(results)', "['eu ok', 'jp ok', 'us ok']", 'Start and join three threads.')]),
        bwalk('Show `sorted(results)`, then whether it took under `0.5` s', '', '', 'print(sorted(results))\nprint(time.time() - start < 0.5)', '',
              [out('parallel', "['eu ok', 'jp ok', 'us ok']\nTrue")]),
    ]),
    assignment('Parallel squares', '''
        Using threads, compute `n * n` for `n` in `[4, 5, 6]`, appending each to `results`. Start all threads, join them all, then show `sorted(results)`.
    ''', ['Shows `[16, 25, 36]`', 'Uses threading.Thread'],
        'import threading\nresults = []\ndef sq(n):\n    results.append(n * n)\nts = [threading.Thread(target=sq, args=(n,)) for n in [4, 5, 6]]\nfor t in ts:\n    t.start()\nfor t in ts:\n    t.join()\nprint(sorted(results))',
        ['py.thread', 'py.import', 'py.append', 'py.comprehension', 'py.for-list', 'py.def', 'py.param', 'py.print'],
        [out('Shows `[16, 25, 36]`', '[16, 25, 36]'), pattern('Uses threading.Thread', r'threading\.Thread\(', 'Create threads with `threading.Thread`.')],
        ['`args=(n,)` needs the trailing comma.']),
], [('start vs join?', 'start begins the thread; join waits for it to finish.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Race conditions and locks', 15, ['py.lock'], [
    teach('Two threads, one variable', '''
        `count = count + 1` is really three steps: read, add, store. If two threads interleave those steps, one update can be **lost**. That's a **race condition**: a bug that appears randomly.

        A `Lock` lets only one thread at a time into a section of code:

        ```python
        lock = threading.Lock()
        with lock:
            count = count + 1
        ```
    '''),
    read('A protected counter', [
        line('import threading', ''),
        line('count = 0', ''),
        line('lock = threading.Lock()', ''),
        line('def add_many():', ''),
        line('    global count', '`global` lets a function change a variable defined outside it.'),
        line('    for _ in range(10000):', ''),
        line('        with lock:', 'Only one thread at a time in here.'),
        line('            count = count + 1', ''),
        line('ts = [threading.Thread(target=add_many) for _ in range(4)]', ''),
        line('for t in ts:', ''),
        line('    t.start()', ''),
        line('for t in ts:', ''),
        line('    t.join()', ''),
        line('print(count)', '', ('What does this show?', ['`40000`', 'Some random smaller number'], 0, 'The lock prevents lost updates.')),
    ], output='40000'),
    teach('Keep locked sections small', '''
        While one thread holds the lock, the others wait. Lock only the few lines that touch shared data, not slow work like network calls.

        Better still: avoid shared variables. Have each thread **return** its result (next lesson's pools do exactly that).
    '''),
    read('Lock just the shared part', [
        line('import threading', ''),
        line('totals = {}', 'Shared between threads.'),
        line('lock = threading.Lock()', ''),
        line('def record(name, value):', ''),
        line('    result = value * 2', 'Slow work, outside the lock.'),
        line('    with lock:', ''),
        line('        totals[name] = result', 'Only the shared write is locked.'),
        line('ts = [threading.Thread(target=record, args=(n, v)) for n, v in [("a", 1), ("b", 2)]]', ''),
        line('for t in ts:', ''),
        line('    t.start()', ''),
        line('for t in ts:', ''),
        line('    t.join()', ''),
        line('print(totals["b"])', '', ('What does this show?', ['`4`', '`2`'], 0, '')),
    ], output='4'),
    quiz(
        ('What is a race condition?', ['A slow program', 'A bug where threads interleave and corrupt shared data'], 1, ''),
        ('What should be inside `with lock:`?', ['As much code as possible', 'Only the lines touching shared data'], 1, ''),
    ),
    typealong('Safe ticket counter', '''
        We'll sell tickets from 5 threads safely:

        ```
        500
        ```
    ''', ['py.lock', 'py.thread', 'py.import', 'py.counter', 'py.for-range', 'py.comprehension', 'py.for-list', 'py.def', 'py.print'], [
        bwalk('Import `threading`; set `sold = 0` and `lock = threading.Lock()`', '', '', 'import threading\nsold = 0\nlock = threading.Lock()', '', [probe('sold', 'sold', '0', 'Set up `sold` and `lock`.')]),
        bwalk('Define `sell()`: `global sold`, then 100 times, under the lock, add 1 to `sold`', '', '',
              'def sell():\n    global sold\n    for _ in range(100):\n        with lock:\n            sold = sold + 1', '',
              [pattern('sell', r'def\s+sell\(\s*\)\s*:\s*\n\s+global\s+sold[\s\S]*with\s+lock\s*:\s*\n\s+sold\s*=\s*sold\s*\+\s*1', 'Define `sell` as described.')]),
        bwalk('Run `sell` in 5 threads (start all, join all) and show `sold`', '', '',
              'ts = [threading.Thread(target=sell) for _ in range(5)]\nfor t in ts:\n    t.start()\nfor t in ts:\n    t.join()\nprint(sold)', '', [out('500', '500')]),
    ]),
    assignment('Safe adder', '''
        With a `Lock`, have 3 threads each add `1` to a shared `total` 1000 times (use `global total` in the function). Join all and show `total`.
    ''', ['Shows `3000`', 'Uses a Lock'],
        'import threading\ntotal = 0\nlock = threading.Lock()\ndef add():\n    global total\n    for _ in range(1000):\n        with lock:\n            total = total + 1\nts = [threading.Thread(target=add) for _ in range(3)]\nfor t in ts:\n    t.start()\nfor t in ts:\n    t.join()\nprint(total)',
        ['py.lock', 'py.thread', 'py.import', 'py.counter', 'py.for-range', 'py.comprehension', 'py.for-list', 'py.def', 'py.print'],
        [out('Shows `3000`', '3000'), pattern('Uses a Lock', r'with\s+lock\s*:', 'Update `total` inside `with lock:`.')],
        ['Same shape as `sell`.']),
], [('What does a Lock prevent?', 'Two threads changing shared data at the same time.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Thread pools', 15, ['py.pool'], [
    teach('Let a pool manage the threads', '''
        Creating, starting and joining threads by hand is repetitive. A **ThreadPoolExecutor** keeps a set of worker threads and hands them jobs:

        ```python
        from concurrent.futures import ThreadPoolExecutor

        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(fetch, urls))
        ```

        `pool.map` runs the function on every item and returns results **in the same order** as the inputs. No shared lists, no locks.
    '''),
    read('Ordered results', [
        line('from concurrent.futures import ThreadPoolExecutor', ''),
        line('import time', ''),
        line('def slow_double(n):', ''),
        line('    time.sleep(0.2)', ''),
        line('    return n * 2', 'Returns its result; no shared state needed.'),
        line('start = time.time()', ''),
        line('with ThreadPoolExecutor(max_workers=4) as pool:', 'The `with` waits for all jobs at the end.'),
        line('    out = list(pool.map(slow_double, [1, 2, 3, 4]))', ''),
        line('print(out)', '', ('What does this show?', ['`[2, 4, 6, 8]`', 'The same numbers in a random order'], 0, 'map keeps input order.')),
        line('print(time.time() - start < 0.5)', 'Four 0.2 s waits overlapped.'),
    ], output='[2, 4, 6, 8]\nTrue'),
    teach('submit and futures', '''
        `pool.submit(f, x)` starts one job and returns a **Future**: a placeholder for a result that will arrive later. `future.result()` waits for and returns it.

        ```python
        fut = pool.submit(fetch, "a.com")
        print(fut.result())
        ```

        Useful when jobs are different functions or arrive one by one.
    '''),
    read('Futures', [
        line('from concurrent.futures import ThreadPoolExecutor', ''),
        line('with ThreadPoolExecutor() as pool:', ''),
        line('    f1 = pool.submit(pow, 2, 10)', '`pow(2, 10)` is 2 to the power 10.'),
        line('    f2 = pool.submit(len, "MURAYON")', ''),
        line('    print(f1.result() + f2.result())', '', ('What does this show?', ['`1031`', '`17`'], 0, '1024 + 7.')),
    ], output='1031'),
    quiz(
        ('In what order does `pool.map` return results?', ['Finish order', 'Same order as the inputs'], 1, ''),
        ('What does `future.result()` do?', ['Cancels the job', 'Waits for the job and returns its result'], 1, ''),
    ),
    typealong('Fetch lap data', '''
        We'll "fetch" lap data for several drivers through a pool, in order:

        ```
        [58, 61, 57]
        True
        ```
    ''', ['py.pool', 'py.from-import', 'py.import', 'py.dict', 'py.def', 'py.param', 'py.return', 'py.print'], [
        bwalk('Import `ThreadPoolExecutor` and `time`', '', '', 'from concurrent.futures import ThreadPoolExecutor\nimport time', '',
              [pattern('imports', r'from\s+concurrent\.futures\s+import\s+ThreadPoolExecutor', 'Import ThreadPoolExecutor.')]),
        bwalk('Define `fetch(name)` that sleeps `0.2` and returns `{"Ava": 58, "Sam": 61, "Lee": 57}[name]`', '', '',
              'def fetch(name):\n    time.sleep(0.2)\n    return {"Ava": 58, "Sam": 61, "Lee": 57}[name]', '', [probe('fetch', 'fetch("Lee")', '57', 'Define `fetch`.')]),
        bwalk('Time a pool `map` over `["Ava", "Sam", "Lee"]` into `laps`; show `laps` and whether it took under `0.5` s', '', '',
              'start = time.time()\nwith ThreadPoolExecutor(max_workers=3) as pool:\n    laps = list(pool.map(fetch, ["Ava", "Sam", "Lee"]))\nprint(laps)\nprint(time.time() - start < 0.5)', '',
              [out('ordered fast', '[58, 61, 57]\nTrue')]),
    ]),
    assignment('Pool of lengths', '''
        Import `ThreadPoolExecutor`. Using `pool.map` with `len`, compute the lengths of `["RX-7", "S13", "Supra"]` and show the list.
    ''', ['Shows `[4, 3, 5]`', 'Uses pool.map'],
        'from concurrent.futures import ThreadPoolExecutor\nwith ThreadPoolExecutor() as pool:\n    out = list(pool.map(len, ["RX-7", "S13", "Supra"]))\nprint(out)',
        ['py.pool', 'py.from-import', 'py.print'],
        [out('Shows `[4, 3, 5]`', '[4, 3, 5]'), pattern('Uses pool.map', r'pool\.map\(', 'Use `pool.map`.')],
        ['`list(pool.map(len, items))`']),
], [('Why use a thread pool?', 'It manages threads and returns ordered results without shared state.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Processes for heavy maths', 15, ['py.process'], [
    teach('The GIL', '''
        In standard Python, only **one thread runs Python code at a time** (the **GIL**, Global Interpreter Lock). Threads are great for *waiting*, but don't speed up heavy *calculation*.

        For CPU-heavy work, use **processes**: separate Pythons, each on its own CPU core.

        ```python
        from concurrent.futures import ProcessPoolExecutor
        ```

        Same API as the thread pool.
    '''),
    read('A process pool', [
        line('from concurrent.futures import ProcessPoolExecutor', ''),
        line('def heavy(n):', ''),
        line('    return sum(i * i for i in range(n))', 'Pure calculation.'),
        line('if __name__ == "__main__":', 'Required: new processes import this file, and must not re-run the pool.'),
        line('    with ProcessPoolExecutor() as pool:', ''),
        line('        print(list(pool.map(heavy, [10, 100])))', '', ('What does this show?', ['`[285, 328350]`', 'An error'], 0, '')),
    ], output='[285, 328350]'),
    teach('Threads or processes?', '''
        | Work | Use |
        |---|---|
        | Waiting (network, disk, APIs) | threads or asyncio |
        | Calculation (maths, images, parsing huge data) | processes |

        Processes cost more to start and can't share variables directly: arguments and results are copied between them. Always use the **main guard**.
    '''),
    read('Picking the tool', [
        line('jobs = {"download 50 pages": "threads", "render 50 images": "processes"}', 'A rule of thumb as data.'),
        line('print(jobs["render 50 images"])', '', ('What does this show?', ['`threads`', '`processes`'], 1, 'Rendering is calculation.')),
    ], output='processes'),
    quiz(
        ('Why don\'t threads speed up heavy maths in standard Python?', ['They do', 'The GIL lets only one thread run Python code at a time'], 1, ''),
        ('Why is the main guard required with processes?', ['Style', 'New processes import the file and must not start pools again'], 1, ''),
    ),
    typealong('Prime counter', '''
        We'll count primes in several ranges across processes:

        ```
        [25, 21]
        ```
    ''', ['py.process', 'py.from-import', 'py.main-guard', 'py.genexpr', 'py.def', 'py.param', 'py.return', 'py.print'], [
        bwalk('Import `ProcessPoolExecutor`; define `is_prime(n)`: False below 2, else True if no `d` in `range(2, n)` divides it', '`n % d == 0` means d divides n.', '',
              'from concurrent.futures import ProcessPoolExecutor\ndef is_prime(n):\n    if n < 2:\n        return False\n    return all(n % d != 0 for d in range(2, n))', '',
              [probe('primes', '[n for n in range(10) if is_prime(n)]', '[2, 3, 5, 7]', 'Define `is_prime`.')]),
        bwalk('Define `count_primes(bounds)` taking a `(start, stop)` tuple and returning how many primes are in `range(start, stop)`', '', '',
              'def count_primes(bounds):\n    start, stop = bounds\n    return sum(1 for n in range(start, stop) if is_prime(n))', '',
              [probe('count', 'count_primes((0, 10))', '4', 'Define `count_primes`.')]),
        bwalk('Under a main guard, map `count_primes` over `[(0, 100), (100, 200)]` with a process pool and show the list', '', '',
              'if __name__ == "__main__":\n    with ProcessPoolExecutor() as pool:\n        print(list(pool.map(count_primes, [(0, 100), (100, 200)])))', '',
              [out('counts', '[25, 21]')]),
    ]),
    assignment('Sum of squares in processes', '''
        Import `ProcessPoolExecutor`. Define `sq_sum(n)` returning `sum(i * i for i in range(n))`. Under a main guard, map it over `[3, 4]` with a process pool and show the list.
    ''', ['Shows `[5, 14]`', 'Uses ProcessPoolExecutor with a main guard'],
        'from concurrent.futures import ProcessPoolExecutor\ndef sq_sum(n):\n    return sum(i * i for i in range(n))\nif __name__ == "__main__":\n    with ProcessPoolExecutor() as pool:\n        print(list(pool.map(sq_sum, [3, 4])))',
        ['py.process', 'py.from-import', 'py.main-guard', 'py.genexpr', 'py.def', 'py.param', 'py.return', 'py.print'],
        [out('Shows `[5, 14]`', '[5, 14]'), pattern('Uses ProcessPoolExecutor with a main guard', r'if\s+__name__\s*==\s*"__main__"\s*:[\s\S]*ProcessPoolExecutor\(', 'Create the pool under the main guard.')],
        ['0+1+4 = 5; 0+1+4+9 = 14.']),
], [('Threads vs processes?', 'Threads for waiting; processes for heavy calculation.')])

# ---------------------------------------------------------------- 5
lesson(5, 'async and await', 15, ['py.async'], [
    teach('Waiting without threads', '''
        **asyncio** handles thousands of waits in **one** thread. Functions defined with `async def` are **coroutines**; inside them, `await` pauses until something is ready, letting other coroutines run meanwhile.

        ```python
        import asyncio

        async def hello():
            await asyncio.sleep(0.1)
            return "hi"

        print(asyncio.run(hello()))
        ```

        `asyncio.run` starts the event loop and runs a coroutine to completion.
    '''),
    read('A single coroutine', [
        line('import asyncio', ''),
        line('async def lap():', '`async def` makes a coroutine function.'),
        line('    await asyncio.sleep(0.1)', 'Pause without blocking other coroutines.'),
        line('    return 58', ''),
        line('print(asyncio.run(lap()))', '', ('What does this show?', ['`58`', '`<coroutine object>`'], 0, '`asyncio.run` runs it and gives the result.')),
    ], output='58'),
    teach('Calling a coroutine', '''
        Calling `lap()` doesn't run it; it creates a coroutine object. It only runs when **awaited** (inside another async function) or passed to `asyncio.run`.

        Rule: `await` only works **inside** `async def`. Use `asyncio.sleep`, never `time.sleep`, in async code: `time.sleep` freezes everything.
    '''),
    read('Awaiting from another coroutine', [
        line('import asyncio', ''),
        line('async def get_temp():', ''),
        line('    await asyncio.sleep(0.05)', ''),
        line('    return 90', ''),
        line('async def main():', ''),
        line('    t = await get_temp()', 'Wait for the result.'),
        line('    print(f"temp {t}")', ''),
        line('asyncio.run(main())', '', ('What does this show?', ['`temp 90`', 'Nothing'], 0, '')),
    ], output='temp 90'),
    quiz(
        ('Where can you use `await`?', ['Anywhere', 'Only inside `async def`'], 1, ''),
        ('Why not `time.sleep` in async code?', ['It is fine', 'It blocks the whole event loop'], 1, ''),
    ),
    typealong('Async sensor read', '''
        We'll read two sensors one after the other with async functions:

        ```
        coolant 90
        oil 105
        ```
    ''', ['py.async', 'py.import', 'py.def', 'py.param', 'py.return', 'py.dict', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `asyncio`; define `async def read(name)` that awaits `asyncio.sleep(0.05)` and returns `{"coolant": 90, "oil": 105}[name]`', '', '',
              'import asyncio\nasync def read(name):\n    await asyncio.sleep(0.05)\n    return {"coolant": 90, "oil": 105}[name]', '',
              [probe('read', 'asyncio.run(read("oil"))', '105', 'Define `read` as described.')]),
        bwalk('Define `async def main()` that awaits both reads and prints them', '', '',
              'async def main():\n    c = await read("coolant")\n    o = await read("oil")\n    print(f"coolant {c}")\n    print(f"oil {o}")', '',
              [pattern('main', r'async\s+def\s+main\(\s*\)\s*:[\s\S]*await\s+read\(\s*"coolant"\s*\)[\s\S]*await\s+read\(\s*"oil"\s*\)', 'Await both reads in `main`.')]),
        bwalk('Run `main` with `asyncio.run`', '', '', 'asyncio.run(main())', '', [out('readings', 'coolant 90\noil 105')]),
    ]),
    assignment('Async greeting', '''
        Import `asyncio`. Define `async def greet(name)` that awaits `asyncio.sleep(0.05)` and returns `f"hi {name}"`. Define `async def main()` that awaits `greet("Ava")` and prints the result. Run it.
    ''', ['Shows `hi Ava`', 'Uses async def and await'],
        'import asyncio\nasync def greet(name):\n    await asyncio.sleep(0.05)\n    return f"hi {name}"\nasync def main():\n    print(await greet("Ava"))\nasyncio.run(main())',
        ['py.async', 'py.import', 'py.def', 'py.param', 'py.return', 'py.fstring', 'py.print', 'py.string'],
        [out('Shows `hi Ava`', 'hi Ava'), pattern('Uses async def and await', r'async\s+def[\s\S]*await', 'Use `async def` and `await`.')],
        ['`asyncio.run(main())` at the end.']),
], [('What does `asyncio.run` do?', 'Starts the event loop and runs a coroutine to completion.')])

# ---------------------------------------------------------------- 6
lesson(6, 'asyncio.gather', 15, ['py.gather'], [
    teach('Many waits at once', '''
        Awaiting one coroutine after another is still sequential. `asyncio.gather` runs several **concurrently** and returns all their results, in order:

        ```python
        results = await asyncio.gather(read("a"), read("b"), read("c"))
        ```

        Three 0.1 s waits take about 0.1 s total, not 0.3 s.
    '''),
    read('Concurrent sleeps', [
        line('import asyncio, time', ''),
        line('async def job(n):', ''),
        line('    await asyncio.sleep(0.2)', ''),
        line('    return n * 10', ''),
        line('async def main():', ''),
        line('    start = time.time()', ''),
        line('    out = await asyncio.gather(job(1), job(2), job(3))', 'All three wait together.'),
        line('    print(out)', ''),
        line('    print(time.time() - start < 0.4)', ''),
        line('asyncio.run(main())', '', ('What is the second line shown?', ['`True`', '`False`'], 0, 'About 0.2 s, not 0.6 s.')),
    ], output='[10, 20, 30]\nTrue'),
    teach('Gathering from a list', '''
        Build the coroutines with a comprehension and unpack the list into `gather` with `*`:

        ```python
        names = ["us", "eu", "jp"]
        results = await asyncio.gather(*[ping(n) for n in names])
        ```

        The `*` spreads a list into separate arguments, the same `*` as in `*args`.
    '''),
    read('Unpacking a list into gather', [
        line('import asyncio', ''),
        line('async def size(s):', ''),
        line('    await asyncio.sleep(0.01)', ''),
        line('    return len(s)', ''),
        line('async def main():', ''),
        line('    print(await asyncio.gather(*[size(w) for w in ["RX", "S13"]]))', ''),
        line('asyncio.run(main())', '', ('What does this show?', ['`[2, 3]`', '`5`'], 0, '')),
    ], output='[2, 3]'),
    quiz(
        ('What order are gather\'s results in?', ['Finish order', 'The order the coroutines were passed'], 1, ''),
        ('What does `*` do in `gather(*coros)`?', ['Multiplies', 'Spreads the list into separate arguments'], 1, ''),
    ),
    typealong('Ping every region', '''
        We'll ping four regions concurrently and show results plus timing:

        ```
        ['us 20ms', 'eu 90ms', 'jp 150ms', 'au 180ms']
        True
        ```
    ''', ['py.gather', 'py.async', 'py.import', 'py.comprehension', 'py.dict', 'py.def', 'py.return', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `asyncio, time`; define `async def ping(region)` that sleeps `0.2` and returns `f"{region} {ms}ms"` using `{"us": 20, "eu": 90, "jp": 150, "au": 180}`', '', '',
              'import asyncio, time\nasync def ping(region):\n    await asyncio.sleep(0.2)\n    ms = {"us": 20, "eu": 90, "jp": 150, "au": 180}[region]\n    return f"{region} {ms}ms"', '',
              [probe('ping', 'asyncio.run(ping("jp"))', "'jp 150ms'", 'Define `ping`.')]),
        bwalk('Define `async def main()` that times a `gather` over a comprehension of `ping` for `["us", "eu", "jp", "au"]`, printing results and whether it took under `0.4` s', '', '',
              'async def main():\n    start = time.time()\n    out = await asyncio.gather(*[ping(r) for r in ["us", "eu", "jp", "au"]])\n    print(out)\n    print(time.time() - start < 0.4)', '',
              [pattern('gather', r'asyncio\.gather\(\s*\*\s*\[', 'Gather over a list with `*`.')]),
        bwalk('Run `main`', '', '', 'asyncio.run(main())', '', [out('pings', "['us 20ms', 'eu 90ms', 'jp 150ms', 'au 180ms']\nTrue")]),
    ]),
    assignment('Gather doubles', '''
        Import `asyncio`. Define `async def double(n)` that awaits `asyncio.sleep(0.05)` and returns `n * 2`. In `async def main()`, gather `double` for `[1, 2, 3]` (with `*` and a comprehension) and print the list. Run it.
    ''', ['Shows `[2, 4, 6]`', 'Uses asyncio.gather'],
        'import asyncio\nasync def double(n):\n    await asyncio.sleep(0.05)\n    return n * 2\nasync def main():\n    print(await asyncio.gather(*[double(n) for n in [1, 2, 3]]))\nasyncio.run(main())',
        ['py.gather', 'py.async', 'py.import', 'py.comprehension', 'py.def', 'py.return', 'py.print'],
        [out('Shows `[2, 4, 6]`', '[2, 4, 6]'), pattern('Uses asyncio.gather', r'asyncio\.gather\(', 'Use `asyncio.gather`.')],
        ['`gather(*[double(n) for n in ...])`']),
], [('What does asyncio.gather do?', 'Runs coroutines concurrently and returns their results in order.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Queues: producers and consumers', 15, ['py.queue'], [
    teach('Passing work between threads', '''
        A **queue** is a thread-safe line: producers `put` items in, consumers `get` them out in order. No locks needed, as the queue handles it.

        ```python
        import queue
        q = queue.Queue()
        q.put("job 1")
        print(q.get())   # job 1
        ```

        This is how real systems pass jobs from a web server to background workers.
    '''),
    read('First in, first out', [
        line('import queue', ''),
        line('q = queue.Queue()', ''),
        line('for job in ["a", "b", "c"]:', ''),
        line('    q.put(job)', ''),
        line('print(q.get(), q.get())', '', ('What does this show?', ['`a b`', '`c b`'], 0, 'Queues are first in, first out.')),
    ], output='a b'),
    teach('A worker thread', '''
        A worker loops forever, taking jobs; a special value like `None` tells it to stop:

        ```python
        def worker():
            while True:
                job = q.get()
                if job is None:
                    break
                handle(job)
        ```

        The main program puts jobs, then `None`, then joins the worker.
    '''),
    read('One worker', [
        line('import queue, threading', ''),
        line('q = queue.Queue()', ''),
        line('done = []', ''),
        line('def worker():', ''),
        line('    while True:', ''),
        line('        job = q.get()', 'Waits until an item is available.'),
        line('        if job is None:', 'The stop signal.'),
        line('            break', ''),
        line('        done.append(job.upper())', ''),
        line('t = threading.Thread(target=worker)', ''),
        line('t.start()', ''),
        line('for j in ["oil", "tires"]:', ''),
        line('    q.put(j)', ''),
        line('q.put(None)', ''),
        line('t.join()', ''),
        line('print(done)', '', ('What does this show?', ["`['OIL', 'TIRES']`", '`[]`'], 0, '')),
    ], output="['OIL', 'TIRES']"),
    quiz(
        ('What order does a Queue give items back?', ['Random', 'First in, first out'], 1, ''),
        ('How does the worker know to stop?', ['It never stops', 'A special stop value like None'], 1, ''),
    ),
    typealong('Pit crew queue', '''
        A worker thread will process pit jobs from a queue until told to stop:

        ```
        ['fuel done', 'tires done', 'wing done']
        ```
    ''', ['py.queue', 'py.thread', 'py.break', 'py.while', 'py.import', 'py.append', 'py.for-list', 'py.def', 'py.if', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `queue, threading`; make `jobs = queue.Queue()` and `log = []`', '', '', 'import queue, threading\njobs = queue.Queue()\nlog = []', '',
              [probe('setup', 'log', '[]', 'Set up the queue and log.')]),
        bwalk('Define `crew()` that loops: get a job; on `None` break; else append `f"{job} done"` to `log`', '', '',
              'def crew():\n    while True:\n        job = jobs.get()\n        if job is None:\n            break\n        log.append(f"{job} done")', '',
              [pattern('crew', r'def\s+crew\(\s*\)\s*:[\s\S]*jobs\.get\(\s*\)[\s\S]*if\s+job\s+is\s+None\s*:\s*\n\s+break', 'Define `crew` as described.')]),
        bwalk('Start a crew thread, put `"fuel"`, `"tires"`, `"wing"`, then `None`; join and show `log`', '', '',
              't = threading.Thread(target=crew)\nt.start()\nfor j in ["fuel", "tires", "wing"]:\n    jobs.put(j)\njobs.put(None)\nt.join()\nprint(log)', '',
              [out('log', "['fuel done', 'tires done', 'wing done']")]),
    ]),
    assignment('Uppercase worker', '''
        Using a `queue.Queue` and one worker thread that stops on `None`, uppercase the words `"rx"`, `"s13"` into a list `out`. Join the worker and show `out`.
    ''', ["Shows `['RX', 'S13']`", 'Uses queue.Queue'],
        'import queue, threading\nq = queue.Queue()\nout = []\ndef worker():\n    while True:\n        w = q.get()\n        if w is None:\n            break\n        out.append(w.upper())\nt = threading.Thread(target=worker)\nt.start()\nfor w in ["rx", "s13"]:\n    q.put(w)\nq.put(None)\nt.join()\nprint(out)',
        ['py.queue', 'py.thread', 'py.break', 'py.while', 'py.import', 'py.append', 'py.for-list', 'py.def', 'py.if', 'py.print', 'py.string'],
        [out("Shows `['RX', 'S13']`", "['RX', 'S13']"), pattern('Uses queue.Queue', r'queue\.Queue\(', 'Create a `queue.Queue()`.')],
        ['Same shape as the pit crew.']),
], [('What is a queue for?', 'Passing work safely between threads, first in first out.')])
