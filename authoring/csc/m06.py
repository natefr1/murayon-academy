# CS Module 6: trees.
MOD[0] = 'cs-m06'

CONCEPTS.update({
    'cs.trees': 'binary trees and traversals',
    'cs.bst': 'binary search trees',
    'cs.balanced': 'balanced trees',
})

TNODE = 'class T:\n    def __init__(self, v, left=None, right=None):\n        self.v, self.left, self.right = v, left, right\n\n'

lesson(1, 'Binary trees', 15, ['cs.trees'], [
    teach('Hierarchies', '''
        A **binary tree** node has a value and up to two children. Vocabulary: root, leaf, height (longest root-to-leaf path), subtree.

        Traversals visit every node: **preorder** (node, left, right), **inorder** (left, node, right), **postorder** (left, right, node), and **level order** (BFS).
    '''),
    pread('Traversals', [
        line(TNODE.strip(), ''),
        line('root = T(2, T(1), T(3, None, T(4)))', ''),
        line('def pre(t): return [t.v] + pre(t.left) + pre(t.right) if t else []', ''),
        line('def ino(t): return ino(t.left) + [t.v] + ino(t.right) if t else []', ''),
        line('print(pre(root), ino(root))', '', ('Inorder result?', ['[1, 2, 3, 4]', '[2, 1, 3, 4]'], 0, '')),
    ]),
    teach('Height', '''
        `height(t) = 1 + max(height(left), height(right))`, with an empty tree having height 0.
    '''),
    pread('Height and size', [
        line(TNODE.strip(), ''),
        line('root = T(2, T(1), T(3, None, T(4)))', ''),
        line('def height(t): return 0 if t is None else 1 + max(height(t.left), height(t.right))', ''),
        line('def size(t): return 0 if t is None else 1 + size(t.left) + size(t.right)', ''),
        line('print(height(root), size(root))', '', ('Height?', ['3', '4'], 0, '')),
    ]),
    quiz(
        ('Inorder visits?', ['left, node, right', 'node, left, right'], 0, ''),
        ('What is a leaf?', ['A node with no children', 'The root'], 0, ''),
    ),
    typealong('Level order', '''
        ```
        [[1], [2, 3], [4, 5]]
        ```
    ''', ['cs.trees'], pwalks(TNODE, [
        ('Build a small tree', '', 'root = T(1, T(2, T(4)), T(3, None, T(5)))\nprint("root", root.v)', ''),
        ('Breadth-first, one list per level', '', 'from collections import deque\nlevels, q = [], deque([root])\nwhile q:\n    level = []\n    for _ in range(len(q)):\n        t = q.popleft()\n        level.append(t.v)\n        for c in (t.left, t.right):\n            if c:\n                q.append(c)\n    levels.append(level)\nprint(levels)', ''),
    ]), start=TNODE),
    passign('Count leaves', '''
        Count the leaves of `T(1, T(2, T(4), T(5)), T(3))` recursively and print it.
    ''', 'Prints 3', TNODE + 'def leaves(t):\n    if t is None:\n        return 0\n    if t.left is None and t.right is None:\n        return 1\n    return leaves(t.left) + leaves(t.right)\n\nprint(leaves(T(1, T(2, T(4), T(5)), T(3))))', ['cs.trees'], ['A leaf has no children.'], start=TNODE),
], [('Four tree traversals?', 'Preorder, inorder, postorder and level order.')])

lesson(2, 'Binary search trees', 15, ['cs.bst'], [
    teach('Ordered trees', '''
        In a **BST**, every key in the left subtree is smaller and every key in the right subtree is larger. Search, insert and delete follow one path: **O(h)** where h is the height. An inorder traversal yields sorted order.
    '''),
    pread('Insert and search', [
        line(TNODE.strip(), ''),
        line('def insert(t, v):', ''),
        line('    if t is None: return T(v)', ''),
        line('    if v < t.v: t.left = insert(t.left, v)', ''),
        line('    else: t.right = insert(t.right, v)', ''),
        line('    return t', ''),
        line('root = None', ''),
        line('for v in [50, 30, 70, 20, 40]: root = insert(root, v)', ''),
        line('def ino(t): return ino(t.left) + [t.v] + ino(t.right) if t else []', ''),
        line('print(ino(root))', '', ('Is inorder sorted?', ['Yes', 'No'], 0, '')),
    ]),
    teach('Degenerate trees', '''
        Inserting sorted keys builds a "tree" that is really a linked list: height n, so O(n) operations.
    '''),
    pread('Sorted inserts', [
        line(TNODE.strip(), ''),
        line('def insert(t, v):', ''),
        line('    if t is None: return T(v)', ''),
        line('    if v < t.v: t.left = insert(t.left, v)', ''),
        line('    else: t.right = insert(t.right, v)', ''),
        line('    return t', ''),
        line('def height(t): return 0 if t is None else 1 + max(height(t.left), height(t.right))', ''),
        line('root = None', ''),
        line('for v in range(1, 11): root = insert(root, v)', ''),
        line('print(height(root))', '', ('Height for 10 sorted keys?', ['10', '4'], 0, '')),
    ]),
    quiz(
        ('Cost of BST search?', ['O(height)', 'O(1)'], 0, ''),
        ('Inserting sorted keys produces?', ['A degenerate, list-like tree', 'A balanced tree'], 0, ''),
    ),
    typealong('BST search', '''
        ```
        40: found in 3 steps
        65: missing after 3 steps
        ```
    ''', ['cs.bst', 'cs.trees'], pwalks(TNODE, [
        ('Build a BST by inserting values', '', 'def insert(t, v):\n    if t is None:\n        return T(v)\n    if v < t.v:\n        t.left = insert(t.left, v)\n    else:\n        t.right = insert(t.right, v)\n    return t\n\nroot = None\nfor v in [50, 30, 70, 20, 40, 60, 80]:\n    root = insert(root, v)\nprint("root", root.v)', ''),
        ('Search, counting the nodes visited', '', 'def search(t, v):\n    steps = 0\n    while t:\n        steps += 1\n        if v == t.v:\n            return True, steps\n        t = t.left if v < t.v else t.right\n    return False, steps\n\nfor v in (40, 65):\n    found, steps = search(root, v)\n    print(f"{v}: found in {steps} steps" if found else f"{v}: missing after {steps} steps")', ''),
    ]), start=TNODE),
    passign('Minimum', '''
        Build a BST from `[8, 3, 10, 1, 6]` and print its minimum by walking left from the root.
    ''', 'Prints 1', TNODE + 'def insert(t, v):\n    if t is None:\n        return T(v)\n    if v < t.v:\n        t.left = insert(t.left, v)\n    else:\n        t.right = insert(t.right, v)\n    return t\n\nroot = None\nfor v in [8, 3, 10, 1, 6]:\n    root = insert(root, v)\nt = root\nwhile t.left:\n    t = t.left\nprint(t.v)', ['cs.bst'], ['The minimum is the leftmost node.'], start=TNODE),
], [('BST property?', 'Left subtree smaller, right subtree larger, at every node.')])

