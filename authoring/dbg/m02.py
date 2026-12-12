# Debugging Module 2: syntax errors.
MOD[0] = 'dbg-m02'

CONCEPTS.update({
    'dbg.syntax': 'reading SyntaxError messages',
    'dbg.indent': 'indentation errors',
    'dbg.brackets': 'unclosed brackets and quotes',
})

lesson(1, 'SyntaxError', 12, ['dbg.syntax'], [
    teach('The program never started', '''
        A **SyntaxError** means Python couldn't even read your code, so nothing ran. The message points at where Python got confused, which is often **just after** the real mistake.

        Common causes: missing colon after `if`/`for`/`def`, `=` instead of `==`, misspelt keywords, a missing operator.
    '''),
    sread('Catching a syntax error', [
        line('src = "if speed > 100\\n    print(\'fast\')"', 'Code with a missing colon, as text.'),
        line('try:', ''),
        line('    compile(src, "demo.py", "exec")', '`compile` checks syntax without running.'),
        line('except SyntaxError as e:', ''),
        line('    print(e.msg, "on line", e.lineno)', '', ('What does Python ask for?', ["':'", 'A bracket'], 0, '')),
    ], output="expected ':' on line 1"),
    teach('= vs ==', '''
        `if x = 5:` is a syntax error in Python (assignment where a test is expected). Python even suggests the fix.
    '''),
    sread('Assignment in an if', [
        line('try:', ''),
        line('    compile("if x = 5: pass", "demo.py", "exec")', ''),
        line('except SyntaxError as e:', ''),
        line('    print(e.msg)', '', ('What does it suggest?', ["`==`", '`:=`'], 0, '')),
    ], output="invalid syntax. Maybe you meant '==' or ':=' instead of '='?"),
    quiz(
        ('Does any code run when there is a SyntaxError?', ['No', 'Yes, up to the error'], 0, ''),
        ('Where is the real mistake often?', ['Just before where Python points', 'At the end of the file'], 0, ''),
    ),
    typealong('Syntax checker', '''
        ```
        ok: if x == 5: pass
        error: for i in range(3) print(i) -> SyntaxError
        ```
    ''', ['dbg.syntax'], [
        walk('Write `check(src)` returning "ok" or the error type', '', '', 'def check(src):\n    try:\n        compile(src, "snippet", "exec")\n        return "ok"\n    except SyntaxError as e:\n        return type(e).__name__', 'The exact wording varies between Python versions, so we report the error type.', [pattern('check', r'def\s+check\(src\):', 'Define check.')]),
        walk('Check two snippets', '', '', 'for src in ["if x == 5: pass", "for i in range(3) print(i)"]:\n    r = check(src)\n    print(("ok: " + src) if r == "ok" else ("error: " + src + " -> " + r))', '', [out('checks', "ok: if x == 5: pass\nerror: for i in range(3) print(i) -> SyntaxError")]),
    ]),
    assignment('Fix the def', '''
        The line `def greet(name) return "hi " + name` is broken. Write it correctly (colon, body on the next line) and print `greet("Ava")`: `hi Ava`.
    ''', ['Prints `hi Ava`'],
        'def greet(name):\n    return "hi " + name\n\nprint(greet("Ava"))', ['dbg.syntax'],
        [out('Prints `hi Ava`', 'hi Ava')], ['def needs a colon.']),
], [('What does a SyntaxError mean?', 'Python could not parse the code, so nothing ran.')])

