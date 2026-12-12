# Foundations Module 6: variables.
MOD[0] = 'fnd-m06'

CONCEPTS.update({
    'fnd.assignment': 'assignment and naming',
    'fnd.updating': 'updating variables and counters',
    'fnd.scope': 'scope: where a variable exists',
})

lesson(1, 'Names for values', 12, ['fnd.assignment'], [
    teach('A labelled box', '''
        `speed = 120` stores 120 under the name `speed`. Read `=` as "becomes", not "equals".

        Good names explain themselves: `lap_time`, not `x`. Python style uses `snake_case`. Names can't start with a digit or contain spaces, and are case-sensitive (`Speed` ≠ `speed`).
    '''),
    sread('Assignment', [
        line('lap_time = 61.4', ''),
        line('driver = "Ava"', ''),
        line('print(driver, "ran", lap_time)', '', ('What prints?', ['`Ava ran 61.4`', '`driver ran lap_time`'], 0, '')),
    ], output='Ava ran 61.4'),
    teach('Reassigning', '''
        Assigning again replaces the old value. A variable holds one value at a time.
    '''),
    sread('Replace', [
        line('gear = 2', ''),
        line('gear = 3', ''),
        line('print(gear)', '', ('What prints?', ['`3`', '`2 3`'], 0, '')),
    ], output='3'),
    quiz(
        ('Which is a valid Python name?', ['`top_speed`', '`top speed`'], 0, ''),
        ('Are `Speed` and `speed` the same variable?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Car card', '''
        ```
        Mazda RX-7 (1989)
        ```
    ''', ['fnd.assignment'], [
        walk('Store make, model and year', '', '', 'make = "Mazda"\nmodel = "RX-7"\nyear = 1989', '', [pattern('vars', r'year\s*=\s*1989', 'Store all three.')]),
        walk('Print them on one line', '', '', 'print(make, model, "(" + str(year) + ")")', '', [out('card', 'Mazda RX-7 (1989)')]),
    ]),
    assignment('Rename', '''
        Store `"S13"` in `car`, then reassign it to `"FD3S"` and print it.
    ''', ['Prints `FD3S`'],
        'car = "S13"\ncar = "FD3S"\nprint(car)', ['fnd.assignment'],
        [out('Prints `FD3S`', 'FD3S')], ['The second assignment wins.']),
], [('How should you read `x = 5`?', '"x becomes 5".')])

lesson(2, 'Updating values', 12, ['fnd.updating'], [
    teach('Using the old value', '''
        `laps = laps + 1` reads the old value, adds 1, and stores the result. Python's shortcut is `laps += 1` (also `-=`, `*=`).

        Two classic patterns:
        - **counter**: start at 0, add 1 each time something happens
        - **accumulator**: start at 0, add each value to a total
    '''),
    sread('Counter and accumulator', [
        line('count = 0', ''),
        line('total = 0', ''),
        line('for t in [61, 59, 63]:', ''),
        line('    count += 1', ''),
        line('    total += t', ''),
        line('print(count, total)', '', ('What prints?', ['`3 183`', '`1 63`'], 0, '')),
    ], output='3 183'),
    teach('Tracking a maximum', '''
        Start with the first value and replace it whenever you see something bigger.
    '''),
    sread('Max so far', [
        line('top = 0', ''),
        line('for speed in [140, 182, 175]:', ''),
        line('    if speed > top:', ''),
        line('        top = speed', ''),
        line('print(top)', '', ('What prints?', ['`182`', '`175`'], 0, '')),
    ], output='182'),
    quiz(
        ('What is `x += 2` short for?', ['`x = x + 2`', '`x = 2`'], 0, ''),
        ('What does an accumulator start at for a sum?', ['0', '1'], 0, ''),
    ),
    typealong('Fuel log', '''
        ```
        fills: 3
        litres: 112
        ```
    ''', ['fnd.updating', 'fnd.loops'], [
        walk('Start a counter and an accumulator', '', '', 'fills = 0\nlitres = 0', '', [pattern('start', r'fills\s*=\s*0', 'Start at zero.')]),
        walk('Update both for each fill-up and print', '', '', 'for amount in [40, 35, 37]:\n    fills += 1\n    litres += amount\nprint("fills:", fills)\nprint("litres:", litres)', '', [out('log', 'fills: 3\nlitres: 112')]),
    ]),
    assignment('Product', '''
        Multiply all of `[2, 3, 4]` together with an accumulator starting at 1, and print `24`.
    ''', ['Prints `24`'],
        'product = 1\nfor n in [2, 3, 4]:\n    product *= n\nprint(product)', ['fnd.updating'],
        [out('Prints `24`', '24')], ['Start at 1 for multiplication.']),
], [('What is an accumulator?', 'A variable that collects a running total.')])

lesson(3, 'Scope', 12, ['fnd.scope'], [
    teach('Where a name exists', '''
        A variable created **inside a function** only exists inside it (**local** scope). Variables created at the top level are **global**: visible everywhere in the file.

        Keeping variables local stops different parts of a program from accidentally changing each other's data.
    '''),
    sread('Local stays local', [
        line('def tune():', '`def` makes a function (Module 7 covers them properly).'),
        line('    boost = 15', 'Local to tune.'),
        line('    return boost', ''),
        line('print(tune())', ''),
        line('print("boost" in globals())', 'Is there a global named boost?', ('What prints?', ['`False`', '`True`'], 0, '')),
    ], output='15\nFalse'),
    teach('Same name, different boxes', '''
        A local can have the same name as a global; inside the function, the local wins (it "shadows" the global). The global is unchanged.
    '''),
    sread('Shadowing', [
        line('speed = 50', ''),
        line('def track_day():', ''),
        line('    speed = 200', 'A new local, not the global.'),
        line('    return speed', ''),
        line('print(track_day(), speed)', '', ('What prints?', ['`200 50`', '`200 200`'], 0, '')),
    ], output='200 50'),
    quiz(
        ('Where does a variable made inside a function exist?', ['Only inside that function', 'Everywhere'], 0, ''),
        ('Why prefer local variables?', ['Parts of the program cannot clash', 'They are faster to type'], 0, ''),
    ),
    typealong('Two counters', '''
        ```
        inside: 1
        outside: 0
        ```
    ''', ['fnd.scope', 'fnd.updating'], [
        walk('A global counter at 0', '', '', 'count = 0', '', [pattern('global', r'^count\s*=\s*0', 'Create the global.')]),
        walk('A function with its own local count', '', '', 'def work():\n    count = 0\n    count += 1\n    print("inside:", count)\n\nwork()\nprint("outside:", count)', '', [out('scope', 'inside: 1\noutside: 0')]),
    ]),
    assignment('Return, don\'t share', '''
        Write `def double(n):` that returns `n * 2`, store `double(21)` in a variable, and print it: `42`.
    ''', ['Prints `42`'],
        'def double(n):\n    return n * 2\n\nresult = double(21)\nprint(result)', ['fnd.scope'],
        [out('Prints `42`', '42')], ['Pass values in, return them out.']),
], [('What is shadowing?', 'A local variable with the same name hides a global inside a function.')])
