# Foundations Module 8: memory.
MOD[0] = 'fnd-m08'

CONCEPTS.update({
    'fnd.references': 'names refer to objects',
    'fnd.mutability': 'mutable vs immutable values',
    'fnd.lifetime': 'object lifetime and garbage collection',
})

lesson(1, 'Names point at objects', 15, ['fnd.references'], [
    teach('Labels, not boxes', '''
        In Python a variable is a **label** stuck on an object in memory. `b = a` doesn't copy; it sticks a second label on the **same** object.

        `id(x)` shows an object's identity; `a is b` asks "same object?", while `a == b` asks "same value?".
    '''),
    sread('Two labels, one list', [
        line('a = [1, 2]', ''),
        line('b = a', ''),
        line('b.append(3)', ''),
        line('print(a, a is b)', '', ('What prints?', ['`[1, 2, 3] True`', '`[1, 2] False`'], 0, 'Both names point at one list.')),
    ], output='[1, 2, 3] True'),
    teach('Copying on purpose', '''
        `b = a.copy()` (or `list(a)`) makes a new list with the same items. Now changing b leaves a alone.
    '''),
    sread('A real copy', [
        line('a = [1, 2]', ''),
        line('b = a.copy()', ''),
        line('b.append(3)', ''),
        line('print(a, b, a == b, a is b)', '', ('What is a?', ['`[1, 2]`', '`[1, 2, 3]`'], 0, '')),
    ], output='[1, 2] [1, 2, 3] False False'),
    quiz(
        ('After `b = a` (lists), does changing b change a?', ['Yes', 'No'], 0, ''),
        ('`is` checks?', ['Same object', 'Same value'], 0, ''),
    ),
    typealong('Setup sheets', '''
        ```
        base: ['soft springs']
        race: ['soft springs', 'stiff swaybar']
        ```
    ''', ['fnd.references', 'fnd.collections'], [
        walk('Create a base setup and copy it for race day', '', '', 'base = ["soft springs"]\nrace = base.copy()', '', [pattern('copy', r'base\.copy\(\)', 'Copy the list.')]),
        walk('Change only the race setup', '', '', 'race.append("stiff swaybar")\nprint("base:", base)\nprint("race:", race)', '', [out('setups', "base: ['soft springs']\nrace: ['soft springs', 'stiff swaybar']")]),
    ]),
    assignment('Same or equal', '''
        With `x = [5]` and `y = [5]`, print `x == y` and `x is y`: `True False`.
    ''', ['Prints `True False`'],
        'x = [5]\ny = [5]\nprint(x == y, x is y)', ['fnd.references'],
        [out('Prints `True False`', 'True False')], ['Equal values, different objects.']),
], [('Does `b = a` copy a list in Python?', 'No: both names refer to the same list.')])

