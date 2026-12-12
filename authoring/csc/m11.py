# CS Module 11: recursion and divide and conquer.
MOD[0] = 'cs-m11'

CONCEPTS.update({
    'cs.recursion': 'base cases and recursive cases',
    'cs.callstack': 'the call stack and recursion depth',
    'cs.dandc': 'divide and conquer and recurrences',
})

lesson(1, 'Thinking recursively', 12, ['cs.recursion'], [
    teach('Solve a smaller version', '''
        A recursive function solves a problem by calling itself on a **smaller** input until it reaches a **base case** it can answer directly.

        Checklist: (1) base case, (2) progress toward it, (3) trust the recursive call to solve the smaller problem.
    '''),
    pread('Sum of digits', [
        line('def digit_sum(n):', ''),
        line('    if n < 10: return n', 'Base case.'),
        line('    return n % 10 + digit_sum(n // 10)', 'Smaller problem.'),
        line('print(digit_sum(7500), digit_sum(13))', ''),
    ]),
    teach('Recursion on structures', '''
        Lists, trees and nested data are naturally recursive: a list is a first element plus a smaller list.
    '''),
    pread('Flatten', [
        line('def flatten(x):', ''),
        line('    if not isinstance(x, list): return [x]', ''),
        line('    return [y for item in x for y in flatten(item)]', ''),
        line('print(flatten([1, [2, [3, 4]], [[5]]]))', ''),
    ]),
    quiz(
        ('What stops recursion?', ['A base case', 'A loop'], 0, ''),
        ('Each call must…', ['Move toward the base case', 'Use more memory'], 0, ''),
    ),
    typealong('Power function', '''
        ```
        ```
    ''', ['cs.recursion'], pwalks('', [
        ('Naive power: x^n = x * x^(n-1)', '', 'def power(x, n):\n    if n == 0:\n        return 1\n    return x * power(x, n - 1)\n\nprint(power(2, 10))', ''),
        ('Fast power: square half the exponent', 'Halving n gives O(log n) calls.', 'def fast_power(x, n):\n    if n == 0:\n        return 1\n    half = fast_power(x, n // 2)\n    return half * half * (x if n % 2 else 1)\n\nprint(fast_power(3, 13))', ''),
    ])),
    passign('Palindrome', '''
        Write recursive `is_pal(s)`: true if `s` has length ≤ 1, else compare the ends and recurse on the middle. Print results for `"racecar"` and `"rx7"`.
    ''', 'Prints True then False', 'def is_pal(s):\n    if len(s) <= 1:\n        return True\n    return s[0] == s[-1] and is_pal(s[1:-1])\n\nprint(is_pal("racecar"))\nprint(is_pal("rx7"))', ['cs.recursion'], ['Base case: length ≤ 1.']),
], [('Three parts of a recursive solution?', 'Base case, progress toward it, and trusting the recursive call.')])

lesson(2, 'The call stack', 12, ['cs.callstack'], [
    teach('Frames all the way down', '''
        Every call pushes a **stack frame** (arguments, locals, return address). Deep recursion can overflow the stack: Python stops at about 1000 frames (`RecursionError`).

        Fixes: rewrite as a loop, use an explicit stack, or (in languages that support it) tail calls.
    '''),
    pread('Watching depth', [
        line('import sys', ''),
        line('def depth(n): return 0 if n == 0 else 1 + depth(n - 1)', ''),
        line('print(depth(900))', ''),
        line('try: depth(100000)', ''),
        line('except RecursionError: print("RecursionError")', '', ('What happens at 100,000 frames?', ['RecursionError', 'It works'], 0, '')),
    ]),
    teach('Explicit stacks', '''
        Any recursion can become a loop with your own stack, removing the depth limit.
    '''),
    pread('Iterative sum of nested lists', [
        line('def total(x):', ''),
        line('    stack, s = [x], 0', ''),
        line('    while stack:', ''),
        line('        item = stack.pop()', ''),
        line('        if isinstance(item, list): stack.extend(item)', ''),
        line('        else: s += item', ''),
        line('    return s', ''),
        line('print(total([1, [2, [3, [4]]]]))', ''),
    ]),
    quiz(
        ('What does each call push?', ['A stack frame', 'A heap object'], 0, ''),
        ('How to avoid deep recursion limits?', ['Use a loop with an explicit stack', 'Add more base cases'], 0, ''),
    ),
    typealong('Trace the stack', '''
        ```
        ```
    ''', ['cs.callstack', 'cs.recursion'], pwalks('', [
        ('Factorial that prints entering and leaving', '', 'def fact(n, depth=0):\n    print("  " * depth + f"fact({n})")\n    if n <= 1:\n        return 1\n    r = n * fact(n - 1, depth + 1)\n    print("  " * depth + f"-> {r}")\n    return r', ''),
        ('Call it', '', 'fact(3)', ''),
    ])),
    passign('Loop version', '''
        Rewrite `count_down(n)` (which printed n..1 recursively) as a while loop and run it for 3.
    ''', 'Prints 3, 2, 1', 'def count_down(n):\n    while n > 0:\n        print(n)\n        n -= 1\n\ncount_down(3)', ['cs.callstack'], ['No recursion needed.']),
], [('What causes a stack overflow?', 'Too many nested calls, each holding a frame.')])

