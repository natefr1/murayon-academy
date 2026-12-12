"""Python Module 1 in lesson format v2: slow, one idea per lesson,
teach -> read -> teach -> read -> quiz -> walkthrough -> assignment.
Assignments use exactly what the lesson (and earlier lessons) taught."""
import json, os, glob, textwrap


ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'academy-content')

def d(s): return textwrap.dedent(s).strip('\n')

CONCEPTS = {
    'py.print': 'print() to show something on screen',
    'py.string': 'strings: text inside quotes',
    'py.comment': '# comments',
    'py.variable': 'variables: name = value',
    'py.reassign': 'changing what a variable holds',
    'py.int': 'whole numbers',
    'py.math': '+ - * / with numbers',
    'py.concat': 'joining strings with +',
    'py.str': 'str() to turn a number into text',
    'py.input': 'input() to read what the user types',
    'py.int-convert': 'int() to turn typed text into a number',
}

def teach(title, body, code=None):
    s = {'type': 'teach', 'title': title, 'body': d(body)}
    if code: s['code'] = d(code)
    return s

def read(title, lines, output=None, intro=None, stdin=None):
    s = {'type': 'read', 'title': title, 'lines': lines}
    if output is not None: s['output'] = output
    if intro: s['intro'] = d(intro)
    if stdin is not None: s['stdin'] = stdin
    return s

def line(code, explain, predict=None):
    l = {'code': code, 'explain': d(explain)}
    if predict: l['predict'] = {'question': predict[0], 'options': predict[1], 'answer': predict[2], 'why': d(predict[3])}
    return l

def quiz(*qs):
    return {'type': 'quiz', 'questions': [dict(q=q[0], options=q[1], answer=q[2], why=d(q[3]), **({'code': d(q[4])} if len(q) > 4 else {})) for q in qs]}

def out(name, expect, stdin=None):
    c = {'kind': 'output', 'name': name, 'expect': expect}
    if stdin is not None: c['stdin'] = stdin
    return c

def probe(name, var, expect, say, stdin=None):
    c = {'kind': 'probe', 'name': name, 'probe': f'print("@@" + repr({var}))', 'expect': expect, 'say': say}
    if stdin is not None: c['stdin'] = stdin
    return c

def pattern(name, regex, say):
    return {'kind': 'pattern', 'name': name, 'regex': regex, 'say': say}

def mistake(regex, say): return {'regex': regex, 'say': say}

# Mistakes that apply to almost every early step.
QUOTES = [
    mistake(r'print\(\s*[A-Za-z]+(\s+[A-Za-z]+)+\s*\)', 'Text needs quotes around it. Without quotes, Python thinks the words are names of things.'),
    mistake(r'\bPrint\(', 'Python is case-sensitive: it is `print`, all lowercase.'),
    mistake(r'"[^"\n]*\'\s*\)|\'[^\'\n]*"\s*\)', 'The quotes don\'t match. Start and end the text with the same kind of quote.'),
    mistake(r'print\s+["\']', '`print` needs round brackets around what you want to show: `print(...)`.'),
]

def walk(goal, why, hint, code_line, explain, checks, mistakes=()):
    return {'goal': d(goal), 'why': d(why), 'hint': d(hint), 'line': code_line, 'explain': d(explain), 'checks': checks, 'mistakes': list(mistakes) + QUOTES}

def typealong(title, goal, uses, steps, start=''):
    return {'type': 'type', 'title': title, 'goal': d(goal), 'file': 'main.py', 'start': start, 'uses': uses, 'steps': steps}

def assignment(title, prompt, reqs, solution, uses, checks, hints, start=''):
    return {'type': 'assignment', 'title': title, 'prompt': d(prompt), 'requirements': reqs, 'file': 'main.py', 'start': start,
            'solution': d(solution) + '\n', 'uses': uses, 'checks': checks, 'hints': hints}

LESSONS = []
MOD = ['py-m01']
def lesson(n, title, minutes, teaches, steps, cards=(), packages=()):
    m = MOD[0]
    LESSONS.append({'id': f'{m}-l{n:02d}', 'course': 'python', 'module': m, 'title': title, 'minutes': minutes,
                    'lang': 'python', 'teaches': teaches, 'steps': steps, 'cards': [{'front': a, 'back': b} for a, b in cards], **({'packages': list(packages)} if packages else {})})

