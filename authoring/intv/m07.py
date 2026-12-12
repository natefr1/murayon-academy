# Interview Module 7: BFS and DFS.
MOD[0] = 'int-m07'

CONCEPTS.update({
    'int.graphs': 'graphs as adjacency lists',
    'int.bfs': 'breadth-first search and shortest paths',
    'int.dfs': 'depth-first search and grids',
})

lesson(1, 'Graphs in interviews', 12, ['int.graphs'], [
    teach('Nodes and edges', '''
        Many problems are graphs in disguise: courses with prerequisites, cities and roads, friends, grid cells. Represent them as an **adjacency list**: `{node: [neighbours]}`.

        Build it from an edge list with `defaultdict(list)`; add both directions for undirected graphs.
    '''),
    sread('Edge list to adjacency', [
        line('from collections import defaultdict', ''),
        line('edges = [("A", "B"), ("A", "C"), ("B", "D")]', ''),
        line('g = defaultdict(list)', ''),
        line('for u, v in edges: g[u].append(v); g[v].append(u)', 'Undirected: both ways.'),
        line('print(dict(g))', '', ('Neighbours of B?', ["`['A', 'D']`", "`['D']`"], 0, '')),
    ], output="{'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A'], 'D': ['B']}"),
    teach('Degree', '''
        A node's degree is its number of neighbours: `len(g[node])`. In a directed graph, track in-degree separately (used in topological sort).
    '''),
    sread('Degrees', [
        line('g = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}', ''),
        line('print({n: len(nb) for n, nb in g.items()})', '', ('Degree of A?', ['2', '1'], 0, '')),
    ], output="{'A': 2, 'B': 1, 'C': 1}"),
    quiz(
        ('Common graph representation in interviews?', ['Adjacency list', 'Adjacency matrix only'], 0, ''),
        ('For an undirected edge u-v you add?', ['Both directions', 'Only u → v'], 0, ''),
    ),
    typealong('Friend graph', '''
        ```
        Ava has 2 friends
        most connected: Ava
        ```
    ''', ['int.graphs'], [
        walk('Build an undirected graph from pairs', '', '', 'from collections import defaultdict\npairs = [("Ava", "Sam"), ("Ava", "Leo"), ("Sam", "Mia")]\ng = defaultdict(list)\nfor a, b in pairs:\n    g[a].append(b)\n    g[b].append(a)\nprint("Ava has", len(g["Ava"]), "friends")', '', [out('graph', 'Ava has 2 friends')]),
        walk('Find the most connected person (first in insertion order on ties)', '', '', 'print("most connected:", max(g, key=lambda n: len(g[n])))', '', [out('max', 'Ava has 2 friends\nmost connected: Ava')]),
    ]),
    assignment('Count edges', '''
        For the undirected adjacency `{"A": ["B", "C"], "B": ["A"], "C": ["A"]}`, print the number of edges (sum of degrees / 2): `2`.
    ''', ['Prints `2`'],
        'g = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}\nprint(sum(len(v) for v in g.values()) // 2)', ['int.graphs'],
        [out('Prints `2`', '2')], ['Each edge counted twice.']),
], [('What is an adjacency list?', 'A map from each node to the list of its neighbours.')])

lesson(2, 'BFS', 15, ['int.bfs'], [
    teach('Level by level', '''
        **Breadth-first search** explores neighbours in waves using a queue. In an unweighted graph the first time BFS reaches a node is via a **shortest path**.

        ```python
        q = deque([start]); dist = {start: 0}
        while q:
            u = q.popleft()
            for v in g[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        ```
    '''),
    sread('Distances from A', [
        line('from collections import deque', ''),
        line('g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": ["E"], "E": []}', ''),
        line('dist, q = {"A": 0}, deque(["A"])', ''),
        line('while q:', ''),
        line('    u = q.popleft()', ''),
        line('    for v in g[u]:', ''),
        line('        if v not in dist: dist[v] = dist[u] + 1; q.append(v)', ''),
        line('print(dist)', '', ('Distance to E?', ['3', '4'], 0, '')),
    ], output="{'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 3}"),
    teach('Grids are graphs', '''
        Each cell is a node; its neighbours are up/down/left/right cells that are in bounds and open. BFS gives the fewest moves.
    '''),
    sread('Grid neighbours', [
        line('grid = ["..#", "...", "#.."]', ''),
        line('r, c = 1, 1', ''),
        line('nbrs = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)) if grid[r + dr][c + dc] == "."]', ''),
        line('print(sorted(nbrs))', '', ('How many open neighbours?', ['4', '3'], 0, '')),
    ], output='[(0, 1), (1, 0), (1, 2), (2, 1)]'),
    quiz(
        ('Which data structure drives BFS?', ['A queue', 'A stack'], 0, ''),
        ('BFS finds shortest paths in?', ['Unweighted graphs', 'Any weighted graph'], 0, ''),
    ),
    typealong('Shortest grid path', '''
        ```
        fewest moves: 6
        ```
    ''', ['int.bfs', 'int.graphs'], [
        walk('Set up a grid with walls', '', '', 'from collections import deque\ngrid = [\n    "...#",\n    ".#..",\n    "...#",\n    "#...",\n]\nR, C = len(grid), len(grid[0])', '', [pattern('grid', r'grid\s*=\s*\[', 'Create the grid.')]),
        walk('BFS from top-left to bottom-right', '', '', 'dist = {(0, 0): 0}\nq = deque([(0, 0)])\nwhile q:\n    r, c = q.popleft()\n    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n        nr, nc = r + dr, c + dc\n        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == "." and (nr, nc) not in dist:\n            dist[(nr, nc)] = dist[(r, c)] + 1\n            q.append((nr, nc))\nprint("fewest moves:", dist[(R - 1, C - 1)])', '', [out('bfs', 'fewest moves: 6')]),
    ]),
    assignment('Levels', '''
        BFS from 1 in `{1: [2, 3], 2: [4], 3: [4], 4: []}` and print the distance to 4: `2`.
    ''', ['Prints `2`'],
        'from collections import deque\ng = {1: [2, 3], 2: [4], 3: [4], 4: []}\ndist, q = {1: 0}, deque([1])\nwhile q:\n    u = q.popleft()\n    for v in g[u]:\n        if v not in dist:\n            dist[v] = dist[u] + 1\n            q.append(v)\nprint(dist[4])', ['int.bfs'],
        [out('Prints `2`', '2')], ['Same template.']),
], [('Why does BFS give shortest paths?', 'It reaches nodes in order of distance, level by level.')])

