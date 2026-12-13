# MATH320 Optimization and Operations Research.

M('m320-m01', {'m320.formulation': 'formulating optimization problems', 'm320.lp-graphical': 'linear programming and the feasible region', 'm320.simplex': 'the simplex idea'})

L('Formulating problems', 18, ['m320.formulation'], [
    ('Decision, objective, constraints', '''
        Every optimization problem has:

        - **Decision variables**: what you choose (units to make, route, sizes)
        - **Objective**: what to maximise or minimise (profit, cost, time, weight)
        - **Constraints**: limits (capacity, budget, physics, safety)

        Writing these down precisely is most of the work; solving is often the easy part. A vague goal ("make it better") can't be optimised.
    ''', 'A workshop plan as data', '''
        products = {"bracket": {"profit": 12, "machine_h": 1, "labour_h": 2}, "housing": {"profit": 20, "machine_h": 3, "labour_h": 1}}
        limits = {"machine_h": 60, "labour_h": 50}
        plan = {"bracket": 18, "housing": 14}
        use = {r: sum(plan[p] * products[p][r] for p in plan) for r in limits}
        print(use, all(use[r] <= limits[r] for r in limits), sum(plan[p] * products[p]["profit"] for p in plan))
    '''),
    ('Hidden constraints', '''
        Real constraints often hide: non-negativity, integer quantities, minimum batch sizes, logical rules ("if we build A we must also build B"). Missing one gives an optimum that can't be used.

        Check every answer against reality before trusting it.
    ''', 'Brute-force check of a small problem', '''
        best = max((12 * b + 20 * h, b, h) for b in range(0, 61) for h in range(0, 61) if b + 3 * h <= 60 and 2 * b + h <= 50)
        print(best)
    ''')],
    [P('Profit of 18 brackets and 14 housings', 496, '12·18 + 20·14.', unit='$'),
     P('Machine hours used by that plan', 60, '18 + 42.', unit='h'),
     P('Labour hours used', 50, '36 + 14.', unit='h')],
    [('The three parts of an optimization model are...', ['variables, objective, constraints', 'inputs, outputs, code'], 0, ''),
     ('Forgetting a constraint leads to...', ['an optimum you cannot use', 'a more accurate answer'], 0, '')],
    ('Feasibility checker', [
        ('Constraints as (coefficients, limit) pairs', 'cons = [((1, 3), 60), ((2, 1), 50)]\nfeasible = lambda x: all(sum(a * v for a, v in zip(c, x)) <= lim for c, lim in cons) and all(v >= 0 for v in x)'),
        ('Check several candidate plans', 'for plan in [(18, 14), (25, 0), (20, 15), (0, 20)]:\n    print(plan, feasible(plan), 12 * plan[0] + 20 * plan[1])')]),
    ('Diet problem', '''
        Food A costs $2 with 3 g protein; food B costs $3 with 5 g protein. Need ≥ 30 g. Print the cheapest integer plan (cost, a, b) by brute force over 0..15 each.
    ''', 'print(min((2 * a + 3 * b, a, b) for a in range(16) for b in range(16) if 3 * a + 5 * b >= 30))', 'Search all combinations.'),
    ('Parts of an optimization model?', 'Decision variables, an objective to optimise, and constraints.'))

L('Linear programming', 20, ['m320.lp-graphical'], [
    ('Straight-line models', '''
        A **linear program**: linear objective, linear constraints, continuous variables.

        The feasible region is a convex polygon (polytope). The optimum is always at a **corner** (vertex), so you only need to check corners.

        Maximise 12x + 20y subject to x + 3y ≤ 60, 2x + y ≤ 50, x, y ≥ 0: corners (0, 0), (25, 0), (0, 20), (18, 14); best is (18, 14) with 496.
    ''', 'Evaluating every corner', '''
        from itertools import combinations
        lines = [(1, 3, 60), (2, 1, 50), (1, 0, 0), (0, 1, 0)]  ## a·x + b·y = c
        corners = []
        for (a1, b1, c1), (a2, b2, c2) in combinations(lines, 2):
            d = a1 * b2 - a2 * b1
            if d:
                x, y = (c1 * b2 - c2 * b1) / d, (a1 * c2 - a2 * c1) / d
                if x >= -1e-9 and y >= -1e-9 and x + 3 * y <= 60 + 1e-9 and 2 * x + y <= 50 + 1e-9:
                    corners.append((round(12 * x + 20 * y, 6), x, y))
        print(sorted(corners)[-1], len(corners))
    '''),
    ('Shadow prices', '''
        How much would one more hour of machine time be worth? Re-solve with 61 hours: the objective rises by the **shadow price**. Resources with zero shadow price aren't binding: buying more is pointless.
    ''', 'Shadow price by re-solving', '''
        def best(machine, labour):
            return max(12 * x / 10 + 20 * y / 10 for x in range(0, 601) for y in range(0, 301) if x / 10 + 3 * y / 10 <= machine and 2 * x / 10 + y / 10 <= labour)
        print(round(best(61, 50) - best(60, 50), 3), round(best(60, 51) - best(60, 50), 3))
    ''')],
    [P('Objective at corner (25, 0) for 12x + 20y', 300, '12·25.'),
     P('Objective at corner (0, 20)', 400, '20·20.'),
     P('Optimal objective of the workshop LP', 496, 'Corner (18, 14).')],
    [('A linear program’s optimum lies at...', ['a corner of the feasible region', 'the centre'], 0, ''),
     ('A zero shadow price means the constraint...', ['is not binding', 'is the most important'], 0, '')],
    ('Two-variable LP solver', [
        ('Intersect all constraint pairs and keep feasible corners', 'from itertools import combinations\ndef solve_lp(obj, cons):\n    lines = cons + [((1, 0), 0), ((0, 1), 0)]\n    feas = lambda x, y: x >= -1e-9 and y >= -1e-9 and all(a * x + b * y <= c + 1e-9 for (a, b), c in cons)\n    best = None\n    for ((a1, b1), c1), ((a2, b2), c2) in combinations(lines, 2):\n        d = a1 * b2 - a2 * b1\n        if d:\n            x, y = (c1 * b2 - c2 * b1) / d, (a1 * c2 - a2 * c1) / d\n            if feas(x, y):\n                v = obj[0] * x + obj[1] * y\n                if best is None or v > best[0]:\n                    best = (round(v, 6), round(x, 6), round(y, 6))\n    return best'),
        ('Solve the workshop problem and a variant', 'print(solve_lp((12, 20), [((1, 3), 60), ((2, 1), 50)]))\nprint(solve_lp((30, 20), [((1, 3), 60), ((2, 1), 50)]))')]),
    ('Corner check', '''
        Maximise 3x + 2y subject to x + y ≤ 4, x + 3y ≤ 6, x, y ≥ 0. Print the best value among corners (0,0), (4,0), (0,2), (3,1).
    ''', 'print(max(3 * x + 2 * y for x, y in [(0, 0), (4, 0), (0, 2), (3, 1)]))', 'Evaluate each corner.'),
    ('Why check only corners in an LP?', 'A linear objective over a convex polygon is maximised at a vertex.'))

