# CS Module 7: heaps.
MOD[0] = 'cs-m07'

CONCEPTS.update({
    'cs.heapshape': 'heap shape and order properties',
    'cs.heapops': 'sift-up and sift-down',
    'cs.heapify': 'heapify and heap sort',
})

lesson(1, 'The heap property', 12, ['cs.heapshape'], [
    teach('A tree stored in an array', '''
        A **binary heap** is a complete binary tree where every parent ≤ its children (min-heap). Stored in an array: the children of index i are `2i + 1` and `2i + 2`, the parent is `(i - 1) // 2`. No pointers needed.

        The minimum is always at index 0.
    '''),
    pread('Index arithmetic', [
        line('heap = [1, 3, 2, 7, 4, 5]', ''),
        line('i = 1', 'The node holding 3.'),
        line('print(heap[2 * i + 1], heap[2 * i + 2], heap[(i - 1) // 2])', 'Children and parent.', ("3's children?", ['7 and 4', '2 and 5'], 0, '')),
    ]),
    teach('Checking validity', '''
        Every parent must be ≤ both children.
    '''),
    pread('Is it a heap?', [
        line('def is_heap(a): return all(a[(i - 1) // 2] <= a[i] for i in range(1, len(a)))', ''),
        line('print(is_heap([1, 3, 2, 7, 4, 5]), is_heap([1, 3, 2, 0]))', '', ('Second result?', ['False', 'True'], 0, '0 is smaller than its parent 3.')),
    ]),
    quiz(
        ('Children of index i?', ['2i+1 and 2i+2', 'i+1 and i+2'], 0, ''),
        ('Where is the minimum in a min-heap?', ['Index 0', 'The last index'], 0, ''),
    ),
    typealong('Heap inspector', '''
        ```
        node 0 (2): children [5, 3]
        node 1 (5): children [9, 6]
        node 2 (3): children [8]
        ```
    ''', ['cs.heapshape'], pwalks('', [
        ('A heap array', '', 'heap = [2, 5, 3, 9, 6, 8]\nprint("min", heap[0])', ''),
        ('Print each internal node\'s children', '', 'for i in range(len(heap) // 2):\n    kids = [heap[c] for c in (2 * i + 1, 2 * i + 2) if c < len(heap)]\n    print(f"node {i} ({heap[i]}): children {kids}")', ''),
    ])),
    passign('Parent of last', '''
        For `heap = [4, 7, 9, 10, 8, 12]`, print the value of the last element's parent.
    ''', 'Prints 9', 'heap = [4, 7, 9, 10, 8, 12]\ni = len(heap) - 1\nprint(heap[(i - 1) // 2])', ['cs.heapshape'], ['parent = (i - 1) // 2.']),
], [('How is a heap stored?', 'As an array: children of i at 2i+1 and 2i+2.')])

