# Python Module 9: professional typing. Executed inside v2_python.py.
MOD[0] = 'py-m09'

CONCEPTS.update({
    'py.hints': 'type hints: name: int, -> str',
    'py.hint-collections': 'list[int], dict[str, int], tuple[...]',
    'py.optional': 'X | None and union types',
    'py.isinstance': 'isinstance() and narrowing',
    'py.callable-hint': 'Callable types',
    'py.generic': 'generics with TypeVar',
    'py.protocol': 'Protocol: structural types',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Type hints', 15, ['py.hints'], [
    teach('Saying what type you expect', '''
        A **type hint** says what kind of value a variable, parameter or return is:

        ```python
        def fuel_for(laps: int) -> int:
            return laps * 3

        name: str = "Ava"
        ```

        `laps: int` means "laps should be a whole number"; `-> int` means "returns a whole number". Common types: `int`, `float` (decimal), `str`, `bool`.
    '''),
    read('Hints don\'t change how code runs', [
        line('def double(n: int) -> int:', 'Hinted.'),
        line('    return n * 2', ''),
        line('print(double(4))', ''),
        line('print(double("ab"))', 'Python does NOT enforce hints at run time...', ('What does this show?', ['An error', '`abab`'], 1, 'Hints are for tools and readers; Python runs it anyway.')),
    ], output='8\nabab'),
    teach('Who reads hints', '''
        Hints are checked by **tools**, not by Python itself:

        - Your editor (the Studio IDE included) uses them for autocomplete and red squiggles.
        - **mypy** and **pyright** scan your code and report type mistakes before you run it.

        In professional codebases, hints on every function are expected. They're documentation that tools can verify.
    '''),
    read('Reading hints back', [
        line('def area(w: float, h: float) -> float:', ''),
        line('    return w * h', ''),
        line('print(area.__annotations__["return"].__name__)', 'Hints are stored on the function.', ('What does this show?', ['`float`', '`area`'], 0, '')),
    ], output='float'),
    quiz(
        ('What does `-> str` mean?', ['The function takes a string', 'The function returns a string'], 1, ''),
        ('Does Python stop you passing the wrong type?', ['Yes, at run time', 'No; tools like mypy report it'], 1, ''),
    ),
    typealong('Hinted helper', '''
        We'll write a fully hinted function and use it:

        ```
        Lap 3: 58.5s
        ```
    ''', ['py.hints', 'py.def', 'py.param', 'py.return', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Define `describe(lap: int, secs: float) -> str` returning `f"Lap {lap}: {secs}s"`', '', 'Hints after each parameter and after `->`.',
              'def describe(lap: int, secs: float) -> str:\n    return f"Lap {lap}: {secs}s"', '',
              [pattern('hinted def', r'def\s+describe\(\s*lap\s*:\s*int\s*,\s*secs\s*:\s*float\s*\)\s*->\s*str\s*:', 'Write the hinted `def` line exactly.'),
               probe('returns text', 'describe(1, 2.0)', "'Lap 1: 2.0s'", 'Return the f-string.')]),
        bwalk('Show `describe(3, 58.5)`', '', '', 'print(describe(3, 58.5))', '', [out('lap text', 'Lap 3: 58.5s')]),
    ]),
    assignment('Hinted area', '''
        Define `area(w: float, h: float) -> float` that returns `w * h`. Show `area(2.5, 4.0)`.
    ''', ['Shows `10.0`', 'Parameters and return are hinted'],
        'def area(w: float, h: float) -> float:\n    return w * h\nprint(area(2.5, 4.0))', ['py.hints', 'py.def', 'py.param', 'py.return', 'py.print'],
        [out('Shows `10.0`', '10.0'), pattern('Parameters and return are hinted', r'def\s+area\(\s*w\s*:\s*float\s*,\s*h\s*:\s*float\s*\)\s*->\s*float\s*:', 'Hint both parameters and the return as `float`.')],
        ['`name: type` for parameters, `-> type` before the colon.']),
], [('How do you hint a return type?', '`def f(...) -> int:`')])