L('The simplex idea', 18, ['m320.simplex'], [
    ('Walking along edges', '''
        In many dimensions there are too many corners to list. The **simplex method** starts at a corner and moves along an edge to a better neighbouring corner, stopping when no neighbour improves.

        In practice it's fast; production solvers (and interior-point methods) handle millions of variables in airline scheduling, logistics and energy markets.

        Slack variables turn inequalities into equalities: x + 3y + s₁ = 60, s₁ ≥ 0.
    ''', 'A tiny simplex tableau', '''
        from fractions import Fraction as F
        ## max 12x + 20y; x + 3y + s1 = 60; 2x + y + s2 = 50
        T = [[F(1), F(3), F(1), F(0), F(60)], [F(2), F(1), F(0), F(1), F(50)], [F(-12), F(-20), F(0), F(0), F(0)]]
        basis = [2, 3]
        while min(T[-1][:-1]) < 0:
            col = min(range(4), key=lambda j: T[-1][j])
            ratios = [(T[i][-1] / T[i][col], i) for i in range(2) if T[i][col] > 0]
            _, row = min(ratios)
            p = T[row][col]
            T[row] = [v / p for v in T[row]]
            for i in range(3):
                if i != row:
                    f = T[i][col]
                    T[i] = [a - f * b for a, b in zip(T[i], T[row])]
            basis[row] = col
        print(T[-1][-1], {basis[i]: T[i][-1] for i in range(2)})
    '''),
    ('Duality', '''
        Every LP has a **dual**: the original's shadow prices solve it, and both have the same optimal value. Duality gives certificates of optimality and the economic prices of resources.
    ''', 'Checking dual feasibility', '''
        y1, y2 = 5.6, 3.2  ## shadow prices of machine and labour hours
        print(round(60 * y1 + 50 * y2, 6), y1 + 2 * y2 >= 12 - 1e-9, 3 * y1 + y2 >= 20 - 1e-9)
    ''')],
    [P('Slack in x + 3y ≤ 60 at (18, 14)', 0, '60 − 60.'),
     P('Dual objective 60·5.6 + 50·3.2', 496, 'Equals the primal optimum.'),
     P('Slack variables needed for 2 inequalities', 2, 'One each.')],
    [('The simplex method moves...', ['between neighbouring corners', 'through the interior randomly'], 0, ''),
     ('At the optimum, primal and dual objectives are...', ['equal', 'unrelated'], 0, '')],
    ('Ratio test', [
        ('Entering column and constraint rows', 'rows = [(1, 60), (2, 50), (0.5, 40)]  # (column coefficient, right-hand side)'),
        ('Which row leaves (smallest positive ratio)?', 'ratios = [(rhs / a, i) for i, (a, rhs) in enumerate(rows) if a > 0]\nprint(min(ratios))')]),
    ('Slack values', '''
        At plan (20, 10) for constraints x + 3y ≤ 60 and 2x + y ≤ 50, print the two slacks.
    ''', 'x, y = 20, 10\nprint(60 - (x + 3 * y), 50 - (2 * x + y))', 'Limit minus usage.'),
    ('Simplex method?', 'Move from corner to better neighbouring corner along edges until none improves.'))

M('m320-m02', {'m320.integer': 'integer programming', 'm320.knapsack': 'the knapsack problem and dynamic programming', 'm320.scheduling': 'scheduling'})

L('Integer programming', 18, ['m320.integer'], [
    ('Whole-number decisions', '''
        Many decisions are integers (trucks, machines) or yes/no (build the depot or not: a 0/1 variable). Integer programs are much harder than LPs: rounding the LP answer can be infeasible or far from optimal.

        **Branch and bound**: solve the LP relaxation; if a variable is fractional, branch (x ≤ 3 or x ≥ 4) and prune branches whose relaxation can't beat the best integer answer found.
    ''', 'Rounding can fail', '''
        ## max 5x + 4y, 6x + 4y ≤ 24, x + 2y ≤ 6
        best = max((5 * x + 4 * y, x, y) for x in range(10) for y in range(10) if 6 * x + 4 * y <= 24 and x + 2 * y <= 6)
        lp = (3.0, 1.5)  ## continuous optimum
        rounded = (3, 2)
        print(best, 6 * rounded[0] + 4 * rounded[1] <= 24 and rounded[0] + 2 * rounded[1] <= 6)
    '''),
    ('Logical constraints with 0/1 variables', '''
        Build depot d (0/1) with fixed cost: shipments x ≤ M·d (can only ship if built). "At most 2 of these 5 projects": Σ yᵢ ≤ 2. "If A then B": y_A ≤ y_B.
    ''', 'Choosing projects', '''
        from itertools import product
        cost = [4, 3, 5, 2, 6]
        value = [9, 5, 11, 4, 12]
        best = max((sum(v * c for v, c in zip(value, ch)), ch) for ch in product((0, 1), repeat=5) if sum(c * k for c, k in zip(cost, ch)) <= 11 and ch[0] <= ch[2])
        print(best)
    ''')],
    [P('LP optimum value 5·3 + 4·1.5', 21, 'Continuous corner.'),
     P('Integer optimum of max 5x + 4y, 6x + 4y ≤ 24, x + 2y ≤ 6', 20, 'Search integers: (4, 0).'),
     P('Number of 0/1 combinations for 5 projects', 32, '2⁵.')],
    [('Rounding an LP solution...', ['may be infeasible or poor', 'is always optimal'], 0, ''),
     ('"If A then B" with 0/1 variables is...', ['y_A ≤ y_B', 'y_A + y_B = 1'], 0, '')],
    ('Branch and bound', [
        ('Bound: the LP relaxation value of a knapsack (greedy fractional)', 'items = [(9, 4), (5, 3), (11, 5), (4, 2), (12, 6)]  # (value, weight)\ncap = 11\ndef bound(i, w, v):\n    for val, wt in sorted(items[i:], key=lambda t: -t[0] / t[1]):\n        if w + wt <= cap:\n            w, v = w + wt, v + val\n        else:\n            return v + val * (cap - w) / wt\n    return v'),
        ('Depth-first search with pruning', 'best = [0]\ndef search(i, w, v):\n    if w > cap:\n        return\n    best[0] = max(best[0], v)\n    if i == len(items) or bound(i, w, v) <= best[0]:\n        return\n    search(i + 1, w + items[i][1], v + items[i][0])\n    search(i + 1, w, v)\nsearch(0, 0, 0)\nprint(best[0])')]),
    ('Trucks', '''
        Ship 47 tonnes using trucks of 10 t ($300) and 4 t ($140). Print the cheapest (cost, big, small) by brute force over 0..10 of each.
    ''', 'print(min((300 * a + 140 * b, a, b) for a in range(11) for b in range(11) if 10 * a + 4 * b >= 47))', 'Integer search.'),
    ('Why are integer programs harder?', 'The optimum need not be at an LP corner, and rounding can be infeasible or poor; search like branch and bound is needed.'))

