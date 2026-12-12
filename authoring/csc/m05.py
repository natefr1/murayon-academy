# CS Module 5: hash tables.
MOD[0] = 'cs-m05'

CONCEPTS.update({
    'cs.hashfn': 'hash functions',
    'cs.collisions': 'collisions: chaining and open addressing',
    'cs.loadfactor': 'load factor and resizing',
})

lesson(1, 'Hash functions', 12, ['cs.hashfn'], [
    teach('Keys to buckets', '''
        A **hash table** turns a key into an array index with a **hash function**: `index = hash(key) % capacity`. A good hash function is fast, deterministic, and spreads keys evenly.

        Python's `dict` and `set`, Java's `HashMap`, Rust's `HashMap` are hash tables: average O(1) insert and lookup.
    '''),
    pread('A simple string hash (djb2)', [
        line('def djb2(s):', ''),
        line('    h = 5381', ''),
        line('    for ch in s: h = (h * 33 + ord(ch)) & 0xFFFFFFFF', 'Keep it in 32 bits.'),
        line('    return h', ''),
        line('print([djb2(k) % 8 for k in ["rx7", "s13", "ae86", "fd"]])', 'Bucket indexes in a table of 8.', ('Are the buckets spread out?', ['Mostly', 'All the same'], 0, '')),
    ]),
    teach('Deterministic per run', '''
        Python randomises string hashes per process (`PYTHONHASHSEED`) to resist attacks, so never store `hash()` values; use your own or a stable function like CRC32.
    '''),
    pread('Same key, same bucket', [
        line('import zlib', ''),
        line('print(zlib.crc32(b"turbo") % 16 == zlib.crc32(b"turbo") % 16)', '', ('Always the same bucket?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('What does a hash function produce?', ['A number used to pick a bucket', 'A sorted order'], 0, ''),
        ('Average lookup cost in a hash table?', ['O(1)', 'O(log n)'], 0, ''),
    ),
    typealong('Bucket histogram', '''
        ```
        buckets: [3, 2, 1, 2, 3, 2, 2, 1]
        ```
    ''', ['cs.hashfn'], pwalks('', [
        ('A stable hash using CRC32', '', 'import zlib\n\ndef bucket(key, n):\n    return zlib.crc32(key.encode()) % n', ''),
        ('Count keys per bucket', '', 'counts = [0] * 8\nfor i in range(16):\n    counts[bucket(f"part-{i}", 8)] += 1\nprint("buckets:", counts)', ''),
    ])),
    passign('Bucket of a key', '''
        Using `zlib.crc32`, print the bucket of `"apex-seal"` in a table of 10.
    ''', 'Prints the bucket number', 'import zlib\nprint(zlib.crc32(b"apex-seal") % 10)', ['cs.hashfn'], ['crc32(...) % 10.']),
], [('What makes a good hash function?', 'Fast, deterministic, and spreads keys evenly.')])

lesson(2, 'Collisions', 15, ['cs.collisions'], [
    teach('Two keys, one bucket', '''
        Different keys can land in the same bucket: a **collision**. Two main fixes:

        - **separate chaining**: each bucket holds a small list of (key, value) pairs
        - **open addressing**: on collision, probe the next slot (`(i + 1) % n`) until a free one (linear probing). Python's dict uses a form of open addressing.
    '''),
    pread('Chaining', [
        line('class ChainMap:', ''),
        line('    def __init__(self, n=4): self.b = [[] for _ in range(n)]', ''),
        line('    def put(self, k, v):', ''),
        line('        chain = self.b[len(k) % len(self.b)]', 'A deliberately bad hash: string length.'),
        line('        for pair in chain:', ''),
        line('            if pair[0] == k: pair[1] = v; return', ''),
        line('        chain.append([k, v])', ''),
        line('m = ChainMap()', ''),
        line('for k in ["rx7", "s13", "fd", "ae86"]: m.put(k, 1)', ''),
        line('print([len(c) for c in m.b])', '', ('Why do rx7 and s13 collide?', ['Same length', 'Same letters'], 0, '')),
    ]),
    teach('Linear probing', '''
        Insert at the hashed slot; if taken, try the next. Lookups follow the same path until they find the key or an empty slot.
    '''),
    pread('Probing', [
        line('slots = [None] * 5', ''),
        line('def put(k):', ''),
        line('    i = k % 5', ''),
        line('    while slots[i] is not None: i = (i + 1) % 5', ''),
        line('    slots[i] = k', ''),
        line('for k in [7, 12, 17]: put(k)', 'All hash to 2.'),
        line('print(slots)', '', ('Where does 17 go?', ['Slot 4', 'Slot 2'], 0, '')),
    ]),
    quiz(
        ('What is a collision?', ['Two keys hashing to the same bucket', 'Two equal keys'], 0, ''),
        ('Linear probing on collision tries?', ['The next slot', 'A new table'], 0, ''),
    ),
    typealong('Hash map with chaining', '''
        ```
        RX-7 -> 255
        missing -> None
        ```
    ''', ['cs.collisions', 'cs.hashfn'], pwalks('', [
        ('A chained map with put and get', '', 'import zlib\n\nclass HashMap:\n    def __init__(self, n=8):\n        self.buckets = [[] for _ in range(n)]\n\n    def _chain(self, k):\n        return self.buckets[zlib.crc32(k.encode()) % len(self.buckets)]\n\n    def put(self, k, v):\n        chain = self._chain(k)\n        for pair in chain:\n            if pair[0] == k:\n                pair[1] = v\n                return\n        chain.append([k, v])\n\n    def get(self, k):\n        for key, v in self._chain(k):\n            if key == k:\n                return v\n        return None', ''),
        ('Store and look up', '', 'm = HashMap()\nm.put("RX-7", 200)\nm.put("RX-7", 255)\nprint("RX-7 ->", m.get("RX-7"))\nprint("missing ->", m.get("Supra"))', ''),
    ])),
    passign('Probe count', '''
        In a table of 7 slots using `k % 7` and linear probing, insert 3, 10 and 17. Print the slots list.
    ''', 'Prints the slots after probing', 'slots = [None] * 7\nfor k in [3, 10, 17]:\n    i = k % 7\n    while slots[i] is not None:\n        i = (i + 1) % 7\n    slots[i] = k\nprint(slots)', ['cs.collisions'], ['All three hash to 3.']),
], [('Two collision strategies?', 'Separate chaining and open addressing (e.g. linear probing).')])

lesson(3, 'Load factor and resizing', 12, ['cs.loadfactor'], [
    teach('Keep it roomy', '''
        **Load factor** α = items ÷ buckets. As α grows, chains get longer (or probes longer) and operations slow down. Tables **resize** (usually double) when α passes a threshold (~0.75 for chaining, ~0.66 for open addressing), rehashing every key into the new array.

        Resizing is O(n) but rare: amortized O(1) per insert, just like dynamic arrays.
    '''),
    pread('When to grow', [
        line('cap, n, resizes = 8, 0, 0', ''),
        line('for _ in range(100):', ''),
        line('    n += 1', ''),
        line('    if n / cap > 0.75: cap *= 2; resizes += 1', ''),
        line('print(cap, resizes)', '', ('Capacity after 100 inserts?', ['256', '100'], 0, '')),
    ]),
    teach('Rehashing moves keys', '''
        A key's bucket depends on the capacity, so after resizing every key must be re-inserted.
    '''),
    pread('Buckets change', [
        line('keys = [5, 13, 21]', ''),
        line('print([k % 8 for k in keys], [k % 16 for k in keys])', '', ('Do they still collide at 16?', ['Not all of them', 'Yes'], 0, '')),
    ]),
    quiz(
        ('What is the load factor?', ['items / buckets', 'buckets / items'], 0, ''),
        ('Why rehash on resize?', ['Bucket indexes depend on capacity', 'To sort keys'], 0, ''),
    ),
    typealong('Resizing map', '''
        ```
        resize to 4
        resize to 8
        resize to 16
        cap 16, size 10
        ```
    ''', ['cs.loadfactor', 'cs.collisions'], pwalks('', [
        ('A map that doubles when load passes 0.75', '', 'class Table:\n    def __init__(self):\n        self.buckets = [[] for _ in range(2)]\n        self.size = 0\n\n    def put(self, k):\n        if (self.size + 1) / len(self.buckets) > 0.75:\n            self._grow()\n        self.buckets[hash(k) % len(self.buckets)].append(k)\n        self.size += 1\n\n    def _grow(self):\n        old = [k for b in self.buckets for k in b]\n        self.buckets = [[] for _ in range(len(self.buckets) * 2)]\n        print("resize to", len(self.buckets))\n        for k in old:\n            self.buckets[hash(k) % len(self.buckets)].append(k)', 'Integer keys hash to themselves, so this is deterministic.'),
        ('Insert ten integer keys', '', 't = Table()\nfor k in range(10):\n    t.put(k)\nprint(f"cap {len(t.buckets)}, size {t.size}")', ''),
    ])),
    passign('Load factor', '''
        Print the load factor of a table with 12 items and 16 buckets.
    ''', 'Prints 0.75', 'print(12 / 16)', ['cs.loadfactor'], ['items / buckets.']),
], [('Why resize a hash table?', 'To keep the load factor low so operations stay O(1).')])
