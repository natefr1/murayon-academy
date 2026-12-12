# Foundations Module 2: software execution.
MOD[0] = 'fnd-m02'

CONCEPTS.update({
    'fnd.source': 'source code, compilers and interpreters',
    'fnd.errors': 'reading error messages',
    'fnd.os': 'the operating system and processes',
})

lesson(1, 'From code to running program', 12, ['fnd.source'], [
    teach('Translating for the CPU', '''
        CPUs only understand **machine code**. People write **source code** in languages like Python, then a tool translates it:

        - A **compiler** (C, C++, Rust) translates the whole program ahead of time into an executable.
        - An **interpreter** (Python, Lua) reads and runs the program step by step.

        Compiled programs usually run faster; interpreted ones are quicker to change and try.
    '''),
    sread('Python runs line by line', [
        line('print("line 1 ran")', ''),
        line('print("line 2 ran")', 'The interpreter runs each line as it reaches it.', ('How many lines print?', ['2', '0'], 0, '')),
    ], output='line 1 ran\nline 2 ran'),
    teach('Same idea, different speed', '''
        A Python program summing a million numbers is slower than the same C program, but you can write and run it in seconds. Pick the tool for the job.
    '''),
    sread('A loop the interpreter runs', [
        line('total = 0', ''),
        line('for n in range(1, 101):', '`range(1, 101)` is 1 to 100.'),
        line('    total = total + n', 'Indented lines belong to the loop.'),
        line('print(total)', '', ('What prints?', ['`5050`', '`100`'], 0, '')),
    ], output='5050'),
    quiz(
        ('What does a compiler do?', ['Translates the whole program ahead of time', 'Runs code line by line'], 0, ''),
        ('Is Python usually compiled or interpreted?', ['Interpreted', 'Compiled'], 0, ''),
    ),
    typealong('Language table', '''
        ```
        C: compiled
        Python: interpreted
        ```
    ''', ['fnd.source'], [
        walk('Print C\'s type', '', '', 'print("C: compiled")', '', [out('c', 'C: compiled')]),
        walk('Print Python\'s type', '', '', 'print("Python: interpreted")', '', [out('py', 'C: compiled\nPython: interpreted')]),
    ]),
    assignment('Sum to ten', '''
        Use a `for` loop over `range(1, 11)` to print the sum of 1 to 10: `55`.
    ''', ['Prints `55`'],
        'total = 0\nfor n in range(1, 11):\n    total = total + n\nprint(total)', ['fnd.source'],
        [out('Prints `55`', '55')], ['range stops before 11.']),
], [('Compiler vs interpreter?', 'A compiler translates everything first; an interpreter runs code as it reads it.')])

lesson(2, 'Reading errors', 12, ['fnd.errors'], [
    teach('Errors are help, not failure', '''
        When something goes wrong, Python prints a **traceback**. Read the **last line first**: it names the error and explains it.

        ```
        Traceback (most recent call last):
          File "main.py", line 3, in <module>
        ZeroDivisionError: division by zero
        ```

        Then check the line number. Common types: `SyntaxError` (typo), `NameError` (unknown name), `TypeError` (wrong kind of value), `ZeroDivisionError`.
    '''),
    sread('Catching an error to inspect it', [
        line('try:', '`try` lets us see the error without stopping the program.'),
        line('    print(10 / 0)', ''),
        line('except ZeroDivisionError as e:', ''),
        line('    print("error:", e)', '', ('What prints?', ['`error: division by zero`', '`0`'], 0, '')),
    ], output='error: division by zero'),
    teach('NameError', '''
        `NameError: name 'spead' is not defined` almost always means a typo or using a variable before creating it.
    '''),
    sread('A typo', [
        line('speed = 120', ''),
        line('try:', ''),
        line('    print(spead)', 'Misspelt.'),
        line('except NameError as e:', ''),
        line('    print(type(e).__name__)', '', ('What prints?', ['`NameError`', '`120`'], 0, '')),
    ], output='NameError'),
    quiz(
        ('Which line of a traceback should you read first?', ['The last line', 'The first line'], 0, ''),
        ('`name \'x\' is not defined` usually means?', ['A typo or a variable used too early', 'The computer is broken'], 0, ''),
    ),
    typealong('Fix the bug', '''
        ```
        laps: 3
        ```
    ''', ['fnd.errors'], [
        walk('Create the variable `laps`', '', '', 'laps = 3', '', [pattern('var', r'laps\s*=\s*3', 'Create laps.')]),
        walk('Print it, spelled exactly the same', '', '', 'print("laps:", laps)', '', [out('laps', 'laps: 3')]),
    ]),
    assignment('Name the error', '''
        Use try/except to run `int("abc")` and print the error type's name: `ValueError`.
    ''', ['Prints `ValueError`'],
        'try:\n    int("abc")\nexcept ValueError as e:\n    print(type(e).__name__)', ['fnd.errors'],
        [out('Prints `ValueError`', 'ValueError')], ['type(e).__name__.']),
], [('What is a traceback?', 'Python\'s report of where an error happened and what it was.')])

lesson(3, 'The operating system', 12, ['fnd.os'], [
    teach('The manager of everything', '''
        The **operating system** (Windows, macOS, Linux, Android) sits between programs and hardware. It:

        - starts programs as **processes** and shares the CPU between them
        - gives each process its own memory
        - manages files and devices
        - enforces permissions

        Your Python program asks the OS for everything: printing, reading files, the time.
    '''),
    sread('Asking the OS', [
        line('import os', '`import` loads a module of extra tools.'),
        line('print(os.getpid() > 0)', 'Every process has a positive ID number.', ('What prints?', ['`True`', '`False`'], 0, '')),
        line('print(os.path.exists("main.py"))', 'Asks the OS whether a file exists.'),
    ], output='True\nTrue'),
    teach('Many processes at once', '''
        Your computer runs hundreds of processes. The OS switches between them thousands of times a second, so they all seem to run at once.
    '''),
    sread('Platform', [
        line('import sys', ''),
        line('print(sys.version_info.major)', 'The Python major version.', ('What prints?', ['`3`', '`2`'], 0, '')),
    ], output='3'),
    quiz(
        ('What is a process?', ['A running program', 'A file'], 0, ''),
        ('Who shares the CPU between programs?', ['The operating system', 'The keyboard'], 0, ''),
    ),
    typealong('Check a file', '''
        ```
        main.py exists: True
        secret.txt exists: False
        ```
    ''', ['fnd.os'], [
        walk('Import os', '', '', 'import os', '', [pattern('import', r'^import os', 'Import os.')]),
        walk('Ask about two files', '', '', 'print("main.py exists:", os.path.exists("main.py"))\nprint("secret.txt exists:", os.path.exists("secret.txt"))', '', [out('files', 'main.py exists: True\nsecret.txt exists: False')]),
    ]),
    assignment('Current folder', '''
        Print whether the current folder (`os.getcwd()`) exists, using `os.path.isdir`: `True`.
    ''', ['Prints `True`'],
        'import os\nprint(os.path.isdir(os.getcwd()))', ['fnd.os'],
        [out('Prints `True`', 'True')], ['getcwd is the current working directory.']),
], [('What does an operating system do?', 'Runs processes, manages memory, files and devices, and enforces permissions.')])
