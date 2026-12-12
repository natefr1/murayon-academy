# CS Module 21: computational complexity.
MOD[0] = 'cs-m21'

CONCEPTS.update({
    'cs.pnp': 'P, NP and verification',
    'cs.reductions': 'reductions and NP-completeness',
    'cs.approx': 'approximation and heuristics',
})

lesson(1, 'P and NP', 15, ['cs.pnp'], [
    teach('Easy to check, hard to find?', '''
        - **P**: problems solvable in polynomial time (sorting, shortest paths)
        - **NP**: problems whose **solutions can be verified** in polynomial time (Sudoku, subset sum, scheduling)

        Every P problem is in NP. Whether P = NP is the most famous open question in computer science; most believe P ≠ NP, and modern cryptography depends on some problems being hard.
    '''),
    pread('Verifying is fast', [
        line('nums, target = [3, 34, 4, 12, 5, 2], 9', ''),
        line('certificate = [4, 5]', 'Someone claims these sum to 9.'),
        line('print(sum(certificate) == target and all(c in nums for c in certificate))', 'Checking takes O(n).', ('Is checking fast?', ['Yes', 'No'], 0, '')),
    ]),
    teach('Finding is exponential (as far as we know)', '''
        Brute-force subset sum tries 2ⁿ subsets: 2⁶⁰ is over a quintillion.
    '''),
    pread('Search space', [
        line('for n in (10, 30, 60): print(n, 2 ** n)', '', ('Feasible at n = 60?', ['No', 'Yes'], 0, '')),
    ]),
    quiz(
        ('NP means?', ['Solutions are verifiable in polynomial time', 'Not polynomial'], 0, ''),
        ('Is P = NP known?', ['No, it is open', 'Yes, they are equal'], 0, ''),
    ),
    typealong('Brute force vs verify', '''
        ```
        ```
    ''', ['cs.pnp'], pwalks('', [
        ('Find a subset by brute force, counting tries', '', 'from itertools import combinations\nnums, target = [8, 6, 7, 5, 3, 10, 9], 15\ntries = 0\nanswer = None\nfor k in range(1, len(nums) + 1):\n    for combo in combinations(nums, k):\n        tries += 1\n        if sum(combo) == target:\n            answer = combo\n            break\n    if answer:\n        break\nprint("found", answer, "after", tries, "tries")', ''),
        ('Verifying the answer is one sum', '', 'print("verified:", sum(answer) == target)', ''),
    ])),
    passign('Verify a colouring', '''
        Check that the colouring `{"A": 1, "B": 2, "C": 1}` is valid for edges `[("A", "B"), ("B", "C")]` (adjacent vertices differ) and print the result.
    ''', 'Prints True', 'colour = {"A": 1, "B": 2, "C": 1}\nedges = [("A", "B"), ("B", "C")]\nprint(all(colour[a] != colour[b] for a, b in edges))', ['cs.pnp'], ['Check every edge.']),
], [('What makes a problem NP?', 'A proposed solution can be checked in polynomial time.')])

lesson(2, 'Reductions', 15, ['cs.reductions'], [
    teach('If you can solve B, you can solve A', '''
        A **reduction** transforms problem A into problem B efficiently, so a solver for B solves A. That shows B is at least as hard as A.

        **NP-complete** problems are in NP and every NP problem reduces to them (SAT, 3-colouring, traveling salesman decision, subset sum, Sudoku in general). A fast algorithm for one would give fast algorithms for all.

        Recognising NP-completeness tells you to stop searching for a perfect fast algorithm and use exponential search for small inputs, approximation, or heuristics.
    '''),
    pread('Reduction: partition → subset sum', [
        line('def subset_sum(nums, t):', ''),
        line('    reach = {0}', ''),
        line('    for x in nums: reach |= {r + x for r in reach}', ''),
        line('    return t in reach', ''),
        line('def partition(nums):', 'Can nums split into two equal halves?'),
        line('    s = sum(nums)', ''),
        line('    return s % 2 == 0 and subset_sum(nums, s // 2)', 'Reduce to subset sum.'),
        line('print(partition([1, 5, 11, 5]), partition([1, 2, 5]))', ''),
    ]),
    teach('SAT', '''
        Boolean satisfiability: is there an assignment making a formula true? The first problem proved NP-complete (Cook-Levin), and SAT solvers are surprisingly good in practice.
    '''),
    pread('Brute-force SAT', [
        line('from itertools import product', ''),
        line('clauses = [(1, -2), (-1, 3), (2, 3)]', '(x1 or not x2) and (not x1 or x3) and (x2 or x3)'),
        line('sat = [bits for bits in product([False, True], repeat=3) if all(any(bits[abs(l) - 1] == (l > 0) for l in c) for c in clauses)]', ''),
        line('print(len(sat), sat[0])', ''),
    ]),
    quiz(
        ('Reducing A to B shows?', ['B is at least as hard as A', 'A is harder than B'], 0, ''),
        ('First NP-complete problem?', ['SAT', 'Sorting'], 0, ''),
    ),
    typealong('Reduce 2-colouring to bipartite check', '''
        ```
        ```
    ''', ['cs.reductions', 'cs.pnp'], pwalks('', [
        ('2-colouring is "is the graph bipartite?": BFS colouring', '', 'from collections import deque\n\ndef two_colour(g):\n    colour = {}\n    for s in g:\n        if s in colour:\n            continue\n        colour[s] = 0\n        q = deque([s])\n        while q:\n            u = q.popleft()\n            for v in g[u]:\n                if v not in colour:\n                    colour[v] = 1 - colour[u]\n                    q.append(v)\n                elif colour[v] == colour[u]:\n                    return None\n    return colour\n\nprint(two_colour({1: [2], 2: [1, 3], 3: [2]}))', '2-colouring is in P; 3-colouring is NP-complete.'),
        ('A triangle cannot be 2-coloured', '', 'print(two_colour({1: [2, 3], 2: [1, 3], 3: [1, 2]}))', ''),
    ])),
    passign('Partition', '''
        Use the partition-via-subset-sum reduction to print whether `[3, 1, 1, 2, 2, 1]` can be split into two equal-sum halves.
    ''', 'Prints True', 'def subset_sum(nums, t):\n    reach = {0}\n    for x in nums:\n        reach |= {r + x for r in reach}\n    return t in reach\n\nnums = [3, 1, 1, 2, 2, 1]\ns = sum(nums)\nprint(s % 2 == 0 and subset_sum(nums, s // 2))', ['cs.reductions'], ['Target is half the sum.']),
], [('What does NP-complete mean?', 'In NP, and every NP problem reduces to it.')])

