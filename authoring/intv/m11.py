# Interview Module 11: dynamic programming.
MOD[0] = 'int-m11'

CONCEPTS.update({
    'int.memo': 'memoised recursion (top-down DP)',
    'int.tabulation': '1D tabulation (bottom-up DP)',
    'int.dp2d': '2D DP on grids and strings',
})

lesson(1, 'Memoisation', 15, ['int.memo'], [
    teach('Overlapping subproblems', '''
        Dynamic programming applies when a problem breaks into subproblems that **repeat**. Write the recursive solution, then cache results so each subproblem is solved once.

        Climbing stairs (1 or 2 steps at a time): `ways(n) = ways(n-1) + ways(n-2)`. Without a cache it's exponential; with `@cache` it's O(n).
    '''),
    sread('Climbing stairs', [
        line('from functools import cache', ''),
        line('@cache', ''),
        line('def ways(n): return 1 if n <= 1 else ways(n - 1) + ways(n - 2)', ''),
        line('print(ways(5), ways(40))', '', ('Ways to climb 5 stairs?', ['8', '5'], 0, '')),
    ], output='8 165580141'),
    teach('State and transition', '''
        Every DP needs: the **state** (what the function's arguments mean), the **transition** (how a state uses smaller states), and **base cases**. Say all three out loud in an interview.
    '''),
    sread('House robber', [
        line('from functools import cache', ''),
        line('houses = [2, 7, 9, 3, 1]', ''),
        line('@cache', ''),
        line('def best(i): return 0 if i >= len(houses) else max(best(i + 1), houses[i] + best(i + 2))', 'Skip house i, or rob it and skip the next.'),
        line('print(best(0))', '', ('Max loot?', ['12', '11'], 0, '2 + 9 + 1.')),
    ], output='12'),
    quiz(
        ('When does DP apply?', ['Overlapping subproblems with optimal substructure', 'Any loop'], 0, ''),
        ('Three parts to state in an interview?', ['State, transition, base cases', 'Input, output, loop'], 0, ''),
    ),
    typealong('Coin change (fewest coins)', '''
        ```
        11 with [1, 2, 5]: 3 coins
        3 with [2]: impossible
        ```
    ''', ['int.memo'], [
        walk('Memoised `fewest(amount)` for given coins', '', '', 'from functools import cache\n\ndef min_coins(coins, amount):\n    @cache\n    def fewest(a):\n        if a == 0:\n            return 0\n        if a < 0:\n            return float("inf")\n        return 1 + min(fewest(a - c) for c in coins)\n    r = fewest(amount)\n    return r if r != float("inf") else None', '', [pattern('cache', r'@cache', 'Memoise.')]),
        walk('Try two cases', '', '', 'r = min_coins([1, 2, 5], 11)\nprint(f"11 with [1, 2, 5]: {r} coins")\nr = min_coins([2], 3)\nprint("3 with [2]:", "impossible" if r is None else r)', '', [out('coins', '11 with [1, 2, 5]: 3 coins\n3 with [2]: impossible')]),
    ]),
    assignment('Tribonacci', '''
        With `@cache`, define `t(n)` = 0, 1, 1 for n = 0, 1, 2 and `t(n-1) + t(n-2) + t(n-3)` after. Print `t(10)`: `149`.
    ''', ['Prints `149`'],
        'from functools import cache\n\n@cache\ndef t(n):\n    if n == 0:\n        return 0\n    if n <= 2:\n        return 1\n    return t(n - 1) + t(n - 2) + t(n - 3)\n\nprint(t(10))', ['int.memo'],
        [out('Prints `149`', '149')], ['Three base cases.']),
], [('What does memoisation do?', 'Caches subproblem results so each is computed once.')])

lesson(2, 'Tabulation', 15, ['int.tabulation'], [
    teach('Bottom-up', '''
        Instead of recursing from the top, fill a table from the base cases upward. No recursion depth limits, and you can often keep only the last few values for O(1) space.

        ```python
        dp = [0] * (n + 1)
        dp[0] = dp[1] = 1
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        ```
    '''),
    sread('Stairs bottom-up', [
        line('n = 5', ''),
        line('dp = [1, 1] + [0] * (n - 1)', ''),
        line('for i in range(2, n + 1): dp[i] = dp[i - 1] + dp[i - 2]', ''),
        line('print(dp)', '', ('dp[5]?', ['8', '5'], 0, '')),
    ], output='[1, 1, 2, 3, 5, 8]'),
    teach('Rolling variables', '''
        When dp[i] only needs dp[i-1] and dp[i-2], keep two variables instead of a list.
    '''),
    sread('O(1) space', [
        line('a, b = 1, 1', ''),
        line('for _ in range(2, 6): a, b = b, a + b', ''),
        line('print(b)', '', ('Same answer?', ['8', '13'], 0, '')),
    ], output='8'),
    quiz(
        ('Advantage of bottom-up DP?', ['No recursion limit; easy space optimisation', 'Always fewer lines'], 0, ''),
        ('When can you drop the table?', ['When each state only needs a few previous ones', 'Never'], 0, ''),
    ),
    typealong('Max subarray (Kadane)', '''
        ```
        best sum: 6
        ```
    ''', ['int.tabulation'], [
        walk('dp[i] = best sum ending at i: either extend or start fresh', '', '', 'nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]\ncur = best = nums[0]', '', [pattern('init', r'cur\s*=\s*best\s*=\s*nums\[0\]', 'Start with the first value.')]),
        walk('Roll through the array', '', '', 'for x in nums[1:]:\n    cur = max(x, cur + x)\n    best = max(best, cur)\nprint("best sum:", best)', '', [out('kadane', 'best sum: 6')]),
    ]),
    assignment('Coin ways', '''
        Count the ways to make 5 from coins `[1, 2, 5]` with a 1D table: `dp[0] = 1`, and for each coin, `dp[a] += dp[a - coin]`. Print `4`.
    ''', ['Prints `4`'],
        'coins, amount = [1, 2, 5], 5\ndp = [1] + [0] * amount\nfor c in coins:\n    for a in range(c, amount + 1):\n        dp[a] += dp[a - c]\nprint(dp[amount])', ['int.tabulation'],
        [out('Prints `4`', '4')], ['Coins in the outer loop avoids counting orders twice.']),
], [('What is Kadane\'s algorithm?', 'DP for max subarray: best sum ending here = max(x, previous + x).')])

