# Debugging Module 4: logical errors.
MOD[0] = 'dbg-m04'

CONCEPTS.update({
    'dbg.offbyone': 'off-by-one errors',
    'dbg.conditions': 'wrong conditions and operator mistakes',
    'dbg.asserts': 'assertions and invariants to catch logic bugs',
})

lesson(1, 'Off by one', 12, ['dbg.offbyone'], [
    teach('The most common logic bug', '''
        Loops that run one time too many or too few: `range(1, 10)` stops at 9, `len(xs)` is one past the last index, `<` vs `<=`.

        Check the **boundaries**: the first and last iteration, an empty input, a single item. Most off-by-ones show up immediately there.
    '''),
    sread('range stops early', [
        line('laps = list(range(1, 10))', 'Meant to be laps 1 to 10.'),
        line('print(len(laps), laps[-1])', '', ('How many laps?', ['9', '10'], 0, 'range(1, 10) stops before 10.')),
    ], output='9 9'),
    teach('Fence posts', '''
        A 100 m fence with a post every 10 m needs **11** posts, not 10. Counting things vs counting gaps is the classic trap.
    '''),
    sread('Posts vs gaps', [
        line('length, gap = 100, 10', ''),
        line('print("gaps:", length // gap, "posts:", length // gap + 1)', '', ('How many posts?', ['11', '10'], 0, '')),
    ], output='gaps: 10 posts: 11'),
    quiz(
        ('`range(1, 10)` includes 10?', ['No', 'Yes'], 0, ''),
        ('Where do off-by-one bugs show up?', ['At the boundaries', 'In the middle of a loop'], 0, ''),
    ),
    typealong('Last N laps', '''
        ```
        last 3: [60, 59, 61]
        ```
    ''', ['dbg.offbyone'], [
        walk('A list of laps', '', '', 'laps = [62, 61, 60, 59, 61]', '', [pattern('laps', r'laps\s*=\s*\[', 'Create the list.')]),
        walk('Take the last three with a slice (not len - 2)', '`xs[-3:]` is exactly the last three.', '', 'print("last 3:", laps[-3:])', '', [out('last', 'last 3: [60, 59, 61]')]),
    ]),
    assignment('Inclusive range', '''
        Print the sum of 1 to 100 **inclusive** using `range`: `5050`.
    ''', ['Prints `5050`'],
        'print(sum(range(1, 101)))', ['dbg.offbyone'],
        [out('Prints `5050`', '5050')], ['The stop value is exclusive.']),
], [('What is a fence-post error?', 'Confusing the number of items with the number of gaps between them.')])

lesson(2, 'Wrong conditions', 15, ['dbg.conditions'], [
    teach('Logic that reads right but isn\'t', '''
        - `if x == 1 or 2:` is **always** true (`2` is truthy). Write `x in (1, 2)`.
        - `and` vs `or` swapped.
        - `not a and b` means `(not a) and b`.
        - Comparing floats with `==`.

        Read conditions aloud with the actual values substituted.
    '''),
    sread('Always true', [
        line('gear = 5', ''),
        line('if gear == 1 or 2:', 'Python reads this as (gear == 1) or (2).'),
        line('    print("low gear?!")', '', ('Does it print for gear 5?', ['Yes', 'No'], 0, '')),
        line('print(gear in (1, 2))', 'The correct test.'),
    ], output='low gear?!\nFalse'),
    teach('Floats and ==', '''
        `0.1 + 0.2 == 0.3` is False. Compare with a tolerance: `math.isclose(a, b)`.
    '''),
    sread('isclose', [
        line('import math', ''),
        line('print(0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3))', '', ('What prints?', ['`False True`', '`True True`'], 0, '')),
    ], output='False True'),
    quiz(
        ('`x == 1 or 2` is...', ['Always truthy', 'True only for 1 or 2'], 0, ''),
        ('How should you compare floats?', ['With a tolerance (math.isclose)', 'With =='], 0, ''),
    ),
    typealong('Weekend check', '''
        ```
        Sat True
        Wed False
        ```
    ''', ['dbg.conditions'], [
        walk('Write `is_weekend(day)` using `in`', '', '', 'def is_weekend(day):\n    return day in ("Sat", "Sun")', '', [pattern('in', r'day\s+in\s+\(', 'Use in.')]),
        walk('Test both kinds of day', '', '', 'for d in ["Sat", "Wed"]:\n    print(d, is_weekend(d))', '', [out('weekend', 'Sat True\nWed False')]),
    ]),
    assignment('Range check', '''
        Write `in_band(rpm)` returning True only when `3000 <= rpm <= 7000` (Python allows chained comparisons). Print results for 2000 and 5000: `False True`.
    ''', ['Prints `False True`'],
        'def in_band(rpm):\n    return 3000 <= rpm <= 7000\n\nprint(in_band(2000), in_band(5000))', ['dbg.conditions'],
        [out('Prints `False True`', 'False True')], ['Chained comparison.']),
], [('Why is `if x == 1 or 2:` a bug?', 'It is (x == 1) or 2, and 2 is always truthy.')])