L('Knapsack and dynamic programming', 20, ['m320.knapsack'], [
    ('Packing the most value', '''
        Items with weight wᵢ and value vᵢ; capacity W; maximise value.

        **Dynamic programming**: best[w] = max over items of best[w − wᵢ] + vᵢ (each item once: loop capacities downward). Cost O(nW) instead of 2ⁿ.

        Same structure: budget allocation, cutting stock, choosing features for a release.
    ''', '0/1 knapsack by DP', '''
        items = [(60, 10), (100, 20), (120, 30)]  ## (value, weight)
        W = 50
        best = [0] * (W + 1)
        for v, w in items:
            for c in range(W, w - 1, -1):
                best[c] = max(best[c], best[c - w] + v)
        print(best[W])
    '''),
    ('Greedy is not enough', '''
        Taking items by value/weight ratio is optimal for the **fractional** knapsack but can fail for 0/1. In the example, greedy takes the 60 and 100 items (160) while the optimum is 100 + 120 = 220.
    ''', 'Greedy vs optimal', '''
        items = [(60, 10), (100, 20), (120, 30)]
        W, total, used = 50, 0, 0
        for v, w in sorted(items, key=lambda t: -t[0] / t[1]):
            if used + w <= W:
                used += w
                total += v
        print(total)
    ''')],
    [P('Knapsack optimum for (60,10), (100,20), (120,30), W = 50', 220, 'Take the last two.'),
     P('Greedy-by-ratio value for the same problem', 160, '60 + 100.'),
     P('DP table size for 3 items and W = 50 (capacities 0..50)', 51, 'W + 1 entries.')],
    [('Dynamic programming works by...', ['reusing solutions to subproblems', 'trying random choices'], 0, ''),
     ('Greedy by value/weight is optimal for...', ['the fractional knapsack', 'the 0/1 knapsack'], 0, '')],
    ('Recover the chosen items', [
        ('DP with a 2D table', 'items = [(60, 10), (100, 20), (120, 30), (30, 5)]\nW = 50\nn = len(items)\nT = [[0] * (W + 1) for _ in range(n + 1)]\nfor i, (v, w) in enumerate(items, 1):\n    for c in range(W + 1):\n        T[i][c] = T[i - 1][c]\n        if w <= c:\n            T[i][c] = max(T[i][c], T[i - 1][c - w] + v)'),
        ('Trace back which items were used', 'c, chosen = W, []\nfor i in range(n, 0, -1):\n    if T[i][c] != T[i - 1][c]:\n        chosen.append(i - 1)\n        c -= items[i - 1][1]\nprint(T[n][W], sorted(chosen))')]),
    ('Budget allocation', '''
        Projects (value, cost): (7, 3), (9, 4), (5, 2), (12, 6). Budget 9. Print the best total value using DP.
    ''', 'items = [(7, 3), (9, 4), (5, 2), (12, 6)]\nbest = [0] * 10\nfor v, w in items:\n    for c in range(9, w - 1, -1):\n        best[c] = max(best[c], best[c - w] + v)\nprint(best[9])', 'Loop capacities downward.'),
    ('Dynamic programming?', 'Solve a problem by combining optimal solutions of smaller overlapping subproblems.'))

