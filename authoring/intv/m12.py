# Interview Module 12: greedy decisions.
MOD[0] = 'int-m12'

CONCEPTS.update({
    'int.greedy': 'greedy choices and when they work',
    'int.intervals': 'interval scheduling and merging',
    'int.reach': 'greedy reach and gas-station style scans',
})

lesson(1, 'Greedy choices', 12, ['int.greedy'], [
    teach('Take the best option now', '''
        A **greedy** algorithm makes the locally best choice at each step and never reconsiders. It's fast and simple, but only correct when a local choice can't ruin the global answer. Always justify it (or find a counterexample) out loud.

        Works: making change with US coins, assigning cookies to children by sorting both. Fails: change with coins `[1, 3, 4]` for 6 (greedy 4+1+1, best 3+3).
    '''),
    sread('Greedy change', [
        line('def greedy(coins, amt):', ''),
        line('    used = []', ''),
        line('    for c in sorted(coins, reverse=True):', ''),
        line('        while amt >= c: amt -= c; used.append(c)', ''),
        line('    return used', ''),
        line('print(greedy([1, 5, 10, 25], 41), greedy([1, 3, 4], 6))', '', ('Is the second one optimal?', ['No: 3 + 3 is better', 'Yes'], 0, '')),
    ], output='[25, 10, 5, 1] [4, 1, 1]'),
    teach('Sort, then sweep', '''
        Most greedy solutions start by sorting so the "best next choice" is simply the next item.
    '''),
    sread('Assign cookies', [
        line('greed, sizes = sorted([1, 2, 3]), sorted([1, 1])', ''),
        line('i = j = 0', ''),
        line('while i < len(greed) and j < len(sizes):', ''),
        line('    if sizes[j] >= greed[i]: i += 1', 'Child satisfied.'),
        line('    j += 1', ''),
        line('print(i)', '', ('Children satisfied?', ['1', '2'], 0, '')),
    ], output='1'),
    quiz(
        ('Main risk of greedy algorithms?', ['A local choice may not be globally optimal', 'They are slow'], 0, ''),
        ('Typical first step?', ['Sort', 'Recurse'], 0, ''),
    ),
    typealong('Boats to the island', '''
        ```
        boats: 3
        ```
    ''', ['int.greedy'], [
        walk('Sort weights; pair the lightest with the heaviest when possible', '', '', 'people = sorted([3, 2, 2, 1])\nlimit = 3\nl, r = 0, len(people) - 1\nboats = 0', 'Each boat holds at most two people.', [pattern('sort', r'sorted\(\[3, 2, 2, 1\]\)', 'Sort the weights.')]),
        walk('Sweep with two pointers', '', '', 'while l <= r:\n    if people[l] + people[r] <= limit:\n        l += 1\n    r -= 1\n    boats += 1\nprint("boats:", boats)', '', [out('boats', 'boats: 3')]),
    ]),
    assignment('Max units', '''
        Boxes `[(1, 3), (2, 2), (3, 1)]` are (count, units each). A truck fits 4 boxes. Greedily take the most units per box first and print the total units: `8`.
    ''', ['Prints `8`'],
        'boxes = [(1, 3), (2, 2), (3, 1)]\nspace, total = 4, 0\nfor count, units in sorted(boxes, key=lambda b: -b[1]):\n    take = min(count, space)\n    total += take * units\n    space -= take\nprint(total)', ['int.greedy'],
        [out('Prints `8`', '8')], ['Sort by units descending.']),
], [('When is greedy correct?', 'When a locally optimal choice never prevents a globally optimal answer.')])

