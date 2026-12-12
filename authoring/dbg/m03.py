# Debugging Module 3: runtime errors.
MOD[0] = 'dbg-m03'

CONCEPTS.update({
    'dbg.tracebacks': 'reading tracebacks',
    'dbg.typeerrors': 'TypeError, KeyError, IndexError, AttributeError',
    'dbg.none': 'None bugs and defensive checks',
})

lesson(1, 'Reading tracebacks', 15, ['dbg.tracebacks'], [
    teach('Bottom up', '''
        A traceback lists the chain of calls that led to the crash, **oldest first**. Read it bottom-up:

        1. the last line: error type and message
        2. the line just above: where it happened
        3. keep going up to find **your** code that passed the bad value

        `traceback.format_exc()` gives the text inside an `except` block.
    '''),
    sread('A traceback from nested calls', [
        line('import traceback', ''),
        line('def ratio(a, b): return a / b', ''),
        line('def report(laps): return ratio(sum(laps), len(laps))', ''),
        line('try:', ''),
        line('    report([])', ''),
        line('except ZeroDivisionError:', ''),
        line('    lines = traceback.format_exc().strip().splitlines()', ''),
        line('    print(lines[-1])', '', ('Which error?', ['ZeroDivisionError: division by zero', 'IndexError'], 0, '')),
        line('    print(sum("in report" in l or "in ratio" in l for l in lines), "of our functions in the chain")', ''),
    ], output='ZeroDivisionError: division by zero\n2 of our functions in the chain'),
    teach('Where to fix', '''
        The crash is in `ratio`, but the **cause** is `report` passing an empty list. Fix where the bad value is created or should have been checked, not always where it exploded.
    '''),
    sread('Fix at the source', [
        line('def report(laps):', ''),
        line('    if not laps: return "no laps"', 'Guard where the meaning is known.'),
        line('    return sum(laps) / len(laps)', ''),
        line('print(report([]), report([60, 62]))', '', ('What prints?', ['`no laps 61.0`', 'A crash'], 0, '')),
    ], output='no laps 61.0'),
    quiz(
        ('Which line of a traceback do you read first?', ['The last', 'The first'], 0, ''),
        ('Where should a fix usually go?', ['Where the bad value came from', 'Wherever it crashed'], 0, ''),
    ),
    typealong('Who called whom', '''
        ```
        error: division by zero
        call chain: main -> report -> ratio
        ```
    ''', ['dbg.tracebacks'], [
        walk('Three nested functions that crash on empty input', '', '', 'import traceback\n\ndef ratio(a, b):\n    return a / b\n\ndef report(laps):\n    return ratio(sum(laps), len(laps))\n\ndef main():\n    return report([])', '', [pattern('fns', r'def\s+main\(\):', 'Define the three functions.')]),
        walk('Catch the error and print the chain from the traceback', '`extract_tb` gives one frame per call.', '', 'try:\n    main()\nexcept ZeroDivisionError as e:\n    print("error:", e)\n    names = [f.name for f in traceback.extract_tb(e.__traceback__)][1:]\n    print("call chain:", " -> ".join(names))', 'Index 0 is the module level, so we skip it.', [out('chain', 'error: division by zero\ncall chain: main -> report -> ratio')]),
    ]),
    assignment('Error type', '''
        Call `int("12a")` in try/except and print `ValueError: invalid literal for int() with base 10: '12a'` using `type(e).__name__` and `e`.
    ''', ['Prints the ValueError line'],
        'try:\n    int("12a")\nexcept ValueError as e:\n    print(f"{type(e).__name__}: {e}")', ['dbg.tracebacks'],
        [out('Prints the ValueError line', "ValueError: invalid literal for int() with base 10: '12a'")], ['f-string with both parts.']),
], [('How do you read a traceback?', 'Bottom up: error, location, then up the call chain to the cause.')])

