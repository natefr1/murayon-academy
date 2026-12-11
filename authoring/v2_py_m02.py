# Python Module 2: control flow. Executed inside v2_python.py (shares its helpers).
MOD[0] = 'py-m02'

CONCEPTS.update({
    'py.bool': 'True and False',
    'py.compare': 'comparing with == != < > <= >=',
    'py.if': 'if: run lines only when something is True',
    'py.else': 'else: what to do otherwise',
    'py.elif': 'elif: checking more than one case',
    'py.logic': 'and / or: combining two checks',
    'py.while': 'while: repeat while something is True',
    'py.counter': 'count = count + 1 (updating a variable from itself)',
    'py.for-range': 'for i in range(...): repeat a set number of times',
})

BLOCK = [
    mistake(r'(?m)^\s*(if|elif|while|for)\b[^:\n]*$|(?m)^\s*else\s*$', 'A line that starts a block (`if`, `elif`, `else`, `while`, `for`) must end with a colon `:`.'),
    mistake(r'(?m)^\s*(if|elif|while)\b[^\n]*[^=!<>]=[^=][^\n]*:', 'Inside a check, use `==` to compare. A single `=` stores a value.'),
    mistake(r'(?m):[ \t]*\n\S', 'The line under a colon must be indented: start it with 4 spaces.'),
    mistake(r'\btrue\b|\bfalse\b', '`True` and `False` start with a capital letter.'),
]

def bwalk(goal, why, hint, code_line, explain, checks, mistakes=()):
    w = walk(goal, why, hint, code_line, explain, checks, mistakes)
    w['mistakes'] = list(mistakes) + BLOCK + QUOTES
    return w

READ_N = lambda: bwalk('Read a whole number from the user into `n`', 'The rest of the program makes a decision about this number.',
                       'Same as Module 1: `input()` reads it, `int( )` makes it a number.', 'n = int(input())',
                       '`n` now holds the number the user typed.', [pattern('reads n', r'n\s*=\s*int\(\s*input\(\s*\)\s*\)', 'Write `n = int(input())`.')])

# ---------------------------------------------------------------- 1
lesson(1, 'True and False', 12, ['py.bool'], [
    teach('Yes or no values', '''
        Programs constantly ask yes-or-no questions: *is the engine on? is the score high enough?*

        Python has two special values for the answers: `True` and `False`. They are called **booleans**.

        ```python
        print(True)
        ```

        This shows **True**. There are no quotes: `True` is not text, it's its own kind of value.
    '''),
    read('Printing booleans', [
        line('print(True)', 'Shows **True**.'),
        line('print(False)', 'Shows **False**.',
             ('What does this show?', ['`False`', '`"False"`', 'Nothing'], 0, 'Booleans print as the word itself, without quotes.')),
    ], output='True\nFalse'),
    teach('Booleans in variables', '''
        You can store a boolean in a variable, just like text or numbers:

        ```python
        engine_on = True
        ```

        Two rules:

        - The capital letter matters. `True` works; `true` is an error.
        - No quotes. `"True"` would be text, not a boolean.
    '''),
    read('Storing a boolean', [
        line('lights_on = False', 'Stores the boolean **False** in `lights_on`.'),
        line('print(lights_on)', 'Shows what `lights_on` holds.',
             ('What does this show?', ['`lights_on`', '`False`', 'An error'], 1, 'No quotes around `lights_on`, so Python shows its value: **False**.')),
    ], output='False'),
    quiz(
        ('Which line stores a boolean?', ['`ready = "True"`', '`ready = True`', '`ready = true`'], 1, '`True` with a capital T and no quotes is a boolean. With quotes it is text; lowercase is an error.'),
        ('How many boolean values are there?', ['Two: True and False', 'Three: True, False and Maybe', 'As many as you want'], 0, 'A boolean is always exactly one of `True` or `False`.'),
    ),
    typealong('Engine status', '''
        We'll store whether the engine is on and show it:

        ```
        True
        ```
    ''', ['py.bool', 'py.variable', 'py.print'], [
        bwalk('Store `True` in a variable called `engine_on`', 'Later lessons use stored booleans to make decisions.',
              'Name, `=`, then the boolean. Capital letter, no quotes.', 'engine_on = True', '`engine_on` holds the boolean **True**.',
              [probe('engine_on holds True', 'engine_on', 'True', 'Create `engine_on` holding `True` (capital T, no quotes).')],
              [mistake(r'engine_on\s*=\s*["\']', 'With quotes it becomes text. Booleans have no quotes.')]),
        bwalk('Show `engine_on`', 'Check what we stored.', 'Print the variable, no quotes.', 'print(engine_on)',
              'Shows **True**.', [out('shows True', 'True')]),
    ]),
    assignment('Door status', '''
        Write a program that:

        1. stores `False` in a variable called `door_open`
        2. shows what `door_open` holds
    ''', ['Stores `False` in `door_open`', 'Shows `False`'],
        'door_open = False\nprint(door_open)', ['py.bool', 'py.variable', 'py.print'],
        [probe('Stores `False` in `door_open`', 'door_open', 'False', 'Create `door_open` holding `False`: capital F, no quotes.'),
         out('Shows `False`', 'False')],
        ['A boolean has a capital first letter and no quotes.', 'Then print the variable.']),
], [('What are the two boolean values?', '`True` and `False` (capitalised, no quotes).')])