lesson(2, 'Indentation', 12, ['dbg.indent'], [
    teach('Whitespace is syntax', '''
        Python uses indentation to group lines. Errors:

        - `IndentationError: expected an indented block` (nothing under `if:`)
        - `unexpected indent` (a line indented for no reason)
        - `unindent does not match` (inconsistent levels, often mixed tabs and spaces)

        Use 4 spaces, and let your editor insert them.
    '''),
    sread('Expected an indented block', [
        line('try:', ''),
        line('    compile("if True:\\nprint(1)", "demo.py", "exec")', 'The print is not indented under the if.'),
        line('except IndentationError as e:', ''),
        line('    print(type(e).__name__ + ":", e.msg)', '', ('Which error?', ['IndentationError', 'NameError'], 0, '')),
    ], output="IndentationError: expected an indented block after 'if' statement on line 1"),
    teach('Logic hidden in indentation', '''
        Worse than an error: code that runs but with the wrong grouping. A line indented one level too little runs **after** the loop instead of inside it.
    '''),
    sread('Wrong level, wrong answer', [
        line('total = 0', ''),
        line('for n in [1, 2, 3]:', ''),
        line('    total += n', ''),
        line('print(total)', 'Outside the loop: prints once.', ('How many times does it print?', ['Once', 'Three times'], 0, '')),
    ], output='6'),
    quiz(
        ('How many spaces per Python indent level?', ['4', '2'], 0, 'PEP 8 says 4.'),
        ('What often causes "unindent does not match"?', ['Mixing tabs and spaces', 'Long lines'], 0, ''),
    ),
    typealong('Running totals', '''
        ```
        1
        3
        6
        ```
    ''', ['dbg.indent'], [
        walk('Start the total', '', '', 'total = 0', '', [pattern('total', r'total\s*=\s*0', 'Start at 0.')]),
        walk('Print inside the loop to show each running total', 'Indent the print to the loop\'s level.', '', 'for n in [1, 2, 3]:\n    total += n\n    print(total)', '', [out('running', '1\n3\n6')]),
    ]),
    assignment('Only the evens', '''
        Print only the even numbers from `[1, 2, 3, 4]`, with the print correctly indented inside the `if`: `2` then `4`.
    ''', ['Prints `2` then `4`'],
        'for n in [1, 2, 3, 4]:\n    if n % 2 == 0:\n        print(n)', ['dbg.indent'],
        [out('Prints `2` then `4`', '2\n4')], ['Two levels of indentation.']),
], [('Why can indentation bugs be silent?', 'Wrong grouping still runs, just with the wrong behaviour.')])

lesson(3, 'Brackets and quotes', 12, ['dbg.brackets'], [
    teach('Every opener needs a closer', '''
        `(`, `[`, `{` and quotes must be closed. An unclosed bracket makes Python read on into the next lines, so the error appears **later** than the real mistake: "'(' was never closed" or "unterminated string literal".

        Editors highlight matching brackets; trust them.
    '''),
    sread('Never closed', [
        line('try:', ''),
        line('    compile("print(sum([1, 2, 3])", "demo.py", "exec")', 'One ) short.'),
        line('except SyntaxError as e:', ''),
        line('    print(e.msg)', '', ('Which bracket?', ["'('", "'['"], 0, '')),
    ], output="'(' was never closed"),
    teach('Counting brackets', '''
        A quick check: walk the text with a stack; push openers, pop on closers, and report a mismatch.
    '''),
    sread('Unterminated string', [
        line('try:', ''),
        line('    compile("name = \'Ava", "demo.py", "exec")', ''),
        line('except SyntaxError as e:', ''),
        line('    print(e.msg.split(" (")[0])', '', ('What is reported?', ['unterminated string literal', 'missing colon'], 0, '')),
    ], output='unterminated string literal'),
    quiz(
        ('Why does an unclosed bracket error appear late?', ['Python keeps reading, expecting the closer', 'Python skips it'], 0, ''),
        ('Which structure checks bracket matching?', ['A stack', 'A dictionary'], 0, ''),
    ),
    typealong('Bracket checker', '''
        ```
        ([]){} ok
        ([)] mismatch at 2
        (( unclosed
        ```
    ''', ['dbg.brackets'], [
        walk('Write `check(s)` using a stack', '', '', 'PAIRS = {")": "(", "]": "[", "}": "{"}\n\ndef check(s):\n    stack = []\n    for i, ch in enumerate(s):\n        if ch in "([{":\n            stack.append(ch)\n        elif ch in PAIRS:\n            if not stack or stack.pop() != PAIRS[ch]:\n                return f"mismatch at {i}"\n    return "unclosed" if stack else "ok"', '', [pattern('stack', r'stack\.pop\(\)', 'Use a stack.')]),
        walk('Check three strings', '', '', 'for s in ["([]){}", "([)]", "(("]:\n    print(s, check(s))', '', [out('brackets', '([]){} ok\n([)] mismatch at 2\n(( unclosed')]),
    ]),
    assignment('Count opens', '''
        Count `(` and `)` in `"print(max(1, (2 + 3))"` and print `3 2`, showing one is missing.
    ''', ['Prints `3 2`'],
        's = "print(max(1, (2 + 3))"\nprint(s.count("("), s.count(")"))', ['dbg.brackets'],
        [out('Prints `3 2`', '3 2')], ['str.count.']),
], [('How do you find an unclosed bracket?', 'Match openers and closers with a stack, or use editor highlighting.')])
