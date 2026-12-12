# Interview Module 10: backtracking.
MOD[0] = 'int-m10'

CONCEPTS.update({
    'int.subsets': 'subsets via include/exclude',
    'int.permutations': 'permutations with choose/explore/unchoose',
    'int.pruning': 'pruning: constraint search',
})

lesson(1, 'Subsets', 15, ['int.subsets'], [
    teach('Every choice, explored', '''
        **Backtracking** builds a solution step by step, explores every option, and undoes the choice before trying the next one. Template:

        ```python
        def bt(i, path):
            if i == len(items): out.append(path[:]); return
            path.append(items[i]); bt(i + 1, path); path.pop()   # include
            bt(i + 1, path)                                      # exclude
        ```

        n items give 2ⁿ subsets.
    '''),
    sread('All subsets', [
        line('items, out = ["a", "b", "c"], []', ''),
        line('def bt(i, path):', ''),
        line('    if i == len(items): out.append("".join(path)); return', ''),
        line('    path.append(items[i]); bt(i + 1, path); path.pop()', ''),
        line('    bt(i + 1, path)', ''),
        line('bt(0, [])', ''),
        line('print(out)', '', ('How many subsets?', ['8', '6'], 0, '2³.')),
    ], output="['abc', 'ab', 'ac', 'a', 'bc', 'b', 'c', '']"),
    teach('Copy the path', '''
        `out.append(path[:])` stores a copy. Appending `path` itself stores a reference that later gets emptied by the pops.
    '''),
    sread('The copy bug', [
        line('out, path = [], []', ''),
        line('path.append(1); out.append(path)', 'Reference, not a copy.'),
        line('path.pop()', ''),
        line('print(out)', '', ('What prints?', ['`[[]]`', '`[[1]]`'], 0, '')),
    ], output='[[]]'),
    quiz(
        ('How many subsets do n items have?', ['2ⁿ', 'n²'], 0, ''),
        ('Why `path[:]` when saving?', ['Save a copy, not a reference', 'Sort it'], 0, ''),
    ),
    typealong('Upgrade combos under budget', '''
        ```
        ['intake', 'exhaust']
        ['intake']
        ['exhaust']
        []
        ```
    ''', ['int.subsets'], [
        walk('Parts with prices and a budget', '', '', 'parts = [("intake", 250), ("exhaust", 600), ("turbo", 2500)]\nbudget = 1000\nout = []', '', [pattern('parts', r'parts\s*=\s*\[', 'List the parts.')]),
        walk('Backtrack over include/exclude, keeping only affordable sets', '', '', 'def bt(i, path, cost):\n    if cost > budget:\n        return\n    if i == len(parts):\n        out.append(path[:])\n        return\n    name, price = parts[i]\n    path.append(name)\n    bt(i + 1, path, cost + price)\n    path.pop()\n    bt(i + 1, path, cost)\n\nbt(0, [], 0)\nfor combo in out:\n    print(combo)', '', [out('combos', "['intake', 'exhaust']\n['intake']\n['exhaust']\n[]")]),
    ]),
    assignment('Subset sums', '''
        Print how many subsets of `[1, 2, 3, 4]` sum to 5: `2` ({1, 4} and {2, 3}).
    ''', ['Prints `2`'],
        'nums = [1, 2, 3, 4]\ncount = 0\n\ndef bt(i, total):\n    global count\n    if i == len(nums):\n        if total == 5:\n            count += 1\n        return\n    bt(i + 1, total + nums[i])\n    bt(i + 1, total)\n\nbt(0, 0)\nprint(count)', ['int.subsets'],
        [out('Prints `2`', '2')], ['Include or exclude each number.']),
], [('What is backtracking?', 'Choose, explore, unchoose: trying every option recursively.')])

lesson(2, 'Permutations', 15, ['int.permutations'], [
    teach('Order matters', '''
        n items have n! orderings. Choose an unused item, recurse, then un-choose:

        ```python
        def bt(path):
            if len(path) == n: out.append(path[:]); return
            for x in items:
                if x in used: continue
                used.add(x); path.append(x)
                bt(path)
                path.pop(); used.remove(x)
        ```
    '''),
    sread('Permutations of 3', [
        line('items, out, used = [1, 2, 3], [], set()', ''),
        line('def bt(path):', ''),
        line('    if len(path) == len(items): out.append(tuple(path)); return', ''),
        line('    for x in items:', ''),
        line('        if x in used: continue', ''),
        line('        used.add(x); path.append(x); bt(path); path.pop(); used.remove(x)', ''),
        line('bt([])', ''),
        line('print(len(out), out[:3])', '', ('How many?', ['6', '9'], 0, '3!.')),
    ], output='6 [(1, 2, 3), (1, 3, 2), (2, 1, 3)]'),
    teach('itertools', '''
        In real code use `itertools.permutations` and `combinations`. In interviews, write the backtracking yourself unless told otherwise.
    '''),
    sread('itertools', [
        line('from itertools import permutations, combinations', ''),
        line('print(len(list(permutations("ABCD", 2))), len(list(combinations("ABCD", 2))))', '', ('Which is bigger?', ['permutations (12)', 'combinations'], 0, 'Order matters for permutations.')),
    ], output='12 6'),
    quiz(
        ('How many permutations of n distinct items?', ['n!', '2ⁿ'], 0, ''),
        ('Permutations vs combinations?', ['Order matters in permutations', 'They are the same'], 0, ''),
    ),
    typealong('Driver order', '''
        ```
        Ava-Sam-Leo
        Ava-Leo-Sam
        Sam-Ava-Leo
        Sam-Leo-Ava
        Leo-Ava-Sam
        Leo-Sam-Ava
        ```
    ''', ['int.permutations'], [
        walk('Set up drivers and the used set', '', '', 'drivers = ["Ava", "Sam", "Leo"]\nused = set()', '', [pattern('used', r'used\s*=\s*set\(\)', 'Track used drivers.')]),
        walk('Backtrack and print each order', '', '', 'def bt(path):\n    if len(path) == len(drivers):\n        print("-".join(path))\n        return\n    for d in drivers:\n        if d in used:\n            continue\n        used.add(d)\n        path.append(d)\n        bt(path)\n        path.pop()\n        used.remove(d)\n\nbt([])', '', [out('orders', 'Ava-Sam-Leo\nAva-Leo-Sam\nSam-Ava-Leo\nSam-Leo-Ava\nLeo-Ava-Sam\nLeo-Sam-Ava')]),
    ]),
    assignment('Letter permutations', '''
        Print the number of distinct permutations of `"aab"` by collecting backtracked strings in a set: `3`.
    ''', ['Prints `3`'],
        's = "aab"\nseen = set()\nused = [False] * len(s)\n\ndef bt(path):\n    if len(path) == len(s):\n        seen.add("".join(path))\n        return\n    for i, ch in enumerate(s):\n        if used[i]:\n            continue\n        used[i] = True\n        path.append(ch)\n        bt(path)\n        path.pop()\n        used[i] = False\n\nbt([])\nprint(len(seen))', ['int.permutations'],
        [out('Prints `3`', '3')], ['Track positions, dedupe with a set.']),
], [('Backtracking template?', 'Choose an option, recurse, undo the choice.')])