L('Scheduling', 20, ['m320.scheduling'], [
    ('Ordering work', '''
        Classic results:

        - One machine, minimise average completion time: **shortest processing time first** (SPT)
        - One machine, minimise maximum lateness: **earliest due date first** (EDD)
        - Two machines in sequence (flow shop): **Johnson's rule**

        Projects with dependencies: the **critical path** (longest chain) sets the minimum duration; delaying any critical task delays everything.
    ''', 'SPT vs other orders', '''
        jobs = {"A": 7, "B": 2, "C": 5, "D": 1}
        def avg_completion(order):
            t, total = 0, 0
            for j in order:
                t += jobs[j]
                total += t
            return total / len(order)
        print(avg_completion("ABCD"), avg_completion(sorted(jobs, key=jobs.get)))
    '''),
    ('Critical path', '''
        Forward pass: earliest start = max over predecessors of their earliest finish. The project length is the largest finish. Tasks with zero slack form the critical path.
    ''', 'Critical path of a small project', '''
        tasks = {"design": (5, []), "order parts": (8, ["design"]), "build frame": (6, ["design"]), "assemble": (4, ["order parts", "build frame"]), "test": (3, ["assemble"])}
        finish = {}
        for name, (dur, pre) in tasks.items():  ## listed in dependency order
            finish[name] = max((finish[p] for p in pre), default=0) + dur
        print(finish["test"], finish)
    ''')],
    [P('Average completion time with SPT for jobs 7, 2, 5, 1', 7, 'Order 1, 2, 5, 7: completions 1, 3, 8, 15.'),
     P('Project length of the example', 20, '5 + 8 + 4 + 3.'),
     P('Slack of "build frame" (two branches: 8 vs 6)', 2, '8 − 6.')],
    [('To minimise average completion time on one machine...', ['do the shortest jobs first', 'do the longest first'], 0, ''),
     ('Delaying a critical-path task...', ['delays the whole project', 'never matters'], 0, '')],
    ("Johnson's rule", [
        ('Two-machine flow shop: jobs with (machine 1, machine 2) times', 'jobs = {"A": (3, 6), "B": (5, 2), "C": (1, 2), "D": (6, 6), "E": (7, 5)}\nfront = sorted([j for j, (a, b) in jobs.items() if a < b], key=lambda j: jobs[j][0])\nback = sorted([j for j, (a, b) in jobs.items() if a >= b], key=lambda j: -jobs[j][1])\norder = front + back'),
        ('Makespan of Johnson order', 't1 = t2 = 0\nfor j in order:\n    t1 += jobs[j][0]\n    t2 = max(t2, t1) + jobs[j][1]\nprint(order, t2)')]),
    ('EDD lateness', '''
        Jobs (time, due): A (4, 6), B (2, 3), C (3, 12), D (5, 9). Schedule by earliest due date and print the maximum lateness (completion − due, at least 0).
    ''', 'jobs = [("A", 4, 6), ("B", 2, 3), ("C", 3, 12), ("D", 5, 9)]\nt, worst = 0, 0\nfor name, p, d in sorted(jobs, key=lambda j: j[2]):\n    t += p\n    worst = max(worst, t - d)\nprint(worst)', 'Sort by due date.'),
    ('Critical path?', 'The longest chain of dependent tasks; it sets the minimum project duration.'))

M('m320-m03', {'m320.nonlinear': 'nonlinear optimization', 'm320.constrained': 'constraints and penalty methods', 'm320.convexity': 'convexity and local versus global optima'})

L('Nonlinear optimization', 18, ['m320.nonlinear'], [
    ('Curved objectives', '''
        Most engineering objectives are nonlinear: drag, material use, efficiency. Methods (from MATH310):

        - Gradient descent and its variants
        - Newton/quasi-Newton (use curvature)
        - **Derivative-free** (Nelder-Mead, golden section) when gradients are unavailable or noisy, e.g. when each evaluation is a simulation or an experiment
    ''', 'Golden-section search on a noisy-free 1D problem', '''
        import math
        f = lambda r: 2 * math.pi * r * r + 2000 / r  ## can surface area for 1 L
        a, b = 1.0, 20.0
        g = (math.sqrt(5) - 1) / 2
        for _ in range(80):
            c, d = b - g * (b - a), a + g * (b - a)
            a, b = (a, d) if f(c) < f(d) else (c, b)
        r = (a + b) / 2
        print(round(r, 4), round((500 / math.pi) ** (1 / 3), 4))
    '''),
    ('Nelder-Mead', '''
        A simplex of n + 1 points in n dimensions reflects, expands and contracts toward lower values, using only function values. Robust and simple; slow in many dimensions.
    ''', 'Coordinate search', '''
        f = lambda x, y: (x - 3) ** 2 + 2 * (y + 1) ** 2 + 0.5 * x * y
        x, y, step = 0.0, 0.0, 1.0
        while step > 1e-8:
            moved = False
            for dx, dy in ((step, 0), (-step, 0), (0, step), (0, -step)):
                if f(x + dx, y + dy) < f(x, y):
                    x, y, moved = x + dx, y + dy, True
            if not moved:
                step /= 2
        print(round(x, 5), round(y, 5), round(f(x, y), 6))
    ''')],
    [P('Optimal can radius (cm, four decimals) for 1 L', '(500/math.pi)**(1/3)', 'r = (V/2π)^{1/3}.', tol=0.0001, unit='cm'),
     P('Golden ratio factor (four decimals) used per step', '(math.sqrt(5)-1)/2', '0.618.', tol=0.0001),
     P('Points in a Nelder-Mead simplex for 3 variables', 4, 'n + 1.')],
    [('Derivative-free methods suit...', ['simulations or experiments without gradients', 'only linear problems'], 0, ''),
     ('Golden-section search requires the function to be...', ['unimodal on the interval', 'linear'], 0, '')],
    ('Nelder-Mead in 2D', [
        ('A compact Nelder-Mead', 'def nelder_mead(f, pts, iters=300):\n    for _ in range(iters):\n        pts.sort(key=lambda p: f(*p))\n        best, mid, worst = pts\n        c = [(best[i] + mid[i]) / 2 for i in range(2)]\n        r = [c[i] + (c[i] - worst[i]) for i in range(2)]\n        if f(*r) < f(*best):\n            e = [c[i] + 2 * (c[i] - worst[i]) for i in range(2)]\n            pts[2] = e if f(*e) < f(*r) else r\n        elif f(*r) < f(*mid):\n            pts[2] = r\n        else:\n            k = [c[i] + 0.5 * (worst[i] - c[i]) for i in range(2)]\n            if f(*k) < f(*worst):\n                pts[2] = k\n            else:\n                pts[1] = [(best[i] + mid[i]) / 2 for i in range(2)]\n                pts[2] = [(best[i] + worst[i]) / 2 for i in range(2)]\n    return min(pts, key=lambda p: f(*p))'),
        ('Minimise the Rosenbrock function', 'p = nelder_mead(lambda x, y: (1 - x) ** 2 + 100 * (y - x * x) ** 2, [[-1.2, 1.0], [-1.0, 1.2], [-0.8, 0.9]], 2000)\nprint([round(v, 3) for v in p])')]),
    ('Fence problem', '''
        A rectangular pen against a wall uses 100 m of fence on three sides: area x(100 − 2x). Print the best x and the area.
    ''', 'x = 25\nprint(x, x * (100 - 2 * x))', 'Derivative 100 − 4x = 0.'),
    ('When use derivative-free optimization?', 'When gradients are unavailable or noisy, e.g. each evaluation is a simulation or experiment.'))

