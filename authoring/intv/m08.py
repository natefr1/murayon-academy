# Interview Module 8: heaps.
MOD[0] = 'int-m08'

CONCEPTS.update({
    'int.heapq': 'heapq basics',
    'int.topk': 'top-k with a bounded heap',
    'int.mergek': 'merging sorted streams with a heap',
})

lesson(1, 'heapq', 12, ['int.heapq'], [
    teach('Always know the smallest', '''
        A **heap** keeps its smallest item at index 0. Push and pop are O(log n); peeking at the minimum is O(1).

        ```python
        import heapq
        h = []
        heapq.heappush(h, 5)
        smallest = heapq.heappop(h)
        ```

        Python's heap is a **min**-heap; for a max-heap push negated values. Tuples compare element by element: `(priority, item)`.
    '''),
    sread('Pop in order', [
        line('import heapq', ''),
        line('h = [7, 2, 9, 4]', ''),
        line('heapq.heapify(h)', 'O(n) to turn a list into a heap.'),
        line('print([heapq.heappop(h) for _ in range(4)])', '', ('What prints?', ['`[2, 4, 7, 9]`', '`[7, 2, 9, 4]`'], 0, '')),
    ], output='[2, 4, 7, 9]'),
    teach('Priorities', '''
        Push `(priority, name)` tuples to process tasks in priority order. Negate for "largest first".
    '''),
    sread('Max-heap by negation', [
        line('import heapq', ''),
        line('h = []', ''),
        line('for hp, car in [(255, "RX-7"), (205, "S13"), (320, "Supra")]: heapq.heappush(h, (-hp, car))', ''),
        line('print(heapq.heappop(h)[1])', '', ('Most powerful?', ['Supra', 'S13'], 0, '')),
    ], output='Supra'),
    quiz(
        ('Where is the smallest item in a Python heap?', ['Index 0', 'The end'], 0, ''),
        ('Cost of heappush?', ['O(log n)', 'O(n)'], 0, ''),
    ),
    typealong('Pit queue', '''
        ```
        Ava (priority 1)
        Leo (priority 2)
        Sam (priority 3)
        ```
    ''', ['int.heapq'], [
        walk('Push drivers with priorities', '', '', 'import heapq\nqueue = []\nfor prio, name in [(3, "Sam"), (1, "Ava"), (2, "Leo")]:\n    heapq.heappush(queue, (prio, name))', '', [pattern('push', r'heapq\.heappush', 'Push onto the heap.')]),
        walk('Serve them in priority order', '', '', 'while queue:\n    prio, name = heapq.heappop(queue)\n    print(f"{name} (priority {prio})")', '', [out('serve', 'Ava (priority 1)\nLeo (priority 2)\nSam (priority 3)')]),
    ]),
    assignment('Last stone', '''
        Repeatedly smash the two heaviest stones (remove both; if different, push back the difference) in `[2, 7, 4, 1, 8, 1]` using a negated heap. Print the last weight (or 0): `1`.
    ''', ['Prints `1`'],
        'import heapq\nh = [-x for x in [2, 7, 4, 1, 8, 1]]\nheapq.heapify(h)\nwhile len(h) > 1:\n    a = -heapq.heappop(h)\n    b = -heapq.heappop(h)\n    if a != b:\n        heapq.heappush(h, -(a - b))\nprint(-h[0] if h else 0)', ['int.heapq'],
        [out('Prints `1`', '1')], ['Negate for a max-heap.']),
], [('How do you get a max-heap with heapq?', 'Push negated values.')])

