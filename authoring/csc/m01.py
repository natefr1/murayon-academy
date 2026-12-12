# CS Module 1: complexity analysis.
MOD[0] = 'cs-m01'

CONCEPTS.update({
    'cs.counting': 'counting operations',
    'cs.asymptotic': 'Big O, Omega and Theta',
    'cs.space': 'space complexity and trade-offs',
})

lesson(1, 'Counting steps', 15, ['cs.counting'], [
    teach('Measuring algorithms without a stopwatch', '''
        Running time depends on the machine, so computer scientists count **basic operations** as a function of the input size *n*. A loop over n items does about n steps; a loop inside a loop does about n².

        We care how the count **grows**: an algorithm that's fine at n = 100 may be useless at n = 1,000,000.
    '''),
    pread('Counting comparisons', [
        line('def count_pairs(n):', ''),
        line('    ops = 0', ''),
        line('    for i in range(n):', ''),
        line('        for j in range(n):', ''),
        line('            ops += 1', 'One comparison per (i, j) pair.'),
        line('    return ops', ''),
        line('print([count_pairs(n) for n in (10, 100, 1000)])', '', ('10× more input gives how many times more work?', ['100×', '10×'], 0, '')),
    ]),
    teach('Dominant terms', '''
        `3n² + 5n + 20` behaves like n² once n is large: the other terms barely matter. We drop constants and lower-order terms.
    '''),
    pread('Terms at large n', [
        line('n = 10_000', ''),
        line('total = 3 * n * n + 5 * n + 20', ''),
        line('print(round(3 * n * n / total, 4))', 'Share of the total from the n² term.', ('Roughly what share?', ['Almost all', 'Half'], 0, '')),
    ]),
    quiz(
        ('What do we count instead of seconds?', ['Basic operations as n grows', 'Lines of code'], 0, ''),
        ('What dominates 4n² + 100n?', ['n²', '100n'], 0, ''),
    ),
    typealong('Linear vs quadratic', '''
        ```
        n=10: linear 10, quadratic 100
        n=1000: linear 1000, quadratic 1000000
        ```
    ''', ['cs.counting'], pwalks('', [
        ('Two counting functions', '', 'def linear(n):\n    return sum(1 for _ in range(n))\n\ndef quadratic(n):\n    return sum(1 for _ in range(n) for _ in range(n))', ''),
        ('Compare them at two sizes', '', 'for n in (10, 1000):\n    print(f"n={n}: linear {linear(n)}, quadratic {quadratic(n)}")', ''),
    ])),
    passign('Triangle count', '''
        Count the iterations of `for i in range(n): for j in range(i):` for n = 100 and print it.
    ''', 'Prints 4950', 'n = 100\nops = 0\nfor i in range(n):\n    for j in range(i):\n        ops += 1\nprint(ops)', ['cs.counting'], ['It is n(n-1)/2.']),
], [('Why count operations instead of timing?', 'Counts describe growth independent of the machine.')])

