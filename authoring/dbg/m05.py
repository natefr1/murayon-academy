# Debugging Module 5: memory and state.
MOD[0] = 'dbg-m05'

CONCEPTS.update({
    'dbg.aliasing': 'aliasing and shared mutable state',
    'dbg.defaults': 'mutable default arguments',
    'dbg.globals': 'hidden global state',
})

lesson(1, 'Aliasing', 15, ['dbg.aliasing'], [
    teach('Two names, one object', '''
        When two variables refer to the **same** list or dict, a change through one shows up in the other. Bugs appear as "data changed by itself".

        Classic traps: `b = a` for lists, `[[0] * 3] * 3` (three references to one row), and storing a caller's list without copying.
    '''),
    sread('The grid trap', [
        line('grid = [[0] * 3] * 3', 'Three references to the SAME row.'),
        line('grid[0][0] = 9', ''),
        line('print(grid)', '', ('How many 9s?', ['3', '1'], 0, '')),
        line('grid = [[0] * 3 for _ in range(3)]; grid[0][0] = 9; print(grid)', 'A comprehension makes separate rows.'),
    ], output='[[9, 0, 0], [9, 0, 0], [9, 0, 0]]\n[[9, 0, 0], [0, 0, 0], [0, 0, 0]]'),
    teach('Detecting aliases', '''
        `a is b` or `id(a) == id(b)` tells you two names share one object. Print it when data changes unexpectedly.
    '''),
    sread('Stored reference', [
        line('class Session:', ''),
        line('    def __init__(self, laps): self.laps = laps', 'Stores the caller\'s list, not a copy.'),
        line('mine = [61, 60]', ''),
        line('s = Session(mine)', ''),
        line('mine.clear()', ''),
        line('print(s.laps, s.laps is mine)', '', ('What prints?', ['`[] True`', '`[61, 60] False`'], 0, '')),
    ], output='[] True'),
    quiz(
        ('`[[0] * 3] * 3` creates how many distinct rows?', ['1', '3'], 0, ''),
        ('How do you check if two names share an object?', ['`a is b`', '`a == b`'], 0, ''),
    ),
    typealong('Defensive copy', '''
        ```
        session keeps [61, 60]
        ```
    ''', ['dbg.aliasing'], [
        walk('Store a copy in __init__', '', '', 'class Session:\n    def __init__(self, laps):\n        self.laps = list(laps)', '`list(x)` makes a new list.', [pattern('copy', r'self\.laps\s*=\s*list\(laps\)', 'Copy the list.')]),
        walk('Show the caller clearing their list no longer affects it', '', '', 'mine = [61, 60]\ns = Session(mine)\nmine.clear()\nprint("session keeps", s.laps)', '', [out('copy', 'session keeps [61, 60]')]),
    ]),
    assignment('Independent rows', '''
        Build a 2×2 grid of zeros with a list comprehension, set `grid[1][1] = 5`, and print it: `[[0, 0], [0, 5]]`.
    ''', ['Prints `[[0, 0], [0, 5]]`'],
        'grid = [[0] * 2 for _ in range(2)]\ngrid[1][1] = 5\nprint(grid)', ['dbg.aliasing'],
        [out('Prints `[[0, 0], [0, 5]]`', '[[0, 0], [0, 5]]')], ['One new row per iteration.']),
], [('What is aliasing?', 'Two names referring to the same mutable object.')])

