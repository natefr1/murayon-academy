# Debugging Module 1: the debugging method.
MOD[0] = 'dbg-m01'

CONCEPTS.update({
    'dbg.method': 'the scientific method for bugs',
    'dbg.reproduce': 'reproducing a bug with a minimal case',
    'dbg.bisect': 'narrowing down by halving',
})

lesson(1, 'A method, not luck', 12, ['dbg.method'], [
    teach('Debugging is science', '''
        Random changes ("try this… try that…") waste hours. Use a loop:

        1. **Observe**: what exactly happens vs what should happen?
        2. **Hypothesise**: one specific guess at the cause.
        3. **Test**: an experiment that proves or kills the guess.
        4. **Fix** the cause, not the symptom, then confirm.

        Write down what you've ruled out. Most "impossible" bugs are an assumption you never checked.
    '''),
    sread('Observe precisely', [
        line('def average(xs):', ''),
        line('    return sum(xs) / len(xs) + 1', 'The bug: a stray + 1.'),
        line('print("expected 5.0, got", average([4, 6]))', 'State both values: expected and actual.', ('What is the actual value?', ['6.0', '5.0'], 0, '')),
    ], output='expected 5.0, got 6.0'),
    teach('One change at a time', '''
        Change one thing, then re-run. If you change three things and it works, you don't know which one fixed it, or whether the other two broke something else.
    '''),
    sread('Testing a hypothesis', [
        line('xs = [4, 6]', ''),
        line('print("sum:", sum(xs), "len:", len(xs), "ratio:", sum(xs) / len(xs))', 'Hypothesis: sum or len is wrong. Experiment: print them.', ('Are sum and len correct?', ['Yes: the bug is after the division', 'No'], 0, '')),
    ], output='sum: 10 len: 2 ratio: 5.0'),
    quiz(
        ('First step when a bug appears?', ['Observe exactly what happens vs expected', 'Rewrite the function'], 0, ''),
        ('Why change one thing at a time?', ['To know what fixed it', 'It is faster to type'], 0, ''),
    ),
    typealong('Fix the average', '''
        ```
        expected 5.0, got 5.0
        ```
    ''', ['dbg.method'], [
        walk('Write the corrected function', 'The hypothesis "the + 1 is wrong" was confirmed by the experiment.', '', 'def average(xs):\n    return sum(xs) / len(xs)', '', [pattern('fixed', r'return\s+sum\(xs\)\s*/\s*len\(xs\)\s*$', 'Remove the + 1.')]),
        walk('Confirm with the same check', '', '', 'print("expected 5.0, got", average([4, 6]))', '', [out('confirm', 'expected 5.0, got 5.0')]),
    ]),
    assignment('Wrong discount', '''
        `price * 0.1` was meant to apply a 10% discount. Write `discounted(price)` correctly and print `discounted(200)`: `180.0`.
    ''', ['Prints `180.0`'],
        'def discounted(price):\n    return price * 0.9\n\nprint(discounted(200))', ['dbg.method'],
        [out('Prints `180.0`', '180.0')], ['10% off means keep 90%.']),
], [('What are the four steps of debugging?', 'Observe, hypothesise, test, fix (and confirm).')])