lesson(2, 'Intervals', 15, ['int.intervals'], [
    teach('Sort by start (or end)', '''
        Interval problems almost always start with sorting:

        - **merge overlapping**: sort by start; extend the last merged interval when the next one overlaps
        - **max non-overlapping** (scheduling): sort by **end**; take an interval whenever it starts after the last taken one ends
    '''),
    sread('Merge intervals', [
        line('iv = sorted([[1, 3], [8, 10], [2, 6], [15, 18]])', ''),
        line('merged = [iv[0]]', ''),
        line('for s, e in iv[1:]:', ''),
        line('    if s <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], e)', ''),
        line('    else: merged.append([s, e])', ''),
        line('print(merged)', '', ('First merged interval?', ['`[1, 6]`', '`[1, 3]`'], 0, '')),
    ], output='[[1, 6], [8, 10], [15, 18]]'),
    teach('Why sort by end for scheduling', '''
        Finishing earliest leaves the most room for the rest: a classic greedy proof by exchange argument.
    '''),
    sread('Most track sessions', [
        line('sessions = [(9, 11), (10, 12), (11, 13), (12, 14)]', ''),
        line('taken, end = 0, float("-inf")', ''),
        line('for s, e in sorted(sessions, key=lambda x: x[1]):', ''),
        line('    if s >= end: taken += 1; end = e', ''),
        line('print(taken)', '', ('How many sessions?', ['2', '4'], 0, '')),
    ], output='2'),
    quiz(
        ('Sort by what to merge intervals?', ['Start', 'Length'], 0, ''),
        ('Sort by what for max non-overlapping?', ['End', 'Start'], 0, ''),
    ),
    typealong('Insert a booking', '''
        ```
        [[1, 2], [3, 10], [12, 16]]
        ```
    ''', ['int.intervals'], [
        walk('Add the new booking to the list and sort', '', '', 'bookings = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]\nnew = [4, 8]\niv = sorted(bookings + [new])', '', [pattern('sort', r'sorted\(bookings\s*\+\s*\[new\]\)', 'Combine and sort.')]),
        walk('Merge overlaps', '', '', 'merged = [iv[0]]\nfor s, e in iv[1:]:\n    if s <= merged[-1][1]:\n        merged[-1][1] = max(merged[-1][1], e)\n    else:\n        merged.append([s, e])\nprint(merged)', '', [out('insert', '[[1, 2], [3, 10], [12, 16]]')]),
    ]),
    assignment('Remove to stop overlaps', '''
        Print the minimum number of intervals to remove from `[[1, 2], [2, 3], [3, 4], [1, 3]]` so none overlap: `1` (total minus the max non-overlapping count).
    ''', ['Prints `1`'],
        'iv = [[1, 2], [2, 3], [3, 4], [1, 3]]\nkept, end = 0, float("-inf")\nfor s, e in sorted(iv, key=lambda x: x[1]):\n    if s >= end:\n        kept += 1\n        end = e\nprint(len(iv) - kept)', ['int.intervals'],
        [out('Prints `1`', '1')], ['Schedule greedily by end.']),
], [('How do you merge overlapping intervals?', 'Sort by start, then extend or append as you sweep.')])

lesson(3, 'Reach and balance', 15, ['int.reach'], [
    teach('Track the frontier', '''
        **Jump game**: each value is the max jump from there. Track the farthest index reachable so far; if you ever stand beyond it, you're stuck. One pass, O(1) space.

        **Gas station**: if total gas ≥ total cost, a solution exists; start after the last point where the running tank went negative.
    '''),
    sread('Can reach the end?', [
        line('def can_jump(nums):', ''),
        line('    far = 0', ''),
        line('    for i, x in enumerate(nums):', ''),
        line('        if i > far: return False', ''),
        line('        far = max(far, i + x)', ''),
        line('    return True', ''),
        line('print(can_jump([2, 3, 1, 1, 4]), can_jump([3, 2, 1, 0, 4]))', '', ('Second result?', ['False', 'True'], 0, 'Stuck at the 0.')),
    ], output='True False'),
    teach('Restart when negative', '''
        A running balance that drops below zero means no start point up to here works; reset the start to the next index.
    '''),
    sread('Gas station', [
        line('gas, cost = [1, 2, 3, 4, 5], [3, 4, 5, 1, 2]', ''),
        line('start = tank = 0', ''),
        line('for i in range(len(gas)):', ''),
        line('    tank += gas[i] - cost[i]', ''),
        line('    if tank < 0: start, tank = i + 1, 0', ''),
        line('print(start if sum(gas) >= sum(cost) else -1)', '', ('Start station?', ['3', '0'], 0, '')),
    ], output='3'),
    quiz(
        ('What does the jump-game scan track?', ['The farthest reachable index', 'The number of jumps'], 0, ''),
        ('Gas station has a solution when?', ['Total gas ≥ total cost', 'gas[0] > cost[0]'], 0, ''),
    ),
    typealong('Minimum jumps', '''
        ```
        jumps: 2
        ```
    ''', ['int.reach', 'int.greedy'], [
        walk('Set up the BFS-like greedy window', '', '', 'nums = [2, 3, 1, 1, 4]\njumps = end = far = 0', '`end` is the edge of the current jump\'s reach.', [pattern('init', r'jumps\s*=\s*end\s*=\s*far\s*=\s*0', 'Initialise.')]),
        walk('Expand the reach; jump when you hit the window edge', '', '', 'for i in range(len(nums) - 1):\n    far = max(far, i + nums[i])\n    if i == end:\n        jumps += 1\n        end = far\nprint("jumps:", jumps)', '', [out('jumps', 'jumps: 2')]),
    ]),
    assignment('Lemonade change', '''
        Customers pay with `[5, 5, 5, 10, 20]` for a $5 lemonade. Give change greedily (prefer a $10 + $5 for a $20). Print whether everyone gets change: `True`.
    ''', ['Prints `True`'],
        'fives = tens = 0\nok = True\nfor bill in [5, 5, 5, 10, 20]:\n    if bill == 5:\n        fives += 1\n    elif bill == 10:\n        if fives == 0:\n            ok = False\n            break\n        fives -= 1\n        tens += 1\n    else:\n        if tens and fives:\n            tens -= 1\n            fives -= 1\n        elif fives >= 3:\n            fives -= 3\n        else:\n            ok = False\n            break\nprint(ok)', ['int.reach'],
        [out('Prints `True`', 'True')], ['Keep $5 bills when you can.']),
], [('How does the jump game avoid exploring all paths?', 'It only tracks the farthest reachable index.')])
