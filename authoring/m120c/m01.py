# MATH120 Module 1: variables and expressions.
MOD[0] = 'm120-m01'

CONCEPTS.update({
    'm120.variables': 'variables and constants',
    'm120.terms': 'terms, coefficients and notation',
    'm120.evaluate': 'evaluating expressions',
})

lesson(1, 'Variables: names for unknown or changing values', 15, ['m120.variables'], [
    teach('Why algebra exists', '''
        Arithmetic answers one question: 3 × 12 = 36. Algebra answers **every question of a kind at once**.

        "Cost = 3 × hours" works for any number of hours. The letter is a **variable**: a name for a value that is unknown or can change. A **constant** stays fixed: 3 here, π, g = 9.81 m/s².

        You already use variables: `hours = 12` in code is exactly this idea. Algebra is the discipline of reasoning about such relationships before the numbers are known.
    '''),
    pread('One rule, many values', [
        line('rate = 3', 'A constant: dollars per hour.'),
        line('for hours in (1, 4, 12):', 'The variable takes several values.'),
        line('    print(hours, rate * hours)', ''),
    ]),
    teach('Choosing good names', '''
        Mathematics uses single letters (x, t, v) because formulas get long; code uses descriptive names because programs get long. Both should be **consistent**: the same letter always means the same quantity, with stated units.

        Convention: t for time, v for velocity, m for mass, n for a count. Writing "let t be the time in seconds" removes half of all ambiguity.
    '''),
    pread('Same formula, two styles', [
        line('m, v = 1200, 25', 'Mass in kg, speed in m/s.'),
        line('mass_kg, speed_ms = m, v', ''),
        line('print(0.5 * m * v ** 2 == 0.5 * mass_kg * speed_ms ** 2)', 'The names change nothing but readability.'),
    ]),
    drill('Variables', [
        P('Cost = 3h. Cost for h = 12?', '3*12', 'Substitute 12 for h.', unit='$'),
        P('d = 60t (km, hours). d when t = 2.5?', '60*2.5', '60 × 2.5 = 150.', unit='km'),
        P('A formula has v = 25 and m = 1200. What is ½mv²?', '0.5*1200*25**2', '600 × 625 = 375,000.', unit='J'),
    ]),
    quiz(
        ('In "cost = 3h", which is the variable?', ['h', '3'], 0, ''),
        ('g = 9.81 m/s² is...', ['a constant', 'a variable'], 0, 'It does not change in the problem.'),
    ),
    typealong('Formula table', '''
        ```
        ```
    ''', ['m120.variables'], pwalks('', [
        ('A function for distance at constant speed', '', 'def distance(speed_kmh, hours):\n    return speed_kmh * hours', ''),
        ('Print distances for several times', '', 'for t in (0.5, 1, 2.5):\n    print(t, "h ->", distance(60, t), "km")', ''),
    ])),
    passign('Kinetic energy', '''
        Write `def kinetic(m, v)` returning ½mv² and print `kinetic(80, 9)`.
    ''', 'Prints 3240.0', 'def kinetic(m, v):\n    return 0.5 * m * v ** 2\n\nprint(kinetic(80, 9))', ['m120.variables'], ['0.5 * m * v ** 2']),
], [('Variable vs constant?', 'A variable can change or is unknown; a constant is fixed in the problem.')])

