# Interview Module 4: sliding window.
MOD[0] = 'int-m04'

CONCEPTS.update({
    'int.fixedwindow': 'fixed-size sliding windows',
    'int.varwindow': 'variable-size windows with a condition',
    'int.windowcount': 'windows with counts (at most k distinct)',
})

lesson(1, 'Fixed windows', 12, ['int.fixedwindow'], [
    teach('Slide, don\'t recompute', '''
        "Max sum of any k consecutive items": recomputing each window is O(n·k). Instead keep a running sum: add the item entering the window, subtract the one leaving. O(n).
    '''),
    sread('Running window sum', [
        line('nums, k = [2, 1, 5, 1, 3, 2], 3', ''),
        line('s = sum(nums[:k]); best = s', ''),
        line('for i in range(k, len(nums)):', ''),
        line('    s += nums[i] - nums[i - k]', 'In with the new, out with the old.'),
        line('    best = max(best, s)', ''),
        line('print(best)', '', ('What prints?', ['`9`', '`8`'], 0, '5 + 1 + 3.')),
    ], output='9'),
    teach('Moving averages', '''
        The same trick gives a moving average of lap times or sensor data in O(n).
    '''),
    sread('Moving average', [
        line('laps, k = [62, 61, 60, 59, 61], 2', ''),
        line('s = sum(laps[:k]); out = [s / k]', ''),
        line('for i in range(k, len(laps)): s += laps[i] - laps[i - k]; out.append(s / k)', ''),
        line('print(out)', '', ('How many averages?', ['4', '5'], 0, 'n - k + 1.')),
    ], output='[61.5, 60.5, 59.5, 60.0]'),
    quiz(
        ('How many windows of size k in n items?', ['n - k + 1', 'n'], 0, ''),
        ('Cost of the sliding-sum trick?', ['O(n)', 'O(n·k)'], 0, ''),
    ),
    typealong('Best 3-lap stint', '''
        ```
        best stint starts at lap 3 (total 179)
        ```
    ''', ['int.fixedwindow'], [
        walk('Set up laps and the first window', '', '', 'laps = [62, 61, 60, 59, 60, 63]\nk = 3\ns = sum(laps[:k])\nbest, start = s, 0', '', [pattern('init', r's\s*=\s*sum\(laps\[:k\]\)', 'Sum the first window.')]),
        walk('Slide and keep the smallest total (laps numbered from 1)', '', '', 'for i in range(k, len(laps)):\n    s += laps[i] - laps[i - k]\n    if s < best:\n        best, start = s, i - k + 1\nprint(f"best stint starts at lap {start + 1} (total {best})")', '', [out('stint', 'best stint starts at lap 3 (total 179)')]),
    ]),
    assignment('Max average', '''
        For `[1, 12, -5, -6, 50, 3]` and k = 4, print the maximum average of k consecutive numbers: `12.75`.
    ''', ['Prints `12.75`'],
        'nums, k = [1, 12, -5, -6, 50, 3], 4\ns = sum(nums[:k])\nbest = s\nfor i in range(k, len(nums)):\n    s += nums[i] - nums[i - k]\n    best = max(best, s)\nprint(best / k)', ['int.fixedwindow'],
        [out('Prints `12.75`', '12.75')], ['Max sum, then divide.']),
], [('Fixed-window trick?', 'Add the entering item, subtract the leaving item.')])

lesson(2, 'Variable windows', 15, ['int.varwindow'], [
    teach('Grow and shrink', '''
        For "longest/shortest subarray where a condition holds", move the **right** edge forward every step and move the **left** edge forward only while the window breaks the condition. Each index enters and leaves once: O(n).

        Longest substring without repeats: keep a set of chars in the window; shrink from the left while the new char is a duplicate.
    '''),
    sread('Longest without repeats', [
        line('def longest(s):', ''),
        line('    seen, l, best = set(), 0, 0', ''),
        line('    for r, ch in enumerate(s):', ''),
        line('        while ch in seen: seen.remove(s[l]); l += 1', 'Shrink until valid.'),
        line('        seen.add(ch); best = max(best, r - l + 1)', ''),
        line('    return best', ''),
        line('print(longest("abcabcbb"), longest("bbbb"), longest(""))', '', ('First result?', ['3', '8'], 0, '"abc".')),
    ], output='3 1 0'),
    teach('Shortest window', '''
        For "smallest subarray with sum ≥ target", shrink while the condition **holds**, recording the size each time.
    '''),
    sread('Minimum length', [
        line('nums, target = [2, 3, 1, 2, 4, 3], 7', ''),
        line('l = s = 0; best = float("inf")', ''),
        line('for r, x in enumerate(nums):', ''),
        line('    s += x', ''),
        line('    while s >= target: best = min(best, r - l + 1); s -= nums[l]; l += 1', ''),
        line('print(best)', '', ('What prints?', ['`2`', '`3`'], 0, '[4, 3].')),
    ], output='2'),
    quiz(
        ('When does the left edge move in "longest valid window"?', ['While the window is invalid', 'Every step'], 0, ''),
        ('Why is it O(n)?', ['Each index enters and leaves once', 'It uses a set'], 0, ''),
    ),
    typealong('Longest under budget', '''
        ```
        longest run of parts under $500: 3
        ```
    ''', ['int.varwindow'], [
        walk('Prices and a budget', '', '', 'prices = [120, 300, 50, 90, 400, 30]\nbudget = 500', '', [pattern('budget', r'budget\s*=\s*500', 'Set the budget.')]),
        walk('Grow right, shrink left while over budget, track the longest', '', '', 'l = total = best = 0\nfor r, p in enumerate(prices):\n    total += p\n    while total > budget:\n        total -= prices[l]\n        l += 1\n    best = max(best, r - l + 1)\nprint("longest run of parts under $500:", best)', '', [out('budget', 'longest run of parts under $500: 3')]),
    ]),
    assignment('Longest ones', '''
        In `[1, 1, 0, 1, 1, 1, 0, 1]`, find the longest window with **at most one** zero. Print `6`.
    ''', ['Prints `6`'],
        'a = [1, 1, 0, 1, 1, 1, 0, 1]\nl = zeros = best = 0\nfor r, x in enumerate(a):\n    if x == 0:\n        zeros += 1\n    while zeros > 1:\n        if a[l] == 0:\n            zeros -= 1\n        l += 1\n    best = max(best, r - l + 1)\nprint(best)', ['int.varwindow'],
        [out('Prints `6`', '6')], ['Shrink while zeros > 1.']),
], [('Variable window template?', 'Expand right each step; shrink left while invalid; record the best.')])