lesson(3, 'Assertions and invariants', 15, ['dbg.asserts'], [
    teach('Make wrong states crash early', '''
        An **invariant** is something that must always be true: a fuel level between 0 and capacity, a sorted list staying sorted. `assert` checks it and stops with a message the moment it breaks, close to the cause:

        ```python
        assert 0 <= fuel <= cap, f"fuel out of range: {fuel}"
        ```

        A logic bug that would silently corrupt data becomes a loud, located crash.
    '''),
    sread('Catching corruption', [
        line('cap, fuel = 50, 45', ''),
        line('fuel += 10', 'Bug: no overflow check.'),
        line('try:', ''),
        line('    assert 0 <= fuel <= cap, f"fuel out of range: {fuel}"', ''),
        line('except AssertionError as e:', ''),
        line('    print("caught:", e)', '', ('What prints?', ['`caught: fuel out of range: 55`', 'Nothing'], 0, '')),
    ], output='caught: fuel out of range: 55'),
    teach('Postconditions', '''
        Assert what a function promises at the end: a sort returns the same length, a percentage is 0-100. These catch bugs you didn't think to test.
    '''),
    sread('Checking a result', [
        line('def pct(part, whole):', ''),
        line('    r = part * 100 // whole', ''),
        line('    assert 0 <= r <= 100, r', ''),
        line('    return r', ''),
        line('print(pct(3, 4))', '', ('What prints?', ['`75`', '`0.75`'], 0, '')),
    ], output='75'),
    quiz(
        ('What is an invariant?', ['Something that must always be true', 'A constant'], 0, ''),
        ('Why assert inside functions?', ['Bugs crash near their cause', 'To speed up code'], 0, ''),
    ),
    typealong('Guarded tank', '''
        ```
        level 50 (overflow 5)
        invariant holds
        ```
    ''', ['dbg.asserts', 'dbg.conditions'], [
        walk('Write `fill(level, add, cap)` that returns the new level and the overflow', '', '', 'def fill(level, add, cap):\n    new = min(level + add, cap)\n    return new, level + add - new', '', [pattern('fill', r'def\s+fill', 'Define fill.')]),
        walk('Fill and assert the invariant', '', '', 'level, over = fill(45, 10, 50)\nprint(f"level {level} (overflow {over})")\nassert 0 <= level <= 50\nprint("invariant holds")', '', [out('tank', 'level 50 (overflow 5)\ninvariant holds')]),
    ]),
    assignment('Sorted check', '''
        Write `is_sorted(xs)` (every item <= the next), assert it on `sorted([3, 1, 2])`, and print `sorted ok`.
    ''', ['Prints `sorted ok`'],
        'def is_sorted(xs):\n    return all(xs[i] <= xs[i + 1] for i in range(len(xs) - 1))\n\nassert is_sorted(sorted([3, 1, 2]))\nprint("sorted ok")', ['dbg.asserts'],
        [out('Prints `sorted ok`', 'sorted ok')], ['Compare neighbours with all().']),
], [('What does assert give you when a logic bug happens?', 'A crash right where the invariant breaks, with a message.')])
