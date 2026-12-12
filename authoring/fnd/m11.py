# Foundations Module 11: developer workflow.
MOD[0] = 'fnd-m11'

CONCEPTS.update({
    'fnd.git': 'version control with git',
    'fnd.testing': 'automated tests',
    'fnd.packages': 'packages, imports and dependencies',
})

lesson(1, 'Version control', 12, ['fnd.git'], [
    teach('A time machine for code', '''
        **Git** records snapshots (**commits**) of your project so you can see what changed, undo mistakes, and work with others.

        ```
        git init                 # start tracking a folder
        git add main.py          # stage changes
        git commit -m "add lap timer"
        git log --oneline        # history
        git push                 # upload to GitHub
        ```

        Commit small, working changes with clear messages. **Branches** let you try ideas without touching `main`.
    '''),
    sread('A commit is a snapshot', [
        line('history = []', 'We model git\'s idea with a list.'),
        line('history.append(("a1f", "add lap timer"))', ''),
        line('history.append(("b7c", "fix best-lap bug"))', ''),
        line('for sha, msg in reversed(history):', 'git log shows newest first.'),
        line('    print(sha, msg)', '', ('What prints first?', ['`b7c fix best-lap bug`', '`a1f add lap timer`'], 0, '')),
    ], output='b7c fix best-lap bug\na1f add lap timer'),
    teach('Good commit messages', '''
        Write the message as what the commit does: "add CSV export", "fix crash on empty lap list". Future you will search for them.
    '''),
    sread('Diff', [
        line('import difflib', ''),
        line('old = ["speed = 100"]', ''),
        line('new = ["speed = 120"]', ''),
        line('for change in list(difflib.unified_diff(old, new, lineterm=""))[3:]:', 'Skip the 3 header lines of the diff.'),
        line('    print(change)', '- removed, + added.', ('Which line starts with +?', ['`+speed = 120`', '`+speed = 100`'], 0, '')),
    ], output='-speed = 100\n+speed = 120'),
    quiz(
        ('What is a commit?', ['A saved snapshot of the project', 'A file'], 0, ''),
        ('Which command uploads commits to GitHub?', ['`git push`', '`git add`'], 0, ''),
    ),
    typealong('Toy version control', '''
        ```
        v1: speed = 100
        v2: speed = 120
        restored v1: speed = 100
        ```
    ''', ['fnd.git', 'fnd.collections'], [
        walk('Commit two versions into a list of snapshots', '', '', 'snapshots = []\nsnapshots.append("speed = 100")\nsnapshots.append("speed = 120")\nfor i, s in enumerate(snapshots, start=1):\n    print(f"v{i}: {s}")', '`enumerate(..., start=1)` counts from 1.', [out('commits', 'v1: speed = 100\nv2: speed = 120')]),
        walk('Restore the first snapshot', '', '', 'current = snapshots[0]\nprint("restored v1:", current)', '', [out('restore', 'v1: speed = 100\nv2: speed = 120\nrestored v1: speed = 100')]),
    ]),
    assignment('Commit log', '''
        Given `log = ["init", "add timer", "fix bug"]`, print the newest commit message: `fix bug`.
    ''', ['Prints `fix bug`'],
        'log = ["init", "add timer", "fix bug"]\nprint(log[-1])', ['fnd.git'],
        [out('Prints `fix bug`', 'fix bug')], ['The last item is the newest.']),
], [('Why use version control?', 'To track changes, undo mistakes and collaborate.')])