# ---------------------------------------------------------------- 2
lesson(2, 'Comparing values', 15, ['py.compare'], [
    teach('Comparisons give True or False', '''
        A **comparison** asks a question about two values and answers with `True` or `False`.

        ```python
        print(5 > 3)
        ```

        *Is 5 greater than 3?* Yes, so this shows **True**.

        | Symbol | Asks |
        |---|---|
        | `>` | greater than? |
        | `<` | less than? |
        | `>=` | greater than or equal? |
        | `<=` | less than or equal? |
    '''),
    read('Asking questions', [
        line('print(5 > 3)', 'Is 5 greater than 3? Yes.'),
        line('print(2 > 9)', 'Is 2 greater than 9?',
             ('What does this show?', ['`True`', '`False`'], 1, '2 is not greater than 9, so the answer is **False**.')),
        line('print(4 <= 4)', 'Is 4 less than **or equal to** 4?',
             ('What does this show?', ['`True`', '`False`'], 0, '4 is equal to 4, and `<=` allows equal, so **True**.')),
    ], output='True\nFalse\nTrue'),
    teach('Equal and not equal', '''
        To ask *are these the same?* use **two** equals signs: `==`.

        To ask *are these different?* use `!=`.

        ```python
        print(3 == 3)   # True
        print(3 != 3)   # False
        ```

        Remember: one `=` **stores** a value. Two `==` **compare**. Mixing them up is one of the most common beginner bugs.
    '''),
    read('Comparing a variable', [
        line('speed = 70', 'Stores 70 in `speed`. One `=`: storing.'),
        line('print(speed == 70)', 'Two `==`: asks whether `speed` is 70.',
             ('What does this show?', ['`True`', '`False`', '`70`'], 0, '`speed` holds 70, so the answer is **True**.')),
        line('print(speed != 70)', '`!=` asks whether `speed` is **not** 70.',
             ('What does this show?', ['`True`', '`False`'], 1, 'It *is* 70, so "not 70" is **False**.')),
    ], output='True\nFalse'),
    quiz(
        ('What does `print(10 >= 12)` show?', ['`True`', '`False`'], 1, '10 is neither greater than nor equal to 12.'),
        ('Which line asks whether `x` is 5?', ['`x = 5`', '`x == 5`', '`x != 5`'], 1, '`==` compares. `=` would store 5 in x.'),
        ('What does this show?', ['`True`', '`False`'], 0, '`a` holds 3, and 3 is less than 8.', 'a = 3\nprint(a < 8)'),
    ),
    typealong('Old enough to drive?', '''
        We'll read an age and show whether it is 16 or more. If the user types **20**, the program shows:

        ```
        True
        ```

        (The checker types the age for you.)
    ''', ['py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.bool'], [
        bwalk('Read a whole number from the user into a variable called `age`', 'We need the age as a number so we can compare it.',
              'Same pattern as `n = int(input())`, with a different name.', 'age = int(input())', '`age` holds the number typed.',
              [probe('age holds the number typed', 'age', '20', 'Store the typed number in `age` with `int(input())`.', stdin='20\n')]),
        bwalk('Show whether `age` is **16 or more**', 'The comparison itself gives the True/False answer, so we can print it directly.',
              'Which symbol means "greater than or equal"?', 'print(age >= 16)',
              'Shows **True** for 20 and **False** for, say, 15.',
              [out('shows True for 20', 'True', stdin='20\n'), out('shows False for 15', 'False', stdin='15\n'), out('shows True for exactly 16', 'True', stdin='16\n')],
              [mistake(r'age\s*>\s*16', '`>` means strictly greater, so 16 itself would give False. "16 or more" is `>=`.')]),
    ]),
    assignment('Lucky number', '''
        Write a program that reads a whole number into a variable called `n` and shows whether it **equals 7**.

        If the user types `7` it shows `True`; for any other number it shows `False`.
    ''', ['Shows `True` when the user types `7`', 'Shows `False` when the user types `3`'],
        'n = int(input())\nprint(n == 7)', ['py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.bool'],
        [out('Shows `True` when the user types `7`', 'True', stdin='7\n'), out('Shows `False` when the user types `3`', 'False', stdin='3\n')],
        ['Read the number with `int(input())`.', 'Comparing for "equals" needs two `=` signs.'],),
], [('`=` vs `==`?', '`=` stores a value; `==` asks whether two values are equal.'), ('What does `!=` mean?', 'Not equal.')])

