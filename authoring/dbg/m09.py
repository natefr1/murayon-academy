# Debugging Module 9: debuggers and tools.
MOD[0] = 'dbg-m09'

CONCEPTS.update({
    'dbg.pdb': 'breakpoints and stepping with pdb',
    'dbg.logging': 'logging instead of print',
    'dbg.inspect': 'inspecting objects at runtime',
})

lesson(1, 'Breakpoints', 15, ['dbg.pdb'], [
    teach('Pause and look around', '''
        A **debugger** pauses your program at a **breakpoint** so you can inspect variables and step line by line. In Python, put `breakpoint()` where you want to stop (or click the gutter in VS Code).

        | pdb command | does |
        |---|---|
        | `n` | next line |
        | `s` | step into a call |
        | `p x` | print x |
        | `c` | continue |
        | `w` | where (call stack) |
        | `q` | quit |
    '''),
    sread('What a breakpoint sees', [
        line('import sys', ''),
        line('def show(*args, **kwargs):', 'We replace the debugger with a function that reports what it would show.'),
        line('    frame = sys._getframe(1)', 'The paused function\'s frame.'),
        line('    print("paused in", frame.f_code.co_name, "with xs =", frame.f_locals["xs"])', ''),
        line('sys.breakpointhook = show', '`breakpoint()` calls this hook (normally pdb).'),
        line('def total(xs):', ''),
        line('    breakpoint()', ''),
        line('    return sum(xs)', ''),
        line('print(total([3, 4]))', '', ('What was xs at the breakpoint?', ['`[3, 4]`', '`7`'], 0, '')),
    ], output='paused in total with xs = [3, 4]\n7'),
    teach('Conditional breakpoints', '''
        In a loop of 10,000 items you only care about one. Break when a condition holds: in pdb `break file.py:12, x < 0`; in code `if x < 0: breakpoint()`.
    '''),
    sread('Breaking on a condition', [
        line('hits = []', ''),
        line('for i, lap in enumerate([61, 60, -1, 62]):', ''),
        line('    if lap < 0:', 'Where `breakpoint()` would go.'),
        line('        hits.append(i)', ''),
        line('print("would stop at index", hits)', '', ('Where?', ['`[2]`', '`[0, 1, 2, 3]`'], 0, '')),
    ], output='would stop at index [2]'),
    quiz(
        ('Which pdb command prints a variable?', ['`p x`', '`n x`'], 0, ''),
        ('What does `s` do?', ['Steps into a function call', 'Saves the file'], 0, ''),
    ),
    typealong('Watch a loop', '''
        ```
        i=0 x=61 total=61
        i=1 x=60 total=121
        i=2 x=-1 total=120 <- suspicious
        ```
    ''', ['dbg.pdb'], [
        walk('Loop with a manual "watch" on each step', 'This is what stepping shows you.', '', 'laps = [61, 60, -1]\ntotal = 0\nfor i, x in enumerate(laps):\n    total += x\n    note = " <- suspicious" if x < 0 else ""\n    print(f"i={i} x={x} total={total}{note}")', '', [out('watch', 'i=0 x=61 total=61\ni=1 x=60 total=121\ni=2 x=-1 total=120 <- suspicious')]),
    ]),
    assignment('Find the index', '''
        Print the index of the first negative value in `[5, 3, -2, 8]` using enumerate: `2`.
    ''', ['Prints `2`'],
        'for i, x in enumerate([5, 3, -2, 8]):\n    if x < 0:\n        print(i)\n        break', ['dbg.pdb'],
        [out('Prints `2`', '2')], ['break after printing.']),
], [('How do you set a breakpoint in Python code?', 'Call breakpoint() (or set one in your editor).')])

