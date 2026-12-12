# MATH120 Module 2: simplifying.
MOD[0] = 'm120-m02'

CONCEPTS.update({
    'm120.like-terms': 'combining like terms',
    'm120.distribute': 'the distributive law',
    'm120.factor-out': 'factoring out a common factor',
})

lesson(1, 'Like terms', 15, ['m120.like-terms'], [
    teach('Only identical variable parts combine', '''
        **Like terms** have exactly the same variable part: 3x and 5x, or 2ab and −ab. Combine them by adding coefficients: 3x + 5x = 8x.

        Unlike terms stay separate: 3x + 5y can't be simplified, and neither can x² + x.

        Think of units: 3 metres + 5 metres = 8 metres, but 3 metres + 5 seconds is just that.

        7a + 2b − 3a + b = (7 − 3)a + (2 + 1)b = **4a + 3b**.
    '''),
    pread('Collecting coefficients by variable part', [
        line('terms = [(7, "a"), (2, "b"), (-3, "a"), (1, "b")]', ''),
        line('collected = {}', ''),
        line('for c, var in terms: collected[var] = collected.get(var, 0) + c', ''),
        line('print(collected)', '4a + 3b.'),
    ]),
    teach('Simplification never changes the value', '''
        A simplified expression must give the **same value for every input**. That gives a free check: pick a random value, evaluate both forms, compare.

        7a + 2b − 3a + b and 4a + 3b at a = 2, b = 5: 14 + 10 − 6 + 5 = 23, and 8 + 15 = 23. ✓
    '''),
    pread('Checking with values', [
        line('import random', ''),
        line('ok = all((7 * a + 2 * b - 3 * a + b) == (4 * a + 3 * b) for a, b in ((random.randint(-9, 9), random.randint(-9, 9)) for _ in range(100)))', ''),
        line('print(ok)', ''),
    ]),
    drill('Like terms', [
        P('7a + 2b − 3a + b at a = 2, b = 5', '7*2+2*5-3*2+5', 'Simplify first: 4a + 3b = 8 + 15.'),
        P('Coefficient of x after simplifying 5x − 8 + 2x + 3', 7, '5x + 2x = 7x.'),
        P('Constant term after simplifying 5x − 8 + 2x + 3', -5, '−8 + 3.'),
        P('Coefficient of x² after simplifying 3x² + x − x² + 4x', 2, '3x² − x² = 2x².'),
    ]),
    quiz(
        ('Can 3x + 3x² be combined?', ['No', 'Yes, to 6x³'], 0, 'Different variable parts.'),
        ('2ab − ab = ?', ['ab', '2'], 0, ''),
    ),
    typealong('Term collector', '''
        ```
        ```
    ''', ['m120.like-terms'], pwalks('', [
        ('Terms with coefficient and variable part', '', 'terms = [(5, "x"), (-8, ""), (2, "x"), (3, ""), (1, "x2")]', '"" is the constant, "x2" means x².'),
        ('Collect and print the simplified coefficients', '', 'out = {}\nfor c, v in terms:\n    out[v] = out.get(v, 0) + c\nprint(out)', ''),
    ])),
    passign('Simplify and check', '''
        Check that `3*x + 2*y - x + 4*y` equals `2*x + 6*y` for all integers x, y from −5 to 5 and print the result.
    ''', 'Prints True', 'print(all(3 * x + 2 * y - x + 4 * y == 2 * x + 6 * y for x in range(-5, 6) for y in range(-5, 6)))', ['m120.like-terms'], ['Nested generator over both ranges.']),
], [('What makes terms "like"?', 'They have exactly the same variables raised to the same powers.')])

