# Debugging Module 10: legacy code.
MOD[0] = 'dbg-m10'

CONCEPTS.update({
    'dbg.characterize': 'characterization tests',
    'dbg.refactor': 'safe refactoring in small steps',
    'dbg.seams': 'seams: isolating dependencies to test',
})

lesson(1, 'Pin the current behaviour', 15, ['dbg.characterize'], [
    teach('Before you touch it', '''
        Legacy code: no tests, no docs, the author is gone, and people depend on it. Before changing it, write **characterization tests**: run it on many inputs and record what it currently does, even the odd parts. Now any change in behaviour is visible.

        You're not judging correctness yet, only freezing behaviour.
    '''),
    sread('Recording behaviour', [
        line('def legacy_price(qty):', 'Nobody knows why it does this.'),
        line('    p = qty * 10', ''),
        line('    if qty > 5: p = p - qty', ''),
        line('    return p', ''),
        line('recorded = {q: legacy_price(q) for q in [0, 1, 5, 6, 10]}', ''),
        line('print(recorded)', '', ('What is recorded for 6?', ['54', '60'], 0, '')),
    ], output='{0: 0, 1: 10, 5: 50, 6: 54, 10: 90}'),
    teach('Golden master', '''
        Save the recorded outputs (a "golden master") and compare future runs against them. Any difference is either a bug you introduced or a change to discuss.
    '''),
    sread('Comparing to the master', [
        line('master = {0: 0, 1: 10, 5: 50, 6: 54, 10: 90}', ''),
        line('def new_price(qty): return qty * 10 - (qty if qty > 5 else 0)', 'A rewrite.'),
        line('diffs = [q for q in master if new_price(q) != master[q]]', ''),
        line('print("differences:", diffs)', '', ('Did behaviour change?', ['No', 'Yes'], 0, '')),
    ], output='differences: []'),
    quiz(
        ('What does a characterization test check?', ['That behaviour stays the same', 'That behaviour is correct'], 0, ''),
        ('When should you write them?', ['Before changing legacy code', 'After a release'], 0, ''),
    ),
    typealong('Freeze a formula', '''
        ```
        recorded 4 cases
        refactor matches: True
        ```
    ''', ['dbg.characterize'], [
        walk('Record the legacy function over several inputs', '', '', 'def legacy_bonus(laps):\n    b = 0\n    for i in range(laps):\n        if i % 3 == 2:\n            b = b + 5\n    return b\n\ncases = [0, 3, 7, 10]\nmaster = {n: legacy_bonus(n) for n in cases}\nprint("recorded", len(master), "cases")', '', [out('record', 'recorded 4 cases')]),
        walk('Check a simpler rewrite against the master', '', '', 'def bonus(laps):\n    return (laps // 3) * 5\n\nprint("refactor matches:", all(bonus(n) == master[n] for n in cases))', '', [out('match', 'recorded 4 cases\nrefactor matches: True')]),
    ]),
    assignment('Spot a change', '''
        Master `{1: 2, 2: 4, 3: 6}`; new function `lambda n: n * 2 if n < 3 else 7`. Print the inputs whose output changed: `[3]`.
    ''', ['Prints `[3]`'],
        'master = {1: 2, 2: 4, 3: 6}\nnew = lambda n: n * 2 if n < 3 else 7\nprint([n for n in master if new(n) != master[n]])', ['dbg.characterize'],
        [out('Prints `[3]`', '[3]')], ['Compare each key.']),
], [('What is a golden master?', 'Saved outputs of the current code used to detect behaviour changes.')])

