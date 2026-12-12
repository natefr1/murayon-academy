# CS Module 12: greedy and backtracking.
MOD[0] = 'cs-m12'

CONCEPTS.update({
    'cs.greedy': 'greedy algorithms and proofs',
    'cs.backtracking': 'backtracking search',
    'cs.constraints': 'constraint satisfaction and pruning',
})

lesson(1, 'Greedy algorithms', 15, ['cs.greedy'], [
    teach('Locally best, globally right?', '''
        A greedy algorithm repeatedly takes the best-looking choice. It's correct only when the problem has the **greedy-choice property** (a greedy first step is part of some optimal solution), usually shown with an **exchange argument**.

        Correct greedy: activity selection, Huffman coding, Dijkstra, Kruskal. Wrong greedy: coin change with odd coin sets, 0/1 knapsack.
    '''),
    pread('Activity selection', [
        line('acts = [(1, 4), (3, 5), (0, 6), (5, 7), (8, 9), (5, 9)]', '(start, end)'),
        line('chosen, end = [], -1', ''),
        line('for s, e in sorted(acts, key=lambda a: a[1]):', 'Earliest finish first.'),
        line('    if s >= end: chosen.append((s, e)); end = e', ''),
        line('print(chosen)', '', ('How many activities?', ['3', '2'], 0, '')),
    ]),
    teach('Where greedy fails', '''
        Coins {1, 3, 4}, amount 6: greedy takes 4 + 1 + 1 (3 coins) but 3 + 3 uses 2. Dynamic programming (Module 13) handles it.
    '''),
    pread('Counterexample', [
        line('def greedy(coins, amt):', ''),
        line('    n = 0', ''),
        line('    for c in sorted(coins, reverse=True): n += amt // c; amt %= c', ''),
        line('    return n', ''),
        line('print(greedy([1, 3, 4], 6), greedy([1, 5, 10, 25], 30))', '', ('Is 3 optimal for amount 6?', ['No, 2 is', 'Yes'], 0, '')),
    ]),
    quiz(
        ('Greedy is correct when?', ['The greedy choice is part of an optimal solution', 'Always'], 0, ''),
        ('Proof technique for greedy?', ['Exchange argument', 'Pigeonhole'], 0, ''),
    ),
    typealong('Fractional knapsack', '''
        ```
        ```
    ''', ['cs.greedy'], pwalks('', [
        ('Items with value and weight, sorted by value per kg', '', 'items = [("turbo", 60, 10), ("seals", 100, 20), ("tools", 120, 30)]\nitems.sort(key=lambda i: i[1] / i[2], reverse=True)\nprint([name for name, _, _ in items])', 'Fractional knapsack allows taking part of an item.'),
        ('Fill capacity 50 greedily', '', 'cap, value = 50, 0.0\nfor name, v, w in items:\n    take = min(w, cap)\n    value += v * take / w\n    cap -= take\nprint("value:", value)', ''),
    ])),
    passign('Minimum platforms', '''
        Trains arrive/depart at `arr = [900, 940, 950, 1100, 1500, 1800]`, `dep = [910, 1200, 1120, 1130, 1900, 2000]`. Sort both and sweep to print the maximum trains present at once.
    ''', 'Prints 3', 'arr = sorted([900, 940, 950, 1100, 1500, 1800])\ndep = sorted([910, 1200, 1120, 1130, 1900, 2000])\ni = j = cur = best = 0\nwhile i < len(arr):\n    if arr[i] <= dep[j]:\n        cur += 1\n        i += 1\n        best = max(best, cur)\n    else:\n        cur -= 1\n        j += 1\nprint(best)', ['cs.greedy'], ['Sweep arrivals and departures in time order.']),
], [('Classic greedy that works?', 'Activity selection by earliest finish time.')])

lesson(2, 'Backtracking', 15, ['cs.backtracking'], [
    teach('Systematic trial and error', '''
        Backtracking explores a tree of partial solutions: choose, explore, un-choose. It enumerates subsets (2ⁿ), permutations (n!) and combinations, and finds solutions to puzzles.
    '''),
    pread('All subsets', [
        line('def subsets(xs):', ''),
        line('    out = []', ''),
        line('    def bt(i, path):', ''),
        line('        if i == len(xs): out.append(path[:]); return', ''),
        line('        path.append(xs[i]); bt(i + 1, path); path.pop()', ''),
        line('        bt(i + 1, path)', ''),
        line('    bt(0, [])', ''),
        line('    return out', ''),
        line('print(len(subsets([1, 2, 3, 4])), subsets([1, 2]))', ''),
    ]),
    teach('Permutations', '''
        Pick each unused item in turn at every position.
    '''),
    pread('Permutations', [
        line('def perms(xs):', ''),
        line('    if len(xs) <= 1: return [xs]', ''),
        line('    return [[x] + p for i, x in enumerate(xs) for p in perms(xs[:i] + xs[i + 1:])]', ''),
        line('print(perms([1, 2, 3]))', ''),
    ]),
    quiz(
        ('Number of subsets of n items?', ['2ⁿ', 'n!'], 0, ''),
        ('Backtracking pattern?', ['Choose, explore, un-choose', 'Sort, scan, merge'], 0, ''),
    ),
    typealong('Combinations summing to a target', '''
        ```
        ```
    ''', ['cs.backtracking'], pwalks('', [
        ('Set up', '', 'parts = [2, 3, 5, 7]\ntarget = 10\nfound = []\nprint("searching", len(parts), "parts")', ''),
        ('Backtrack over include/exclude', '', 'def bt(i, path, total):\n    if total == target:\n        found.append(path[:])\n        return\n    if i == len(parts) or total > target:\n        return\n    path.append(parts[i])\n    bt(i + 1, path, total + parts[i])\n    path.pop()\n    bt(i + 1, path, total)\n\nbt(0, [], 0)\nprint(found)', ''),
    ])),
    passign('Binary strings', '''
        Generate all binary strings of length 3 by backtracking and print them joined by spaces.
    ''', 'Prints the 8 strings', 'out = []\n\ndef bt(s):\n    if len(s) == 3:\n        out.append(s)\n        return\n    bt(s + "0")\n    bt(s + "1")\n\nbt("")\nprint(" ".join(out))', ['cs.backtracking'], ['Two choices per position.']),
], [('What is backtracking?', 'Exploring partial solutions recursively and undoing choices.')])

