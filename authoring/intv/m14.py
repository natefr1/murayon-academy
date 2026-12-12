# Interview Module 14: object-oriented design.
MOD[0] = 'int-m14'

CONCEPTS.update({
    'int.ood-entities': 'finding entities and responsibilities',
    'int.ood-patterns': 'composition, interfaces and simple patterns',
    'int.ood-lld': 'low-level design: a parking lot / LRU cache',
})

lesson(1, 'Entities and responsibilities', 15, ['int.ood-entities'], [
    teach('Nouns and verbs', '''
        OOD interviews ("design a parking lot", "design a library system") grade how you model the problem:

        1. clarify the scope and key use cases
        2. find the **nouns** (classes) and **verbs** (methods)
        3. give each class **one responsibility**
        4. define how they interact, then code the core

        Don't model everything; model what the use cases need.
    '''),
    sread('Nouns to classes', [
        line('story = "a member borrows a book from the library and returns it later"', ''),
        line('nouns = [w for w in ["member", "book", "library"] if w in story]', ''),
        line('verbs = [w for w in ["borrows", "returns"] if w in story]', ''),
        line('print(nouns, verbs)', '', ('Which become methods?', ['borrows, returns', 'member, book'], 0, '')),
    ], output="['member', 'book', 'library'] ['borrows', 'returns']"),
    teach('Single responsibility', '''
        A `Book` knows its title and availability; the `Library` decides lending rules. If one class does everything, changes ripple everywhere.
    '''),
    sread('A small model', [
        line('class Book:', ''),
        line('    def __init__(self, title): self.title, self.available = title, True', ''),
        line('class Library:', ''),
        line('    def __init__(self): self.books = {}', ''),
        line('    def add(self, b): self.books[b.title] = b', ''),
        line('    def lend(self, title):', ''),
        line('        b = self.books.get(title)', ''),
        line('        if not b or not b.available: return False', ''),
        line('        b.available = False; return True', ''),
        line('lib = Library(); lib.add(Book("SICP"))', ''),
        line('print(lib.lend("SICP"), lib.lend("SICP"))', '', ('Second loan?', ['False', 'True'], 0, '')),
    ], output='True False'),
    quiz(
        ('First step in an OOD interview?', ['Clarify scope and use cases', 'Write every class'], 0, ''),
        ('Nouns in requirements usually become?', ['Classes', 'Methods'], 0, ''),
    ),
    typealong('Garage booking', '''
        ```
        booked RX-7 into bay 1
        booked S13 into bay 2
        no free bay for AE86
        ```
    ''', ['int.ood-entities'], [
        walk('Bay and Garage classes', '', '', 'class Bay:\n    def __init__(self, number):\n        self.number = number\n        self.car = None\n\nclass Garage:\n    def __init__(self, n):\n        self.bays = [Bay(i + 1) for i in range(n)]\n\n    def book(self, car):\n        for bay in self.bays:\n            if bay.car is None:\n                bay.car = car\n                return f"booked {car} into bay {bay.number}"\n        return f"no free bay for {car}"', '', [pattern('garage', r'class\s+Garage', 'Define Garage.')]),
        walk('Book three cars into two bays', '', '', 'g = Garage(2)\nfor car in ["RX-7", "S13", "AE86"]:\n    print(g.book(car))', '', [out('booking', 'booked RX-7 into bay 1\nbooked S13 into bay 2\nno free bay for AE86')]),
    ]),
    assignment('Return a book', '''
        Add `give_back(title)` to a minimal Library (dict of title → available bool) that sets availability back to True. Lend `"SICP"`, return it, and print its availability: `True`.
    ''', ['Prints `True`'],
        'class Library:\n    def __init__(self):\n        self.available = {"SICP": True}\n\n    def lend(self, title):\n        self.available[title] = False\n\n    def give_back(self, title):\n        self.available[title] = True\n\nlib = Library()\nlib.lend("SICP")\nlib.give_back("SICP")\nprint(lib.available["SICP"])', ['int.ood-entities'],
        [out('Prints `True`', 'True')], ['One method per verb.']),
], [('How do you find classes in an OOD question?', 'Pick the nouns the use cases need; verbs become methods.')])

