# Foundations Module 7: functions.
MOD[0] = 'fnd-m07'

CONCEPTS.update({
    'fnd.functions': 'defining and calling functions',
    'fnd.params': 'parameters and return values',
    'fnd.reuse': 'reuse and composition',
})

lesson(1, 'Functions', 12, ['fnd.functions'], [
    teach('Name a piece of work', '''
        A **function** packages steps under a name so you can run them whenever you want:

        ```python
        def greet():
            print("welcome to the shop")

        greet()
        greet()
        ```

        `def` defines it (nothing runs yet); `greet()` **calls** it. You've already used built-in functions: `print`, `len`, `min`.
    '''),
    sread('Define then call', [
        line('def honk():', ''),
        line('    print("beep beep")', ''),
        line('print("start")', ''),
        line('honk()', ''),
        line('honk()', '', ('How many beeps lines?', ['2', '1'], 0, '')),
    ], output='start\nbeep beep\nbeep beep'),
    teach('Why functions', '''
        Write once, use many times. Fix a bug in one place. Give a name to an idea so code reads like the plan.
    '''),
    sread('Named steps', [
        line('def warm_up():', ''),
        line('    print("warming tyres")', ''),
        line('def race():', ''),
        line('    print("racing")', ''),
        line('warm_up()', ''),
        line('race()', '', ('What prints first?', ['`warming tyres`', '`racing`'], 0, '')),
    ], output='warming tyres\nracing'),
    quiz(
        ('Does `def f():` run the function?', ['No, it only defines it', 'Yes'], 0, ''),
        ('How do you call `f`?', ['`f()`', '`call f`'], 0, ''),
    ),
    typealong('Pit stop routine', '''
        ```
        change tyres
        refuel
        change tyres
        refuel
        ```
    ''', ['fnd.functions'], [
        walk('Define `pit_stop()` with two prints', '', '', 'def pit_stop():\n    print("change tyres")\n    print("refuel")', '', [pattern('def', r'def\s+pit_stop\(\):', 'Define pit_stop.')]),
        walk('Call it twice', '', '', 'pit_stop()\npit_stop()', '', [out('pits', 'change tyres\nrefuel\nchange tyres\nrefuel')]),
    ]),
    assignment('Banner', '''
        Define `banner()` that prints `=====` and call it before and after printing `MURAYON`.
    ''', ['Prints `=====`, `MURAYON`, `=====`'],
        'def banner():\n    print("=====")\n\nbanner()\nprint("MURAYON")\nbanner()', ['fnd.functions'],
        [out('Prints `=====`, `MURAYON`, `=====`', '=====\nMURAYON\n=====')], ['Call banner twice.']),
], [('def vs call?', 'def defines a function; name() runs it.')])

lesson(2, 'Inputs and outputs', 15, ['fnd.params'], [
    teach('Parameters and return', '''
        **Parameters** are a function's inputs; **return** sends a result back:

        ```python
        def kmh(mph):
            return mph * 1.609

        print(kmh(60))
        ```

        A function without `return` gives back `None`. `return` also ends the function immediately.
    '''),
    sread('Return a value', [
        line('def area(w, h):', ''),
        line('    return w * h', ''),
        line('garage = area(6, 4)', ''),
        line('print(garage, area(2, 3))', '', ('What prints?', ['`24 6`', '`None None`'], 0, '')),
    ], output='24 6'),
    teach('print vs return', '''
        `print` shows something to a person. `return` hands a value to the code that called the function, so it can be used in more calculations. Prefer return; print at the edges.
    '''),
    sread('Using returned values', [
        line('def tax(price):', ''),
        line('    return price * 0.0825', ''),
        line('total = 100 + tax(100)', 'The result feeds another calculation.'),
        line('print(total)', '', ('What prints?', ['`108.25`', '`100`'], 0, '')),
    ], output='108.25'),
    quiz(
        ('What does a function return without a return statement?', ['None', '0'], 0, ''),
        ('print or return for a value you\'ll calculate with?', ['return', 'print'], 0, ''),
    ),
    typealong('Converter', '''
        ```
        100 mph = 160.9 km/h
        ```
    ''', ['fnd.params', 'fnd.functions'], [
        walk('Write `to_kmh(mph)` returning the converted speed', '', '', 'def to_kmh(mph):\n    return mph * 1.609', '', [pattern('def', r'def\s+to_kmh\(mph\):', 'Define to_kmh(mph).')]),
        walk('Use it and round to one decimal', '', '', 'print("100 mph =", round(to_kmh(100), 1), "km/h")', '', [out('convert', '100 mph = 160.9 km/h')]),
    ]),
    assignment('Average', '''
        Write `average(nums)` returning `sum(nums) / len(nums)` and print `average([60, 62, 64])`: `62.0`.
    ''', ['Prints `62.0`'],
        'def average(nums):\n    return sum(nums) / len(nums)\n\nprint(average([60, 62, 64]))', ['fnd.params'],
        [out('Prints `62.0`', '62.0')], ['return, then print outside.']),
], [('What is a parameter?', 'A named input to a function.')])

