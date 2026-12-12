# Interview Module 5: fast and slow pointers.
MOD[0] = 'int-m05'

CONCEPTS.update({
    'int.linkedlist': 'linked lists in interviews',
    'int.cycle': 'cycle detection with fast/slow pointers',
    'int.middle': 'finding the middle and reversing lists',
})

lesson(1, 'Linked lists', 12, ['int.linkedlist'], [
    teach('Nodes and next', '''
        A linked list is a chain of nodes, each with a value and a `next` pointer. No indexing: you walk from the head.

        ```python
        class Node:
            def __init__(self, val, next=None):
                self.val, self.next = val, next
        ```

        Interview staples: reverse, find the middle, detect a cycle, merge two sorted lists.
    '''),
    sread('Build and walk', [
        line('class Node:', ''),
        line('    def __init__(self, val, next=None): self.val, self.next = val, next', ''),
        line('head = Node(1, Node(2, Node(3)))', ''),
        line('node, out = head, []', ''),
        line('while node: out.append(node.val); node = node.next', ''),
        line('print(out)', '', ('What prints?', ['`[1, 2, 3]`', '`[3, 2, 1]`'], 0, '')),
    ], output='[1, 2, 3]'),
    teach('Helpers save time', '''
        In practice, write tiny helpers to build a list from a Python list and convert back, so you can test quickly.
    '''),
    sread('from_list / to_list', [
        line('class Node:', ''),
        line('    def __init__(self, val, next=None): self.val, self.next = val, next', ''),
        line('def from_list(xs):', ''),
        line('    head = None', ''),
        line('    for x in reversed(xs): head = Node(x, head)', ''),
        line('    return head', ''),
        line('def to_list(h):', ''),
        line('    out = []', ''),
        line('    while h: out.append(h.val); h = h.next', ''),
        line('    return out', ''),
        line('print(to_list(from_list([4, 5, 6])))', '', ('Round trip?', ['`[4, 5, 6]`', '`[6, 5, 4]`'], 0, '')),
    ], output='[4, 5, 6]'),
    quiz(
        ('Cost to reach the k-th node?', ['O(k)', 'O(1)'], 0, ''),
        ('What marks the end of the list?', ['next is None', 'A zero value'], 0, ''),
    ),
    typealong('Reverse a list', '''
        ```
        [3, 2, 1]
        ```
    ''', ['int.linkedlist'], [
        walk('Node class and builder', '', '', 'class Node:\n    def __init__(self, val, next=None):\n        self.val, self.next = val, next\n\ndef to_list(h):\n    out = []\n    while h:\n        out.append(h.val)\n        h = h.next\n    return out\n\nhead = Node(1, Node(2, Node(3)))', '', [pattern('node', r'class\s+Node', 'Define Node.')]),
        walk('Reverse by re-pointing each next to the previous node', '', '', 'prev, cur = None, head\nwhile cur:\n    cur.next, prev, cur = prev, cur, cur.next\nprint(to_list(prev))', 'Tuple assignment evaluates the right side first.', [out('reverse', '[3, 2, 1]')]),
    ]),
    assignment('Length', '''
        Count the nodes in `Node(7, Node(8, Node(9, Node(10))))` and print `4`.
    ''', ['Prints `4`'],
        'class Node:\n    def __init__(self, val, next=None):\n        self.val, self.next = val, next\n\nh = Node(7, Node(8, Node(9, Node(10))))\nn = 0\nwhile h:\n    n += 1\n    h = h.next\nprint(n)', ['int.linkedlist'],
        [out('Prints `4`', '4')], ['Walk and count.']),
], [('How do you reverse a linked list?', 'Walk it, pointing each node\'s next at the previous node.')])

