# MATH130 Module 1: linear equations.
MOD[0] = 'm130-m01'

CONCEPTS.update({
    'm130.multistep': 'multistep linear equations',
    'm130.eq-fractions': 'equations with fractions',
    'm130.solution-types': 'one, none or infinitely many solutions',
})

lesson(1, 'Multistep equations', 18, ['m130.multistep'], [
    teach('A reliable order', '''
        For any linear equation:

        1. **Clear parentheses** (distribute)
        2. **Clear fractions** (multiply by the LCD)
        3. **Collect** x terms on one side, constants on the other
        4. **Divide** by the coefficient
        5. **Check** in the original

        4(x − 2) − 3 = 2x + 9 → 4x − 11 = 2x + 9 → 2x = 20 → **x = 10**. Check: 4(8) − 3 = 29 = 2(10) + 9 ✓.
    '''),
    pread('Exact solving with fractions', [
        line('from fractions import Fraction as F', ''),
        line('a, b = 4 - 2, 9 + 11', 'After distributing and collecting: 2x = 20.'),
        line('x = F(b, a)', ''),
        line('print(x, 4 * (x - 2) - 3 == 2 * x + 9)', ''),
    ]),
    teach('Linear means a straight-line relationship', '''
        "Linear" means x appears only to the first power, never squared, never in a denominator. That guarantees at most one solution (unless the equation is an identity), and the steps above always work.

        Linear models are everywhere: cost = fixed + rate × units, thermal expansion ΔL = αL₀ΔT, Ohm's law V = IR.
    '''),
    pread('Thermal expansion', [
        line('alpha, L0 = 12e-6, 25.0', 'Steel: per °C; metres.'),
        line('dT = 0.012 / (alpha * L0)', 'Temperature rise that gives 12 mm of expansion.'),
        line('print(round(dT, 1), "°C")', ''),
    ]),
    drill('Multistep', [
        P('4(x − 2) − 3 = 2x + 9', 10, '4x − 11 = 2x + 9.', eq='4*(x-2)-3 == 2*x+9'),
        P('3(2x + 1) = 4x + 15', 6, '6x + 3 = 4x + 15 → 2x = 12.', eq='3*(2*x+1) == 4*x+15'),
        P('7 − 2(x − 1) = x', 3, '9 − 2x = x → 3x = 9.', eq='7-2*(x-1) == x'),
        P('5x − (2x − 8) = 26', 6, '3x + 8 = 26.', eq='5*x-(2*x-8) == 26'),
    ]),
    quiz(
        ('First step for 3(x − 4) = 2x + 1?', ['Distribute the 3', 'Divide by 3'], 0, 'Either works, but distributing avoids fractions.'),
        ('An equation is linear when...', ['x appears only to the first power', 'it has fractions'], 0, ''),
    ),
    typealong('Symbolic-free solver', '''
        ```
        ```
    ''', ['m130.multistep'], pwalks('', [
        ('Represent each side as (coefficient of x, constant) and solve', '', 'from fractions import Fraction as F\n\ndef solve(left, right):\n    (a, b), (c, d) = left, right\n    return F(d - b, a - c)', 'ax + b = cx + d gives x = (d − b)/(a − c).'),
        ('4(x − 2) − 3 = 2x + 9 becomes (4, −11) = (2, 9)', '', 'x = solve((4, -11), (2, 9))\nprint(x, 4 * (x - 2) - 3 == 2 * x + 9)', ''),
    ])),
    passign('Expansion gap', '''
        A 40 m steel rail (α = 12e-6 per °C) needs a gap equal to its expansion over a 35 °C rise. Print the gap in mm rounded to 1 decimal.
    ''', 'Prints 16.8', 'print(round(12e-6 * 40 * 35 * 1000, 1))', ['m130.multistep'], ['ΔL = αL₀ΔT, then × 1000 for mm.']),
], [('Order for solving linear equations?', 'Distribute, clear fractions, collect, divide, check.')])