lesson(3, 'Approximation and heuristics', 15, ['cs.approx'], [
    teach('Good enough, fast', '''
        For NP-hard optimisation problems:

        - **approximation algorithms** guarantee a ratio: vertex cover by taking both ends of uncovered edges is within 2× optimal
        - **heuristics**: nearest-neighbour for the traveling salesman, local search, simulated annealing (no guarantee, often good)
        - **exact for small n**: brute force or DP up to ~20-30 items

        Always compare a heuristic against the exact answer on small cases.
    '''),
    pread('2-approximate vertex cover', [
        line('edges = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]', ''),
        line('cover = set()', ''),
        line('for u, v in edges:', ''),
        line('    if u not in cover and v not in cover: cover |= {u, v}', ''),
        line('print(sorted(cover))', 'Optimal is {1, 4} (size 2).', ('Within 2× optimal?', ['Yes', 'No'], 0, '')),
    ]),
    teach('Nearest neighbour TSP', '''
        Always drive to the closest unvisited city. Fast, usually 20-25% above optimal.
    '''),
    pread('Heuristic vs exact', [
        line('from itertools import permutations', ''),
        line('import math', ''),
        line('pts = {"A": (0, 0), "B": (0, 3), "C": (4, 3), "D": (4, 0), "E": (2, 5)}', ''),
        line('d = lambda a, b: math.dist(pts[a], pts[b])', ''),
        line('tour_len = lambda t: sum(d(t[i], t[(i + 1) % len(t)]) for i in range(len(t)))', ''),
        line('tour, left = ["A"], set(pts) - {"A"}', ''),
        line('while left: nxt = min(left, key=lambda c: d(tour[-1], c)); tour.append(nxt); left.remove(nxt)', ''),
        line('best = min(tour_len(("A",) + p) for p in permutations("BCDE"))', ''),
        line('print(round(tour_len(tour), 2), round(best, 2))', '', ('Is the heuristic optimal here?', ['Check the two numbers', 'Always'], 0, '')),
    ]),
    quiz(
        ('What does an approximation algorithm guarantee?', ['A bound relative to optimal', 'The optimal answer'], 0, ''),
        ('How should you evaluate a heuristic?', ['Compare with exact answers on small cases', 'Trust it'], 0, ''),
    ),
    typealong('Greedy set cover', '''
        ```
        ```
    ''', ['cs.approx', 'cs.reductions'], pwalks('', [
        ('Garage services each mechanic can do', '', 'universe = {"oil", "brakes", "tune", "tyres", "wiring", "paint"}\nskills = {\n    "Ava": {"oil", "brakes", "tyres"},\n    "Sam": {"tune", "wiring"},\n    "Leo": {"brakes", "paint", "wiring"},\n    "Mia": {"oil", "tune"},\n}\nprint(len(universe), "services")', ''),
        ('Greedy: hire whoever covers the most uncovered services', 'Greedy set cover is within a ln(n) factor of optimal.', 'left, team = set(universe), []\nwhile left:\n    best = max(skills, key=lambda m: len(skills[m] & left))\n    team.append(best)\n    left -= skills[best]\nprint("team:", team)', ''),
    ])),
    passign('Nearest neighbour order', '''
        From city 0 with distances `D = [[0, 2, 9, 10], [2, 0, 6, 4], [9, 6, 0, 3], [10, 4, 3, 0]]`, build the nearest-neighbour tour and print it.
    ''', 'Prints [0, 1, 3, 2]', 'D = [[0, 2, 9, 10], [2, 0, 6, 4], [9, 6, 0, 3], [10, 4, 3, 0]]\ntour, left = [0], {1, 2, 3}\nwhile left:\n    nxt = min(left, key=lambda c: D[tour[-1]][c])\n    tour.append(nxt)\n    left.remove(nxt)\nprint(tour)', ['cs.approx'], ['Always go to the closest unvisited city.']),
], [('How do you handle NP-hard problems in practice?', 'Exact methods for small inputs, approximation algorithms, or heuristics.')])