lesson(2, 'Reproduce it', 12, ['dbg.reproduce'], [
    teach('No repro, no fix', '''
        A bug you can't trigger on demand can't be confirmed fixed. Find the **exact input** that causes it, then shrink it to a **minimal reproduction**: the smallest code and data that still show the bug.

        Minimal repros often reveal the cause by themselves, and they're what you post when asking for help.
    '''),
    sread('Find the failing input', [
        line('def initials(name):', ''),
        line('    first, last = name.split()', ''),
        line('    return first[0] + last[0]', ''),
        line('for name in ["Nathan Muraya", "Ava", "Sam Lee"]:', ''),
        line('    try: print(initials(name))', ''),
        line('    except ValueError as e: print("FAILS on", repr(name), "-", e)', '', ('Which input fails?', ["`'Ava'`", "`'Sam Lee'`"], 0, '')),
    ], output="NM\nFAILS on 'Ava' - not enough values to unpack (expected 2, got 1)\nSL"),
    teach('Shrink the case', '''
        Once you know `"Ava"` fails, the minimal repro is one line: `"Ava".split()` gives one item, not two. The fix becomes obvious.
    '''),
    sread('Minimal repro', [
        line('print("Ava".split())', 'Only one word.', ('How many items?', ['1', '2'], 0, '')),
    ], output="['Ava']"),
    quiz(
        ('What is a minimal reproduction?', ['The smallest code and input that still shows the bug', 'A full copy of the project'], 0, ''),
        ('Why do you need a reproduction?', ['To confirm the fix works', 'For decoration'], 0, ''),
    ),
    typealong('Fix initials', '''
        ```
        NM
        A
        SL
        ```
    ''', ['dbg.reproduce'], [
        walk('Handle any number of words', '', '', 'def initials(name):\n    return "".join(word[0] for word in name.split())', '`"".join(...)` glues the letters together.', [pattern('fix', r'for\s+word\s+in\s+name\.split\(\)', 'Loop over the words.')]),
        walk('Re-run the original inputs', '', '', 'for name in ["Nathan Muraya", "Ava", "Sam Lee"]:\n    print(initials(name))', '', [out('initials', 'NM\nA\nSL')]),
    ]),
    assignment('Find the bad row', '''
        Loop over `rows = ["61", "59", "", "63"]`, converting with `int`, and print the index of the first row that fails: `bad row 2`.
    ''', ['Prints `bad row 2`'],
        'rows = ["61", "59", "", "63"]\nfor i, r in enumerate(rows):\n    try:\n        int(r)\n    except ValueError:\n        print("bad row", i)\n        break', ['dbg.reproduce'],
        [out('Prints `bad row 2`', 'bad row 2')], ['enumerate gives the index.']),
], [('Why shrink a bug to a minimal repro?', 'It isolates the cause and makes the fix obvious.')])

lesson(3, 'Bisecting', 15, ['dbg.bisect'], [
    teach('Halve the search space', '''
        When you don't know **where** a bug is, split the problem in half and check which half is broken. Repeat. Ten halvings search 1,000 possibilities.

        Works on code (comment out half), data (try half the rows), and history: `git bisect` finds the commit that introduced a bug by testing the midpoint commit each time.
    '''),
    sread('Binary search over commits', [
        line('good = [True] * 6 + [False] * 4', 'Commits 0-5 work, 6-9 are broken.'),
        line('lo, hi, steps = 0, len(good) - 1, 0', ''),
        line('while lo < hi:', ''),
        line('    mid = (lo + hi) // 2; steps += 1', ''),
        line('    if good[mid]: lo = mid + 1', ''),
        line('    else: hi = mid', ''),
        line('print("first bad commit:", lo, "found in", steps, "tests")', '', ('Which commit?', ['6', '5'], 0, '')),
    ], output='first bad commit: 6 found in 4 tests'),
    teach('Bisecting data', '''
        If a 10,000-row import crashes, run it on the first 5,000 rows. Crash? The bad row is there. Otherwise it's in the second half. About 14 runs find the row.
    '''),
    sread('Counting halvings', [
        line('import math', ''),
        line('print(math.ceil(math.log2(10000)))', '', ('How many runs?', ['14', '100'], 0, '')),
    ], output='14'),
    quiz(
        ('What does `git bisect` find?', ['The commit that introduced a bug', 'The largest file'], 0, ''),
        ('How many checks to bisect 1024 items?', ['10', '512'], 0, ''),
    ),
    typealong('Find the bad record', '''
        ```
        bad record at index 5: 'oops'
        ```
    ''', ['dbg.bisect', 'dbg.reproduce'], [
        walk('Write `works(rows)` that tries to convert every row', '', '', 'records = ["61", "59", "63", "60", "62", "oops", "58", "61"]\n\ndef works(rows):\n    try:\n        [float(r) for r in rows]\n        return True\n    except ValueError:\n        return False', '', [pattern('works', r'def\s+works\(rows\):', 'Define works.')]),
        walk('Bisect: keep the half that fails', '', '', 'lo, hi = 0, len(records)\nwhile hi - lo > 1:\n    mid = (lo + hi) // 2\n    if not works(records[lo:mid]):\n        hi = mid\n    else:\n        lo = mid\nprint(f"bad record at index {lo}: {records[lo]!r}")', '`!r` shows the value with quotes.', [out('bisect', "bad record at index 5: 'oops'")]),
    ]),
    assignment('Halvings', '''
        Print how many halvings it takes to get from 64 down to 1 by repeatedly dividing by 2 (use a while loop): `6`.
    ''', ['Prints `6`'],
        'n, steps = 64, 0\nwhile n > 1:\n    n //= 2\n    steps += 1\nprint(steps)', ['dbg.bisect'],
        [out('Prints `6`', '6')], ['Count each division.']),
], [('What is bisection?', 'Repeatedly halving where a bug can be until it is found.')])
