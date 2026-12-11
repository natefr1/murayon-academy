# Python Module 6: error handling. Executed inside v2_python.py.
MOD[0] = 'py-m06'

CONCEPTS.update({
    'py.try': 'try / except: catching an error',
    'py.except-type': 'catching specific error types',
    'py.except-as': 'except ... as e: reading the error',
    'py.finally': 'else and finally',
    'py.raise': 'raise: signalling an error yourself',
    'py.custom-exc': 'custom exception classes',
    'py.break': 'while True with break: retry until valid',
})

TRY = [mistake(r'(?m)^\s*(try|except[^:\n]*|finally)\s*$', '`try`, `except` and `finally` lines end with a colon.'),
       mistake(r'\bcatch\b', 'Python uses `except`, not `catch`.')]

def twalk(*a, **k):
    w = bwalk(*a, **k)
    w['mistakes'] = TRY + w['mistakes']
    return w

# ---------------------------------------------------------------- 1
lesson(1, 'try / except', 15, ['py.try'], [
    teach('Errors stop the program', '''
        When something goes wrong, Python raises an **exception** and the program stops:

        ```python
        n = int("abc")
        ```

        *ValueError: invalid literal for int() with base 10: 'abc'*. The last line of an error tells you **what kind** of error it was (`ValueError`) and why.

        Real programs must survive bad input instead of crashing.
    '''),
    read('A crash, on purpose', [
        line('print("before")', 'Runs normally.'),
        line('n = int("abc")', '"abc" isn\'t a number, so `int()` raises a ValueError and the program stops here.'),
        line('print("after")', 'Never reached.', ('What does the program show before stopping?', ['`before` then `after`', 'Only `before` (then the error)'], 1, 'Everything after the error is skipped.')),
    ], intro='This program crashes on purpose so you can see what an error does.'),
    teach('Catching it with try', '''
        Put risky code in a `try` block. If it raises an error, Python jumps to the `except` block instead of crashing:

        ```python
        try:
            n = int("abc")
        except:
            print("That's not a number")
        ```

        Both `try:` and `except:` end with a colon, and their lines are indented.
    '''),
    read('Surviving the error', [
        line('try:', 'Start of the risky part.'),
        line('    n = int("abc")', 'Raises an error, so Python jumps to `except`.'),
        line('    print("converted")', 'Skipped: the line above failed.'),
        line('except:', 'Runs because there was an error.'),
        line('    print("Not a number")', ''),
        line('print("still running")', 'The program carries on.', ('What does the program show?', ['`Not a number` then `still running`', '`converted` then `still running`', 'A crash'], 0, '')),
    ], output='Not a number\nstill running'),
    quiz(
        ('What happens to lines after an error inside `try`?', ['They still run', 'They are skipped; Python jumps to except'], 1, ''),
        ('What does this show?', ['`ok`', '`bad`'], 0, 'No error happened, so `except` never runs.', 'try:\n    n = int("5")\n    print("ok")\nexcept:\n    print("bad")'),
    ),
    typealong('Safe number input', '''
        We'll read a number, but show a friendly message instead of crashing if it isn't one.

        Typing **12** shows `24`. Typing **twelve** shows `Please type a number`.
    ''', ['py.try', 'py.input', 'py.int-convert', 'py.variable', 'py.math', 'py.print', 'py.string'], [
        twalk('Start a `try` block', 'The next lines might fail.', '`try` and a colon.', 'try:', '', [pattern('try:', r'(?m)^try\s*:\s*$', 'Write `try:`.')]),
        twalk('Inside it, read a whole number into `n`', 'This is the risky line: `int()` fails on words.', '4 spaces.', '    n = int(input())', '',
              [pattern('reads n', r'(?m)^    n\s*=\s*int\(\s*input\(\s*\)\s*\)', 'Indent 4 spaces: `    n = int(input())`.')]),
        twalk('Inside it, show `n` times `2`', 'Only runs if the number was read successfully.', '4 spaces.', '    print(n * 2)', '',
              [pattern('prints double', r'(?m)^    print\(\s*n\s*\*\s*2\s*\)', 'Indent 4 spaces: `    print(n * 2)`.')]),
        twalk('Add `except:`', 'Where Python jumps if anything in `try` failed.', 'Left edge, colon.', 'except:', '', [pattern('except:', r'(?m)^except\s*:\s*$', 'Write `except:`.')]),
        twalk('Inside it, show **Please type a number**', '', '4 spaces.', '    print("Please type a number")', '',
              [out('12 gives 24', '24', stdin='12\n'), out('twelve gives the message', 'Please type a number', stdin='twelve\n')]),
    ]),
    assignment('Safe halving', '''
        Read a whole number inside a `try`. If it works, show the number divided by `2` using `//`. If it fails, show `Invalid`.
    ''', ['Shows `5` for `10`', 'Shows `Invalid` for `ten`', 'Uses try/except'],
        'try:\n    n = int(input())\n    print(n // 2)\nexcept:\n    print("Invalid")',
        ['py.try', 'py.input', 'py.int-convert', 'py.variable', 'py.math', 'py.print', 'py.string'],
        [out('Shows `5` for `10`', '5', stdin='10\n'), out('Shows `Invalid` for `ten`', 'Invalid', stdin='ten\n'), pattern('Uses try/except', r'(?m)^try\s*:[\s\S]*^except', 'Use a `try:` block and an `except:` block.')],
        ['`//` divides and drops the remainder.', 'Both lines that need the number go inside `try`.']),
], [('What does try/except do?', 'Runs the try block; if an error happens, jumps to except instead of crashing.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Catching specific errors', 15, ['py.except-type'], [
    teach('Name the error you expect', '''
        A bare `except:` catches **everything**, even mistakes in your own code that you'd want to see. Better to name the error type:

        ```python
        try:
            n = int(text)
        except ValueError:
            print("Not a number")
        ```

        Common types: `ValueError` (bad value), `ZeroDivisionError` (divide by 0), `KeyError` (missing dictionary key), `IndexError` (bad list index).
    '''),
    read('Only ValueError is caught', [
        line('try:', ''),
        line('    x = 10 // 0', 'Dividing by zero raises ZeroDivisionError.'),
        line('except ZeroDivisionError:', 'Matches that type.'),
        line('    print("Can\'t divide by zero")', '', ('What does this show?', ["`Can't divide by zero`", 'A crash'], 0, 'The type matches.')),
    ], output="Can't divide by zero"),
    teach('Several except blocks', '''
        You can have **several** `except` blocks, one per type. Python uses the first one that matches:

        ```python
        try:
            ...
        except ValueError:
            print("Not a number")
        except ZeroDivisionError:
            print("Can't be zero")
        ```
    '''),
    read('Two kinds of failure', [
        line('try:', ''),
        line('    n = int("0")', 'Works: n is 0.'),
        line('    print(100 // n)', 'Divides by zero.'),
        line('except ValueError:', 'Doesn\'t match.'),
        line('    print("Not a number")', ''),
        line('except ZeroDivisionError:', 'Matches.'),
        line('    print("Can\'t be zero")', '', ('What does this show?', ['`Not a number`', "`Can't be zero`"], 1, '')),
    ], output="Can't be zero"),
    quiz(
        ('Which error does `int("hi")` raise?', ['`ValueError`', '`KeyError`', '`IndexError`'], 0, ''),
        ('Which error does `[1, 2][5]` raise?', ['`ValueError`', '`IndexError`'], 1, ''),
        ('Why name the error type?', ['It runs faster', 'So unexpected bugs are not silently hidden'], 1, ''),
    ),
    typealong('Split the bill', '''
        We'll read a total and a number of people, and handle both bad input and zero people.

        **120** and **4** → `30`. **120** and **0** → `Need at least one person`. **abc** → `Numbers only`.
    ''', ['py.except-type', 'py.try', 'py.input', 'py.int-convert', 'py.variable', 'py.math', 'py.print', 'py.string'], [
        twalk('Start a `try` block and read two whole numbers into `total` and `people`', '', 'Two `int(input())` lines, indented.',
              'try:\n    total = int(input())\n    people = int(input())', '', [pattern('reads both', r'(?m)^try\s*:\s*\n    total\s*=\s*int\(\s*input\(\s*\)\s*\)\s*\n    people\s*=\s*int\(\s*input\(\s*\)\s*\)', 'Inside `try:` read `total` then `people`.')]),
        twalk('Inside `try`, show `total // people`', 'This fails if `people` is 0.', '4 spaces.', '    print(total // people)', '',
              [pattern('prints split', r'(?m)^    print\(\s*total\s*//\s*people\s*\)', 'Write `    print(total // people)`.')]),
        twalk('Catch `ValueError` and show **Numbers only**', 'Bad typing.', '', 'except ValueError:\n    print("Numbers only")', '',
              [out('abc gives Numbers only', 'Numbers only', stdin='abc\n4\n'), out('120/4 gives 30', '30', stdin='120\n4\n')]),
        twalk('Catch `ZeroDivisionError` and show **Need at least one person**', '', '', 'except ZeroDivisionError:\n    print("Need at least one person")', '',
              [out('0 people', 'Need at least one person', stdin='120\n0\n'), out('abc', 'Numbers only', stdin='abc\n4\n'), out('120/4', '30', stdin='120\n4\n')]),
    ]),
    assignment('Safe lookup', '''
        Store `["RX-7", "S13", "AE86"]` in `cars`. Inside a `try`, read a whole number `i` and show `cars[i]`.

        - On `ValueError` show `Numbers only`.
        - On `IndexError` show `No car there`.
    ''', ['Shows `S13` for `1`', 'Shows `No car there` for `9`', 'Shows `Numbers only` for `x`'],
        'cars = ["RX-7", "S13", "AE86"]\ntry:\n    i = int(input())\n    print(cars[i])\nexcept ValueError:\n    print("Numbers only")\nexcept IndexError:\n    print("No car there")',
        ['py.except-type', 'py.try', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `S13` for `1`', 'S13', stdin='1\n'), out('Shows `No car there` for `9`', 'No car there', stdin='9\n'), out('Shows `Numbers only` for `x`', 'Numbers only', stdin='x\n')],
        ['Two `except` blocks, one per error type.']),
], [('Name four common error types.', 'ValueError, ZeroDivisionError, KeyError, IndexError.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Reading the error with as', 12, ['py.except-as'], [
    teach('The error is an object', '''
        `except ValueError as e:` stores the error in `e`. `str(e)` gives its message:

        ```python
        try:
            int("abc")
        except ValueError as e:
            print("Problem: " + str(e))
        ```

        Useful for logging what went wrong while still keeping the program alive.
    '''),
    read('Showing the message', [
        line('d = {"hp": 255}', ''),
        line('try:', ''),
        line('    print(d["kg"])', 'Missing key.'),
        line('except KeyError as e:', 'Stores the error in `e`.'),
        line('    print("Missing: " + str(e))', 'A KeyError\'s message is the missing key, in quotes.', ('What does this show?', ["`Missing: 'kg'`", '`Missing: KeyError`'], 0, '')),
    ], output="Missing: 'kg'"),
    teach('Getting the error\'s type name', '''
        `type(e).__name__` gives the error type as text, like `"ValueError"`. Combined with the message, that's a complete error report:

        ```python
        except ValueError as e:
            print(type(e).__name__ + ": " + str(e))
        ```
    '''),
    read('A full report', [
        line('try:', ''),
        line('    10 // 0', ''),
        line('except ZeroDivisionError as e:', ''),
        line('    print(type(e).__name__)', '', ('What does this show?', ['`ZeroDivisionError`', '`e`'], 0, '')),
    ], output='ZeroDivisionError'),
    quiz(
        ('In `except ValueError as e`, what is `e`?', ['The input', 'The error object'], 1, ''),
        ('How do you get the error message as text?', ['`e.text`', '`str(e)`'], 1, ''),
    ),
    typealong('Error log line', '''
        We'll catch a bad conversion and print a log line with the error's message:

        ```
        Error: invalid literal for int() with base 10: 'abc'
        ```
    ''', ['py.except-as', 'py.except-type', 'py.try', 'py.input', 'py.int-convert', 'py.str', 'py.concat', 'py.print', 'py.string'], [
        twalk('In a `try`, read a whole number into `n` and show it', '', '', 'try:\n    n = int(input())\n    print(n)', '',
              [pattern('try block', r'(?m)^try\s*:\s*\n    n\s*=\s*int\(\s*input\(\s*\)\s*\)\s*\n    print\(\s*n\s*\)', 'Write the try block with the two lines.')]),
        twalk('Catch `ValueError` as `e`', '', '`except`, type, `as e`, colon.', 'except ValueError as e:', '',
              [pattern('except as', r'(?m)^except\s+ValueError\s+as\s+e\s*:\s*$', 'Write `except ValueError as e:`.')]),
        twalk('Inside it, show `"Error: "` joined with the message', '', '`str(e)` is the message.', '    print("Error: " + str(e))', '',
              [out('abc logs the error', "Error: invalid literal for int() with base 10: 'abc'", stdin='abc\n'), out('5 shows 5', '5', stdin='5\n')]),
    ]),
    assignment('Key report', '''
        Store `{"hp": 255}` in `specs`. In a `try`, read a key name from the user and show `specs[key]`. Catch `KeyError` as `e` and show `"No such spec: "` joined with `str(e)`.
    ''', ['Shows `255` for `hp`', "Shows `No such spec: 'kg'` for `kg`"],
        'specs = {"hp": 255}\ntry:\n    key = input()\n    print(specs[key])\nexcept KeyError as e:\n    print("No such spec: " + str(e))',
        ['py.except-as', 'py.except-type', 'py.try', 'py.input', 'py.str', 'py.concat', 'py.print', 'py.string'],
        [out('Shows `255` for `hp`', '255', stdin='hp\n'), out("Shows `No such spec: 'kg'` for `kg`", "No such spec: 'kg'", stdin='kg\n')],
        ['The key is text: `input()` without `int`.']),
], [('How do you see the error message?', '`except SomeError as e:` then `str(e)`.')])

# ---------------------------------------------------------------- 4
lesson(4, 'else and finally', 12, ['py.finally'], [
    teach('else: only when nothing failed', '''
        A `try` can have an `else` block. It runs **only if no error happened**:

        ```python
        try:
            n = int(text)
        except ValueError:
            print("Bad")
        else:
            print("Got " + str(n))
        ```

        Keep `try` small (just the risky line) and put the follow-up work in `else`.
    '''),
    read('else runs on success', [
        line('try:', ''),
        line('    n = int("7")', 'Works.'),
        line('except ValueError:', 'Skipped.'),
        line('    print("Bad")', ''),
        line('else:', 'No error, so this runs.'),
        line('    print(n * 2)', '', ('What does this show?', ['`14`', '`Bad`'], 0, '')),
    ], output='14'),
    teach('finally: always runs', '''
        `finally` runs **no matter what**: error or not, caught or not. It's for clean-up that must always happen, like closing a file or a connection.

        Order: `try`, then `except`s, then `else`, then `finally`.
    '''),
    read('finally after an error', [
        line('try:', ''),
        line('    int("x")', 'Fails.'),
        line('except ValueError:', ''),
        line('    print("Bad")', ''),
        line('finally:', 'Always.'),
        line('    print("Done")', '', ('What does this show?', ['`Bad` then `Done`', 'Only `Bad`'], 0, '')),
    ], output='Bad\nDone'),
    quiz(
        ('When does `else` run in a try?', ['Always', 'Only when no error happened'], 1, ''),
        ('When does `finally` run?', ['Only on errors', 'Always'], 1, ''),
    ),
    typealong('Connection attempt', '''
        We'll simulate reading a port number, then always "close" at the end.

        **8080** → `Connecting on 8080` then `Closed`. **x** → `Bad port` then `Closed`.
    ''', ['py.finally', 'py.except-type', 'py.try', 'py.input', 'py.int-convert', 'py.str', 'py.concat', 'py.print', 'py.string'], [
        twalk('In a `try`, read a whole number into `port`', 'Only the risky line goes in `try`.', '', 'try:\n    port = int(input())', '',
              [pattern('try port', r'(?m)^try\s*:\s*\n    port\s*=\s*int\(\s*input\(\s*\)\s*\)', 'Write `try:` then the indented read.')]),
        twalk('Catch `ValueError` and show **Bad port**', '', '', 'except ValueError:\n    print("Bad port")', '',
              [out('x gives Bad port', 'Bad port', stdin='x\n')]),
        twalk('Add `else:` showing `"Connecting on "` and the port', 'Runs only when reading worked.', '', 'else:\n    print("Connecting on " + str(port))', '',
              [out('8080 connects', 'Connecting on 8080', stdin='8080\n')]),
        twalk('Add `finally:` showing **Closed**', 'Clean-up that always runs.', '', 'finally:\n    print("Closed")', '',
              [out('8080', 'Connecting on 8080\nClosed', stdin='8080\n'), out('x', 'Bad port\nClosed', stdin='x\n')]),
    ]),
    assignment('Checked read', '''
        In a `try`, read a whole number `n`. On `ValueError` show `Bad`. In `else`, show `n + 1`. In `finally`, show `End`.
    ''', ['Shows `5` then `End` for `4`', 'Shows `Bad` then `End` for `q`'],
        'try:\n    n = int(input())\nexcept ValueError:\n    print("Bad")\nelse:\n    print(n + 1)\nfinally:\n    print("End")',
        ['py.finally', 'py.except-type', 'py.try', 'py.input', 'py.int-convert', 'py.print', 'py.string'],
        [out('Shows `5` then `End` for `4`', '5\nEnd', stdin='4\n'), out('Shows `Bad` then `End` for `q`', 'Bad\nEnd', stdin='q\n')],
        ['Order: try, except, else, finally.']),
], [('try / except / else / finally order?', 'try, except(s), else (on success), finally (always).')])

# ---------------------------------------------------------------- 5
lesson(5, 'raise: signalling an error', 15, ['py.raise'], [
    teach('Your own errors', '''
        Your functions can raise errors too, when they're given something that makes no sense:

        ```python
        def set_speed(kmh):
            if kmh < 0:
                raise ValueError("speed can't be negative")
            return kmh
        ```

        `raise` stops the function immediately, like an error from Python itself. The caller can catch it with `try`/`except`.
    '''),
    read('Raising and catching', [
        line('def check_age(age):', ''),
        line('    if age < 0:', ''),
        line('        raise ValueError("age must be positive")', 'Stops here with an error.'),
        line('    return age', ''),
        line('try:', ''),
        line('    check_age(-3)', ''),
        line('except ValueError as e:', ''),
        line('    print(str(e))', '', ('What does this show?', ['`-3`', '`age must be positive`'], 1, 'The message we raised.')),
    ], output='age must be positive'),
    teach('Why raise instead of print?', '''
        A function that just *prints* a warning lets the program carry on with bad data. Raising forces the **caller** to deal with it, or the program stops loudly.

        Fail loudly and early: it's much easier to find a bug at the moment bad data appears than three steps later.
    '''),
    read('Uncaught raise', [
        line('def half(n):', ''),
        line('    if n % 2 != 0:', '`%` gives the remainder after dividing; odd numbers have remainder 1.'),
        line('        raise ValueError("needs an even number")', ''),
        line('    return n // 2', ''),
        line('print(half(10))', '', ('What does this show?', ['`5`', 'An error'], 0, '10 is even.')),
    ], output='5'),
    quiz(
        ('What does `raise` do?', ['Prints a warning', 'Stops with an error the caller can catch'], 1, ''),
        ('How do you give the error a message?', ['`raise ValueError("msg")`', '`raise "msg"`'], 0, ''),
    ),
    typealong('Validated RPM', '''
        We'll write a function that refuses impossible RPM values, then use it safely.

        **6500** → `6500`. **-5** → `rpm must be 0 or more`.
    ''', ['py.raise', 'py.except-as', 'py.except-type', 'py.try', 'py.def', 'py.param', 'py.return', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.str', 'py.print', 'py.string'], [
        twalk('Define `check_rpm(rpm)`: if `rpm` is below `0`, raise `ValueError("rpm must be 0 or more")`; otherwise return `rpm`', 'The function guards against bad data.', '',
              'def check_rpm(rpm):\n    if rpm < 0:\n        raise ValueError("rpm must be 0 or more")\n    return rpm', '',
              [probe('returns good values', 'check_rpm(5)', '5', 'Define `check_rpm` as described.'),
               pattern('raises for negative', r'raise\s+ValueError\(\s*"rpm must be 0 or more"\s*\)', 'Raise `ValueError("rpm must be 0 or more")`.')]),
        twalk('In a `try`, read a whole number and show `check_rpm` of it', '', '', 'try:\n    print(check_rpm(int(input())))', 'Python now expects an `except` block, so it can\'t run until the next step.',
              [pattern('try line', r'(?m)^try\s*:\s*\n    print\(\s*check_rpm\(\s*int\(\s*input\(\s*\)\s*\)\s*\)\s*\)', 'Write `try:` and `    print(check_rpm(int(input())))`.')]),
        twalk('Catch `ValueError` as `e` and show its message', '', '', 'except ValueError as e:\n    print(str(e))', '',
              [out('-5 rejected', 'rpm must be 0 or more', stdin='-5\n'), out('6500 shows', '6500', stdin='6500\n')]),
    ]),
    assignment('Positive price', '''
        Define `price(p)` that raises `ValueError("price must be positive")` if `p` is `0` or less, otherwise returns `p`.

        In a `try`, read a whole number and show `price` of it. Catch `ValueError` as `e` and show `str(e)`.
    ''', ['Shows `20` for `20`', 'Shows `price must be positive` for `0`'],
        'def price(p):\n    if p <= 0:\n        raise ValueError("price must be positive")\n    return p\ntry:\n    print(price(int(input())))\nexcept ValueError as e:\n    print(str(e))',
        ['py.raise', 'py.except-as', 'py.except-type', 'py.try', 'py.def', 'py.param', 'py.return', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.str', 'py.print', 'py.string'],
        [out('Shows `20` for `20`', '20', stdin='20\n'), out('Shows `price must be positive` for `0`', 'price must be positive', stdin='0\n')],
        ['"0 or less" is `<= 0`.']),
], [('When should a function raise?', 'When given data that makes no sense, so the caller must deal with it.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Custom exceptions', 12, ['py.custom-exc'], [
    teach('Your own error types', '''
        You can make your own error type by **inheriting** from `Exception`:

        ```python
        class OverheatError(Exception):
            pass

        raise OverheatError("coolant at 120C")
        ```

        A named type makes errors self-explaining, and callers can catch exactly that problem with `except OverheatError:`.
    '''),
    read('Catching a custom error', [
        line('class EmptyTankError(Exception):', 'A new error type.'),
        line('    pass', ''),
        line('def drive(fuel):', ''),
        line('    if fuel == 0:', ''),
        line('        raise EmptyTankError("no fuel")', ''),
        line('    return "driving"', ''),
        line('try:', ''),
        line('    drive(0)', ''),
        line('except EmptyTankError as e:', 'Catches only this type.'),
        line('    print("Refuel: " + str(e))', '', ('What does this show?', ['`Refuel: no fuel`', '`driving`'], 0, '')),
    ], output='Refuel: no fuel'),
    teach('Custom errors are still Exceptions', '''
        Because it inherits from `Exception`, your error works everywhere a built-in one does: `raise`, `except ... as e`, `str(e)`.

        Name them ending in `Error` so readers know what they are.
    '''),
    read('Different handling per type', [
        line('class TooColdError(Exception):', ''),
        line('    pass', ''),
        line('try:', ''),
        line('    raise TooColdError("tires cold")', ''),
        line('except ValueError:', 'Not this type.'),
        line('    print("value")', ''),
        line('except TooColdError:', 'This one.'),
        line('    print("warm up")', '', ('What does this show?', ['`value`', '`warm up`'], 1, '')),
    ], output='warm up'),
    quiz(
        ('What does a custom exception inherit from?', ['`Error`', '`Exception`'], 1, ''),
        ('Why make custom exception types?', ['They are faster', 'Clearer names, and callers can catch exactly that problem'], 1, ''),
    ),
    typealong('Overheat guard', '''
        We'll define an `OverheatError`, raise it from a check, and catch it:

        **95** → `ok`. **130** → `Overheat: 130`.
    ''', ['py.custom-exc', 'py.raise', 'py.except-as', 'py.try', 'py.inherit', 'py.class', 'py.def', 'py.param', 'py.return', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.str', 'py.print', 'py.string'], [
        twalk('Define `class OverheatError(Exception):` with an empty body', '', '', 'class OverheatError(Exception):\n    pass', '',
              [probe('is an Exception', 'issubclass(OverheatError, Exception)', 'True', 'Write `class OverheatError(Exception):` and `pass`.')]),
        twalk('Define `check(temp)`: if `temp` is over `110`, raise `OverheatError(str(temp))`; otherwise return `"ok"`', '', '',
              'def check(temp):\n    if temp > 110:\n        raise OverheatError(str(temp))\n    return "ok"', '',
              [probe('check(90) is ok', 'check(90)', "'ok'", 'Define `check` as described.')]),
        twalk('In a `try`, read a whole number and show `check` of it', '', '', 'try:\n    print(check(int(input())))', 'Runs once the `except` block is added next.',
              [pattern('try line', r'(?m)^try\s*:\s*\n    print\(\s*check\(\s*int\(\s*input\(\s*\)\s*\)\s*\)\s*\)', 'Write `try:` and `    print(check(int(input())))`.')]),
        twalk('Catch `OverheatError` as `e` and show `"Overheat: "` joined with the message', '', '', 'except OverheatError as e:\n    print("Overheat: " + str(e))', '',
              [out('130 overheats', 'Overheat: 130', stdin='130\n'), out('95 ok', 'ok', stdin='95\n')]),
    ]),
    assignment('Low battery', '''
        Define `class LowBatteryError(Exception)`. Define `use(percent)` that raises `LowBatteryError("battery low")` if `percent` is below `10`, otherwise returns `"running"`.

        In a `try`, read a whole number and show `use` of it. Catch `LowBatteryError` as `e` and show `str(e)`.
    ''', ['Shows `running` for `50`', 'Shows `battery low` for `5`', 'LowBatteryError is an Exception'],
        'class LowBatteryError(Exception):\n    pass\ndef use(percent):\n    if percent < 10:\n        raise LowBatteryError("battery low")\n    return "running"\ntry:\n    print(use(int(input())))\nexcept LowBatteryError as e:\n    print(str(e))',
        ['py.custom-exc', 'py.raise', 'py.except-as', 'py.try', 'py.inherit', 'py.class', 'py.def', 'py.param', 'py.return', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.str', 'py.print', 'py.string'],
        [out('Shows `running` for `50`', 'running', stdin='50\n'), out('Shows `battery low` for `5`', 'battery low', stdin='5\n'),
         probe('LowBatteryError is an Exception', 'issubclass(LowBatteryError, Exception)', 'True', 'Inherit from `Exception`.', stdin='50\n')],
        ['`class LowBatteryError(Exception):` with `pass`.']),
], [('How do you make a custom exception?', '`class MyError(Exception): pass`')])

# ---------------------------------------------------------------- 7
lesson(7, 'Retry until valid: while True and break', 15, ['py.break'], [
    teach('A loop that stops itself', '''
        `while True:` loops forever, **unless** something inside stops it. `break` jumps out of the loop immediately:

        ```python
        while True:
            text = input()
            if text == "quit":
                break
            print("You typed " + text)
        ```

        This is the standard shape for "keep going until a condition inside is met".
    '''),
    read('break ends the loop', [
        line('n = 0', ''),
        line('while True:', 'Would run forever on its own.'),
        line('    n = n + 1', ''),
        line('    if n == 3:', ''),
        line('        break', 'Leaves the loop.'),
        line('print(n)', 'First line after the loop.', ('What does this show?', ['`3`', '`4`', 'It never ends'], 0, '')),
    ], output='3'),
    teach('Ask again on bad input', '''
        Combine `while True`, `try` and `break` to keep asking until the input is valid:

        ```python
        while True:
            try:
                n = int(input())
                break
            except ValueError:
                print("Try again")
        ```

        `break` is only reached when `int()` succeeded.
    '''),
    read('Retrying', [
        line('while True:', ''),
        line('    try:', ''),
        line('        n = int(input())', 'First input "abc" fails; second "7" works.'),
        line('        break', 'Only reached on success.'),
        line('    except ValueError:', ''),
        line('        print("Try again")', ''),
        line('print("Got " + str(n))', '', ('If the user types `abc` then `7`, what shows?', ['`Try again` then `Got 7`', '`Got 7`'], 0, '')),
    ], output='Try again\nGot 7', stdin='abc\n7\n'),
    quiz(
        ('What does `break` do?', ['Stops the program', 'Leaves the current loop'], 1, ''),
        ('In the retry pattern, when is `break` reached?', ['Always', 'Only after the risky line succeeded'], 1, ''),
    ),
    typealong('Ask for a gear', '''
        We'll keep asking until the user types a valid number.

        Typed `five`, then `5` → `Invalid, try again` then `Gear 5`.
    ''', ['py.break', 'py.while', 'py.except-type', 'py.try', 'py.input', 'py.int-convert', 'py.str', 'py.concat', 'py.print', 'py.string'], [
        twalk('Start `while True:`', 'Loop until we get a good number.', '', 'while True:', '', [pattern('while True:', r'(?m)^while\s+True\s*:\s*$', 'Write `while True:`.')]),
        twalk('Inside, `try` to read a whole number into `gear`, then `break`', '`break` only runs if reading worked.', 'try at 4 spaces, its lines at 8.',
              '    try:\n        gear = int(input())\n        break', '',
              [pattern('try/break', r'(?m)^    try\s*:\s*\n        gear\s*=\s*int\(\s*input\(\s*\)\s*\)\s*\n        break', 'Indent: `    try:`, then 8 spaces for the read and `break`.')]),
        twalk('Catch `ValueError` and show **Invalid, try again**', '', '`except` lines up with `try` (4 spaces).', '    except ValueError:\n        print("Invalid, try again")', '',
              [pattern('except', r'(?m)^    except\s+ValueError\s*:\s*\n        print\("Invalid, try again"\)', 'Add the except at 4 spaces and its print at 8.')]),
        twalk('After the loop, show `"Gear "` and the number', '', 'Left edge.', 'print("Gear " + str(gear))', '',
              [out('five then 5', 'Invalid, try again\nGear 5', stdin='five\n5\n'), out('3 first time', 'Gear 3', stdin='3\n')]),
    ]),
    assignment('Ask for an age', '''
        Keep reading until the user types a whole number. On each bad input show `Numbers only`. Then show `Age ` followed by the number.
    ''', ['Shows `Numbers only` then `Age 19` for `x` then `19`', 'Shows `Age 30` for `30`'],
        'while True:\n    try:\n        age = int(input())\n        break\n    except ValueError:\n        print("Numbers only")\nprint("Age " + str(age))',
        ['py.break', 'py.while', 'py.except-type', 'py.try', 'py.input', 'py.int-convert', 'py.str', 'py.concat', 'py.print', 'py.string'],
        [out('Shows `Numbers only` then `Age 19` for `x` then `19`', 'Numbers only\nAge 19', stdin='x\n19\n'), out('Shows `Age 30` for `30`', 'Age 30', stdin='30\n')],
        ['`while True:` with a `try` inside.', '`break` right after the successful read.']),
], [('What does break do?', 'Leaves the loop immediately.')])
