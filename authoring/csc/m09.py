# CS Module 9: tries and union-find.
MOD[0] = 'cs-m09'

CONCEPTS.update({
    'cs.trie': 'tries for prefix search',
    'cs.dsu': 'union-find with path compression and union by rank',
    'cs.dsu-apps': 'applications of disjoint sets',
})

lesson(1, 'Tries', 15, ['cs.trie'], [
    teach('Trees of characters', '''
        A **trie** stores strings character by character: each edge is a letter, and words sharing a prefix share a path. Insert and lookup cost O(length of the word), independent of how many words are stored.

        Uses: autocomplete, spell checkers, IP routing tables.
    '''),
    pread('Nested dicts as a trie', [
        line('trie = {}', ''),
        line('for w in ["rx7", "rx8", "rotor"]:', ''),
        line('    node = trie', ''),
        line('    for ch in w: node = node.setdefault(ch, {})', ''),
        line('    node["$"] = True', '`$` marks the end of a word.'),
        line('print(sorted(trie["r"].keys()))', '', ('Letters after r?', ["['o', 'x']", "['x']"], 0, '')),
    ]),
    teach('Prefix search', '''
        Walk down the prefix, then collect every word below that node.
    '''),
    pread('Autocomplete', [
        line('trie = {}', ''),
        line('for w in ["rx7", "rx8", "rotor", "s13"]:', ''),
        line('    node = trie', ''),
        line('    for ch in w: node = node.setdefault(ch, {})', ''),
        line('    node["$"] = True', ''),
        line('def words(node, prefix):', ''),
        line('    out = [prefix] if "$" in node else []', ''),
        line('    for ch in sorted(k for k in node if k != "$"): out += words(node[ch], prefix + ch)', ''),
        line('    return out', ''),
        line('node = trie', ''),
        line('for ch in "rx": node = node[ch]', ''),
        line('print(words(node, "rx"))', '', ('Suggestions for "rx"?', ["['rx7', 'rx8']", "['rotor']"], 0, '')),
    ]),
    quiz(
        ('Lookup cost in a trie?', ['O(length of the word)', 'O(number of words)'], 0, ''),
        ('What do words with a common prefix share?', ['A path from the root', 'Nothing'], 0, ''),
    ),
    typealong('Trie class', '''
        ```
        ```
    ''', ['cs.trie'], pwalks('', [
        ('Trie with insert and contains', '', 'class Trie:\n    def __init__(self):\n        self.root = {}\n\n    def insert(self, w):\n        node = self.root\n        for ch in w:\n            node = node.setdefault(ch, {})\n        node["$"] = True\n\n    def contains(self, w):\n        node = self.root\n        for ch in w:\n            if ch not in node:\n                return False\n            node = node[ch]\n        return "$" in node\n\nt = Trie()\nfor w in ["turbo", "turbine", "tune"]:\n    t.insert(w)\nprint(t.contains("turbo"), t.contains("turb"))', '"turb" is a prefix, not a word.'),
        ('starts_with', '', 'def starts_with(self, p):\n    node = self.root\n    for ch in p:\n        if ch not in node:\n            return False\n        node = node[ch]\n    return True\n\nTrie.starts_with = starts_with\nprint(t.starts_with("turb"), t.starts_with("x"))', ''),
    ])),
    passign('Count words', '''
        Insert `["seal", "seat", "sea"]` into a nested-dict trie (using `$` as the end marker) and print how many end markers exist.
    ''', 'Prints 3', 'trie = {}\nfor w in ["seal", "seat", "sea"]:\n    node = trie\n    for ch in w:\n        node = node.setdefault(ch, {})\n    node["$"] = True\n\ndef count(node):\n    return ("$" in node) + sum(count(v) for k, v in node.items() if k != "$")\n\nprint(count(trie))', ['cs.trie'], ['Recursively count "$" keys.']),
], [('What is a trie good for?', 'Prefix searches like autocomplete.')])

