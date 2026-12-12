# Interview Module 6: binary search.
MOD[0] = 'int-m06'

CONCEPTS.update({
    'int.bsearch': 'classic binary search',
    'int.boundaries': 'lower/upper bound searches',
    'int.answerspace': 'binary search on the answer',
})

lesson(1, 'Classic binary search', 12, ['int.bsearch'], [
    teach('Halve each step', '''
        On a sorted array, compare the middle with the target and discard half. O(log n): a million items take about 20 steps.

        ```python
        lo, hi = 0, len(a) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if a[mid] == t: return mid
            if a[mid] < t: lo = mid + 1
            else: hi = mid - 1
        return -1
        ```
    '''),
    sread('Search', [
        line('def bs(a, t):', ''),
        line('    lo, hi = 0, len(a) - 1', ''),
        line('    while lo <= hi:', ''),
        line('        mid = (lo + hi) // 2', ''),
        line('        if a[mid] == t: return mid', ''),
        line('        if a[mid] < t: lo = mid + 1', ''),
        line('        else: hi = mid - 1', ''),
        line('    return -1', ''),
        line('print(bs([1, 3, 5, 7, 9, 11], 7), bs([1, 3, 5], 4))', '', ('What prints?', ['`3 -1`', '`7 -1`'], 0, '')),
    ], output='3 -1'),
    teach('Loop invariants', '''
        Off-by-one bugs live in the bounds. Decide what `lo` and `hi` mean ("target, if present, is within a[lo..hi]") and keep that true every iteration.
    '''),
    sread('bisect module', [
        line('import bisect', ''),
        line('a = [1, 3, 5, 7]', ''),
        line('print(bisect.bisect_left(a, 5), bisect.bisect_left(a, 6))', 'Index where the value is or would be inserted.', ('Where would 6 go?', ['3', '2'], 0, '')),
    ], output='2 3'),
    quiz(
        ('Requirement for binary search?', ['Sorted data (or a monotonic condition)', 'Unique values'], 0, ''),
        ('Steps for a million items?', ['About 20', 'About 1000'], 0, ''),
    ),
    typealong('Rotated array search', '''
        ```
        4
        -1
        ```
    ''', ['int.bsearch'], [
        walk('In a rotated sorted array, one half is always sorted: decide which side to keep', '', '', 'def search(a, t):\n    lo, hi = 0, len(a) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if a[mid] == t:\n            return mid\n        if a[lo] <= a[mid]:\n            if a[lo] <= t < a[mid]:\n                hi = mid - 1\n            else:\n                lo = mid + 1\n        else:\n            if a[mid] < t <= a[hi]:\n                lo = mid + 1\n            else:\n                hi = mid - 1\n    return -1', '', [pattern('rot', r'def\s+search', 'Define search.')]),
        walk('Test it', '', '', 'print(search([4, 5, 6, 7, 0, 1, 2], 0))\nprint(search([4, 5, 6, 7, 0, 1, 2], 3))', '', [out('rotated', '4\n-1')]),
    ]),
    assignment('Square root', '''
        Binary search the integer square root of 70 (largest x with x*x <= 70) and print `8`.
    ''', ['Prints `8`'],
        'n = 70\nlo, hi = 0, n\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if mid * mid <= n:\n        ans = mid\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(ans)', ['int.bsearch'],
        [out('Prints `8`', '8')], ['Record mid when it is valid.']),
], [('Complexity of binary search?', 'O(log n).')])

