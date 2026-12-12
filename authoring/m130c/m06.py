# MATH130 Module 6: quadratic equations.
MOD[0] = 'm130-m06'

CONCEPTS.update({
    'm130.quad-factor': 'solving quadratics by factoring and square roots',
    'm130.complete-square': 'completing the square',
    'm130.quad-formula': 'the quadratic formula and the discriminant',
})

lesson(1, 'Quadratics by factoring and roots', 15, ['m130.quad-factor'], [
    teach('Where quadratics come from', '''
        Quadratics appear whenever something depends on a square: area, falling objects (h = h₀ − ½gt²), kinetic energy, drag, profit with a price-demand trade-off.

        Two easy methods:

        - **Factor** and use the zero-product rule: x² − 5x + 6 = 0 → (x − 2)(x − 3) = 0 → x = 2 or 3
        - **Square root** when there's no x term: 2x² = 50 → x² = 25 → x = ±5

        Always get **zero on one side** before factoring.
    '''),
    pread('Two methods', [
        line('print([x for x in range(-10, 11) if x * x - 5 * x + 6 == 0])', ''),
        line('import math', ''),
        line('print(math.sqrt(50 / 2), -math.sqrt(50 / 2))', ''),
    ]),
    teach('Physical roots', '''
        A ball dropped from 45 m: h = 45 − 4.9t². It lands when h = 0: t² = 45/4.9 → t ≈ ±3.03 s. Only **t ≈ 3.03 s** makes physical sense.

        Mathematics gives every solution; the model decides which ones mean something.
    '''),
    pread('Discarding the negative time', [
        line('import math', ''),
        line('t = math.sqrt(45 / 4.9)', ''),
        line('print(round(t, 2), round(-t, 2), "(negative time: rejected)")', ''),
    ]),
    drill('Solving quadratics', [
        P('Larger root of x² − 5x + 6 = 0', 3, '(x − 2)(x − 3).', eq='x*x-5*x+6 == 0'),
        P('Positive root of 2x² = 50', 5, 'x² = 25.', eq='2*x*x == 50'),
        P('Fall time from 45 m, h = 45 − 4.9t² (two decimals)', 'math.sqrt(45/4.9)', 't = √(45/4.9).', tol=0.005, unit='s'),
        P('Negative root of x² + x − 20 = 0', -5, '(x + 5)(x − 4).', eq='x*x+x-20 == 0'),
    ]),
    quiz(
        ('Before factoring x² = 3x + 10, you should...', ['move everything to one side', 'divide by x'], 0, 'Dividing by x loses the root x = 0 in other problems.'),
        ('x² = 16 has solutions...', ['4 and −4', 'only 4'], 0, ''),
    ),
    typealong('Drop calculator', '''
        ```
        ```
    ''', ['m130.quad-factor'], pwalks('', [
        ('Fall time from a height, keeping only the physical root', '', 'import math\n\ndef fall_time(h, g=9.81):\n    return math.sqrt(2 * h / g)', 'h = ½gt² rearranged.'),
        ('Fall times for several heights', '', 'for h in (5, 20, 45, 100):\n    print(h, "m:", round(fall_time(h), 2), "s")', ''),
    ])),
    passign('Area to side', '''
        A rectangle is 3 m longer than wide with area 70 m². Print the width found by checking widths 1 to 20.
    ''', 'Prints 7', 'print(next(w for w in range(1, 21) if w * (w + 3) == 70))', ['m130.quad-factor'], ['w(w + 3) = 70.']),
], [('Zero-product rule?', 'If ab = 0, then a = 0 or b = 0.')])

lesson(2, 'Completing the square', 18, ['m130.complete-square'], [
    teach('Make a perfect square', '''
        x² + 6x + 2 = 0 doesn't factor nicely. Rewrite the x terms as a perfect square:

        x² + 6x = (x + 3)² − 9 (half the x-coefficient, squared, subtracted back)

        So (x + 3)² − 9 + 2 = 0 → (x + 3)² = 7 → x = −3 ± √7.

        It also reveals the **vertex**: y = (x + 3)² − 7 has its minimum −7 at x = −3. This is the step the quadratic formula is built on.
    '''),
    pread('Vertex form agrees with the original', [
        line('import math', ''),
        line('print(all(x * x + 6 * x + 2 == (x + 3) ** 2 - 7 for x in range(-10, 11)))', ''),
        line('print(-3 + math.sqrt(7), -3 - math.sqrt(7))', 'Both roots.'),
    ]),
    teach('Optimisation without calculus', '''
        Revenue R = p(200 − 4p) = −4p² + 200p. Complete the square: −4(p² − 50p) = −4((p − 25)² − 625) = −4(p − 25)² + 2,500.

        Maximum revenue **$2,500 at p = $25**. The squared term can only reduce it.
    '''),
    pread('Best price', [
        line('R = lambda p: p * (200 - 4 * p)', ''),
        line('print(max(range(0, 51), key=R), R(25))', 'A search agrees with the algebra.'),
    ]),
    drill('Completing the square', [
        P('x² + 6x + 2 = 0: larger root (three decimals)', '-3+math.sqrt(7)', '(x + 3)² = 7.', tol=0.001, eq='x*x+6*x+2 == 0'),
        P('Minimum value of x² − 8x + 20', 4, '(x − 4)² + 4.'),
        P('x where x² − 8x + 20 is smallest', 4, 'The vertex is at x = 4.'),
        P('Best price for R = p(200 − 4p)', 25, '−4(p − 25)² + 2,500.', unit='$'),
    ]),
    quiz(
        ('To complete x² + 10x, add and subtract...', ['25', '100'], 0, '(10/2)².'),
        ('Vertex of y = (x − 2)² + 5?', ['(2, 5)', '(−2, 5)'], 0, ''),
    ),
    typealong('Vertex finder', '''
        ```
        ```
    ''', ['m130.complete-square'], pwalks('', [
        ('Vertex of ax² + bx + c by completing the square', '', 'def vertex(a, b, c):\n    h = -b / (2 * a)\n    return h, a * h * h + b * h + c', ''),
        ('Vertices of several parabolas', '', 'for coeffs in [(1, 6, 2), (1, -8, 20), (-4, 200, 0)]:\n    print(coeffs, vertex(*coeffs))', ''),
    ])),
    passign('Maximum height', '''
        A projectile's height is h(t) = −4.9t² + 19.6t + 2. Print the maximum height using the vertex at t = −b/(2a), rounded to 2 decimals.
    ''', 'Prints 21.6', 'a, b, c = -4.9, 19.6, 2\nt = -b / (2 * a)\nprint(round(a * t * t + b * t + c, 2))', ['m130.complete-square'], ['t = 2 s.']),
], [('Vertex of ax² + bx + c?', 'At x = −b/(2a).')])

