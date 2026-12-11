# Python Module 4: functions. Executed inside v2_python.py (shares its helpers).
MOD[0] = 'py-m04'

CONCEPTS.update({
    'py.def': 'def: making your own function',
    'py.param': 'parameters: giving a function input',
    'py.return': 'return: giving a value back',
    'py.default': 'default values and keyword arguments',
    'py.scope': 'scope: variables inside vs outside a function',
    'py.lambda': 'lambda: tiny one-line functions',
    'py.recursion': 'recursion: a function calling itself',
    'py.closure': 'closures: functions that remember a value',
})

DEF = [mistake(r'(?m)^def\s+\w+\s*:', 'A function needs round brackets after its name, even with no inputs: `def name():`.'),
       mistake(r'(?m)^def\s+\w+\([^)]*\)\s*$', 'The `def` line ends with a colon.')]

# ---------------------------------------------------------------- 1
lesson(1, 'Your own function', 15, ['py.def'], [
    teach('Naming a block of code', '''
        A **function** is a named block of code you can run whenever you want. You've used Python's own functions: `print`, `len`, `input`.

        Make your own with `def`:

        ```python
        def greet():
            print("Hello")
        ```

        `def`, a name, `()` and a colon, then the indented lines that belong to it. Defining a function **doesn't run it**. It just saves it under that name.
    '''),
    read('Defining does not run it', [
        line('def greet():', 'Defines a function called `greet`.'),
        line('    print("Hello")', 'The body: what `greet` does when it runs.'),
        line('print("Start")', 'The first line that actually runs.',
             ('What does the program show so far?', ['`Hello` then `Start`', 'Only `Start`'], 1, 'Defining `greet` didn\'t run it, so only **Start** prints.')),
    ], output='Start'),
    teach('Calling a function', '''
        To run a function, **call** it: its name followed by `()`.

        ```python
        greet()
        greet()
        ```

        Each call runs the whole body again. Write the code once, run it as often as you like.
    '''),
    read('Calling twice', [
        line('def greet():', 'Defines `greet`.'),
        line('    print("Hello")', 'Its body.'),
        line('greet()', 'Calls it: runs the body.'),
        line('greet()', 'Calls it again.', ('What does the program show?', ['`Hello` once', '`Hello` twice', 'Nothing'], 1, 'Two calls, two Hellos.')),
    ], output='Hello\nHello'),
    quiz(
        ('What does `def` do?', ['Runs code', 'Defines a function', 'Deletes a variable'], 1, '`def` defines; calling runs.'),
        ('How do you call a function named `beep`?', ['`beep`', '`beep()`', '`def beep()`'], 1, 'Name plus `()`.'),
        ('What does this show?', ['`Hi`', 'Nothing'], 1, 'The function is defined but never called.', 'def say():\n    print("Hi")'),
    ),
    typealong('Startup message', '''
        We'll define a function that prints a two-line banner, then call it twice:

        ```
        MURAYON
        ready
        MURAYON
        ready
        ```
    ''', ['py.def', 'py.print', 'py.string'], [
        bwalk('Start defining a function called `banner` with no inputs', 'Naming the code lets us reuse it.', '`def`, name, `()`, colon.', 'def banner():',
              'Python now expects the indented body.', [pattern('def banner():', r'(?m)^def\s+banner\(\s*\)\s*:\s*$', 'Write `def banner():`.')], DEF),
        bwalk('In its body, show **MURAYON**', 'Part of the banner.', '4 spaces.', '    print("MURAYON")', 'Part of the body. Nothing prints yet: the function isn\'t called.',
              [out('nothing prints yet', '')]),
        bwalk('In its body, show **ready**', 'The second line of the banner.', '4 spaces.', '    print("ready")', 'The body is complete.',
              [pattern('body has ready', r'(?m)^    print\("ready"\)', 'Indent 4 spaces: `    print("ready")`.')]),
        bwalk('After the function, call `banner`', 'Now it runs.', 'Left edge, name plus `()`.', 'banner()', 'The banner prints once.',
              [out('banner once', 'MURAYON\nready')], [mistake(r'(?m)^\s+banner\(\)', 'Indented, this is inside the function. Calls go at the left edge.')]),
        bwalk('Call it again', 'Reuse without rewriting.', 'Same line.', 'banner()', '', [out('banner twice', 'MURAYON\nready\nMURAYON\nready')]),
    ]),
    assignment('Horn', '''
        Define a function called `horn` that shows `Beep` and then `Beep!`. Call it **three** times.
    ''', ['Shows `Beep` / `Beep!` three times (6 lines)', 'Defines `horn` with `def`'],
        'def horn():\n    print("Beep")\n    print("Beep!")\nhorn()\nhorn()\nhorn()', ['py.def', 'py.print', 'py.string'],
        [out('Shows `Beep` / `Beep!` three times (6 lines)', 'Beep\nBeep!\nBeep\nBeep!\nBeep\nBeep!'),
         pattern('Defines `horn` with `def`', r'(?m)^def\s+horn\(\s*\)\s*:', 'Define it with `def horn():`.')],
        ['Two indented prints in the body.', 'Three calls at the left edge.']),
], [('Define vs call?', '`def f():` defines (saves); `f()` calls (runs).')])

