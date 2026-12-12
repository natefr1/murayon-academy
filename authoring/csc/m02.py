# CS Module 2: arrays and dynamic arrays.
MOD[0] = 'cs-m02'

CONCEPTS.update({
    'cs.arrays': 'arrays: contiguous memory and O(1) indexing',
    'cs.dynarray': 'dynamic arrays and resizing',
    'cs.amortized': 'amortized analysis',
})

lesson(1, 'Arrays in memory', 12, ['cs.arrays'], [
    teach('Contiguous blocks', '''
        An **array** stores elements side by side in one block of memory. The address of element i is `base + i × size`, so indexing is **O(1)**. Inserting or deleting in the middle shifts everything after it: **O(n)**.

        Arrays are cache-friendly: neighbouring elements arrive together in a cache line.
    '''),
    pread('Address arithmetic', [
        line('base, size = 1000, 8', 'Pretend 8-byte elements starting at address 1000.'),
        line('print([base + i * size for i in range(4)])', '', ('Address of element 3?', ['1024', '1003'], 0, '')),
    ]),
    teach('Insertion cost', '''
        Inserting at the front of an n-element array moves n elements.
    '''),
    pread('Shifting', [
        line('def insert_front(xs, v):', ''),
        line('    xs.append(None); moves = 0', ''),
        line('    for i in range(len(xs) - 1, 0, -1): xs[i] = xs[i - 1]; moves += 1', ''),
        line('    xs[0] = v; return moves', ''),
        line('print(insert_front([1, 2, 3, 4, 5], 0))', '', ('Elements moved?', ['5', '1'], 0, '')),
    ]),
    quiz(
        ('Cost of a[i]?', ['O(1)', 'O(n)'], 0, ''),
        ('Cost of inserting at the front?', ['O(n)', 'O(1)'], 0, ''),
    ),
    typealong('Fixed array class', '''
        ```
        [0, 0, 0, 0]
        [0, 7, 0, 0]
        ```
    ''', ['cs.arrays'], pwalks('', [
        ('A fixed-capacity array backed by a list', '', 'class FixedArray:\n    def __init__(self, n):\n        self.data = [0] * n\n\n    def set(self, i, v):\n        if not 0 <= i < len(self.data):\n            raise IndexError(i)\n        self.data[i] = v\n\na = FixedArray(4)\nprint(a.data)', ''),
        ('Set an element in O(1)', '', 'a.set(1, 7)\nprint(a.data)', ''),
    ])),
    passign('Delete and shift', '''
        Delete index 1 from `[10, 20, 30, 40]` by shifting the later elements left manually, then drop the last slot. Print the list.
    ''', 'Prints [10, 30, 40]', 'xs = [10, 20, 30, 40]\nfor i in range(1, len(xs) - 1):\n    xs[i] = xs[i + 1]\nxs.pop()\nprint(xs)', ['cs.arrays'], ['Move each later element one left.']),
], [('Why is array indexing O(1)?', 'The address is computed directly: base + i × element size.')])