# ---------------------------------------------------------------- 3
lesson(3, 'if: making a decision', 18, ['py.if'], [
    teach('Run a line only when something is True', '''
        `if` lets your program decide. The lines under it run **only when the check is True**.

        ```python
        if speed > 80:
            print("Slow down")
        ```

        Three parts:

        1. `if`, then a check (a comparison).
        2. A **colon** `:` at the end.
        3. The lines that belong to the `if`, **indented by 4 spaces**.
    '''),
    read('When the check is True', [
        line('speed = 90', 'Stores 90.'),
        line('if speed > 80:', 'Asks: is 90 greater than 80? **True**, so the indented line below will run.'),
        line('    print("Slow down")', 'Indented, so it belongs to the `if`. It runs because the check was True.'),
        line('print("Done")', 'Not indented, so it is **not** part of the `if`. It always runs.',
             ('What does the whole program show?', ['`Slow down` then `Done`', 'Only `Done`', 'Only `Slow down`'], 0, 'The check is True, so both lines print.')),
    ], output='Slow down\nDone'),
    teach('Indentation decides what belongs', '''
        Python uses **indentation** (the spaces at the start of a line) to know which lines are inside the `if`.

        - Indented under the `if`: runs only when the check is True.
        - Back at the left edge: runs no matter what.

        When the check is **False**, Python skips the indented lines and carries on below them.
    '''),
    read('When the check is False', [
        line('speed = 50', 'Stores 50 this time.'),
        line('if speed > 80:', 'Is 50 greater than 80? **False**.'),
        line('    print("Slow down")', 'Skipped, because the check was False.'),
        line('print("Done")', 'Not indented, so it runs anyway.',
             ('What does the whole program show?', ['`Slow down` then `Done`', 'Only `Done`', 'Nothing'], 1, 'The indented line is skipped; only **Done** prints.')),
    ], output='Done'),
    quiz(
        ('What must the end of an `if` line have?', ['A semicolon `;`', 'A colon `:`', 'Nothing'], 1, 'Every `if` line ends with a colon.'),
        ('What does this show?', ['`Big` then `End`', 'Only `End`', 'Only `Big`'], 1, '3 > 10 is False, so the indented line is skipped.', 'x = 3\nif x > 10:\n    print("Big")\nprint("End")'),
        ('How does Python know a line belongs to an `if`?', ['It is indented under it', 'It has quotes', 'It comes right after it, indented or not'], 0, 'Indentation (4 spaces) marks the lines inside the `if`.'),
    ),
    typealong('Big number detector', '''
        We'll read a number. If it is over 100 we show **Big number**. Either way we finish with **Checked**.

        For **150** the program shows:

        ```
        Big number
        Checked
        ```
    ''', ['py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'], [
        READ_N(),
        bwalk('Start an `if` that checks whether `n` is **greater than 100**', 'This is the question the program asks before deciding.',
              '`if`, the comparison, then the colon.', 'if n > 100:',
              'Python will now expect indented lines underneath. (Running it right now gives an error until we add one.)',
              [pattern('if n > 100:', r'(?m)^if\s+n\s*>\s*100\s*:\s*$', 'Write `if n > 100:` and remember the colon.')]),
        bwalk('Inside the `if`, show **Big number**', 'This line should only run for big numbers, so it goes inside the `if`.',
              'Start the line with 4 spaces so it belongs to the `if`.', '    print("Big number")',
              'Indented, so it runs only when `n > 100` is True.',
              [out('shows Big number for 150', 'Big number', stdin='150\n'), out('shows nothing for 5', '', stdin='5\n')]),
        bwalk('After the `if` (not indented), show **Checked**', 'This should run every time, so it goes back to the left edge.',
              'No spaces at the start of this line.', 'print("Checked")', 'Runs for every number.',
              [out('150 gives Big number then Checked', 'Big number\nChecked', stdin='150\n'), out('5 gives only Checked', 'Checked', stdin='5\n')],
              [mistake(r'(?m)^\s+print\("Checked"\)', 'This line is indented, so it only runs for big numbers. Remove the spaces in front of it.')]),
    ]),
    assignment('Speed warning', '''
        Write a program that reads a whole number into `speed`.

        - If `speed` is **greater than 65**, show `Too fast`.
        - After that (always), show `Drive safe`.
    ''', ['Shows `Too fast` then `Drive safe` when the user types `80`', 'Shows only `Drive safe` when the user types `50`'],
        'speed = int(input())\nif speed > 65:\n    print("Too fast")\nprint("Drive safe")',
        ['py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `Too fast` then `Drive safe` when the user types `80`', 'Too fast\nDrive safe', stdin='80\n'),
         out('Shows only `Drive safe` when the user types `50`', 'Drive safe', stdin='50\n')],
        ['`if speed > 65:` with a colon, then an indented print.', 'The last print is not indented so it always runs.']),
], [('What three things does an `if` need?', '`if`, a check ending in `:`, and indented lines under it.')])