# ---------------------------------------------------------------- 2
lesson(2, 'Parameters: giving a function input', 15, ['py.param'], [
    teach('Inputs in the brackets', '''
        A **parameter** is a name in the `def` brackets. It receives a value each time the function is called:

        ```python
        def greet(name):
            print("Hello, " + name)

        greet("Ava")
        ```

        In this call, `name` holds "Ava" inside the function. Different calls can pass different values.
    '''),
    read('One function, different inputs', [
        line('def greet(name):', '`name` is a parameter: a variable that gets its value from the call.'),
        line('    print("Hello, " + name)', 'Uses whatever `name` holds this time.'),
        line('greet("Ava")', 'Inside the call, `name` is "Ava".'),
        line('greet("Matthew")', 'This time `name` is "Matthew".', ('What does the program show?', ['`Hello, Ava` then `Hello, Matthew`', '`Hello, name` twice'], 0, 'Each call fills in `name` with its own value.')),
    ], output='Hello, Ava\nHello, Matthew'),
    teach('More than one parameter', '''
        Separate several parameters with commas. Values are matched **in order**:

        ```python
        def show_lap(number, time):
            print("Lap " + str(number) + ": " + str(time))

        show_lap(3, 58)
        ```

        `number` gets 3 and `time` gets 58. The values you pass in a call are called **arguments**.
    '''),
    read('Two parameters', [
        line('def area(w, h):', 'Two parameters, `w` and `h`.'),
        line('    print(w * h)', 'Multiplies them.'),
        line('area(3, 4)', '`w` is 3, `h` is 4.', ('What does this show?', ['`7`', '`12`', '`34`'], 1, '3 × 4 = 12.')),
    ], output='12'),
    quiz(
        ('In `def f(x):`, what is `x`?', ['A parameter', 'A call', 'A list'], 0, 'A name that receives the value passed in.'),
        ('What does this show?', ['`5`', '`6`', '`23`'], 0, '`a` is 2, `b` is 3, 2 + 3 = 5.', 'def add(a, b):\n    print(a + b)\nadd(2, 3)'),
    ),
    typealong('Lap reporter', '''
        We'll write a function that reports a lap number and time, then call it for two laps:

        ```
        Lap 1: 62
        Lap 2: 59
        ```
    ''', ['py.param', 'py.def', 'py.str', 'py.concat', 'py.print', 'py.string'], [
        bwalk('Start defining `report` with two parameters: `lap` and `time`', 'Each call will pass a lap number and a time.',
              'Parameters go inside the brackets, separated by a comma.', 'def report(lap, time):', '',
              [pattern('def report(lap, time):', r'(?m)^def\s+report\(\s*lap\s*,\s*time\s*\)\s*:\s*$', 'Write `def report(lap, time):`.')], DEF),
        bwalk('In the body, show `Lap `, the lap, `: ` and the time', 'Numbers must become text before joining.', 'Use `str()` on both numbers and join with `+`.',
              '    print("Lap " + str(lap) + ": " + str(time))', '',
              [pattern('body prints the report', r'(?m)^    print\(\s*"Lap "\s*\+\s*str\(\s*lap\s*\)\s*\+\s*": "\s*\+\s*str\(\s*time\s*\)\s*\)', 'Write `    print("Lap " + str(lap) + ": " + str(time))`.')]),
        bwalk('Call `report` with `1` and `62`', 'The first lap.', 'Name, then the two values in brackets.', 'report(1, 62)', '', [out('lap 1', 'Lap 1: 62')]),
        bwalk('Call `report` with `2` and `59`', 'The second lap.', 'Same shape.', 'report(2, 59)', '', [out('both laps', 'Lap 1: 62\nLap 2: 59')]),
    ]),
    assignment('Fuel report', '''
        Define a function `fuel(car, litres)` that shows `car` followed by `: ` and `litres`. Call it with `"RX-7"` and `40`, then with `"S13"` and `55`.
    ''', ['Shows `RX-7: 40` then `S13: 55`', 'Defines `fuel` with two parameters'],
        'def fuel(car, litres):\n    print(car + ": " + str(litres))\nfuel("RX-7", 40)\nfuel("S13", 55)',
        ['py.param', 'py.def', 'py.str', 'py.concat', 'py.print', 'py.string'],
        [out('Shows `RX-7: 40` then `S13: 55`', 'RX-7: 40\nS13: 55'),
         pattern('Defines `fuel` with two parameters', r'(?m)^def\s+fuel\(\s*\w+\s*,\s*\w+\s*\)\s*:', 'Define it as `def fuel(car, litres):`.')],
        ['`litres` is a number, so use `str(litres)` when joining.']),
], [('Parameter vs argument?', 'Parameter: the name in `def`. Argument: the value passed in the call.')])

