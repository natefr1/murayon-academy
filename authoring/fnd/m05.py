# Foundations Module 5: problem solving.
MOD[0] = 'fnd-m05'

CONCEPTS.update({
    'fnd.decompose': 'breaking problems into steps',
    'fnd.algorithms': 'algorithms and pseudocode',
    'fnd.tracing': 'tracing code by hand',
})

lesson(1, 'Break it down', 12, ['fnd.decompose'], [
    teach('Big problems are many small ones', '''
        "Build a lap timer" is too big to code directly. **Decompose** it:

        1. record each lap time
        2. find the best lap
        3. compute the average
        4. print a summary

        Each step is small enough to write and test on its own. Professional engineers do this before writing any code.
    '''),
    sread('One step at a time', [
        line('laps = [61.8, 60.9, 61.4]', 'Step 1: the data.'),
        line('best = min(laps)', 'Step 2.'),
        line('avg = sum(laps) / len(laps)', 'Step 3.'),
        line('print("best", best, "avg", round(avg, 2))', 'Step 4.', ('What is the average?', ['61.37', '61.4'], 0, '')),
    ], output='best 60.9 avg 61.37'),
    teach('Name the steps', '''
        Write the steps as comments first, then fill in code under each. The comments become your plan and your documentation.
    '''),
    sread('Plan as comments', [
        line('# 1. prices of parts', ''),
        line('prices = [249, 899, 120]', ''),
        line('# 2. total with 10% shop discount', ''),
        line('print(sum(prices) * 0.9)', '', ('What prints?', ['`1141.2`', '`1268`'], 0, '')),
    ], output='1141.2'),
    quiz(
        ('What is decomposition?', ['Splitting a problem into smaller steps', 'Deleting code'], 0, ''),
        ('Why write steps as comments first?', ['They form a plan to fill in', 'Python requires it'], 0, ''),
    ),
    typealong('Trip planner', '''
        ```
        distance: 360 km
        fuel needed: 36.0 L
        cost: $43.2
        ```
    ''', ['fnd.decompose'], [
        walk('Step 1: total distance of three legs', '', '', '# 1. distance\nlegs = [120, 150, 90]\ndistance = sum(legs)\nprint("distance:", distance, "km")', '', [out('dist', 'distance: 360 km')]),
        walk('Step 2: fuel at 10 L per 100 km', '', '', '# 2. fuel\nfuel = distance / 100 * 10\nprint("fuel needed:", fuel, "L")', '', [out('fuel', 'distance: 360 km\nfuel needed: 36.0 L')]),
        walk('Step 3: cost at $1.20 per litre', '', '', '# 3. cost\nprint("cost: $" + str(round(fuel * 1.2, 2)))', '', [out('cost', 'distance: 360 km\nfuel needed: 36.0 L\ncost: $43.2')]),
    ]),
    assignment('Grade average', '''
        In two commented steps, average `[88, 92, 79]` and print `pass` if the average is at least 80, else `fail`.
    ''', ['Prints `pass`'],
        '# 1. average\ngrades = [88, 92, 79]\navg = sum(grades) / len(grades)\n# 2. decide\nif avg >= 80:\n    print("pass")\nelse:\n    print("fail")', ['fnd.decompose'],
        [out('Prints `pass`', 'pass')], ['sum / len.']),
], [('What is the first step in solving a big problem?', 'Break it into small, testable steps.')])

