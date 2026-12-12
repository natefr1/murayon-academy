# Interview Module 13: union-find and graphs.
MOD[0] = 'int-m13'

CONCEPTS.update({
    'int.unionfind': 'union-find (disjoint set union)',
    'int.toposort': 'topological sort',
    'int.dijkstra': 'Dijkstra shortest paths',
})

lesson(1, 'Union-find', 15, ['int.unionfind'], [
    teach('Who is connected to whom?', '''
        **Union-find** tracks groups that merge over time. Each item points to a parent; the root names the group.

        - `find(x)`: follow parents to the root (with **path compression**)
        - `union(a, b)`: attach one root to the other

        Nearly O(1) per operation. Use it for "number of connected components", "redundant connection", Kruskal's MST.
    '''),
    sread('Basic DSU', [
        line('parent = list(range(6))', 'Everyone starts alone.'),
        line('def find(x):', ''),
        line('    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]', 'Path halving.'),
        line('    return x', ''),
        line('def union(a, b): parent[find(a)] = find(b)', ''),
        line('union(0, 1); union(1, 2); union(3, 4)', ''),
        line('print(find(0) == find(2), find(0) == find(3), len({find(i) for i in range(6)}))', '', ('How many groups?', ['3', '6'], 0, '{0,1,2}, {3,4}, {5}.')),
    ], output='True False 3'),
    teach('Detecting a cycle', '''
        Adding an edge between two nodes already in the same group creates a cycle: the "redundant connection".
    '''),
    sread('Redundant edge', [
        line('parent = list(range(4))', ''),
        line('def find(x):', ''),
        line('    while parent[x] != x: x = parent[x]', ''),
        line('    return x', ''),
        line('for a, b in [(1, 2), (1, 3), (2, 3)]:', ''),
        line('    ra, rb = find(a), find(b)', ''),
        line('    if ra == rb: print("redundant:", (a, b))', ''),
        line('    else: parent[ra] = rb', '', ('Which edge?', ['(2, 3)', '(1, 3)'], 0, '')),
    ], output='redundant: (2, 3)'),
    quiz(
        ('What does find return?', ['The root of the item\'s group', 'The item\'s neighbours'], 0, ''),
        ('An edge inside one group means?', ['It creates a cycle', 'Nothing'], 0, ''),
    ),
    typealong('Provinces', '''
        ```
        provinces: 2
        ```
    ''', ['int.unionfind'], [
        walk('A DSU class with find and union', '', '', 'class DSU:\n    def __init__(self, n):\n        self.parent = list(range(n))\n\n    def find(self, x):\n        while self.parent[x] != x:\n            self.parent[x] = self.parent[self.parent[x]]\n            x = self.parent[x]\n        return x\n\n    def union(self, a, b):\n        self.parent[self.find(a)] = self.find(b)', '', [pattern('dsu', r'class\s+DSU', 'Define DSU.')]),
        walk('Union every connected pair in the matrix and count roots', '', '', 'M = [[1, 1, 0], [1, 1, 0], [0, 0, 1]]\nd = DSU(len(M))\nfor i in range(len(M)):\n    for j in range(i + 1, len(M)):\n        if M[i][j]:\n            d.union(i, j)\nprint("provinces:", len({d.find(i) for i in range(len(M))}))', '', [out('provinces', 'provinces: 2')]),
    ]),
    assignment('Connected?', '''
        With 5 nodes and edges `[(0, 1), (2, 3), (1, 4)]`, use union-find to print whether 0 and 4 are connected (`True`) and 0 and 3 (`False`).
    ''', ['Prints `True` then `False`'],
        'parent = list(range(5))\n\ndef find(x):\n    while parent[x] != x:\n        x = parent[x]\n    return x\n\nfor a, b in [(0, 1), (2, 3), (1, 4)]:\n    parent[find(a)] = find(b)\nprint(find(0) == find(4))\nprint(find(0) == find(3))', ['int.unionfind'],
        [out('Prints `True` then `False`', 'True\nFalse')], ['Compare roots.']),
], [('What is union-find for?', 'Tracking which items are in the same group as groups merge.')])