lesson(2, 'Equations with fractions', 15, ['m130.eq-fractions'], [
    teach('Clear them first', '''
        Multiply **every term** on both sides by the least common denominator:

        x/3 + x/4 = 7 → ×12 → 4x + 3x = 84 → x = 12

        The classic error is multiplying only some terms. Draw an arrow to each term as you multiply.

        Decimals work the same way: 0.2x + 1.5 = 0.7 → ×10 → 2x + 15 = 7 → x = −4.
    '''),
    pread('Clearing denominators', [
        line('import math', ''),
        line('lcd = math.lcm(3, 4)', ''),
        line('print(lcd, 84 / (lcd // 3 + lcd // 4))', '4x + 3x = 84.'),
        line('x = 12', ''),
        line('print(x / 3 + x / 4)', 'Check: 7.'),
    ]),
    teach('Work-rate problems', '''
        One pump fills a tank in 3 h, another in 6 h. Together, in t hours, each does a fraction of the job:

        t/3 + t/6 = 1 → ×6 → 2t + t = 6 → **t = 2 h**.

        Rates add; times don't.
    '''),
    pread('Rates add', [
        line('from fractions import Fraction as F', ''),
        line('rate = F(1, 3) + F(1, 6)', 'Tanks per hour together.'),
        line('print(rate, 1 / rate)', ''),
    ]),
    drill('Fractions in equations', [
        P('x/3 + x/4 = 7', 12, 'LCD 12: 4x + 3x = 84.', eq='x/3+x/4 == 7'),
        P('0.2x + 1.5 = 0.7', -4, '×10: 2x + 15 = 7.', eq='0.2*x+1.5 == 0.7'),
        P('(x + 2)/5 = (x − 1)/2', 3, 'Cross-multiply: 2x + 4 = 5x − 5, so 3x = 9.', eq='(x+2)/5 == (x-1)/2'),
        P('Pumps fill in 3 h and 6 h. Hours together?', 2, '1/3 + 1/6 = 1/2 per hour.', unit='h'),
    ]),
    quiz(
        ('Multiplying by the LCD must apply to...', ['every term', 'only fractions'], 0, ''),
        ('Two machines do a job in 4 h and 4 h. Together?', ['2 h', '8 h'], 0, ''),
    ),
    typealong('Work-rate calculator', '''
        ```
        ```
    ''', ['m130.eq-fractions'], pwalks('', [
        ('Individual times for each worker', '', 'from fractions import Fraction as F\ntimes = [F(3), F(6), F(4)]', ''),
        ('Combined time = 1 / sum of rates', '', 'rate = sum(1 / t for t in times)\nprint("together:", 1 / rate, "h =", float(1 / rate), "h")', ''),
    ])),
    passign('Cross-multiply', '''
        Solve (x + 2)/5 = (x − 1)/2 by cross-multiplying and print x.
    ''', 'Prints 3.0', 'print((4 + 5) / (5 - 2))', ['m130.eq-fractions'], ['2x + 4 = 5x − 5, so 9 = 3x.']),
], [('Two pumps, 3 h and 6 h: together?', 'Rates add: 1/3 + 1/6 = 1/2 tank per hour, so 2 h.')])

lesson(3, 'One, none or infinitely many', 15, ['m130.solution-types'], [
    teach('When x disappears', '''
        Simplifying sometimes eliminates x entirely:

        - 2(x + 3) = 2x + 6 → 6 = 6: **every x** works (identity)
        - 2(x + 3) = 2x + 5 → 6 = 5: **no x** works (no solution)
        - otherwise: **exactly one** solution

        In modelling, "no solution" means the constraints contradict; "infinitely many" means the equations don't pin the quantity down. Both are information, not failure.
    '''),
    pread('Classifying ax + b = cx + d', [
        line('def kind(a, b, c, d):', ''),
        line('    if a != c: return "one"', ''),
        line('    return "all" if b == d else "none"', ''),
        line('print(kind(2, 6, 2, 6), kind(2, 6, 2, 5), kind(3, 1, 2, 4))', ''),
    ]),
    teach('Parallel lines', '''
        Graph each side as a line. Different slopes cross once (one solution). Same slope, different intercepts: parallel, never meet (none). Same line: always equal (all).

        You'll see the same three cases for systems of equations in module 4.
    '''),
    pread('Same slope, different intercept', [
        line('xs = range(-5, 6)', ''),
        line('print([2 * x + 6 - (2 * x + 5) for x in xs])', 'The gap never changes: the lines never meet.'),
    ]),
    drill('Solution types', [
        P('3x − 2 = 3x + 7: number of solutions (use 0 for none, −1 for infinitely many)', 0, 'Same slope, different constant.'),
        P('4(x − 1) = 4x − 4: (0 none, −1 infinitely many, else the solution)', -1, 'Identity.'),
        P('5x − 2 = 3x + 6: x = ?', 4, '2x = 8.', eq='5*x-2 == 3*x+6'),
    ]),
    quiz(
        ('Simplifying gives 0 = 0. The equation has...', ['infinitely many solutions', 'no solution'], 0, ''),
        ('Simplifying gives 3 = 8. The equation has...', ['no solution', 'x = 5'], 0, ''),
    ),
    typealong('Equation classifier', '''
        ```
        ```
    ''', ['m130.solution-types', 'm130.multistep'], pwalks('', [
        ('Classify and solve ax + b = cx + d', '', 'from fractions import Fraction as F\n\ndef analyse(a, b, c, d):\n    if a == c:\n        return "infinitely many" if b == d else "no solution"\n    return f"x = {F(d - b, a - c)}"', ''),
        ('Analyse three equations', '', 'for eq in [(2, 6, 2, 6), (2, 6, 2, 5), (5, -2, 3, 6)]:\n    print(eq, analyse(*eq))', ''),
    ])),
    passign('Gap between lines', '''
        Print the constant gap between y = 3x + 7 and y = 3x − 2 (left minus right), evaluated at x = 100.
    ''', 'Prints 9', 'x = 100\nprint((3 * x + 7) - (3 * x - 2))', ['m130.solution-types'], ['Same slope: the gap is constant.']),
], [('What does "no solution" mean in a model?', 'The constraints contradict each other.')])