lesson(3, 'The quadratic formula', 18, ['m130.quad-formula'], [
    teach('One formula for every quadratic', '''
        Completing the square on ax² + bx + c = 0 in general gives:

        x = (−b ± √(b² − 4ac)) / (2a)

        The **discriminant** D = b² − 4ac decides the count:

        - D > 0: two real roots
        - D = 0: one repeated root
        - D < 0: no real roots (two complex roots, MATH140)

        3x² − 5x − 2 = 0: D = 25 + 24 = 49 → x = (5 ± 7)/6 → **2 or −1/3**.
    '''),
    pread('The formula in code', [
        line('import math', ''),
        line('a, b, c = 3, -5, -2', ''),
        line('D = b * b - 4 * a * c', ''),
        line('print(D, (-b + math.sqrt(D)) / (2 * a), (-b - math.sqrt(D)) / (2 * a))', ''),
    ]),
    teach('A numerical trap', '''
        When b² is much larger than 4ac, one root subtracts two nearly equal numbers and loses precision. Robust code computes the larger-magnitude root with the formula and the other from x₁x₂ = c/a.

        Correct maths can still be bad numerics; MATH310 covers this properly.
    '''),
    pread('Cancellation', [
        line('import math', ''),
        line('a, b, c = 1, 1e8, 1', ''),
        line('naive = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)', ''),
        line('big = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)', ''),
        line('print(naive, c / (a * big))', 'The true small root is about −1e-8.'),
    ]),
    drill('Quadratic formula', [
        P('Discriminant of 3x² − 5x − 2', '25+24', 'b² − 4ac = 25 + 24.'),
        P('Larger root of 3x² − 5x − 2 = 0', 2, '(5 + 7)/6.', eq='3*x*x-5*x-2 == 0'),
        P('Number of real roots of x² + 2x + 5 = 0', 0, 'D = 4 − 20 < 0.'),
        P('Larger root of x² − 4x − 1 = 0 (three decimals)', '2+math.sqrt(5)', '(4 + √20)/2 = 2 + √5.', tol=0.001, eq='x*x-4*x-1 == 0'),
    ]),
    quiz(
        ('D = 0 means...', ['one repeated root', 'no roots'], 0, ''),
        ('The quadratic formula comes from...', ['completing the square', 'Pythagoras'], 0, ''),
    ),
    typealong('Robust quadratic solver', '''
        ```
        ```
    ''', ['m130.quad-formula', 'm130.complete-square'], pwalks('', [
        ('Solve ax² + bx + c = 0 using the stable form', '', 'import math\n\ndef roots(a, b, c):\n    D = b * b - 4 * a * c\n    if D < 0:\n        return []\n    q = -(b + math.copysign(math.sqrt(D), b)) / 2\n    r1 = q / a\n    r2 = c / q if q != 0 else r1\n    return sorted({r1, r2})', 'Adds numbers of the same sign, so nothing cancels.'),
        ('Solve several equations, including the troublesome one', '', 'for eq in [(3, -5, -2), (1, 2, 5), (1, -4, 4), (1, 1e8, 1)]:\n    print(eq, roots(*eq))', ''),
    ])),
    passign('Two roots', '''
        Print the sorted roots of 2x² + 3x − 2 = 0 using the quadratic formula.
    ''', 'Prints [-2.0, 0.5]', 'import math\na, b, c = 2, 3, -2\nD = b * b - 4 * a * c\nprint(sorted([(-b + math.sqrt(D)) / (2 * a), (-b - math.sqrt(D)) / (2 * a)]))', ['m130.quad-formula'], ['D = 25.']),
], [('What does the discriminant tell you?', 'The number of real roots: positive two, zero one, negative none.')])
