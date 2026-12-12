# MATH130 Module 5: polynomials and factoring.
MOD[0] = 'm130-m05'

CONCEPTS.update({
    'm130.poly-ops': 'polynomial arithmetic',
    'm130.factor-trinomial': 'factoring trinomials',
    'm130.factor-patterns': 'special factoring patterns',
})

lesson(1, 'Polynomial arithmetic', 18, ['m130.poly-ops'], [
    teach('Sums of power terms', '''
        A **polynomial** is a sum of terms cxⁿ with whole-number n: 3x³ − 2x + 5. Its **degree** is the highest power (3).

        - **Add/subtract**: combine like powers
        - **Multiply**: every term by every term, then collect: (x + 2)(x² − x + 3) = x³ + x² + x + 6

        Polynomials model curved relationships (drag, stopping distance, cost curves) and approximate almost any smooth function (Taylor series, MATH220).
    '''),
    pread('Polynomials as coefficient lists', [
        line('p = [2, 1]', 'x + 2, lowest power first.'),
        line('q = [3, -1, 1]', 'x² − x + 3.'),
        line('out = [0] * (len(p) + len(q) - 1)', ''),
        line('for i, a in enumerate(p):', ''),
        line('    for j, b in enumerate(q): out[i + j] += a * b', 'xⁱ · xʲ = xⁱ⁺ʲ.'),
        line('print(out)', '6 + x + x² + x³.'),
    ]),
    teach('Degree tells the shape', '''
        Multiplying adds degrees; adding keeps the highest. A degree-n polynomial has at most n real roots and at most n − 1 turning points.

        For large |x| the highest-degree term dominates: 2x³ − 100x² behaves like 2x³ once x is big enough.
    '''),
    pread('The leading term takes over', [
        line('f = lambda x: 2 * x ** 3 - 100 * x ** 2', ''),
        line('for x in (10, 100, 1000): print(x, round(f(x) / (2 * x ** 3), 3))', 'The ratio approaches 1.'),
    ]),
    drill('Polynomials', [
        P('Degree of (x² + 1)(x³ − 4)', 5, 'Degrees add: 2 + 3.'),
        P('Coefficient of x in (x + 2)(x² − x + 3)', 1, '2·(−x) + x·3 = x.'),
        P('(3x² − 2x + 5) − (x² + 4x − 1): coefficient of x', -6, '−2x − 4x.'),
        P('Value of x³ + x² + x + 6 at x = 2', '8+4+2+6', '20.'),
    ]),
    quiz(
        ('Multiplying a degree-2 by a degree-3 polynomial gives degree...', ['5', '6'], 0, ''),
        ('For huge x, 2x³ − 100x² behaves like...', ['2x³', '−100x²'], 0, ''),
    ),
    typealong('Polynomial multiplier', '''
        ```
        ```
    ''', ['m130.poly-ops'], pwalks('', [
        ('Multiply coefficient lists', '', 'def pmul(p, q):\n    out = [0] * (len(p) + len(q) - 1)\n    for i, a in enumerate(p):\n        for j, b in enumerate(q):\n            out[i + j] += a * b\n    return out', ''),
        ('Expand (x − 1)(x + 1)(x + 2) and check at x = 3', '', 'r = pmul(pmul([-1, 1], [1, 1]), [2, 1])\nprint(r, sum(c * 3 ** k for k, c in enumerate(r)), (3 - 1) * (3 + 1) * (3 + 2))', ''),
    ])),
    passign('Evaluate with Horner', '''
        Evaluate 2x³ − 3x² + 4x − 5 at x = 3 with Horner's method: start with `r = 0` and for each coefficient from highest to lowest do `r = r * x + c`. Print r.
    ''', 'Prints 34', 'r = 0\nfor c in [2, -3, 4, -5]:\n    r = r * 3 + c\nprint(r)', ['m130.poly-ops'], ['54 − 27 + 12 − 5.']),
], [('Degree of a product?', 'The sum of the degrees.')])