# ---------------------------------------------------------------- 2
lesson(2, 'Hinting collections', 12, ['py.hint-collections'], [
    teach('What is inside', '''
        For collections, say what they contain in square brackets:

        ```python
        times: list[int] = [58, 61]
        specs: dict[str, int] = {"hp": 255}
        point: tuple[float, float] = (29.7, -95.3)
        ```

        `dict[str, int]` means keys are strings and values are ints. A tuple lists the type of each position.
    '''),
    read('A hinted function on lists', [
        line('def fastest(times: list[int]) -> int:', 'Takes a list of ints, returns one int.'),
        line('    return min(times)', '`min` gives the smallest item.'),
        line('print(fastest([61, 58, 63]))', '', ('What does this show?', ['`58`', '`[58]`'], 0, '')),
    ], output='58'),
    teach('Nested types', '''
        Types nest naturally:

        ```python
        results: dict[str, list[int]] = {"Ava": [58, 60]}
        ```

        *"A dictionary from driver name (str) to a list of lap times (ints)."* Writing the hint forces you to be clear about your data's shape.
    '''),
    read('A nested structure', [
        line('results: dict[str, list[int]] = {"Ava": [58, 60], "Sam": [57]}', ''),
        line('print(len(results["Ava"]))', '', ('What does this show?', ['`2`', '`1`'], 0, 'Ava has two laps.')),
    ], output='2'),
    quiz(
        ('How do you hint "a list of strings"?', ['`list(str)`', '`list[str]`'], 1, ''),
        ('What does `dict[str, float]` describe?', ['Keys float, values str', 'Keys str, values float'], 1, ''),
    ),
    typealong('Best per driver', '''
        We'll write a hinted function that returns each driver's best lap:

        ```
        {'Ava': 58, 'Sam': 57}
        ```
    ''', ['py.hint-collections', 'py.hints', 'py.dict-update', 'py.dict', 'py.for-list', 'py.def', 'py.return', 'py.print'], [
        bwalk('Define `best(results: dict[str, list[int]]) -> dict[str, int]:`', '', '', 'def best(results: dict[str, list[int]]) -> dict[str, int]:', '',
              [pattern('hinted def', r'def\s+best\(\s*results\s*:\s*dict\[\s*str\s*,\s*list\[\s*int\s*\]\s*\]\s*\)\s*->\s*dict\[\s*str\s*,\s*int\s*\]\s*:', 'Write the hinted def line.')]),
        bwalk('In the body: make an empty dict `out: dict[str, int] = {}`, loop over names storing `min(results[name])`, return `out`', '', '',
              '    out: dict[str, int] = {}\n    for name in results:\n        out[name] = min(results[name])\n    return out', '',
              [probe('best works', 'best({"a": [3, 1]})', "{'a': 1}", 'Fill the body as described.')]),
        bwalk('Show `best({"Ava": [58, 60], "Sam": [57, 59]})`', '', '', 'print(best({"Ava": [58, 60], "Sam": [57, 59]}))', '',
              [out('bests', "{'Ava': 58, 'Sam': 57}")]),
    ]),
    assignment('Total per item', '''
        Define `totals(orders: dict[str, list[int]]) -> dict[str, int]` that returns each key's `sum` of its list. Show `totals({"oil": [2, 3], "filter": [1]})`.
    ''', ["Shows `{'oil': 5, 'filter': 1}`", 'Function is hinted with collection types'],
        'def totals(orders: dict[str, list[int]]) -> dict[str, int]:\n    out: dict[str, int] = {}\n    for k in orders:\n        out[k] = sum(orders[k])\n    return out\nprint(totals({"oil": [2, 3], "filter": [1]}))',
        ['py.hint-collections', 'py.hints', 'py.dict-update', 'py.dict', 'py.for-list', 'py.def', 'py.return', 'py.print'],
        [out("Shows `{'oil': 5, 'filter': 1}`", "{'oil': 5, 'filter': 1}"),
         pattern('Function is hinted with collection types', r'def\s+totals\(\s*orders\s*:\s*dict\[\s*str\s*,\s*list\[\s*int\s*\]\s*\]\s*\)\s*->\s*dict\[\s*str\s*,\s*int\s*\]', 'Hint it exactly as described.')],
        ['Same shape as `best`, with `sum` instead of `min`.']),
], [('Hint for a dict from names to lists of ints?', '`dict[str, list[int]]`')])