lesson(2, 'Dynamic arrays', 15, ['cs.dynarray'], [
    teach('Growing arrays', '''
        Python lists, C++ `vector` and Rust `Vec` are **dynamic arrays**: when full, they allocate a bigger block (usually ×1.5 or ×2) and copy everything over. **Size** is how many elements are used; **capacity** is how many fit before the next resize.
    '''),
    pread('Watching capacity', [
        line('class DynArray:', ''),
        line('    def __init__(self): self.cap, self.n, self.copies = 1, 0, 0', ''),
        line('    def append(self, v):', ''),
        line('        if self.n == self.cap: self.copies += self.n; self.cap *= 2', 'Grow by doubling and copy everything.'),
        line('        self.n += 1', ''),
        line('d = DynArray()', ''),
        line('for i in range(9): d.append(i)', ''),
        line('print(d.n, d.cap, d.copies)', '', ('Capacity after 9 appends?', ['16', '9'], 0, '')),
    ]),
    teach('Shrinking', '''
        Some implementations shrink when the array is a quarter full (not half, to avoid thrashing between grow and shrink).
    '''),
    pread('Python lists over-allocate', [
        line('import sys', ''),
        line('xs, sizes = [], set()', ''),
        line('for i in range(20): xs.append(i); sizes.add(sys.getsizeof(xs))', ''),
        line('print(len(sizes) < 20)', 'Not every append changes the allocation.', ('Does every append reallocate?', ['No', 'Yes'], 0, '')),
    ]),
    quiz(
        ('Size vs capacity?', ['Used slots vs allocated slots', 'Same thing'], 0, ''),
        ('Typical growth factor?', ['1.5× to 2×', '+1 each time'], 0, ''),
    ),
    typealong('Resize log', '''
        ```
        resize 1 -> 2
        resize 2 -> 4
        resize 4 -> 8
        final cap 8
        ```
    ''', ['cs.dynarray'], pwalks('', [
        ('A dynamic array that logs each resize', '', 'class Vec:\n    def __init__(self):\n        self.cap, self.n = 1, 0\n\n    def push(self):\n        if self.n == self.cap:\n            print(f"resize {self.cap} -> {self.cap * 2}")\n            self.cap *= 2\n        self.n += 1', ''),
        ('Push five items', '', 'v = Vec()\nfor _ in range(5):\n    v.push()\nprint("final cap", v.cap)', ''),
    ])),
    passign('Growth by 1.5', '''
        Starting with capacity 4 and growing by `cap = cap * 3 // 2` when full, print the capacity after 20 appends.
    ''', 'Prints the final capacity', 'cap, n = 4, 0\nfor _ in range(20):\n    if n == cap:\n        cap = cap * 3 // 2\n    n += 1\nprint(cap)', ['cs.dynarray'], ['Grow only when n == cap.']),
], [('How does a dynamic array grow?', 'It allocates a larger block and copies the elements.')])

lesson(3, 'Amortized cost', 12, ['cs.amortized'], [
    teach('Expensive sometimes, cheap on average', '''
        A single append can cost O(n) (a resize). But with doubling, the total copying for n appends is less than 2n, so the **amortized** cost per append is **O(1)**.

        Amortized analysis averages over a sequence of operations, not over random inputs.
    '''),
    pread('Total copies', [
        line('def total_copies(n):', ''),
        line('    cap, size, copies = 1, 0, 0', ''),
        line('    for _ in range(n):', ''),
        line('        if size == cap: copies += size; cap *= 2', ''),
        line('        size += 1', ''),
        line('    return copies', ''),
        line('for n in (10, 1000, 1_000_000): print(n, total_copies(n), round(total_copies(n) / n, 2))', '', ('Copies per append stays below?', ['2', 'n'], 0, '')),
    ]),
    teach('Why not grow by +1?', '''
        Growing by a constant makes total copying ~n²/2: every append becomes O(n) amortized.
    '''),
    pread('Constant growth', [
        line('def copies_plus_k(n, k=4):', ''),
        line('    cap, size, copies = k, 0, 0', ''),
        line('    for _ in range(n):', ''),
        line('        if size == cap: copies += size; cap += k', ''),
        line('        size += 1', ''),
        line('    return copies', ''),
        line('print(copies_plus_k(10000))', '', ('Is this much bigger than doubling?', ['Yes, quadratic', 'No'], 0, '')),
    ]),
    quiz(
        ('Amortized cost of append with doubling?', ['O(1)', 'O(n)'], 0, ''),
        ('Growing by a constant makes appends?', ['O(n) amortized', 'O(1) amortized'], 0, ''),
    ),
    typealong('Compare strategies', '''
        ```
        doubling: 1023 copies
        plus 10: 49500 copies
        ```
    ''', ['cs.amortized', 'cs.dynarray'], pwalks('', [
        ('Simulate a growth rule', '', 'def copies(n, grow):\n    cap, size, total = 1, 0, 0\n    for _ in range(n):\n        if size == cap:\n            total += size\n            cap = grow(cap)\n        size += 1\n    return total', ''),
        ('Doubling vs +10 for 1000 appends', '', 'print("doubling:", copies(1000, lambda c: c * 2), "copies")\nprint("plus 10:", copies(1000, lambda c: c + 10), "copies")', ''),
    ])),
    passign('Average cost', '''
        Using doubling from capacity 1, print the average copies per append over 4096 appends, rounded to 2 decimals.
    ''', 'Prints the average', 'cap, size, total = 1, 0, 0\nfor _ in range(4096):\n    if size == cap:\n        total += size\n        cap *= 2\n    size += 1\nprint(round(total / 4096, 2))', ['cs.amortized'], ['total / n.']),
], [('What is amortized cost?', 'The average cost per operation over a worst-case sequence of operations.')])