lesson(2, 'Mutable defaults', 12, ['dbg.defaults'], [
    teach('Python\'s famous gotcha', '''
        Default argument values are created **once**, when the function is defined. A mutable default (`[]`, `{}`) is shared between every call:

        ```python
        def add(item, bag=[]):   # one list for all calls!
            bag.append(item)
            return bag
        ```

        Fix: default to `None` and create the list inside.
    '''),
    sread('Shared default', [
        line('def log(msg, entries=[]):', ''),
        line('    entries.append(msg)', ''),
        line('    return entries', ''),
        line('log("a")', ''),
        line('print(log("b"))', '', ('What prints?', ["`['a', 'b']`", "`['b']`"], 0, 'The same list survived from the first call.')),
    ], output="['a', 'b']"),
    teach('The None pattern', '''
        ```python
        def log(msg, entries=None):
            if entries is None:
                entries = []
        ```
    '''),
    sread('Fixed', [
        line('def log(msg, entries=None):', ''),
        line('    if entries is None: entries = []', ''),
        line('    entries.append(msg)', ''),
        line('    return entries', ''),
        line('log("a")', ''),
        line('print(log("b"))', '', ('What prints?', ["`['b']`", "`['a', 'b']`"], 0, '')),
    ], output="['b']"),
    quiz(
        ('When is a default value created?', ['Once, when the function is defined', 'On every call'], 0, ''),
        ('Safe default for a list parameter?', ['None', '[]'], 0, ''),
    ),
    typealong('Fix the cart', '''
        ```
        Ava: ['turbo']
        Sam: ['brakes']
        ```
    ''', ['dbg.defaults'], [
        walk('Write `new_cart(item, cart=None)`', '', '', 'def new_cart(item, cart=None):\n    if cart is None:\n        cart = []\n    cart.append(item)\n    return cart', '', [pattern('none', r'cart=None', 'Default to None.')]),
        walk('Two customers get separate carts', '', '', 'print("Ava:", new_cart("turbo"))\nprint("Sam:", new_cart("brakes"))', '', [out('carts', "Ava: ['turbo']\nSam: ['brakes']")]),
    ]),
    assignment('Fresh dict', '''
        Write `tally(word, counts=None)` that creates a new dict when counts is None, increments the word, and returns the dict. Print `tally("rx")` twice: `{'rx': 1}` both times.
    ''', ["Prints `{'rx': 1}` twice"],
        'def tally(word, counts=None):\n    if counts is None:\n        counts = {}\n    counts[word] = counts.get(word, 0) + 1\n    return counts\n\nprint(tally("rx"))\nprint(tally("rx"))', ['dbg.defaults'],
        [out("Prints `{'rx': 1}` twice", "{'rx': 1}\n{'rx': 1}")], ['None, then {}.']),
], [('Why is `def f(x=[])` dangerous?', 'The same list is shared across all calls.')])

lesson(3, 'Hidden global state', 12, ['dbg.globals'], [
    teach('Spooky action at a distance', '''
        A function that reads or changes **global** variables behaves differently depending on what ran before it. Tests pass alone and fail together; bugs depend on call order.

        Prefer passing values in and returning results. If state is needed, keep it in an object you pass around, so you can see who touches it.
    '''),
    sread('Order-dependent result', [
        line('rate = 1.0', ''),
        line('def set_race_mode(): global rate; rate = 1.2', ''),
        line('def power(hp): return hp * rate', 'Depends on a global.'),
        line('print(power(200))', ''),
        line('set_race_mode()', ''),
        line('print(power(200))', 'Same call, different answer.', ('What prints second?', ['`240.0`', '`200.0`'], 0, '')),
    ], output='200.0\n240.0'),
    teach('Pass state explicitly', '''
        `power(hp, rate)` always gives the same output for the same input: a **pure** function. Pure functions are trivial to test and debug.
    '''),
    sread('Pure version', [
        line('def power(hp, rate): return hp * rate', ''),
        line('print(power(200, 1.0), power(200, 1.2))', '', ('Does order matter now?', ['No', 'Yes'], 0, '')),
    ], output='200.0 240.0'),
    quiz(
        ('What is a pure function?', ['Same inputs always give the same output, no side effects', 'A function with no parameters'], 0, ''),
        ('Symptom of hidden global state?', ['Tests pass alone but fail together', 'Syntax errors'], 0, ''),
    ),
    typealong('Config object', '''
        ```
        street: 200.0 hp
        race: 240.0 hp
        ```
    ''', ['dbg.globals'], [
        walk('A Mode class holding the rate', '', '', 'class Mode:\n    def __init__(self, name, rate):\n        self.name = name\n        self.rate = rate', '', [pattern('mode', r'class\s+Mode', 'Define Mode.')]),
        walk('A pure function using the passed-in mode', '', '', 'def power(hp, mode):\n    return hp * mode.rate\n\nfor m in [Mode("street", 1.0), Mode("race", 1.2)]:\n    print(f"{m.name}: {power(200, m)} hp")', '', [out('modes', 'street: 200.0 hp\nrace: 240.0 hp')]),
    ]),
    assignment('Remove the global', '''
        Rewrite `def total(): return sum(LAPS)` as `total(laps)` and print `total([61, 59])`: `120`.
    ''', ['Prints `120`'],
        'def total(laps):\n    return sum(laps)\n\nprint(total([61, 59]))', ['dbg.globals'],
        [out('Prints `120`', '120')], ['Pass the list in.']),
], [('Why avoid global state?', 'Behaviour then depends on call order, making bugs hard to reproduce.')])