lesson(2, 'Top k', 15, ['int.topk'], [
    teach('Keep only k', '''
        "The k largest of n items": sorting is O(n log n). A **min-heap of size k** is O(n log k): push each item, and if the heap grows past k, pop the smallest. What remains is the top k.

        `heapq.nlargest(k, items)` does this for you.
    '''),
    sread('Bounded heap', [
        line('import heapq', ''),
        line('nums, k = [3, 1, 5, 12, 2, 11], 3', ''),
        line('h = []', ''),
        line('for x in nums:', ''),
        line('    heapq.heappush(h, x)', ''),
        line('    if len(h) > k: heapq.heappop(h)', 'Drop the smallest.'),
        line('print(sorted(h, reverse=True), "kth largest:", h[0])', '', ('Third largest?', ['5', '11'], 0, '')),
    ], output='[12, 11, 5] kth largest: 5'),
    teach('nlargest with a key', '''
        `heapq.nlargest(2, cars, key=lambda c: c["hp"])` returns the two most powerful records.
    '''),
    sread('nsmallest', [
        line('import heapq', ''),
        line('laps = {"Ava": 59.8, "Sam": 61.2, "Leo": 60.1, "Mia": 62.0}', ''),
        line('print(heapq.nsmallest(2, laps, key=laps.get))', '', ('Fastest two?', ["`['Ava', 'Leo']`", "`['Mia', 'Sam']`"], 0, '')),
    ], output="['Ava', 'Leo']"),
    quiz(
        ('Complexity of top-k with a size-k heap?', ['O(n log k)', 'O(n²)'], 0, ''),
        ('Which heap do you keep for the k largest?', ['A min-heap', 'A max-heap'], 0, ''),
    ),
    typealong('K closest points', '''
        ```
        [(1, 1), (-1, 2)]
        ```
    ''', ['int.topk', 'int.heapq'], [
        walk('Points and their squared distance', '', '', 'import heapq\npoints = [(3, 3), (1, 1), (-1, 2), (5, -1)]\ndef d2(p):\n    return p[0] ** 2 + p[1] ** 2', '', [pattern('d2', r'def\s+d2', 'Define d2.')]),
        walk('Take the 2 closest with nsmallest', '', '', 'print(heapq.nsmallest(2, points, key=d2))', '', [out('closest', '[(1, 1), (-1, 2)]')]),
    ]),
    assignment('Kth largest', '''
        Using a bounded min-heap of size 2, print the 2nd largest of `[3, 2, 1, 5, 6, 4]`: `5`.
    ''', ['Prints `5`'],
        'import heapq\nh = []\nfor x in [3, 2, 1, 5, 6, 4]:\n    heapq.heappush(h, x)\n    if len(h) > 2:\n        heapq.heappop(h)\nprint(h[0])', ['int.topk'],
        [out('Prints `5`', '5')], ['The heap top is the kth largest.']),
], [('How do you find the k largest in O(n log k)?', 'Keep a min-heap of size k.')])

lesson(3, 'Merging sorted streams', 15, ['int.mergek'], [
    teach('k-way merge', '''
        Merge k sorted lists: push the first item of each list as `(value, list_index, item_index)`. Pop the smallest, output it, and push the next item from the same list. O(N log k) for N total items.

        `heapq.merge(*lists)` does it lazily.
    '''),
    sread('heapq.merge', [
        line('import heapq', ''),
        line('print(list(heapq.merge([1, 4, 7], [2, 5, 8], [3, 6, 9])))', '', ('Is the output fully sorted?', ['Yes', 'No'], 0, '')),
    ], output='[1, 2, 3, 4, 5, 6, 7, 8, 9]'),
    teach('Scheduling', '''
        The same pattern handles "next event time" problems: meeting rooms, task schedulers, simulations.
    '''),
    sread('Meeting rooms', [
        line('import heapq', ''),
        line('meetings = sorted([(0, 30), (5, 10), (15, 20)])', ''),
        line('ends = []', 'End times of rooms in use.'),
        line('for s, e in meetings:', ''),
        line('    if ends and ends[0] <= s: heapq.heappop(ends)', 'Reuse a room that has freed up.'),
        line('    heapq.heappush(ends, e)', ''),
        line('print(len(ends))', '', ('Rooms needed?', ['2', '3'], 0, '')),
    ], output='2'),
    quiz(
        ('What goes in the heap for a k-way merge?', ['The current head of each list', 'All items'], 0, ''),
        ('Complexity of merging k lists with N items?', ['O(N log k)', 'O(N k)'], 0, ''),
    ),
    typealong('Merge by hand', '''
        ```
        [1, 1, 2, 3, 4, 4, 5, 6]
        ```
    ''', ['int.mergek', 'int.heapq'], [
        walk('Push the first item of each list', '', '', 'import heapq\nlists = [[1, 4, 5], [1, 3, 4], [2, 6]]\nh = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]\nheapq.heapify(h)', '', [pattern('init', r'heapq\.heapify\(h\)', 'Heapify the heads.')]),
        walk('Pop the smallest and push its successor', '', '', 'out = []\nwhile h:\n    val, i, j = heapq.heappop(h)\n    out.append(val)\n    if j + 1 < len(lists[i]):\n        heapq.heappush(h, (lists[i][j + 1], i, j + 1))\nprint(out)', '', [out('merge', '[1, 1, 2, 3, 4, 4, 5, 6]')]),
    ]),
    assignment('Earliest finish', '''
        Three machines become free at times `[5, 2, 8]`. Using a heap, assign 2 jobs of length 3 each to whichever machine is free first (pop, add 3, push). Print the sorted free times: `[5, 8, 8]`.
    ''', ['Prints `[5, 8, 8]`'],
        'import heapq\nfree = [5, 2, 8]\nheapq.heapify(free)\nfor _ in range(2):\n    t = heapq.heappop(free)\n    heapq.heappush(free, t + 3)\nprint(sorted(free))', ['int.mergek'],
        [out('Prints `[5, 8, 8]`', '[5, 8, 8]')], ['2 → 5, then 5 → 8.']),
], [('How do you merge k sorted lists efficiently?', 'A heap of the current heads: O(N log k).')])