lesson(2, 'Automated tests', 15, ['fnd.testing'], [
    teach('Code that checks code', '''
        A **test** calls your code with known inputs and checks the outputs. Run the tests after every change and you'll know immediately if you broke something.

        ```python
        def test_best_lap():
            assert best([61, 59, 63]) == 59
        ```

        Tools like **pytest** find and run every `test_` function. Test the normal case, the edge cases (empty list, one item), and errors.
    '''),
    sread('A tiny test runner', [
        line('def best(laps): return min(laps) if laps else None', ''),
        line('def test_normal(): assert best([61, 59]) == 59', ''),
        line('def test_empty(): assert best([]) is None', ''),
        line('for t in [test_normal, test_empty]:', ''),
        line('    t(); print("PASS", t.__name__)', '', ('How many PASS lines?', ['2', '1'], 0, '')),
    ], output='PASS test_normal\nPASS test_empty'),
    teach('Red, green, refactor', '''
        **Test-driven development**: write a failing test (red), make it pass with the simplest code (green), then tidy up (refactor) with the test protecting you.
    '''),
    sread('A failing test', [
        line('def add(a, b): return a - b', 'A bug.'),
        line('try:', ''),
        line('    assert add(2, 2) == 4', ''),
        line('    print("PASS")', ''),
        line('except AssertionError:', ''),
        line('    print("FAIL: add(2, 2) =", add(2, 2))', '', ('What prints?', ['`FAIL: add(2, 2) = 0`', '`PASS`'], 0, '')),
    ], output='FAIL: add(2, 2) = 0'),
    quiz(
        ('When should you run tests?', ['After every change', 'Once before release'], 0, ''),
        ('Which is an edge case for a list function?', ['An empty list', 'A list of 3'], 0, ''),
    ),
    typealong('Test a converter', '''
        ```
        PASS freezing
        PASS boiling
        2 passed
        ```
    ''', ['fnd.testing', 'fnd.functions'], [
        walk('Write the function and two tests', '', '', 'def to_f(c):\n    return c * 9 / 5 + 32\n\ndef test_freezing():\n    assert to_f(0) == 32\n\ndef test_boiling():\n    assert to_f(100) == 212', '', [pattern('tests', r'def\s+test_boiling', 'Write both tests.')]),
        walk('Run them and count passes', '', '', 'passed = 0\nfor t in [test_freezing, test_boiling]:\n    t()\n    print("PASS", t.__name__[5:])\n    passed += 1\nprint(passed, "passed")', '`[5:]` drops "test_".', [out('run', 'PASS freezing\nPASS boiling\n2 passed')]),
    ]),
    assignment('Edge case', '''
        Write `average(nums)` that returns 0 for an empty list, and `assert average([]) == 0` and `assert average([2, 4]) == 3`. Print `ok`.
    ''', ['Prints `ok`'],
        'def average(nums):\n    if not nums:\n        return 0\n    return sum(nums) / len(nums)\n\nassert average([]) == 0\nassert average([2, 4]) == 3\nprint("ok")', ['fnd.testing'],
        [out('Prints `ok`', 'ok')], ['Handle the empty list first.']),
], [('What is TDD?', 'Write a failing test, make it pass, then refactor.')])

lesson(3, 'Packages and dependencies', 12, ['fnd.packages'], [
    teach('Standing on shoulders', '''
        Python's **standard library** comes built in (`math`, `json`, `datetime`, `pathlib`). Third-party **packages** are installed with `pip install requests` from PyPI.

        Record your dependencies (`requirements.txt` or `pyproject.toml`) so others can install the same versions. A **virtual environment** (`python -m venv .venv`) keeps each project's packages separate.
    '''),
    sread('Standard library', [
        line('import math, json', ''),
        line('print(math.sqrt(144))', ''),
        line('print(json.dumps({"car": "RX-7", "hp": 255}))', 'Turn a dict into JSON text.', ('What prints second?', ['`{"car": "RX-7", "hp": 255}`', "`{'car': 'RX-7'}`"], 0, '')),
    ], output='12.0\n{"car": "RX-7", "hp": 255}'),
    teach('Import styles', '''
        `import math` then `math.pi`; `from math import pi` then `pi`; `import datetime as dt` for a short alias. Keep imports at the top of the file.
    '''),
    sread('from-import', [
        line('from datetime import date', ''),
        line('d = date(2026, 12, 12)', ''),
        line('print(d.isoformat(), d.strftime("%A"))', '', ('What day of the week?', ['Saturday', 'Monday'], 0, '')),
    ], output='2026-12-12 Saturday'),
    quiz(
        ('Which command installs a package?', ['`pip install name`', '`import name`'], 0, ''),
        ('Why use a virtual environment?', ['Keep each project\'s packages separate', 'Make Python faster'], 0, ''),
    ),
    typealong('Save JSON', '''
        ```
        {"driver": "Ava", "laps": [61, 59]}
        best: 59
        ```
    ''', ['fnd.packages', 'fnd.files'], [
        walk('Turn a dict into JSON text and print it', '', '', 'import json\nsession = {"driver": "Ava", "laps": [61, 59]}\ntext = json.dumps(session)\nprint(text)', '', [out('dump', '{"driver": "Ava", "laps": [61, 59]}')]),
        walk('Parse it back and use it', '', '', 'loaded = json.loads(text)\nprint("best:", min(loaded["laps"]))', '', [out('load', '{"driver": "Ava", "laps": [61, 59]}\nbest: 59')]),
    ]),
    assignment('Rounding up', '''
        Use `math.ceil` to print how many 4-litre jugs are needed for 10 litres: `3`.
    ''', ['Prints `3`'],
        'import math\nprint(math.ceil(10 / 4))', ['fnd.packages'],
        [out('Prints `3`', '3')], ['ceil rounds up.']),
], [('Standard library vs third-party package?', 'The standard library ships with Python; packages are installed with pip.')])
