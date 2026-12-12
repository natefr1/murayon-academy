# Foundations Module 12: engineering mindset.
MOD[0] = 'fnd-m12'

CONCEPTS.update({
    'fnd.readable': 'readable code and naming',
    'fnd.edgecases': 'edge cases and validation',
    'fnd.capstone': 'a small complete program',
})

lesson(1, 'Code for humans', 12, ['fnd.readable'], [
    teach('Read far more than written', '''
        Code is read many more times than it's written, often by future you. Habits that help:

        - names that say what things are (`lap_times`, not `lt`)
        - small functions that do one thing
        - constants for magic numbers (`REDLINE = 7500`)
        - comments for **why**, not what
        - consistent formatting (tools like `black` do it for you)
    '''),
    sread('Before and after', [
        line('REDLINE = 7500', 'A named constant instead of a bare 7500.'),
        line('def should_shift(rpm):', ''),
        line('    return rpm >= REDLINE', ''),
        line('print(should_shift(7600), should_shift(5000))', '', ('What prints?', ['`True False`', '`False True`'], 0, '')),
    ], output='True False'),
    teach('Comments that explain why', '''
        `x += 1  # add one` is noise. `retries += 1  # the API drops ~1% of requests` tells the reader something they couldn't see.
    '''),
    sread('A docstring', [
        line('def kmh(mph):', ''),
        line('    """Convert miles per hour to km/h."""', 'A docstring documents what the function does.'),
        line('    return mph * 1.609', ''),
        line('print(kmh.__doc__)', '', ('What prints?', ['The docstring', 'None'], 0, '')),
    ], output='Convert miles per hour to km/h.'),
    quiz(
        ('What should comments explain?', ['Why', 'What each line does'], 0, ''),
        ('Why name a constant like REDLINE?', ['The number\'s meaning is clear and easy to change', 'Python requires it'], 0, ''),
    ),
    typealong('Clean up', '''
        ```
        fuel for 3 laps: 7.5 L
        ```
    ''', ['fnd.readable', 'fnd.functions'], [
        walk('Name the constant', '', '', 'LITRES_PER_LAP = 2.5', '', [pattern('const', r'LITRES_PER_LAP\s*=\s*2\.5', 'Name the constant.')]),
        walk('Write a clearly named function with a docstring and use it', '', '', 'def fuel_needed(laps):\n    """Litres of fuel for the given number of laps."""\n    return laps * LITRES_PER_LAP\n\nprint("fuel for 3 laps:", fuel_needed(3), "L")', '', [out('fuel', 'fuel for 3 laps: 7.5 L')]),
    ]),
    assignment('Name it', '''
        Replace the magic number: create `TAX_RATE = 0.0825` and `with_tax(price)`, then print `with_tax(200)`: `216.5`.
    ''', ['Prints `216.5`'],
        'TAX_RATE = 0.0825\n\ndef with_tax(price):\n    return price * (1 + TAX_RATE)\n\nprint(with_tax(200))', ['fnd.readable'],
        [out('Prints `216.5`', '216.5')], ['price * (1 + TAX_RATE).']),
], [('Who is code written for?', 'People first; the computer just runs it.')])

lesson(2, 'Expect the unexpected', 15, ['fnd.edgecases'], [
    teach('What could go wrong?', '''
        Before calling code finished, ask about **edge cases**:

        - empty input, a single item, huge input
        - zero, negative numbers
        - text where a number was expected
        - missing files, no network

        **Validate** input at the edges of your program and give clear messages.
    '''),
    sread('Handling empty input', [
        line('def average(xs):', ''),
        line('    if not xs:', 'An empty list is "false".'),
        line('        return None', ''),
        line('    return sum(xs) / len(xs)', ''),
        line('print(average([]), average([4, 6]))', '', ('What prints?', ['`None 5.0`', 'A ZeroDivisionError'], 0, '')),
    ], output='None 5.0'),
    teach('Validating text input', '''
        `str.isdigit()` checks for digits only. Wrap conversions in try/except to turn crashes into friendly messages.
    '''),
    sread('Friendly errors', [
        line('def parse_laps(text):', ''),
        line('    try:', ''),
        line('        n = int(text)', ''),
        line('    except ValueError:', ''),
        line('        return "please enter a whole number"', ''),
        line('    return n if n > 0 else "laps must be positive"', ''),
        line('print(parse_laps("5"), "|", parse_laps("five"), "|", parse_laps("-2"))', '', ('What prints for "five"?', ['`please enter a whole number`', '`5`'], 0, '')),
    ], output='5 | please enter a whole number | laps must be positive'),
    quiz(
        ('Which is an edge case?', ['An empty list', 'A list of normal values'], 0, ''),
        ('Where should you validate input?', ['Where it enters the program', 'Nowhere'], 0, ''),
    ),
    typealong('Safe divide', '''
        ```
        10 / 4 = 2.5
        10 / 0 = undefined
        ```
    ''', ['fnd.edgecases', 'fnd.conditions'], [
        walk('Write `safe_div(a, b)` returning None when b is 0', '', '', 'def safe_div(a, b):\n    if b == 0:\n        return None\n    return a / b', '', [pattern('def', r'def\s+safe_div', 'Define safe_div.')]),
        walk('Print results, showing "undefined" for None', '', '', 'for b in [4, 0]:\n    r = safe_div(10, b)\n    print("10 /", b, "=", r if r is not None else "undefined")', '', [out('div', '10 / 4 = 2.5\n10 / 0 = undefined')]),
    ]),
    assignment('Clamp', '''
        Write `clamp(v, lo, hi)` and print `clamp(-5, 0, 100)`, `clamp(50, 0, 100)`, `clamp(500, 0, 100)` on one line: `0 50 100`.
    ''', ['Prints `0 50 100`'],
        'def clamp(v, lo, hi):\n    if v < lo:\n        return lo\n    if v > hi:\n        return hi\n    return v\n\nprint(clamp(-5, 0, 100), clamp(50, 0, 100), clamp(500, 0, 100))', ['fnd.edgecases'],
        [out('Prints `0 50 100`', '0 50 100')], ['Check both ends.']),
], [('Name three common edge cases.', 'Empty input, zero/negative numbers, wrong type of input.')])