lesson(2, 'Sift up and sift down', 15, ['cs.heapops'], [
    teach('Fixing the order', '''
        **Push**: append at the end, then **sift up**: swap with the parent while smaller. O(log n).

        **Pop**: take index 0, move the last element to the root, then **sift down**: swap with the smaller child while larger. O(log n).
    '''),
    pread('Push with sift-up', [
        line('def push(h, v):', ''),
        line('    h.append(v); i = len(h) - 1', ''),
        line('    while i > 0 and h[(i - 1) // 2] > h[i]:', ''),
        line('        p = (i - 1) // 2; h[p], h[i] = h[i], h[p]; i = p', ''),
        line('h = []', ''),
        line('for v in [5, 3, 8, 1]: push(h, v)', ''),
        line('print(h)', '', ('Root after pushing 1?', ['1', '5'], 0, '')),
    ]),
    teach('Pop with sift-down', '''
        Always swap with the **smaller** child to keep the heap property.
    '''),
    pread('Pop', [
        line('def pop(h):', ''),
        line('    top, last = h[0], h.pop()', ''),
        line('    if h:', ''),
        line('        h[0], i = last, 0', ''),
        line('        while True:', ''),
        line('            c = 2 * i + 1', ''),
        line('            if c >= len(h): break', ''),
        line('            if c + 1 < len(h) and h[c + 1] < h[c]: c += 1', ''),
        line('            if h[i] <= h[c]: break', ''),
        line('            h[i], h[c] = h[c], h[i]; i = c', ''),
        line('    return top', ''),
        line('h = [1, 3, 8, 5]', ''),
        line('print(pop(h), h)', '', ('New root?', ['3', '5'], 0, '')),
    ]),
    quiz(
        ('After pushing, you sift?', ['Up', 'Down'], 0, ''),
        ('Sift-down swaps with?', ['The smaller child', 'The left child always'], 0, ''),
    ),
    typealong('MinHeap class', '''
        ```
        [1, 2, 4, 3]
        popped [1, 2, 3, 4]
        ```
    ''', ['cs.heapops', 'cs.heapshape'], pwalks('', [
        ('push with sift-up', '', 'class MinHeap:\n    def __init__(self):\n        self.a = []\n\n    def push(self, v):\n        a = self.a\n        a.append(v)\n        i = len(a) - 1\n        while i > 0 and a[(i - 1) // 2] > a[i]:\n            p = (i - 1) // 2\n            a[p], a[i] = a[i], a[p]\n            i = p\n\nh = MinHeap()\nfor v in [4, 3, 2, 1]:\n    h.push(v)\nprint(h.a)', ''),
        ('pop with sift-down, then drain', '', 'def pop(self):\n    a = self.a\n    top, last = a[0], a.pop()\n    if a:\n        a[0], i = last, 0\n        while 2 * i + 1 < len(a):\n            c = 2 * i + 1\n            if c + 1 < len(a) and a[c + 1] < a[c]:\n                c += 1\n            if a[i] <= a[c]:\n                break\n            a[i], a[c] = a[c], a[i]\n            i = c\n    return top\n\nMinHeap.pop = pop\nprint("popped", [h.pop() for _ in range(4)])', ''),
    ])),
    passign('Push order', '''
        Push 9, 4, 7, 1 into a list with the sift-up push from the lesson and print the array.
    ''', 'Prints the heap array', 'def push(h, v):\n    h.append(v)\n    i = len(h) - 1\n    while i > 0 and h[(i - 1) // 2] > h[i]:\n        p = (i - 1) // 2\n        h[p], h[i] = h[i], h[p]\n        i = p\n\nh = []\nfor v in [9, 4, 7, 1]:\n    push(h, v)\nprint(h)', ['cs.heapops'], ['Swap with the parent while smaller.']),
], [('Cost of heap push and pop?', 'O(log n) each.')])

lesson(3, 'Heapify and heap sort', 12, ['cs.heapify'], [
    teach('Build a heap in O(n)', '''
        Sifting down every non-leaf, from the last parent back to the root, builds a heap in **O(n)** (not O(n log n): most nodes are near the bottom and barely move). `heapq.heapify` does this.

        **Heap sort**: heapify, then pop n times: O(n log n), in place, not stable.
    '''),
    pread('heapify', [
        line('import heapq', ''),
        line('a = [9, 4, 7, 1, 8, 2]', ''),
        line('heapq.heapify(a)', ''),
        line('print(a[0], [heapq.heappop(a) for _ in range(6)])', '', ('Is the popped list sorted?', ['Yes', 'No'], 0, '')),
    ]),
    teach('nsmallest', '''
        `heapq.nsmallest(k, xs)` uses a heap internally: great when k is much smaller than n.
    '''),
    pread('Top 3', [
        line('import heapq', ''),
        line('print(heapq.nsmallest(3, [61.4, 59.8, 62.0, 60.3, 59.9]))', '', ('Fastest lap?', ['59.8', '60.3'], 0, '')),
    ]),
    quiz(
        ('Cost of heapify?', ['O(n)', 'O(n log n)'], 0, ''),
        ('Is heap sort stable?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Heap sort', '''
        ```
        heap: [1, 2, 5, 4, 3]
        sorted: [1, 2, 3, 4, 5]
        ```
    ''', ['cs.heapify', 'cs.heapops'], pwalks('', [
        ('Heapify a list', '', 'import heapq\nxs = [5, 4, 1, 2, 3]\nheapq.heapify(xs)\nprint("heap:", xs)', ''),
        ('Pop everything', '', 'print("sorted:", [heapq.heappop(xs) for _ in range(len(xs))])', ''),
    ])),
    passign('Kth smallest', '''
        Print the 3rd smallest of `[12, 3, 5, 7, 19, 1]` using heapify and three pops.
    ''', 'Prints 5', 'import heapq\nxs = [12, 3, 5, 7, 19, 1]\nheapq.heapify(xs)\nfor _ in range(2):\n    heapq.heappop(xs)\nprint(heapq.heappop(xs))', ['cs.heapify'], ['Pop twice, the third pop is the answer.']),
], [('Why is heapify O(n)?', 'Most nodes are near the leaves and sift down only a little.')])