lesson(2, 'The usual suspects', 15, ['dbg.typeerrors'], [
    teach('Common runtime errors', '''
        | error | usually means |
        |---|---|
        | `TypeError` | wrong kind of value (`"3" + 4`) |
        | `KeyError` | dict key missing |
        | `IndexError` | list position past the end |
        | `AttributeError` | object has no such method/field (often None) |
        | `ValueError` | right type, bad value (`int("x")`) |

        The message names the culprit; read it carefully.
    '''),
    sread('Collecting errors', [
        line('tests = [lambda: "3" + 4, lambda: {"a": 1}["b"], lambda: [1, 2][5], lambda: None.upper()]', '`lambda` makes a tiny function.'),
        line('for t in tests:', ''),
        line('    try: t()', ''),
        line('    except Exception as e: print(type(e).__name__)', '', ('Which comes third?', ['IndexError', 'KeyError'], 0, '')),
    ], output='TypeError\nKeyError\nIndexError\nAttributeError'),
    teach('Safer access', '''
        `d.get(key, default)` avoids KeyError. Check `len` before indexing, or use slices (which never raise). Convert types explicitly: `str(n)`, `int(s)`.
    '''),
    sread('get and slices', [
        line('stock = {"turbo": 2}', ''),
        line('print(stock.get("clutch", 0), [1, 2][5:], str(3) + "4")', '', ('What prints?', ["`0 [] 34`", 'A KeyError'], 0, '')),
    ], output='0 [] 34'),
    quiz(
        ('`{"a": 1}["b"]` raises?', ['KeyError', 'IndexError'], 0, ''),
        ('How do you read a dict key that may be missing?', ['`d.get(k, default)`', '`d[k]`'], 0, ''),
    ),
    typealong('Robust lookup', '''
        ```
        turbo: 2 in stock
        clutch: 0 in stock
        ```
    ''', ['dbg.typeerrors'], [
        walk('A stock dict and a lookup using get', '', '', 'stock = {"turbo": 2, "brakes": 5}\n\ndef in_stock(part):\n    return stock.get(part, 0)', '', [pattern('get', r'stock\.get\(part,\s*0\)', 'Use get with a default.')]),
        walk('Look up a present and a missing part', '', '', 'for part in ["turbo", "clutch"]:\n    print(f"{part}: {in_stock(part)} in stock")', '', [out('lookup', 'turbo: 2 in stock\nclutch: 0 in stock')]),
    ]),
    assignment('Fix the TypeError', '''
        `"Lap " + 3` crashes. Print `Lap 3` by converting the number with `str`.
    ''', ['Prints `Lap 3`'],
        'lap = 3\nprint("Lap " + str(lap))', ['dbg.typeerrors'],
        [out('Prints `Lap 3`', 'Lap 3')], ['str(3).']),
], [('What does AttributeError on None usually mean?', 'A function returned None where you expected an object.')])

lesson(3, 'None bugs', 12, ['dbg.none'], [
    teach('The billion-dollar mistake', '''
        Functions that "find" something often return `None` when they fail. Use the result without checking and you get `AttributeError: 'NoneType' object has no attribute ...` far from the real cause.

        Two fixes: check right after the call (`if result is None:`), or make the function raise a clear error instead of returning None.
    '''),
    sread('A sneaky None', [
        line('def find(cars, name):', ''),
        line('    for c in cars:', ''),
        line('        if c["name"] == name: return c', ''),
        line('cars = [{"name": "RX-7", "hp": 255}]', ''),
        line('print(find(cars, "S13"))', 'No return statement ran, so None.', ('What prints?', ['`None`', 'An error'], 0, '')),
    ], output='None'),
    teach('Fail loudly', '''
        `raise LookupError(f"no car named {name}")` stops right where the problem is, with a message that explains it.
    '''),
    sread('Raise instead', [
        line('def find(cars, name):', ''),
        line('    for c in cars:', ''),
        line('        if c["name"] == name: return c', ''),
        line('    raise LookupError(f"no car named {name!r}")', ''),
        line('try: find([], "S13")', ''),
        line('except LookupError as e: print(e)', '', ('What prints?', ["`no car named 'S13'`", '`None`'], 0, '')),
    ], output="no car named 'S13'"),
    quiz(
        ('What does a Python function return with no return statement?', ['None', '0'], 0, ''),
        ('Best place to handle a None result?', ['Right after the call', 'Much later when it crashes'], 0, ''),
    ),
    typealong('Checked find', '''
        ```
        RX-7: 255 hp
        S13: not found
        ```
    ''', ['dbg.none'], [
        walk('A find function that may return None', '', '', 'cars = [{"name": "RX-7", "hp": 255}]\n\ndef find(name):\n    for c in cars:\n        if c["name"] == name:\n            return c\n    return None', 'Returning None explicitly documents the case.', [pattern('find', r'return\s+None', 'Return None explicitly.')]),
        walk('Check the result before using it', '', '', 'for name in ["RX-7", "S13"]:\n    car = find(name)\n    if car is None:\n        print(f"{name}: not found")\n    else:\n        print(f"{name}: {car[\'hp\']} hp")', '', [out('find', 'RX-7: 255 hp\nS13: not found')]),
    ]),
    assignment('First even', '''
        Write `first_even(nums)` returning the first even number or None. Print `first_even([1, 3, 4])` and `first_even([1, 3])`: `4` then `None`.
    ''', ['Prints `4` then `None`'],
        'def first_even(nums):\n    for n in nums:\n        if n % 2 == 0:\n            return n\n    return None\n\nprint(first_even([1, 3, 4]))\nprint(first_even([1, 3]))', ['dbg.none'],
        [out('Prints `4` then `None`', '4\nNone')], ['Return None after the loop.']),
], [('Why are None bugs hard to find?', 'They crash far from where the None was produced.')])
