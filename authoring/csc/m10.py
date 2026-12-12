# CS Module 10: sorting and searching.
MOD[0] = 'cs-m10'

CONCEPTS.update({
    'cs.simplesort': 'insertion sort and stability',
    'cs.nlogn': 'merge sort and quicksort',
    'cs.linear-sorts': 'counting sort and the comparison lower bound',
})

lesson(1, 'Insertion sort and stability', 12, ['cs.simplesort'], [
    teach('Sorting like cards in hand', '''
        **Insertion sort** grows a sorted prefix: take the next item and slide it left into place. O(n²) worst case, but O(n) on nearly sorted data, in place and **stable**.

        **Stable** sorts keep equal items in their original order, important when sorting by one key after another.
    '''),
    pread('Insertion sort', [
        line('def insertion_sort(a):', ''),
        line('    for i in range(1, len(a)):', ''),
        line('        x, j = a[i], i - 1', ''),
        line('        while j >= 0 and a[j] > x: a[j + 1] = a[j]; j -= 1', ''),
        line('        a[j + 1] = x', ''),
        line('    return a', ''),
        line('print(insertion_sort([5, 2, 4, 6, 1, 3]))', ''),
    ]),
    teach('Stability in practice', '''
        Python's `sorted` is stable: sort by a secondary key first, then by the primary key.
    '''),
    pread('Sort by make, then by hp within make', [
        line('cars = [("S13", "Nissan", 205), ("FD", "Mazda", 255), ("FC", "Mazda", 200), ("Supra", "Toyota", 320)]', ''),
        line('by_hp = sorted(cars, key=lambda c: c[2])', ''),
        line('by_make = sorted(by_hp, key=lambda c: c[1])', 'Stable: hp order survives within each make.'),
        line('print([c[0] for c in by_make])', '', ('Mazda order?', ['FC then FD', 'FD then FC'], 0, '')),
    ]),
    quiz(
        ('Insertion sort on nearly sorted data?', ['About O(n)', 'Always O(n²)'], 0, ''),
        ('What does stable mean?', ['Equal items keep their order', 'It never crashes'], 0, ''),
    ),
    typealong('Counting shifts', '''
        ```
        ```
    ''', ['cs.simplesort'], pwalks('', [
        ('Insertion sort that counts element moves', '', 'def shifts(a):\n    a, moves = list(a), 0\n    for i in range(1, len(a)):\n        x, j = a[i], i - 1\n        while j >= 0 and a[j] > x:\n            a[j + 1] = a[j]\n            j -= 1\n            moves += 1\n        a[j + 1] = x\n    return moves\n\nprint("sorted input:", shifts([1, 2, 3, 4, 5]))', ''),
        ('Compare with reversed input', '', 'print("reversed input:", shifts([5, 4, 3, 2, 1]))', ''),
    ])),
    passign('Sort descending', '''
        Implement insertion sort that sorts in **descending** order and print it for `[3, 1, 4, 1, 5]`.
    ''', 'Prints [5, 4, 3, 1, 1]', 'a = [3, 1, 4, 1, 5]\nfor i in range(1, len(a)):\n    x, j = a[i], i - 1\n    while j >= 0 and a[j] < x:\n        a[j + 1] = a[j]\n        j -= 1\n    a[j + 1] = x\nprint(a)', ['cs.simplesort'], ['Flip the comparison.']),
], [('When is insertion sort a good choice?', 'Small or nearly sorted inputs.')])