lesson(2, 'Refactoring safely', 15, ['dbg.refactor'], [
    teach('Small steps, always green', '''
        **Refactoring** changes structure without changing behaviour. Do it in tiny steps, running the tests after each:

        1. rename a variable
        2. extract a function
        3. remove duplication
        4. simplify a condition

        If a test fails, the last tiny step is the culprit: undo it. Never mix refactoring and new features in one change.
    '''),
    sread('Extract a function', [
        line('def report(laps):', ''),
        line('    return f"best {min(laps)}, avg {sum(laps) / len(laps):.1f}"', 'Before: everything inline.'),
        line('def avg(laps): return sum(laps) / len(laps)', 'Step: extract avg.'),
        line('def report2(laps): return f"best {min(laps)}, avg {avg(laps):.1f}"', ''),
        line('print(report([61, 59]) == report2([61, 59]))', 'Same behaviour.', ('What prints?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    teach('Simplify conditions', '''
        Nested ifs often collapse into one clear expression; tests prove nothing changed.
    '''),
    sread('Flattening', [
        line('def ok_old(t, f):', ''),
        line('    if t > 70:', ''),
        line('        if f > 10: return True', ''),
        line('    return False', ''),
        line('def ok_new(t, f): return t > 70 and f > 10', ''),
        line('print(all(ok_old(t, f) == ok_new(t, f) for t in (60, 80) for f in (5, 20)))', '', ('Equivalent?', ['Yes', 'No'], 0, '')),
    ], output='True'),
    quiz(
        ('What does refactoring change?', ['Structure, not behaviour', 'Behaviour'], 0, ''),
        ('A test fails after a refactor step. What now?', ['Undo that small step', 'Keep going'], 0, ''),
    ),
    typealong('Remove duplication', '''
        ```
        street: 200.0, race: 240.0
        same: True
        ```
    ''', ['dbg.refactor', 'dbg.characterize'], [
        walk('Legacy code with two near-identical functions', '', '', 'def street_power(hp):\n    return round(hp * 1.0, 1)\n\ndef race_power(hp):\n    return round(hp * 1.2, 1)', '', [pattern('legacy', r'def\s+race_power', 'Write both legacy functions.')]),
        walk('One parameterised function, checked against the old ones', '', '', 'def power(hp, rate):\n    return round(hp * rate, 1)\n\nprint(f"street: {power(200, 1.0)}, race: {power(200, 1.2)}")\nprint("same:", power(200, 1.0) == street_power(200) and power(200, 1.2) == race_power(200))', '', [out('dedupe', 'street: 200.0, race: 240.0\nsame: True')]),
    ]),
    assignment('Rename for clarity', '''
        Rewrite `def f(a, b): return a * b / 100` as `percent_of(value, pct)` and print `percent_of(250, 20)`: `50.0`.
    ''', ['Prints `50.0`'],
        'def percent_of(value, pct):\n    return value * pct / 100\n\nprint(percent_of(250, 20))', ['dbg.refactor'],
        [out('Prints `50.0`', '50.0')], ['Names that explain.']),
], [('Rule for safe refactoring?', 'Tiny steps, tests after each, never mixed with feature changes.')])

lesson(3, 'Seams', 15, ['dbg.seams'], [
    teach('Breaking dependencies', '''
        Legacy functions often reach straight for the clock, files, or the network, making them impossible to test. A **seam** is a place where you can substitute something: pass the dependency in as a parameter (with the old behaviour as the default).

        ```python
        def greeting(now=None):
            now = now or datetime.now()
        ```

        Tests pass a fixed time; production code calls it unchanged.
    '''),
    sread('Injecting the clock', [
        line('from datetime import datetime', ''),
        line('def greeting(now=None):', ''),
        line('    now = now or datetime.now()', 'Default keeps old callers working.'),
        line('    return "good morning" if now.hour < 12 else "good afternoon"', ''),
        line('print(greeting(datetime(2026, 12, 12, 9)), "|", greeting(datetime(2026, 12, 12, 15)))', '', ('What prints?', ['`good morning | good afternoon`', 'Depends on the real time'], 0, '')),
    ], output='good morning | good afternoon'),
    teach('Fakes', '''
        Pass a **fake** object with the same methods as the real dependency (an in-memory "database", a fake email sender that records messages).
    '''),
    sread('A fake sender', [
        line('class FakeMailer:', ''),
        line('    def __init__(self): self.sent = []', ''),
        line('    def send(self, to, msg): self.sent.append((to, msg))', ''),
        line('def notify(user, mailer): mailer.send(user, "your car is ready")', ''),
        line('m = FakeMailer(); notify("ava@example.com", m)', ''),
        line('print(m.sent)', 'No real email sent.', ('What was recorded?', ["`[('ava@example.com', 'your car is ready')]`", '`[]`'], 0, '')),
    ], output="[('ava@example.com', 'your car is ready')]"),
    quiz(
        ('What is a seam?', ['A place to substitute a dependency', 'A bug'], 0, ''),
        ('Why give injected dependencies defaults?', ['Old callers keep working', 'It is faster'], 0, ''),
    ),
    typealong('Testable discount', '''
        ```
        weekday: 100
        weekend: 90.0
        ```
    ''', ['dbg.seams'], [
        walk('Add a `today` parameter with a default to the legacy function', '', '', 'from datetime import date\n\ndef price(base, today=None):\n    today = today or date.today()\n    return base * 0.9 if today.weekday() >= 5 else base', '`weekday()` is 5 or 6 on weekends.', [pattern('seam', r'today=None', 'Add the seam.')]),
        walk('Test both cases with fixed dates', '', '', 'print("weekday:", price(100, date(2026, 12, 9)))\nprint("weekend:", price(100, date(2026, 12, 12)))', '', [out('discount', 'weekday: 100\nweekend: 90.0')]),
    ]),
    assignment('Fake storage', '''
        Write `save(record, store)` that calls `store.append(record)`. Pass a plain list as a fake store, save `"lap 1"`, and print the list: `['lap 1']`.
    ''', ["Prints `['lap 1']`"],
        'def save(record, store):\n    store.append(record)\n\nfake = []\nsave("lap 1", fake)\nprint(fake)', ['dbg.seams'],
        [out("Prints `['lap 1']`", "['lap 1']")], ['A list has append.']),
], [('How do you test code that reads the clock?', 'Add a seam: pass the time in, defaulting to now.')])