# ---------------------------------------------------------------- 4
lesson(4, 'else: the other option', 15, ['py.else'], [
    teach('Doing something when the check is False', '''
        `if` runs lines when a check is True. `else` gives the lines to run **when it is False**.

        ```python
        if score >= 50:
            print("Pass")
        else:
            print("Try again")
        ```

        Exactly **one** of the two runs, never both. `else` has no check of its own, but it still ends with a colon and its lines are indented.
    '''),
    read('The True path', [
        line('score = 72', 'Stores 72.'),
        line('if score >= 50:', 'Is 72 >= 50? **True**.'),
        line('    print("Pass")', 'Runs, because the check was True.'),
        line('else:', 'Only used when the check is False, so Python skips the `else` part.'),
        line('    print("Try again")', 'Skipped.',
             ('What does the program show?', ['`Pass`', '`Try again`', 'Both'], 0, 'True means the `if` part runs and the `else` part is skipped.')),
    ], output='Pass'),
    teach('The False path', '''
        When the check is False, Python skips the `if` lines and runs the `else` lines instead.

        Notice how `else:` lines up with `if` (no indentation), and its lines are indented by 4 spaces, the same as the `if` lines.
    '''),
    read('The False path', [
        line('score = 30', 'Stores 30.'),
        line('if score >= 50:', 'Is 30 >= 50? **False**.'),
        line('    print("Pass")', 'Skipped.'),
        line('else:', 'The check was False, so the `else` part runs.'),
        line('    print("Try again")', 'Runs.',
             ('What does the program show?', ['`Pass`', '`Try again`', 'Both'], 1, 'False means the `else` part runs.')),
    ], output='Try again'),
    quiz(
        ('How many of the `if` / `else` parts run?', ['Both', 'Exactly one', 'Sometimes none'], 1, 'Either the check is True (if part) or False (else part).'),
        ('What does this show?', ['`Even`', '`Odd`'], 1, '3 == 4 is False, so the `else` part runs.', 'n = 3\nif n == 4:\n    print("Even")\nelse:\n    print("Odd")'),
        ('Which is written correctly?', ['`else n < 5:`', '`else:`', '`else`'], 1, '`else` has no check, but it still needs the colon.'),
    ),
    typealong('Pass or try again', '''
        We'll read a score. 50 or more shows **Pass**; anything else shows **Try again**.
    ''', ['py.else', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Read a whole number from the user into `score`', 'The decision is about this score.',
              '`int(input())`, stored in `score`.', 'score = int(input())', '`score` holds the number typed.',
              [pattern('reads score', r'score\s*=\s*int\(\s*input\(\s*\)\s*\)', 'Write `score = int(input())`.')]),
        bwalk('Start an `if` checking whether `score` is **50 or more**', '"50 or more" includes 50 itself.',
              'Which comparison includes equal? End with a colon.', 'if score >= 50:', 'The check that picks the path.',
              [pattern('if score >= 50:', r'(?m)^if\s+score\s*>=\s*50\s*:\s*$', 'Write `if score >= 50:`.')]),
        bwalk('Inside the `if`, show **Pass**', 'Runs only for 50 or more.', '4 spaces first.', '    print("Pass")',
              'The True path.', [out('shows Pass for 72', 'Pass', stdin='72\n')]),
        bwalk('Add `else:` lined up with the `if`', 'Everything that is not 50 or more goes here.',
              'No spaces in front; still needs a colon.', 'else:', 'Python now expects the indented False path.',
              [pattern('else:', r'(?m)^else\s*:\s*$', 'Write `else:` at the left edge.')]),
        bwalk('Inside the `else`, show **Try again**', 'Runs only when the check was False.', '4 spaces first.', '    print("Try again")',
              'The False path.', [out('72 shows Pass', 'Pass', stdin='72\n'), out('30 shows Try again', 'Try again', stdin='30\n'), out('50 shows Pass', 'Pass', stdin='50\n')]),
    ]),
    assignment('Hot or not', '''
        Write a program that reads a whole number into `temp`.

        - If `temp` is **greater than 30**, show `Hot`.
        - Otherwise show `Not hot`.
    ''', ['Shows `Hot` when the user types `35`', 'Shows `Not hot` when the user types `20`', 'Shows `Not hot` when the user types `30`'],
        'temp = int(input())\nif temp > 30:\n    print("Hot")\nelse:\n    print("Not hot")',
        ['py.else', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `Hot` when the user types `35`', 'Hot', stdin='35\n'), out('Shows `Not hot` when the user types `20`', 'Not hot', stdin='20\n'),
         out('Shows `Not hot` when the user types `30`', 'Not hot', stdin='30\n')],
        ['"Greater than 30" is `>` (30 itself is not hot).', '`else:` lines up with `if`; both prints are indented.']),
], [('When does the `else` part run?', 'When the `if` check is False.')])

