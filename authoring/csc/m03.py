# CS Module 3: linked lists.
MOD[0] = 'cs-m03'

CONCEPTS.update({
    'cs.singly': 'singly linked lists',
    'cs.doubly': 'doubly linked lists and sentinels',
    'cs.circular': 'circular lists and when lists beat arrays',
})

NODE = 'class Node:\n    def __init__(self, val, next=None):\n        self.val, self.next = val, next\n\n'

lesson(1, 'Singly linked lists', 15, ['cs.singly'], [
    teach('Nodes and pointers', '''
        A linked list stores each element in a **node** with a pointer to the next. No contiguous block: inserting at the head is **O(1)**, but reaching element i takes **O(i)**.

        The list is just a reference to its **head**; the last node points to `None`.
    '''),
    pread('Push to the front', [
        line(NODE.strip(), ''),
        line('head = None', ''),
        line('for v in [3, 2, 1]: head = Node(v, head)', 'Each push is O(1).'),
        line('out, n = [], head', ''),
        line('while n: out.append(n.val); n = n.next', ''),
        line('print(out)', '', ('Order?', ['[1, 2, 3]', '[3, 2, 1]'], 0, '')),
    ]),
    teach('Deleting a node', '''
        To remove a node you need the one **before** it: `prev.next = node.next`. Deleting the head just moves the head.
    '''),
    pread('Remove a value', [
        line(NODE.strip(), ''),
        line('head = Node(1, Node(2, Node(3)))', ''),
        line('prev = head', ''),
        line('while prev.next and prev.next.val != 2: prev = prev.next', ''),
        line('prev.next = prev.next.next', 'Skip over the 2.'),
        line('print(head.val, head.next.val, head.next.next)', '', ('What follows 1 now?', ['3', '2'], 0, '')),
    ]),
    quiz(
        ('Cost to insert at the head?', ['O(1)', 'O(n)'], 0, ''),
        ('Cost to read the i-th element?', ['O(i)', 'O(1)'], 0, ''),
    ),
    typealong('LinkedList class', '''
        ```
        [3, 2, 1]
        found 2: True
        ```
    ''', ['cs.singly'], pwalks(NODE, [
        ('A list with push_front and to_list', '', 'class LinkedList:\n    def __init__(self):\n        self.head = None\n\n    def push_front(self, v):\n        self.head = Node(v, self.head)\n\n    def to_list(self):\n        out, n = [], self.head\n        while n:\n            out.append(n.val)\n            n = n.next\n        return out\n\nll = LinkedList()\nfor v in (1, 2, 3):\n    ll.push_front(v)\nprint(ll.to_list())', ''),
        ('A contains method (O(n))', '', 'def contains(self, v):\n    n = self.head\n    while n:\n        if n.val == v:\n            return True\n        n = n.next\n    return False\n\nLinkedList.contains = contains\nprint("found 2:", ll.contains(2))', ''),
    ]), start=NODE),
    passign('Sum a list', '''
        Build `Node(4, Node(5, Node(6)))` and print the sum of its values by walking the nodes.
    ''', 'Prints 15', NODE + 'head = Node(4, Node(5, Node(6)))\ntotal, n = 0, head\nwhile n:\n    total += n.val\n    n = n.next\nprint(total)', ['cs.singly'], ['Walk until None.'], start=NODE),
], [('Linked list vs array for indexing?', 'Arrays index in O(1); linked lists need O(i) traversal.')])