lesson(2, 'Composition and interfaces', 15, ['int.ood-patterns'], [
    teach('Has-a beats is-a', '''
        Prefer **composition** (a Car *has an* Engine) over deep inheritance. Depend on **interfaces** (methods you call) rather than concrete classes, so parts can be swapped.

        Patterns worth naming: **Strategy** (swap an algorithm, e.g. pricing rules), **Observer** (notify subscribers), **Factory** (create the right subclass).
    '''),
    sread('Strategy: pricing', [
        line('class Hourly:', ''),
        line('    def price(self, hours): return 5 * hours', ''),
        line('class Daily:', ''),
        line('    def price(self, hours): return 30 * ((hours + 23) // 24)', ''),
        line('class Ticket:', ''),
        line('    def __init__(self, pricing): self.pricing = pricing', 'Composition: the ticket has a pricing strategy.'),
        line('    def cost(self, hours): return self.pricing.price(hours)', ''),
        line('print(Ticket(Hourly()).cost(3), Ticket(Daily()).cost(30))', '', ('Daily cost for 30 hours?', ['60', '30'], 0, 'Two days.')),
    ], output='15 60'),
    teach('Observer', '''
        Subjects keep a list of callbacks and call them on events: UI updates, notifications, logs.
    '''),
    sread('Observer', [
        line('class Spot:', ''),
        line('    def __init__(self): self.watchers = []', ''),
        line('    def free(self):', ''),
        line('        for w in self.watchers: w("spot freed")', ''),
        line('s = Spot(); s.watchers.append(lambda m: print("app:", m)); s.watchers.append(lambda m: print("sign:", m))', ''),
        line('s.free()', '', ('How many notifications?', ['2', '1'], 0, '')),
    ], output='app: spot freed\nsign: spot freed'),
    quiz(
        ('Composition means?', ['An object holds other objects', 'Inheriting from many classes'], 0, ''),
        ('Strategy pattern lets you?', ['Swap algorithms at runtime', 'Create objects'], 0, ''),
    ),
    typealong('Vehicle factory', '''
        ```
        Car needs a compact spot
        Truck needs a large spot
        ```
    ''', ['int.ood-patterns', 'int.ood-entities'], [
        walk('Vehicle types sharing a `spot_size()` interface', '', '', 'class Car:\n    def spot_size(self):\n        return "compact"\n\nclass Truck:\n    def spot_size(self):\n        return "large"', '', [pattern('types', r'class\s+Truck', 'Define both types.')]),
        walk('A factory that builds the right type from a string', '', '', 'def make_vehicle(kind):\n    return {"car": Car, "truck": Truck}[kind]()\n\nfor kind in ["car", "truck"]:\n    v = make_vehicle(kind)\n    print(f"{type(v).__name__} needs a {v.spot_size()} spot")', '', [out('factory', 'Car needs a compact spot\nTruck needs a large spot')]),
    ]),
    assignment('Discount strategy', '''
        Write `NoDiscount` and `Member` strategies (`apply(price)` returns price, or price × 0.9) and print `Member().apply(200)`: `180.0`.
    ''', ['Prints `180.0`'],
        'class NoDiscount:\n    def apply(self, price):\n        return price\n\nclass Member:\n    def apply(self, price):\n        return price * 0.9\n\nprint(Member().apply(200))', ['int.ood-patterns'],
        [out('Prints `180.0`', '180.0')], ['Same method name in both.']),
], [('Why prefer composition over inheritance?', 'Parts can be swapped and classes stay simpler.')])

lesson(3, 'Low-level design: LRU cache', 15, ['int.ood-lld'], [
    teach('A classic LLD question', '''
        "Design an LRU cache with O(1) get and put." The idea: a dict for O(1) lookup plus an ordering that tracks recency; evict the least recently used when full.

        `collections.OrderedDict` gives both: `move_to_end(key)` marks it recent, `popitem(last=False)` removes the oldest. (In a strict interview you may need to build the doubly linked list yourself.)
    '''),
    sread('OrderedDict recency', [
        line('from collections import OrderedDict', ''),
        line('d = OrderedDict(a=1, b=2, c=3)', ''),
        line('d.move_to_end("a")', '"a" is now most recent.'),
        line('print(list(d), d.popitem(last=False))', '', ('What is evicted?', ["`('b', 2)`", "`('a', 1)`"], 0, '')),
    ], output="['b', 'c', 'a'] ('b', 2)"),
    teach('API first', '''
        State the API before coding: `get(key) -> value or -1`, `put(key, value)`. Then the invariants: size ≤ capacity, every access refreshes recency.
    '''),
    sread('Capacity invariant', [
        line('cap, items = 2, ["a", "b", "c"]', ''),
        line('kept = items[-cap:]', 'An LRU keeps the most recent `cap` keys.'),
        line('print(kept)', '', ('Kept keys?', ["`['b', 'c']`", "`['a', 'b']`"], 0, '')),
    ], output="['b', 'c']"),
    quiz(
        ('Which key does an LRU cache evict?', ['The least recently used', 'The largest'], 0, ''),
        ('Two structures behind an O(1) LRU?', ['Hash map + doubly linked list', 'Heap + array'], 0, ''),
    ),
    typealong('LRU cache', '''
        ```
        1
        -1
        3
        ```
    ''', ['int.ood-lld', 'int.ood-entities'], [
        walk('LRUCache with get and put on an OrderedDict', '', '', 'from collections import OrderedDict\n\nclass LRUCache:\n    def __init__(self, capacity):\n        self.cap = capacity\n        self.data = OrderedDict()\n\n    def get(self, key):\n        if key not in self.data:\n            return -1\n        self.data.move_to_end(key)\n        return self.data[key]\n\n    def put(self, key, value):\n        self.data[key] = value\n        self.data.move_to_end(key)\n        if len(self.data) > self.cap:\n            self.data.popitem(last=False)', '', [pattern('lru', r'class\s+LRUCache', 'Define LRUCache.')]),
        walk('Exercise it with capacity 2', '', '', 'c = LRUCache(2)\nc.put(1, 1)\nc.put(2, 2)\nprint(c.get(1))\nc.put(3, 3)\nprint(c.get(2))\nprint(c.get(3))', 'Getting 1 made 2 the least recent, so 3 evicts 2.', [out('lru', '1\n-1\n3')]),
    ]),
    assignment('Hit rate', '''
        Count hits and misses for gets of `[1, 2, 1, 3, 1]` on an LRU of capacity 2, inserting on a miss. Print `hits 2 misses 3`.
    ''', ['Prints `hits 2 misses 3`'],
        'from collections import OrderedDict\ncache, cap = OrderedDict(), 2\nhits = misses = 0\nfor k in [1, 2, 1, 3, 1]:\n    if k in cache:\n        hits += 1\n        cache.move_to_end(k)\n    else:\n        misses += 1\n        cache[k] = True\n        if len(cache) > cap:\n            cache.popitem(last=False)\nprint("hits", hits, "misses", misses)', ['int.ood-lld'],
        [out('Prints `hits 2 misses 3`', 'hits 2 misses 3')], ['Refresh on hit, evict on overflow.']),
], [('How do you get O(1) LRU operations?', 'A hash map for lookup plus a linked order for recency.')])