lesson(2, 'Big O, Omega, Theta', 15, ['cs.asymptotic'], [
    teach('Bounds', '''
        - **O(f)**: grows **at most** like f (upper bound)
        - **Ω(f)**: grows **at least** like f (lower bound)
        - **Θ(f)**: both: grows **exactly** like f

        Linear search is O(n) in the worst case and Ω(1) in the best (found first). Common classes, best to worst: O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), O(n!).
    '''),
    pread('Growth table', [
        line('import math', ''),
        line('for n in (8, 64, 1024):', ''),
        line('    print(n, int(math.log2(n)), n * int(math.log2(n)), n * n)', 'n, log n, n log n, n².', ('Which grows slowest?', ['log n', 'n log n'], 0, '')),
    ]),
    teach('Best, worst, average', '''
        State which case you mean. Quicksort is O(n log n) on average but O(n²) in the worst case.
    '''),
    pread('Best and worst cases', [
        line('def linear_search(xs, t):', ''),
        line('    for i, x in enumerate(xs):', ''),
        line('        if x == t: return i + 1', 'Return the number of comparisons.'),
        line('    return len(xs)', ''),
        line('xs = list(range(1000))', ''),
        line('print(linear_search(xs, 0), linear_search(xs, 999))', '', ('Comparisons in the worst case?', ['1000', '1'], 0, '')),
    ]),
    quiz(
        ('Θ(n) means?', ['Grows exactly linearly', 'At most linearly'], 0, ''),
        ('Which is faster for large n: O(n log n) or O(n²)?', ['O(n log n)', 'O(n²)'], 0, ''),
    ),
    typealong('Binary vs linear search steps', '''
        ```
        n=1024: linear 1024, binary 11
        ```
    ''', ['cs.asymptotic', 'cs.counting'], pwalks('', [
        ('Count binary search steps for a missing target', '', 'def binary_steps(n):\n    lo, hi, steps = 0, n - 1, 0\n    while lo <= hi:\n        steps += 1\n        mid = (lo + hi) // 2\n        lo = mid + 1\n    return steps', 'Always going right simulates a miss past the end.'),
        ('Compare with linear search at n = 1024', '', 'n = 1024\nprint(f"n={n}: linear {n}, binary {binary_steps(n)}")', ''),
    ])),
    passign('Classify', '''
        Store `{"for x in xs": "O(n)", "dict lookup": "O(1)", "nested loops": "O(n^2)"}` and print the class for `"dict lookup"`.
    ''', 'Prints O(1)', 'classes = {"for x in xs": "O(n)", "dict lookup": "O(1)", "nested loops": "O(n^2)"}\nprint(classes["dict lookup"])', ['cs.asymptotic'], ['Dictionary lookup.']),
], [('O vs Θ?', 'O is an upper bound; Θ is a tight bound (both upper and lower).')])

lesson(3, 'Space complexity', 12, ['cs.space'], [
    teach('Memory is a resource too', '''
        **Space complexity** counts extra memory an algorithm allocates. Reversing a list in place is O(1) extra space; building a reversed copy is O(n).

        Trade-offs are everywhere: a hash set uses O(n) memory to make duplicate checks O(1) instead of O(n) each.
    '''),
    pread('In place vs copy', [
        line('import sys', ''),
        line('xs = list(range(10000))', ''),
        line('copy = xs[::-1]', 'O(n) extra memory.'),
        line('xs.reverse()', 'O(1) extra memory.'),
        line('print(xs == copy, sys.getsizeof(copy) > 10000)', '', ('Which used extra memory?', ['The slice copy', 'reverse()'], 0, '')),
    ]),
    teach('Recursion uses stack space', '''
        Each recursive call adds a stack frame: recursion of depth n costs O(n) space even if it allocates nothing else.
    '''),
    pread('Stack depth', [
        line('def depth(n): return 0 if n == 0 else 1 + depth(n - 1)', ''),
        line('print(depth(500))', '', ('Stack frames used?', ['About 500', '1'], 0, '')),
    ]),
    quiz(
        ('Extra space for in-place reversal?', ['O(1)', 'O(n)'], 0, ''),
        ('Why does recursion use space?', ['Each call adds a stack frame', 'It copies the input'], 0, ''),
    ),
    typealong('Duplicates: time vs space', '''
        ```
        no-memory version: True
        set version: True
        ```
    ''', ['cs.space', 'cs.asymptotic'], pwalks('', [
        ('O(1) space, O(n²) time', '', 'def has_dup_slow(xs):\n    return any(xs[i] == xs[j] for i in range(len(xs)) for j in range(i + 1, len(xs)))\n\nprint("no-memory version:", has_dup_slow([3, 1, 4, 1]))', ''),
        ('O(n) space, O(n) time', '', 'def has_dup_fast(xs):\n    return len(set(xs)) != len(xs)\n\nprint("set version:", has_dup_fast([3, 1, 4, 1]))', ''),
    ])),
    passign('Swap in place', '''
        Reverse `xs = [1, 2, 3, 4]` in place with a two-pointer swap loop (O(1) extra space) and print it.
    ''', 'Prints [4, 3, 2, 1]', 'xs = [1, 2, 3, 4]\nl, r = 0, len(xs) - 1\nwhile l < r:\n    xs[l], xs[r] = xs[r], xs[l]\n    l += 1\n    r -= 1\nprint(xs)', ['cs.space'], ['Swap the ends and move inward.']),
], [('What does space complexity measure?', 'Extra memory used as a function of input size.')])