lesson(2, 'Terms and coefficients', 15, ['m120.terms'], [
    teach('Reading an expression', '''
        In 4x² − 3x + 7:

        - **Terms** are the parts joined by + or −: 4x², −3x, 7
        - The **coefficient** is the number multiplying the variable: 4 and −3
        - 7 is a **constant term**
        - The **exponent** 2 says x is squared

        Notation: 4x means 4 × x; xy means x × y; x² means x × x. In code you must write the multiplication: `4 * x ** 2 - 3 * x + 7`.
    '''),
    pread('Terms as data', [
        line('terms = [(4, 2), (-3, 1), (7, 0)]', '(coefficient, exponent) for 4x² − 3x + 7.'),
        line('x = 2', ''),
        line('print([c * x ** e for c, e in terms], sum(c * x ** e for c, e in terms))', 'Each term, then the total.'),
    ]),
    teach('Signs belong to the term after them', '''
        In 5 − 2x, the term is **−2x**, coefficient −2. Treat subtraction as adding a negative term; this prevents most sign errors when rearranging.

        A variable with no number in front has coefficient 1 (x = 1x), and −x has coefficient −1.
    '''),
    pread('Coefficients including the sign', [
        line('expr = {"x": -2, "const": 5}', '5 − 2x.'),
        line('for x in (0, 1, 3):', ''),
        line('    print(x, expr["const"] + expr["x"] * x)', ''),
    ]),
    drill('Terms and coefficients', [
        P('Coefficient of x in 7 − 5x', -5, 'The sign belongs to the term: −5x.'),
        P('How many terms in 3a² − 2ab + b − 9?', 4, '3a², −2ab, b, −9.'),
        P('Value of 4x² − 3x + 7 at x = 2', '4*2**2-3*2+7', '16 − 6 + 7 = 17.'),
        P('Coefficient of y in −y + 3', -1, '−y = −1·y.'),
    ]),
    quiz(
        ('In 6x³ − x + 2, the coefficient of x is...', ['−1', '1'], 0, ''),
        ('How do you write 4x² in Python?', ['4 * x ** 2', '4x^2'], 0, ''),
    ),
    typealong('Polynomial evaluator', '''
        ```
        ```
    ''', ['m120.terms'], pwalks('', [
        ('Represent 2x³ − 5x + 1 as coefficient-exponent pairs', '', 'poly = [(2, 3), (-5, 1), (1, 0)]', ''),
        ('Evaluate it for x from −2 to 2', '', 'for x in range(-2, 3):\n    print(x, sum(c * x ** e for c, e in poly))', ''),
    ])),
    passign('Count terms', '''
        Given `poly = [(3, 2), (-2, 1), (0, 0), (9, 0)]`, print how many terms have a non-zero coefficient.
    ''', 'Prints 3', 'poly = [(3, 2), (-2, 1), (0, 0), (9, 0)]\nprint(sum(1 for c, e in poly if c != 0))', ['m120.terms'], ['Skip zero coefficients.']),
], [('What is a coefficient?', 'The number multiplying a variable in a term, including its sign.')])

lesson(3, 'Evaluating expressions', 15, ['m120.evaluate'], [
    teach('Substitute, then follow the order', '''
        To evaluate 3x² − 2xy + y when x = −2, y = 5:

        1. Replace each variable **in parentheses**: 3(−2)² − 2(−2)(5) + 5
        2. Follow the order of operations: 3 × 4 + 20 + 5 = **37**

        The parentheses matter: −2² is −4 but (−2)² is 4. Most evaluation errors are lost negative signs.
    '''),
    pread('Parentheses protect the sign', [
        line('x, y = -2, 5', ''),
        line('print(3 * x ** 2 - 2 * x * y + y)', 'Python substitutes the value, sign included.'),
        line('print(-2 ** 2, (-2) ** 2)', 'Written out by hand, you need the parentheses yourself.'),
    ]),
    teach('Evaluating formulas with units', '''
        Engineering formulas are expressions with units attached. P = I²R for I = 3 A, R = 8 Ω: P = 9 × 8 = **72 W**.

        Carry units through: A² × Ω = W. A unit that doesn't come out right means a wrong formula or wrong substitution.
    '''),
    pread('Power dissipated in a resistor', [
        line('I, R = 3, 8', 'amps, ohms'),
        line('print(I ** 2 * R, "W")', ''),
        line('print((2 * I) ** 2 * R / (I ** 2 * R))', 'Doubling the current quadruples the power.'),
    ]),
    drill('Evaluation', [
        P('3x² − 2xy + y at x = −2, y = 5', '3*(-2)**2-2*(-2)*5+5', '12 + 20 + 5.'),
        P('P = I²R with I = 3 A, R = 8 Ω', '3**2*8', '9 × 8.', unit='W'),
        P('(a + b)/(a − b) at a = 7, b = 3', '(7+3)/(7-3)', '10/4.'),
        P('−x² at x = 4', '-(4**2)', 'The square applies to x before the minus: −16.'),
    ]),
    quiz(
        ('(−3)² = ?', ['9', '−9'], 0, ''),
        ('−3² = ?', ['−9', '9'], 0, 'The exponent applies first.'),
    ),
    typealong('Expression checker', '''
        ```
        ```
    ''', ['m120.evaluate', 'm120.terms'], pwalks('', [
        ('An expression as a Python function', '', 'def f(x, y):\n    return 3 * x ** 2 - 2 * x * y + y', ''),
        ('Evaluate on a grid of values', '', 'for x in (-2, 0, 2):\n    print(x, [f(x, y) for y in (-1, 0, 5)])', ''),
    ])),
    passign('Ohm\'s law power', '''
        Print the power `V ** 2 / R` for V = 12 and R = 4.
    ''', 'Prints 36.0', 'V, R = 12, 4\nprint(V ** 2 / R)', ['m120.evaluate'], ['144 / 4.']),
], [('Rule for substituting a negative value?', 'Put it in parentheses, then follow the order of operations.')])
