# Debugging Module 7: performance.
MOD[0] = 'dbg-m07'

CONCEPTS.update({
    'dbg.profiling': 'profiling to find hotspots',
    'dbg.complexity': 'accidental quadratic code',
    'dbg.caching': 'caching repeated work',
})

lesson(1, 'Find the hotspot', 15, ['dbg.profiling'], [
    teach('Slow is a bug too', '''
        Programs usually spend most of their time in a few places (**hotspots**). Guessing which is unreliable; **measure**:

        - `time.perf_counter()` around a block for quick timing
        - `cProfile` to see time per function: `python -m cProfile -s cumtime main.py`

        Optimise the hotspot, then measure again.
    '''),
    sread('Counting calls with cProfile', [
        line('import cProfile, pstats, io', ''),
        line('def slow(): return sum(i * i for i in range(20000))', ''),
        line('def fast(): return 1', ''),
        line('def main():', ''),
        line('    for _ in range(5): slow(); fast()', ''),
        line('pr = cProfile.Profile(); pr.enable(); main(); pr.disable()', ''),
        line('stats = pstats.Stats(pr)', ''),
        line('calls = {k[2]: v[0] for k, v in stats.stats.items() if k[2] in ("slow", "fast")}', 'Call counts by function name.'),
        line('print(calls["slow"], calls["fast"])', '', ('How many calls each?', ['5 5', '1 1'], 0, '')),
    ], output='5 5'),
    teach('Timing helper', '''
        `time.perf_counter()` is the high-resolution clock for measuring durations. Compare versions by ratio, not absolute times.
    '''),
    sread('perf_counter', [
        line('import time', ''),
        line('t0 = time.perf_counter()', ''),
        line('total = sum(range(100000))', ''),
        line('elapsed = time.perf_counter() - t0', ''),
        line('print(total, elapsed > 0)', '', ('What prints?', ['`4999950000 True`', 'A time'], 0, '')),
    ], output='4999950000 True'),
    quiz(
        ('What is a hotspot?', ['Where a program spends most of its time', 'A Wi-Fi network'], 0, ''),
        ('Which tool shows time per function?', ['cProfile', 'print'], 0, ''),
    ),
    typealong('Which is slower?', '''
        ```
        same result: True
        string building slower: True
        ```
    ''', ['dbg.profiling'], [
        walk('Two ways to join 20,000 digits', '', '', 'import time\n\ndef concat():\n    s = ""\n    for i in range(20000):\n        s += str(i % 10)\n    return s\n\ndef join():\n    return "".join(str(i % 10) for i in range(20000))', '', [pattern('two', r'def\s+join\(\):', 'Write both.')]),
        walk('Check results match, then time both', '', '', 'print("same result:", concat() == join())\n\ndef timed(f):\n    t0 = time.perf_counter()\n    for _ in range(5):\n        f()\n    return time.perf_counter() - t0\n\nprint("string building slower:", timed(concat) > timed(join) * 0.3)', 'A loose ratio keeps the check stable on any machine.', [out('timing', 'same result: True\nstring building slower: True')]),
    ]),
    assignment('Time a block', '''
        Time `sorted(range(100000, 0, -1))` with perf_counter and print `took time: True` when the elapsed value is positive.
    ''', ['Prints `took time: True`'],
        'import time\nt0 = time.perf_counter()\nsorted(range(100000, 0, -1))\nprint("took time:", time.perf_counter() - t0 > 0)', ['dbg.profiling'],
        [out('Prints `took time: True`', 'took time: True')], ['Subtract the start.']),
], [('First rule of performance debugging?', 'Measure to find the hotspot before changing anything.')])

