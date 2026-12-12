# CS Module 14: graph optimization.
MOD[0] = 'cs-m14'

CONCEPTS.update({
    'cs.dijkstra': 'Dijkstra\'s algorithm',
    'cs.bellman': 'Bellman-Ford and negative edges',
    'cs.mst': 'minimum spanning trees: Kruskal and Prim',
})

lesson(1, 'Dijkstra', 15, ['cs.dijkstra'], [
    teach('Shortest paths with weights', '''
        With **non-negative** weights, Dijkstra grows a set of settled vertices, always settling the closest unsettled one (via a min-heap) and **relaxing** its edges: `if d[u] + w < d[v]: d[v] = d[u] + w`. O((V + E) log V).

        Keep a `prev` map to reconstruct the path.
    '''),
    pread('Distances', [
        line('import heapq', ''),
        line('g = {"A": [("B", 4), ("C", 1)], "C": [("B", 2), ("D", 7)], "B": [("D", 1)], "D": []}', ''),
        line('dist, pq = {"A": 0}, [(0, "A")]', ''),
        line('while pq:', ''),
        line('    d, u = heapq.heappop(pq)', ''),
        line('    if d > dist[u]: continue', ''),
        line('    for v, w in g[u]:', ''),
        line('        if d + w < dist.get(v, float("inf")): dist[v] = d + w; heapq.heappush(pq, (d + w, v))', ''),
        line('print(dict(sorted(dist.items())))', '', ('Shortest A→D?', ['4', '8'], 0, 'A-C-B-D = 1 + 2 + 1.')),
    ]),
    teach('Path reconstruction', '''
        Record `prev[v] = u` when relaxing, then follow prev back from the target.
    '''),
    pread('Following prev', [
        line('prev = {"B": "C", "C": "A", "D": "B"}', ''),
        line('path, v = [], "D"', ''),
        line('while v: path.append(v); v = prev.get(v)', ''),
        line('print(" -> ".join(reversed(path)))', ''),
    ]),
    quiz(
        ('Dijkstra requires?', ['Non-negative edge weights', 'A DAG'], 0, ''),
        ('What is relaxing an edge?', ['Improving a distance through that edge', 'Deleting it'], 0, ''),
    ),
    typealong('Route planner', '''
        ```
        ```
    ''', ['cs.dijkstra'], pwalks('', [
        ('A weighted road graph (minutes)', '', 'import heapq\ng = {\n    "Home": [("Shop", 15), ("Track", 50)],\n    "Shop": [("Track", 25), ("Cafe", 5)],\n    "Cafe": [("Track", 30)],\n    "Track": [],\n}\nprint("places:", len(g))', ''),
        ('Dijkstra with prev, then print the route', '', 'dist, prev, pq = {"Home": 0}, {}, [(0, "Home")]\nwhile pq:\n    d, u = heapq.heappop(pq)\n    if d > dist[u]:\n        continue\n    for v, w in g[u]:\n        if d + w < dist.get(v, float("inf")):\n            dist[v] = d + w\n            prev[v] = u\n            heapq.heappush(pq, (d + w, v))\npath, v = [], "Track"\nwhile v:\n    path.append(v)\n    v = prev.get(v)\nprint(" -> ".join(reversed(path)), f"({dist[\'Track\']} min)")', ''),
    ])),
    passign('Shortest to E', '''
        Run Dijkstra from 1 on `{1: [(2, 7), (3, 9), (6, 14)], 2: [(3, 10), (4, 15)], 3: [(4, 11), (6, 2)], 4: [(5, 6)], 5: [], 6: [(5, 9)]}` and print the distance to 5.
    ''', 'Prints 20', 'import heapq\ng = {1: [(2, 7), (3, 9), (6, 14)], 2: [(3, 10), (4, 15)], 3: [(4, 11), (6, 2)], 4: [(5, 6)], 5: [], 6: [(5, 9)]}\ndist, pq = {1: 0}, [(0, 1)]\nwhile pq:\n    d, u = heapq.heappop(pq)\n    if d > dist[u]:\n        continue\n    for v, w in g[u]:\n        if d + w < dist.get(v, float("inf")):\n            dist[v] = d + w\n            heapq.heappush(pq, (d + w, v))\nprint(dist[5])', ['cs.dijkstra'], ['1 → 3 → 6 → 5.']),
], [('Dijkstra complexity with a heap?', 'O((V + E) log V).')])