lesson(2, 'The distributive law', 18, ['m120.distribute'], [
    teach('Multiplying a sum', '''
        a(b + c) = ab + ac. A factor outside parentheses multiplies **every** term inside:

        3(2x − 5) = 6x − 15
        −2(x − 4) = −2x + 8 (a negative outside flips every sign)

        It's the same law as the area model for 34 × 26. Most algebra errors are a distributed factor that missed a term, usually the last one.
    '''),
    pread('Distribution checked numerically', [
        line('x = 7', ''),
        line('print(3 * (2 * x - 5), 6 * x - 15)', ''),
        line('print(-2 * (x - 4), -2 * x + 8)', 'The sign flips on both terms.'),
    ]),
    teach('Expanding two brackets', '''
        (x + 3)(x + 5): every term in the first multiplies every term in the second:

        x·x + x·5 + 3·x + 3·5 = x² + 8x + 15

        Four products, then collect like terms. The mental trick 47 × 53 = 50² − 3² is this expansion with x = 50.
    '''),
    pread('Four products', [
        line('for x in (0, 1, 10):', ''),
        line('    print((x + 3) * (x + 5), x * x + 8 * x + 15)', ''),
    ]),
    drill('Distribution', [
        P('3(2x − 5) at x = 7', '3*(2*7-5)', '6x − 15 = 42 − 15.'),
        P('Constant term of −2(x − 4)', 8, '−2 × −4 = +8.'),
        P('Coefficient of x in (x + 3)(x + 5)', 8, '5x + 3x.'),
        P('Constant term of (x − 6)(x + 2)', -12, '−6 × 2.'),
    ]),
    quiz(
        ('−(x − 3) = ?', ['−x + 3', '−x − 3'], 0, ''),
        ('(x + 2)(x + 3) has how many products before collecting?', ['4', '2'], 0, ''),
    ),
    typealong('Bracket expander', '''
        ```
        ```
    ''', ['m120.distribute'], pwalks('', [
        ('Expand (a·x + b)(c·x + d) into x² , x and constant coefficients', '', 'def expand(a, b, c, d):\n    return a * c, a * d + b * c, b * d', ''),
        ('Expand a few and check numerically at x = 3', '', 'for a, b, c, d in [(1, 3, 1, 5), (2, -1, 1, 4), (1, -6, 1, 2)]:\n    p, q, r = expand(a, b, c, d)\n    x = 3\n    print((p, q, r), (a * x + b) * (c * x + d) == p * x * x + q * x + r)', ''),
    ])),
    passign('Expand and evaluate', '''
        Print the x coefficient of (2x + 3)(x − 4) computed as `a * d + b * c` with a=2, b=3, c=1, d=−4.
    ''', 'Prints -5', 'a, b, c, d = 2, 3, 1, -4\nprint(a * d + b * c)', ['m120.distribute'], ['−8 + 3.']),
], [('Distributive law?', 'a(b + c) = ab + ac: the outside factor multiplies every term.')])

lesson(3, 'Factoring out', 15, ['m120.factor-out'], [
    teach('Distribution in reverse', '''
        **Factoring out** pulls a common factor from every term:

        6x + 15 = 3(2x + 5)
        4x² − 8x = 4x(x − 2)

        Find the GCF of the coefficients and the lowest power of each shared variable. Check by distributing back.

        Factored forms reveal structure: P = I²R + IR₀ = I(IR + R₀) shows the current appears in both losses.
    '''),
    pread('Factor, then distribute back', [
        line('import math', ''),
        line('print(math.gcd(6, 15), math.gcd(4, 8))', ''),
        line('x = 5', ''),
        line('print(6 * x + 15 == 3 * (2 * x + 5), 4 * x * x - 8 * x == 4 * x * (x - 2))', ''),
    ]),
    teach('Why factor?', '''
        A product is zero when any factor is zero: 4x(x − 2) = 0 means x = 0 or x = 2. You'll use this to solve equations in Algebra I.

        Factored forms also compute faster: x(x(2x + 3) − 5) evaluates a cubic with fewer multiplications (Horner's method).
    '''),
    pread("Horner's method", [
        line('x = 1.7', ''),
        line('print(2 * x ** 3 + 3 * x ** 2 - 5 * x, x * (x * (2 * x + 3) - 5))', 'Same value, fewer operations.'),
    ]),
    drill('Factoring out', [
        P('Factor 6x + 15 = k(2x + 5). k = ?', 3, 'GCF of 6 and 15.'),
        P('4x² − 8x = 4x(x − ?)', 2, '8x ÷ 4x = 2.'),
        P('GCF of 12a²b and 18ab²: its coefficient', 6, 'GCF(12, 18) = 6; the full GCF is 6ab.'),
        P('Solutions of 4x(x − 2) = 0: their sum', 2, 'x = 0 or x = 2.'),
    ]),
    quiz(
        ('Factor 10x − 25.', ['5(2x − 5)', '5(2x − 25)'], 0, ''),
        ('How do you check a factorization?', ['Distribute it back', 'Square it'], 0, ''),
    ),
    typealong('Common factor finder', '''
        ```
        ```
    ''', ['m120.factor-out'], pwalks('', [
        ('Coefficients of a linear expression', '', 'import math\nexprs = [(6, 15), (14, -21), (9, 12)]', '(a, b) means ax + b.'),
        ('Print each in factored form', '', 'for a, b in exprs:\n    g = math.gcd(a, b)\n    print(f"{a}x + {b} = {g}({a // g}x + {b // g})")', ''),
    ])),
    passign('Horner check', '''
        Check that `3*x**3 - x + 4` equals `x*(3*x*x - 1) + 4` for x in range(-10, 11) and print the result.
    ''', 'Prints True', 'print(all(3 * x ** 3 - x + 4 == x * (3 * x * x - 1) + 4 for x in range(-10, 11)))', ['m120.factor-out'], ['Use all().']),
], [('Factoring out?', 'Write each term as GCF × something and pull the GCF outside parentheses.')])