lesson(3, 'Capstone: lap tracker', 20, ['fnd.capstone'], [
    teach('Putting it together', '''
        The capstone uses everything from this course: data in lists and dicts, functions, a class, files, validation and tests. You'll build a lap tracker that reads lap times from a file, skips bad lines, and prints a summary.
    '''),
    sread('The data file', [
        line('from pathlib import Path', ''),
        line('Path("laps.txt").write_text("61.8\\n60.9\\nbad\\n61.4\\n")', 'One line is broken on purpose.'),
        line('print(len(Path("laps.txt").read_text().splitlines()), "lines")', '', ('How many lines?', ['4', '3'], 0, '')),
    ], output='4 lines'),
    teach('Plan', '''
        1. `parse(lines)` → list of floats, counting bad lines
        2. `Session` class holding laps with `best()` and `average()`
        3. tests for the pieces
        4. a `main()` that reads the file and prints the report
    '''),
    sread('Parsing with a counter', [
        line('good, bad = [], 0', ''),
        line('for text in ["61.8", "x", "60.9"]:', ''),
        line('    try: good.append(float(text))', ''),
        line('    except ValueError: bad += 1', ''),
        line('print(good, bad)', '', ('What prints?', ['`[61.8, 60.9] 1`', '`[61.8, 60.9] 0`'], 0, '')),
    ], output='[61.8, 60.9] 1'),
    quiz(
        ('Why skip bad lines instead of crashing?', ['Real data is messy; report and continue', 'To hide errors'], 0, ''),
        ('Why test parse separately?', ['Small pieces are easy to check', 'It is faster'], 0, ''),
    ),
    typealong('Lap tracker', '''
        ```
        tests passed
        3 laps (1 bad line skipped)
        best 60.9, average 61.37
        ```
    ''', ['fnd.capstone', 'fnd.classes', 'fnd.files', 'fnd.edgecases', 'fnd.testing'], [
        walk('Write `parse(lines)` returning (laps, bad_count)', '', '', 'from pathlib import Path\n\ndef parse(lines):\n    laps, bad = [], 0\n    for text in lines:\n        try:\n            laps.append(float(text))\n        except ValueError:\n            bad += 1\n    return laps, bad', '', [pattern('parse', r'def\s+parse\(lines\):', 'Define parse.')]),
        walk('Write the `Session` class', '', '', 'class Session:\n    def __init__(self, laps):\n        self.laps = laps\n\n    def best(self):\n        return min(self.laps) if self.laps else None\n\n    def average(self):\n        return round(sum(self.laps) / len(self.laps), 2) if self.laps else None', '', [pattern('session', r'class\s+Session', 'Define Session.')]),
        walk('Test the pieces, then run main on the file', '', '', 'assert parse(["1.5", "x"]) == ([1.5], 1)\nassert Session([]).best() is None\nassert Session([2, 4]).average() == 3\nprint("tests passed")\n\ndef main():\n    Path("laps.txt").write_text("61.8\\n60.9\\nbad\\n61.4\\n")\n    laps, bad = parse(Path("laps.txt").read_text().splitlines())\n    s = Session(laps)\n    print(f"{len(laps)} laps ({bad} bad line skipped)")\n    print(f"best {s.best()}, average {s.average()}")\n\nmain()', '', [out('tracker', 'tests passed\n3 laps (1 bad line skipped)\nbest 60.9, average 61.37')]),
    ]),
    assignment('Fastest driver', '''
        Given `times = {"Ava": [61, 59], "Sam": [60, 60], "Leo": []}`, skip drivers with no laps and print the driver with the lowest best lap: `Ava`.
    ''', ['Prints `Ava`'],
        'times = {"Ava": [61, 59], "Sam": [60, 60], "Leo": []}\nbest_name, best_time = None, None\nfor name, laps in times.items():\n    if not laps:\n        continue\n    t = min(laps)\n    if best_time is None or t < best_time:\n        best_name, best_time = name, t\nprint(best_name)', ['fnd.capstone'],
        [out('Prints `Ava`', 'Ava')], ['continue skips empty lists.']),
], [('What does the capstone combine?', 'Data structures, functions, classes, files, validation and tests.')])