lesson(3, 'Building with functions', 15, ['fnd.reuse'], [
    teach('Small functions, combined', '''
        Good programs are built from small functions that each do one thing, then combined:

        ```python
        def best(laps): return min(laps)
        def avg(laps): return sum(laps) / len(laps)
        def report(laps):
            return f"best {best(laps)}, avg {avg(laps):.1f}"
        ```

        An **f-string** (`f"..."`) puts values into text with `{}`; `:.1f` means one decimal.
    '''),
    sread('Composition', [
        line('def best(laps): return min(laps)', ''),
        line('def avg(laps): return sum(laps) / len(laps)', ''),
        line('def report(laps): return f"best {best(laps)}, avg {avg(laps):.1f}"', ''),
        line('print(report([61.8, 60.9, 61.4]))', '', ('What prints?', ['`best 60.9, avg 61.4`', '`best 61.8, avg 61.4`'], 0, '')),
    ], output='best 60.9, avg 61.4'),
    teach('Test small pieces', '''
        Small functions are easy to check: call each with a known input and compare with the expected output. `assert` stops the program if a check fails.
    '''),
    sread('assert', [
        line('def double(n): return n * 2', ''),
        line('assert double(4) == 8', 'Passes silently.'),
        line('print("tests passed")', '', ('What prints?', ['`tests passed`', 'An error'], 0, '')),
    ], output='tests passed'),
    quiz(
        ('What is an f-string?', ['Text with {values} inserted', 'A file string'], 0, ''),
        ('What does assert do when the check is true?', ['Nothing', 'Prints True'], 0, ''),
    ),
    typealong('Receipt', '''
        ```
        subtotal $1268.00
        tax $104.61
        total $1372.61
        ```
    ''', ['fnd.reuse', 'fnd.params'], [
        walk('Write `subtotal(prices)` and `tax(amount)`', '', '', 'def subtotal(prices):\n    return sum(prices)\n\ndef tax(amount):\n    return amount * 0.0825', '', [pattern('fns', r'def\s+tax\(amount\):', 'Write both functions.')]),
        walk('Combine them into a receipt with f-strings', '', '', 'prices = [249, 899, 120]\ns = subtotal(prices)\nt = tax(s)\nprint(f"subtotal ${s:.2f}")\nprint(f"tax ${t:.2f}")\nprint(f"total ${s + t:.2f}")', '', [out('receipt', 'subtotal $1268.00\ntax $104.61\ntotal $1372.61')]),
    ]),
    assignment('Tested function', '''
        Write `is_even(n)`, add `assert is_even(4)` and `assert not is_even(7)`, then print `ok`.
    ''', ['Prints `ok`'],
        'def is_even(n):\n    return n % 2 == 0\n\nassert is_even(4)\nassert not is_even(7)\nprint("ok")', ['fnd.reuse'],
        [out('Prints `ok`', 'ok')], ['% 2 == 0 means even.']),
], [('Why build programs from small functions?', 'Each is easy to understand, reuse and test.')])
