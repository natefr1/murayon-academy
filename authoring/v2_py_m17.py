# Python Module 17: performance. Executed inside v2_python.py.
MOD[0] = 'py-m17'

CONCEPTS.update({
    'py.timing': 'measuring time with perf_counter',
    'py.bigo': 'Big-O: how work grows with input size',
    'py.profile': 'profiling with cProfile',
    'py.cache': 'caching with lru_cache',
    'py.memory': 'memory: generators, getsizeof, __slots__',
    'py.algorithms': 'choosing algorithms: sort and bisect',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Measuring time', 12, ['py.timing'], [
    teach('Measure before you optimise', '''
        Guessing where code is slow is usually wrong. **Measure**:

        ```python
        import time
        start = time.perf_counter()
        work()
        elapsed = time.perf_counter() - start
        ```

        `perf_counter` is a high-precision clock meant for timing. Run things a few times; single measurements are noisy.
    '''),
    read('Timing two approaches', [
        line('import time', ''),
        line('start = time.perf_counter()', ''),
        line('total = sum(range(1_000_000))', 'Built-in sum: runs in C.'),
        line('t_builtin = time.perf_counter() - start', ''),
        line('start = time.perf_counter()', ''),
        line('total2 = 0', ''),
        line('for i in range(1_000_000):', 'A Python loop: much more work per step.'),
        line('    total2 = total2 + i', ''),
        line('t_loop = time.perf_counter() - start', ''),
        line('print(total == total2, t_builtin < t_loop)', '', ('What does this show?', ['`True True`', '`True False`'], 0, 'Same answer; the built-in is faster.')),
    ], output='True True'),
    teach('timeit', '''
        `timeit` runs a snippet many times and gives the total, removing a lot of noise:

        ```python
        import timeit
        timeit.timeit(lambda: sorted(data), number=100)
        ```

        From a terminal: `python -m timeit "sum(range(1000))"`.
    '''),
    read('timeit with a lambda', [
        line('import timeit', ''),
        line('t = timeit.timeit(lambda: sorted([5, 3, 1]), number=1000)', '1000 runs.'),
        line('print(t > 0)', 'The exact number varies by machine.', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('Which clock is meant for timing code?', ['`time.time`', '`time.perf_counter`'], 1, ''),
        ('Why repeat measurements?', ['Single timings are noisy', 'It is required'], 0, ''),
    ),
    typealong('Join vs +=', '''
        We'll time building a long string two ways and confirm both give the same result:

        ```
        True
        True
        ```
    ''', ['py.timing', 'py.import', 'py.split', 'py.counter', 'py.for-range', 'py.comprehension', 'py.print'], [
        bwalk('Import `time`; time building `"".join(str(i) for i in range(200_000))` into `a`', '', '',
              'import time\nstart = time.perf_counter()\na = "".join(str(i) for i in range(200_000))\nt_join = time.perf_counter() - start', '',
              [probe('a', 'len(a) > 0', 'True', 'Build `a` with join and time it.')]),
        bwalk('Time building the same string with `b = b + str(i)` in a loop', '', '',
              'start = time.perf_counter()\nb = ""\nfor i in range(200_000):\n    b = b + str(i)\nt_plus = time.perf_counter() - start', '',
              [probe('b', 'a == b', 'True', 'Build `b` in a loop and time it.')]),
        bwalk('Show whether `a == b`, then whether both timings are positive', 'Which wins can vary by Python version, so we only check the results here; print the two times yourself to compare.', '',
              'print(a == b)\nprint(t_join > 0 and t_plus > 0)', '', [out('same', 'True\nTrue')]),
    ]),
    assignment('Time a sort', '''
        Import `time`. Time `sorted(range(100_000, 0, -1))` with `perf_counter`, store the result in `s`, then show whether `s[0] == 1` and whether the elapsed time is positive.
    ''', ['Shows `True` then `True`', 'Uses perf_counter'],
        'import time\nstart = time.perf_counter()\ns = sorted(range(100_000, 0, -1))\nelapsed = time.perf_counter() - start\nprint(s[0] == 1)\nprint(elapsed > 0)', ['py.timing', 'py.import', 'py.print'],
        [out('Shows `True` then `True`', 'True\nTrue'), pattern('Uses perf_counter', r'time\.perf_counter\(\s*\)', 'Use `time.perf_counter()`.')],
        ['`range(100_000, 0, -1)` counts down.']),
], [('First rule of optimisation?', 'Measure first.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Big-O', 15, ['py.bigo'], [
    teach('How work grows', '''
        **Big-O** describes how work grows as input grows:

        - **O(1)**: constant, same time for any size (dict/set lookup).
        - **O(n)**: grows with size (scanning a list).
        - **O(n²)**: nested loops, which explode fast.
        - **O(log n)**: halving each step (binary search).

        At 1,000,000 items, O(n) vs O(1) is a million times the work.
    '''),
    read('Counting steps', [
        line('def steps_linear(n):', ''),
        line('    return n', 'Scan everything once.'),
        line('def steps_nested(n):', ''),
        line('    return n * n', 'Compare every pair.'),
        line('print(steps_linear(1000), steps_nested(1000))', '', ('How much worse is O(n²) at 1000?', ['1000×', '2×'], 0, '')),
    ], output='1000 1000000'),
    teach('list `in` vs set `in`', '''
        `x in my_list` checks items one by one: **O(n)**. `x in my_set` jumps straight to it using a hash: **O(1)**.

        If you check membership many times, convert to a set once. It's one of the biggest easy wins in Python.
    '''),
    read('Membership speed', [
        line('import time', ''),
        line('items = list(range(100_000))', ''),
        line('as_set = set(items)', ''),
        line('start = time.perf_counter()', ''),
        line('for x in range(99_000, 99_200):', '200 lookups near the end of the list.'),
        line('    x in items', ''),
        line('t_list = time.perf_counter() - start', ''),
        line('start = time.perf_counter()', ''),
        line('for x in range(99_000, 99_200):', ''),
        line('    x in as_set', ''),
        line('t_set = time.perf_counter() - start', ''),
        line('print(t_set * 10 < t_list)', 'At least 10× faster.', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('What is the Big-O of looking up a key in a dict?', ['O(n)', 'O(1)'], 1, ''),
        ('Two nested loops over n items is...', ['O(n)', 'O(n²)'], 1, ''),
    ),
    typealong('Find duplicates fast', '''
        We'll find duplicate IDs two ways (pairs vs a set) and check they agree:

        ```
        [3, 7]
        True
        ```
    ''', ['py.bigo', 'py.set', 'py.append', 'py.in', 'py.for-list', 'py.for-range', 'py.def', 'py.return', 'py.if', 'py.print'], [
        bwalk('Define `dups_slow(ids)`: for each `i`, compare with every later `j`; collect values seen twice (no repeats), sorted', 'O(n²): every pair.', '',
              'def dups_slow(ids):\n    found = []\n    for i in range(len(ids)):\n        for j in range(i + 1, len(ids)):\n            if ids[i] == ids[j] and ids[i] not in found:\n                found.append(ids[i])\n    return sorted(found)', '',
              [probe('slow', 'dups_slow([1, 2, 1])', '[1]', 'Define `dups_slow`.')]),
        bwalk('Define `dups_fast(ids)` using a `seen` set and a `dups` set in one pass; return sorted', 'O(n): one pass, O(1) lookups.', '',
              'def dups_fast(ids):\n    seen = set()\n    dups = set()\n    for x in ids:\n        if x in seen:\n            dups.add(x)\n        seen.add(x)\n    return sorted(dups)', '',
              [probe('fast', 'dups_fast([1, 2, 1])', '[1]', 'Define `dups_fast`.')]),
        bwalk('For `ids = [3, 5, 7, 3, 9, 7, 3]`, show `dups_fast(ids)` and whether both functions agree', '', '',
              'ids = [3, 5, 7, 3, 9, 7, 3]\nprint(dups_fast(ids))\nprint(dups_fast(ids) == dups_slow(ids))', '', [out('dups', '[3, 7]\nTrue')]),
    ]),
    assignment('Common items', '''
        Define `common(a, b)` that returns the sorted items in both lists, using a set built from `b` for O(1) checks. Show `common([1, 4, 6, 9], [9, 2, 4])`.
    ''', ['Shows `[4, 9]`', 'Uses a set'],
        'def common(a, b):\n    bs = set(b)\n    return sorted(x for x in a if x in bs)\nprint(common([1, 4, 6, 9], [9, 2, 4]))',
        ['py.bigo', 'py.set', 'py.in', 'py.def', 'py.return', 'py.print'],
        [out('Shows `[4, 9]`', '[4, 9]'), pattern('Uses a set', r'set\(\s*b\s*\)', 'Build `set(b)` once.')],
        ['Build the set once, outside the loop.']),
], [('Why is `in` on a set fast?', 'Hashing gives O(1) lookup; lists scan O(n).')])

# ---------------------------------------------------------------- 3
lesson(3, 'Profiling', 15, ['py.profile'], [
    teach('Where does the time go?', '''
        A **profiler** measures how long each function takes inside a real run, so you optimise the right place.

        ```bash
        python -m cProfile -s cumulative main.py
        ```

        Or from code with `cProfile.Profile()`. Look for functions with high **cumulative** time (themselves plus everything they call) or huge call counts.
    '''),
    read('Profiling from code', [
        line('import cProfile, pstats, io', ''),
        line('def slow():', ''),
        line('    return sum(i * i for i in range(200_000))', ''),
        line('def fast():', ''),
        line('    return 42', ''),
        line('p = cProfile.Profile()', ''),
        line('p.enable()', 'Start recording.'),
        line('slow(); fast()', 'Two calls on one line.'),
        line('p.disable()', 'Stop.'),
        line('stats = pstats.Stats(p)', ''),
        line('names = {fn[2] for fn in stats.stats}', 'Each entry key is (file, line, function name).'),
        line('print("slow" in names and "fast" in names)', '', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    teach('Reading the numbers', '''
        `pstats` can sort and print the top entries:

        ```python
        pstats.Stats(p).sort_stats("cumulative").print_stats(5)
        ```

        Columns: **ncalls** (how many calls), **tottime** (time inside the function itself), **cumtime** (including callees). Fix the top entry, re-measure, repeat.
    '''),
    read('Call counts', [
        line('import cProfile, pstats', ''),
        line('def tick():', ''),
        line('    return 1', ''),
        line('p = cProfile.Profile()', ''),
        line('p.enable()', ''),
        line('for _ in range(50):', ''),
        line('    tick()', ''),
        line('p.disable()', ''),
        line('calls = [v[1] for k, v in pstats.Stats(p).stats.items() if k[2] == "tick"][0]', '`v[1]` is the number of calls.'),
        line('print(calls)', '', ('What does this show?', ['`50`', '`1`'], 0, '')),
    ], output='50'),
    quiz(
        ('What does cumulative time include?', ['Only the function\'s own code', 'The function plus everything it calls'], 1, ''),
        ('What should you do after fixing the top entry?', ['Ship', 'Re-measure'], 1, ''),
    ),
    typealong('Find the hot spot', '''
        We'll profile a small report and confirm which function was called most:

        ```
        parse 1000
        ```
    ''', ['py.profile', 'py.import', 'py.comprehension', 'py.split', 'py.int-convert', 'py.lambda', 'py.def', 'py.return', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `cProfile, pstats`; define `parse(line)` returning `int(line.split(",")[1])` and `report(lines)` returning `sum(parse(l) for l in lines)`', '', '',
              'import cProfile, pstats\ndef parse(line):\n    return int(line.split(",")[1])\ndef report(lines):\n    return sum(parse(l) for l in lines)', '',
              [probe('report', 'report(["a,1", "b,2"])', '3', 'Define both functions.')]),
        bwalk('Profile `report` on `["lap,58"] * 1000`', '`[x] * 1000` repeats a list.', '',
              'p = cProfile.Profile()\np.enable()\nreport(["lap,58"] * 1000)\np.disable()', '', [pattern('profiled', r'p\.enable\(\s*\)[\s\S]*report\([\s\S]*p\.disable\(\s*\)', 'Enable, run, disable.')]),
        bwalk('Find the stats entry with the most calls among `parse` and `report`; show its name and call count', '', '',
              'counts = {k[2]: v[1] for k, v in pstats.Stats(p).stats.items() if k[2] in ("parse", "report")}\nbusiest = max(counts, key=lambda n: counts[n])\nprint(f"{busiest} {counts[busiest]}")', '',
              [out('hot', 'parse 1000')]),
    ]),
    assignment('Count calls', '''
        Import `cProfile, pstats`. Define `square(n)` returning `n * n`. Profile calling it for every `n` in `range(250)`, then show how many times `square` was called (from the stats).
    ''', ['Shows `250`', 'Uses cProfile'],
        'import cProfile, pstats\ndef square(n):\n    return n * n\np = cProfile.Profile()\np.enable()\nfor n in range(250):\n    square(n)\np.disable()\nprint([v[1] for k, v in pstats.Stats(p).stats.items() if k[2] == "square"][0])',
        ['py.profile', 'py.import', 'py.comprehension', 'py.def', 'py.return', 'py.print'],
        [out('Shows `250`', '250'), pattern('Uses cProfile', r'cProfile\.Profile\(\s*\)', 'Create a `cProfile.Profile()`.')],
        ['`v[1]` is the call count.']),
], [('What does a profiler tell you?', 'Which functions take the time and how often they are called.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Caching', 15, ['py.cache'], [
    teach('Don\'t compute the same thing twice', '''
        If a function always gives the same output for the same input, remember the answers. `functools.lru_cache` does it with one decorator:

        ```python
        from functools import lru_cache

        @lru_cache(maxsize=None)
        def fib(n):
            return n if n < 2 else fib(n - 1) + fib(n - 2)
        ```

        Without the cache, `fib(35)` makes ~30 million calls; with it, 36.
    '''),
    read('Counting calls with and without', [
        line('from functools import lru_cache', ''),
        line('calls = 0', ''),
        line('@lru_cache(maxsize=None)', ''),
        line('def fib(n):', ''),
        line('    global calls', ''),
        line('    calls = calls + 1', 'Counts real computations.'),
        line('    return n if n < 2 else fib(n - 1) + fib(n - 2)', ''),
        line('print(fib(30), calls)', '', ('How many real calls?', ['`31`', 'About 2.7 million'], 0, 'Each n is computed once.')),
    ], output='832040 31'),
    teach('When not to cache', '''
        Only cache **pure** functions: same input → same output, no side effects. Don't cache things that read the clock, files or a database that changes.

        `maxsize` limits memory: `maxsize=128` keeps the 128 most recently used results. `fib.cache_info()` shows hits and misses.
    '''),
    read('cache_info', [
        line('from functools import lru_cache', ''),
        line('@lru_cache(maxsize=128)', ''),
        line('def tax(price):', ''),
        line('    return round(price * 0.08, 2)', ''),
        line('tax(100); tax(100); tax(50)', ''),
        line('info = tax.cache_info()', ''),
        line('print(info.hits, info.misses)', '', ('What does this show?', ['`1 2`', '`0 3`'], 0, 'The second tax(100) was a hit.')),
    ], output='1 2'),
    quiz(
        ('Which functions are safe to cache?', ['Any', 'Pure ones: same input, same output, no side effects'], 1, ''),
        ('What does a cache "hit" mean?', ['An error', 'The answer came from the cache'], 1, ''),
    ),
    typealong('Cached gear ratios', '''
        We'll cache an "expensive" calculation and confirm repeated calls are hits:

        ```
        3.0
        3 1
        ```
    ''', ['py.cache', 'py.decorator', 'py.from-import', 'py.timing', 'py.def', 'py.return', 'py.print'], [
        bwalk('Import `lru_cache` and `time`; define cached `ratio(rpm, kmh)` that sleeps `0.05` then returns `round(rpm / kmh / 10, 1)`', 'The sleep stands in for slow work.', '',
              'from functools import lru_cache\nimport time\n@lru_cache(maxsize=None)\ndef ratio(rpm, kmh):\n    time.sleep(0.05)\n    return round(rpm / kmh / 10, 1)', '',
              [probe('ratio', 'ratio(6000, 200)', '3.0', 'Define the cached function.')]),
        bwalk('Call `ratio(6000, 200)` four times and show the last result', '', '',
              'for _ in range(3):\n    ratio(6000, 200)\nprint(ratio(6000, 200))', '', [out('result', '3.0')]),
        bwalk('Show `cache_info().hits` and `.misses`', '', '', 'info = ratio.cache_info()\nprint(info.hits, info.misses)', '', [out('info', '3.0\n3 1')]),
    ]),
    assignment('Cached squares', '''
        Using `@lru_cache(maxsize=None)`, define `sq(n)` returning `n * n`. Call `sq(9)` three times and `sq(4)` once, then show `cache_info().hits` and `.misses`.
    ''', ['Shows `2 2`', 'Uses lru_cache'],
        'from functools import lru_cache\n@lru_cache(maxsize=None)\ndef sq(n):\n    return n * n\nsq(9)\nsq(9)\nsq(9)\nsq(4)\ninfo = sq.cache_info()\nprint(info.hits, info.misses)',
        ['py.cache', 'py.decorator', 'py.from-import', 'py.def', 'py.return', 'py.print'],
        [out('Shows `2 2`', '2 2'), pattern('Uses lru_cache', r'@lru_cache\(', 'Decorate with `@lru_cache`.')],
        ['First call of each input is a miss.']),
], [('What does lru_cache do?', 'Remembers results of a pure function so repeat calls are instant.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Memory', 15, ['py.memory'], [
    teach('Lists hold everything at once', '''
        A list of a million numbers keeps all of them in memory. A **generator** produces them one at a time:

        ```python
        import sys
        sys.getsizeof([x for x in range(1_000_000)])   # ~8 MB
        sys.getsizeof(x for x in range(1_000_000))     # ~200 bytes
        ```

        For streaming data (big files, logs), generators keep memory flat.
    '''),
    read('Size comparison', [
        line('import sys', ''),
        line('big_list = [x for x in range(100_000)]', ''),
        line('gen = (x for x in range(100_000))', ''),
        line('print(sys.getsizeof(gen) * 1000 < sys.getsizeof(big_list))', 'Over 1000× smaller.', ('What does this show?', ['`True`', '`False`'], 0, '')),
        line('print(sum(gen) == sum(big_list))', 'Same values.'),
    ], output='True\nTrue'),
    teach('__slots__ for many small objects', '''
        Normal objects store attributes in a dictionary, which costs memory per object. `__slots__` fixes the attribute names and drops the dictionary:

        ```python
        class Point:
            __slots__ = ("x", "y")
            def __init__(self, x, y):
                self.x = x
                self.y = y
        ```

        With millions of objects, that's a big saving. (You can't add new attributes to slotted objects.)
    '''),
    read('No __dict__', [
        line('class Slim:', ''),
        line('    __slots__ = ("x",)', ''),
        line('    def __init__(self, x):', ''),
        line('        self.x = x', ''),
        line('s = Slim(1)', ''),
        line('print(hasattr(s, "__dict__"))', '', ('What does this show?', ['`True`', '`False`'], 1, 'No per-object dictionary.')),
    ], output='False'),
    quiz(
        ('Why use a generator for huge data?', ['Faster maths', 'It keeps only one item in memory at a time'], 1, ''),
        ('What does `__slots__` remove?', ['Methods', 'The per-object attribute dictionary'], 1, ''),
    ),
    typealong('Streaming log stats', '''
        We'll compute stats over a "large" log with a generator pipeline, never building a full list:

        ```
        7500
        True
        ```
    ''', ['py.memory', 'py.yield', 'py.genexpr', 'py.import', 'py.def', 'py.for-range', 'py.print'], [
        bwalk('Define generator `lines(n)` yielding `f"lap,{58 + i % 5}"` for `i` in `range(n)`', '', '',
              'def lines(n):\n    for i in range(n):\n        yield f"lap,{58 + i % 5}"', '',
              [probe('lines', 'list(lines(2))', "['lap,58', 'lap,59']", 'Define the generator.')]),
        bwalk('Count lines where the time is `>= 60` using a generator expression over `lines(12_500)`', '`i % 5` cycles 0–4, so 3 of every 5 laps are 60+.', '',
              'print(sum(1 for l in lines(12_500) if int(l.split(",")[1]) >= 60))', '', [out('count', '7500')]),
        bwalk('Import `sys`; show whether the generator object `lines(12_500)` is under 500 bytes', '', '', 'import sys\nprint(sys.getsizeof(lines(12_500)) < 500)', '', [out('small', '7500\nTrue')]),
    ]),
    assignment('Streaming temperatures', '''
        Define a generator `temps(n)` yielding `90 + i % 4` for `i` in `range(n)`. Using a generator expression over `temps(8000)`, count readings `>= 92` and show the count. Then import `sys` and show whether `sys.getsizeof(temps(8000))` is under 500.
    ''', ['Shows `4000` then `True`', 'Uses a generator'],
        'def temps(n):\n    for i in range(n):\n        yield 90 + i % 4\nprint(sum(1 for t in temps(8000) if t >= 92))\nimport sys\nprint(sys.getsizeof(temps(8000)) < 500)',
        ['py.memory', 'py.yield', 'py.genexpr', 'py.import', 'py.def', 'py.for-range', 'py.print'],
        [out('Shows `4000` then `True`', '4000\nTrue'), pattern('Uses a generator', r'\byield\b', 'Use `yield` in `temps`.')],
        ['`i % 4` cycles 0–3, so half the readings are 92+.']),
], [('Generator vs list memory?', 'A generator holds one item at a time; a list holds everything.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Choosing algorithms', 15, ['py.algorithms'], [
    teach('Sorted data is searchable data', '''
        Searching an unsorted list is O(n). If the list is **sorted**, **binary search** halves the range each step: O(log n). A million items take about 20 steps.

        Python's `bisect` module does binary search:

        ```python
        import bisect
        i = bisect.bisect_left(sorted_list, value)
        ```

        It returns the position where `value` is (or would be inserted).
    '''),
    read('bisect', [
        line('import bisect', ''),
        line('times = [55, 57, 58, 60, 63]', 'Must be sorted.'),
        line('print(bisect.bisect_left(times, 58))', 'Where 58 is.'),
        line('print(bisect.bisect_left(times, 59))', 'Where 59 would go.', ('What does this show?', ['`3`', '`2`'], 0, 'Between 58 (index 2) and 60 (index 3).')),
    ], output='2\n3'),
    teach('Sort once, search many', '''
        Sorting costs O(n log n) once; then each search is O(log n). That beats O(n) per search when you search many times.

        `bisect.insort(lst, x)` inserts while keeping the list sorted. Handy for leaderboards.

        Rule of thumb: pick the **data structure** first (set, dict, sorted list); the speed usually follows.
    '''),
    read('A live leaderboard', [
        line('import bisect', ''),
        line('board = [55, 58, 61]', ''),
        line('bisect.insort(board, 57)', 'Inserted in order.'),
        line('print(board, bisect.bisect_left(board, 57) + 1)', 'Position counting from 1.', ('What place is 57?', ['`2`', '`4`'], 0, '')),
    ], output='[55, 57, 58, 61] 2'),
    quiz(
        ('What does binary search require?', ['A set', 'Sorted data'], 1, ''),
        ('Roughly how many steps to binary-search a million items?', ['20', '1,000,000'], 0, ''),
    ),
    typealong('Rank a new lap', '''
        We'll keep a sorted leaderboard of lap times and find where new laps would place:

        ```
        3
        [55, 57, 58, 59, 61]
        ```
    ''', ['py.algorithms', 'py.import', 'py.list', 'py.def', 'py.return', 'py.print'], [
        bwalk('Import `bisect`; store sorted `board = [55, 57, 58, 61]`', '', '', 'import bisect\nboard = [55, 57, 58, 61]', '', [probe('board', 'board', '[55, 57, 58, 61]', 'Create the board.')]),
        bwalk('Define `place(t)` returning the 1-based position a time `t` would take', '', '', 'def place(t):\n    return bisect.bisect_left(board, t) + 1', '',
              [probe('place', 'place(50)', '1', 'Define `place`.')]),
        bwalk('Show `place(57.5)`, then insert `59` with `insort` and show the board', '', '', 'print(place(57.5))\nbisect.insort(board, 59)\nprint(board)', '',
              [out('ranked', '3\n[55, 57, 58, 59, 61]')]),
    ]),
    assignment('Price brackets', '''
        Import `bisect`. With sorted `limits = [100, 500, 1000]`, show `bisect.bisect_left(limits, 450)` (which bracket 450 falls in), then insert `750` with `insort` and show `limits`.
    ''', ['Shows `1` then `[100, 500, 750, 1000]`', 'Uses bisect'],
        'import bisect\nlimits = [100, 500, 1000]\nprint(bisect.bisect_left(limits, 450))\nbisect.insort(limits, 750)\nprint(limits)', ['py.algorithms', 'py.import', 'py.list', 'py.print'],
        [out('Shows `1` then `[100, 500, 750, 1000]`', '1\n[100, 500, 750, 1000]'), pattern('Uses bisect', r'bisect\.insort\(', 'Insert with `bisect.insort`.')],
        ['bisect_left, then insort.']),
], [('Why sort before searching many times?', 'Each search becomes O(log n) with binary search.')])