lesson(2, 'Factoring trinomials', 18, ['m130.factor-trinomial'], [
    teach('Undo the expansion', '''
        x² + 7x + 12 came from (x + a)(x + b) = x² + (a + b)x + ab. Find two numbers that **multiply to 12 and add to 7**: 3 and 4.

        x² + 7x + 12 = (x + 3)(x + 4).

        Signs: if the constant is negative, the numbers have opposite signs: x² − x − 12 = (x − 4)(x + 3).

        With a leading coefficient (6x² + x − 2), find numbers multiplying to 6 × (−2) = −12 and adding to 1: 4 and −3, then split the middle term and group.
    '''),
    pread('Searching for the pair', [
        line('b, c = 7, 12', 'x² + bx + c'),
        line('print([(p, c // p) for p in range(-c, c + 1) if p and c % p == 0 and p + c // p == b])', ''),
        line('x = 5', ''),
        line('print(x * x + 7 * x + 12 == (x + 3) * (x + 4))', ''),
    ]),
    teach('Why factor: roots', '''
        A product is zero only if a factor is zero. (x + 3)(x + 4) = 0 → x = −3 or x = −4.

        Factored form shows the **roots** directly; expanded form shows the **intercept** (c). Both are the same function.
    '''),
    pread('Roots from factors', [
        line('f = lambda x: x * x - x - 12', ''),
        line('print([x for x in range(-10, 11) if f(x) == 0])', 'From (x − 4)(x + 3).'),
    ]),
    drill('Factoring', [
        P('x² + 7x + 12 = (x + 3)(x + ?)', 4, '3 × 4 = 12, 3 + 4 = 7.'),
        P('Larger root of x² − x − 12 = 0', 4, '(x − 4)(x + 3).', eq='x*x-x-12 == 0'),
        P('Smaller root of x² + 2x − 15 = 0', -5, '(x + 5)(x − 3).', eq='x*x+2*x-15 == 0'),
        P('Positive root of 6x² + x − 2 = 0 (as a decimal)', 0.5, '(2x − 1)(3x + 2).', eq='6*x*x+x-2 == 0'),
    ]),
    quiz(
        ('To factor x² + bx + c, find numbers that...', ['multiply to c and add to b', 'add to c and multiply to b'], 0, ''),
        ('Roots of (x − 2)(x + 7) = 0?', ['2 and −7', '−2 and 7'], 0, ''),
    ),
    typealong('Trinomial factorer', '''
        ```
        ```
    ''', ['m130.factor-trinomial'], pwalks('', [
        ('Find integer p, q with p·q = c and p + q = b', '', 'def factor(b, c):\n    for p in range(-abs(c), abs(c) + 1):\n        if p and c % p == 0 and p + c // p == b:\n            return p, c // p\n    return None', ''),
        ('Factor several trinomials and print their roots', '', 'for b, c in [(7, 12), (-1, -12), (2, -15), (1, 1)]:\n    f = factor(b, c)\n    print((b, c), f, None if f is None else sorted([-f[0], -f[1]]))', 'x² + x + 1 has no integer factorization.'),
    ])),
    passign('Roots by search', '''
        Print the sorted integer roots of x² − 5x − 14 = 0 by checking x in range(-20, 21).
    ''', 'Prints [-2, 7]', 'print(sorted(x for x in range(-20, 21) if x * x - 5 * x - 14 == 0))', ['m130.factor-trinomial'], ['(x − 7)(x + 2).']),
], [('Factoring x² + bx + c?', 'Find two numbers whose product is c and sum is b.')])

lesson(3, 'Special patterns', 15, ['m130.factor-patterns'], [
    teach('Patterns to recognise on sight', '''
        - **Difference of squares**: a² − b² = (a − b)(a + b). x² − 49 = (x − 7)(x + 7)
        - **Perfect square**: a² ± 2ab + b² = (a ± b)². x² + 10x + 25 = (x + 5)²
        - **Common factor first**: 3x² − 27 = 3(x² − 9) = 3(x − 3)(x + 3)

        a² + b² does **not** factor over the real numbers. Spotting these saves the search for pairs entirely; you used the first one already for 47 × 53.
    '''),
    pread('Checking the patterns', [
        line('xs = range(-20, 21)', ''),
        line('print(all(x * x - 49 == (x - 7) * (x + 7) for x in xs))', ''),
        line('print(all(x * x + 10 * x + 25 == (x + 5) ** 2 for x in xs))', ''),
        line('print(all(3 * x * x - 27 == 3 * (x - 3) * (x + 3) for x in xs))', ''),
    ]),
    teach('Factor completely', '''
        Keep factoring until nothing more factors: x⁴ − 16 = (x² − 4)(x² + 4) = (x − 2)(x + 2)(x² + 4).

        Always pull out a common factor first; it makes the remaining pattern visible.
    '''),
    pread('Complete factorization', [
        line('xs = range(-10, 11)', ''),
        line('print(all(x ** 4 - 16 == (x - 2) * (x + 2) * (x * x + 4) for x in xs))', ''),
    ]),
    drill('Patterns', [
        P('x² − 49 = (x − 7)(x + ?)', 7, 'Difference of squares.'),
        P('x² + 10x + 25 = (x + ?)²', 5, '5² = 25, 2·5 = 10.'),
        P('99 × 101 using a² − b²', '99*101', '100² − 1² = 9,999.'),
        P('Positive real root of x⁴ − 16 = 0', 2, '(x − 2)(x + 2)(x² + 4).', eq='x**4-16 == 0'),
    ]),
    quiz(
        ('Does x² + 9 factor over the reals?', ['No', 'Yes, (x + 3)²'], 0, ''),
        ('First step for 5x² − 20?', ['Take out the common factor 5', 'Use the quadratic formula'], 0, ''),
    ),
    typealong('Pattern spotter', '''
        ```
        ```
    ''', ['m130.factor-patterns'], pwalks('', [
        ('Recognise difference of squares and perfect squares from coefficients (x² + bx + c)', '', 'import math\n\ndef pattern(b, c):\n    if b == 0 and c < 0 and math.isqrt(-c) ** 2 == -c:\n        return f"(x - {math.isqrt(-c)})(x + {math.isqrt(-c)})"\n    if c > 0 and math.isqrt(c) ** 2 == c and abs(b) == 2 * math.isqrt(c):\n        return f"(x {\'+\' if b > 0 else \'-\'} {math.isqrt(c)})^2"\n    return "no special pattern"', ''),
        ('Classify several quadratics', '', 'for b, c in [(0, -49), (10, 25), (-6, 9), (3, 2), (0, 9)]:\n    print((b, c), pattern(b, c))', ''),
    ])),
    passign('Mental product', '''
        Print 48 × 52 computed as `50 ** 2 - 2 ** 2`.
    ''', 'Prints 2496', 'print(50 ** 2 - 2 ** 2)', ['m130.factor-patterns'], ['Difference of squares.']),
], [('Difference of squares?', 'a² − b² = (a − b)(a + b).')])