lesson(2, 'Mutable and immutable', 12, ['fnd.mutability'], [
    teach('Can it change?', '''
        **Mutable** objects can change in place: lists, dicts, sets. **Immutable** ones can't: ints, floats, strings, tuples. "Changing" an immutable value really makes a new object and moves the label.

        ```python
        s = "rx"
        s.upper()      # makes a NEW string; s is still "rx"
        s = s.upper()  # move the label to the new string
        ```
    '''),
    sread('Strings don\'t change', [
        line('s = "rx-7"', ''),
        line('s.upper()', 'The result is thrown away.'),
        line('print(s)', '', ('What prints?', ['`rx-7`', '`RX-7`'], 0, '')),
        line('s = s.upper(); print(s)', ''),
    ], output='rx-7\nRX-7'),
    teach('Functions and mutation', '''
        Passing a list to a function passes the **same** list: the function can change it. Passing an int can't change the caller's int.
    '''),
    sread('Side effects', [
        line('def add_part(parts): parts.append("turbo")', ''),
        line('def add_one(n): n = n + 1', ''),
        line('parts, n = [], 5', ''),
        line('add_part(parts); add_one(n)', ''),
        line('print(parts, n)', '', ('What prints?', ["`['turbo'] 5`", "`[] 6`"], 0, '')),
    ], output="['turbo'] 5"),
    quiz(
        ('Is a string mutable in Python?', ['No', 'Yes'], 0, ''),
        ('Can a function change a list you pass it?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Tuple settings', '''
        ```
        (7500, 14)
        cannot change: 'tuple' object does not support item assignment
        ```
    ''', ['fnd.mutability', 'fnd.errors'], [
        walk('Store fixed limits in a tuple', 'Tuples use parentheses and are immutable.', '', 'limits = (7500, 14)\nprint(limits)', '', [out('tuple', '(7500, 14)')]),
        walk('Try to change one and catch the error', '', '', 'try:\n    limits[0] = 9000\nexcept TypeError as e:\n    print("cannot change:", e)', '', [out('immutable', "(7500, 14)\ncannot change: 'tuple' object does not support item assignment")]),
    ]),
    assignment('Clear in place', '''
        Write `reset(log)` that calls `log.clear()`. Call it on `entries = ["a", "b"]` and print `entries`: `[]`.
    ''', ['Prints `[]`'],
        'def reset(log):\n    log.clear()\n\nentries = ["a", "b"]\nreset(entries)\nprint(entries)', ['fnd.mutability'],
        [out('Prints `[]`', '[]')], ['The function changes the same list.']),
], [('Name two immutable and two mutable Python types.', 'Immutable: int, str (also tuple). Mutable: list, dict.')])

lesson(3, 'How long objects live', 12, ['fnd.lifetime'], [
    teach('Garbage collection', '''
        When no label points at an object any more, Python frees its memory automatically (**garbage collection**). In C you free memory yourself; forget and you **leak** it.

        Memory isn't infinite: a program that keeps adding to a list forever will eventually run out.
    '''),
    sread('Counting references', [
        line('import sys', ''),
        line('data = [1, 2, 3]', ''),
        line('alias = data', ''),
        line('print(sys.getrefcount(data) >= 3)', 'data, alias, and the temporary argument.', ('What prints?', ['`True`', '`False`'], 0, '')),
        line('del alias', 'Remove one label.'),
    ], output='True'),
    teach('Sizes', '''
        `sys.getsizeof(x)` estimates an object's size in bytes. Large lists of numbers add up quickly; that's why data tools use compact arrays.
    '''),
    sread('Bigger lists use more memory', [
        line('import sys', ''),
        line('small = list(range(10))', ''),
        line('big = list(range(10000))', ''),
        line('print(sys.getsizeof(big) > sys.getsizeof(small))', '', ('What prints?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('When does Python free an object?', ['When nothing refers to it', 'When the program starts'], 0, ''),
        ('What is a memory leak?', ['Memory that is never freed', 'A crash'], 0, ''),
    ),
    typealong('Bounded history', '''
        ```
        kept 3: [3, 4, 5]
        ```
    ''', ['fnd.lifetime', 'fnd.collections'], [
        walk('Start an empty history and a limit', '', '', 'history = []\nLIMIT = 3', '', [pattern('limit', r'LIMIT\s*=\s*3', 'Set the limit.')]),
        walk('Add five readings, dropping the oldest when over the limit', 'Old readings lose their last reference and get freed.', '', 'for reading in [1, 2, 3, 4, 5]:\n    history.append(reading)\n    if len(history) > LIMIT:\n        history.pop(0)\nprint("kept", len(history), end=": ")\nprint(history)', '', [out('history', 'kept 3: [3, 4, 5]')]),
    ]),
    assignment('Delete a key', '''
        Remove `"old"` from `cache = {"old": 1, "new": 2}` with `del` and print the dict: `{'new': 2}`.
    ''', ["Prints `{'new': 2}`"],
        'cache = {"old": 1, "new": 2}\ndel cache["old"]\nprint(cache)', ['fnd.lifetime'],
        [out("Prints `{'new': 2}`", "{'new': 2}")], ['del removes a reference.']),
], [('What is garbage collection?', 'Automatically freeing objects nothing refers to.')])