# ---------------------------------------------------------------- 5
lesson(5, 'elif: more than two options', 18, ['py.elif'], [
    teach('Checking several cases', '''
        Sometimes there are more than two options. `elif` (short for *else if*) adds another check:

        ```python
        if speed > 100:
            print("Too fast")
        elif speed > 60:
            print("Cruising")
        else:
            print("Slow")
        ```

        Python checks **from the top down** and runs the **first** part whose check is True. The `else` catches everything left over.
    '''),
    read('Top-down checking', [
        line('speed = 80', 'Stores 80.'),
        line('if speed > 100:', 'Is 80 > 100? **False**, so move on to the next check.'),
        line('    print("Too fast")', 'Skipped.'),
        line('elif speed > 60:', 'Is 80 > 60? **True**: this is the first True check.'),
        line('    print("Cruising")', 'Runs.'),
        line('else:', 'A check already matched, so the `else` is skipped.'),
        line('    print("Slow")', 'Skipped.',
             ('What does the program show?', ['`Too fast`', '`Cruising`', '`Slow`'], 1, 'The first True check is `speed > 60`, so only **Cruising** prints.')),
    ], output='Cruising'),
    teach('Only the first match runs', '''
        Even if several checks would be True, Python stops at the **first** one that is.

        For `speed = 120`: `speed > 100` is True, so **Too fast** prints and the `elif` is never looked at, even though 120 > 60 too.

        That's why the order of the checks matters: put the most specific (highest) one first.
    '''),
    read('When the first check matches', [
        line('speed = 120', 'Stores 120.'),
        line('if speed > 100:', 'Is 120 > 100? **True**.'),
        line('    print("Too fast")', 'Runs.'),
        line('elif speed > 60:', 'Never checked: a match was already found.'),
        line('    print("Cruising")', 'Skipped.',
             ('What does the program show?', ['`Too fast`', '`Too fast` then `Cruising`', '`Cruising`'], 0, 'Only the first matching part runs.')),
    ], output='Too fast'),
    quiz(
        ('What does `elif` stand for?', ['else if', 'end if', 'every if'], 0, 'It means "else, if this other check is True".'),
        ('What does this show?', ['`A`', '`B`', '`C`'], 1, '5 > 8 is False, 5 > 2 is True, so **B**.', 'x = 5\nif x > 8:\n    print("A")\nelif x > 2:\n    print("B")\nelse:\n    print("C")'),
        ('With `x = 1`, what does the program above show?', ['`A`', '`B`', '`C`'], 2, 'Both checks are False, so the `else` runs.'),
    ),
    typealong('Speed zones', '''
        We'll read a speed and put it in one of three zones: **Too fast** (over 100), **Cruising** (over 60), or **Slow**.
    ''', ['py.elif', 'py.else', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Read a whole number from the user into `speed`', 'The zone depends on this number.', '`int(input())`.', 'speed = int(input())',
              '`speed` holds the number typed.', [pattern('reads speed', r'speed\s*=\s*int\(\s*input\(\s*\)\s*\)', 'Write `speed = int(input())`.')]),
        bwalk('Start with the highest zone: `if` speed is **greater than 100**', 'Highest first, because only the first match runs.',
              '`if`, comparison, colon.', 'if speed > 100:', 'The first check.',
              [pattern('if speed > 100:', r'(?m)^if\s+speed\s*>\s*100\s*:\s*$', 'Write `if speed > 100:`.')]),
        bwalk('Inside it, show **Too fast**', 'The first zone\'s message.', '4 spaces first.', '    print("Too fast")', 'Runs above 100.',
              [out('120 shows Too fast', 'Too fast', stdin='120\n')]),
        bwalk('Add an `elif` for speed **greater than 60**', 'Only reached when the first check was False.',
              '`elif` lines up with `if` and needs its own check and colon.', 'elif speed > 60:', 'The second check.',
              [pattern('elif speed > 60:', r'(?m)^elif\s+speed\s*>\s*60\s*:\s*$', 'Write `elif speed > 60:` at the left edge.')]),
        bwalk('Inside it, show **Cruising**', 'The middle zone.', '4 spaces first.', '    print("Cruising")', 'Runs from 61 to 100.',
              [out('80 shows Cruising', 'Cruising', stdin='80\n'), out('120 still shows Too fast', 'Too fast', stdin='120\n')]),
        bwalk('Add `else:`', 'Everything left over (60 or less).', 'Left edge, colon, no check.', 'else:', 'The catch-all.',
              [pattern('else:', r'(?m)^else\s*:\s*$', 'Write `else:` at the left edge.')]),
        bwalk('Inside it, show **Slow**', 'The last zone.', '4 spaces first.', '    print("Slow")', 'Runs for 60 or less.',
              [out('120 Too fast', 'Too fast', stdin='120\n'), out('80 Cruising', 'Cruising', stdin='80\n'), out('40 Slow', 'Slow', stdin='40\n')]),
    ]),
    assignment('Positive, negative or zero', '''
        Write a program that reads a whole number into `n` and shows:

        - `Positive` if `n` is greater than 0
        - `Negative` if `n` is less than 0
        - `Zero` otherwise
    ''', ['Shows `Positive` for `5`', 'Shows `Negative` for `-3`', 'Shows `Zero` for `0`'],
        'n = int(input())\nif n > 0:\n    print("Positive")\nelif n < 0:\n    print("Negative")\nelse:\n    print("Zero")',
        ['py.elif', 'py.else', 'py.if', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `Positive` for `5`', 'Positive', stdin='5\n'), out('Shows `Negative` for `-3`', 'Negative', stdin='-3\n'), out('Shows `Zero` for `0`', 'Zero', stdin='0\n')],
        ['`if`, then `elif`, then `else`, each lined up at the left edge.', 'Each print is indented under its check.']),
], [('If two checks are True, which part runs?', 'Only the first one, from the top.')])