lesson(2, 'Bellman-Ford', 12, ['cs.bellman'], [
    teach('Handling negative edges', '''
        **Bellman-Ford** relaxes **every** edge V−1 times. It handles negative weights and detects **negative cycles** (if a V-th pass still improves something). O(V·E): slower than Dijkstra, more general.

        Negative edges model rebates, energy recovery, arbitrage.
    '''),
    pread('Bellman-Ford', [
        line('V = 4', ''),
        line('edges = [(0, 1, 4), (0, 2, 5), (2, 1, -3), (1, 3, 2)]', ''),
        line('d = [0] + [float("inf")] * (V - 1)', ''),
        line('for _ in range(V - 1):', ''),
        line('    for u, v, w in edges:', ''),
        line('        if d[u] + w < d[v]: d[v] = d[u] + w', ''),
        line('print(d)', '', ('Distance to 1?', ['2', '4'], 0, '0 → 2 → 1 = 5 − 3.')),
    ]),
    teach('Negative cycles', '''
        If any edge can still be relaxed after V−1 passes, a negative cycle exists: shortest paths are undefined.
    '''),
    pread('Detecting a negative cycle', [
        line('edges = [(0, 1, 1), (1, 2, -2), (2, 1, 1)]', '1 → 2 → 1 costs −1.'),
        line('d = [0, float("inf"), float("inf")]', ''),
        line('for _ in range(2):', ''),
        line('    for u, v, w in edges:', ''),
        line('        if d[u] + w < d[v]: d[v] = d[u] + w', ''),
        line('print(any(d[u] + w < d[v] for u, v, w in edges))', '', ('Negative cycle?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('Why use Bellman-Ford over Dijkstra?', ['Negative edge weights', 'It is faster'], 0, ''),
        ('How many passes?', ['V − 1 (plus one to detect cycles)', 'log V'], 0, ''),
    ),
    typealong('Fuel with regen', '''
        ```
        ```
    ''', ['cs.bellman'], pwalks('', [
        ('Edges where downhill segments recover energy (negative cost)', '', 'V = 4\nedges = [(0, 1, 5), (1, 2, -2), (0, 2, 4), (2, 3, 3)]\nd = [0] + [float("inf")] * (V - 1)\nprint("start:", d[0])', ''),
        ('Relax V-1 times and print the costs', '', 'for _ in range(V - 1):\n    for u, v, w in edges:\n        if d[u] + w < d[v]:\n            d[v] = d[u] + w\nprint("energy costs:", d)', ''),
    ])),
    passign('Still improving?', '''
        Edges `[(0, 1, 2), (1, 2, 3)]` with V = 3: run Bellman-Ford from 0, then print whether any edge can still be relaxed.
    ''', 'Prints False', 'edges = [(0, 1, 2), (1, 2, 3)]\nd = [0, float("inf"), float("inf")]\nfor _ in range(2):\n    for u, v, w in edges:\n        if d[u] + w < d[v]:\n            d[v] = d[u] + w\nprint(any(d[u] + w < d[v] for u, v, w in edges))', ['cs.bellman'], ['No negative cycle.']),
], [('What does Bellman-Ford detect that Dijkstra cannot handle?', 'Negative edges and negative cycles.')])

lesson(3, 'Minimum spanning trees', 15, ['cs.mst'], [
    teach('Connect everything cheaply', '''
        A **minimum spanning tree** connects all vertices of a weighted undirected graph with minimum total weight (cabling, road networks, clustering).

        - **Kruskal**: sort edges by weight; add each edge unless it makes a cycle (union-find). O(E log E).
        - **Prim**: grow one tree, always adding the cheapest edge leaving it (heap). O(E log V).
    '''),
    pread('Kruskal', [
        line('edges = sorted([(1, "A", "B"), (3, "A", "C"), (2, "B", "C"), (4, "C", "D"), (5, "B", "D")])', ''),
        line('parent = {v: v for v in "ABCD"}', ''),
        line('def find(x):', ''),
        line('    while parent[x] != x: x = parent[x]', ''),
        line('    return x', ''),
        line('mst = []', ''),
        line('for w, a, b in edges:', ''),
        line('    ra, rb = find(a), find(b)', ''),
        line('    if ra != rb: parent[ra] = rb; mst.append((a, b, w))', ''),
        line('print(mst, sum(w for _, _, w in mst))', '', ('Total weight?', ['7', '15'], 0, '')),
    ]),
    teach('Prim', '''
        Start anywhere; push the edges of each newly added vertex; pop the cheapest edge to an unvisited vertex.
    '''),
    pread('Prim', [
        line('import heapq', ''),
        line('g = {"A": [(1, "B"), (3, "C")], "B": [(1, "A"), (2, "C"), (5, "D")], "C": [(3, "A"), (2, "B"), (4, "D")], "D": [(5, "B"), (4, "C")]}', ''),
        line('seen, pq, total = {"A"}, list(g["A"]), 0', ''),
        line('heapq.heapify(pq)', ''),
        line('while pq:', ''),
        line('    w, v = heapq.heappop(pq)', ''),
        line('    if v in seen: continue', ''),
        line('    seen.add(v); total += w', ''),
        line('    for e in g[v]: heapq.heappush(pq, e)', ''),
        line('print(total)', '', ('Same as Kruskal?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('Kruskal adds edges in which order?', ['Increasing weight', 'Random'], 0, ''),
        ('How does Kruskal avoid cycles?', ['Union-find', 'DFS each time'], 0, ''),
    ),
    typealong('Network cabling', '''
        ```
        ```
    ''', ['cs.mst', 'cs.dsu'], pwalks('', [
        ('Cable costs between garage buildings', '', 'edges = [(4, "office", "bay1"), (2, "office", "bay2"), (5, "bay1", "bay2"), (3, "bay2", "store"), (7, "bay1", "store")]\nparent = {v: v for e in edges for v in e[1:]}\n\ndef find(x):\n    while parent[x] != x:\n        x = parent[x]\n    return x\n\nprint(len(parent), "buildings")', ''),
        ('Kruskal', '', 'total, used = 0, []\nfor w, a, b in sorted(edges):\n    ra, rb = find(a), find(b)\n    if ra != rb:\n        parent[ra] = rb\n        total += w\n        used.append(f"{a}-{b}")\nprint(used, "cost", total)', ''),
    ])),
    passign('MST weight', '''
        Use Kruskal to print the MST weight of edges `[(1, 0, 1), (2, 1, 2), (3, 0, 2), (4, 2, 3)]` on vertices 0-3.
    ''', 'Prints 7', 'edges = [(1, 0, 1), (2, 1, 2), (3, 0, 2), (4, 2, 3)]\nparent = list(range(4))\n\ndef find(x):\n    while parent[x] != x:\n        x = parent[x]\n    return x\n\ntotal = 0\nfor w, a, b in sorted(edges):\n    ra, rb = find(a), find(b)\n    if ra != rb:\n        parent[ra] = rb\n        total += w\nprint(total)', ['cs.mst'], ['Skip the edge of weight 3.']),
], [('What is a minimum spanning tree?', 'The cheapest set of edges connecting all vertices without cycles.')])