lesson(2, 'Algorithms', 15, ['fnd.algorithms'], [
    teach('A precise recipe', '''
        An **algorithm** is a precise, finite list of steps that solves a problem. Before code, write it in **pseudocode**, plain language with structure:

        ```
        best = first lap
        for each lap:
            if lap < best: best = lap
        output best
        ```

        Then translate line by line into Python.
    '''),
    sread('Pseudocode to Python', [
        line('laps = [61.8, 60.9, 61.4]', ''),
        line('best = laps[0]', 'best = first lap'),
        line('for lap in laps:', 'for each lap'),
        line('    if lap < best:', ''),
        line('        best = lap', ''),
        line('print(best)', 'output best', ('What prints?', ['`60.9`', '`61.8`'], 0, '')),
    ], output='60.9'),
    teach('Counting steps', '''
        Algorithms differ in how much work they do. Checking every item once is fine for 10 items and 10 million. Comparing every item with every other item gets slow fast (n × n).
    '''),
    sread('Work grows', [
        line('for n in [10, 1000]:', ''),
        line('    print(n, "items:", n, "checks vs", n * n, "pair checks")', '', ('How many pair checks for 1000?', ['1000000', '2000'], 0, '')),
    ], output='10 items: 10 checks vs 100 pair checks\n1000 items: 1000 checks vs 1000000 pair checks'),
    quiz(
        ('What is an algorithm?', ['A precise, finite list of steps', 'A programming language'], 0, ''),
        ('What is pseudocode?', ['Structured plain-language steps', 'Broken code'], 0, ''),
    ),
    typealong('Linear search', '''
        ```
        found S13 at position 1
        ```
    ''', ['fnd.algorithms', 'fnd.loops'], [
        walk('Set up the list and target', '', '', 'cars = ["RX-7", "S13", "AE86"]\ntarget = "S13"', '', [pattern('list', r'target\s*=\s*"S13"', 'Set the target.')]),
        walk('Check each position until found', '`enumerate` gives position and item.', '', 'for i, car in enumerate(cars):\n    if car == target:\n        print("found", target, "at position", i)\n        break', '`break` stops the loop early.', [out('search', 'found S13 at position 1')]),
    ]),
    assignment('Count matches', '''
        Count how many laps in `[61, 59, 63, 58, 60]` are under 61 and print `3`.
    ''', ['Prints `3`'],
        'laps = [61, 59, 63, 58, 60]\ncount = 0\nfor lap in laps:\n    if lap < 61:\n        count = count + 1\nprint(count)', ['fnd.algorithms'],
        [out('Prints `3`', '3')], ['Add 1 for each match.']),
], [('Why write pseudocode first?', 'To get the logic right before worrying about syntax.')])

lesson(3, 'Tracing code', 12, ['fnd.tracing'], [
    teach('Be the computer', '''
        **Tracing** means running code in your head (or on paper), writing down each variable after each line. It's the most important debugging skill: when output surprises you, trace until reality and your expectation split.

        | line | total | n |
        |---|---|---|
        | `total = 0` | 0 | - |
        | loop n=1 | 1 | 1 |
        | loop n=2 | 3 | 2 |
    '''),
    sread('Trace this', [
        line('total = 0', ''),
        line('for n in range(1, 4):', ''),
        line('    total = total + n * 2', ''),
        line('print(total)', '', ('What prints?', ['`12`', '`6`'], 0, '2 + 4 + 6.')),
    ], output='12'),
    teach('Printing as you go', '''
        When a trace gets long, let the computer help: print the variables inside the loop. Remove those prints when you're done.
    '''),
    sread('Debug prints', [
        line('x = 1', ''),
        line('for step in range(3):', ''),
        line('    x = x * 3', ''),
        line('    print("step", step, "x =", x)', '', ('Final x?', ['27', '9'], 0, '')),
    ], output='step 0 x = 3\nstep 1 x = 9\nstep 2 x = 27'),
    quiz(
        ('What is tracing?', ['Following code step by step, tracking variables', 'Copying code'], 0, ''),
        ('How can the computer help you trace?', ['Print variables inside loops', 'Run faster'], 0, ''),
    ),
    typealong('Trace a swap', '''
        ```
        before: a=1 b=2
        after: a=2 b=1
        ```
    ''', ['fnd.tracing'], [
        walk('Set a and b and print them', '', '', 'a = 1\nb = 2\nprint("before: a=" + str(a), "b=" + str(b))', '', [out('before', 'before: a=1 b=2')]),
        walk('Swap using a temporary variable', 'Trace it: temp=1, a=2, b=1.', '', 'temp = a\na = b\nb = temp\nprint("after: a=" + str(a), "b=" + str(b))', '', [out('after', 'before: a=1 b=2\nafter: a=2 b=1')]),
    ]),
    assignment('Doubling', '''
        Start with `x = 1`, double it 5 times in a loop, printing x each time (2, 4, 8, 16, 32).
    ''', ['Prints 2, 4, 8, 16, 32'],
        'x = 1\nfor i in range(5):\n    x = x * 2\n    print(x)', ['fnd.tracing'],
        [out('Prints 2, 4, 8, 16, 32', '2\n4\n8\n16\n32')], ['Print inside the loop.']),
], [('When should you trace code?', 'Whenever the output surprises you.')])
