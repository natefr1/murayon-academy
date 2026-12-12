# CS Module 13: dynamic programming.
MOD[0] = 'cs-m13'

CONCEPTS.update({
    'cs.memo': 'overlapping subproblems and memoization',
    'cs.tabulation': 'tabulation and state design',
    'cs.knapsack': 'knapsack and reconstructing solutions',
})

lesson(1, 'Memoization', 15, ['cs.memo'], [
    teach('Remember answers', '''
        **Dynamic programming** applies when a problem has **optimal substructure** (an optimal answer is built from optimal sub-answers) and **overlapping subproblems** (the same sub-answers are needed again and again).

        **Memoization** = recursion + a cache: each subproblem is solved once.
    '''),
    pread('Exponential vs linear', [
        line('from functools import cache', ''),
        line('calls = 0', ''),
        line('def fib(n):', ''),
        line('    global calls; calls += 1', ''),
        line('    return n if n < 2 else fib(n - 1) + fib(n - 2)', ''),
        line('fib(25); slow = calls', ''),
        line('calls = 0', ''),
        line('@cache', ''),
        line('def mfib(n):', ''),
        line('    global calls; calls += 1', ''),
        line('    return n if n < 2 else mfib(n - 1) + mfib(n - 2)', ''),
        line('mfib(25); print(slow, calls)', '', ('Calls with memoization?', ['26', '242785'], 0, '')),
    ]),
    teach('Grid paths', '''
        Paths from the top-left to (r, c) moving right/down = paths to (r-1, c) + paths to (r, c-1).
    '''),
    pread('Memoised grid paths', [
        line('from functools import cache', ''),
        line('@cache', ''),
        line('def paths(r, c): return 1 if r == 0 or c == 0 else paths(r - 1, c) + paths(r, c - 1)', ''),
        line('print(paths(2, 2), paths(10, 10))', ''),
    ]),
    quiz(
        ('Two properties DP needs?', ['Optimal substructure and overlapping subproblems', 'Sorting and hashing'], 0, ''),
        ('Memoization is?', ['Recursion plus a cache', 'A loop'], 0, ''),
    ),
    typealong('Decode ways', '''
        ```
        ```
    ''', ['cs.memo'], pwalks('', [
        ('Count ways to decode digits (1-26 → A-Z)', '', 'from functools import cache\n\ndef decodings(s):\n    @cache\n    def ways(i):\n        if i == len(s):\n            return 1\n        if s[i] == "0":\n            return 0\n        total = ways(i + 1)\n        if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:\n            total += ways(i + 2)\n        return total\n    return ways(0)\n\nprint(decodings("12"))', '"12" is AB or L.'),
        ('Try longer inputs', '', 'print(decodings("226"), decodings("1111"))', ''),
    ])),
    passign('Stairs with 1, 2 or 3 steps', '''
        With `@cache`, count ways to climb 6 stairs taking 1, 2 or 3 steps at a time.
    ''', 'Prints 24', 'from functools import cache\n\n@cache\ndef ways(n):\n    if n < 0:\n        return 0\n    if n == 0:\n        return 1\n    return ways(n - 1) + ways(n - 2) + ways(n - 3)\n\nprint(ways(6))', ['cs.memo'], ['Three recursive terms.']),
], [('When does memoization help?', 'When the same subproblems are solved repeatedly.')])

lesson(2, 'Tabulation and state', 15, ['cs.tabulation'], [
    teach('Fill a table bottom-up', '''
        **Tabulation** fills a table from the smallest subproblems upward, with no recursion. The hard part is the **state**: what does `dp[i]` (or `dp[i][j]`) mean? Write it in one sentence, then the **transition** and **base cases**.

        Example, LCS: `dp[i][j]` = length of the longest common subsequence of `a[:i]` and `b[:j]`.
    '''),
    pread('LCS table', [
        line('a, b = "TURBO", "TURBINE"', ''),
        line('dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]', ''),
        line('for i in range(1, len(a) + 1):', ''),
        line('    for j in range(1, len(b) + 1):', ''),
        line('        dp[i][j] = dp[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(dp[i-1][j], dp[i][j-1])', ''),
        line('print(dp[-1][-1])', '', ('LCS length?', ['4', '5'], 0, '"TURB".')),
    ]),
    teach('Space optimisation', '''
        If a row depends only on the previous row, keep two rows: O(m) memory instead of O(n·m).
    '''),
    pread('Edit distance with two rows', [
        line('def edit(a, b):', ''),
        line('    prev = list(range(len(b) + 1))', ''),
        line('    for i in range(1, len(a) + 1):', ''),
        line('        cur = [i] + [0] * len(b)', ''),
        line('        for j in range(1, len(b) + 1):', ''),
        line('            cur[j] = prev[j-1] if a[i-1] == b[j-1] else 1 + min(prev[j], cur[j-1], prev[j-1])', ''),
        line('        prev = cur', ''),
        line('    return prev[-1]', ''),
        line('print(edit("sunday", "saturday"))', ''),
    ]),
    quiz(
        ('First step in designing a DP?', ['Define the state precisely', 'Write the loops'], 0, ''),
        ('When can you keep only two rows?', ['When each row depends only on the previous', 'Never'], 0, ''),
    ),
    typealong('Longest increasing subsequence', '''
        ```
        ```
    ''', ['cs.tabulation', 'cs.memo'], pwalks('', [
        ('dp[i] = length of the longest increasing subsequence ending at i', '', 'xs = [10, 9, 2, 5, 3, 7, 101, 18]\ndp = [1] * len(xs)\nprint("start:", dp)', ''),
        ('Fill it: extend any smaller earlier element', 'O(n²); a patience-sort version is O(n log n).', 'for i in range(len(xs)):\n    for j in range(i):\n        if xs[j] < xs[i]:\n            dp[i] = max(dp[i], dp[j] + 1)\nprint("dp:", dp, "answer:", max(dp))', ''),
    ])),
    passign('Min cost climbing', '''
        `cost = [10, 15, 20]`: you may start at step 0 or 1 and climb 1 or 2 steps, paying each step's cost. Tabulate `dp[i] = cost[i] + min(dp[i-1], dp[i-2])` and print `min(dp[-1], dp[-2])`.
    ''', 'Prints 15', 'cost = [10, 15, 20]\ndp = cost[:2] + [0] * (len(cost) - 2)\nfor i in range(2, len(cost)):\n    dp[i] = cost[i] + min(dp[i - 1], dp[i - 2])\nprint(min(dp[-1], dp[-2]))', ['cs.tabulation'], ['Base cases are the first two costs.']),
], [('What is a DP state?', 'A precise description of what each table entry means.')])