# ---------------------------------------------------------------- 6
lesson(6, 'and / or: combining checks', 15, ['py.logic'], [
    teach('Two checks at once', '''
        `and` joins two checks: the result is True only when **both** are True.

        ```python
        age >= 13 and age <= 19
        ```

        *Is age at least 13 **and** at most 19?* That's how you ask "is this a teenager?".

        | left | right | `and` |
        |---|---|---|
        | True | True | **True** |
        | True | False | False |
        | False | True | False |
        | False | False | False |
    '''),
    read('Using and', [
        line('age = 16', 'Stores 16.'),
        line('print(age >= 13 and age <= 19)', 'Both checks: 16 >= 13 is True, 16 <= 19 is True.',
             ('What does this show?', ['`True`', '`False`'], 0, 'Both sides are True, so `and` gives **True**.')),
        line('print(age >= 18 and age <= 25)', '16 >= 18 is False.',
             ('What does this show?', ['`True`', '`False`'], 1, 'One side is False, so `and` gives **False**.')),
    ], output='True\nFalse'),
    teach('or: at least one', '''
        `or` is True when **at least one** of the checks is True.

        ```python
        day == 6 or day == 7
        ```

        *Is it day 6 **or** day 7?* True for either weekend day. It's only False when **both** sides are False.
    '''),
    read('Using or', [
        line('day = 7', 'Stores 7.'),
        line('print(day == 6 or day == 7)', 'day == 6 is False, day == 7 is True.',
             ('What does this show?', ['`True`', '`False`'], 0, 'At least one side is True, so `or` gives **True**.')),
        line('print(day == 1 or day == 2)', 'Both sides are False.',
             ('What does this show?', ['`True`', '`False`'], 1, 'Neither is True, so **False**.')),
    ], output='True\nFalse'),
    quiz(
        ('When is `A and B` True?', ['When either is True', 'Only when both are True', 'Never'], 1, '`and` needs both.'),
        ('When is `A or B` False?', ['When both are False', 'When one is False', 'Never'], 0, '`or` is only False when neither is True.'),
        ('What does this show?', ['`True`', '`False`'], 0, '5 > 1 is True, so `or` is True already.', 'x = 5\nprint(x > 1 or x > 100)'),
    ),
    typealong('Teen check', '''
        We'll read an age and show **Teen** for 13 to 19, otherwise **Not a teen**.
    ''', ['py.logic', 'py.if', 'py.else', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Read a whole number from the user into `age`', 'The check is about this number.', '`int(input())`.', 'age = int(input())',
              '`age` holds the number.', [pattern('reads age', r'age\s*=\s*int\(\s*input\(\s*\)\s*\)', 'Write `age = int(input())`.')]),
        bwalk('Start an `if` that is True when `age` is **at least 13 and at most 19**', 'Both conditions must hold, so we join them with `and`.',
              'Two comparisons with `and` between them, then a colon.', 'if age >= 13 and age <= 19:', 'True only inside the range 13–19.',
              [pattern('if with and', r'(?m)^if\s+age\s*>=\s*13\s+and\s+age\s*<=\s*19\s*:\s*$', 'Write `if age >= 13 and age <= 19:`.')],
              [mistake(r'\bor\b', '`or` would be True for almost everyone. Both checks must be true, so use `and`.')]),
        bwalk('Inside it, show **Teen**', 'The True path.', '4 spaces.', '    print("Teen")', 'Runs for 13 to 19.',
              [out('16 shows Teen', 'Teen', stdin='16\n')]),
        bwalk('Add `else:`', 'Everyone else.', 'Left edge, colon.', 'else:', 'The False path follows.',
              [pattern('else:', r'(?m)^else\s*:\s*$', 'Write `else:`.')]),
        bwalk('Inside it, show **Not a teen**', 'The False path.', '4 spaces.', '    print("Not a teen")', 'Runs outside 13–19.',
              [out('16 Teen', 'Teen', stdin='16\n'), out('25 Not a teen', 'Not a teen', stdin='25\n'), out('10 Not a teen', 'Not a teen', stdin='10\n'), out('13 Teen', 'Teen', stdin='13\n')]),
    ]),
    assignment('In range', '''
        Write a program that reads a whole number into `n`. Show `In range` if `n` is **at least 1 and at most 10**, otherwise `Out of range`.
    ''', ['Shows `In range` for `5`', 'Shows `In range` for `1` and `10`', 'Shows `Out of range` for `0` and `11`'],
        'n = int(input())\nif n >= 1 and n <= 10:\n    print("In range")\nelse:\n    print("Out of range")',
        ['py.logic', 'py.if', 'py.else', 'py.compare', 'py.input', 'py.int-convert', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `In range` for `5`', 'In range', stdin='5\n'),
         out('Shows `In range` for `1` and `10`', 'In range', stdin='1\n'), out('Shows `In range` for `1` and `10`', 'In range', stdin='10\n'),
         out('Shows `Out of range` for `0` and `11`', 'Out of range', stdin='0\n'), out('Shows `Out of range` for `0` and `11`', 'Out of range', stdin='11\n')],
        ['Two comparisons joined with `and`.', '"At least" is `>=`, "at most" is `<=`.']),
], [('`and` vs `or`?', '`and`: both must be True. `or`: at least one must be True.')])

