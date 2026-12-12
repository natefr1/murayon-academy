# MATH120 Module 4: solving simple equations.
MOD[0] = 'm120-m04'

CONCEPTS.update({
    'm120.inverse-ops': 'inverse operations',
    'm120.two-step': 'two-step equations',
    'm120.inequalities': 'simple inequalities',
})

lesson(1, 'Inverse operations', 15, ['m120.inverse-ops'], [
    teach('Every operation has an undo', '''
        - Addition ↔ subtraction
        - Multiplication ↔ division
        - Squaring ↔ square root (for non-negative values)
        - 10ˣ ↔ log₁₀

        To isolate x, apply the inverse of whatever was done to it, **to both sides**:

        x − 9 = 14 → add 9 → x = 23
        x/6 = 4.5 → multiply by 6 → x = 27
        x² = 49 → x = ±7 (both square to 49)
    '''),
    pread('Undo pairs', [
        line('x = 23', ''),
        line('print(x - 9 + 9, x * 6 / 6, (x ** 2) ** 0.5)', 'Each pair returns the original.'),
        line('print([v for v in range(-10, 11) if v * v == 49])', 'Squaring hides the sign: two solutions.'),
    ]),
    teach('Check by substitution', '''
        After solving, put the answer back into the **original** equation. It costs seconds and catches sign errors, arithmetic slips and the extra solutions square roots can create.
    '''),
    pread('Always substitute back', [
        line('x = 27', ''),
        line('print(x / 6 == 4.5)', ''),
    ]),
    drill('Inverse operations', [
        P('x − 9 = 14', 23, 'Add 9.'),
        P('x/6 = 4.5', 27, 'Multiply by 6.'),
        P('7x = 91', 13, 'Divide by 7.'),
        P('x² = 144, x > 0', 12, 'Square root.'),
        P('10ˣ = 1,000', 3, 'log₁₀ 1,000.'),
    ]),
    quiz(
        ('Inverse of dividing by 4?', ['Multiplying by 4', 'Subtracting 4'], 0, ''),
        ('x² = 25 has solutions...', ['5 and −5', 'only 5'], 0, ''),
    ),
    typealong('Undo machine', '''
        ```
        ```
    ''', ['m120.inverse-ops'], pwalks('', [
        ('Operations and their inverses', '', 'inverse = {"+": lambda v, k: v - k, "-": lambda v, k: v + k, "*": lambda v, k: v / k, "/": lambda v, k: v * k}', ''),
        ('Solve x op k = result for several cases', '', 'for op, k, result in [("-", 9, 14), ("/", 6, 4.5), ("*", 7, 91)]:\n    print(f"x {op} {k} = {result} -> x = {inverse[op](result, k):g}")', ''),
    ])),
    passign('Both roots', '''
        Print the sorted list of integers in range(-20, 21) whose square is 169.
    ''', 'Prints [-13, 13]', 'print(sorted(x for x in range(-20, 21) if x * x == 169))', ['m120.inverse-ops'], ['Squares lose the sign.']),
], [('How do you isolate x?', 'Apply the inverse of each operation to both sides, then check.')])

lesson(2, 'Two-step equations', 18, ['m120.two-step'], [
    teach('Undo in reverse order', '''
        3x + 7 = 31 was built by multiplying x by 3, then adding 7. Undo in **reverse**: subtract 7, then divide by 3.

        3x + 7 = 31 → 3x = 24 → x = 8

        With x on both sides, first gather it on one side:

        5x − 3 = 2x + 9 → 3x − 3 = 9 → 3x = 12 → x = 4

        Write one step per line. Skipping steps is where errors hide.
    '''),
    pread('Step by step', [
        line('rhs = 31', '3x + 7 = 31'),
        line('rhs -= 7', 'Subtract 7 from both sides.'),
        line('rhs /= 3', 'Divide both sides by 3.'),
        line('print(rhs, 3 * rhs + 7)', 'Solution and check.'),
    ]),
    teach('Fractions and decimals', '''
        Clear fractions first by multiplying every term by a common denominator:

        x/4 + 2 = 5 → ×4 → x + 8 = 20 → x = 12

        This removes the most error-prone arithmetic before you start.
    '''),
    pread('Clearing a fraction', [
        line('from fractions import Fraction as F', ''),
        line('x = (F(5) - 2) * 4', 'Subtract 2, multiply by 4.'),
        line('print(x, x / 4 + 2)', ''),
    ]),
    drill('Two-step equations', [
        P('3x + 7 = 31', 8, '24 ÷ 3.'),
        P('5x − 3 = 2x + 9', 4, '3x = 12.'),
        P('x/4 + 2 = 5', 12, '× 4: x + 8 = 20.'),
        P('2(x − 3) = 14', 10, 'Divide by 2: x − 3 = 7.'),
        P('0.5x − 1.5 = 2', 7, 'Add 1.5, double.'),
    ]),
    quiz(
        ('First step for 4x − 5 = 23?', ['Add 5', 'Divide by 4'], 0, 'Undo the last operation first.'),
        ('x on both sides: first...', ['collect x terms on one side', 'divide everything by x'], 0, 'Never divide by x: it might be 0.'),
    ),
    typealong('Linear solver', '''
        ```
        ```
    ''', ['m120.two-step', 'm120.inverse-ops'], pwalks('', [
        ('Solve a·x + b = c·x + d exactly with fractions', '', 'from fractions import Fraction as F\n\ndef solve(a, b, c, d):\n    if a == c:\n        return None\n    return F(d - b, a - c)', 'Returns None when x cancels (no unique solution).'),
        ('Solve and check several equations', '', 'for a, b, c, d in [(5, -3, 2, 9), (3, 7, 0, 31), (1, 1, 1, 2)]:\n    x = solve(a, b, c, d)\n    print(x, x is None or a * x + b == c * x + d)', ''),
    ])),
    passign('Fare equation', '''
        A taxi charges 3.50 plus 1.80 per km. Print the distance (km) of a 21.50 fare, rounded to 2 decimals.
    ''', 'Prints 10.0', 'print(round((21.50 - 3.50) / 1.80, 2))', ['m120.two-step'], ['Subtract the fixed charge, divide by the rate.']),
], [('Why undo in reverse order?', 'The last operation applied to x is the outermost, so it is removed first.')])