# ---------------------------------------------------------------- 1
lesson(1, 'Your first line of Python', 15, ['py.print', 'py.string'], [
    teach('Programs are instructions', '''
        A program is a list of instructions. Python reads them **from top to bottom** and does each one in order.

        The first instruction you'll learn is `print`. It shows something on the screen:

        ```python
        print("Hello")
        ```

        When this runs, the screen shows:

        ```
        Hello
        ```

        Three parts make it work: the word `print`, round brackets `( )`, and inside them the thing you want to show.
    '''),
    read('Two prints, top to bottom', [
        line('print("Hello")', 'Python runs this first. It shows **Hello** on the screen, then moves to the next line.'),
        line('print("I am learning Python")', 'Python runs this second, so its text appears on the line **under** Hello. Each `print` starts a new line.',
             ('What will the screen show after both lines run?', ['`Hello I am learning Python` on one line', '`Hello` then `I am learning Python` on the next line', 'Only `I am learning Python`'], 1,
              'Each `print` shows its text and then moves to a new line. Two prints, two lines, in the order they are written.')),
    ], output='Hello\nI am learning Python'),
    teach('Text goes inside quotes', '''
        Text in a program is called a **string**. You write a string by putting quotes around it: `"Hello"`.

        The quotes tell Python *"this is text, show it exactly as written."* They are **not** shown on screen.

        You can use double quotes `"Hello"` or single quotes `'Hello'`. Both work, as long as the **start and end quote match**.

        ```python
        print("Hello")   # works
        print('Hello')   # works
        print("Hello')   # broken: the quotes don't match
        ```
    '''),
    read('Strings with both kinds of quotes', [
        line('print("MURAYON")', 'A string in double quotes. The screen shows **MURAYON**, without the quotes.'),
        line("print('Academy')", 'The same idea with single quotes. Both quote marks are single, so they match.',
             ('What does this line show?', ["`'Academy'`", '`Academy`', '`print Academy`'], 1, 'Quotes only mark where the text starts and ends. They are never printed.')),
    ], output='MURAYON\nAcademy'),
    quiz(
        ('What does this program show?', ['`"Hi"`', '`Hi`', '`print Hi`', 'An error'], 1, 'The quotes mark the text; only the text itself, **Hi**, is shown.', 'print("Hi")'),
        ('Which line is written correctly?', ['`print("Ready\')`', '`print(Ready)`', '`print("Ready")`'], 2,
         'The text needs quotes, and the quotes must match. `print("Ready")` has both.'),
        ('Two `print` lines run. Where does the second one\'s text appear?', ['On the same line, after the first', 'On the line below the first', 'Above the first'], 1,
         'Python runs lines top to bottom, and each `print` starts on a new line.'),
    ),
    typealong('Build a welcome message', '''
        Together we'll write a program that shows two lines:

        ```
        Welcome to MURAYON Academy
        Let us begin
        ```
    ''', ['py.print', 'py.string'], [
        walk('Show the first line: **Welcome to MURAYON Academy**', '''
                The screen shows things in the order we print them, so the first line comes first.
             ''', 'Which instruction shows something on screen? What has to go around text?',
             'print("Welcome to MURAYON Academy")', '`print` shows the text. The quotes tell Python it is text. Everything inside the quotes is shown exactly as written.',
             [out('shows the first line', 'Welcome to MURAYON Academy')]),
        walk('Under it, show **Let us begin**', '''
                A second `print` on the next line makes its text appear on the line below.
             ''', 'You already wrote one `print`. A new line of code with another `print` gives a new line on screen.',
             'print("Let us begin")', 'Python runs this after the first line, so **Let us begin** appears underneath.',
             [out('shows both lines', 'Welcome to MURAYON Academy\nLet us begin')]),
    ]),
    assignment('Your two-line program', '''
        Write a program that shows exactly these two lines:

        ```
        Python is fun
        I wrote this program
        ```
    ''', ['Shows `Python is fun` and then `I wrote this program`, each on its own line'],
        'print("Python is fun")\nprint("I wrote this program")', ['py.print', 'py.string'],
        [out('Shows `Python is fun` and then `I wrote this program`, each on its own line', 'Python is fun\nI wrote this program')],
        ['Use one `print` for each line, in the order they should appear.', 'Each piece of text needs matching quotes around it.']),
], [('What does `print("Hi")` show?', '`Hi` (quotes are not shown).'), ('What is a string?', 'Text inside quotes, like `"Hello"`.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Comments: notes Python ignores', 12, ['py.comment'], [
    teach('Writing notes in your code', '''
        Sometimes you want to leave a note for yourself or someone reading your code. Start the note with `#`.

        ```python
        # This shows a greeting
        print("Hello")
        ```

        Everything from the `#` to the end of that line is a **comment**. Python skips it completely, so it never shows on screen.
    '''),
    read('A program with a comment', [
        line('# Say hello to the user', 'This line starts with `#`, so Python skips it. It is only there to explain the next line to a human.'),
        line('print("Hello")', 'Python runs this normally.',
             ('What shows on the screen?', ['`# Say hello to the user` and `Hello`', 'Only `Hello`', 'Nothing'], 1, 'Comments are skipped, so only the `print` produces output.')),
    ], output='Hello'),
    teach('A comment at the end of a line', '''
        A comment can also sit **after** code on the same line:

        ```python
        print("Hi")  # greet the user
        ```

        Python runs `print("Hi")`, then ignores everything from `#` onward.

        Comments are for explaining *why* code is there. Good engineers use them to make code easier to read later.
    '''),
    read('Comments after code', [
        line('print("Start")  # first message', 'Python runs the `print`, then ignores the comment after `#`.'),
        line('print("Done")  # last message', 'Same again: the text **Done** is shown, the comment is not.',
             ('What does the whole program show?', ['`Start` and `Done` on two lines', '`Start # first message` and `Done # last message`', 'Nothing, because of the comments'], 0,
              'Each line prints its text; the comments after `#` are ignored.')),
    ], output='Start\nDone'),
    quiz(
        ('What does Python do with a line that starts with `#`?', ['Shows it on screen', 'Skips it', 'Stops the program'], 1, 'A `#` starts a comment, and Python skips comments.'),
        ('What does this show?', ['`Go # start`', '`Go`', 'Nothing'], 1, 'Python prints **Go**, then ignores the comment.', 'print("Go")  # start'),
    ),
    typealong('Explain a program with comments', '''
        We'll write a program with a comment explaining it, and one print:

        ```python
        # Show the app name
        print("MURAYON Academy")
        ```
    ''', ['py.comment', 'py.print', 'py.string'], [
        walk('Write a comment that says **Show the app name**', '''
                A comment explains what the next line is for, so someone reading the code understands it.
             ''', 'Which symbol starts a comment?', '# Show the app name',
             'The `#` makes this whole line a comment. Python skips it.',
             [pattern('has a comment', r'(?m)^\s*#\s*\S', 'Start a line with `#` and write your note after it.')]),
        walk('Under it, show **MURAYON Academy**', '''
                The comment explains it; now the actual instruction does the work.
             ''', 'Same as last lesson: what shows text on the screen?', 'print("MURAYON Academy")',
             'Python skips the comment and runs this `print`.',
             [out('shows MURAYON Academy', 'MURAYON Academy')]),
    ]),
    assignment('Comment and print', '''
        Write a program that:

        - starts with a comment line (any note you like), and
        - shows exactly `Learning comments`
    ''', ['Has a comment line', 'Shows exactly `Learning comments`'],
        '# This program shows a message\nprint("Learning comments")', ['py.comment', 'py.print', 'py.string'],
        [pattern('Has a comment line', r'(?m)^\s*#\s*\S', 'Add a line that starts with `#` and has a note after it.'),
         out('Shows exactly `Learning comments`', 'Learning comments')],
        ['A comment line starts with `#`.', 'Then one `print` with the text in quotes.']),
], [('What does `#` do in Python?', 'Starts a comment: Python ignores the rest of that line.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Variables: giving a value a name', 15, ['py.variable'], [
    teach('A name that holds a value', '''
        A **variable** is a name that holds a value, so you can use it later.

        ```python
        name = "Ava"
        ```

        Read the `=` as **"store"**: *store the text "Ava" under the name `name`.* It does **not** mean "equals" like in maths.

        The name goes on the **left**, the value on the **right**.
    '''),
    read('Store, then show', [
        line('name = "Ava"', 'Stores the text **Ava** under the name `name`. Nothing is shown yet; storing is silent.'),
        line('print(name)', 'There are **no quotes** around `name`, so Python looks up the variable and shows what it holds.',
             ('What does this line show?', ['`name`', '`Ava`', 'An error'], 1, 'Without quotes, `name` means the variable, so Python shows its value: **Ava**.')),
    ], output='Ava'),
    teach('Quotes or no quotes?', '''
        This is the most important detail in this lesson:

        - `print("name")` shows the **word** name, because it is in quotes.
        - `print(name)` shows the **value stored** in the variable `name`.

        Quotes mean *"this exact text."* No quotes means *"look up this name."*
    '''),
    read('The difference quotes make', [
        line('city = "Houston"', 'Stores **Houston** in the variable `city`.'),
        line('print("city")', 'In quotes, so this is just the text **city**.',
             ('What does this line show?', ['`city`', '`Houston`'], 0, 'Quotes mean "show this exact text", so it shows the word **city**.')),
        line('print(city)', 'No quotes, so Python looks up `city` and shows what it holds.',
             ('And this one?', ['`city`', '`Houston`'], 1, 'No quotes means "look up the variable", which holds **Houston**.')),
    ], output='city\nHouston'),
    quiz(
        ('What does `=` mean in `score = "high"`?', ['score equals high, like maths', 'store "high" under the name score', 'compare score with "high"'], 1, '`=` stores the value on the right under the name on the left.'),
        ('What does this program show?', ['`pet`', '`Milo`', 'An error'], 1, '`print(pet)` has no quotes, so it shows the value stored in `pet`.', 'pet = "Milo"\nprint(pet)'),
        ('What does this program show?', ['`pet`', '`Milo`'], 0, 'With quotes, `"pet"` is just the text **pet**.', 'pet = "Milo"\nprint("pet")'),
    ),
    typealong('Store your favourite car and show it', '''
        We'll write a program that stores a car's name in a variable and then shows it:

        ```
        RX-7
        ```
    ''', ['py.variable', 'py.print', 'py.string'], [
        walk('Store the text **RX-7** in a variable called `car`', '''
                Storing it first means we can use the name `car` anywhere later in the program.
             ''', 'Name on the left, value on the right. Which symbol means "store"? The value is text, so what does it need around it?',
             'car = "RX-7"', '`car` is the name, `=` stores, and `"RX-7"` is the text being stored.',
             [probe('car holds RX-7', 'car', "'RX-7'", 'Create a variable called `car` that holds the text RX-7.')],
             [mistake(r'car\s*=\s*RX', 'RX-7 is text, so it needs quotes around it: `"RX-7"`.'),
              mistake(r'^\s*"?RX-7"?\s*=\s*car', 'The name goes on the left and the value on the right.')]),
        walk('Show what `car` holds', '''
                We stored the value; now we display it.
             ''', 'Do you want to show the word *car*, or what the variable holds? Think about quotes.',
             'print(car)', 'No quotes around `car`, so Python looks it up and shows **RX-7**.',
             [out('shows RX-7', 'RX-7')],
             [mistake(r'print\(\s*["\']car["\']\s*\)', 'With quotes, `"car"` is just the word car. Remove the quotes to show what the variable holds.')]),
    ]),
    assignment('Store and show a city', '''
        Write a program that:

        1. stores the text `Houston` in a variable called `city`
        2. shows what `city` holds
    ''', ['Stores `Houston` in a variable called `city`', 'Shows `Houston`'],
        'city = "Houston"\nprint(city)', ['py.variable', 'py.print', 'py.string'],
        [probe('Stores `Houston` in a variable called `city`', 'city', "'Houston'", 'Create a variable called `city` holding the text Houston.'),
         out('Shows `Houston`', 'Houston')],
        ['Store first: name on the left, `=`, text in quotes on the right.', 'Then print the variable without quotes.']),
], [('What does `=` mean in Python?', 'Store: put the value on the right under the name on the left.'), ('`print("x")` vs `print(x)`?', 'Quotes show the text x; no quotes shows the value stored in x.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Changing a variable', 12, ['py.reassign'], [
    teach('A variable can change', '''
        You can store a new value in a variable that already exists. The new value **replaces** the old one.

        ```python
        song = "Intro"
        song = "Chorus"
        ```

        After the second line, `song` holds **Chorus**. The old value is gone.
    '''),
    read('Before and after', [
        line('song = "Intro"', 'Stores **Intro** in `song`.'),
        line('print(song)', 'Shows what `song` holds right now: **Intro**.'),
        line('song = "Chorus"', 'Stores **Chorus** in `song`, replacing Intro.'),
        line('print(song)', 'Shows what `song` holds **now**.',
             ('What does this line show?', ['`Intro`', '`Chorus`', '`Intro Chorus`'], 1, 'The second `=` replaced the value, so `song` now holds **Chorus**.')),
    ], output='Intro\nChorus'),
    teach('Order matters', '''
        Python runs top to bottom, so a `print` shows the value the variable holds **at that moment**.

        If you print *before* changing the variable, you see the old value. Print *after*, you see the new one.
    '''),
    read('Printing at the right moment', [
        line('level = "Beginner"', 'Stores **Beginner**.'),
        line('level = "Intermediate"', 'Replaces it with **Intermediate**, before anything was printed.'),
        line('print(level)', 'Shows the value `level` holds at this moment.',
             ('What does this show?', ['`Beginner`', '`Intermediate`', 'Both, on two lines'], 1, 'By the time `print` runs, `level` already holds **Intermediate**. Beginner was never printed.')),
    ], output='Intermediate'),
    quiz(
        ('What does this show?', ['`red`', '`blue`', '`red` then `blue`'], 1, 'The value was replaced before the print ran.', 'colour = "red"\ncolour = "blue"\nprint(colour)'),
        ('What does this show?', ['`red` then `blue`', '`blue` then `blue`', '`red` then `red`'], 0, 'The first print runs while `colour` holds red; the second after it changed to blue.', 'colour = "red"\nprint(colour)\ncolour = "blue"\nprint(colour)'),
    ),
    typealong('A status that changes', '''
        We'll show a status, change it, and show it again:

        ```
        Loading
        Ready
        ```
    ''', ['py.variable', 'py.reassign', 'py.print', 'py.string'], [
        walk('Store **Loading** in a variable called `status`', 'We start with the first status.',
             'Name, the store symbol, then the text in quotes.', 'status = "Loading"', 'Creates `status` holding **Loading**.',
             [probe('status holds Loading', 'status', "'Loading'", 'Create a variable called `status` holding the text Loading.')]),
        walk('Show `status`', 'This print runs while `status` still holds Loading.',
             'Show what the variable holds, not the word "status".', 'print(status)', 'Shows **Loading**.',
             [out('shows Loading', 'Loading')], [mistake(r'print\(\s*["\']status', 'With quotes it shows the word status. Remove the quotes.')]),
        walk('Change `status` to **Ready**', 'Storing a new value replaces the old one.',
             'It is the same as creating it: name, store symbol, new text.', 'status = "Ready"', '`status` now holds **Ready**; Loading is gone.',
             [probe('status now holds Ready', 'status', "'Ready'", 'Store the text Ready in `status`.')]),
        walk('Show `status` again', 'Now the print runs after the change.',
             'The same line you wrote before.', 'print(status)', 'Shows **Ready** under Loading.',
             [out('shows Loading then Ready', 'Loading\nReady')]),
    ]),
    assignment('Score update', '''
        Write a program that:

        1. stores `Zero` in a variable called `score` and shows it
        2. changes `score` to `Ten` and shows it again
    ''', ['Shows `Zero` and then `Ten`, each on its own line', 'Ends with `score` holding `Ten`'],
        'score = "Zero"\nprint(score)\nscore = "Ten"\nprint(score)', ['py.variable', 'py.reassign', 'py.print', 'py.string'],
        [out('Shows `Zero` and then `Ten`, each on its own line', 'Zero\nTen'),
         probe('Ends with `score` holding `Ten`', 'score', "'Ten'", 'Make sure `score` holds the text Ten at the end.')],
        ['Store, print, store again, print again: four lines.', 'Print the variable without quotes.']),
], [('After `x = "a"` then `x = "b"`, what is x?', '`"b"`: the new value replaces the old one.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Numbers and arithmetic', 15, ['py.int', 'py.math'], [
    teach('Numbers have no quotes', '''
        Whole numbers like `7` or `250` are written **without quotes**.

        ```python
        laps = 12
        print(laps)
        ```

        This shows **12**. A number in quotes, like `"12"`, is a string (text), not a number. Python can only do maths with real numbers.
    '''),
    read('A number in a variable', [
        line('laps = 12', 'Stores the **number** 12 in `laps`. No quotes, so it is a number, not text.'),
        line('print(laps)', 'Shows the number stored in `laps`.',
             ('What does this show?', ['`laps`', '`12`', '`"12"`'], 1, 'No quotes around `laps`, so Python shows its value, **12**.')),
    ], output='12'),
    teach('Doing maths', '''
        Python can calculate with numbers:

        - `+` add, `-` subtract
        - `*` multiply (a star, not x)
        - `/` divide

        ```python
        print(3 + 4)
        ```

        Python works out `3 + 4` **first**, then shows the answer, **7**. You can use variables in maths too: `laps * 2`.
    '''),
    read('Maths with variables', [
        line('laps = 12', 'Stores 12.'),
        line('print(laps + 3)', 'Python works out `12 + 3` first, then shows the result.',
             ('What does this show?', ['`laps + 3`', '`15`', '`123`'], 1, '`laps` holds 12, and 12 + 3 is **15**.')),
        line('print(laps * 2)', '`*` means multiply: 12 times 2.',
             ('What does this show?', ['`24`', '`122`', '`laps * 2`'], 0, '12 multiplied by 2 is **24**.')),
    ], output='15\n24'),
    quiz(
        ('What does `print(10 - 4)` show?', ['`10 - 4`', '`6`', '`104`'], 1, 'Python calculates 10 - 4 first, then shows **6**.'),
        ('Which symbol multiplies?', ['`x`', '`*`', '`^`'], 1, 'Python uses a star `*` for multiply.'),
        ('What does this show?', ['`8`', '`5 + 3`', '`53`'], 0, '`a` holds 5, so `a + 3` is **8**.', 'a = 5\nprint(a + 3)'),
    ),
    typealong('Fuel calculator', '''
        We'll store how many litres a car uses per lap and work out the fuel for 10 laps:

        ```
        30
        ```
    ''', ['py.int', 'py.math', 'py.variable', 'py.print'], [
        walk('Store the number **3** in a variable called `per_lap`', 'We keep the litres per lap in a variable so the maths reads clearly.',
             'Numbers are written without quotes.', 'per_lap = 3', '`per_lap` holds the **number** 3.',
             [probe('per_lap holds the number 3', 'per_lap', '3', 'Create `per_lap` holding the number 3 (no quotes).')],
             [mistake(r'per_lap\s*=\s*["\']', 'With quotes it becomes text. Numbers have no quotes.')]),
        walk('Show the fuel needed for **10** laps', 'Fuel for 10 laps is litres per lap multiplied by 10.',
             'Which symbol multiplies? You can put maths inside `print( )`.', 'print(per_lap * 10)',
             'Python works out 3 × 10 first, then shows **30**.',
             [out('shows 30', '30')], [mistake(r'per_lap\s*x\s*10', 'Python multiplies with `*`, not `x`.')]),
    ]),
    assignment('Ticket total', '''
        Write a program that:

        1. stores the number `4` in a variable called `tickets`
        2. shows the total cost if each ticket costs `5` (multiply them)
    ''', ['Stores the number `4` in `tickets`', 'Shows `20`'],
        'tickets = 4\nprint(tickets * 5)', ['py.int', 'py.math', 'py.variable', 'py.print'],
        [probe('Stores the number `4` in `tickets`', 'tickets', '4', 'Create `tickets` holding the number 4, without quotes.'),
         out('Shows `20`', '20')],
        ['A number has no quotes.', 'Multiply with `*` inside the print.']),
], [('How do you multiply in Python?', 'With `*`, e.g. `3 * 4`.'), ('Is `"12"` a number?', 'No, it is text (a string). `12` without quotes is a number.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Joining text with +', 12, ['py.concat'], [
    teach('+ joins strings', '''
        With numbers, `+` adds. With **strings**, `+` **joins** them into one string:

        ```python
        print("Good" + "night")
        ```

        This shows **Goodnight**. Python glues the two pieces together exactly as they are, with nothing added between them.
    '''),
    read('Joining two strings', [
        line('print("Race" + "day")', 'Joins **Race** and **day** with nothing between them.',
             ('What does this show?', ['`Race day`', '`Raceday`', '`Race + day`'], 1, 'Joining adds nothing between the pieces, so you get **Raceday**.')),
    ], output='Raceday'),
    teach('Spaces are part of the text', '''
        If you want a space, put it **inside the quotes**:

        ```python
        name = "Ava"
        print("Hello, " + name)
        ```

        `"Hello, "` ends with a space, so this shows **Hello, Ava**. You can join a string and a variable that holds a string.
    '''),
    read('Joining with a variable', [
        line('name = "Ava"', 'Stores **Ava** in `name`.'),
        line('print("Hello, " + name)', 'Joins the text `"Hello, "` (note the space at the end) with what `name` holds.',
             ('What does this show?', ['`Hello,Ava`', '`Hello, Ava`', '`Hello, name`'], 1, 'The space is inside the first string, and `name` holds Ava, so you get **Hello, Ava**.')),
    ], output='Hello, Ava'),
    quiz(
        ('What does `print("Ice" + "cream")` show?', ['`Ice cream`', '`Icecream`'], 1, '`+` joins with nothing in between.'),
        ('What does this show?', ['`Hi Sam`', '`HiSam`', '`Hi name`'], 0, 'The first string ends with a space, and `name` holds Sam.', 'name = "Sam"\nprint("Hi " + name)'),
    ),
    typealong('Greeting a racer', '''
        We'll store a racer's name and greet them:

        ```
        Good luck, Matthew
        ```
    ''', ['py.concat', 'py.variable', 'py.print', 'py.string'], [
        walk('Store **Matthew** in a variable called `racer`', 'Keeping the name in a variable lets us greet any racer by changing one line.',
             'Name, store, text in quotes.', 'racer = "Matthew"', '`racer` holds **Matthew**.',
             [probe('racer holds Matthew', 'racer', "'Matthew'", 'Create `racer` holding the text Matthew.')]),
        walk('Show **Good luck, Matthew** by joining text with `racer`', 'Joining lets the same greeting work for any name.',
             'Which symbol joins strings? Where does the space after the comma need to go?', 'print("Good luck, " + racer)',
             'The space sits inside `"Good luck, "`, then `+` joins on what `racer` holds.',
             [out('shows Good luck, Matthew', 'Good luck, Matthew')],
             [mistake(r'"Good luck,"\s*\+', 'Almost: the space after the comma has to be inside the quotes: `"Good luck, "`.'),
              mistake(r'\+\s*["\']racer', 'With quotes, `"racer"` is just the word racer. Use the variable without quotes.')]),
    ]),
    assignment('Where you live', '''
        Write a program that:

        1. stores `Houston` in a variable called `city`
        2. shows `I live in Houston` by joining text with `city`
    ''', ['Stores `Houston` in `city`', 'Shows `I live in Houston` using `+` with `city`'],
        'city = "Houston"\nprint("I live in " + city)', ['py.concat', 'py.variable', 'py.print', 'py.string'],
        [probe('Stores `Houston` in `city`', 'city', "'Houston'", 'Create `city` holding the text Houston.'),
         out('Shows `I live in Houston` using `+` with `city`', 'I live in Houston'),
         pattern('Shows `I live in Houston` using `+` with `city`', r'\+\s*city', 'Join the text and the `city` variable with `+`.')],
        ['Put the space at the end of `"I live in "`.', 'Join with `+` and the variable name without quotes.']),
], [('What does `"a" + "b"` give?', '`"ab"`: joined with nothing in between.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Turning numbers into text', 12, ['py.str'], [
    teach('Text and numbers do not mix', '''
        `+` joins strings, and adds numbers. But it **can't** combine a string with a number:

        ```python
        laps = 12
        print("Laps: " + laps)   # error
        ```

        Python stops with an error, because it doesn't know whether you want text joining or maths.
    '''),
    read('The error, on purpose', [
        line('laps = 12', 'Stores the **number** 12.'),
        line('print("Laps: " + laps)', 'Tries to join a string with a number.',
             ('What happens?', ['Shows `Laps: 12`', 'Python stops with an error', 'Shows `Laps: laps`'], 1,
              'Python refuses to join text and a number. The error says: *can only concatenate str (not "int") to str*.')),
    ], intro='This program is broken on purpose, so you recognise the error when you see it.'),
    teach('str() turns a number into text', '''
        Wrap the number in `str( )` to turn it into text first:

        ```python
        print("Laps: " + str(laps))
        ```

        `str(laps)` gives the **text** `"12"`, and text can be joined with text. This shows **Laps: 12**.
    '''),
    read('Fixed with str()', [
        line('laps = 12', 'Stores the number 12.'),
        line('print("Laps: " + str(laps))', '`str(laps)` turns 12 into the text "12" first, then `+` joins the two strings.',
             ('What does this show?', ['`Laps: 12`', 'An error', '`Laps: str(laps)`'], 0, 'Now both sides are text, so they join: **Laps: 12**.')),
    ], output='Laps: 12'),
    quiz(
        ('Why does `"Age: " + 19` fail?', ['19 is too big', 'You cannot join a string and a number with +', 'Missing quotes around Age'], 1, '`+` needs both sides to be text (to join) or both numbers (to add).'),
        ('What does this show?', ['`Gear: 4`', 'An error'], 0, '`str(gear)` makes the number into text, so the join works.', 'gear = 4\nprint("Gear: " + str(gear))'),
    ),
    typealong('Lap counter message', '''
        We'll store a lap count and show it in a sentence:

        ```
        Lap 3
        ```
    ''', ['py.str', 'py.concat', 'py.int', 'py.variable', 'py.print'], [
        walk('Store the number **3** in a variable called `lap`', 'It is a count, so we store a number.',
             'Numbers have no quotes.', 'lap = 3', '`lap` holds the number 3.',
             [probe('lap holds the number 3', 'lap', '3', 'Create `lap` holding the number 3, without quotes.')]),
        walk('Show **Lap 3** by joining `"Lap "` with `lap`', 'Joining needs text on both sides.',
             'What turns a number into text? Remember the space inside the quotes.', 'print("Lap " + str(lap))',
             '`str(lap)` gives "3", which joins with "Lap ".',
             [out('shows Lap 3', 'Lap 3')],
             [mistake(r'\+\s*lap\s*\)', 'Python can\'t join text and a number. Wrap the number: `str(lap)`.')]),
    ]),
    assignment('Speed message', '''
        Write a program that:

        1. stores the number `88` in a variable called `speed`
        2. shows `Speed: 88` by joining text with `speed`
    ''', ['Stores the number `88` in `speed`', 'Shows `Speed: 88`'],
        'speed = 88\nprint("Speed: " + str(speed))', ['py.str', 'py.concat', 'py.int', 'py.variable', 'py.print'],
        [probe('Stores the number `88` in `speed`', 'speed', '88', 'Create `speed` holding the number 88, without quotes.'),
         out('Shows `Speed: 88`', 'Speed: 88')],
        ['The number needs `str( )` before it can be joined.', 'Mind the space after the colon, inside the quotes.']),
], [('How do you join a number to text?', 'Turn it into text first: `"Lap " + str(lap)`.')])

# ---------------------------------------------------------------- 8
lesson(8, 'Reading what the user types', 15, ['py.input', 'py.int-convert'], [
    teach('input() waits for the user', '''
        `input()` pauses the program, waits for the user to type something and press Enter, then gives you what they typed **as text**.

        ```python
        name = input()
        print("Hi " + name)
        ```

        If the user types **Ava**, `name` holds "Ava" and the program shows **Hi Ava**.
    '''),
    read('Asking for a name', [
        line('name = input()', 'Waits for the user to type. Whatever they type is stored in `name` as text.'),
        line('print("Hi " + name)', 'Joins "Hi " with what they typed.',
             ('If the user types **Jonathan**, what is shown?', ['`Hi name`', '`Hi Jonathan`', '`Hi input()`'], 1, '`name` holds what was typed, Jonathan.')),
    ], output='Hi Jonathan', stdin='Jonathan\n'),
    teach('int() turns typed text into a number', '''
        `input()` always gives **text**, even if the user types digits. Text can't do maths: `"5" * 2` is not 10.

        Wrap it in `int( )` to turn it into a whole number:

        ```python
        n = int(input())
        print(n * 2)
        ```

        If the user types **5**, `n` holds the number 5 and this shows **10**.
    '''),
    read('Doubling a number', [
        line('n = int(input())', '`input()` reads the text, `int( )` turns it into a number, and the number is stored in `n`.'),
        line('print(n * 2)', 'Real maths now, because `n` is a number.',
             ('If the user types **21**, what is shown?', ['`2121`', '`42`', 'An error'], 1, '`n` holds the number 21, and 21 × 2 is **42**.')),
    ], output='42', stdin='21\n'),
    quiz(
        ('What kind of value does `input()` give?', ['Always a number', 'Always text', 'Whatever the user typed: number or text'], 1, '`input()` always gives text. Use `int( )` to get a number.'),
        ('The user types 7. What does this show?', ['`70`', '`17`', 'An error'], 0, '`int` turns "7" into 7, and 7 × 10 is 70.', 'n = int(input())\nprint(n * 10)'),
    ),
    typealong('Triple a number', '''
        We'll read a number the user types and show it multiplied by 3. If they type **4**, the program shows:

        ```
        12
        ```

        (The checker types the number for you when it runs your program.)
    ''', ['py.input', 'py.int-convert', 'py.math', 'py.variable', 'py.print'], [
        walk('Read a whole number from the user into a variable called `n`', 'We need it as a number so we can do maths with it.',
             'Which function reads what the user types? Which one turns that text into a number? One goes inside the other.', 'n = int(input())',
             '`input()` reads the text, `int( )` makes it a number, `n` stores it.',
             [probe('n holds the number typed', 'n', '4', 'Store the typed number in `n`. Remember `int( )` around `input()`.', stdin='4\n')],
             [mistake(r'n\s*=\s*input\(\)\s*$', 'That stores text. Wrap it so it becomes a number: `int(input())`.')]),
        walk('Show `n` multiplied by **3**', 'The number is ready, so we can do the maths inside `print`.',
             'Which symbol multiplies?', 'print(n * 3)', 'If the user typed 4, this shows **12**.',
             [out('shows 12 when the user types 4', '12', stdin='4\n'), out('shows 30 when the user types 10', '30', stdin='10\n')]),
    ]),
    assignment('Times ten', '''
        Write a program that reads a whole number the user types and shows it multiplied by `10`.

        If the user types `7`, it shows `70`.
    ''', ['Shows `70` when the user types `7`', 'Shows `250` when the user types `25`'],
        'n = int(input())\nprint(n * 10)', ['py.input', 'py.int-convert', 'py.math', 'py.variable', 'py.print'],
        [out('Shows `70` when the user types `7`', '70', stdin='7\n'), out('Shows `250` when the user types `25`', '250', stdin='25\n')],
        ['Read with `input()` and turn it into a number with `int( )`.', 'Then print it multiplied with `*`.']),
], [('What does `input()` give you?', 'What the user typed, always as text.'), ('How do you get a number from input?', '`int(input())`')])


exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m02.py')).read())  # Module 2
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m03.py')).read())  # Module 3
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m04.py')).read())  # Module 4
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m05.py')).read())  # Module 5
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m06.py')).read())  # Module 6
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m07.py')).read())  # Module 7
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m08.py')).read())  # Module 8
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m09.py')).read())  # Module 9
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m10.py')).read())  # Module 10
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m11.py')).read())  # Module 11
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m12.py')).read())  # Module 12
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m13.py')).read())  # Module 13
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m14.py')).read())  # Module 14
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m15.py')).read())  # Module 15
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m16.py')).read())  # Module 16
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m17.py')).read())  # Module 17
exec(open(os.path.join(os.path.dirname(__file__) or '.', 'v2_py_m18.py')).read())  # Module 18

def write():
    cf = f'{ROOT}/python/course.json'
    c = json.load(open(cf))
    for m in c['modules']:
        m['lessons'] = [l['id'] for l in LESSONS if l['module'] == m['id']]
    c['modules'][0]['summary'] = 'print, strings, comments, variables, numbers, joining text, input'
    json.dump(c, open(cf, 'w'), indent=2, ensure_ascii=False)
    for f in glob.glob(f'{ROOT}/python/lessons/*.json'):
        os.remove(f)
    json.dump(CONCEPTS, open(f'{ROOT}/python/concepts.json', 'w'), indent=2, ensure_ascii=False)
    for l in LESSONS:
        json.dump(l, open(f"{ROOT}/python/lessons/{l['id']}.json", 'w'), indent=2, ensure_ascii=False)
    print(len(LESSONS), 'python lessons')

if __name__ == '__main__':
    write()
