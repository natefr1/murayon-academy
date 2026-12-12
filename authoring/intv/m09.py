# Interview Module 9: monotonic structures.
MOD[0] = 'int-m09'

CONCEPTS.update({
    'int.stack': 'stacks for matching and undo',
    'int.monostack': 'monotonic stacks: next greater element',
    'int.monoqueue': 'monotonic deques: sliding window maximum',
})

lesson(1, 'Stacks', 12, ['int.stack'], [
    teach('Last in, first out', '''
        A Python list is a stack: `append` pushes, `pop` removes the last item, both O(1). Stacks solve **nesting** problems: matching brackets, undo, evaluating expressions, simplifying paths.
    '''),
    sread('Simplify a path', [
        line('parts = "/home/../usr/./bin//".split("/")', ''),
        line('stack = []', ''),
        line('for p in parts:', ''),
        line('    if p == "..":', ''),
        line('        if stack: stack.pop()', ''),
        line('    elif p and p != ".": stack.append(p)', ''),
        line('print("/" + "/".join(stack))', '', ('What prints?', ['`/usr/bin`', '`/home/usr/bin`'], 0, '')),
    ], output='/usr/bin'),
    teach('Reverse Polish notation', '''
        `["2", "1", "+", "3", "*"]` means (2 + 1) × 3. Push numbers; on an operator pop two, apply, push the result.
    '''),
    sread('Evaluate RPN', [
        line('stack = []', ''),
        line('for t in ["2", "1", "+", "3", "*"]:', ''),
        line('    if t in "+*": b, a = stack.pop(), stack.pop(); stack.append(a + b if t == "+" else a * b)', ''),
        line('    else: stack.append(int(t))', ''),
        line('print(stack[0])', '', ('Result?', ['9', '7'], 0, '')),
    ], output='9'),
    quiz(
        ('Which end of a list is the stack top?', ['The end', 'The start'], 0, ''),
        ('Stacks suit which problems?', ['Nested structures', 'Shortest paths'], 0, ''),
    ),
    typealong('Undo history', '''
        ```
        text: Mazda RX-7
        undo -> Mazda
        ```
    ''', ['int.stack'], [
        walk('Type words, pushing each state', '', '', 'history = []\ntext = ""\nfor word in ["Mazda", " RX-7"]:\n    history.append(text)\n    text += word\nprint("text:", text)', '', [out('type', 'text: Mazda RX-7')]),
        walk('Undo by popping the previous state', '', '', 'text = history.pop()\nprint("undo ->", text)', '', [out('undo', 'text: Mazda RX-7\nundo -> Mazda')]),
    ]),
    assignment('Remove adjacent duplicates', '''
        Use a stack to repeatedly remove adjacent equal letters from `"abbaca"` and print the result: `ca`.
    ''', ['Prints `ca`'],
        'stack = []\nfor ch in "abbaca":\n    if stack and stack[-1] == ch:\n        stack.pop()\n    else:\n        stack.append(ch)\nprint("".join(stack))', ['int.stack'],
        [out('Prints `ca`', 'ca')], ['Pop when the top matches.']),
], [('What makes a stack the right tool?', 'Problems with nesting or "most recent first" order.')])

lesson(2, 'Monotonic stack', 15, ['int.monostack'], [
    teach('Next greater element', '''
        "For each day, how many days until a warmer temperature?" Brute force is O(n²). Keep a stack of indices whose answer is still unknown, with temperatures **decreasing** from bottom to top. Each new day pops every colder day (it's their answer), then pushes itself. Every index is pushed and popped once: O(n).
    '''),
    sread('Daily temperatures', [
        line('temps = [73, 74, 75, 71, 69, 72, 76, 73]', ''),
        line('ans, stack = [0] * len(temps), []', ''),
        line('for i, t in enumerate(temps):', ''),
        line('    while stack and temps[stack[-1]] < t:', ''),
        line('        j = stack.pop(); ans[j] = i - j', ''),
        line('    stack.append(i)', ''),
        line('print(ans)', '', ('Days after 71 until warmer?', ['2', '1'], 0, '71 → 72 two days later.')),
    ], output='[1, 1, 4, 2, 1, 1, 0, 0]'),
    teach('What the stack holds', '''
        Store **indices**, not values, so you can compute distances and look values up. Decide whether the stack is increasing or decreasing from what you're searching for (next greater → decreasing stack).
    '''),
    sread('Next greater value', [
        line('nums = [2, 1, 3]', ''),
        line('res, st = [-1] * 3, []', ''),
        line('for i, x in enumerate(nums):', ''),
        line('    while st and nums[st[-1]] < x: res[st.pop()] = x', ''),
        line('    st.append(i)', ''),
        line('print(res)', '', ('Next greater for 2?', ['3', '-1'], 0, '')),
    ], output='[3, 3, -1]'),
    quiz(
        ('Why is the monotonic stack O(n)?', ['Each index is pushed and popped once', 'It uses binary search'], 0, ''),
        ('Store values or indices?', ['Indices', 'Values'], 0, ''),
    ),
    typealong('Stock span', '''
        ```
        [1, 1, 1, 2, 1, 4, 6]
        ```
    ''', ['int.monostack'], [
        walk('Prices and an empty stack of (price, span)', '', '', 'prices = [100, 80, 60, 70, 60, 75, 85]\nstack = []\nspans = []', 'Span = consecutive days up to today with price <= today.', [pattern('init', r'stack\s*=\s*\[\]', 'Start the stack.')]),
        walk('Pop smaller-or-equal prices, absorbing their spans', '', '', 'for p in prices:\n    span = 1\n    while stack and stack[-1][0] <= p:\n        span += stack.pop()[1]\n    stack.append((p, span))\n    spans.append(span)\nprint(spans)', '', [out('span', '[1, 1, 1, 2, 1, 4, 6]')]),
    ]),
    assignment('Next smaller to the right', '''
        For `[4, 8, 5, 2, 25]`, print the next smaller element to the right of each (or -1): `[2, 5, 2, -1, -1]`.
    ''', ['Prints `[2, 5, 2, -1, -1]`'],
        'nums = [4, 8, 5, 2, 25]\nres, st = [-1] * len(nums), []\nfor i, x in enumerate(nums):\n    while st and nums[st[-1]] > x:\n        res[st.pop()] = x\n    st.append(i)\nprint(res)', ['int.monostack'],
        [out('Prints `[2, 5, 2, -1, -1]`', '[2, 5, 2, -1, -1]')], ['Increasing stack; pop bigger values.']),
], [('What problem does a monotonic stack solve?', 'Next greater/smaller element for every item in O(n).')])