# ---------------------------------------------------------------- 3
lesson(3, 'return: giving a value back', 18, ['py.return'], [
    teach('Functions that answer', '''
        So far our functions printed things. Often you want a function to **give back** a value you can store or use. That's `return`:

        ```python
        def double(n):
            return n * 2

        x = double(5)   # x is 10
        ```

        The call `double(5)` is **replaced by** the returned value, like `len(cars)` is replaced by a number.
    '''),
    read('Using a returned value', [
        line('def double(n):', 'Defines `double`.'),
        line('    return n * 2', 'Sends `n * 2` back to whoever called it.'),
        line('x = double(5)', '`double(5)` gives back 10, which is stored in `x`.'),
        line('print(x + 1)', 'We can do more maths with it.', ('What does this show?', ['`10`', '`11`', '`6`'], 1, 'x is 10, so 10 + 1 = **11**.')),
    ], output='11'),
    teach('return vs print', '''
        `print` **shows** a value on screen; the program can't use it afterwards. `return` **hands** the value back to the code, which can store it, compare it, or print it.

        `return` also **ends** the function immediately. Any lines after it in the body don't run.
    '''),
    read('return ends the function', [
        line('def check(speed):', 'Defines `check`.'),
        line('    if speed > 100:', 'A decision inside a function.'),
        line('        return "Too fast"', 'If True, hands back "Too fast" and stops here.'),
        line('    return "OK"', 'Only reached when the check was False.'),
        line('print(check(120))', 'Prints whatever comes back.', ('What does this show?', ['`Too fast`', '`OK`', 'Both'], 0, '120 > 100, so the first `return` runs and the function ends.')),
    ], output='Too fast'),
    quiz(
        ('What does `return` do?', ['Shows a value', 'Hands a value back to the caller', 'Restarts the function'], 1, 'The call is replaced by the returned value.'),
        ('What does this show?', ['`7`', '`14`', 'Nothing'], 1, '`f(7)` returns 14.', 'def f(n):\n    return n * 2\nprint(f(7))'),
        ('What happens to lines after `return` in the same body?', ['They run', 'They are skipped'], 1, '`return` ends the function.'),
    ),
    typealong('Fuel needed', '''
        We'll write a function that **returns** the fuel needed for a number of laps, then use the result:

        ```
        30
        45
        ```
    ''', ['py.return', 'py.param', 'py.def', 'py.variable', 'py.math', 'py.print'], [
        bwalk('Start defining `fuel_for` with one parameter, `laps`', 'The input is a number of laps.', '`def`, name, parameter, colon.', 'def fuel_for(laps):', '',
              [pattern('def fuel_for(laps):', r'(?m)^def\s+fuel_for\(\s*laps\s*\)\s*:\s*$', 'Write `def fuel_for(laps):`.')], DEF),
        bwalk('In the body, return `laps` times `3`', 'Each lap uses 3 litres; we hand the answer back instead of printing it.', '`return`, then the maths.', '    return laps * 3',
              '', [probe('fuel_for(10) gives 30', 'fuel_for(10)', '30', 'The body should be `    return laps * 3`.')],
              [mistake(r'print\(\s*laps', 'Printing shows the value but doesn\'t hand it back. Use `return`.')]),
        bwalk('Store `fuel_for(10)` in `short_race`', 'The call is replaced by its returned value.', 'A normal variable line.', 'short_race = fuel_for(10)', '',
              [probe('short_race is 30', 'short_race', '30', 'Write `short_race = fuel_for(10)`.')]),
        bwalk('Show `short_race`', '', 'Print it.', 'print(short_race)', '', [out('shows 30', '30')]),
        bwalk('Show `fuel_for(15)` directly', 'You can also print a call\'s result without storing it.', 'Put the call inside `print( )`.', 'print(fuel_for(15))', '',
              [out('30 then 45', '30\n45')]),
    ]),
    assignment('Area', '''
        Define a function `area(w, h)` that **returns** `w` times `h`. Store `area(3, 4)` in `a` and show `a`. Then show `area(5, 5)` directly.
    ''', ['Shows `12` then `25`', '`area` returns the value (not prints it)'],
        'def area(w, h):\n    return w * h\na = area(3, 4)\nprint(a)\nprint(area(5, 5))', ['py.return', 'py.param', 'py.def', 'py.variable', 'py.math', 'py.print'],
        [out('Shows `12` then `25`', '12\n25'), probe('`area` returns the value (not prints it)', 'area(2, 6)', '12', 'Use `return w * h` in the body.')],
        ['The body is one `return` line.', 'Store the call\'s result, or put it straight in `print()`.']),
], [('print vs return?', 'print shows; return hands the value back to the code.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Default values and keyword arguments', 15, ['py.default'], [
    teach('Parameters with defaults', '''
        A parameter can have a **default value**, used when the call leaves it out:

        ```python
        def greet(name, greeting="Hello"):
            print(greeting + ", " + name)

        greet("Ava")            # Hello, Ava
        greet("Ava", "Hey")     # Hey, Ava
        ```

        Parameters with defaults must come **after** the ones without.
    '''),
    read('Using and overriding a default', [
        line('def tax(price, rate=8):', '`rate` is 8 unless the call gives another value.'),
        line('    return price * rate // 100', '`//` divides and drops the remainder (whole-number division).'),
        line('print(tax(200))', 'No rate given, so 8 is used: 200 × 8 // 100.', ('What does this show?', ['`16`', '`200`', 'An error'], 0, '1600 // 100 = 16.')),
        line('print(tax(200, 10))', 'Rate given as 10.', ('What does this show?', ['`16`', '`20`'], 1, '2000 // 100 = 20.')),
    ], output='16\n20'),
    teach('Naming arguments in the call', '''
        You can name arguments in the call: `tax(price=200, rate=10)`. These are **keyword arguments**.

        Named arguments can come in any order, and make calls easier to read:

        ```python
        tax(rate=10, price=200)   # same as tax(200, 10)
        ```
    '''),
    read('Keyword arguments', [
        line('def label(text, upper=False):', 'A default of False.'),
        line('    if upper:', 'Checks the boolean directly. `if upper:` means "if upper is True".'),
        line('        return text.upper()', '`.upper()` gives an all-capitals copy of a string.'),
        line('    return text', 'Otherwise unchanged.'),
        line('print(label("rx-7", upper=True))', 'Names the argument.', ('What does this show?', ['`rx-7`', '`RX-7`'], 1, '`upper` is True, so the capital version comes back.')),
    ], output='RX-7'),
    quiz(
        ('In `def f(a, b=2):`, what is `b` when you call `f(5)`?', ['`5`', '`2`', 'An error'], 1, 'Left out, so the default is used.'),
        ('Which call is the same as `f(1, 9)` for `def f(a, b=2)`?', ['`f(b=9, a=1)`', '`f(9, 1)`', '`f(b=1)`'], 0, 'Named arguments can be in any order.'),
    ),
    typealong('Shift light', '''
        We'll write a function that says whether to shift, with a default redline that can be changed:

        ```
        Shift!
        Hold
        Shift!
        ```
    ''', ['py.default', 'py.return', 'py.param', 'py.def', 'py.if', 'py.compare', 'py.print', 'py.string'], [
        bwalk('Start defining `shift` with parameters `rpm` and `redline`, where `redline` defaults to `7000`', 'Most cars share a redline; some need another.',
              'A default is written `name=value` in the brackets.', 'def shift(rpm, redline=7000):', '',
              [pattern('def shift(rpm, redline=7000):', r'(?m)^def\s+shift\(\s*rpm\s*,\s*redline\s*=\s*7000\s*\)\s*:\s*$', 'Write `def shift(rpm, redline=7000):`.')], DEF),
        bwalk('In the body, if `rpm` is **at least** `redline`, return `"Shift!"`', '', 'An indented `if`, then a further-indented `return` (8 spaces).',
              '    if rpm >= redline:\n        return "Shift!"', '',
              [probe('7500 says Shift!', 'shift(7500)', "'Shift!'", 'Inside: `if rpm >= redline:` then `return "Shift!"` indented 8 spaces.')]),
        bwalk('Otherwise return `"Hold"`', 'Reached only when the `if` didn\'t return.', 'Back to 4 spaces.', '    return "Hold"', '',
              [probe('6000 says Hold', 'shift(6000)', "'Hold'", 'Add `    return "Hold"` after the if.')]),
        bwalk('Show `shift(7200)`', 'Uses the default redline.', 'Print the call.', 'print(shift(7200))', '', [out('Shift!', 'Shift!')]),
        bwalk('Show `shift(7200, redline=9000)`', 'A rotary revs higher: pass a different redline by name.', 'Keyword argument in the call.', 'print(shift(7200, redline=9000))', '',
              [out('Shift! Hold', 'Shift!\nHold')]),
        bwalk('Show `shift(9500, redline=9000)`', '', 'Same shape.', 'print(shift(9500, redline=9000))', '', [out('all three', 'Shift!\nHold\nShift!')]),
    ]),
    assignment('Greeting', '''
        Define `greet(name, greeting="Hello")` that **returns** the greeting, `", "`, and the name joined together.

        Show `greet("Ava")`, then `greet("Sam", greeting="Yo")`.
    ''', ['Shows `Hello, Ava` then `Yo, Sam`', '`greeting` defaults to `"Hello"`'],
        'def greet(name, greeting="Hello"):\n    return greeting + ", " + name\nprint(greet("Ava"))\nprint(greet("Sam", greeting="Yo"))',
        ['py.default', 'py.return', 'py.param', 'py.def', 'py.print', 'py.string'],
        [out('Shows `Hello, Ava` then `Yo, Sam`', 'Hello, Ava\nYo, Sam'), probe('`greeting` defaults to `"Hello"`', 'greet("Lee")', "'Hello, Lee'", 'Give `greeting` the default `"Hello"` in the `def` line.')],
        ['Default: `greeting="Hello"` in the def line.', 'Return `greeting + ", " + name`.']),
], [('What is a default value?', 'A value a parameter uses when the call leaves it out.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Scope: inside vs outside', 12, ['py.scope'], [
    teach('Variables made inside stay inside', '''
        A variable created **inside** a function only exists while that function runs. This is called its **scope**.

        ```python
        def make():
            secret = 42

        make()
        print(secret)   # error: name 'secret' is not defined
        ```

        Parameters work the same way: they only exist inside the function. To get a value out, `return` it.
    '''),
    read('Getting a value out', [
        line('def make():', 'Defines `make`.'),
        line('    secret = 42', 'Only exists inside `make`.'),
        line('    return secret', 'Hands the value out.'),
        line('value = make()', 'The outside code stores what came back.'),
        line('print(value)', '', ('What does this show?', ['`42`', 'An error'], 0, 'The value came out through `return`.')),
    ], output='42'),
    teach('Same name, different variable', '''
        A variable inside a function can share a name with one outside. They are **separate**: changing the inside one doesn't touch the outside one.

        Functions *can* read outside variables, but keep things clear: pass values in as parameters and send them out with `return`.
    '''),
    read('Two variables called speed', [
        line('speed = 50', 'Outside `speed`.'),
        line('def boost():', 'Defines `boost`.'),
        line('    speed = 200', 'A **new** inside `speed`; the outside one is untouched.'),
        line('boost()', 'Runs it.'),
        line('print(speed)', 'Which `speed`? The outside one.', ('What does this show?', ['`50`', '`200`'], 0, 'The inside variable disappeared when `boost` finished.')),
    ], output='50'),
    quiz(
        ('Can you use a variable made inside a function after it finishes?', ['Yes', 'No: return it instead'], 1, 'Inside variables only exist during the call.'),
        ('What does this show?', ['`1`', '`5`'], 0, 'The function makes its own `x`; the outside `x` stays 1.', 'x = 1\ndef f():\n    x = 5\nf()\nprint(x)'),
    ),
    typealong('Score keeper', '''
        We'll pass a score into a function, add a bonus inside, and return the result so the outside code can use it:

        ```
        100
        150
        ```
    ''', ['py.scope', 'py.return', 'py.param', 'py.def', 'py.variable', 'py.math', 'py.print'], [
        bwalk('Store `100` in `score`', 'The outside value.', '', 'score = 100', '', [probe('score is 100', 'score', '100', 'Write `score = 100`.')]),
        bwalk('Start defining `add_bonus` with a parameter `points`', 'The score comes in through the parameter.', '', 'def add_bonus(points):', '',
              [pattern('def add_bonus(points):', r'(?m)^def\s+add_bonus\(\s*points\s*\)\s*:\s*$', 'Write `def add_bonus(points):`.')], DEF),
        bwalk('In the body, return `points` plus `50`', 'The new total goes back out through `return`.', '', '    return points + 50', '',
              [probe('add_bonus works', 'add_bonus(10)', '60', 'Write `    return points + 50`.')]),
        bwalk('Store `add_bonus(score)` in `new_score`', 'Only the returned value leaves the function.', '', 'new_score = add_bonus(score)', '',
              [probe('new_score is 150', 'new_score', '150', 'Write `new_score = add_bonus(score)`.')]),
        bwalk('Show `score`, then `new_score`', 'The outside `score` was never changed.', 'Two prints.', 'print(score)\nprint(new_score)', '',
              [out('100 then 150', '100\n150')]),
    ]),
    assignment('Discount', '''
        Store `80` in `price`. Define `discount(amount)` that returns `amount` minus `20`. Store `discount(price)` in `sale`. Show `price`, then `sale`.
    ''', ['Shows `80` then `60`', '`discount` returns the new value'],
        'price = 80\ndef discount(amount):\n    return amount - 20\nsale = discount(price)\nprint(price)\nprint(sale)',
        ['py.scope', 'py.return', 'py.param', 'py.def', 'py.variable', 'py.math', 'py.print'],
        [out('Shows `80` then `60`', '80\n60'), probe('`discount` returns the new value', 'discount(50)', '30', 'The body should `return amount - 20`.')],
        ['The value comes out with `return`.']),
], [('What is scope?', 'Where a variable exists. Inside-function variables vanish when it ends.')])

# ---------------------------------------------------------------- 6
lesson(6, 'lambda: tiny functions', 12, ['py.lambda'], [
    teach('A function in one expression', '''
        For a very small function, `lambda` writes it in one line:

        ```python
        double = lambda n: n * 2
        print(double(4))   # 8
        ```

        `lambda`, the parameters, a colon, then **one expression** whose value is returned automatically. No `def`, no `return`.
    '''),
    read('Same function, two ways', [
        line('def square(n):', 'The normal way...'),
        line('    return n * n', '...returns n times n.'),
        line('square2 = lambda n: n * n', 'The same function as a lambda.'),
        line('print(square(3) == square2(3))', 'Do they give the same answer?', ('What does this show?', ['`True`', '`False`'], 0, 'Both give 9.')),
    ], output='True'),
    teach('Where lambdas shine: sorting', '''
        `sorted(list, key=...)` sorts a list using a function to decide what to compare. A lambda is perfect for the `key`:

        ```python
        cars = [("RX-7", 255), ("S13", 205)]
        by_hp = sorted(cars, key=lambda c: c[1])
        ```

        This sorts by each tuple's index 1 (the hp), lowest first.
    '''),
    read('Sorting by a field', [
        line('cars = [("RX-7", 255), ("S13", 205), ("Supra", 320)]', 'A list of (name, hp) tuples.'),
        line('by_hp = sorted(cars, key=lambda c: c[1])', 'Sorts by hp.'),
        line('print(by_hp[0][0])', 'The first tuple\'s name.', ('What does this show?', ['`RX-7`', '`S13`', '`Supra`'], 1, 'S13 has the lowest hp (205).')),
    ], output='S13'),
    quiz(
        ('What does `f = lambda x: x + 1` then `f(4)` give?', ['`4`', '`5`', '`x + 1`'], 1, 'The expression is returned: 5.'),
        ('Does a lambda need `return`?', ['Yes', 'No: its one expression is returned automatically'], 1, ''),
    ),
    typealong('Sort the leaderboard', '''
        We'll sort lap results from fastest to slowest with a lambda, then show the winner:

        ```
        Sam
        ```
    ''', ['py.lambda', 'py.tuple', 'py.list', 'py.index', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store `[("Ava", 61), ("Sam", 58), ("Lee", 63)]` in `results`', 'Each tuple is (name, lap time).', '', 'results = [("Ava", 61), ("Sam", 58), ("Lee", 63)]', '',
              [probe('results set', 'results', "[('Ava', 61), ('Sam', 58), ('Lee', 63)]", 'Store the three (name, time) tuples in `results`.')]),
        bwalk('Store `results` sorted by lap time in `ranked`', 'Lowest time first = fastest first. The time is at index 1 of each tuple.',
              '`sorted(results, key=lambda r: ...)`.', 'ranked = sorted(results, key=lambda r: r[1])', '',
              [probe('ranked set', 'ranked', "[('Sam', 58), ('Ava', 61), ('Lee', 63)]", 'Write `ranked = sorted(results, key=lambda r: r[1])`.')]),
        bwalk('Show the name of the first entry in `ranked`', 'The first tuple, then its name at index 0.', 'Two indexes in a row.', 'print(ranked[0][0])', '',
              [out('shows Sam', 'Sam')]),
    ]),
    assignment('Cheapest part', '''
        Store `[("turbo", 900), ("seat", 300), ("wheels", 700)]` in `parts`. Sort it by price with a lambda into `cheap`, then show the name of the cheapest part.
    ''', ['Shows `seat`', 'Sorts with a lambda'],
        'parts = [("turbo", 900), ("seat", 300), ("wheels", 700)]\ncheap = sorted(parts, key=lambda p: p[1])\nprint(cheap[0][0])',
        ['py.lambda', 'py.tuple', 'py.list', 'py.index', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `seat`', 'seat'), pattern('Sorts with a lambda', r'sorted\([^)]*key\s*=\s*lambda', 'Use `sorted(..., key=lambda ...)`.')],
        ['The price is at index 1.', 'The cheapest is first: `cheap[0][0]` is its name.']),
], [('What is a lambda?', 'A one-expression function: `lambda x: x * 2`.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Recursion: a function calling itself', 18, ['py.recursion'], [
    teach('Solving a problem with a smaller copy of itself', '''
        A **recursive** function calls itself with a **smaller** version of the problem.

        Countdown from `n`: print `n`, then count down from `n - 1`. Stop when `n` reaches 0.

        ```python
        def countdown(n):
            if n == 0:
                return
            print(n)
            countdown(n - 1)
        ```

        The stopping check is the **base case**. Without it, the function would call itself forever.
    '''),
    read('Following the calls', [
        line('def countdown(n):', 'Defines it.'),
        line('    if n == 0:', 'Base case: stop at 0.'),
        line('        return', 'A bare `return` just ends the function.'),
        line('    print(n)', 'Print this number...'),
        line('    countdown(n - 1)', '...then handle the smaller problem.'),
        line('countdown(3)', 'Calls with 3 → 2 → 1 → 0 (stop).', ('What does the program show?', ['`3` `2` `1`', '`3` `2` `1` `0`', '`1` `2` `3`'], 0, 'At 0 it returns before printing.')),
    ], output='3\n2\n1'),
    teach('Recursion that returns a value', '''
        **Factorial**: 4! = 4 × 3 × 2 × 1. Notice 4! = 4 × 3!, a smaller copy of the same problem.

        ```python
        def fact(n):
            if n == 1:
                return 1
            return n * fact(n - 1)
        ```

        `fact(3)` is `3 * fact(2)` → `3 * 2 * fact(1)` → `3 * 2 * 1` = 6.
    '''),
    read('Factorial', [
        line('def fact(n):', 'Defines it.'),
        line('    if n == 1:', 'Base case.'),
        line('        return 1', '1! is 1.'),
        line('    return n * fact(n - 1)', 'n times the factorial of one less.'),
        line('print(fact(4))', '4 × 3 × 2 × 1.', ('What does this show?', ['`10`', '`24`', '`4`'], 1, '4 × 3 × 2 × 1 = 24.')),
    ], output='24'),
    quiz(
        ('What is the base case?', ['The first call', 'The check that stops the recursion', 'The biggest input'], 1, 'It ends the chain of calls.'),
        ('What happens without a base case?', ['It returns 0', 'It calls itself until Python stops it with an error'], 1, 'RecursionError: maximum recursion depth exceeded.'),
    ),
    typealong('Sum to n', '''
        We'll write a recursive function that adds up 1 + 2 + ... + n. For 4 that's 10:

        ```
        10
        ```
    ''', ['py.recursion', 'py.return', 'py.param', 'py.def', 'py.if', 'py.compare', 'py.math', 'py.print'], [
        bwalk('Start defining `total` with a parameter `n`', '', '', 'def total(n):', '',
              [pattern('def total(n):', r'(?m)^def\s+total\(\s*n\s*\)\s*:\s*$', 'Write `def total(n):`.')], DEF),
        bwalk('Base case: if `n` is `0`, return `0`', 'The sum up to 0 is 0, and this stops the recursion.', '`if`, then an 8-space `return`.',
              '    if n == 0:\n        return 0', '', [probe('total(0) is 0', 'total(0)', '0', 'Add `    if n == 0:` and `        return 0`.')]),
        bwalk('Otherwise return `n` plus `total(n - 1)`', 'The sum to n is n plus the sum to n - 1: the smaller copy.', 'Call `total` inside its own return.',
              '    return n + total(n - 1)', '', [probe('total(4) is 10', 'total(4)', '10', 'Write `    return n + total(n - 1)`.')]),
        bwalk('Show `total(4)`', '', '', 'print(total(4))', '', [out('shows 10', '10')]),
    ]),
    assignment('Power of two', '''
        Write a recursive function `power2(n)` that returns 2 multiplied by itself `n` times. `power2(0)` is `1`; `power2(n)` is `2 * power2(n - 1)`.

        Show `power2(5)`.
    ''', ['Shows `32`', 'Is recursive (calls itself)', 'power2(0) returns 1'],
        'def power2(n):\n    if n == 0:\n        return 1\n    return 2 * power2(n - 1)\nprint(power2(5))',
        ['py.recursion', 'py.return', 'py.param', 'py.def', 'py.if', 'py.compare', 'py.math', 'py.print'],
        [out('Shows `32`', '32'), pattern('Is recursive (calls itself)', r'return[^\n]*power2\(', 'Return a value that calls `power2(n - 1)`.'),
         probe('power2(0) returns 1', 'power2(0)', '1', 'Base case: if `n == 0`, return 1.')],
        ['Base case first: `if n == 0: return 1`.', 'Then `return 2 * power2(n - 1)`.']),
], [('What two parts does every recursive function need?', 'A base case that stops, and a call on a smaller problem.')])

# ---------------------------------------------------------------- 8
lesson(8, 'Closures: functions that remember', 15, ['py.closure'], [
    teach('Functions can make functions', '''
        A function can define another function inside it and **return** it:

        ```python
        def make_adder(amount):
            def add(n):
                return n + amount
            return add

        plus5 = make_adder(5)
        print(plus5(10))   # 15
        ```

        `plus5` is the inner `add` function, and it still **remembers** `amount` was 5. That memory is called a **closure**.
    '''),
    read('Two functions from one maker', [
        line('def multiplier(k):', 'A function that makes functions.'),
        line('    def times(n):', 'The inner function.'),
        line('        return n * k', 'Uses `k` from the outer function.'),
        line('    return times', 'Returns the function itself (no brackets: not calling it).'),
        line('double = multiplier(2)', '`double` remembers k = 2.'),
        line('triple = multiplier(3)', '`triple` remembers k = 3.'),
        line('print(double(10) + triple(10))', '', ('What does this show?', ['`50`', '`20`', '`30`'], 0, '20 + 30 = 50.')),
    ], output='50'),
    teach('Why it matters', '''
        Closures let you build **configured** functions: a tax calculator for each state, a converter for each unit, a shift light for each car's redline.

        Note `return times` has **no** brackets. With brackets, `times()` would *call* it; without, you hand back the function itself.
    '''),
    read('A configured checker', [
        line('def redline_check(limit):', 'Makes a checker for one car.'),
        line('    def check(rpm):', 'The inner function.'),
        line('        return rpm >= limit', 'True when at or over this car\'s limit.'),
        line('    return check', 'Hand back the checker.'),
        line('rotary = redline_check(9000)', 'A checker that remembers 9000.'),
        line('print(rotary(8000))', '', ('What does this show?', ['`True`', '`False`'], 1, '8000 is below 9000.')),
    ], output='False'),
    quiz(
        ('What does a closure remember?', ['Every call it made', 'Values from the function that created it', 'Nothing'], 1, ''),
        ('In `return times`, why no brackets?', ['Typo', 'To return the function itself instead of calling it'], 1, ''),
    ),
    typealong('Unit converter maker', '''
        We'll write a function that makes converters, then build a miles-to-km converter (×1.6):

        ```
        16.0
        ```
    ''', ['py.closure', 'py.def', 'py.param', 'py.return', 'py.variable', 'py.math', 'py.print'], [
        bwalk('Start defining `converter` with a parameter `factor`', 'Each converter remembers its own factor.', '', 'def converter(factor):', '',
              [pattern('def converter(factor):', r'(?m)^def\s+converter\(\s*factor\s*\)\s*:\s*$', 'Write `def converter(factor):`.')], DEF),
        bwalk('Inside it, define `convert(value)` that returns `value * factor`', 'The inner function uses `factor` from the outer one.',
              'A nested `def` (4 spaces) with an 8-space `return`.', '    def convert(value):\n        return value * factor', '',
              [pattern('inner function', r'(?m)^    def\s+convert\(\s*value\s*\)\s*:\s*\n        return\s+value\s*\*\s*factor', 'Indent `def convert(value):` 4 spaces and its return 8.')]),
        bwalk('Return the inner function (without calling it)', 'Hand back `convert` itself.', 'No brackets.', '    return convert', '',
              [probe('converter(2)(3) is 6', 'converter(2)(3)', '6', 'Add `    return convert`, without brackets.')],
              [mistake(r'return\s+convert\(', 'With brackets you call it. Return `convert` with no brackets.')]),
        bwalk('Store `converter(1.6)` in `miles_to_km`', '', '', 'miles_to_km = converter(1.6)', '',
              [probe('miles_to_km works', 'miles_to_km(5)', '8.0', 'Write `miles_to_km = converter(1.6)`.')]),
        bwalk('Show `miles_to_km(10)`', '', '', 'print(miles_to_km(10))', '', [out('16.0', '16.0')]),
    ]),
    assignment('Adder maker', '''
        Define `make_adder(amount)` that returns an inner function `add(n)` which returns `n + amount`.

        Store `make_adder(5)` in `plus5` and show `plus5(10)`.
    ''', ['Shows `15`', '`make_adder` returns a function'],
        'def make_adder(amount):\n    def add(n):\n        return n + amount\n    return add\nplus5 = make_adder(5)\nprint(plus5(10))',
        ['py.closure', 'py.def', 'py.param', 'py.return', 'py.variable', 'py.math', 'py.print'],
        [out('Shows `15`', '15'), probe('`make_adder` returns a function', 'make_adder(100)(1)', '101', 'Return the inner `add` function without calling it.')],
        ['The inner `def` is indented 4 spaces.', 'End the outer function with `return add`.']),
], [('What is a closure?', 'An inner function that remembers values from the function that made it.')])