# ---------------------------------------------------------------- 3
lesson(3, 'Unions and None', 15, ['py.optional'], [
    teach('One of several types', '''
        `int | str` means "an int **or** a str". The most common case is "a value **or** nothing":

        ```python
        def find(name: str) -> int | None:
            ...
        ```

        `None` is Python's "no value" (it's what a function returns when it has no `return`). `X | None` says the result might be missing.
    '''),
    read('A lookup that can fail', [
        line('def lap_time(laps: dict[str, int], name: str) -> int | None:', ''),
        line('    if name in laps:', ''),
        line('        return laps[name]', ''),
        line('    return None', 'Explicitly nothing.'),
        line('print(lap_time({"Ava": 58}, "Sam"))', '', ('What does this show?', ['`0`', '`None`'], 1, '')),
    ], output='None'),
    teach('Checking for None', '''
        Before using an `X | None` value, check it with `is None` / `is not None`:

        ```python
        t = lap_time(laps, "Sam")
        if t is None:
            print("no time")
        else:
            print(t + 1)
        ```

        Type checkers know that inside `else`, `t` is definitely an `int`.
    '''),
    read('Handling the missing case', [
        line('def first(items: list[str]) -> str | None:', ''),
        line('    if len(items) == 0:', ''),
        line('        return None', ''),
        line('    return items[0]', ''),
        line('x = first([])', ''),
        line('if x is None:', '`is None` checks for nothing.'),
        line('    print("empty")', '', ('What does this show?', ['`empty`', 'An error'], 0, '')),
    ], output='empty'),
    quiz(
        ('What does `int | None` mean?', ['Always an int', 'An int, or None'], 1, ''),
        ('How do you check for None?', ['`x == "None"`', '`x is None`'], 1, ''),
    ),
    typealong('Find a driver', '''
        We'll look up a driver's number, handling "not found":

        **Ava** → `Number 7`. **Zed** → `Not found`.
    ''', ['py.optional', 'py.hints', 'py.hint-collections', 'py.dict', 'py.in', 'py.if', 'py.else', 'py.def', 'py.return', 'py.input', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Define `number_of(name: str) -> int | None` that returns the number from `{"Ava": 7, "Sam": 12}` or `None`', '', '',
              'def number_of(name: str) -> int | None:\n    numbers = {"Ava": 7, "Sam": 12}\n    if name in numbers:\n        return numbers[name]\n    return None', '',
              [probe('finds', '(number_of("Sam"), number_of("x"))', '(12, None)', 'Return the number, or None.'),
               pattern('hinted', r'def\s+number_of\(\s*name\s*:\s*str\s*\)\s*->\s*int\s*\|\s*None\s*:', 'Hint the return as `int | None`.')]),
        bwalk('Read a name, store `number_of(name)` in `n`', '', '', 'n = number_of(input())', '', [pattern('n =', r'n\s*=\s*number_of\(\s*input\(\s*\)\s*\)', 'Write `n = number_of(input())`.')]),
        bwalk('If `n is None` show `Not found`, else `Number N`', '', '', 'if n is None:\n    print("Not found")\nelse:\n    print(f"Number {n}")', '',
              [out('Ava', 'Number 7', stdin='Ava\n'), out('Zed', 'Not found', stdin='Zed\n')]),
    ]),
    assignment('Price lookup', '''
        Define `price_of(item: str) -> int | None` returning the price from `{"oil": 24, "filter": 9}` or `None`. Read an item name; show `$N` if found, else `Unknown item`.
    ''', ['Shows `$24` for `oil`', 'Shows `Unknown item` for `tire`', 'Return is hinted `int | None`'],
        'def price_of(item: str) -> int | None:\n    prices = {"oil": 24, "filter": 9}\n    if item in prices:\n        return prices[item]\n    return None\np = price_of(input())\nif p is None:\n    print("Unknown item")\nelse:\n    print(f"${p}")',
        ['py.optional', 'py.hints', 'py.hint-collections', 'py.dict', 'py.in', 'py.if', 'py.else', 'py.def', 'py.return', 'py.input', 'py.fstring', 'py.print', 'py.string'],
        [out('Shows `$24` for `oil`', '$24', stdin='oil\n'), out('Shows `Unknown item` for `tire`', 'Unknown item', stdin='tire\n'),
         pattern('Return is hinted `int | None`', r'->\s*int\s*\|\s*None', 'Hint the return as `int | None`.')],
        ['Check with `is None`.']),
], [('What does `X | None` warn the caller about?', 'The value may be missing; check `is None` first.')])

