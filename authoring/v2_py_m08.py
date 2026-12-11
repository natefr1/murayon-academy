# Python Module 8: intermediate Python. Executed inside v2_python.py.
MOD[0] = 'py-m08'

CONCEPTS.update({
    'py.enumerate-zip': 'enumerate() and zip()',
    'py.iter': 'iterators: iter() and next()',
    'py.yield': 'generators: yield',
    'py.genexpr': 'generator expressions and sum/any/all',
    'py.args': '*args and **kwargs',
    'py.decorator': 'decorators: wrapping a function',
    'py.decorator-args': 'decorators for functions with arguments',
    'py.context': 'context managers: __enter__ / __exit__',
    'py.contextlib': '@contextmanager',
})

# ---------------------------------------------------------------- 1
lesson(1, 'enumerate and zip', 12, ['py.enumerate-zip'], [
    teach('Position and item together', '''
        `enumerate(list)` gives each item **with its position**, as a pair you unpack in the `for`:

        ```python
        for i, car in enumerate(cars):
            print(i, car)
        ```

        `enumerate(cars, 1)` starts counting at 1 instead of 0. Handy for numbered lists. (`print(a, b)` shows several values separated by spaces.)
    '''),
    read('Numbered results', [
        line('finish = ["Ava", "Sam", "Lee"]', ''),
        line('for place, name in enumerate(finish, 1):', '`place` counts from 1; `name` is the item.'),
        line('    print(place, name)', '', ('What is the first line shown?', ['`0 Ava`', '`1 Ava`'], 1, 'We started counting at 1.')),
    ], output='1 Ava\n2 Sam\n3 Lee'),
    teach('Walking two lists side by side', '''
        `zip(a, b)` pairs up items from two lists by position:

        ```python
        names = ["Ava", "Sam"]
        times = [58, 61]
        for name, t in zip(names, times):
            print(name, t)
        ```

        It stops at the end of the **shorter** list.
    '''),
    read('Pairs', [
        line('names = ["Ava", "Sam", "Lee"]', ''),
        line('times = [58, 61, 63]', ''),
        line('for n, t in zip(names, times):', 'Round 1: ("Ava", 58), and so on.'),
        line('    print(f"{n}={t}")', '', ('What is the last line shown?', ['`Lee=63`', '`Sam=61`'], 0, '')),
    ], output='Ava=58\nSam=61\nLee=63'),
    quiz(
        ('What does `enumerate(["a", "b"])` give first?', ['`(0, "a")`', '`(1, "a")`'], 0, 'It starts at 0 unless told otherwise.'),
        ('How many pairs does `zip([1, 2, 3], ["x", "y"])` give?', ['2', '3'], 0, 'It stops at the shorter list.'),
    ),
    typealong('Podium printout', '''
        We'll pair drivers with their times and number them:

        ```
        1. Sam 57
        2. Ava 58
        ```
    ''', ['py.enumerate-zip', 'py.list', 'py.fstring', 'py.for-list', 'py.print', 'py.string'], [
        bwalk('Store `["Sam", "Ava"]` in `names` and `[57, 58]` in `times`', '', '', 'names = ["Sam", "Ava"]\ntimes = [57, 58]', '',
              [probe('lists', '(names, times)', "(['Sam', 'Ava'], [57, 58])", 'Store both lists.')]),
        bwalk('Loop with `place` counting from 1 over the zipped pairs `(name, t)`', 'enumerate around zip gives a position plus a pair.',
              '`for place, (name, t) in enumerate(zip(names, times), 1):`', 'for place, (name, t) in enumerate(zip(names, times), 1):', '',
              [pattern('loop', r'(?m)^for\s+place\s*,\s*\(\s*name\s*,\s*t\s*\)\s+in\s+enumerate\(\s*zip\(\s*names\s*,\s*times\s*\)\s*,\s*1\s*\)\s*:\s*$', 'Write the loop line exactly as in the hint.')]),
        bwalk('Inside, show `place. name t` with an f-string', '', '', '    print(f"{place}. {name} {t}")', '', [out('podium', '1. Sam 57\n2. Ava 58')]),
    ]),
    assignment('Parts and prices', '''
        Store `["oil", "filter"]` in `items` and `[24, 9]` in `prices`. Using `enumerate` (from 1) and `zip`, show `1. oil 24` and `2. filter 9`.
    ''', ['Shows `1. oil 24` then `2. filter 9`', 'Uses enumerate and zip'],
        'items = ["oil", "filter"]\nprices = [24, 9]\nfor n, (item, p) in enumerate(zip(items, prices), 1):\n    print(f"{n}. {item} {p}")',
        ['py.enumerate-zip', 'py.list', 'py.fstring', 'py.for-list', 'py.print', 'py.string'],
        [out('Shows `1. oil 24` then `2. filter 9`', '1. oil 24\n2. filter 9'), pattern('Uses enumerate and zip', r'enumerate\(\s*zip\(', 'Use `enumerate(zip(...), 1)`.')],
        ['Same shape as the walkthrough loop.']),
], [('What does enumerate add?', 'The position of each item.'), ('What does zip do?', 'Pairs items from several lists by position.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Iterators: iter and next', 12, ['py.iter'], [
    teach('What a for loop really does', '''
        Anything you can loop over is **iterable**. Behind every `for`, Python calls `iter()` to get an **iterator**, then `next()` repeatedly:

        ```python
        it = iter(["a", "b"])
        print(next(it))   # a
        print(next(it))   # b
        ```

        An iterator remembers where it is. Each `next` gives the following item.
    '''),
    read('Stepping by hand', [
        line('it = iter([10, 20, 30])', ''),
        line('print(next(it))', ''),
        line('print(next(it))', '', ('What does this second line show?', ['`10`', '`20`'], 1, 'The iterator moved on.')),
    ], output='10\n20'),
    teach('The end: StopIteration', '''
        When an iterator runs out, `next()` raises **StopIteration**. A `for` loop catches that for you, which is how it knows to stop.

        You can give `next` a default to return instead of raising: `next(it, None)`.
    '''),
    read('Running out', [
        line('it = iter(["only"])', ''),
        line('print(next(it))', ''),
        line('print(next(it, "empty"))', 'Nothing left, so the default comes back.', ('What does this show?', ['`only`', '`empty`', 'An error'], 1, '')),
    ], output='only\nempty'),
    quiz(
        ('What does `next()` do?', ['Restarts the loop', 'Gives the following item from an iterator'], 1, ''),
        ('What does `next(it, 0)` give if `it` is used up?', ['An error', '`0`'], 1, ''),
    ),
    typealong('Reading a header', '''
        We'll take the first item off an iterator as a header, then loop over the rest:

        ```
        Header: driver
        Ava
        Sam
        ```
    ''', ['py.iter', 'py.list', 'py.for-list', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Store `iter(["driver", "Ava", "Sam"])` in `rows`', '', '', 'rows = iter(["driver", "Ava", "Sam"])', '',
              [pattern('rows', r'rows\s*=\s*iter\(\s*\[\s*"driver"\s*,\s*"Ava"\s*,\s*"Sam"\s*\]\s*\)', 'Write `rows = iter([...])`.')]),
        bwalk('Show `Header: ` and `next(rows)`', 'Takes the first item.', '', 'print(f"Header: {next(rows)}")', '', [out('header', 'Header: driver')]),
        bwalk('Loop over the remaining `rows` and show each', 'The iterator already moved past the header.', '', 'for r in rows:\n    print(r)', '',
              [out('header then names', 'Header: driver\nAva\nSam')]),
    ]),
    assignment('Skip the first', '''
        Store `iter(["title", "a", "b", "c"])` in `it`. Call `next(it)` once to skip the first item, then loop over `it` and show each remaining item.
    ''', ['Shows `a`, `b`, `c`', 'Uses next()'],
        'it = iter(["title", "a", "b", "c"])\nnext(it)\nfor x in it:\n    print(x)', ['py.iter', 'py.list', 'py.for-list', 'py.print', 'py.string'],
        [out('Shows `a`, `b`, `c`', 'a\nb\nc'), pattern('Uses next()', r'next\(\s*it', 'Skip with `next(it)`.')],
        ['`next(it)` on its own line skips one item.']),
], [('What does a for loop use under the hood?', 'iter() to get an iterator, then next() until StopIteration.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Generators: yield', 15, ['py.yield'], [
    teach('Functions that produce values one at a time', '''
        A function with `yield` instead of `return` is a **generator**. Calling it gives an iterator; each `next` runs until the next `yield`:

        ```python
        def countdown(n):
            while n > 0:
                yield n
                n = n - 1

        for x in countdown(3):
            print(x)
        ```

        The function **pauses** at each `yield` and resumes where it left off.
    '''),
    read('Pausing and resuming', [
        line('def gears():', ''),
        line('    yield 1', 'Pauses here first time.'),
        line('    yield 2', 'Then here.'),
        line('    yield 3', ''),
        line('g = gears()', 'Nothing runs yet.'),
        line('print(next(g))', ''),
        line('print(next(g))', '', ('What does this show?', ['`1`', '`2`'], 1, 'It resumed after the first yield.')),
    ], output='1\n2'),
    teach('Why generators', '''
        A generator makes values **on demand** instead of building a whole list in memory. A list of a billion numbers would fill your RAM; a generator of them uses almost none.

        `list(gen)` collects everything into a list when you do want it all.
    '''),
    read('Collecting', [
        line('def evens(limit):', ''),
        line('    for n in range(0, limit, 2):', '`range(start, stop, step)`: counts up by 2.'),
        line('        yield n', ''),
        line('print(list(evens(7)))', '', ('What does this show?', ['`[0, 2, 4, 6]`', '`[2, 4, 6]`'], 0, '')),
    ], output='[0, 2, 4, 6]'),
    quiz(
        ('What does calling a generator function give?', ['The first value', 'An iterator'], 1, ''),
        ('What happens at `yield`?', ['The function ends', 'It hands out a value and pauses'], 1, ''),
    ),
    typealong('RPM sweep', '''
        We'll write a generator that sweeps RPM upward in steps and print each value:

        ```
        1000
        3000
        5000
        7000
        ```
    ''', ['py.yield', 'py.def', 'py.param', 'py.while', 'py.counter', 'py.compare', 'py.for-list', 'py.print'], [
        bwalk('Define `sweep(start, stop, step)` that yields `rpm` from `start` while it is at most `stop`, adding `step` each time', '',
              'A while loop with `yield rpm` then `rpm = rpm + step`.',
              'def sweep(start, stop, step):\n    rpm = start\n    while rpm <= stop:\n        yield rpm\n        rpm = rpm + step', '',
              [probe('sweep works', 'list(sweep(1, 5, 2))', '[1, 3, 5]', 'Define `sweep` as described.')]),
        bwalk('Loop over `sweep(1000, 7000, 2000)` and show each value', '', '', 'for r in sweep(1000, 7000, 2000):\n    print(r)', '',
              [out('sweep', '1000\n3000\n5000\n7000')]),
    ]),
    assignment('Count by', '''
        Write a generator `count_by(start, stop, step)` that yields `n` from `start` while `n` is at most `stop`, adding `step` each time. Loop over `count_by(5, 20, 5)` and show each value.
    ''', ['Shows 5, 10, 15, 20 on separate lines', 'Uses yield'],
        'def count_by(start, stop, step):\n    n = start\n    while n <= stop:\n        yield n\n        n = n + step\nfor x in count_by(5, 20, 5):\n    print(x)',
        ['py.yield', 'py.def', 'py.param', 'py.while', 'py.counter', 'py.compare', 'py.for-list', 'py.print'],
        [out('Shows 5, 10, 15, 20 on separate lines', '5\n10\n15\n20'), pattern('Uses yield', r'\byield\b', 'Use `yield` in the function.')],
        ['Same shape as `sweep`.']),
], [('return vs yield?', 'return ends the function; yield hands out a value and pauses.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Generator expressions, sum, any, all', 12, ['py.genexpr'], [
    teach('A comprehension in round brackets', '''
        Swap the square brackets of a list comprehension for round ones and you get a **generator expression**: lazy, no list built.

        They're ideal inside functions that consume values:

        ```python
        total = sum(t for t in times if t < 60)
        ```

        `sum`, `max`, `min` all accept them directly.
    '''),
    read('Summing on the fly', [
        line('times = [58, 61, 57, 63]', ''),
        line('print(sum(t for t in times if t < 60))', 'Adds only the sub-60 laps.', ('What does this show?', ['`115`', '`239`'], 0, '58 + 57.')),
        line('print(max(t * 2 for t in times))', '', ('What does this show?', ['`63`', '`126`'], 1, '')),
    ], output='115\n126'),
    teach('any and all', '''
        `any(...)` is True if **at least one** value is True; `all(...)` if **every** value is.

        ```python
        any(t > 62 for t in times)   # was any lap slow?
        all(t < 70 for t in times)   # were all laps under 70?
        ```
    '''),
    read('Checks over a list', [
        line('temps = [85, 92, 88]', ''),
        line('print(any(t > 90 for t in temps))', '', ('What does this show?', ['`True`', '`False`'], 0, '92 > 90.')),
        line('print(all(t > 90 for t in temps))', '', ('What does this show?', ['`True`', '`False`'], 1, '')),
    ], output='True\nFalse'),
    quiz(
        ('What is `sum(x for x in [1, 2, 3])`?', ['`6`', '`[1, 2, 3]`'], 0, ''),
        ('What is `all(x > 0 for x in [1, -1])`?', ['`True`', '`False`'], 1, ''),
    ),
    typealong('Session stats', '''
        We'll compute stats over lap times with generator expressions:

        ```
        175
        True
        ```
    ''', ['py.genexpr', 'py.list', 'py.compare', 'py.print'], [
        bwalk('Store `[58, 61, 57, 60]` in `laps`', '', '', 'laps = [58, 61, 57, 60]', '', [probe('laps', 'laps', '[58, 61, 57, 60]', 'Store the list.')]),
        bwalk('Show the sum of laps **under 61**', '', '`sum(... for ... if ...)`.', 'print(sum(t for t in laps if t < 61))', '', [out('175', '175')]),
        bwalk('Show whether **any** lap was under `58`', '', '`any(...)`.', 'print(any(t < 58 for t in laps))', '', [out('175 True', '175\nTrue')]),
    ]),
    assignment('Temperature check', '''
        Store `[70, 85, 99]` in `temps`. Show the sum of temps over `80`, then whether **all** temps are under `100`.
    ''', ['Shows `184` then `True`', 'Uses generator expressions'],
        'temps = [70, 85, 99]\nprint(sum(t for t in temps if t > 80))\nprint(all(t < 100 for t in temps))', ['py.genexpr', 'py.list', 'py.compare', 'py.print'],
        [out('Shows `184` then `True`', '184\nTrue'), pattern('Uses generator expressions', r'(sum|all)\(\s*\w+\s+for\b', 'Use `sum(... for ...)` and `all(... for ...)`.')],
        ['85 + 99 = 184.']),
], [('any vs all?', 'any: at least one True. all: every one True.')])

# ---------------------------------------------------------------- 5
lesson(5, '*args and **kwargs', 15, ['py.args'], [
    teach('Any number of arguments', '''
        A parameter with `*` collects **any number** of extra positional arguments into a tuple:

        ```python
        def total(*nums):
            return sum(nums)

        total(1, 2, 3)   # 6
        ```

        The name `args` is just a convention; the `*` is what matters.
    '''),
    read('Collecting positionals', [
        line('def show(*items):', '`items` will be a tuple of everything passed.'),
        line('    print(len(items))', ''),
        line('show("a", "b", "c")', '', ('What does this show?', ['`1`', '`3`'], 1, '')),
    ], output='3'),
    teach('Any number of named arguments', '''
        `**` collects extra **keyword** arguments into a dictionary:

        ```python
        def specs(**info):
            for key in info:
                print(key, info[key])

        specs(hp=255, kg=1300)
        ```

        `*args` and `**kwargs` together let a function accept anything, which is exactly what decorators need next.
    '''),
    read('Collecting keywords', [
        line('def tag(**opts):', '`opts` is a dictionary.'),
        line('    return opts["color"]', ''),
        line('print(tag(color="red", size=2))', '', ('What does this show?', ['`red`', "`{'color': 'red'}`"], 0, '')),
    ], output='red'),
    quiz(
        ('In `def f(*args)`, what type is `args`?', ['list', 'tuple', 'dict'], 1, ''),
        ('In `def f(**kw)`, what type is `kw`?', ['tuple', 'dict'], 1, ''),
    ),
    typealong('Flexible logger', '''
        We'll write a logger that accepts any message parts and any named fields:

        ```
        boot ok
        temp=90
        ```
    ''', ['py.args', 'py.def', 'py.split', 'py.for-list', 'py.dict', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Start `def log(*parts, **fields):`', '', '', 'def log(*parts, **fields):', '',
              [pattern('def log', r'(?m)^def\s+log\(\s*\*parts\s*,\s*\*\*fields\s*\)\s*:\s*$', 'Write `def log(*parts, **fields):`.')]),
        bwalk('In the body, show the parts joined with spaces', '`parts` is a tuple of strings.', '`" ".join(parts)`.', '    print(" ".join(parts))', '',
              [probe('joins parts', 'log("a", "b")', 'None', 'Write `    print(" ".join(parts))`.')]),
        bwalk('Then loop over `fields` and show each as `key=value`', '', '', '    for k in fields:\n        print(f"{k}={fields[k]}")', '',
              [pattern('fields loop', r'(?m)^    for\s+k\s+in\s+fields\s*:\s*\n        print\(\s*f"\{k\}=\{fields\[k\]\}"\s*\)', 'Loop `for k in fields:` and print `f"{k}={fields[k]}"`.')]),
        bwalk('Call `log("boot", "ok", temp=90)`', '', '', 'log("boot", "ok", temp=90)', '', [out('logged', 'boot ok\ntemp=90')]),
    ]),
    assignment('Tag printer', '''
        Define `tags(*names, **opts)` that shows the names joined with spaces, then each option as `key=value`. Call `tags("rx7", "jdm", year=1992)`.
    ''', ['Shows `rx7 jdm` then `year=1992`', 'Uses *args and **kwargs'],
        'def tags(*names, **opts):\n    print(" ".join(names))\n    for k in opts:\n        print(f"{k}={opts[k]}")\ntags("rx7", "jdm", year=1992)',
        ['py.args', 'py.def', 'py.split', 'py.for-list', 'py.dict', 'py.fstring', 'py.print', 'py.string'],
        [out('Shows `rx7 jdm` then `year=1992`', 'rx7 jdm\nyear=1992'), pattern('Uses *args and **kwargs', r'def\s+tags\(\s*\*\w+\s*,\s*\*\*\w+\s*\)', 'Use `*names, **opts`.')],
        ['Same shape as `log`.']),
], [('What do * and ** collect?', '*: extra positional args (tuple). **: extra keyword args (dict).')])

# ---------------------------------------------------------------- 6
lesson(6, 'Decorators', 18, ['py.decorator'], [
    teach('Wrapping a function', '''
        A **decorator** is a function that takes a function and returns a new one that does something **extra** around it. It's a closure with a function inside:

        ```python
        def loud(func):
            def wrapper():
                print("before")
                func()
                print("after")
            return wrapper
        ```

        `loud(greet)` gives a new function that prints around `greet`.
    '''),
    read('Wrapping by hand', [
        line('def loud(func):', ''),
        line('    def wrapper():', ''),
        line('        print(">>")', ''),
        line('        func()', 'Calls the original.'),
        line('    return wrapper', ''),
        line('def hi():', ''),
        line('    print("hi")', ''),
        line('hi = loud(hi)', 'Replace `hi` with the wrapped version.'),
        line('hi()', '', ('What does this show?', ['`hi`', '`>>` then `hi`'], 1, '')),
    ], output='>>\nhi'),
    teach('The @ shortcut', '''
        `@loud` above a `def` does the replacing for you:

        ```python
        @loud
        def hi():
            print("hi")
        ```

        is the same as writing `hi = loud(hi)` after it. You've already used decorators: `@property` and `@dataclass`.
    '''),
    read('With @', [
        line('def twice(func):', ''),
        line('    def wrapper():', ''),
        line('        func()', ''),
        line('        func()', ''),
        line('    return wrapper', ''),
        line('@twice', ''),
        line('def beep():', ''),
        line('    print("beep")', ''),
        line('beep()', '', ('What does this show?', ['`beep` once', '`beep` twice'], 1, '')),
    ], output='beep\nbeep'),
    quiz(
        ('What does a decorator take and return?', ['A value and a value', 'A function and a (new) function'], 1, ''),
        ('`@d` above `def f():` is the same as...', ['`f = d(f)`', '`d = f(d)`'], 0, ''),
    ),
    typealong('Timer banner', '''
        We'll write a decorator that prints a start and end line around any no-argument function:

        ```
        [start]
        warming up
        [end]
        ```
    ''', ['py.decorator', 'py.closure', 'py.def', 'py.return', 'py.print', 'py.string'], [
        bwalk('Define `banner(func)` with an inner `wrapper()` that prints `[start]`, calls `func()`, prints `[end]`; return `wrapper`', '', '',
              'def banner(func):\n    def wrapper():\n        print("[start]")\n        func()\n        print("[end]")\n    return wrapper', '',
              [pattern('banner', r'def\s+banner\(\s*func\s*\)\s*:[\s\S]*def\s+wrapper\(\s*\)\s*:[\s\S]*func\(\s*\)[\s\S]*return\s+wrapper', 'Define the decorator as described.')]),
        bwalk('Decorate a function `warm()` that prints `warming up`', '', '`@banner` on the line above `def`.', '@banner\ndef warm():\n    print("warming up")', 'Decorated, but not called yet.',
              [pattern('decorated', r'(?m)^@banner\s*\ndef\s+warm\(\s*\)\s*:\s*\n\s+print\("warming up"\)', 'Put `@banner` above `def warm():`.')]),
        bwalk('Call `warm()`', '', '', 'warm()', '', [out('wrapped', '[start]\nwarming up\n[end]')]),
    ]),
    assignment('Stars', '''
        Write a decorator `stars(func)` whose wrapper prints `***`, calls the function, then prints `***`. Decorate `title()` (which prints `MURAYON`) and call it.
    ''', ['Shows `***`, `MURAYON`, `***`', 'Uses @stars'],
        'def stars(func):\n    def wrapper():\n        print("***")\n        func()\n        print("***")\n    return wrapper\n@stars\ndef title():\n    print("MURAYON")\ntitle()',
        ['py.decorator', 'py.closure', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out('Shows `***`, `MURAYON`, `***`', '***\nMURAYON\n***'), pattern('Uses @stars', r'(?m)^@stars\s*$', 'Put `@stars` above `def title():`.')],
        ['Same shape as `banner`.']),
], [('What is a decorator?', 'A function that wraps another function to add behaviour.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Decorators for any function', 15, ['py.decorator-args'], [
    teach('Passing arguments through', '''
        Our `wrapper()` took no arguments, so it only worked on no-argument functions. Use `*args, **kwargs` to accept anything and pass it on, and **return** the result:

        ```python
        def logged(func):
            def wrapper(*args, **kwargs):
                print("calling " + func.__name__)
                return func(*args, **kwargs)
            return wrapper
        ```

        `func.__name__` is the function's name as text.
    '''),
    read('A logging decorator', [
        line('def logged(func):', ''),
        line('    def wrapper(*args, **kwargs):', 'Accepts anything.'),
        line('        print("calling " + func.__name__)', ''),
        line('        return func(*args, **kwargs)', 'Passes everything on, and returns the result.'),
        line('    return wrapper', ''),
        line('@logged', ''),
        line('def add(a, b):', ''),
        line('    return a + b', ''),
        line('print(add(2, 3))', '', ('What does this show?', ['`5`', '`calling add` then `5`'], 1, '')),
    ], output='calling add\n5'),
    teach('Keep the name with functools.wraps', '''
        After decorating, `add.__name__` would say `"wrapper"`. Fix that with `@functools.wraps(func)` on the wrapper:

        ```python
        import functools

        def logged(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                ...
        ```

        Always use it in real decorators: debuggers and docs rely on the name.
    '''),
    read('wraps keeps the name', [
        line('import functools', ''),
        line('def plain(func):', ''),
        line('    @functools.wraps(func)', ''),
        line('    def wrapper(*args, **kwargs):', ''),
        line('        return func(*args, **kwargs)', ''),
        line('    return wrapper', ''),
        line('@plain', ''),
        line('def speed():', ''),
        line('    return 1', ''),
        line('print(speed.__name__)', '', ('What does this show?', ['`wrapper`', '`speed`'], 1, '')),
    ], output='speed'),
    quiz(
        ('Why `*args, **kwargs` in a wrapper?', ['Speed', 'So it can wrap functions with any arguments'], 1, ''),
        ('What happens if the wrapper forgets `return`?', ['Nothing', 'The decorated function always returns None'], 1, ''),
    ),
    typealong('Call counter', '''
        We'll write a decorator that counts how many times a function runs:

        ```
        8
        3 calls
        ```
    ''', ['py.decorator-args', 'py.decorator', 'py.args', 'py.closure', 'py.def', 'py.return', 'py.attr', 'py.counter', 'py.fstring', 'py.print'], [
        bwalk('Import `functools`', '', '', 'import functools', '', [pattern('import', r'(?m)^import\s+functools\s*$', 'Write `import functools`.')]),
        bwalk('Define `counted(func)`: a wraps-decorated `wrapper(*args, **kwargs)` that adds 1 to `wrapper.calls` and returns `func(*args, **kwargs)`; set `wrapper.calls = 0` and return `wrapper`',
              'Functions are objects, so they can hold attributes like `calls`.', '',
              'def counted(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        wrapper.calls = wrapper.calls + 1\n        return func(*args, **kwargs)\n    wrapper.calls = 0\n    return wrapper', '',
              [probe('counts', '(lambda f: (f(), f(), f.calls)[2])(counted(lambda: 1))', '2', 'Define `counted` as described.')]),
        bwalk('Decorate `double(n)` returning `n * 2`', '', '', '@counted\ndef double(n):\n    return n * 2', '', [probe('double', 'double(3)', '6', 'Decorate `double`.')]),
        bwalk('Call `double(1)`, `double(2)`, show `double(4)`, then show `f"{double.calls} calls"`', '', '',
              'double(1)\ndouble(2)\nprint(double(4))\nprint(f"{double.calls} calls")', '', [out('8 then 3 calls', '8\n3 calls')]),
    ]),
    assignment('Shout decorator', '''
        Import `functools`. Write a decorator `shout(func)` whose wraps-decorated `wrapper(*args, **kwargs)` returns the function's result with `.upper()`.

        Decorate `greet(name)` returning `"hi " + name`, then show `greet("ava")` and `greet.__name__`.
    ''', ['Shows `HI AVA` then `greet`', 'Uses functools.wraps'],
        'import functools\ndef shout(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs).upper()\n    return wrapper\n@shout\ndef greet(name):\n    return "hi " + name\nprint(greet("ava"))\nprint(greet.__name__)',
        ['py.decorator-args', 'py.decorator', 'py.args', 'py.closure', 'py.def', 'py.return', 'py.print'],
        [out('Shows `HI AVA` then `greet`', 'HI AVA\ngreet'), pattern('Uses functools.wraps', r'@functools\.wraps\(\s*func\s*\)', 'Add `@functools.wraps(func)` above the wrapper.')],
        ['`.upper()` gives a capitalised copy of a string.']),
], [('How does a wrapper accept any arguments?', '`def wrapper(*args, **kwargs)` and `func(*args, **kwargs)`.')])

# ---------------------------------------------------------------- 8
lesson(8, 'Context managers', 15, ['py.context'], [
    teach('What with really does', '''
        `with` works with any object that has two methods:

        - `__enter__(self)`: runs at the start; what it returns goes after `as`.
        - `__exit__(self, exc_type, exc, tb)`: runs at the end, **even if an error happened**.

        Files use this to close themselves. You can write your own for anything that needs setup and guaranteed clean-up.
    '''),
    read('A simple context manager', [
        line('class Session:', ''),
        line('    def __enter__(self):', ''),
        line('        print("open")', ''),
        line('        return self', ''),
        line('    def __exit__(self, exc_type, exc, tb):', 'Three parameters describe any error (all None if none).'),
        line('        print("close")', ''),
        line('with Session():', ''),
        line('    print("working")', '', ('What does the program show?', ['`open`, `working`, `close`', '`working` only'], 0, '')),
    ], output='open\nworking\nclose'),
    teach('Clean-up even on errors', '''
        If the block raises, `__exit__` still runs, and then the error carries on (unless `__exit__` returns True).

        That guarantee is why `with` is the safe way to handle files, locks and connections.
    '''),
    read('Exit runs on error', [
        line('class Guard:', ''),
        line('    def __enter__(self):', ''),
        line('        return self', ''),
        line('    def __exit__(self, exc_type, exc, tb):', ''),
        line('        print("cleaned up")', ''),
        line('try:', ''),
        line('    with Guard():', ''),
        line('        int("x")', 'Raises.'),
        line('except ValueError:', ''),
        line('    print("caught")', '', ('What does the program show?', ['`caught` only', '`cleaned up` then `caught`'], 1, '')),
    ], output='cleaned up\ncaught'),
    quiz(
        ('Which method runs at the end of a `with` block?', ['`__enter__`', '`__exit__`'], 1, ''),
        ('Does `__exit__` run if the block raises an error?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Pit lane timer', '''
        We'll write a context manager that announces entering and leaving the pit lane:

        ```
        pit in
        changing tires
        pit out
        ```
    ''', ['py.context', 'py.class', 'py.method', 'py.return', 'py.print', 'py.string'], [
        bwalk('Define `class Pit:` with `__enter__` printing `pit in` and returning `self`', '', '',
              'class Pit:\n    def __enter__(self):\n        print("pit in")\n        return self', '', [pattern('enter', r'def\s+__enter__\(\s*self\s*\)\s*:\s*\n\s+print\("pit in"\)\s*\n\s+return\s+self', 'Define `__enter__` as described.')]),
        bwalk('Add `__exit__(self, exc_type, exc, tb)` printing `pit out`', '', '', '    def __exit__(self, exc_type, exc, tb):\n        print("pit out")', '',
              [pattern('exit', r'def\s+__exit__\(\s*self\s*,\s*exc_type\s*,\s*exc\s*,\s*tb\s*\)\s*:\s*\n\s+print\("pit out"\)', 'Define `__exit__` as described.')]),
        bwalk('Use `with Pit():` around `print("changing tires")`', '', '', 'with Pit():\n    print("changing tires")', '', [out('pit stop', 'pit in\nchanging tires\npit out')]),
    ]),
    assignment('Section markers', '''
        Write a class `Section` whose `__enter__` prints `begin` (and returns `self`) and whose `__exit__` prints `end`. Use it with `with` around `print("body")`.
    ''', ['Shows `begin`, `body`, `end`', 'Defines __enter__ and __exit__'],
        'class Section:\n    def __enter__(self):\n        print("begin")\n        return self\n    def __exit__(self, exc_type, exc, tb):\n        print("end")\nwith Section():\n    print("body")',
        ['py.context', 'py.class', 'py.method', 'py.return', 'py.print', 'py.string'],
        [out('Shows `begin`, `body`, `end`', 'begin\nbody\nend'), pattern('Defines __enter__ and __exit__', r'__enter__[\s\S]*__exit__', 'Define both methods.')],
        ['`__exit__` takes `self, exc_type, exc, tb`.']),
], [('What two methods make a context manager?', '`__enter__` and `__exit__`.')])

# ---------------------------------------------------------------- 9
lesson(9, '@contextmanager', 12, ['py.contextlib'], [
    teach('A context manager from a generator', '''
        Writing a class is a lot for a simple setup/clean-up pair. `@contextmanager` turns a generator into one:

        ```python
        from contextlib import contextmanager

        @contextmanager
        def section():
            print("begin")
            yield
            print("end")
        ```

        Code before `yield` is the enter part; code after it is the exit part.
    '''),
    read('Same result, less code', [
        line('from contextlib import contextmanager', ''),
        line('@contextmanager', ''),
        line('def tag():', ''),
        line('    print("<b>")', 'Enter part.'),
        line('    yield', 'The `with` block runs here.'),
        line('    print("</b>")', 'Exit part.'),
        line('with tag():', ''),
        line('    print("bold")', '', ('What does the program show?', ['`<b>`, `bold`, `</b>`', '`bold`'], 0, '')),
    ], output='<b>\nbold\n</b>'),
    teach('Guaranteed clean-up with finally', '''
        To make the exit part run even when the block raises, wrap the `yield` in `try` / `finally`:

        ```python
        @contextmanager
        def section():
            print("begin")
            try:
                yield
            finally:
                print("end")
        ```

        A value after `yield` is what `as` receives: `yield conn` → `with connect() as conn:`.
    '''),
    read('yield a value', [
        line('from contextlib import contextmanager', ''),
        line('@contextmanager', ''),
        line('def opened(name):', ''),
        line('    print("open " + name)', ''),
        line('    try:', ''),
        line('        yield name.upper()', 'This value goes to `as`.'),
        line('    finally:', ''),
        line('        print("close")', ''),
        line('with opened("db") as h:', ''),
        line('    print(h)', '', ('What is shown in the middle?', ['`db`', '`DB`'], 1, '')),
    ], output='open db\nDB\nclose'),
    quiz(
        ('In a @contextmanager generator, what runs before `yield`?', ['The exit part', 'The enter part'], 1, ''),
        ('Why wrap `yield` in try/finally?', ['Speed', 'So the exit part runs even if the block raises'], 1, ''),
    ),
    typealong('Engine session', '''
        We'll make a context manager with `@contextmanager` that starts and stops an engine, even on errors:

        ```
        engine on
        RX-7
        engine off
        ```
    ''', ['py.contextlib', 'py.context', 'py.yield', 'py.finally', 'py.def', 'py.print', 'py.string'], [
        bwalk('Import `contextmanager` from `contextlib`', '', '', 'from contextlib import contextmanager', '',
              [pattern('import', r'(?m)^from\s+contextlib\s+import\s+contextmanager\s*$', 'Write the import.')]),
        bwalk('Define `engine(name)` decorated with `@contextmanager`: print `engine on`, then in try/finally yield `name` and finally print `engine off`', '', '',
              '@contextmanager\ndef engine(name):\n    print("engine on")\n    try:\n        yield name\n    finally:\n        print("engine off")', '',
              [pattern('engine', r'@contextmanager\s*\ndef\s+engine\(\s*name\s*\)\s*:[\s\S]*try\s*:\s*\n\s+yield\s+name[\s\S]*finally\s*:\s*\n\s+print\("engine off"\)', 'Define `engine` as described.')]),
        bwalk('Use `with engine("RX-7") as car:` and print `car`', '', '', 'with engine("RX-7") as car:\n    print(car)', '', [out('session', 'engine on\nRX-7\nengine off')]),
    ]),
    assignment('Tag maker', '''
        Import `contextmanager`. Write `@contextmanager def tag(name)` that prints `<name>`, yields inside try/finally, and finally prints `</name>` (use f-strings).

        Use it: `with tag("h1"):` around `print("Title")`.
    ''', ['Shows `<h1>`, `Title`, `</h1>`', 'Uses @contextmanager'],
        'from contextlib import contextmanager\n@contextmanager\ndef tag(name):\n    print(f"<{name}>")\n    try:\n        yield\n    finally:\n        print(f"</{name}>")\nwith tag("h1"):\n    print("Title")',
        ['py.contextlib', 'py.context', 'py.yield', 'py.finally', 'py.def', 'py.print', 'py.string'],
        [out('Shows `<h1>`, `Title`, `</h1>`', '<h1>\nTitle\n</h1>'), pattern('Uses @contextmanager', r'@contextmanager', 'Decorate `tag` with `@contextmanager`.')],
        ['Enter part before `yield`, exit part in `finally`.']),
], [('What does @contextmanager do?', 'Turns a generator into a context manager: before yield = enter, after = exit.')])