L('Constraints and penalties', 18, ['m320.constrained'], [
    ('Handling limits', '''
        Options for constraints in nonlinear problems:

        - **Eliminate**: use the constraint to remove a variable (when easy)
        - **Lagrange multipliers** (MATH230): ∇f = λ∇g at the optimum
        - **Penalty**: minimise f + μ·(violation)², increasing μ
        - **Barrier**: add −μ log(slack), keeping iterates strictly inside

        KKT conditions generalise Lagrange to inequalities: active constraints get multipliers ≥ 0, inactive ones zero.
    ''', 'Penalty method', '''
        ## minimise (x − 3)² + (y − 2)² subject to x + y ≤ 4
        def solve(mu):
            x, y = 0.0, 0.0
            for _ in range(20000):
                v = max(0.0, x + y - 4)
                gx = 2 * (x - 3) + 2 * mu * v
                gy = 2 * (y - 2) + 2 * mu * v
                lr = 0.4 / (1 + mu)
                x, y = x - lr * gx, y - lr * gy
            return round(x, 4), round(y, 4)
        for mu in (1, 10, 100, 1000):
            print(mu, solve(mu))  ## approaches (2.5, 1.5)
    '''),
    ('Reading multipliers', '''
        At (2.5, 1.5) the constraint is active with λ = 1: loosening it to x + y ≤ 4.1 improves the objective by about 0.1. Multipliers are sensitivities, again.
    ''', 'Sensitivity check', '''
        f = lambda c: 2 * ((5 - c) / 2) ** 2  ## optimum value when x + y ≤ c binds, c < 5
        print(round(f(4) - f(4.1), 4))
    ''')],
    [P('Constrained optimum x for min (x − 3)² + (y − 2)², x + y ≤ 4', 2.5, 'Project onto the line.'),
     P('Optimal objective value at that point', 0.5, '0.25 + 0.25.'),
     P('Multiplier λ at the optimum', 1, '2(3 − 2.5).')],
    [('A penalty method enforces constraints by...', ['adding a growing cost for violation', 'forbidding infeasible points'], 0, ''),
     ('An inactive inequality constraint has multiplier...', ['0', 'negative'], 0, '')],
    ('Barrier method', [
        ('Minimise (x − 3)² subject to x ≤ 2 with −μ log(2 − x)', 'def solve(mu):\n    lo, hi = -10.0, 2.0 - 1e-12\n    for _ in range(200):\n        m = (lo + hi) / 2\n        g = 2 * (m - 3) + mu / (2 - m)\n        lo, hi = (m, hi) if g < 0 else (lo, m)\n    return (lo + hi) / 2'),
        ('As μ shrinks, x approaches the boundary 2', 'for mu in (1, 0.1, 0.01, 0.001):\n    print(mu, round(solve(mu), 5))')]),
    ('Eliminate a variable', '''
        Minimise x² + y² with x + 2y = 10 by substitution x = 10 − 2y. Print the optimal (x, y).
    ''', 'y = 20 / 5\nprint(10 - 2 * y, y)', 'd/dy[(10 − 2y)² + y²] = 0.'),
    ('KKT conditions?', 'Lagrange conditions extended to inequalities: active constraints have multipliers ≥ 0, inactive ones have zero.'))

L('Convexity', 18, ['m320.convexity'], [
    ('When local means global', '''
        A function is **convex** if the line between any two points on its graph lies above the graph (like a bowl). A convex set contains the line segment between any two of its points.

        For convex problems (convex objective, convex feasible set), **every local minimum is global**: descent methods find the true optimum.

        Non-convex problems can have many local minima: results depend on the start. Use multiple starts or global methods.
    ''', 'Multiple local minima', '''
        import math
        f = lambda x: math.sin(3 * x) + 0.1 * x * x
        def descend(x):
            for _ in range(5000):
                x -= 0.01 * (3 * math.cos(3 * x) + 0.2 * x)
            return round(x, 3), round(f(x), 4)
        print([descend(s) for s in (-3, -1, 0.5, 2, 4)])
    '''),
    ('Recognising convexity', '''
        - f″ ≥ 0 everywhere (1D), or positive semidefinite Hessian (nD)
        - Sums of convex functions are convex; linear functions are both convex and concave
        - Norms, squared errors, exponentials and −log are convex

        Least squares and LPs are convex: that's why they're solved reliably.
    ''', 'Checking second derivatives', '''
        import math
        h = 1e-4
        second = lambda f, x: (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)
        for name, f in [("x²", lambda x: x * x), ("e^x", math.exp), ("sin", math.sin)]:
            print(name, all(second(f, x / 10) >= -1e-6 for x in range(-30, 31)))
    ''')],
    [P('f″ of x² (any x)', 2, 'Constant positive.'),
     P('Is e^x convex? (1 yes, 0 no)', 1, 'f″ = e^x > 0.'),
     P('Is sin x convex on all reals? (1 yes, 0 no)', 0, 'f″ changes sign.')],
    [('In a convex problem, a local minimum is...', ['global', 'possibly not global'], 0, ''),
     ('For non-convex problems a practical remedy is...', ['multiple random starts', 'a bigger learning rate'], 0, '')],
    ('Multi-start optimizer', [
        ('Random starts with local descent on a bumpy function', 'import math, random\nrandom.seed(1)\nf = lambda x: math.sin(3 * x) + 0.1 * x * x\ndef descend(x):\n    for _ in range(3000):\n        x -= 0.01 * (3 * math.cos(3 * x) + 0.2 * x)\n    return x'),
        ('Best of 20 starts vs a dense grid search', 'best = min((f(descend(random.uniform(-5, 5))), 0) for _ in range(20))[0]\ngrid = min(f(x / 1000) for x in range(-5000, 5001))\nprint(round(best, 4), round(grid, 4))')]),
    ('Convex combination', '''
        For convex f(x) = x², check f(0.3·2 + 0.7·5) ≤ 0.3·f(2) + 0.7·f(5). Print both sides.
    ''', 'f = lambda x: x * x\nprint(round(f(0.3 * 2 + 0.7 * 5), 4), round(0.3 * f(2) + 0.7 * f(5), 4))', 'Chord above the curve.'),
    ('Why does convexity matter?', 'For convex problems every local minimum is global, so descent methods find the true optimum.'))

M('m320-m04', {'m320.greedy': 'greedy heuristics', 'm320.local-search': 'local search and simulated annealing', 'm320.pareto': 'multi-objective optimization and Pareto fronts'})