lesson(3, 'Pruning', 15, ['int.pruning'], [
    teach('Cut dead branches early', '''
        Backtracking explodes exponentially, so **prune**: stop exploring a branch as soon as it can't lead to a valid answer (over budget, constraint broken, sum too large in a sorted list).

        N-Queens: place one queen per row; skip columns and diagonals already attacked.
    '''),
    sread('4-Queens', [
        line('n, count = 4, 0', ''),
        line('cols, d1, d2 = set(), set(), set()', 'Attacked columns and diagonals.'),
        line('def bt(r):', ''),
        line('    global count', ''),
        line('    if r == n: count += 1; return', ''),
        line('    for c in range(n):', ''),
        line('        if c in cols or r - c in d1 or r + c in d2: continue', 'Prune.'),
        line('        cols.add(c); d1.add(r - c); d2.add(r + c)', ''),
        line('        bt(r + 1)', ''),
        line('        cols.remove(c); d1.remove(r - c); d2.remove(r + c)', ''),
        line('bt(0); print(count)', '', ('Solutions for 4 queens?', ['2', '0'], 0, '')),
    ], output='2'),
    teach('Sort to prune', '''
        For combination sums, sort candidates so you can `break` as soon as one is too big: every later one is bigger too.
    '''),
    sread('Combination sum', [
        line('cands, target, out = sorted([2, 3, 6, 7]), 7, []', ''),
        line('def bt(start, path, rem):', ''),
        line('    if rem == 0: out.append(path[:]); return', ''),
        line('    for i in range(start, len(cands)):', ''),
        line('        if cands[i] > rem: break', 'Sorted, so all later ones are too big.'),
        line('        path.append(cands[i]); bt(i, path, rem - cands[i]); path.pop()', 'i, not i+1: reuse allowed.'),
        line('bt(0, [], target); print(out)', '', ('How many ways?', ['2', '3'], 0, '')),
    ], output='[[2, 2, 3], [7]]'),
    quiz(
        ('What is pruning?', ['Abandoning branches that cannot succeed', 'Deleting code'], 0, ''),
        ('Why sort candidates first?', ['So you can break once one is too big', 'For printing'], 0, ''),
    ),
    typealong('Sudoku row filler', '''
        ```
        [1, 2, 3, 4]
        ```
    ''', ['int.pruning', 'int.permutations'], [
        walk('A 4-cell row with fixed cells (0 = empty)', '', '', 'row = [1, 0, 3, 0]\nsolution = []', '', [pattern('row', r'row\s*=\s*\[1,\s*0,\s*3,\s*0\]', 'Set up the row.')]),
        walk('Fill empty cells with digits 1-4 not already used, pruning duplicates', '', '', 'def bt(i):\n    if i == len(row):\n        solution.append(row[:])\n        return True\n    if row[i]:\n        return bt(i + 1)\n    for d in range(1, 5):\n        if d in row:\n            continue\n        row[i] = d\n        if bt(i + 1):\n            return True\n        row[i] = 0\n    return False\n\nbt(0)\nprint(solution[0])', '', [out('sudoku', '[1, 2, 3, 4]')]),
    ]),
    assignment('Count 5-queens', '''
        Using the same N-Queens code with n = 5, print the number of solutions: `10`.
    ''', ['Prints `10`'],
        'n, count = 5, 0\ncols, d1, d2 = set(), set(), set()\n\ndef bt(r):\n    global count\n    if r == n:\n        count += 1\n        return\n    for c in range(n):\n        if c in cols or r - c in d1 or r + c in d2:\n            continue\n        cols.add(c)\n        d1.add(r - c)\n        d2.add(r + c)\n        bt(r + 1)\n        cols.remove(c)\n        d1.remove(r - c)\n        d2.remove(r + c)\n\nbt(0)\nprint(count)', ['int.pruning'],
        [out('Prints `10`', '10')], ['n = 5.']),
], [('How do you speed up backtracking?', 'Prune branches that can no longer lead to a solution.')])