lesson(2, 'First and last positions', 15, ['int.boundaries'], [
    teach('Lower and upper bound', '''
        With duplicates, "find any" isn't enough. **Lower bound**: the first index with `a[i] >= t`. **Upper bound**: the first index with `a[i] > t`. The count of t is `upper - lower`.

        Template (half-open `[lo, hi)`):

        ```python
        lo, hi = 0, len(a)
        while lo < hi:
            mid = (lo + hi) // 2
            if a[mid] < t: lo = mid + 1
            else: hi = mid
        return lo
        ```
    '''),
    sread('Lower bound', [
        line('def lower(a, t):', ''),
        line('    lo, hi = 0, len(a)', ''),
        line('    while lo < hi:', ''),
        line('        mid = (lo + hi) // 2', ''),
        line('        if a[mid] < t: lo = mid + 1', ''),
        line('        else: hi = mid', ''),
        line('    return lo', ''),
        line('print(lower([1, 2, 2, 2, 3], 2), lower([1, 2, 2, 2, 3], 4))', '', ('First 2 at?', ['1', '3'], 0, '')),
    ], output='1 5'),
    teach('Counting', '''
        `bisect_right(a, t) - bisect_left(a, t)` counts occurrences in O(log n).
    '''),
    sread('Count occurrences', [
        line('import bisect', ''),
        line('a = [1, 2, 2, 2, 3]', ''),
        line('print(bisect.bisect_right(a, 2) - bisect.bisect_left(a, 2))', '', ('How many 2s?', ['3', '1'], 0, '')),
    ], output='3'),
    quiz(
        ('Lower bound finds?', ['First index with a[i] >= t', 'Any index of t'], 0, ''),
        ('How to count t in a sorted array?', ['upper - lower', 'len(a)'], 0, ''),
    ),
    typealong('First and last', '''
        ```
        [3, 4]
        [-1, -1]
        ```
    ''', ['int.boundaries'], [
        walk('A `bound(a, t, strict)` helper for lower and upper bound', '', '', 'def bound(a, t, strict):\n    lo, hi = 0, len(a)\n    while lo < hi:\n        mid = (lo + hi) // 2\n        if a[mid] < t or (strict and a[mid] == t):\n            lo = mid + 1\n        else:\n            hi = mid\n    return lo', '', [pattern('bound', r'def\s+bound', 'Define bound.')]),
        walk('First and last index of t, or [-1, -1]', '', '', 'def search_range(a, t):\n    l = bound(a, t, False)\n    if l == len(a) or a[l] != t:\n        return [-1, -1]\n    return [l, bound(a, t, True) - 1]\n\nprint(search_range([5, 7, 7, 8, 8, 10], 8))\nprint(search_range([5, 7, 7, 8, 8, 10], 6))', '', [out('range', '[3, 4]\n[-1, -1]')]),
    ]),
    assignment('Insert position', '''
        Use `bisect.bisect_left` to print where 5 should be inserted in `[1, 3, 5, 6]` and where 2 should go: `2` then `1`.
    ''', ['Prints `2` then `1`'],
        'import bisect\na = [1, 3, 5, 6]\nprint(bisect.bisect_left(a, 5))\nprint(bisect.bisect_left(a, 2))', ['int.boundaries'],
        [out('Prints `2` then `1`', '2\n1')], ['bisect_left.']),
], [('Why use lower/upper bound instead of plain search?', 'They handle duplicates and give first/last positions.')])

lesson(3, 'Searching the answer', 15, ['int.answerspace'], [
    teach('When the answer is monotonic', '''
        Many problems ask for the **minimum** value that makes something possible ("smallest truck capacity to ship in D days"). If "possible(x)" is false…false then true…true as x grows, binary search **x** directly. Each check costs O(n), total O(n log range).
    '''),
    sread('Ship within D days', [
        line('def days_needed(weights, cap):', ''),
        line('    days, load = 1, 0', ''),
        line('    for w in weights:', ''),
        line('        if load + w > cap: days += 1; load = 0', ''),
        line('        load += w', ''),
        line('    return days', ''),
        line('print(days_needed([1, 2, 3, 4, 5], 5), days_needed([1, 2, 3, 4, 5], 9))', '', ('Days at capacity 9?', ['2', '3'], 0, '')),
    ], output='4 2'),
    teach('Bounds of the answer', '''
        The answer is at least `max(weights)` (each item must fit) and at most `sum(weights)` (one day). Search that range.
    '''),
    sread('Search the capacity', [
        line('w, D = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5', ''),
        line('def days(cap):', ''),
        line('    d, load = 1, 0', ''),
        line('    for x in w:', ''),
        line('        if load + x > cap: d += 1; load = 0', ''),
        line('        load += x', ''),
        line('    return d', ''),
        line('lo, hi = max(w), sum(w)', ''),
        line('while lo < hi:', ''),
        line('    mid = (lo + hi) // 2', ''),
        line('    if days(mid) <= D: hi = mid', ''),
        line('    else: lo = mid + 1', ''),
        line('print(lo)', '', ('Minimum capacity?', ['15', '10'], 0, '')),
    ], output='15'),
    quiz(
        ('When can you binary search the answer?', ['When feasibility is monotonic in x', 'Only on sorted arrays'], 0, ''),
        ('Total cost with an O(n) check?', ['O(n log range)', 'O(n²)'], 0, ''),
    ),
    typealong('Eating speed', '''
        ```
        minimum speed: 4
        ```
    ''', ['int.answerspace', 'int.boundaries'], [
        walk('Hours needed at speed k (ceil division)', '', '', 'piles, H = [3, 6, 7, 11], 8\n\ndef hours(k):\n    return sum((p + k - 1) // k for p in piles)', '`(p + k - 1) // k` rounds up.', [pattern('hours', r'def\s+hours', 'Define hours.')]),
        walk('Binary search the smallest k that finishes in H hours', '', '', 'lo, hi = 1, max(piles)\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    if hours(mid) <= H:\n        hi = mid\n    else:\n        lo = mid + 1\nprint("minimum speed:", lo)', '', [out('koko', 'minimum speed: 4')]),
    ]),
    assignment('Smallest divisor', '''
        Find the smallest divisor d such that `sum(ceil(x / d) for x in [1, 2, 5, 9]) <= 6`. Print `5`.
    ''', ['Prints `5`'],
        'nums, limit = [1, 2, 5, 9], 6\nlo, hi = 1, max(nums)\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    if sum((x + mid - 1) // mid for x in nums) <= limit:\n        hi = mid\n    else:\n        lo = mid + 1\nprint(lo)', ['int.answerspace'],
        [out('Prints `5`', '5')], ['Same template as the walkthrough.']),
], [('What is binary search on the answer?', 'Searching the smallest x where a monotonic feasibility check passes.')])