L('Greedy heuristics', 15, ['m320.greedy'], [
    ('Fast and often good enough', '''
        A greedy algorithm makes the locally best choice at each step. Sometimes it's provably optimal (Dijkstra's shortest paths, Kruskal's spanning tree, fractional knapsack); often it's just a fast, decent approximation.

        Nearest-neighbour for a delivery route: always go to the closest unvisited stop. Typically ~25% longer than optimal.
    ''', 'Nearest-neighbour route', '''
        import math, random
        random.seed(2)
        stops = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(12)]
        route, left = [0], set(range(1, 12))
        while left:
            nxt = min(left, key=lambda j: math.dist(stops[route[-1]], stops[j]))
            route.append(nxt)
            left.remove(nxt)
        length = sum(math.dist(stops[a], stops[b]) for a, b in zip(route, route[1:] + route[:1]))
        print(route, round(length, 3))
    '''),
    ('Shortest paths', '''
        Dijkstra: repeatedly finalise the closest unfinalised node. Greedy, and provably optimal when all edge weights are non-negative. Maps, network routing and robot path planning use it (and A*, which adds a distance estimate).
    ''', "Dijkstra's algorithm", '''
        import heapq
        g = {"A": {"B": 4, "C": 2}, "B": {"D": 5}, "C": {"B": 1, "D": 8}, "D": {}}
        dist, pq = {"A": 0}, [(0, "A")]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in g[u].items():
                if d + w < dist.get(v, float("inf")):
                    dist[v] = d + w
                    heapq.heappush(pq, (d + w, v))
        print(dist)
    ''')],
    [P('Shortest A → D distance in the example graph', 8, 'A→C→B→D: 2 + 1 + 5.'),
     P('Shortest A → B distance', 3, 'Through C.'),
     P('Edges in a spanning tree of 12 nodes', 11, 'n − 1.')],
    [('Dijkstra requires...', ['non-negative edge weights', 'a complete graph'], 0, ''),
     ('Greedy algorithms are...', ['fast, sometimes optimal', 'always optimal'], 0, '')],
    ('Minimum spanning tree', [
        ("Kruskal's algorithm with union-find", 'edges = [(4, "A", "B"), (2, "A", "C"), (1, "B", "C"), (5, "B", "D"), (8, "C", "D"), (3, "D", "E"), (7, "C", "E")]\nparent = {v: v for v in "ABCDE"}\ndef find(v):\n    while parent[v] != v:\n        v = parent[v]\n    return v'),
        ('Pick cheapest edges that join different components', 'tree = []\nfor w, a, b in sorted(edges):\n    ra, rb = find(a), find(b)\n    if ra != rb:\n        parent[ra] = rb\n        tree.append((a, b, w))\nprint(tree, sum(w for _, _, w in tree))')]),
    ('Coin change', '''
        Greedy change for 63 cents with coins [25, 10, 5, 1]: print the list of coins used.
    ''', 'left, coins = 63, []\nfor c in (25, 10, 5, 1):\n    while left >= c:\n        coins.append(c)\n        left -= c\nprint(coins)', 'Largest coin first (optimal for these denominations).'),
    ('Greedy algorithm?', 'Take the locally best choice at each step; fast, and optimal only for special problem structures.'))

L('Local search and simulated annealing', 20, ['m320.local-search'], [
    ('Improving a solution step by step', '''
        Start with any solution; try small changes (swap two stops, flip one decision); keep improvements. Stops at a local optimum.

        **Simulated annealing** sometimes accepts worse moves, with probability e^{−Δ/T}, lowering the "temperature" T over time. Early on it explores; later it settles. It escapes local optima that trap pure descent.
    ''', '2-opt improvement of a route', '''
        import math, random
        random.seed(3)
        pts = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(30)]
        length = lambda r: sum(math.dist(pts[a], pts[b]) for a, b in zip(r, r[1:] + r[:1]))
        route = list(range(30))
        improved = True
        while improved:
            improved = False
            for i in range(1, 29):
                for j in range(i + 1, 30):
                    new = route[:i] + route[i:j + 1][::-1] + route[j + 1:]
                    if length(new) < length(route) - 1e-12:
                        route, improved = new, True
        print(round(length(list(range(30))), 3), round(length(route), 3))
    '''),
    ('Annealing schedule', '''
        Accept a worse move with probability e^{−Δ/T}. T starts high (accept most moves) and cools geometrically (T ← 0.995T). Too fast cooling = greedy; too slow = wasted time.
    ''', 'Acceptance probabilities', '''
        import math
        for T in (10, 1, 0.1):
            print(T, [round(math.exp(-d / T), 4) for d in (0.5, 2, 5)])
    ''')],
    [P('Acceptance probability (four decimals) for Δ = 2, T = 1', 'math.exp(-2)', 'e^{−Δ/T}.', tol=0.0001),
     P('Acceptance probability of an improving move', 1, 'Always accepted.'),
     P('Temperature (four decimals) after 100 steps of 0.99 cooling from 10', '10*0.99**100', 'T₀·0.99ⁿ.', tol=0.0001)],
    [('Simulated annealing accepts worse moves to...', ['escape local optima', 'save time'], 0, ''),
     ('Cooling too fast makes annealing behave like...', ['greedy local search', 'random search'], 0, '')],
    ('Annealing a route', [
        ('Random 25-stop route and a length function', 'import math, random\nrandom.seed(4)\npts = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(25)]\nlength = lambda r: sum(math.dist(pts[a], pts[b]) for a, b in zip(r, r[1:] + r[:1]))\nroute = list(range(25))\nstart = length(route)'),
        ('Anneal with segment reversals', 'T, cur = 5.0, length(route)\nbest = cur\nwhile T > 1e-3:\n    i, j = sorted(random.sample(range(25), 2))\n    new = route[:i] + route[i:j + 1][::-1] + route[j + 1:]\n    d = length(new) - cur\n    if d < 0 or random.random() < math.exp(-d / T):\n        route, cur = new, cur + d\n        best = min(best, cur)\n    T *= 0.999\nprint(round(start, 2), round(best, 2))')]),
    ('Accept or not', '''
        At temperature 0.5, a move worsens the cost by 0.3. Print the acceptance probability rounded to 4 decimals.
    ''', 'import math\nprint(round(math.exp(-0.3 / 0.5), 4))', 'e^{−Δ/T}.'),
    ('Simulated annealing?', 'Local search that accepts worse moves with probability e^{−Δ/T}, cooling T so it explores then settles.'))