lesson(3, 'Constraints and pruning', 15, ['cs.constraints'], [
    teach('Cut the tree', '''
        **Constraint satisfaction**: variables, domains, constraints (Sudoku, scheduling, N-Queens). Make backtracking practical by **pruning**: stop as soon as a partial assignment breaks a constraint, and try the most constrained variable first.
    '''),
    pread('N-Queens count', [
        line('def queens(n):', ''),
        line('    cols, d1, d2, count = set(), set(), set(), 0', ''),
        line('    def bt(r):', ''),
        line('        nonlocal count', ''),
        line('        if r == n: count += 1; return', ''),
        line('        for c in range(n):', ''),
        line('            if c in cols or r - c in d1 or r + c in d2: continue', 'Prune attacked squares.'),
        line('            cols.add(c); d1.add(r - c); d2.add(r + c); bt(r + 1)', ''),
        line('            cols.remove(c); d1.remove(r - c); d2.remove(r + c)', ''),
        line('    bt(0)', ''),
        line('    return count', ''),
        line('print([queens(n) for n in range(4, 9)])', '', ('Solutions for 8 queens?', ['92', '8'], 0, '')),
    ]),
    teach('Measuring pruning', '''
        Count the nodes visited with and without pruning to see the speed-up.
    '''),
    pread('Nodes visited', [
        line('def count_nodes(n, prune):', ''),
        line('    nodes = 0', ''),
        line('    def bt(r, placed):', ''),
        line('        nonlocal nodes; nodes += 1', ''),
        line('        if r == n: return', ''),
        line('        for c in range(n):', ''),
        line('            ok = all(c != pc and abs(c - pc) != r - pr for pr, pc in placed)', ''),
        line('            if prune and not ok: continue', ''),
        line('            bt(r + 1, placed + [(r, c)])', ''),
        line('    bt(0, [])', ''),
        line('    return nodes', ''),
        line('print(count_nodes(5, False), count_nodes(5, True))', '', ('Does pruning help?', ['A lot', 'Not at all'], 0, '')),
    ]),
    quiz(
        ('What is pruning?', ['Stopping branches that already break a constraint', 'Removing solutions'], 0, ''),
        ('Heuristic for variable order?', ['Most constrained first', 'Alphabetical'], 0, ''),
    ),
    typealong('Mini scheduler', '''
        ```
        ```
    ''', ['cs.constraints', 'cs.backtracking'], pwalks('', [
        ('Jobs, bays and conflicts', 'Conflicting jobs need the same lift and cannot share a bay slot.', 'jobs = ["RX-7", "S13", "Supra", "AE86"]\nconflicts = {("RX-7", "S13"), ("S13", "Supra"), ("RX-7", "Supra")}\nslots = ["9am", "11am", "1pm"]\nassign = {}\nprint(len(jobs), "jobs,", len(slots), "slots")', ''),
        ('Backtrack, pruning conflicting assignments', '', 'def clash(a, b):\n    return (a, b) in conflicts or (b, a) in conflicts\n\ndef bt(i):\n    if i == len(jobs):\n        return True\n    for s in slots:\n        if any(assign[o] == s and clash(o, jobs[i]) for o in assign):\n            continue\n        assign[jobs[i]] = s\n        if bt(i + 1):\n            return True\n        del assign[jobs[i]]\n    return False\n\nbt(0)\nprint(assign)', ''),
    ])),
    passign('Six queens', '''
        Using the N-Queens counter from the lesson, print the number of solutions for n = 6.
    ''', 'Prints 4', 'def queens(n):\n    cols, d1, d2 = set(), set(), set()\n    count = 0\n\n    def bt(r):\n        nonlocal count\n        if r == n:\n            count += 1\n            return\n        for c in range(n):\n            if c in cols or r - c in d1 or r + c in d2:\n                continue\n            cols.add(c)\n            d1.add(r - c)\n            d2.add(r + c)\n            bt(r + 1)\n            cols.remove(c)\n            d1.remove(r - c)\n            d2.remove(r + c)\n\n    bt(0)\n    return count\n\nprint(queens(6))', ['cs.constraints'], ['n = 6.']),
], [('How does pruning speed up backtracking?', 'It abandons branches as soon as they break a constraint.')])