# ---------------------------------------------------------------- 7
lesson(7, 'while: repeating', 20, ['py.while', 'py.counter'], [
    teach('Updating a variable from itself', '''
        Before loops, one new trick. This line looks odd but is very common:

        ```python
        count = count + 1
        ```

        Python works out the **right side first** (`count + 1`), then stores the result back in `count`. If `count` was 1, it is now 2.

        It's "changing a variable" from Module 1, using its own old value.
    '''),
    read('Counting up by hand', [
        line('count = 1', 'Stores 1.'),
        line('count = count + 1', 'Right side first: 1 + 1 is 2. Then 2 is stored in `count`.'),
        line('count = count + 1', 'Again: 2 + 1 is 3, stored in `count`.'),
        line('print(count)', 'Shows what `count` holds now.',
             ('What does this show?', ['`1`', '`2`', '`3`'], 2, 'It went 1 → 2 → 3.')),
    ], output='3'),
    teach('while repeats', '''
        `while` repeats its indented lines **as long as** its check is True:

        ```python
        count = 1
        while count <= 3:
            print(count)
            count = count + 1
        ```

        Each time round, Python checks again. When the check becomes False, the loop ends.

        **Important:** something inside the loop must change, or the check stays True forever and the program never stops.
    '''),
    read('A loop, step by step', [
        line('count = 1', 'Start at 1.'),
        line('while count <= 3:', 'Checked before every round: 1 <= 3, 2 <= 3, 3 <= 3 are True; then 4 <= 3 is False and the loop ends.'),
        line('    print(count)', 'Shows the current value each round.'),
        line('    count = count + 1', 'Adds 1 each round. Without this, `count` stays 1 forever.',
             ('What does the whole program show?', ['`1` `2` `3` on separate lines', '`1` `2` `3` `4`', '`1` forever'], 0,
              'It prints 1, 2, 3; when `count` reaches 4 the check is False and it stops.')),
    ], output='1\n2\n3'),
    quiz(
        ('After `x = 5` then `x = x + 1`, what is `x`?', ['`5`', '`6`', '`51`'], 1, 'Right side first: 5 + 1 = 6.'),
        ('What does this show?', ['`2` `1`', '`2` `1` `0`', '`1` `2`'], 0, '2 > 0 True → print 2; 1 > 0 True → print 1; 0 > 0 False → stop.', 'n = 2\nwhile n > 0:\n    print(n)\n    n = n - 1'),
        ('Why must something change inside a while loop?', ['To make it faster', 'Otherwise the check never becomes False and it never stops', 'It doesn\'t have to'], 1, 'An unchanged check repeats forever.'),
    ),
    typealong('Countdown', '''
        We'll write a launch countdown:

        ```
        3
        2
        1
        Go!
        ```
    ''', ['py.while', 'py.counter', 'py.compare', 'py.variable', 'py.int', 'py.math', 'py.print', 'py.string'], [
        bwalk('Store the number **3** in `n`', 'The countdown starts at 3.', 'A number, no quotes.', 'n = 3', '`n` holds 3.',
              [probe('n holds 3', 'n', '3', 'Create `n` holding the number 3.')]),
        bwalk('Start a `while` loop that runs while `n` is **greater than 0**', 'We keep counting down until we pass 1.',
              '`while`, a comparison, a colon.', 'while n > 0:', 'Python repeats the indented lines while this is True.',
              [pattern('while n > 0:', r'(?m)^while\s+n\s*>\s*0\s*:\s*$', 'Write `while n > 0:`.')]),
        bwalk('Inside the loop, show `n`', 'Each round shows the current number.', '4 spaces, then print the variable.', '    print(n)',
              'Shows the number each round. **Don\'t run yet:** `n` never changes, so the loop would never stop. The next line fixes that.',
              [pattern('prints n in the loop', r'(?m)^    print\(\s*n\s*\)\s*$', 'Indent 4 spaces and write `print(n)`.')]),
        bwalk('Inside the loop, make `n` **one smaller**', 'This is what eventually makes `n > 0` False and ends the loop.',
              'Like `count = count + 1`, but subtract.', '    n = n - 1', 'Now the loop runs 3 times and stops.',
              [out('counts 3 2 1', '3\n2\n1')], [mistake(r'(?m)^n\s*=\s*n\s*-\s*1', 'This line must be indented 4 spaces so it is inside the loop.')]),
        bwalk('After the loop (not indented), show **Go!**', 'Runs once, after the loop ends.', 'Left edge.', 'print("Go!")',
              'Prints after the countdown.', [out('3 2 1 Go!', '3\n2\n1\nGo!')],
              [mistake(r'(?m)^\s+print\("Go!"\)', 'Indented, it would print every round. Move it to the left edge.')]),
    ]),
    assignment('Count to five', '''
        Using a `while` loop, show the numbers `1` to `5`, each on its own line.
    ''', ['Shows 1 to 5 on separate lines', 'Uses a `while` loop'],
        'count = 1\nwhile count <= 5:\n    print(count)\n    count = count + 1',
        ['py.while', 'py.counter', 'py.compare', 'py.variable', 'py.int', 'py.math', 'py.print'],
        [out('Shows 1 to 5 on separate lines', '1\n2\n3\n4\n5'), pattern('Uses a `while` loop', r'\bwhile\b', 'Use a `while` loop.')],
        ['Start a variable at 1; loop while it is 5 or less.', 'Inside: print it, then add 1 to it.']),
], [('What does `x = x + 1` do?', 'Adds 1 to x: right side first, then stored back.'), ('When does a while loop stop?', 'When its check becomes False.')])

