# MATH130 Module 4: systems of equations.
MOD[0] = 'm130-m04'

CONCEPTS.update({
    'm130.substitution': 'solving systems by substitution',
    'm130.elimination': 'solving systems by elimination',
    'm130.system-meaning': 'what system solutions mean',
})

lesson(1, 'Substitution', 18, ['m130.substitution'], [
    teach('Two unknowns need two equations', '''
        One equation in two unknowns has infinitely many solutions (a whole line). Two independent equations pin down one point.

        **Substitution**: solve one equation for one variable, substitute into the other.

        x + y = 10, y = 2x + 1 → x + (2x + 1) = 10 → 3x = 9 → x = 3, then y = 7.

        Check both original equations: 3 + 7 = 10 ✓, 2(3) + 1 = 7 ✓.
    '''),
    pread('Substitute, solve, back-substitute', [
        line('x = (10 - 1) / 3', 'From x + (2x + 1) = 10.'),
        line('y = 2 * x + 1', ''),
        line('print(x, y, x + y == 10)', ''),
    ]),
    teach('Choose the easy variable', '''
        Substitute whichever variable is already alone or has coefficient 1. Solving 3x + 2y = 12 for x first creates fractions; if another equation says y = x − 4, use that.
    '''),
    pread('A mixture problem', [
        line('# Two blends: x litres at 20% and y litres at 50% make 30 L at 30%.', ''),
        line('# x + y = 30 and 0.2x + 0.5y = 9 -> substitute y = 30 - x', ''),
        line('x = (9 - 0.5 * 30) / (0.2 - 0.5)', ''),
        line('print(x, 30 - x)', ''),
    ]),
    drill('Substitution', [
        P('x + y = 10, y = 2x + 1. x = ?', 3, '3x + 1 = 10.'),
        P('Same system. y = ?', 7, '2(3) + 1.'),
        P('y = x − 4, 3x + 2y = 12. x = ?', 4, '3x + 2x − 8 = 12 → 5x = 20.', eq='3*x+2*(x-4) == 12'),
        P('20% and 50% blends make 30 L at 30%. Litres of the 20% blend?', 20, 'y = 30 − x; 0.2x + 0.5(30 − x) = 9.', eq='0.2*x+0.5*(30-x) == 9', unit='L'),
    ]),
    quiz(
        ('Why does one equation in x and y not determine them?', ['It describes a whole line of solutions', 'It always does'], 0, ''),
        ('After finding x, you find y by...', ['substituting x back', 'guessing'], 0, ''),
    ),
    typealong('Substitution solver', '''
        ```
        ```
    ''', ['m130.substitution'], pwalks('', [
        ('Solve y = m·x + c together with a·x + b·y = d', '', 'from fractions import Fraction as F\n\ndef solve(m, c, a, b, d):\n    x = F(d - b * c, a + b * m)\n    return x, m * x + c', 'Substituting y = mx + c into ax + by = d.'),
        ('Solve two systems and check', '', 'for m, c, a, b, d in [(2, 1, 1, 1, 10), (1, -4, 3, 2, 12)]:\n    x, y = solve(m, c, a, b, d)\n    print(x, y, a * x + b * y == d)', ''),
    ])),
    passign('Ticket mix', '''
        120 tickets sold, adults at 15 and students at 9, total 1,476. Print the number of adult tickets.
    ''', 'Prints 66', 'a = (1476 - 9 * 120) // (15 - 9)\nprint(a)', ['m130.substitution'], ['s = 120 − a; 15a + 9(120 − a) = 1476.']),
], [('Substitution method?', 'Solve one equation for a variable, substitute into the other, then back-substitute.')])