lesson(2, 'Topological sort', 15, ['int.toposort'], [
    teach('Order with prerequisites', '''
        Courses, build steps and deploy pipelines have **dependencies**. A topological order lists every node after all its prerequisites. **Kahn's algorithm**:

        1. count each node's in-degree
        2. queue all nodes with in-degree 0
        3. pop one, output it, decrement its neighbours, queue any that hit 0

        If not every node is output, there's a cycle (impossible schedule).
    '''),
    sread('Kahn\'s algorithm', [
        line('from collections import deque', ''),
        line('g = {"wiring": ["ecu"], "ecu": ["tune"], "fuel": ["tune"], "tune": []}', 'Edges: before → after.'),
        line('indeg = {n: 0 for n in g}', ''),
        line('for u in g:', ''),
        line('    for v in g[u]: indeg[v] += 1', ''),
        line('q = deque(n for n in g if indeg[n] == 0); order = []', ''),
        line('while q:', ''),
        line('    u = q.popleft(); order.append(u)', ''),
        line('    for v in g[u]:', ''),
        line('        indeg[v] -= 1', ''),
        line('        if indeg[v] == 0: q.append(v)', ''),
        line('print(order)', '', ('What comes last?', ['tune', 'wiring'], 0, '')),
    ], output="['wiring', 'fuel', 'ecu', 'tune']"),
    teach('Detecting impossible plans', '''
        If `len(order) < len(g)`, some nodes never reached in-degree 0: they're in a cycle.
    '''),
    sread('Cycle check', [
        line('from collections import deque', ''),
        line('g = {"a": ["b"], "b": ["a"]}', ''),
        line('indeg = {"a": 1, "b": 1}', ''),
        line('q = deque(n for n in g if indeg[n] == 0)', ''),
        line('print("possible" if q else "cycle: impossible")', '', ('What prints?', ['`cycle: impossible`', '`possible`'], 0, '')),
    ], output='cycle: impossible'),
    quiz(
        ('What does a topological order guarantee?', ['Each node after all its prerequisites', 'Alphabetical order'], 0, ''),
        ('How does Kahn detect a cycle?', ['Not all nodes get output', 'An exception'], 0, ''),
    ),
    typealong('Course schedule', '''
        ```
        order: [0, 1, 2, 3]
        possible: True
        ```
    ''', ['int.toposort', 'int.graphs'], [
        walk('Build the graph from prerequisite pairs (course, prereq)', '', '', 'from collections import defaultdict, deque\nn = 4\npairs = [(1, 0), (2, 1), (3, 2)]\ng = defaultdict(list)\nindeg = [0] * n\nfor course, pre in pairs:\n    g[pre].append(course)\n    indeg[course] += 1', '', [pattern('build', r'indeg\[course\]\s*\+=\s*1', 'Count in-degrees.')]),
        walk('Run Kahn\'s algorithm', '', '', 'q = deque(i for i in range(n) if indeg[i] == 0)\norder = []\nwhile q:\n    u = q.popleft()\n    order.append(u)\n    for v in g[u]:\n        indeg[v] -= 1\n        if indeg[v] == 0:\n            q.append(v)\nprint("order:", order)\nprint("possible:", len(order) == n)', '', [out('schedule', 'order: [0, 1, 2, 3]\npossible: True')]),
    ]),
    assignment('Build order', '''
        Topologically sort `{"lint": ["test"], "test": ["build"], "build": ["deploy"], "deploy": []}` and print it joined by ` > `: `lint > test > build > deploy`.
    ''', ['Prints `lint > test > build > deploy`'],
        'from collections import deque\ng = {"lint": ["test"], "test": ["build"], "build": ["deploy"], "deploy": []}\nindeg = {n: 0 for n in g}\nfor u in g:\n    for v in g[u]:\n        indeg[v] += 1\nq = deque(n for n in g if indeg[n] == 0)\norder = []\nwhile q:\n    u = q.popleft()\n    order.append(u)\n    for v in g[u]:\n        indeg[v] -= 1\n        if indeg[v] == 0:\n            q.append(v)\nprint(" > ".join(order))', ['int.toposort'],
        [out('Prints `lint > test > build > deploy`', 'lint > test > build > deploy')], ['Kahn\'s algorithm.']),
], [('What is a topological sort?', 'An ordering where every node comes after its prerequisites.')])