lesson(3, 'Windows with counts', 15, ['int.windowcount'], [
    teach('Track contents with a dict', '''
        For conditions like "at most k distinct characters", keep a count dict of the window. When the number of keys exceeds k, shrink from the left, decrementing and deleting keys that hit zero.
    '''),
    sread('At most 2 distinct', [
        line('def longest_k(s, k):', ''),
        line('    counts, l, best = {}, 0, 0', ''),
        line('    for r, ch in enumerate(s):', ''),
        line('        counts[ch] = counts.get(ch, 0) + 1', ''),
        line('        while len(counts) > k:', ''),
        line('            counts[s[l]] -= 1', ''),
        line('            if counts[s[l]] == 0: del counts[s[l]]', ''),
        line('            l += 1', ''),
        line('        best = max(best, r - l + 1)', ''),
        line('    return best', ''),
        line('print(longest_k("eceba", 2), longest_k("aaabbcc", 2))', '', ('First result?', ['3', '2'], 0, '"ece".')),
    ], output='3 5'),
    teach('Anagram windows', '''
        "Find all anagrams of p in s": a fixed window of len(p) whose Counter equals Counter(p). Update the counter as the window slides.
    '''),
    sread('Anagram positions', [
        line('from collections import Counter', ''),
        line('s, p = "cbaebabacd", "abc"', ''),
        line('need, k = Counter(p), len(p)', ''),
        line('print([i for i in range(len(s) - k + 1) if Counter(s[i:i + k]) == need])', 'Simple version; sliding updates make it O(n).', ('Positions?', ['`[0, 6]`', '`[1]`'], 0, '')),
    ], output='[0, 6]'),
    quiz(
        ('How do you know the number of distinct items in the window?', ['len(counts) after deleting zeros', 'The window size'], 0, ''),
        ('Why delete keys with count 0?', ['So len(counts) stays accurate', 'To save typing'], 0, ''),
    ),
    typealong('Fruit baskets', '''
        ```
        max fruit: 4
        ```
    ''', ['int.windowcount', 'int.varwindow'], [
        walk('Write `max_fruit(trees)` allowing at most 2 types', '', '', 'def max_fruit(trees):\n    counts, l, best = {}, 0, 0\n    for r, t in enumerate(trees):\n        counts[t] = counts.get(t, 0) + 1\n        while len(counts) > 2:\n            counts[trees[l]] -= 1\n            if counts[trees[l]] == 0:\n                del counts[trees[l]]\n            l += 1\n        best = max(best, r - l + 1)\n    return best', '', [pattern('fruit', r'def\s+max_fruit', 'Define max_fruit.')]),
        walk('Run it', '', '', 'print("max fruit:", max_fruit([1, 2, 3, 2, 2]))', '', [out('fruit', 'max fruit: 4')]),
    ]),
    assignment('At most 1 distinct', '''
        Using the same pattern with k = 1, print the longest run of one repeated character in `"aaabbbbcc"`: `4`.
    ''', ['Prints `4`'],
        's = "aaabbbbcc"\ncounts, l, best = {}, 0, 0\nfor r, ch in enumerate(s):\n    counts[ch] = counts.get(ch, 0) + 1\n    while len(counts) > 1:\n        counts[s[l]] -= 1\n        if counts[s[l]] == 0:\n            del counts[s[l]]\n        l += 1\n    best = max(best, r - l + 1)\nprint(best)', ['int.windowcount'],
        [out('Prints `4`', '4')], ['k = 1.']),
], [('How do you enforce "at most k distinct" in a window?', 'Keep a count dict and shrink while it has more than k keys.')])