lesson(2, 'Merge sort and quicksort', 15, ['cs.nlogn'], [
    teach('Divide and conquer sorts', '''
        - **Merge sort**: split in half, sort each half, merge. Always O(n log n), stable, needs O(n) extra space.
        - **Quicksort**: pick a pivot, partition into smaller/larger, recurse. O(n log n) on average, O(n²) worst case (bad pivots), in place, very fast in practice.

        Python's built-in sort is **Timsort**: merge sort + insertion sort, tuned for real data.
    '''),
    pread('Merge sort', [
        line('def merge_sort(a):', ''),
        line('    if len(a) <= 1: return a', ''),
        line('    mid = len(a) // 2', ''),
        line('    l, r = merge_sort(a[:mid]), merge_sort(a[mid:])', ''),
        line('    out, i, j = [], 0, 0', ''),
        line('    while i < len(l) and j < len(r):', ''),
        line('        if l[i] <= r[j]: out.append(l[i]); i += 1', '`<=` keeps it stable.'),
        line('        else: out.append(r[j]); j += 1', ''),
        line('    return out + l[i:] + r[j:]', ''),
        line('print(merge_sort([38, 27, 43, 3, 9, 82, 10]))', ''),
    ]),
    teach('Quicksort partitioning', '''
        Choosing a random or median-of-three pivot makes the O(n²) case very unlikely.
    '''),
    pread('Quicksort', [
        line('def quicksort(a):', ''),
        line('    if len(a) <= 1: return a', ''),
        line('    p = a[len(a) // 2]', 'Middle element as pivot.'),
        line('    return quicksort([x for x in a if x < p]) + [x for x in a if x == p] + quicksort([x for x in a if x > p])', ''),
        line('print(quicksort([3, 6, 1, 8, 2, 9, 2]))', ''),
    ]),
    quiz(
        ('Worst case of merge sort?', ['O(n log n)', 'O(n²)'], 0, ''),
        ('Quicksort\'s worst case comes from?', ['Bad pivots', 'Duplicates only'], 0, ''),
    ),
    typealong('Merge two sorted lists', '''
        ```
        ```
    ''', ['cs.nlogn'], pwalks('', [
        ('The merge step', '', 'def merge(l, r):\n    out, i, j = [], 0, 0\n    while i < len(l) and j < len(r):\n        if l[i] <= r[j]:\n            out.append(l[i])\n            i += 1\n        else:\n            out.append(r[j])\n            j += 1\n    return out + l[i:] + r[j:]\n\nprint(merge([1, 4, 9], [2, 3, 10]))', ''),
        ('Bottom-up merge sort using it', '', 'def merge_sort(a):\n    runs = [[x] for x in a]\n    while len(runs) > 1:\n        runs = [merge(runs[i], runs[i + 1]) if i + 1 < len(runs) else runs[i] for i in range(0, len(runs), 2)]\n    return runs[0] if runs else []\n\nprint(merge_sort([5, 1, 4, 2, 8, 0]))', ''),
    ])),
    passign('Count inversions', '''
        Count pairs i < j with a[i] > a[j] in `[2, 4, 1, 3, 5]` (brute force is fine) and print it.
    ''', 'Prints 3', 'a = [2, 4, 1, 3, 5]\nprint(sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j]))', ['cs.nlogn'], ['Check every pair.']),
], [('Merge sort vs quicksort?', 'Merge: guaranteed O(n log n), stable, extra space. Quick: in place, fast on average.')])

lesson(3, 'Beyond comparisons', 12, ['cs.linear-sorts'], [
    teach('The n log n wall', '''
        Any sort that only **compares** items needs Ω(n log n) comparisons in the worst case (a decision tree with n! leaves has height log₂ n!).

        Sorts that use the **values themselves** can beat it: **counting sort** for small integer ranges is O(n + k); **radix sort** sorts digit by digit.
    '''),
    pread('Counting sort', [
        line('def counting_sort(a, k):', ''),
        line('    counts = [0] * (k + 1)', ''),
        line('    for x in a: counts[x] += 1', ''),
        line('    return [v for v in range(k + 1) for _ in range(counts[v])]', ''),
        line('print(counting_sort([3, 0, 2, 3, 1, 0], 3))', '', ('Comparisons made?', ['None', 'n log n'], 0, '')),
    ]),
    teach('Binary search', '''
        On sorted data, binary search finds an item in O(log n). Sorting once then searching many times beats repeated linear scans.
    '''),
    pread('log₂ n!', [
        line('import math', ''),
        line('for n in (10, 100): print(n, math.ceil(math.log2(math.factorial(n))))', 'Minimum worst-case comparisons.', ('Roughly n log n?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('Lower bound for comparison sorting?', ['Ω(n log n)', 'Ω(n)'], 0, ''),
        ('When is counting sort good?', ['Small integer ranges', 'Floating point data'], 0, ''),
    ),
    typealong('Sort lap results by position', '''
        ```
        ```
    ''', ['cs.linear-sorts', 'cs.simplesort'], pwalks('', [
        ('Results with finishing positions 1..5', '', 'results = [("Sam", 3), ("Ava", 1), ("Leo", 5), ("Mia", 2), ("Zoe", 4)]\nprint(len(results), "drivers")', ''),
        ('Place each driver directly by position (no comparisons)', '', 'board = [None] * len(results)\nfor name, pos in results:\n    board[pos - 1] = name\nprint(board)', ''),
    ])),
    passign('Grades histogram', '''
        Counting-sort the scores `[2, 5, 3, 0, 2, 3, 0, 3]` (range 0-5) and print the sorted list.
    ''', 'Prints the sorted scores', 'a = [2, 5, 3, 0, 2, 3, 0, 3]\ncounts = [0] * 6\nfor x in a:\n    counts[x] += 1\nprint([v for v in range(6) for _ in range(counts[v])])', ['cs.linear-sorts'], ['Count, then expand.']),
], [('How can a sort beat O(n log n)?', 'By using the values (counting/radix sort) instead of comparisons.')])