lesson(3, 'Dijkstra', 15, ['int.dijkstra'], [
    teach('Weighted shortest paths', '''
        With non-negative edge weights, **Dijkstra** finds shortest distances from a source: a heap always pops the closest unfinished node, then relaxes its edges. O((V + E) log V).

        ```python
        dist = {src: 0}; h = [(0, src)]
        while h:
            d, u = heappop(h)
            if d > dist[u]: continue          # stale entry
            for v, w in g[u]:
                if d + w < dist.get(v, inf):
                    dist[v] = d + w; heappush(h, (d + w, v))
        ```
    '''),
    sread('Road trip', [
        line('import heapq', ''),
        line('g = {"Houston": [("Austin", 165), ("Dallas", 240)], "Austin": [("Dallas", 195)], "Dallas": []}', ''),
        line('dist, h = {"Houston": 0}, [(0, "Houston")]', ''),
        line('while h:', ''),
        line('    d, u = heapq.heappop(h)', ''),
        line('    if d > dist[u]: continue', ''),
        line('    for v, w in g[u]:', ''),
        line('        if d + w < dist.get(v, float("inf")): dist[v] = d + w; heapq.heappush(h, (d + w, v))', ''),
        line('print(dist)', '', ('Shortest to Dallas?', ['240', '360'], 0, 'Direct beats via Austin.')),
    ], output="{'Houston': 0, 'Austin': 165, 'Dallas': 240}"),
    teach('Negative weights', '''
        Dijkstra breaks with negative edges; use Bellman-Ford then. For unweighted graphs plain BFS is simpler.
    '''),
    sread('Why stale entries', [
        line('import heapq', ''),
        line('h = [(5, "B"), (3, "B")]', 'B was pushed twice with different distances.'),
        line('heapq.heapify(h)', ''),
        line('print(heapq.heappop(h))', 'The better one comes out first; the 5 is skipped later.', ('Which pops first?', ['`(3, \'B\')`', '`(5, \'B\')`'], 0, '')),
    ], output="(3, 'B')"),
    quiz(
        ('Dijkstra requires?', ['Non-negative edge weights', 'A tree'], 0, ''),
        ('Why skip when d > dist[u]?', ['The heap entry is stale', 'To save memory'], 0, ''),
    ),
    typealong('Network delay', '''
        ```
        all nodes reached after 2
        ```
    ''', ['int.dijkstra', 'int.heapq'], [
        walk('Build the weighted graph from (u, v, w) times', '', '', 'import heapq\nfrom collections import defaultdict\ntimes = [(2, 1, 1), (2, 3, 1), (3, 4, 1)]\nn, src = 4, 2\ng = defaultdict(list)\nfor u, v, w in times:\n    g[u].append((v, w))', '', [pattern('graph', r'g\[u\]\.append\(\(v,\s*w\)\)', 'Build the graph.')]),
        walk('Run Dijkstra and report the time for the farthest node', '', '', 'dist = {src: 0}\nh = [(0, src)]\nwhile h:\n    d, u = heapq.heappop(h)\n    if d > dist[u]:\n        continue\n    for v, w in g[u]:\n        if d + w < dist.get(v, float("inf")):\n            dist[v] = d + w\n            heapq.heappush(h, (d + w, v))\nif len(dist) == n:\n    print("all nodes reached after", max(dist.values()))\nelse:\n    print("some nodes unreachable")', '', [out('delay', 'all nodes reached after 2')]),
    ]),
    assignment('Cheapest route', '''
        In `{"A": [("B", 4), ("C", 1)], "C": [("B", 2)], "B": []}`, print the shortest distance from A to B with Dijkstra: `3`.
    ''', ['Prints `3`'],
        'import heapq\ng = {"A": [("B", 4), ("C", 1)], "C": [("B", 2)], "B": []}\ndist, h = {"A": 0}, [(0, "A")]\nwhile h:\n    d, u = heapq.heappop(h)\n    if d > dist[u]:\n        continue\n    for v, w in g[u]:\n        if d + w < dist.get(v, float("inf")):\n            dist[v] = d + w\n            heapq.heappush(h, (d + w, v))\nprint(dist["B"])', ['int.dijkstra'],
        [out('Prints `3`', '3')], ['A → C → B.']),
], [('When do you use Dijkstra vs BFS?', 'Dijkstra for non-negative weights; BFS when all edges cost the same.')])