L('Multi-objective optimization', 18, ['m320.pareto'], [
    ('When goals conflict', '''
        Light vs strong, cheap vs reliable, fast vs efficient. Usually no single best design exists.

        A design **dominates** another if it's at least as good in every objective and strictly better in one. Non-dominated designs form the **Pareto front**: the real menu of choices.

        Choosing a point on the front needs priorities (weights, or a hard limit on one objective): that's a human decision, not a calculation.
    ''', 'Finding the Pareto front', '''
        designs = {"A": (10, 50), "B": (12, 40), "C": (15, 30), "D": (14, 45), "E": (20, 25), "F": (11, 55)}  ## (cost, weight): lower is better
        dominated = lambda p, q: q[0] <= p[0] and q[1] <= p[1] and q != p
        front = sorted(k for k, p in designs.items() if not any(dominated(p, q) for q in designs.values()))
        print(front)
    '''),
    ('Weighted sums and constraints', '''
        Two ways to pick: minimise w₁f₁ + w₂f₂ (weights express priorities; normalise scales first), or minimise f₁ subject to f₂ ≤ limit (the ε-constraint method). Sweeping weights or limits traces the front.
    ''', 'Choosing with weights', '''
        designs = {"A": (10, 50), "B": (12, 40), "C": (15, 30), "E": (20, 25)}
        for w in (0.2, 0.5, 0.8):  ## weight on cost (both scaled to 0–1)
            score = {k: w * (c - 10) / 10 + (1 - w) * (m - 25) / 25 for k, (c, m) in designs.items()}
            print(w, min(score, key=score.get))
    ''')],
    [P('Pareto-optimal designs in the example', 4, 'A, B, C, E.'),
     P('Is D (14, 45) dominated by B (12, 40)? (1 yes, 0 no)', 1, 'B is better in both.')],
    [('The Pareto front contains...', ['designs no other design beats in every objective', 'only the cheapest design'], 0, ''),
     ('Choosing a point on the front requires...', ['stated priorities', 'more computation only'], 0, '')],
    ('Beam design front', [
        ('Rectangular beams: width and depth choices; weight ∝ area, deflection ∝ 1/(w·d³)', 'designs = [(w / 100, d / 100) for w in range(2, 11) for d in range(5, 31, 5)]\nobj = {(w, d): (round(w * d * 7850, 1), round(1e-4 / (w * d ** 3), 4)) for w, d in designs}'),
        ('Non-dominated designs (weight per metre, relative deflection)', 'front = [k for k, p in obj.items() if not any(q[0] <= p[0] and q[1] <= p[1] and q != p for q in obj.values())]\nprint(len(obj), len(front), sorted(obj[k] for k in front)[:3])')]),
    ('Dominance', '''
        Print True if design (8, 30) dominates (9, 30) when both objectives are minimised.
    ''', 'p, q = (8, 30), (9, 30)\nprint(p[0] <= q[0] and p[1] <= q[1] and p != q)', 'At least as good in all, better in one.'),
    ('Pareto front?', 'The set of designs not dominated by any other; improving one objective worsens another.'))

M('m320-m05', {'m320.sensitivity': 'sensitivity and robustness', 'm320.dp-dynamic': 'dynamic optimization over time', 'm320.tradeoffs': 'trade-off evaluation and decisions'})

L('Sensitivity and robustness', 18, ['m320.sensitivity'], [
    ('How fragile is the optimum?', '''
        Inputs to models are estimates. Ask:

        - How much does the optimal value change if a parameter changes (shadow prices, derivatives)?
        - Does the optimal **decision** change? Over what range of the parameter is it still best?
        - Is there a slightly worse but much more **robust** choice that performs well across scenarios?

        A plan that is optimal for one forecast and terrible for nearby ones is a bad plan.
    ''', 'When does the best plan switch?', '''
        def best_plan(price_b):
            return max((price_b * x + 20 * y, x, y) for x in range(0, 51) for y in range(0, 21) if x + 3 * y <= 60 and 2 * x + y <= 50)[1:]
        for p in (5, 6, 7, 12, 30, 40, 41):
            print(p, best_plan(p))
    '''),
    ('Robust choices', '''
        Evaluate each candidate under several scenarios. Choose by worst case (max-min), by expected value, or by regret (how far from the best you could have done). Different rules suit different stakes.
    ''', 'Expected vs worst case', '''
        payoff = {"aggressive": [120, 60, -40], "balanced": [80, 55, 20], "cautious": [40, 35, 30]}
        probs = [0.3, 0.5, 0.2]
        for k, v in payoff.items():
            print(k, round(sum(p * x for p, x in zip(probs, v)), 1), min(v))
    ''')],
    [P('Expected payoff of "balanced"', 55.5, '24 + 27.5 + 4.'),
     P('Worst-case payoff of "aggressive"', -40, 'Minimum.'),
     P('Max-min choice value among 120/60/−40, 80/55/20, 40/35/30', 30, 'Best worst case: cautious.')],
    [('A robust plan is one that...', ['performs well across many scenarios', 'is optimal for one forecast'], 0, ''),
     ('Sensitivity analysis asks...', ['how the optimum changes with inputs', 'how fast the solver runs'], 0, '')],
    ('Regret table', [
        ('Payoffs per scenario', 'payoff = {"aggressive": [120, 60, -40], "balanced": [80, 55, 20], "cautious": [40, 35, 30]}\nbest = [max(v[s] for v in payoff.values()) for s in range(3)]'),
        ('Maximum regret for each choice; pick the smallest', 'regret = {k: max(best[s] - v[s] for s in range(3)) for k, v in payoff.items()}\nprint(regret, min(regret, key=regret.get))')]),
    ('Break-even parameter', '''
        Plan A earns 40 + 3p, plan B earns 70 + p, where p is an uncertain price. Print the p where they tie.
    ''', 'print((70 - 40) / (3 - 1))', '40 + 3p = 70 + p.'),
    ('Robust optimization?', 'Choosing a plan that performs acceptably across plausible scenarios, not just the single forecast.'))