lesson(3, '2D DP', 15, ['int.dp2d'], [
    teach('Tables of two indices', '''
        Grids and pairs of strings need 2D states:

        - **Unique paths** in a grid: `dp[r][c] = dp[r-1][c] + dp[r][c-1]`
        - **Longest common subsequence**: `dp[i][j]` for prefixes `a[:i]`, `b[:j]`; if the last chars match `1 + dp[i-1][j-1]`, else `max(dp[i-1][j], dp[i][j-1])`
        - **Edit distance**: same shape, with insert/delete/replace costs
    '''),
    sread('Unique paths', [
        line('R, C = 3, 7', ''),
        line('dp = [[1] * C for _ in range(R)]', 'First row and column: one way each.'),
        line('for r in range(1, R):', ''),
        line('    for c in range(1, C): dp[r][c] = dp[r - 1][c] + dp[r][c - 1]', ''),
        line('print(dp[-1][-1])', '', ('Paths in a 3×7 grid?', ['28', '21'], 0, '')),
    ], output='28'),
    teach('LCS', '''
        Fill row by row; the answer is the bottom-right cell. O(n·m) time.
    '''),
    sread('Longest common subsequence', [
        line('a, b = "abcde", "ace"', ''),
        line('dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]', ''),
        line('for i in range(1, len(a) + 1):', ''),
        line('    for j in range(1, len(b) + 1):', ''),
        line('        dp[i][j] = dp[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(dp[i - 1][j], dp[i][j - 1])', ''),
        line('print(dp[-1][-1])', '', ('LCS length?', ['3', '2'], 0, '"ace".')),
    ], output='3'),
    quiz(
        ('Unique-paths transition?', ['from above + from the left', 'max of neighbours'], 0, ''),
        ('LCS complexity for lengths n and m?', ['O(n·m)', 'O(n + m)'], 0, ''),
    ),
    typealong('Edit distance', '''
        ```
        rx7 -> rx8: 1
        kitten -> sitting: 3
        ```
    ''', ['int.dp2d'], [
        walk('Write `edit(a, b)` with a (len(a)+1) × (len(b)+1) table', '', '', 'def edit(a, b):\n    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]\n    for i in range(len(a) + 1):\n        dp[i][0] = i\n    for j in range(len(b) + 1):\n        dp[0][j] = j\n    for i in range(1, len(a) + 1):\n        for j in range(1, len(b) + 1):\n            if a[i - 1] == b[j - 1]:\n                dp[i][j] = dp[i - 1][j - 1]\n            else:\n                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])\n    return dp[-1][-1]', 'Delete, insert, replace.', [pattern('edit', r'def\s+edit', 'Define edit.')]),
        walk('Test two pairs', '', '', 'print("rx7 -> rx8:", edit("rx7", "rx8"))\nprint("kitten -> sitting:", edit("kitten", "sitting"))', '', [out('edit', 'rx7 -> rx8: 1\nkitten -> sitting: 3')]),
    ]),
    assignment('Min path sum', '''
        In the grid `[[1, 3, 1], [1, 5, 1], [4, 2, 1]]`, moving only right or down, print the minimum path sum from top-left to bottom-right: `7`.
    ''', ['Prints `7`'],
        'g = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]\nR, C = len(g), len(g[0])\ndp = [[0] * C for _ in range(R)]\nfor r in range(R):\n    for c in range(C):\n        if r == 0 and c == 0:\n            dp[r][c] = g[r][c]\n        elif r == 0:\n            dp[r][c] = dp[r][c - 1] + g[r][c]\n        elif c == 0:\n            dp[r][c] = dp[r - 1][c] + g[r][c]\n        else:\n            dp[r][c] = min(dp[r - 1][c], dp[r][c - 1]) + g[r][c]\nprint(dp[-1][-1])', ['int.dp2d'],
        [out('Prints `7`', '7')], ['min of above and left, plus the cell.']),
], [('LCS transition?', 'Match: 1 + diagonal. Otherwise: max of left and above.')])