lesson(3, 'Knapsack', 15, ['cs.knapsack'], [
    teach('The classic', '''
        **0/1 knapsack**: items with weights and values, a capacity W; take each item at most once to maximise value. State: `dp[w]` = best value with capacity w. For each item, loop w **downwards** so it's used once: `dp[w] = max(dp[w], dp[w - wt] + val)`. O(n·W).

        To **reconstruct** which items were chosen, keep the full 2D table and walk back from the answer.
    '''),
    pread('0/1 knapsack', [
        line('items = [(1, 1), (3, 4), (4, 5), (5, 7)]', '(weight, value)'),
        line('W = 7', ''),
        line('dp = [0] * (W + 1)', ''),
        line('for wt, val in items:', ''),
        line('    for w in range(W, wt - 1, -1): dp[w] = max(dp[w], dp[w - wt] + val)', ''),
        line('print(dp[W])', '', ('Best value?', ['9', '12'], 0, 'Weights 3 + 4.')),
    ]),
    teach('Why loop downwards?', '''
        Going up would let the same item be counted twice (that's the **unbounded** knapsack).
    '''),
    pread('Unbounded version', [
        line('items = [(1, 1), (3, 4), (4, 5), (5, 7)]', ''),
        line('W = 7', ''),
        line('dp = [0] * (W + 1)', ''),
        line('for wt, val in items:', ''),
        line('    for w in range(wt, W + 1): dp[w] = max(dp[w], dp[w - wt] + val)', 'Upwards: reuse allowed.'),
        line('print(dp[W])', '', ('Higher than 0/1?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('Complexity of 0/1 knapsack DP?', ['O(n·W)', 'O(2ⁿ)'], 0, ''),
        ('Why iterate capacity downwards?', ['Each item is used at most once', 'It is faster'], 0, ''),
    ),
    typealong('Which parts fit the budget?', '''
        ```
        ```
    ''', ['cs.knapsack', 'cs.tabulation'], pwalks('', [
        ('Parts: (name, cost in $100s, hp gain), budget 10', '', 'parts = [("intake", 2, 10), ("exhaust", 4, 25), ("turbo", 7, 60), ("tune", 3, 20)]\nB = 10\nn = len(parts)\ndp = [[0] * (B + 1) for _ in range(n + 1)]\nfor i, (_, cost, hp) in enumerate(parts, 1):\n    for b in range(B + 1):\n        dp[i][b] = dp[i - 1][b]\n        if cost <= b:\n            dp[i][b] = max(dp[i][b], dp[i - 1][b - cost] + hp)\nprint("max hp gain:", dp[n][B])', ''),
        ('Walk back to find the chosen parts', '', 'chosen, b = [], B\nfor i in range(n, 0, -1):\n    if dp[i][b] != dp[i - 1][b]:\n        name, cost, _ = parts[i - 1]\n        chosen.append(name)\n        b -= cost\nprint("buy:", sorted(chosen))', ''),
    ])),
    passign('Subset sum', '''
        Can a subset of `[3, 34, 4, 12, 5, 2]` sum to 9? Use a boolean DP over sums (downwards loop) and print the answer.
    ''', 'Prints True', 'nums, target = [3, 34, 4, 12, 5, 2], 9\ndp = [True] + [False] * target\nfor x in nums:\n    for s in range(target, x - 1, -1):\n        dp[s] = dp[s] or dp[s - x]\nprint(dp[target])', ['cs.knapsack'], ['dp[s] = reachable sum s.']),
], [('How do you recover the chosen items in knapsack?', 'Walk back through the table where values change.')])
