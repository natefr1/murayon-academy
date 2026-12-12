# MATH120 Module 3: equality and substitution.
MOD[0] = 'm120-m03'

CONCEPTS.update({
    'm120.equality': 'what an equation claims',
    'm120.substitute': 'substitution into formulas',
    'm120.relationships': 'relationships between variables',
})

lesson(1, 'Equations as balanced claims', 15, ['m120.equality'], [
    teach('An equation is a statement', '''
        x + 7 = 12 **claims** the two sides are equal. It's true for x = 5 and false otherwise. Solving means finding the values that make the claim true.

        The fundamental rule: **do the same thing to both sides** and the balance holds. Add, subtract, multiply or divide (by anything except zero) on both sides.

        Note the difference from code: `x = 5` in Python **assigns**; `x == 5` **tests**. The mathematical "=" is the test.
    '''),
    pread('Testing a claim', [
        line('for x in range(3, 8):', ''),
        line('    print(x, x + 7 == 12)', 'Only one value makes it true.'),
    ]),
    teach('Identities and contradictions', '''
        Some equations are true for **every** value: 2(x + 1) = 2x + 2 (an **identity**). Some are true for **none**: x + 1 = x + 2 (a **contradiction**). Most are true for specific values.

        Telling them apart matters: an identity can be used to rewrite expressions; a contradiction means a model's assumptions conflict.
    '''),
    pread('Three kinds of equation', [
        line('xs = range(-50, 51)', ''),
        line('print(all(2 * (x + 1) == 2 * x + 2 for x in xs))', 'Identity: always true.'),
        line('print(any(x + 1 == x + 2 for x in xs))', 'Contradiction: never true.'),
        line('print([x for x in xs if 3 * x - 4 == 11])', 'Conditional: one solution.'),
    ]),
    drill('Equality', [
        P('Which x makes x + 7 = 12 true?', 5, '12 − 7.'),
        P('Is 2(x + 3) = 2x + 6 an identity? (1 = yes, 0 = no)', 1, 'Distribute: both sides match for every x.'),
        P('Does x − 1 = x + 1 have a solution? (1 = yes, 0 = no)', 0, 'Subtract x: −1 = 1, false.'),
        P('3x − 4 = 11. x = ?', 5, 'Add 4, divide by 3.'),
    ]),
    quiz(
        ('What may you do to both sides of an equation?', ['The same operation (not ÷0)', 'Anything different'], 0, ''),
        ('In Python, which tests equality?', ['==', '='], 0, ''),
    ),
    typealong('Solution searcher', '''
        ```
        ```
    ''', ['m120.equality'], pwalks('', [
        ('Search integers from −20 to 20 for solutions of 5x − 3 = 2x + 9', '', 'sols = [x for x in range(-20, 21) if 5 * x - 3 == 2 * x + 9]\nprint(sols)', ''),
        ('Classify an equation as identity, contradiction or conditional over that range', '', 'def classify(f):\n    hits = sum(1 for x in range(-20, 21) if f(x))\n    return "identity" if hits == 41 else "contradiction" if hits == 0 else "conditional"\n\nprint(classify(lambda x: 4 * (x - 1) == 4 * x - 4), classify(lambda x: x == x + 1), classify(lambda x: x * x == 9))', ''),
    ])),
    passign('Brute force', '''
        Print the list of integers x in range(-10, 11) with `x * x - x == 6`.
    ''', 'Prints [-2, 3]', 'print([x for x in range(-10, 11) if x * x - x == 6])', ['m120.equality'], ['A list comprehension with a condition.']),
], [('Identity vs equation?', 'An identity is true for every value; a conditional equation only for specific values.')])