lesson(3, 'DFS', 15, ['int.dfs'], [
    teach('Go deep first', '''
        **Depth-first search** follows one path as far as possible before backtracking: recursion or an explicit stack. Use it for connectivity, counting components, flood fill, cycle detection, and exploring all paths.

        Mark nodes as visited **before** recursing to avoid infinite loops.
    '''),
    sread('Connected components', [
        line('g = {1: [2], 2: [1], 3: [4], 4: [3], 5: []}', ''),
        line('seen = set()', ''),
        line('def dfs(u):', ''),
        line('    seen.add(u)', ''),
        line('    for v in g[u]:', ''),
        line('        if v not in seen: dfs(v)', ''),
        line('count = 0', ''),
        line('for n in g:', ''),
        line('    if n not in seen: dfs(n); count += 1', ''),
        line('print(count)', '', ('How many components?', ['3', '2'], 0, '{1,2}, {3,4}, {5}.')),
    ], output='3'),
    teach('Flood fill', '''
        Number of islands: scan the grid; each unvisited land cell starts a DFS that marks its whole island.
    '''),
    sread('Iterative DFS', [
        line('g = {"A": ["B", "C"], "B": ["D"], "C": [], "D": []}', ''),
        line('stack, order, seen = ["A"], [], set()', ''),
        line('while stack:', ''),
        line('    u = stack.pop()', ''),
        line('    if u in seen: continue', ''),
        line('    seen.add(u); order.append(u)', ''),
        line('    stack.extend(reversed(g[u]))', 'Reversed so B is visited before C.'),
        line('print(order)', '', ('Visit order?', ["`['A', 'B', 'D', 'C']`", "`['A', 'B', 'C', 'D']`"], 0, '')),
    ], output="['A', 'B', 'D', 'C']"),
    quiz(
        ('DFS uses which structure?', ['A stack (or recursion)', 'A queue'], 0, ''),
        ('Why mark visited before exploring neighbours?', ['Avoid infinite loops on cycles', 'For speed only'], 0, ''),
    ),
    typealong('Number of islands', '''
        ```
        islands: 3
        ```
    ''', ['int.dfs'], [
        walk('Grid as a list of lists', '', '', 'grid = [list(row) for row in ["11000", "11000", "00100", "00011"]]\nR, C = len(grid), len(grid[0])', '', [pattern('grid', r'grid\s*=\s*\[list\(row\)', 'Build the grid.')]),
        walk('Sink each island with DFS and count', '', '', 'def sink(r, c):\n    if r < 0 or c < 0 or r >= R or c >= C or grid[r][c] != "1":\n        return\n    grid[r][c] = "0"\n    sink(r + 1, c)\n    sink(r - 1, c)\n    sink(r, c + 1)\n    sink(r, c - 1)\n\ncount = 0\nfor r in range(R):\n    for c in range(C):\n        if grid[r][c] == "1":\n            sink(r, c)\n            count += 1\nprint("islands:", count)', '', [out('islands', 'islands: 3')]),
    ]),
    assignment('Path exists', '''
        In the directed graph `{"a": ["b"], "b": ["c"], "c": [], "d": ["a"]}`, use DFS to print whether c is reachable from a (`True`) and whether d is reachable from a (`False`).
    ''', ['Prints `True` then `False`'],
        'g = {"a": ["b"], "b": ["c"], "c": [], "d": ["a"]}\n\ndef reach(src, dst, seen=None):\n    if seen is None:\n        seen = set()\n    if src == dst:\n        return True\n    seen.add(src)\n    return any(reach(v, dst, seen) for v in g[src] if v not in seen)\n\nprint(reach("a", "c"))\nprint(reach("a", "d"))', ['int.dfs'],
        [out('Prints `True` then `False`', 'True\nFalse')], ['Recurse into unvisited neighbours.']),
], [('BFS vs DFS?', 'BFS: shortest paths, level order. DFS: connectivity, exhaustive exploration.')])