lesson(3, 'Monotonic deque', 15, ['int.monoqueue'], [
    teach('Sliding window maximum', '''
        The max of every window of size k: keep a deque of indices with **decreasing** values. For each new item:

        1. pop from the back while the back's value ≤ new value (they can never be the max again)
        2. push the new index
        3. pop from the front if it has left the window
        4. the front is the current max

        O(n) total.
    '''),
    sread('Window max', [
        line('from collections import deque', ''),
        line('nums, k = [1, 3, -1, -3, 5, 3, 6, 7], 3', ''),
        line('dq, out = deque(), []', ''),
        line('for i, x in enumerate(nums):', ''),
        line('    while dq and nums[dq[-1]] <= x: dq.pop()', ''),
        line('    dq.append(i)', ''),
        line('    if dq[0] <= i - k: dq.popleft()', ''),
        line('    if i >= k - 1: out.append(nums[dq[0]])', ''),
        line('print(out)', '', ('Max of the first window?', ['3', '1'], 0, '')),
    ], output='[3, 3, 5, 5, 6, 7]'),
    teach('Why it works', '''
        A smaller value that arrived **before** a bigger one can never be a window maximum again, so throwing it away loses nothing.
    '''),
    sread('Deque state', [
        line('from collections import deque', ''),
        line('dq = deque([5, 3, 1])', 'Values decreasing front to back.'),
        line('while dq and dq[-1] <= 4: dq.pop()', 'A 4 arrives.'),
        line('dq.append(4); print(list(dq))', '', ('What remains?', ['`[5, 4]`', '`[5, 3, 1, 4]`'], 0, '')),
    ], output='[5, 4]'),
    quiz(
        ('Order of values in the deque?', ['Decreasing from front to back', 'Increasing'], 0, ''),
        ('Where is the window max?', ['At the front', 'At the back'], 0, ''),
    ),
    typealong('Peak boost per window', '''
        ```
        [14, 14, 16, 16]
        ```
    ''', ['int.monoqueue'], [
        walk('Boost readings and window size', '', '', 'from collections import deque\nboost = [10, 14, 12, 9, 16, 11]\nk = 3\ndq, peaks = deque(), []', '', [pattern('init', r'dq,\s*peaks\s*=\s*deque\(\)', 'Set up the deque.')]),
        walk('Slide and record the max of each window', '', '', 'for i, x in enumerate(boost):\n    while dq and boost[dq[-1]] <= x:\n        dq.pop()\n    dq.append(i)\n    if dq[0] <= i - k:\n        dq.popleft()\n    if i >= k - 1:\n        peaks.append(boost[dq[0]])\nprint(peaks)', '', [out('peaks', '[14, 14, 16, 16]')]),
    ]),
    assignment('Window minimum', '''
        Adapt the deque to find the **minimum** of every window of size 2 in `[4, 2, 12, 3]`: `[2, 2, 3]`.
    ''', ['Prints `[2, 2, 3]`'],
        'from collections import deque\nnums, k = [4, 2, 12, 3], 2\ndq, out = deque(), []\nfor i, x in enumerate(nums):\n    while dq and nums[dq[-1]] >= x:\n        dq.pop()\n    dq.append(i)\n    if dq[0] <= i - k:\n        dq.popleft()\n    if i >= k - 1:\n        out.append(nums[dq[0]])\nprint(out)', ['int.monoqueue'],
        [out('Prints `[2, 2, 3]`', '[2, 2, 3]')], ['Flip the comparison.']),
], [('How do you get every sliding-window max in O(n)?', 'A deque of indices with decreasing values.')])