lesson(2, 'Doubly linked lists', 15, ['cs.doubly'], [
    teach('Both directions', '''
        Each node has `prev` and `next`, so you can walk backwards and delete a node in **O(1)** when you already hold it. Used for LRU caches, browser history, text editor buffers.

        **Sentinel** (dummy) head and tail nodes remove all the "is this the first node?" special cases.
    '''),
    pread('Sentinels', [
        line('class DNode:', ''),
        line('    def __init__(self, v=None): self.v, self.prev, self.next = v, None, None', ''),
        line('head, tail = DNode(), DNode()', 'Sentinels hold no data.'),
        line('head.next, tail.prev = tail, head', ''),
        line('def insert_before(node, v):', ''),
        line('    n = DNode(v); n.prev, n.next = node.prev, node; node.prev.next = n; node.prev = n; return n', ''),
        line('a = insert_before(tail, "a"); b = insert_before(tail, "b")', ''),
        line('print(head.next.v, tail.prev.v, a.next.v)', '', ('What is after a?', ['b', 'tail'], 0, '')),
    ]),
    teach('O(1) unlink', '''
        `node.prev.next = node.next; node.next.prev = node.prev`: no search needed.
    '''),
    pread('Unlink', [
        line('class DNode:', ''),
        line('    def __init__(self, v): self.v, self.prev, self.next = v, None, None', ''),
        line('a, b, c = DNode(1), DNode(2), DNode(3)', ''),
        line('a.next, b.prev, b.next, c.prev = b, a, c, b', ''),
        line('b.prev.next, b.next.prev = b.next, b.prev', 'Remove b.'),
        line('print(a.next.v, c.prev.v)', '', ('Neighbours of a and c now?', ['3 and 1', '2 and 2'], 0, '')),
    ]),
    quiz(
        ('Why sentinel nodes?', ['They remove edge cases', 'They store metadata'], 0, ''),
        ('Cost to unlink a node you hold?', ['O(1)', 'O(n)'], 0, ''),
    ),
    typealong('Browser history', '''
        ```
        at: /parts
        back: /home
        forward: /parts
        ```
    ''', ['cs.doubly'], pwalks('', [
        ('Pages as doubly linked nodes', '', 'class Page:\n    def __init__(self, url, prev=None):\n        self.url, self.prev, self.next = url, prev, None\n\nhome = Page("/home")\nparts = Page("/parts", home)\nhome.next = parts\ncur = parts\nprint("at:", cur.url)', ''),
        ('Go back and forward', '', 'cur = cur.prev\nprint("back:", cur.url)\ncur = cur.next\nprint("forward:", cur.url)', ''),
    ])),
    passign('Walk backwards', '''
        Link three doubly linked nodes 1 ⇄ 2 ⇄ 3 and print the values from the tail to the head as a list.
    ''', 'Prints [3, 2, 1]', 'class D:\n    def __init__(self, v):\n        self.v, self.prev, self.next = v, None, None\n\na, b, c = D(1), D(2), D(3)\na.next, b.prev, b.next, c.prev = b, a, c, b\nout, n = [], c\nwhile n:\n    out.append(n.v)\n    n = n.prev\nprint(out)', ['cs.doubly'], ['Follow prev.']),
], [('What does a doubly linked list add?', 'prev pointers: backwards traversal and O(1) removal of a held node.')])

lesson(3, 'Circular lists', 12, ['cs.circular'], [
    teach('No end', '''
        In a **circular** list the last node points back to the first. Great for round-robin scheduling and repeating playlists.

        **When do lists beat arrays?** Frequent insert/delete in the middle *when you already hold the position*, and splicing. For most workloads arrays win thanks to cache locality.
    '''),
    pread('Round robin', [
        line('class N:', ''),
        line('    def __init__(self, v): self.v, self.next = v, None', ''),
        line('a, b, c = N("Ava"), N("Sam"), N("Leo")', ''),
        line('a.next, b.next, c.next = b, c, a', 'c points back to a.'),
        line('n, order = a, []', ''),
        line('for _ in range(5): order.append(n.v); n = n.next', ''),
        line('print(order)', '', ('Who is fifth?', ['Sam', 'Leo'], 0, '')),
    ]),
    teach('Josephus problem', '''
        People in a circle, every k-th one leaves: a classic circular-list exercise.
    '''),
    pread('Josephus with a deque', [
        line('from collections import deque', ''),
        line('ring = deque(range(1, 8))', ''),
        line('while len(ring) > 1: ring.rotate(-2); ring.popleft()', 'Skip two, remove the third.'),
        line('print(ring[0])', '', ('Survivor of 7 with k = 3?', ['4', '7'], 0, '')),
    ]),
    quiz(
        ('What does the last node of a circular list point to?', ['The first node', 'None'], 0, ''),
        ('Why do arrays usually beat lists in practice?', ['Cache locality', 'Less code'], 0, ''),
    ),
    typealong('Turn order', '''
        ```
        turns: Ava Sam Leo Ava Sam Leo
        ```
    ''', ['cs.circular', 'cs.singly'], pwalks(NODE, [
        ('Link three players in a circle', '', 'a, b, c = Node("Ava"), Node("Sam"), Node("Leo")\na.next, b.next, c.next = b, c, a\nprint("ring ready:", c.next.val)', ''),
        ('Take six turns', '', 'n, turns = a, []\nfor _ in range(6):\n    turns.append(n.val)\n    n = n.next\nprint("turns:", " ".join(turns))', ''),
    ]), start=NODE),
    passign('Count a ring', '''
        Link four nodes in a circle and count them by walking until you return to the start. Print the count.
    ''', 'Prints 4', NODE + 'a, b, c, d = Node(1), Node(2), Node(3), Node(4)\na.next, b.next, c.next, d.next = b, c, d, a\ncount, n = 1, a.next\nwhile n is not a:\n    count += 1\n    n = n.next\nprint(count)', ['cs.circular'], ['Stop when you are back at the start.'], start=NODE),
], [('Where are circular lists useful?', 'Round-robin scheduling and repeating sequences.')])