lesson(3, 'Inequalities', 15, ['m120.inequalities'], [
    teach('Ranges instead of single values', '''
        Many real constraints are inequalities: load ≤ 500 kg, temperature < 90 °C, budget ≥ cost.

        Solve them like equations, with **one extra rule**: multiplying or dividing by a **negative** number **flips** the sign.

        −2x < 6 → x > −3 (divide by −2, flip)

        Why: −2x < 6 is true for x = 0, and 0 > −3. Without the flip you'd get x < −3, which excludes 0.
    '''),
    pread('The flip rule, tested', [
        line('xs = range(-10, 11)', ''),
        line('print([x for x in xs if -2 * x < 6] == [x for x in xs if x > -3])', ''),
        line('print([x for x in xs if -2 * x < 6] == [x for x in xs if x < -3])', 'Forgetting the flip gives the wrong set.'),
    ]),
    teach('Inequalities in code and specs', '''
        Specs often combine bounds: 4.95 ≤ d ≤ 5.05 mm. In Python write it the same way: `4.95 <= d <= 5.05`.

        When solving 3x + 2 ≤ 20: x ≤ 6. "How many 3 kg crates fit if the trolley holds 20 kg and the box weighs 2 kg?" → at most 6.
    '''),
    pread('Chained comparisons', [
        line('d = 5.03', ''),
        line('print(4.95 <= d <= 5.05)', ''),
        line('print(max(n for n in range(100) if 3 * n + 2 <= 20))', 'The largest whole number satisfying the constraint.'),
    ]),
    drill('Inequalities', [
        P('Largest integer x with 3x + 2 ≤ 20', 6, 'x ≤ 6.'),
        P('Smallest integer x with −2x < 6', -2, 'x > −3, so −2.'),
        P('Largest integer x with 5 − x > 1', 3, '−x > −4 → x < 4 → 3.'),
        P('How many integers satisfy −1 ≤ x < 4?', 5, '−1, 0, 1, 2, 3.'),
    ]),
    quiz(
        ('Dividing an inequality by −3...', ['flips the sign', 'keeps the sign'], 0, ''),
        ('x > 2 written as an interval?', ['(2, ∞)', '[2, ∞)'], 0, 'Parenthesis: 2 is excluded.'),
    ),
    typealong('Load planner', '''
        ```
        ```
    ''', ['m120.inequalities'], pwalks('', [
        ('Trolley limits', '', 'limit_kg, box_kg, crate_kg = 250, 18, 12.5', ''),
        ('Largest number of crates that keeps the load within the limit', 'Solve box + n·crate ≤ limit, then round down.', 'import math\nn = math.floor((limit_kg - box_kg) / crate_kg)\nprint(n, "crates", box_kg + n * crate_kg, "kg")', ''),
    ])),
    passign('Within tolerance', '''
        Print how many readings in `[4.97, 5.06, 5.01, 4.94, 5.05]` satisfy `4.95 <= d <= 5.05`.
    ''', 'Prints 3', 'readings = [4.97, 5.06, 5.01, 4.94, 5.05]\nprint(sum(1 for d in readings if 4.95 <= d <= 5.05))', ['m120.inequalities'], ['Chained comparison.']),
], [('Extra rule for inequalities?', 'Multiplying or dividing by a negative flips the inequality.')])