lesson(3, 'Divide and conquer', 15, ['cs.dandc'], [
    teach('Split, solve, combine', '''
        Divide and conquer: split the problem into parts, solve each recursively, combine. Cost is described by a **recurrence**:

        - merge sort: T(n) = 2T(n/2) + O(n) → O(n log n)
        - binary search: T(n) = T(n/2) + O(1) → O(log n)

        The **Master Theorem** solves most recurrences of the form T(n) = aT(n/b) + f(n).
    '''),
    pread('Max by divide and conquer', [
        line('def dmax(a, lo, hi):', ''),
        line('    if lo == hi: return a[lo]', ''),
        line('    mid = (lo + hi) // 2', ''),
        line('    return max(dmax(a, lo, mid), dmax(a, mid + 1, hi))', ''),
        line('xs = [3, 9, 2, 7, 5]', ''),
        line('print(dmax(xs, 0, len(xs) - 1))', ''),
    ]),
    teach('Counting calls', '''
        Unrolling a recurrence by counting calls shows its growth.
    '''),
    pread('Levels of merge sort', [
        line('import math', ''),
        line('for n in (8, 1024): print(n, "items:", int(math.log2(n)), "levels of", n, "work")', '', ('Total work for 1024?', ['About 1024 × 10', '1024²'], 0, '')),
    ]),
    quiz(
        ('Recurrence for binary search?', ['T(n) = T(n/2) + O(1)', 'T(n) = 2T(n/2) + O(n)'], 0, ''),
        ('Solution of T(n) = 2T(n/2) + O(n)?', ['O(n log n)', 'O(n)'], 0, ''),
    ),
    typealong('Maximum subarray (divide and conquer)', '''
        ```
        ```
    ''', ['cs.dandc', 'cs.recursion'], pwalks('', [
        ('Best sum crossing the middle', '', 'def cross(a, lo, mid, hi):\n    left = s = float("-inf")\n    total = 0\n    for i in range(mid, lo - 1, -1):\n        total += a[i]\n        left = max(left, total)\n    right, total = float("-inf"), 0\n    for i in range(mid + 1, hi + 1):\n        total += a[i]\n        right = max(right, total)\n    return left + right\n\nprint(cross([-2, 1, -3, 4, -1, 2, 1, -5, 4], 0, 4, 8))', ''),
        ('Recurse on halves and combine', '', 'def best(a, lo, hi):\n    if lo == hi:\n        return a[lo]\n    mid = (lo + hi) // 2\n    return max(best(a, lo, mid), best(a, mid + 1, hi), cross(a, lo, mid, hi))\n\nxs = [-2, 1, -3, 4, -1, 2, 1, -5, 4]\nprint(best(xs, 0, len(xs) - 1))', ''),
    ])),
    passign('Count by halves', '''
        Recursively count how many times 7 appears in `[7, 1, 7, 3, 7, 7]` by splitting the list in half each call.
    ''', 'Prints 4', 'def count7(a):\n    if not a:\n        return 0\n    if len(a) == 1:\n        return 1 if a[0] == 7 else 0\n    mid = len(a) // 2\n    return count7(a[:mid]) + count7(a[mid:])\n\nprint(count7([7, 1, 7, 3, 7, 7]))', ['cs.dandc'], ['Combine by adding.']),
], [('Divide and conquer steps?', 'Divide, conquer recursively, combine.')])