lesson(2, 'Accidental quadratic', 15, ['dbg.complexity'], [
    teach('Fine at 100, dead at 100,000', '''
        The most common performance bug: a search inside a loop. `if x in some_list` checks every item, so a loop over n items doing it costs n × n.

        Fixes: use a `set` or `dict` for membership (constant time), sort once instead of repeatedly, and avoid `list.pop(0)` / `insert(0, x)` in loops (use `collections.deque`).
    '''),
    sread('Counting comparisons', [
        line('n = 10000', ''),
        line('print("list lookups:", n * n // 2, "comparisons; set lookups:", n)', 'Roughly: a list search scans half on average.', ('Which is smaller?', ['set lookups', 'list lookups'], 0, '')),
    ], output='list lookups: 50000000 comparisons; set lookups: 10000'),
    teach('Set vs list', '''
        Converting a list to a set once (`seen = set(items)`) makes every later `in` check nearly instant.
    '''),
    sread('Duplicates the fast way', [
        line('vins = ["A1", "B2", "A1", "C3", "B2"]', ''),
        line('seen, dupes = set(), []', ''),
        line('for v in vins:', ''),
        line('    if v in seen: dupes.append(v)', 'Set lookup: constant time.'),
        line('    seen.add(v)', ''),
        line('print(dupes)', '', ('What prints?', ["`['A1', 'B2']`", "`['A1']`"], 0, '')),
    ], output="['A1', 'B2']"),
    quiz(
        ('`x in list` inside a loop over the list costs?', ['O(n²)', 'O(n)'], 0, ''),
        ('Fast structure for membership tests?', ['set', 'list'], 0, ''),
    ),
    typealong('Common customers', '''
        ```
        in both: ['Ava', 'Leo']
        ```
    ''', ['dbg.complexity'], [
        walk('Two customer lists; turn one into a set', '', '', 'march = ["Ava", "Sam", "Leo", "Mia"]\napril = ["Leo", "Zoe", "Ava"]\napril_set = set(april)', '', [pattern('set', r'set\(april\)', 'Make a set.')]),
        walk('Collect names from March that are in April, in March order', '', '', 'both = [name for name in march if name in april_set]\nprint("in both:", both)', '', [out('both', "in both: ['Ava', 'Leo']")]),
    ]),
    assignment('Queue fix', '''
        Use `collections.deque` with `popleft()` to process `["a", "b", "c"]` in order, printing each.
    ''', ['Prints `a`, `b`, `c`'],
        'from collections import deque\nq = deque(["a", "b", "c"])\nwhile q:\n    print(q.popleft())', ['dbg.complexity'],
        [out('Prints `a`, `b`, `c`', 'a\nb\nc')], ['popleft is O(1).']),
], [('How do you fix a slow `in` check inside a loop?', 'Build a set once and look up in it.')])

lesson(3, 'Caching', 12, ['dbg.caching'], [
    teach('Don\'t compute twice', '''
        If a function is called repeatedly with the same arguments, store the results. `functools.lru_cache` does it with one line:

        ```python
        @lru_cache(maxsize=None)
        def fib(n): ...
        ```

        Only cache **pure** functions (same input → same output); caching something that depends on time or files gives stale answers.
    '''),
    sread('Exponential to linear', [
        line('from functools import lru_cache', ''),
        line('calls = 0', ''),
        line('def fib(n):', ''),
        line('    global calls; calls += 1', ''),
        line('    return n if n < 2 else fib(n - 1) + fib(n - 2)', ''),
        line('fib(20); print("uncached calls:", calls)', ''),
        line('fib = lru_cache(maxsize=None)(fib); calls = 0', 'Wrap the same function in a cache.'),
        line('fib(20); print("cached calls:", calls)', '', ('Roughly how many cached calls?', ['21', '21891'], 0, '')),
    ], output='uncached calls: 21891\ncached calls: 21'),
    teach('Cache invalidation', '''
        A cache must be cleared when the underlying data changes: `fib.cache_clear()`. Stale caches are a classic source of "but I changed it!" bugs.
    '''),
    sread('Clearing', [
        line('from functools import lru_cache', ''),
        line('rates = {"usd": 1.0}', ''),
        line('@lru_cache(maxsize=None)', ''),
        line('def rate(c): return rates[c]', 'Not pure: depends on the dict.'),
        line('print(rate("usd")); rates["usd"] = 1.1', ''),
        line('print(rate("usd")); rate.cache_clear(); print(rate("usd"))', '', ('What is printed second?', ['`1.0` (stale)', '`1.1`'], 0, '')),
    ], output='1.0\n1.0\n1.1'),
    quiz(
        ('Which functions are safe to cache?', ['Pure ones', 'Ones that read the clock'], 0, ''),
        ('Symptom of a stale cache?', ['Old values after data changed', 'A SyntaxError'], 0, ''),
    ),
    typealong('Cached lookup', '''
        ```
        slow lookups performed: 2
        ```
    ''', ['dbg.caching'], [
        walk('A "slow" function that counts how often it really runs', '', '', 'from functools import lru_cache\nruns = 0\n\n@lru_cache(maxsize=None)\ndef spec(model):\n    global runs\n    runs += 1\n    return {"RX-7": 255, "S13": 205}[model]', '', [pattern('cache', r'@lru_cache', 'Decorate with lru_cache.')]),
        walk('Ask five times for two models', '', '', 'for m in ["RX-7", "S13", "RX-7", "RX-7", "S13"]:\n    spec(m)\nprint("slow lookups performed:", runs)', '', [out('cached', 'slow lookups performed: 2')]),
    ]),
    assignment('Cached square', '''
        Decorate `square(n)` with `lru_cache`, call it with 4 three times, and print `square.cache_info().hits`: `2`.
    ''', ['Prints `2`'],
        'from functools import lru_cache\n\n@lru_cache(maxsize=None)\ndef square(n):\n    return n * n\n\nfor _ in range(3):\n    square(4)\nprint(square.cache_info().hits)', ['dbg.caching'],
        [out('Prints `2`', '2')], ['First call is a miss.']),
], [('When is caching wrong?', 'When the function is not pure, so cached results go stale.')])