lesson(2, 'Union-find', 15, ['cs.dsu'], [
    teach('Merging groups fast', '''
        **Disjoint set union** tracks which items are in the same group:

        - `find(x)`: the representative (root) of x's group
        - `union(a, b)`: merge two groups

        With **path compression** (point nodes at the root on the way up) and **union by rank** (attach the shorter tree under the taller), each operation is nearly O(1): O(α(n)), where α grows absurdly slowly.
    '''),
    pread('DSU', [
        line('parent, rank = list(range(6)), [0] * 6', ''),
        line('def find(x):', ''),
        line('    if parent[x] != x: parent[x] = find(parent[x])', 'Path compression.'),
        line('    return parent[x]', ''),
        line('def union(a, b):', ''),
        line('    ra, rb = find(a), find(b)', ''),
        line('    if ra == rb: return False', ''),
        line('    if rank[ra] < rank[rb]: ra, rb = rb, ra', ''),
        line('    parent[rb] = ra', ''),
        line('    if rank[ra] == rank[rb]: rank[ra] += 1', ''),
        line('    return True', ''),
        line('union(0, 1); union(2, 3); union(1, 3)', ''),
        line('print(find(0) == find(2), len({find(i) for i in range(6)}))', '', ('How many groups?', ['3', '2'], 0, '{0,1,2,3}, {4}, {5}.')),
    ]),
    teach('Why rank matters', '''
        Without balancing, unions can build a long chain and find becomes O(n).
    '''),
    pread('Compression flattens', [
        line('parent = [0, 0, 1, 2, 3]', 'A chain 4 → 3 → 2 → 1 → 0.'),
        line('def find(x):', ''),
        line('    if parent[x] != x: parent[x] = find(parent[x])', ''),
        line('    return parent[x]', ''),
        line('find(4)', ''),
        line('print(parent)', '', ('What do all nodes point to now?', ['0', 'Their old parent'], 0, '')),
    ]),
    quiz(
        ('What does find return?', ['The root of the group', 'The group size'], 0, ''),
        ('Two optimisations for DSU?', ['Path compression and union by rank', 'Sorting and hashing'], 0, ''),
    ),
    typealong('DSU class', '''
        ```
        ```
    ''', ['cs.dsu'], pwalks('', [
        ('A DSU with size tracking', '', 'class DSU:\n    def __init__(self, n):\n        self.parent = list(range(n))\n        self.size = [1] * n\n\n    def find(self, x):\n        while self.parent[x] != x:\n            self.parent[x] = self.parent[self.parent[x]]\n            x = self.parent[x]\n        return x\n\n    def union(self, a, b):\n        ra, rb = self.find(a), self.find(b)\n        if ra == rb:\n            return False\n        if self.size[ra] < self.size[rb]:\n            ra, rb = rb, ra\n        self.parent[rb] = ra\n        self.size[ra] += self.size[rb]\n        return True\n\nd = DSU(5)\nprint(d.union(0, 1), d.union(1, 0))', 'The second union finds them already joined.'),
        ('Group sizes after more unions', '', 'd.union(2, 3)\nd.union(0, 3)\nprint("size of 0\'s group:", d.size[d.find(0)])', ''),
    ])),
    passign('Count groups', '''
        With 7 items and unions `(0, 1), (1, 2), (4, 5)`, print the number of groups.
    ''', 'Prints 4', 'parent = list(range(7))\n\ndef find(x):\n    while parent[x] != x:\n        x = parent[x]\n    return x\n\nfor a, b in [(0, 1), (1, 2), (4, 5)]:\n    parent[find(a)] = find(b)\nprint(len({find(i) for i in range(7)}))', ['cs.dsu'], ['Count distinct roots.']),
], [('What does union-find do?', 'Tracks and merges disjoint groups in nearly constant time.')])

lesson(3, 'Using disjoint sets', 12, ['cs.dsu-apps'], [
    teach('Where DSU shines', '''
        - **Connectivity** as edges arrive over time (social networks, circuits)
        - **Cycle detection** in undirected graphs: an edge inside one group closes a cycle
        - **Kruskal's MST** (Module 14)
        - **Image segmentation**, percolation, equivalence of variables in compilers
    '''),
    pread('Cycle detection', [
        line('parent = list(range(4))', ''),
        line('def find(x):', ''),
        line('    while parent[x] != x: x = parent[x]', ''),
        line('    return x', ''),
        line('for a, b in [(0, 1), (1, 2), (2, 0), (2, 3)]:', ''),
        line('    ra, rb = find(a), find(b)', ''),
        line('    if ra == rb: print("cycle at", (a, b))', ''),
        line('    else: parent[ra] = rb', ''),
    ]),
    teach('Online connectivity', '''
        Answer "are these two connected?" after each new link without re-running BFS.
    '''),
    pread('Connected yet?', [
        line('parent = list(range(4))', ''),
        line('def find(x):', ''),
        line('    while parent[x] != x: x = parent[x]', ''),
        line('    return x', ''),
        line('for a, b in [(0, 1), (2, 3), (1, 2)]:', ''),
        line('    parent[find(a)] = find(b)', ''),
        line('    print((a, b), "0~3:", find(0) == find(3))', '', ('After which edge are 0 and 3 connected?', ['(1, 2)', '(2, 3)'], 0, '')),
    ]),
    quiz(
        ('An undirected edge inside one group means?', ['A cycle', 'A bridge'], 0, ''),
        ('Advantage over BFS for changing graphs?', ['No need to recompute after each edge', 'Finds shortest paths'], 0, ''),
    ),
    typealong('Redundant connection', '''
        ```
        ```
    ''', ['cs.dsu-apps', 'cs.dsu'], pwalks('', [
        ('DSU helpers for 1-indexed nodes', '', 'parent = list(range(6))\n\ndef find(x):\n    while parent[x] != x:\n        parent[x] = parent[parent[x]]\n        x = parent[x]\n    return x\n\nprint("ready", len(parent) - 1, "nodes")', ''),
        ('Return the first edge that closes a cycle', '', 'edges = [(1, 2), (2, 3), (3, 4), (1, 4), (1, 5)]\nfor a, b in edges:\n    ra, rb = find(a), find(b)\n    if ra == rb:\n        print("redundant:", (a, b))\n        break\n    parent[ra] = rb', ''),
    ])),
    passign('Friend circles', '''
        People 0-5 with friendships `[(0, 1), (2, 3), (3, 4)]`: print the size of the largest friend circle.
    ''', 'Prints 3', 'parent = list(range(6))\n\ndef find(x):\n    while parent[x] != x:\n        x = parent[x]\n    return x\n\nfor a, b in [(0, 1), (2, 3), (3, 4)]:\n    parent[find(a)] = find(b)\nfrom collections import Counter\nprint(max(Counter(find(i) for i in range(6)).values()))', ['cs.dsu-apps'], ['Count members per root.']),
], [('Name three uses of union-find.', 'Connectivity, cycle detection, Kruskal\'s MST.')])