# ---------------------------------------------------------------- 8
lesson(8, 'for and range: repeat a set number of times', 18, ['py.for-range'], [
    teach('Repeating with for', '''
        When you know **how many times** to repeat, `for` with `range` is simpler than `while`:

        ```python
        for i in range(3):
            print(i)
        ```

        `range(3)` gives the numbers **0, 1, 2** (three numbers, starting at 0). Each round, `i` holds the next one.

        No counter to update: `for` handles it for you, so it can't loop forever.
    '''),
    read('range(3)', [
        line('for i in range(3):', '`i` will be 0, then 1, then 2.'),
        line('    print(i)', 'Runs once per number.',
             ('What does the program show?', ['`1` `2` `3`', '`0` `1` `2`', '`0` `1` `2` `3`'], 1, '`range(3)` starts at 0 and stops **before** 3.')),
    ], output='0\n1\n2'),
    teach('Choosing the start', '''
        Give `range` two numbers to choose where it starts: `range(start, stop)`.

        ```python
        range(1, 4)   # 1, 2, 3
        ```

        It starts **at** the first number and stops **before** the second. So to count 1 to 5, write `range(1, 6)`.

        You can use `i` in maths inside the loop, like `i * 2`.
    '''),
    read('range(1, 4)', [
        line('for i in range(1, 4):', '`i` will be 1, 2, 3 (stops before 4).'),
        line('    print(i * 10)', 'Shows `i` times 10 each round.',
             ('What does the program show?', ['`10` `20` `30`', '`10` `20` `30` `40`', '`0` `10` `20`'], 0, '`i` is 1, 2, 3, so 10, 20, 30.')),
    ], output='10\n20\n30'),
    quiz(
        ('What numbers does `range(4)` give?', ['1, 2, 3, 4', '0, 1, 2, 3', '0, 1, 2, 3, 4'], 1, 'Starts at 0, stops before 4.'),
        ('What numbers does `range(2, 5)` give?', ['2, 3, 4', '2, 3, 4, 5', '3, 4, 5'], 0, 'Starts at 2, stops before 5.'),
        ('To count 1 to 10, which range?', ['`range(10)`', '`range(1, 10)`', '`range(1, 11)`'], 2, 'Stop is one past the last number you want.'),
    ),
    typealong('Even numbers', '''
        We'll show the first five even numbers:

        ```
        2
        4
        6
        8
        10
        ```
    ''', ['py.for-range', 'py.math', 'py.print'], [
        bwalk('Start a `for` loop where `i` goes from **1 to 5**', 'Five rounds, and `i` doubled gives each even number.',
              'Start at 1; the stop is one past 5. End with a colon.', 'for i in range(1, 6):', '`i` will be 1, 2, 3, 4, 5.',
              [pattern('for i in range(1, 6):', r'(?m)^for\s+i\s+in\s+range\(\s*1\s*,\s*6\s*\)\s*:\s*$', 'Write `for i in range(1, 6):`.')],
              [mistake(r'range\(\s*1\s*,\s*5\s*\)', '`range(1, 5)` stops before 5, so you would only get 4 rounds. Use 6.')]),
        bwalk('Inside the loop, show `i` **times 2**', 'Doubling 1..5 gives 2..10.', '4 spaces, then print the maths.', '    print(i * 2)',
              'Each round prints the next even number.', [out('2 4 6 8 10', '2\n4\n6\n8\n10')]),
    ]),
    assignment('Times three', '''
        Using a `for` loop with `range`, show `3`, `6`, `9`, `12` (the 3 times table from 1 to 4), each on its own line.
    ''', ['Shows 3, 6, 9, 12 on separate lines', 'Uses `for` with `range`'],
        'for i in range(1, 5):\n    print(i * 3)', ['py.for-range', 'py.math', 'py.print'],
        [out('Shows 3, 6, 9, 12 on separate lines', '3\n6\n9\n12'), pattern('Uses `for` with `range`', r'\bfor\b.*\brange\(', 'Use a `for` loop with `range`.')],
        ['`i` should go 1 to 4: what is the stop?', 'Print `i` multiplied by 3.']),
], [('What does `range(1, 4)` give?', '1, 2, 3: starts at the first, stops before the second.')])
