# Foundations Module 3: programming logic.
MOD[0] = 'fnd-m03'

CONCEPTS.update({
    'fnd.booleans': 'True, False and comparisons',
    'fnd.conditions': 'if / elif / else',
    'fnd.loops': 'repetition with while and for',
})

lesson(1, 'True or false', 12, ['fnd.booleans'], [
    teach('Questions with yes/no answers', '''
        Computers make decisions with **booleans**: `True` or `False`. Comparisons produce them:

        | operator | means |
        |---|---|
        | `==` | equal (two `=`!) |
        | `!=` | not equal |
        | `<  >  <=  >=` | less / greater |

        Combine with `and`, `or`, `not`.
    '''),
    sread('Comparisons', [
        line('rpm = 7200', ''),
        line('print(rpm > 7000)', ''),
        line('print(rpm == 7000, rpm != 7000)', '', ('What prints?', ['`False True`', '`True False`'], 0, '')),
    ], output='True\nFalse True'),
    teach('and / or / not', '''
        `a and b` is True only if both are. `a or b` if at least one is. `not a` flips it.
    '''),
    sread('Combining', [
        line('fuel_ok = True', ''),
        line('oil_ok = False', ''),
        line('print(fuel_ok and oil_ok, fuel_ok or oil_ok, not oil_ok)', '', ('What prints?', ['`False True True`', '`True True False`'], 0, '')),
    ], output='False True True'),
    quiz(
        ('Which checks equality?', ['`==`', '`=`'], 0, '`=` stores a value.'),
        ('`True and False` is?', ['False', 'True'], 0, ''),
    ),
    typealong('Ready to race?', '''
        ```
        tyres warm: True
        ready: False
        ```
    ''', ['fnd.booleans'], [
        walk('Compare tyre temperature to 70', '', '', 'tyre_temp = 85\nprint("tyres warm:", tyre_temp >= 70)', '', [out('tyres', 'tyres warm: True')]),
        walk('Ready only if tyres are warm and fuel is over 10', '', '', 'fuel = 6\nprint("ready:", tyre_temp >= 70 and fuel > 10)', '', [out('ready', 'tyres warm: True\nready: False')]),
    ]),
    assignment('Speed check', '''
        With `speed = 65` and `limit = 70`, print whether speed is within the limit: `True`.
    ''', ['Prints `True`'],
        'speed = 65\nlimit = 70\nprint(speed <= limit)', ['fnd.booleans'],
        [out('Prints `True`', 'True')], ['<= means less than or equal.']),
], [('What is a boolean?', 'A value that is either True or False.')])

lesson(2, 'Making decisions', 12, ['fnd.conditions'], [
    teach('if / elif / else', '''
        ```python
        if temp > 105:
            print("overheating")
        elif temp > 95:
            print("warm")
        else:
            print("ok")
        ```

        The colon and the **indentation** (4 spaces) mark which lines belong to each branch. Only the first true branch runs.
    '''),
    sread('Gauge', [
        line('temp = 98', ''),
        line('if temp > 105:', ''),
        line('    print("overheating")', ''),
        line('elif temp > 95:', ''),
        line('    print("warm")', ''),
        line('else:', ''),
        line('    print("ok")', '', ('What prints?', ['`warm`', '`ok`'], 0, '')),
    ], output='warm'),
    teach('Order your checks', '''
        Put the most specific condition first. If `temp > 95` came before `temp > 105`, an overheating engine would only say "warm".
    '''),
    sread('Only one branch', [
        line('score = 92', ''),
        line('if score >= 90:', ''),
        line('    print("A")', ''),
        line('elif score >= 80:', ''),
        line('    print("B")', 'Also true, but skipped: a branch already ran.', ('How many lines print?', ['1', '2'], 0, '')),
    ], output='A'),
    quiz(
        ('What marks the lines inside an if?', ['Indentation', 'Curly braces'], 0, ''),
        ('How many branches of an if/elif/else run?', ['At most one', 'All true ones'], 0, ''),
    ),
    typealong('Shift light', '''
        ```
        7400 rpm: SHIFT
        ```
    ''', ['fnd.conditions', 'fnd.booleans'], [
        walk('Set rpm', '', '', 'rpm = 7400', '', [pattern('rpm', r'rpm\s*=\s*7400', 'Set rpm.')]),
        walk('Print SHIFT above 7000, otherwise ok', '', '', 'if rpm > 7000:\n    print(rpm, "rpm: SHIFT")\nelse:\n    print(rpm, "rpm: ok")', '', [out('shift', '7400 rpm: SHIFT')]),
    ]),
    assignment('Ticket price', '''
        With `age = 12`, print `child` if under 13, `teen` if under 18, else `adult`.
    ''', ['Prints `child`'],
        'age = 12\nif age < 13:\n    print("child")\nelif age < 18:\n    print("teen")\nelse:\n    print("adult")', ['fnd.conditions'],
        [out('Prints `child`', 'child')], ['Check the smallest range first.']),
], [('Why does order matter in if/elif?', 'Only the first true branch runs.')])

lesson(3, 'Repetition', 12, ['fnd.loops'], [
    teach('Doing things many times', '''
        **for** repeats for each item in a sequence:

        ```python
        for lap in range(1, 4):   # 1, 2, 3
            print("lap", lap)
        ```

        **while** repeats as long as a condition is true:

        ```python
        fuel = 3
        while fuel > 0:
            fuel = fuel - 1
        ```

        Make sure a while loop's condition eventually becomes false, or it runs forever.
    '''),
    sread('for', [
        line('for lap in range(1, 4):', ''),
        line('    print("lap", lap)', '', ('How many laps print?', ['3', '4'], 0, 'range stops before 4.')),
    ], output='lap 1\nlap 2\nlap 3'),
    teach('while', '''
        Use `while` when you don't know in advance how many times: "keep going until the tank is empty".
    '''),
    sread('while', [
        line('fuel = 10', ''),
        line('laps = 0', ''),
        line('while fuel >= 4:', ''),
        line('    fuel = fuel - 4', ''),
        line('    laps = laps + 1', ''),
        line('print(laps, "laps,", fuel, "left")', '', ('What prints?', ['`2 laps, 2 left`', '`3 laps, 0 left`'], 0, '')),
    ], output='2 laps, 2 left'),
    quiz(
        ('What does `range(3)` give?', ['0, 1, 2', '1, 2, 3'], 0, ''),
        ('When does a while loop stop?', ['When its condition is False', 'After 10 runs'], 0, ''),
    ),
    typealong('Countdown', '''
        ```
        3
        2
        1
        GO
        ```
    ''', ['fnd.loops'], [
        walk('Start at 3', '', '', 'n = 3', '', [pattern('n', r'n\s*=\s*3', 'Start at 3.')]),
        walk('Count down with while, then print GO', '', '', 'while n > 0:\n    print(n)\n    n = n - 1\nprint("GO")', '', [out('count', '3\n2\n1\nGO')]),
    ]),
    assignment('Times table', '''
        Print the 7 times table from 7×1 to 7×5 as `7 x 1 = 7` … `7 x 5 = 35`.
    ''', ['Prints five lines from `7 x 1 = 7` to `7 x 5 = 35`'],
        'for i in range(1, 6):\n    print("7 x", i, "=", 7 * i)', ['fnd.loops'],
        [out('Prints five lines from `7 x 1 = 7` to `7 x 5 = 35`', '7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35')], ['range(1, 6).']),
], [('for vs while?', 'for loops over a known sequence; while loops until a condition is false.')])