# ---------------------------------------------------------------- 4
lesson(4, 'isinstance and narrowing', 12, ['py.isinstance'], [
    teach('Checking a value\'s type', '''
        `isinstance(value, type)` is True if the value is of that type:

        ```python
        isinstance(5, int)      # True
        isinstance("5", int)    # False
        ```

        With a union like `int | str`, check which one you got before using it.
    '''),
    read('Handling two types', [
        line('def show(v: int | str) -> str:', ''),
        line('    if isinstance(v, int):', ''),
        line('        return f"number {v * 2}"', 'Here `v` is definitely an int.'),
        line('    return f"text {v.upper()}"', 'Here it must be a str.'),
        line('print(show(4))', ''),
        line('print(show("rx"))', '', ('What does this line show?', ['`text RX`', '`number rxrx`'], 0, '')),
    ], output='number 8\ntext RX'),
    teach('Narrowing', '''
        After an `isinstance` check, type checkers **narrow** the type: inside the `if`, they know exactly what `v` is, so `v * 2` and `v.upper()` are both allowed in the right places.

        `isinstance` also accepts a tuple of types: `isinstance(v, (int, float))`.
    '''),
    read('Number or not', [
        line('values = [3, "x", 2.5]', ''),
        line('nums = [v for v in values if isinstance(v, (int, float))]', ''),
        line('print(nums)', '', ('What does this show?', ['`[3, 2.5]`', "`[3, 'x', 2.5]`"], 0, '')),
    ], output='[3, 2.5]'),
    quiz(
        ('What is `isinstance(2.0, int)`?', ['`True`', '`False`'], 1, '2.0 is a float.'),
        ('What does narrowing mean?', ['Making a list shorter', 'A checker knowing the exact type inside an isinstance branch'], 1, ''),
    ),
    typealong('Normalise a speed', '''
        Speeds arrive as numbers or as text like `"120"`. We'll normalise them to ints:

        ```
        [120, 95, 80]
        ```
    ''', ['py.isinstance', 'py.optional', 'py.hints', 'py.hint-collections', 'py.int-convert', 'py.comprehension', 'py.def', 'py.return', 'py.print'], [
        bwalk('Define `to_int(v: int | str) -> int`: if `v` is an int return it, else return `int(v)`', '', '',
              'def to_int(v: int | str) -> int:\n    if isinstance(v, int):\n        return v\n    return int(v)', '',
              [probe('to_int', '(to_int(5), to_int("6"))', '(5, 6)', 'Use `isinstance(v, int)`.')]),
        bwalk('Show `[to_int(v) for v in [120, "95", "80"]]`', '', '', 'print([to_int(v) for v in [120, "95", "80"]])', '', [out('ints', '[120, 95, 80]')]),
    ]),
    assignment('Labels', '''
        Define `label(v: int | str) -> str`: if `v` is an int return `f"#{v}"`, otherwise return `v.upper()`. Show `[label(v) for v in [7, "rx"]]`.
    ''', ["Shows `['#7', 'RX']`", 'Uses isinstance'],
        'def label(v: int | str) -> str:\n    if isinstance(v, int):\n        return f"#{v}"\n    return v.upper()\nprint([label(v) for v in [7, "rx"]])',
        ['py.isinstance', 'py.optional', 'py.hints', 'py.comprehension', 'py.def', 'py.return', 'py.print'],
        [out("Shows `['#7', 'RX']`", "['#7', 'RX']"), pattern('Uses isinstance', r'isinstance\(\s*v\s*,\s*int\s*\)', 'Check with `isinstance(v, int)`.')],
        ['Same shape as `to_int`.']),
], [('What does isinstance check?', 'Whether a value is of a given type.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Callable types', 12, ['py.callable-hint'], [
    teach('Hinting a function parameter', '''
        Functions can be passed around, so they need hints too. `Callable[[ArgTypes], ReturnType]`:

        ```python
        from collections.abc import Callable

        def apply(f: Callable[[int], int], x: int) -> int:
            return f(x)
        ```

        `Callable[[int], int]` means "a function taking one int and returning an int".
    '''),
    read('Passing a function', [
        line('from collections.abc import Callable', ''),
        line('def apply(f: Callable[[int], int], x: int) -> int:', ''),
        line('    return f(x)', ''),
        line('print(apply(lambda n: n + 10, 5))', '', ('What does this show?', ['`15`', '`5`'], 0, '')),
    ], output='15'),
    teach('Several arguments', '''
        List every argument type inside the inner brackets:

        ```python
        Callable[[str, int], bool]
        ```

        *"takes a str and an int, returns a bool"*. Decorators and callbacks (functions called later, e.g. "on click") are hinted this way.
    '''),
    read('A two-argument callback', [
        line('from collections.abc import Callable', ''),
        line('def check(rule: Callable[[int, int], bool], a: int, b: int) -> str:', ''),
        line('    return "pass" if rule(a, b) else "fail"', '`x if cond else y` picks one of two values in a single line.'),
        line('print(check(lambda a, b: a < b, 3, 9))', '', ('What does this show?', ['`pass`', '`fail`'], 0, '')),
    ], output='pass'),
    quiz(
        ('What does `Callable[[str], int]` describe?', ['A function taking a str and returning an int', 'A list of strings'], 0, ''),
        ('Where do you import Callable from?', ['`collections.abc`', '`math`'], 0, ''),
    ),
    typealong('Apply to all laps', '''
        We'll write a hinted function that applies any int→int function to every lap:

        ```
        [59, 62]
        ```
    ''', ['py.callable-hint', 'py.hints', 'py.hint-collections', 'py.lambda', 'py.comprehension', 'py.def', 'py.return', 'py.print'], [
        bwalk('Import `Callable` from `collections.abc`', '', '', 'from collections.abc import Callable', '',
              [pattern('import', r'(?m)^from\s+collections\.abc\s+import\s+Callable\s*$', 'Write the import.')]),
        bwalk('Define `map_all(f: Callable[[int], int], xs: list[int]) -> list[int]` returning `[f(x) for x in xs]`', '', '',
              'def map_all(f: Callable[[int], int], xs: list[int]) -> list[int]:\n    return [f(x) for x in xs]', '',
              [probe('map_all', 'map_all(lambda n: n * 2, [1, 2])', '[2, 4]', 'Return the comprehension.'),
               pattern('hinted', r'f\s*:\s*Callable\[\s*\[\s*int\s*\]\s*,\s*int\s*\]', 'Hint `f` as `Callable[[int], int]`.')]),
        bwalk('Show `map_all(lambda t: t + 1, [58, 61])`', 'A penalty second on each lap.', '', 'print(map_all(lambda t: t + 1, [58, 61]))', '', [out('penalised', '[59, 62]')]),
    ]),
    assignment('Filter with a rule', '''
        Import `Callable`. Define `keep(rule: Callable[[int], bool], xs: list[int]) -> list[int]` returning the items where `rule(x)` is True. Show `keep(lambda t: t < 60, [58, 61, 57])`.
    ''', ['Shows `[58, 57]`', 'rule is hinted as Callable[[int], bool]'],
        'from collections.abc import Callable\ndef keep(rule: Callable[[int], bool], xs: list[int]) -> list[int]:\n    return [x for x in xs if rule(x)]\nprint(keep(lambda t: t < 60, [58, 61, 57]))',
        ['py.callable-hint', 'py.hints', 'py.hint-collections', 'py.lambda', 'py.comprehension', 'py.def', 'py.return', 'py.print'],
        [out('Shows `[58, 57]`', '[58, 57]'), pattern('rule is hinted as Callable[[int], bool]', r'rule\s*:\s*Callable\[\s*\[\s*int\s*\]\s*,\s*bool\s*\]', 'Hint `rule` as `Callable[[int], bool]`.')],
        ['A comprehension with `if rule(x)`.']),
], [('Hint for "function from int to bool"?', '`Callable[[int], bool]`')])

# ---------------------------------------------------------------- 6
lesson(6, 'Generics with TypeVar', 15, ['py.generic'], [
    teach('Keeping the type flowing through', '''
        `def first(items: list) -> object` loses information: a list of strings goes in, but the checker no longer knows a **string** comes out.

        A **type variable** links them:

        ```python
        from typing import TypeVar
        T = TypeVar("T")

        def first(items: list[T]) -> T:
            return items[0]
        ```

        Whatever type the list holds, that's the return type.
    '''),
    read('One function, any element type', [
        line('from typing import TypeVar', ''),
        line('T = TypeVar("T")', 'A placeholder type.'),
        line('def last(items: list[T]) -> T:', 'Returns the same type the list holds.'),
        line('    return items[-1]', ''),
        line('print(last([1, 2, 3]) + 1)', 'Checker knows this is an int.'),
        line('print(last(["a", "b"]).upper())', 'And this is a str.', ('What does this line show?', ['`B`', '`b`'], 0, '')),
    ], output='4\nB'),
    teach('Generic classes', '''
        Classes can be generic too, using `Generic[T]`:

        ```python
        from typing import Generic, TypeVar
        T = TypeVar("T")

        class Box(Generic[T]):
            def __init__(self, item: T) -> None:
                self.item = item
        ```

        `Box[int]` holds ints, `Box[str]` holds strings: one class, checked precisely. (`-> None` hints a function that returns nothing.)
    '''),
    read('A generic container', [
        line('from typing import Generic, TypeVar', ''),
        line('T = TypeVar("T")', ''),
        line('class Box(Generic[T]):', ''),
        line('    def __init__(self, item: T) -> None:', ''),
        line('        self.item = item', ''),
        line('    def get(self) -> T:', ''),
        line('        return self.item', ''),
        line('print(Box("RX-7").get())', '', ('What does this show?', ['`RX-7`', '`T`'], 0, '')),
    ], output='RX-7'),
    quiz(
        ('What does a TypeVar do?', ['Converts types', 'Links input and output types so the checker keeps track'], 1, ''),
        ('`def f(x: T) -> T` with `f(3)` returns which type?', ['`int`', '`T`'], 0, ''),
    ),
    typealong('Generic stack', '''
        We'll build a hinted generic `Stack` and use it with strings:

        ```
        S13
        1
        ```
    ''', ['py.generic', 'py.hints', 'py.hint-collections', 'py.class', 'py.init', 'py.method', 'py.append', 'py.return', 'py.len', 'py.print', 'py.string'], [
        bwalk('Import `Generic` and `TypeVar` and create `T = TypeVar("T")`', '', '', 'from typing import Generic, TypeVar\nT = TypeVar("T")', '',
              [pattern('typevar', r'T\s*=\s*TypeVar\(\s*"T"\s*\)', 'Create `T = TypeVar("T")`.')]),
        bwalk('Define `class Stack(Generic[T])` with `__init__` setting `self.items: list[T] = []`', '', '',
              'class Stack(Generic[T]):\n    def __init__(self) -> None:\n        self.items: list[T] = []', '', [probe('empty', 'Stack().items', '[]', 'Initialise `self.items` to an empty list.')]),
        bwalk('Add `push(self, item: T) -> None` (append) and `pop(self) -> T` (return `self.items.pop()`)', '`.pop()` removes and returns the last item.', '',
              '    def push(self, item: T) -> None:\n        self.items.append(item)\n    def pop(self) -> T:\n        return self.items.pop()', '',
              [probe('push/pop', '(lambda s: (s.push(1), s.push(2), s.pop())[2])(Stack())', '2', 'Add both methods.')]),
        bwalk('Make `s = Stack[str]()`, push `"RX-7"` and `"S13"`, show `s.pop()`, then `len(s.items)`', '', '',
              's = Stack[str]()\ns.push("RX-7")\ns.push("S13")\nprint(s.pop())\nprint(len(s.items))', '', [out('S13 then 1', 'S13\n1')]),
    ]),
    assignment('Generic first-or-default', '''
        Import `TypeVar`; make `T`. Define `first_or(items: list[T], default: T) -> T` that returns `items[0]` if the list has items, otherwise `default`. Show `first_or([], "none")` and `first_or([5, 6], 0)`.
    ''', ['Shows `none` then `5`', 'Uses TypeVar T in the hints'],
        'from typing import TypeVar\nT = TypeVar("T")\ndef first_or(items: list[T], default: T) -> T:\n    if len(items) > 0:\n        return items[0]\n    return default\nprint(first_or([], "none"))\nprint(first_or([5, 6], 0))',
        ['py.generic', 'py.hints', 'py.hint-collections', 'py.return', 'py.len', 'py.print', 'py.string'],
        [out('Shows `none` then `5`', 'none\n5'), pattern('Uses TypeVar T in the hints', r'items\s*:\s*list\[\s*T\s*\]\s*,\s*default\s*:\s*T\s*\)\s*->\s*T', 'Hint as `(items: list[T], default: T) -> T`.')],
        ['Check `len(items) > 0`.']),
], [('Why TypeVar?', 'So the type that goes in is the type that comes out, as far as checkers know.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Protocols', 15, ['py.protocol'], [
    teach('"Anything with these methods"', '''
        Inheritance says "is a kind of". A **Protocol** says "has these methods", with no inheritance needed:

        ```python
        from typing import Protocol

        class Drivable(Protocol):
            def drive(self) -> str: ...
        ```

        Any class with a `drive(self) -> str` method counts as `Drivable`. The `...` means "no body; this is just the shape".
    '''),
    read('Two unrelated classes, one protocol', [
        line('from typing import Protocol', ''),
        line('class Drivable(Protocol):', ''),
        line('    def drive(self) -> str: ...', ''),
        line('class Car:', 'Does NOT inherit from Drivable.'),
        line('    def drive(self) -> str:', ''),
        line('        return "vroom"', ''),
        line('class Kart:', ''),
        line('    def drive(self) -> str:', ''),
        line('        return "buzz"', ''),
        line('def test(d: Drivable) -> None:', 'Accepts anything with drive().'),
        line('    print(d.drive())', ''),
        line('test(Kart())', '', ('What does this show?', ['`buzz`', 'A type error'], 0, 'Kart has the right method, so it fits.')),
    ], output='buzz'),
    teach('Duck typing, checked', '''
        Python has always been **duck typed**: "if it walks like a duck...". Protocols let type checkers verify that, so you get flexibility *and* safety.

        They're how you write code that works with any database, any logger, any car: whatever has the right methods.
    '''),
    read('A protocol with data', [
        line('from typing import Protocol', ''),
        line('class Priced(Protocol):', ''),
        line('    price: int', 'Protocols can require attributes too.'),
        line('class Part:', ''),
        line('    def __init__(self, price: int) -> None:', ''),
        line('        self.price = price', ''),
        line('def total(items: list[Priced]) -> int:', ''),
        line('    return sum(i.price for i in items)', ''),
        line('print(total([Part(10), Part(5)]))', '', ('What does this show?', ['`15`', 'An error'], 0, '')),
    ], output='15'),
    quiz(
        ('Does a class need to inherit from a Protocol to match it?', ['Yes', 'No: having the right methods is enough'], 1, ''),
        ('What does `...` mean as a method body in a Protocol?', ['An error', 'No body; it only describes the shape'], 1, ''),
    ),
    typealong('Any sensor', '''
        We'll define a `Sensor` protocol and use two unrelated sensor classes with one function:

        ```
        90
        1.2
        ```
    ''', ['py.protocol', 'py.hints', 'py.hint-collections', 'py.class', 'py.method', 'py.return', 'py.def', 'py.for-list', 'py.print'], [
        bwalk('Import `Protocol`; define `class Sensor(Protocol)` with `def read(self) -> float: ...`', '', '',
              'from typing import Protocol\nclass Sensor(Protocol):\n    def read(self) -> float: ...', '',
              [pattern('protocol', r'class\s+Sensor\(\s*Protocol\s*\)\s*:\s*\n\s+def\s+read\(\s*self\s*\)\s*->\s*float\s*:\s*\.\.\.', 'Define the protocol as described.')]),
        bwalk('Define `class Coolant` whose `read` returns `90` and `class Boost` whose `read` returns `1.2`', 'Neither inherits from Sensor.', '',
              'class Coolant:\n    def read(self) -> float:\n        return 90\nclass Boost:\n    def read(self) -> float:\n        return 1.2', '',
              [probe('reads', '(Coolant().read(), Boost().read())', '(90, 1.2)', 'Define both classes.')]),
        bwalk('Define `show_all(sensors: list[Sensor]) -> None` printing each `read()`, and call it with both', '', '',
              'def show_all(sensors: list[Sensor]) -> None:\n    for s in sensors:\n        print(s.read())\nshow_all([Coolant(), Boost()])', '', [out('readings', '90\n1.2')]),
    ]),
    assignment('Any speaker', '''
        Import `Protocol`. Define `class Speaker(Protocol)` with `def speak(self) -> str: ...`. Define `Horn` (speak returns `"beep"`) and `Radio` (returns `"music"`), not inheriting from Speaker.

        Define `play(items: list[Speaker]) -> None` printing each `speak()`, and call it with `[Horn(), Radio()]`.
    ''', ['Shows `beep` then `music`', 'Speaker is a Protocol'],
        'from typing import Protocol\nclass Speaker(Protocol):\n    def speak(self) -> str: ...\nclass Horn:\n    def speak(self) -> str:\n        return "beep"\nclass Radio:\n    def speak(self) -> str:\n        return "music"\ndef play(items: list[Speaker]) -> None:\n    for s in items:\n        print(s.speak())\nplay([Horn(), Radio()])',
        ['py.protocol', 'py.hints', 'py.hint-collections', 'py.class', 'py.method', 'py.return', 'py.def', 'py.for-list', 'py.print'],
        [out('Shows `beep` then `music`', 'beep\nmusic'), pattern('Speaker is a Protocol', r'class\s+Speaker\(\s*Protocol\s*\)', 'Define `class Speaker(Protocol):`.')],
        ['Same shape as the Sensor walkthrough.']),
], [('Protocol vs inheritance?', 'Protocol: "has these methods". Inheritance: "is a kind of".')])