lesson(3, 'Balanced trees', 12, ['cs.balanced'], [
    teach('Guaranteeing O(log n)', '''
        Self-balancing trees keep the height O(log n) after every insert/delete:

        - **AVL**: subtree heights differ by at most 1; fixes with rotations
        - **red-black**: looser rules, fewer rotations (Java TreeMap, C++ map, Linux scheduler)
        - **B-trees**: many keys per node, shallow and disk-friendly (databases, filesystems)

        The core tool is a **rotation**, which re-hangs nodes without breaking BST order.
    '''),
    pread('Balance factor', [
        line(TNODE.strip(), ''),
        line('def h(t): return 0 if t is None else 1 + max(h(t.left), h(t.right))', ''),
        line('chain = T(1, None, T(2, None, T(3)))', 'Right-heavy.'),
        line('print(h(chain.left) - h(chain.right))', 'Balance factor of the root.', ('Is it balanced (|bf| ≤ 1)?', ['No', 'Yes'], 0, '')),
    ]),
    teach('Left rotation', '''
        For a right-heavy node x with right child y: y becomes the root, x becomes y's left child, and y's old left subtree becomes x's right.
    '''),
    pread('Rotate left', [
        line(TNODE.strip(), ''),
        line('def h(t): return 0 if t is None else 1 + max(h(t.left), h(t.right))', ''),
        line('def rotate_left(x): y = x.right; x.right = y.left; y.left = x; return y', ''),
        line('root = rotate_left(T(1, None, T(2, None, T(3))))', ''),
        line('print(root.v, root.left.v, root.right.v, h(root))', '', ('New root?', ['2', '1'], 0, '')),
    ]),
    quiz(
        ('Why balance a BST?', ['Keep height O(log n)', 'Sort the keys'], 0, ''),
        ('Which tree do databases use?', ['B-trees', 'AVL trees'], 0, ''),
    ),
    typealong('Balanced from sorted', '''
        ```
        height 4 for 10 keys
        ```
    ''', ['cs.balanced', 'cs.bst'], pwalks(TNODE, [
        ('Build a balanced BST from a sorted list by picking middles', '', 'def build(xs):\n    if not xs:\n        return None\n    mid = len(xs) // 2\n    return T(xs[mid], build(xs[:mid]), build(xs[mid + 1:]))\n\nroot = build(list(range(1, 11)))\nprint("root", root.v)', ''),
        ('Its height stays logarithmic', '', 'def h(t):\n    return 0 if t is None else 1 + max(h(t.left), h(t.right))\n\nprint(f"height {h(root)} for 10 keys")', ''),
    ]), start=TNODE),
    passign('Is it balanced', '''
        Write `balanced(t)` returning True if every node's subtree heights differ by at most 1. Print it for `T(2, T(1), T(3))` and for `T(1, None, T(2, None, T(3)))`.
    ''', 'Prints True then False', TNODE + 'def h(t):\n    return 0 if t is None else 1 + max(h(t.left), h(t.right))\n\ndef balanced(t):\n    if t is None:\n        return True\n    return abs(h(t.left) - h(t.right)) <= 1 and balanced(t.left) and balanced(t.right)\n\nprint(balanced(T(2, T(1), T(3))))\nprint(balanced(T(1, None, T(2, None, T(3)))))', ['cs.balanced'], ['Check every node.'], start=TNODE),
], [('What keeps AVL and red-black trees fast?', 'Rotations that keep the height O(log n).')])