lesson(2, 'Cycle detection', 15, ['int.cycle'], [
    teach('Tortoise and hare', '''
        Move `slow` one step and `fast` two steps. If there's a cycle, fast eventually laps slow and they meet; if fast reaches None, there's no cycle. O(n) time, O(1) space (Floyd's algorithm).

        The same idea works on any "next" function, e.g. "happy numbers".
    '''),
    sread('Has a cycle?', [
        line('class Node:', ''),
        line('    def __init__(self, v): self.val, self.next = v, None', ''),
        line('a, b, c = Node(1), Node(2), Node(3)', ''),
        line('a.next, b.next, c.next = b, c, a', 'c points back to a: a loop.'),
        line('slow = fast = a', ''),
        line('while fast and fast.next:', ''),
        line('    slow, fast = slow.next, fast.next.next', ''),
        line('    if slow is fast: print("cycle"); break', ''),
        line('else: print("no cycle")', '', ('What prints?', ['`cycle`', '`no cycle`'], 0, '')),
    ], output='cycle'),
    teach('Cycles in sequences', '''
        A happy number reaches 1 by repeatedly summing squares of its digits; unhappy ones loop forever. Fast/slow on that sequence detects the loop without storing history.
    '''),
    sread('Happy numbers', [
        line('def nxt(n): return sum(int(d) ** 2 for d in str(n))', ''),
        line('def happy(n):', ''),
        line('    slow, fast = n, nxt(n)', ''),
        line('    while fast != 1 and slow != fast: slow, fast = nxt(slow), nxt(nxt(fast))', ''),
        line('    return fast == 1', ''),
        line('print(happy(19), happy(2))', '', ('Is 19 happy?', ['Yes', 'No'], 0, '')),
    ], output='True False'),
    quiz(
        ('How far does the fast pointer move each step?', ['2', '1'], 0, ''),
        ('Space used by Floyd\'s algorithm?', ['O(1)', 'O(n)'], 0, ''),
    ),
    typealong('Cycle checker', '''
        ```
        straight list: False
        looped list: True
        ```
    ''', ['int.cycle', 'int.linkedlist'], [
        walk('Write `has_cycle(head)`', '', '', 'class Node:\n    def __init__(self, v):\n        self.val, self.next = v, None\n\ndef has_cycle(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow, fast = slow.next, fast.next.next\n        if slow is fast:\n            return True\n    return False', '', [pattern('cycle', r'def\s+has_cycle', 'Define has_cycle.')]),
        walk('Test a straight list and a looped one', '', '', 'a, b, c = Node(1), Node(2), Node(3)\na.next, b.next = b, c\nprint("straight list:", has_cycle(a))\nc.next = b\nprint("looped list:", has_cycle(a))', '', [out('cycles', 'straight list: False\nlooped list: True')]),
    ]),
    assignment('Repeating sequence', '''
        Using fast/slow on `f(x) = (x * x + 1) % 10` starting at 3, detect whether the sequence repeats and print `repeats`.
    ''', ['Prints `repeats`'],
        'def f(x):\n    return (x * x + 1) % 10\n\nslow, fast = f(3), f(f(3))\nwhile slow != fast:\n    slow, fast = f(slow), f(f(fast))\nprint("repeats")', ['int.cycle'],
        [out('Prints `repeats`', 'repeats')], ['A finite set of values must repeat.']),
], [('How does Floyd\'s algorithm detect a cycle?', 'A fast pointer moving 2 steps eventually meets a slow one moving 1.')])

lesson(3, 'Middle of a list', 12, ['int.middle'], [
    teach('Half speed', '''
        When fast reaches the end, slow is in the **middle**. Combine with reversal for "is this linked list a palindrome?": find the middle, reverse the second half, compare.
    '''),
    sread('Middle node', [
        line('class Node:', ''),
        line('    def __init__(self, val, next=None): self.val, self.next = val, next', ''),
        line('h = Node(1, Node(2, Node(3, Node(4, Node(5)))))', ''),
        line('slow = fast = h', ''),
        line('while fast and fast.next: slow, fast = slow.next, fast.next.next', ''),
        line('print(slow.val)', '', ('Middle of 1..5?', ['3', '2'], 0, '')),
    ], output='3'),
    teach('Even lengths', '''
        With an even number of nodes this loop returns the **second** middle (for 1..4 it's 3). Know which one the problem wants.
    '''),
    sread('Even length', [
        line('class Node:', ''),
        line('    def __init__(self, val, next=None): self.val, self.next = val, next', ''),
        line('h = Node(1, Node(2, Node(3, Node(4))))', ''),
        line('slow = fast = h', ''),
        line('while fast and fast.next: slow, fast = slow.next, fast.next.next', ''),
        line('print(slow.val)', '', ('Which middle?', ['3 (the second)', '2 (the first)'], 0, '')),
    ], output='3'),
    quiz(
        ('Where is slow when fast reaches the end?', ['In the middle', 'At the head'], 0, ''),
        ('Linked-list palindrome check uses?', ['Middle + reverse second half + compare', 'Sorting'], 0, ''),
    ),
    typealong('Palindrome list', '''
        ```
        [1, 2, 2, 1]: True
        [1, 2, 3]: False
        ```
    ''', ['int.middle', 'int.linkedlist'], [
        walk('Helpers: Node and from_list', '', '', 'class Node:\n    def __init__(self, val, next=None):\n        self.val, self.next = val, next\n\ndef from_list(xs):\n    head = None\n    for x in reversed(xs):\n        head = Node(x, head)\n    return head', '', [pattern('helpers', r'def\s+from_list', 'Write from_list.')]),
        walk('Find the middle, reverse the second half, compare', '', '', 'def is_pal(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow, fast = slow.next, fast.next.next\n    prev = None\n    while slow:\n        slow.next, prev, slow = prev, slow, slow.next\n    a, b = head, prev\n    while b:\n        if a.val != b.val:\n            return False\n        a, b = a.next, b.next\n    return True\n\nfor xs in [[1, 2, 2, 1], [1, 2, 3]]:\n    print(f"{xs}: {is_pal(from_list(xs))}")', '', [out('pal', '[1, 2, 2, 1]: True\n[1, 2, 3]: False')]),
    ]),
    assignment('Middle value', '''
        Print the middle value of the list built from `[10, 20, 30, 40, 50, 60]` using fast/slow: `40`.
    ''', ['Prints `40`'],
        'class Node:\n    def __init__(self, val, next=None):\n        self.val, self.next = val, next\n\nhead = None\nfor x in reversed([10, 20, 30, 40, 50, 60]):\n    head = Node(x, head)\nslow = fast = head\nwhile fast and fast.next:\n    slow, fast = slow.next, fast.next.next\nprint(slow.val)', ['int.middle'],
        [out('Prints `40`', '40')], ['Second middle for even length.']),
], [('How do you find the middle of a linked list in one pass?', 'Fast/slow pointers: slow is at the middle when fast ends.')])
