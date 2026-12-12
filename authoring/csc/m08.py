# CS Module 8: graphs.
MOD[0] = 'cs-m08'

CONCEPTS.update({
    'cs.graphrep': 'graph representations',
    'cs.traversal': 'BFS and DFS',
    'cs.topo': 'topological order and cycle detection',
})

lesson(1, 'Representations', 12, ['cs.graphrep'], [
    teach('Vertices and edges', '''
        A **graph** G = (V, E): vertices joined by edges, **directed** or **undirected**, optionally **weighted**.

        - **adjacency list**: `{v: [neighbours]}`, space O(V + E): best for sparse graphs (most real ones)
        - **adjacency matrix**: V×V grid, O(V²) space, O(1) edge check: best for dense graphs
    '''),
    pread('List and matrix', [
        line('edges = [(0, 1), (0, 2), (1, 2), (2, 3)]', ''),
        line('adj = {v: [] for v in range(4)}', ''),
        line('M = [[0] * 4 for _ in range(4)]', ''),
        line('for u, v in edges: adj[u].append(v); adj[v].append(u); M[u][v] = M[v][u] = 1', ''),
        line('print(adj[2], M[0][3])', '', ('Is there an edge 0-3?', ['No', 'Yes'], 0, '')),
    ]),
    teach('Degree and density', '''
        In an undirected graph the degrees sum to 2|E|. A graph is dense when |E| is close to V².
    '''),
    pread('Handshake lemma', [
        line('adj = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}', ''),
        line('print(sum(len(n) for n in adj.values()) // 2)', 'Number of edges.', ('Edges?', ['4', '8'], 0, '')),
    ]),
    quiz(
        ('Best representation for a sparse graph?', ['Adjacency list', 'Adjacency matrix'], 0, ''),
        ('Space of an adjacency matrix?', ['O(V²)', 'O(V + E)'], 0, ''),
    ),
    typealong('Road network', '''
        ```
        Houston: ['Austin', 'Dallas']
        degree of Austin: 2
        ```
    ''', ['cs.graphrep'], pwalks('', [
        ('Build an undirected adjacency list', '', 'from collections import defaultdict\nroads = [("Houston", "Austin"), ("Houston", "Dallas"), ("Austin", "Dallas")]\ng = defaultdict(list)\nfor a, b in roads:\n    g[a].append(b)\n    g[b].append(a)\nprint("Houston:", g["Houston"])', ''),
        ('A degree query', '', 'print("degree of Austin:", len(g["Austin"]))', ''),
    ])),
    passign('Matrix check', '''
        From edges `[(0, 1), (1, 2)]` on 3 vertices, build an adjacency matrix and print row 1.
    ''', 'Prints [1, 0, 1]', 'M = [[0] * 3 for _ in range(3)]\nfor u, v in [(0, 1), (1, 2)]:\n    M[u][v] = M[v][u] = 1\nprint(M[1])', ['cs.graphrep'], ['Set both directions.']),
], [('Adjacency list vs matrix?', 'List: O(V+E) space, good for sparse graphs. Matrix: O(V²), O(1) edge checks.')])

lesson(2, 'BFS and DFS', 15, ['cs.traversal'], [
    teach('Exploring a graph', '''
        - **BFS** uses a queue, visits by distance: shortest paths in unweighted graphs
        - **DFS** uses a stack/recursion, goes deep first: connectivity, cycles, topological sort

        Both are **O(V + E)**. Always track visited vertices so cycles don't loop forever.
    '''),
    pread('BFS distances', [
        line('from collections import deque', ''),
        line('g = {0: [1, 2], 1: [3], 2: [3], 3: [4], 4: []}', ''),
        line('dist, q = {0: 0}, deque([0])', ''),
        line('while q:', ''),
        line('    u = q.popleft()', ''),
        line('    for v in g[u]:', ''),
        line('        if v not in dist: dist[v] = dist[u] + 1; q.append(v)', ''),
        line('print(dist)', '', ('Distance to 4?', ['3', '4'], 0, '')),
    ]),
    teach('DFS order', '''
        Recursive DFS: visit, mark, recurse into unvisited neighbours.
    '''),
    pread('DFS', [
        line('g = {0: [1, 2], 1: [3], 2: [3], 3: [4], 4: []}', ''),
        line('seen, order = set(), []', ''),
        line('def dfs(u):', ''),
        line('    seen.add(u); order.append(u)', ''),
        line('    for v in g[u]:', ''),
        line('        if v not in seen: dfs(v)', ''),
        line('dfs(0); print(order)', '', ('Is 2 visited before 3?', ['No', 'Yes'], 0, 'DFS goes 0 → 1 → 3 → 4 first.')),
    ]),
    quiz(
        ('Which finds shortest unweighted paths?', ['BFS', 'DFS'], 0, ''),
        ('Complexity of BFS/DFS?', ['O(V + E)', 'O(V²) always'], 0, ''),
    ),
    typealong('Connected components', '''
        ```
        components: [[0, 1, 2], [3, 4], [5]]
        ```
    ''', ['cs.traversal', 'cs.graphrep'], pwalks('', [
        ('An undirected graph with three pieces', '', 'g = {0: [1], 1: [0, 2], 2: [1], 3: [4], 4: [3], 5: []}\nprint("vertices", len(g))', ''),
        ('DFS from each unvisited vertex', '', 'seen, comps = set(), []\n\ndef dfs(u, comp):\n    seen.add(u)\n    comp.append(u)\n    for v in g[u]:\n        if v not in seen:\n            dfs(v, comp)\n\nfor u in g:\n    if u not in seen:\n        comp = []\n        dfs(u, comp)\n        comps.append(sorted(comp))\nprint("components:", comps)', ''),
    ])),
    passign('Reachable', '''
        Using BFS on `{"a": ["b"], "b": ["c"], "c": [], "d": ["a"]}`, print the sorted list of vertices reachable from `"a"`.
    ''', "Prints ['a', 'b', 'c']", 'from collections import deque\ng = {"a": ["b"], "b": ["c"], "c": [], "d": ["a"]}\nseen, q = {"a"}, deque(["a"])\nwhile q:\n    u = q.popleft()\n    for v in g[u]:\n        if v not in seen:\n            seen.add(v)\n            q.append(v)\nprint(sorted(seen))', ['cs.traversal'], ['Collect visited vertices.']),
], [('BFS vs DFS data structure?', 'BFS uses a queue; DFS uses a stack or recursion.')])