lesson(2, 'Logging', 15, ['dbg.logging'], [
    teach('print grows up', '''
        `logging` is print with levels, timestamps and destinations:

        ```python
        import logging
        logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
        log = logging.getLogger("app")
        log.debug("details")     # hidden at INFO level
        log.info("started")
        log.warning("low fuel")
        log.error("sensor failed")
        ```

        Leave logs in production code; turn the level up or down without editing code.
    '''),
    sread('Levels filter messages', [
        line('import logging, sys', ''),
        line('logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s")', ''),
        line('log = logging.getLogger("garage")', ''),
        line('log.debug("raw sensor bytes")', 'Below INFO: hidden.'),
        line('log.info("engine started")', ''),
        line('log.warning("coolant %d C", 104)', 'Arguments are formatted lazily.', ('How many lines print?', ['2', '3'], 0, '')),
    ], output='INFO engine started\nWARNING coolant 104 C'),
    teach('Logging exceptions', '''
        `log.exception("msg")` inside an `except` block logs the message **and** the traceback.
    '''),
    sread('Context in logs', [
        line('import logging, sys', ''),
        line('logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(name)s: %(message)s")', ''),
        line('logging.getLogger("orders").info("order %s for %s", "A17", "Ava")', '', ('What prints?', ['`orders: order A17 for Ava`', '`order A17 for Ava`'], 0, '')),
    ], output='orders: order A17 for Ava'),
    quiz(
        ('Which level is hidden when the level is INFO?', ['DEBUG', 'WARNING'], 0, ''),
        ('What does log.exception add?', ['The traceback', 'A timestamp only'], 0, ''),
    ),
    typealong('Logged import', '''
        ```
        INFO importing 3 rows
        WARNING row 2 skipped: 'x'
        INFO imported 2 rows
        ```
    ''', ['dbg.logging'], [
        walk('Configure logging to stdout with level and message', '', '', 'import logging, sys\nlogging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s")\nlog = logging.getLogger("import")', '', [pattern('config', r'logging\.basicConfig', 'Configure logging.')]),
        walk('Import rows, logging progress and skips', '', '', 'rows = ["61", "x", "59"]\nlog.info("importing %d rows", len(rows))\ngood = []\nfor i, r in enumerate(rows, start=1):\n    try:\n        good.append(int(r))\n    except ValueError:\n        log.warning("row %d skipped: %r", i, r)\nlog.info("imported %d rows", len(good))', '', [out('import', "INFO importing 3 rows\nWARNING row 2 skipped: 'x'\nINFO imported 2 rows")]),
    ]),
    assignment('Error log', '''
        Configure logging to stdout with format `%(levelname)s: %(message)s` and log an error `disk full`.
    ''', ['Prints `ERROR: disk full`'],
        'import logging, sys\nlogging.basicConfig(stream=sys.stdout, format="%(levelname)s: %(message)s")\nlogging.getLogger("app").error("disk full")', ['dbg.logging'],
        [out('Prints `ERROR: disk full`', 'ERROR: disk full')], ['error is above the default WARNING level.']),
], [('Why prefer logging over print?', 'Levels, formatting and destinations you can change without editing code.')])

lesson(3, 'Inspecting at runtime', 12, ['dbg.inspect'], [
    teach('Ask the object', '''
        When you don't know what something is:

        - `type(x)` and `repr(x)`: what is it, exactly?
        - `dir(x)`: what attributes and methods does it have?
        - `vars(obj)`: an object's fields as a dict
        - `help(x)`: its documentation

        `repr` shows hidden characters, quotes and types that `print` hides.
    '''),
    sread('repr reveals', [
        line('value = "61 "', 'A trailing space from a file.'),
        line('print(value, "|", repr(value))', '', ('Which shows the space?', ['repr', 'print'], 0, '')),
        line('print(repr(61), repr("61"))', 'Number vs text.'),
    ], output="61  | '61 '\n61 '61'"),
    teach('vars and dir', '''
        `vars(car)` shows every field and its value at once, perfect for "why is this object in a weird state?".
    '''),
    sread('Object fields', [
        line('class Car:', ''),
        line('    def __init__(self): self.name, self.hp, self.tuned = "RX-7", 255, False', ''),
        line('print(vars(Car()))', '', ('How many fields?', ['3', '1'], 0, '')),
        line('print("tune" in dir(Car()))', 'No tune method.'),
    ], output="{'name': 'RX-7', 'hp': 255, 'tuned': False}\nFalse"),
    quiz(
        ('Which shows quotes and hidden whitespace?', ['repr', 'print'], 0, ''),
        ('What does vars(obj) return?', ['The object\'s fields as a dict', 'Its methods'], 0, ''),
    ),
    typealong('Mystery values', '''
        ```
        '255' -> str
        255 -> int
        None -> NoneType
        ```
    ''', ['dbg.inspect'], [
        walk('A list of values that all print similarly', '', '', 'values = ["255", 255, None]', '', [pattern('values', r'values\s*=\s*\[', 'Create the list.')]),
        walk('Show repr and type for each', '', '', 'for v in values:\n    print(repr(v), "->", type(v).__name__)', '', [out('types', "'255' -> str\n255 -> int\nNone -> NoneType")]),
    ]),
    assignment('Fields', '''
        Create a class `Part` whose `__init__` sets `name="seal"` and `qty=4`, and print `vars(Part())`.
    ''', ["Prints `{'name': 'seal', 'qty': 4}`"],
        'class Part:\n    def __init__(self):\n        self.name = "seal"\n        self.qty = 4\n\nprint(vars(Part()))', ['dbg.inspect'],
        [out("Prints `{'name': 'seal', 'qty': 4}`", "{'name': 'seal', 'qty': 4}")], ['vars returns __dict__.']),
], [('Why use repr when debugging?', 'It shows exact values: quotes, types and hidden characters.')])