L('Dynamic optimization over time', 20, ['m320.dp-dynamic'], [
    ('Decisions in stages', '''
        **Bellman's principle**: an optimal plan's remaining decisions are optimal for the state they start from. So solve backwards from the end:

        V_t(state) = best over actions of [reward now + V_{t+1}(next state)].

        Inventory control, equipment replacement, battery charging schedules, shortest paths: all dynamic programs. Reinforcement learning approximates this when the state space is huge.
    ''', 'Equipment replacement', '''
        ## keep a machine (age 0..4) or replace it each year for 6 years
        upkeep = [100, 150, 250, 400, 600]
        resale = [0, 600, 450, 300, 200]
        new_cost = 1000
        V = {age: -resale[age] for age in range(5)}  ## end: sell it
        for year in range(6):
            V = {age: min(
                    upkeep[age] + V.get(age + 1, 10 ** 9) if age < 4 else 10 ** 9,
                    new_cost - resale[age] + upkeep[0] + V[1])
                 for age in range(5)}
        print(V[0])
    '''),
    ('Inventory', '''
        Each period: order quantity q (with a fixed ordering cost), meet demand, pay holding cost on stock left. DP over stock levels gives the optimal ordering policy, often of the (s, S) form: when stock drops below s, order up to S.
    ''', 'Tiny inventory DP', '''
        demand = [3, 2, 4, 1]
        K, h, cap = 10, 1, 6  ## fixed order cost, holding cost per unit, storage cap
        V = {s: 0 for s in range(cap + 1)}
        for d in reversed(demand):
            V = {s: min((K if q > 0 else 0) + h * (s + q - d) + V[s + q - d] for q in range(0, cap + 1 - s) if s + q >= d) if any(s + q >= d for q in range(0, cap + 1 - s)) else 10 ** 9 for s in range(cap + 1)}
        print(V[0])
    ''')],
    [P('Stages in a 6-year replacement plan', 6, 'One per year.'),
     P('Total demand over the four periods', 10, '3 + 2 + 4 + 1.'),
     P('Minimum number of orders to cover 10 units with a storage cap of 6 starting empty', 2, 'At least two batches.')],
    [("Bellman's principle says...", ['the rest of an optimal plan is optimal from where it starts', 'decisions are independent'], 0, ''),
     ('Dynamic programs are usually solved...', ['backwards from the end', 'forwards greedily'], 0, '')],
    ('Battery schedule', [
        ('Prices per hour and a 2-unit battery (charge or discharge 1 unit/hour)', 'prices = [30, 25, 20, 40, 60, 55, 35, 20]\ncap = 2\nV = {s: 0 for s in range(cap + 1)}'),
        ('Backwards DP: maximise profit from buying low and selling high', 'for p in reversed(prices):\n    V = {s: max(V[s], (V[s + 1] - p) if s < cap else -10 ** 9, (V[s - 1] + p) if s > 0 else -10 ** 9) for s in range(cap + 1)}\nprint(V[0])')]),
    ('Stage values', '''
        Two stages. Stage 2 values: V₂(A) = 5, V₂(B) = 9. From the start, action 1 earns 4 and leads to A; action 2 earns 1 and leads to B. Print the best total.
    ''', 'print(max(4 + 5, 1 + 9))', 'Reward now + value next.'),
    ("Bellman's principle?", 'An optimal policy’s remaining decisions are optimal from the state reached; solve backward stage by stage.'))

L('Trade-off evaluation', 18, ['m320.tradeoffs'], [
    ('Deciding with incomplete information', '''
        A practical decision process:

        1. State the decision and the options (include "do nothing")
        2. List criteria; mark hard constraints (must-haves) vs preferences
        3. Estimate each option's performance, with uncertainty
        4. Eliminate options failing constraints; find the Pareto set
        5. Apply weights or a clear rule; check sensitivity to the weights
        6. Write down the reasoning so it can be revisited when facts change

        Good decisions can have bad outcomes (and vice versa): judge the process, not only the result.
    ''', 'Weighted decision matrix', '''
        options = {"aluminium": {"cost": 6, "weight": 9, "strength": 7}, "steel": {"cost": 8, "weight": 4, "strength": 9}, "composite": {"cost": 3, "weight": 10, "strength": 8}}
        weights = {"cost": 0.4, "weight": 0.35, "strength": 0.25}
        scores = {k: round(sum(weights[c] * v[c] for c in weights), 3) for k, v in options.items()}
        print(scores, max(scores, key=scores.get))
    '''),
    ('Weight sensitivity', '''
        If a small change in weights flips the winner, the decision is close: gather more information on the deciding criterion or pick the more robust option.
    ''', 'Does the winner change?', '''
        options = {"aluminium": (6, 9, 7), "steel": (8, 4, 9), "composite": (3, 10, 8)}
        for wc in (0.2, 0.4, 0.6):
            w = (wc, (1 - wc) * 0.6, (1 - wc) * 0.4)
            print(wc, max(options, key=lambda k: sum(a * b for a, b in zip(w, options[k]))))
    ''')],
    [P('Weighted score: weights (0.5, 0.5), scores (6, 8)', 7, '3 + 4.'),
     P('Weighted score of steel with weights 0.4, 0.35, 0.25', 6.85, '3.2 + 1.4 + 2.25.')],
    [('Hard constraints should be applied...', ['before weighing preferences', 'after picking a winner'], 0, ''),
     ('If small weight changes flip the winner...', ['the decision is close; get more information', 'the method is wrong'], 0, '')],
    ('Decision log', [
        ('Options, a hard constraint (max cost score 8) and weights', 'options = {"A": {"cost": 9, "speed": 8, "risk": 6}, "B": {"cost": 6, "speed": 7, "risk": 8}, "C": {"cost": 4, "speed": 9, "risk": 5}}\nw = {"cost": 0.3, "speed": 0.4, "risk": 0.3}\nfeasible = {k: v for k, v in options.items() if v["cost"] <= 8}'),
        ('Ranked feasible options with scores', 'ranked = sorted(((round(sum(w[c] * v[c] for c in w), 2), k) for k, v in feasible.items()), reverse=True)\nprint(ranked)')]),
    ('Score', '''
        Option X scores (7, 5, 9) on criteria weighted (0.5, 0.3, 0.2). Print its weighted score.
    ''', 'print(round(0.5 * 7 + 0.3 * 5 + 0.2 * 9, 2))', 'Sum of weight × score.'),
    ('How do you judge a decision?', 'By the quality of the process and reasoning at the time, not only by the outcome.'))