lesson(3, 'Topological order', 15, ['cs.topo'], [
    teach('Ordering dependencies', '''
        A **topological order** of a directed acyclic graph (DAG) lists each vertex before everything it points to: build steps, course prerequisites, spreadsheet formulas.

        Two algorithms: **Kahn's** (repeatedly remove vertices with in-degree 0) and **DFS postorder reversed**. If no order exists, the graph has a **cycle**.
    '''),
    pread('DFS-based topological sort', [
        line('g = {"wiring": ["ecu"], "fuel": ["tune"], "ecu": ["tune"], "tune": []}', ''),
        line('seen, post = set(), []', ''),
        line('def dfs(u):', ''),
        line('    seen.add(u)', ''),
        line('    for v in g[u]:', ''),
        line('        if v not in seen: dfs(v)', ''),
        line('    post.append(u)', 'Added after all descendants.'),
        line('for u in g:', ''),
        line('    if u not in seen: dfs(u)', ''),
        line('print(post[::-1])', '', ('What is last?', ['tune', 'wiring'], 0, '')),
    ]),
    teach('Cycle detection with colours', '''
        DFS with three states: white (unvisited), grey (on the current path), black (done). Reaching a grey vertex means a cycle.
    '''),
    pread('Cycle check', [
        line('g = {"a": ["b"], "b": ["c"], "c": ["a"]}', ''),
        line('state = {v: 0 for v in g}', '0 white, 1 grey, 2 black.'),
        line('def has_cycle(u):', ''),
        line('    state[u] = 1', ''),
        line('    for v in g[u]:', ''),
        line('        if state[v] == 1 or (state[v] == 0 and has_cycle(v)): return True', ''),
        line('    state[u] = 2; return False', ''),
        line('print(has_cycle("a"))', '', ('Cycle?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('Topological order exists only for?', ['DAGs', 'Undirected graphs'], 0, ''),
        ('A grey vertex reached again means?', ['A cycle', 'A dead end'], 0, ''),
    ),
    typealong('Kahn\'s algorithm', '''
        ```
        order: ['lint', 'test', 'build', 'deploy']
        ```
    ''', ['cs.topo', 'cs.traversal'], pwalks('', [
        ('Compute in-degrees', '', 'from collections import deque\ng = {"lint": ["test"], "test": ["build"], "build": ["deploy"], "deploy": []}\nindeg = {v: 0 for v in g}\nfor u in g:\n    for v in g[u]:\n        indeg[v] += 1\nprint("in-degrees:", indeg)', ''),
        ('Remove zero in-degree vertices repeatedly', '', 'q = deque(v for v in g if indeg[v] == 0)\norder = []\nwhile q:\n    u = q.popleft()\n    order.append(u)\n    for v in g[u]:\n        indeg[v] -= 1\n        if indeg[v] == 0:\n            q.append(v)\nprint("order:", order)', ''),
    ])),
    passign('Impossible plan', '''
        Run Kahn's algorithm on `{"a": ["b"], "b": ["a"]}` and print whether every vertex was ordered.
    ''', 'Prints False', 'from collections import deque\ng = {"a": ["b"], "b": ["a"]}\nindeg = {v: 0 for v in g}\nfor u in g:\n    for v in g[u]:\n        indeg[v] += 1\nq = deque(v for v in g if indeg[v] == 0)\norder = []\nwhile q:\n    u = q.popleft()\n    order.append(u)\n    for v in g[u]:\n        indeg[v] -= 1\n        if indeg[v] == 0:\n            q.append(v)\nprint(len(order) == len(g))', ['cs.topo'], ['A cycle leaves vertices unordered.']),
], [('What is a topological order?', 'A vertex order where every edge points forward; it exists only for DAGs.')])