lesson(2, 'Elimination', 18, ['m130.elimination'], [
    teach('Add equations to cancel a variable', '''
        Scale the equations so one variable has opposite coefficients, then add:

        2x + 3y = 12
        4x − 3y = 6
        Add: 6x = 18 → x = 3, then 2(3) + 3y = 12 → y = 2.

        When nothing cancels directly, multiply: to eliminate x from 3x + 2y = 16 and 2x + 5y = 18, use 2×(first) − 3×(second).

        Elimination scales to many equations: it is **Gaussian elimination**, which you'll do with matrices in linear algebra.
    '''),
    pread('Eliminating y', [
        line('x = (12 + 6) / (2 + 4)', 'Adding the equations cancels 3y and −3y.'),
        line('y = (12 - 2 * x) / 3', ''),
        line('print(x, y, 4 * x - 3 * y == 6)', ''),
    ]),
    teach("Cramer's rule for 2×2", '''
        For ax + by = e and cx + dy = f, with D = ad − bc ≠ 0:

        x = (ed − bf)/D, y = (af − ec)/D

        It's elimination done once, symbolically. D = 0 means the lines are parallel or identical.
    '''),
    pread("Cramer's rule", [
        line('a, b, e, c, d, f = 3, 2, 16, 2, 5, 18', ''),
        line('D = a * d - b * c', ''),
        line('print(D, (e * d - b * f) / D, (a * f - e * c) / D)', ''),
    ]),
    drill('Elimination', [
        P('2x + 3y = 12, 4x − 3y = 6. x = ?', 3, 'Add: 6x = 18.'),
        P('3x + 2y = 16, 2x + 5y = 18. x = ?', '(16*5-2*18)/(3*5-2*2)', "Cramer: (80 − 36)/11 = 4.", tol=1e-9),
        P('Same system. y = ?', '(3*18-16*2)/(3*5-2*2)', '(54 − 32)/11 = 2.', tol=1e-9),
        P('Determinant of the system x + 2y = 3, 2x + 4y = 7', '1*4-2*2', 'D = 0: parallel lines, no solution.'),
    ]),
    quiz(
        ('What do you do before adding equations?', ['Scale them so a variable cancels', 'Square them'], 0, ''),
        ('D = ad − bc = 0 means...', ['no unique solution', 'x = 0'], 0, ''),
    ),
    typealong("Cramer solver", '''
        ```
        ```
    ''', ['m130.elimination'], pwalks('', [
        ('Solve a 2×2 system exactly, or report no unique solution', '', 'from fractions import Fraction as F\n\ndef cramer(a, b, e, c, d, f):\n    D = a * d - b * c\n    if D == 0:\n        return None\n    return F(e * d - b * f, D), F(a * f - e * c, D)', ''),
        ('Solve three systems', '', 'for sys in [(2, 3, 12, 4, -3, 6), (3, 2, 16, 2, 5, 18), (1, 2, 3, 2, 4, 7)]:\n    print(sys, cramer(*sys))', ''),
    ])),
    passign('Two currents', '''
        Solve 4I₁ + 2I₂ = 10 and 2I₁ + 5I₂ = 9 with Cramer's rule and print I₁ rounded to 3 decimals.
    ''', 'Prints 2.0', 'a, b, e, c, d, f = 4, 2, 10, 2, 5, 9\nD = a * d - b * c\nprint(round((e * d - b * f) / D, 3))', ['m130.elimination'], ['D = 16.']),
], [("Cramer's rule x?", 'x = (ed − bf)/(ad − bc).')])

lesson(3, 'What solutions mean', 15, ['m130.system-meaning'], [
    teach('Intersections', '''
        Each linear equation in x and y is a line. The system's solution is where the lines **meet**:

        - different slopes: **one** point
        - same slope, different intercepts: **parallel**, no solution
        - same line: **infinitely many**

        In applications the intersection is the **break-even point**, the equilibrium, the operating point of a circuit.
    '''),
    pread('Break-even point', [
        line('fixed, unit_cost, price = 12_000, 35, 65', ''),
        line('units = fixed / (price - unit_cost)', 'Revenue = cost: 65u = 12,000 + 35u.'),
        line('print(units, price * units, fixed + unit_cost * units)', ''),
    ]),
    teach('Sensitivity', '''
        When two lines are nearly parallel, a tiny change in one coefficient moves the intersection a lot. Such systems are **ill-conditioned**: measurement noise makes the answer unreliable.

        Numerical methods (MATH310) measure this with the condition number.
    '''),
    pread('Nearly parallel lines', [
        line('def solve(a, b, e, c, d, f): D = a * d - b * c; return (e * d - b * f) / D, (a * f - e * c) / D', ''),
        line('print(solve(1, 1, 2, 1, 1.001, 2.001))', ''),
        line('print(solve(1, 1, 2, 1, 1.001, 2.002))', 'A 0.05% change in one number moves y from 1 to 2.'),
    ]),
    drill('Interpretation', [
        P('Fixed $12,000, unit cost $35, price $65. Break-even units', '12000/(65-35)', '30u = 12,000.'),
        P('y = 2x + 3 and y = 2x − 1: number of intersections', 0, 'Same slope, different intercepts.'),
        P('y = −x + 8 and y = x + 2 intersect at x = ?', 3, '−x + 8 = x + 2.', eq='-x+8 == x+2'),
    ]),
    quiz(
        ('A break-even point is...', ['where revenue and cost lines meet', 'where profit is maximal'], 0, ''),
        ('Nearly parallel lines make a system...', ['sensitive to small errors', 'easier to solve'], 0, ''),
    ),
    typealong('Break-even analysis', '''
        ```
        ```
    ''', ['m130.system-meaning', 'm130.substitution'], pwalks('', [
        ('Cost and revenue models', '', 'fixed, unit_cost, price = 12_000, 35, 65\ncost = lambda u: fixed + unit_cost * u\nrevenue = lambda u: price * u', ''),
        ('Break-even units, and profit at 300 and 600 units', '', 'be = fixed / (price - unit_cost)\nprint("break-even", be)\nfor u in (300, 600):\n    print(u, revenue(u) - cost(u))', ''),
    ])),
    passign('Lines meet', '''
        Print the intersection point of y = 3x − 5 and y = −x + 7 as a tuple.
    ''', 'Prints (3.0, 4.0)', 'x = (7 + 5) / (3 + 1)\nprint((x, 3 * x - 5))', ['m130.system-meaning'], ['3x − 5 = −x + 7.']),
], [('Three outcomes for a 2×2 linear system?', 'One intersection, parallel (none), or the same line (infinitely many).')])