lesson(2, 'Substituting into formulas', 15, ['m120.substitute'], [
    teach('Formulas are reusable relationships', '''
        A formula like v = u + at relates quantities. Substitute what you know, then compute what you don't.

        u = 5 m/s, a = 2 m/s², t = 6 s: v = 5 + 2 × 6 = **17 m/s**.

        Substitute **whole expressions** too: if a = F/m, then v = u + (F/m)t. Replacing a variable with an equivalent expression is how formulas are combined.
    '''),
    pread('Plugging in numbers', [
        line('u, a, t = 5, 2, 6', ''),
        line('print(u + a * t)', ''),
        line('F, m = 600, 300', ''),
        line('print(u + (F / m) * t)', 'Substituting a = F/m.'),
    ]),
    teach('Substituting one formula into another', '''
        Area of a circle A = πr², and r = d/2. Substitute: A = π(d/2)² = πd²/4.

        Now one formula answers questions about diameter directly. Combining formulas by substitution is the core move of engineering derivations.
    '''),
    pread('Area from diameter', [
        line('import math', ''),
        line('d = 0.3', 'metres'),
        line('print(round(math.pi * (d / 2) ** 2, 6), round(math.pi * d ** 2 / 4, 6))', 'Same value, combined formula.'),
    ]),
    drill('Substitution', [
        P('v = u + at with u = 5, a = 2, t = 6', '5+2*6', '5 + 12.', unit='m/s'),
        P('A = πd²/4 for d = 2 (two decimals)', 'math.pi*2**2/4', 'π × 4/4 = π.', tol=0.005),
        P('s = ut + ½at² with u = 0, a = 10, t = 3', '0.5*10*3**2', '½ × 10 × 9.', unit='m'),
        P('F = ma, a = Δv/t. F for m = 1,000 kg, Δv = 20 m/s, t = 4 s', '1000*20/4', 'a = 5, F = 5,000.', unit='N'),
    ]),
    quiz(
        ('If r = d/2, then πr² equals...', ['πd²/4', 'πd²/2'], 0, '(d/2)² = d²/4.'),
        ('Substituting a = F/m into v = u + at gives...', ['v = u + Ft/m', 'v = u + Fm/t'], 0, ''),
    ),
    typealong('Formula chain', '''
        ```
        ```
    ''', ['m120.substitute'], pwalks('', [
        ('Two formulas as functions', '', 'def accel(F, m):\n    return F / m\n\ndef velocity(u, a, t):\n    return u + a * t', ''),
        ('Chain them for a 1,500 kg car pushed with 3,000 N for 5 s from 2 m/s', '', 'print(velocity(2, accel(3000, 1500), 5), "m/s")', ''),
    ])),
    passign('Pipe flow area', '''
        Print the cross-section area πd²/4 of a 0.1 m pipe, rounded to 5 decimals.
    ''', 'Prints 0.00785', 'import math\nprint(round(math.pi * 0.1 ** 2 / 4, 5))', ['m120.substitute'], ['d = 0.1.']),
], [('How are formulas combined?', 'Substitute an expression for a variable it equals.')])

lesson(3, 'Relationships between variables', 15, ['m120.relationships'], [
    teach('How one change affects another', '''
        Before calculating, read the **shape** of a formula:

        - **Direct proportion** y = kx: double x, double y (distance at fixed speed)
        - **Inverse proportion** y = k/x: double x, halve y (time for a fixed distance as speed rises)
        - **Square law** y = kx²: double x, ×4 y (drag, kinetic energy)
        - **Inverse square** y = k/x²: double x, ÷4 y (light intensity, gravity)

        This is the fastest error check there is.
    '''),
    pread('Doubling the input', [
        line('laws = {"direct": lambda x: 3 * x, "inverse": lambda x: 12 / x, "square": lambda x: 2 * x * x, "inverse square": lambda x: 8 / x ** 2}', ''),
        line('for name, f in laws.items(): print(name, f(4) / f(2))', 'The ratio when x goes from 2 to 4.'),
    ]),
    teach('Reading tables for relationships', '''
        Given data, test each shape: constant y/x means direct; constant x·y means inverse; constant y/x² means square law.

        Real data has noise, so look for **approximately** constant ratios.
    '''),
    pread('Which law fits?', [
        line('data = [(1, 2.0), (2, 8.1), (3, 17.9), (4, 32.2)]', ''),
        line('print([round(y / x, 2) for x, y in data])', 'Not constant: not direct.'),
        line('print([round(y / x ** 2, 2) for x, y in data])', 'About 2 each time: a square law.'),
    ]),
    drill('Relationships', [
        P('y = kx². x triples. Factor change in y?', 9, '3².'),
        P('t = d/v. Speed doubles. Factor change in time?', 0.5, 'Inverse: halves.'),
        P('Intensity ∝ 1/r². Distance ×2. Factor change?', 0.25, '1/2².'),
        P('Drag ∝ v². 60 → 90 km/h. Factor change (two decimals)?', '(90/60)**2', '1.5² = 2.25.', tol=0.005),
    ]),
    quiz(
        ('Kinetic energy ½mv²: double v and energy...', ['×4', '×2'], 0, ''),
        ('Constant x·y in a table means...', ['inverse proportion', 'direct proportion'], 0, ''),
    ),
    typealong('Law detector', '''
        ```
        ```
    ''', ['m120.relationships'], pwalks('', [
        ('Measurements of stopping distance against speed', '', 'data = [(20, 3.1), (40, 12.2), (60, 27.4), (80, 48.9)]', ''),
        ('Test direct and square-law ratios and report the steadier one', 'The steadier ratio (smaller spread) is the better fit.', 'def spread(vals):\n    return (max(vals) - min(vals)) / (sum(vals) / len(vals))\n\ndirect = [d / v for v, d in data]\nsquare = [d / v ** 2 for v, d in data]\nprint("direct", round(spread(direct), 3), "square", round(spread(square), 3))', ''),
    ])),
    passign('Inverse law', '''
        For `data = [(1, 60), (2, 30), (3, 20), (6, 10)]`, print the set of x * y values (it should have one element).
    ''', 'Prints {60}', 'data = [(1, 60), (2, 30), (3, 20), (6, 10)]\nprint({x * y for x, y in data})', ['m120.relationships'], ['A set comprehension.']),
], [('Double x in y = k/x²?', 'y becomes a quarter.')])
