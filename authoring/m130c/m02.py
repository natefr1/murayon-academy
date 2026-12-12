# MATH130 Module 2: formulas and inequalities.
MOD[0] = 'm130-m02'

CONCEPTS.update({
    'm130.literal': 'rearranging formulas (literal equations)',
    'm130.ineq': 'linear inequalities',
    'm130.abs': 'absolute value equations and tolerances',
})

lesson(1, 'Rearranging engineering formulas', 20, ['m130.literal'], [
    teach('Solve for any variable', '''
        A **literal equation** has several letters. Rearranging it uses the same inverse operations as numbers; you just carry symbols.

        Mechanical power P = τω. Solve for τ: divide both sides by ω → **τ = P/ω**.

        Kinetic energy E = ½mv². Solve for v: ×2 → 2E = mv² → ÷m → v² = 2E/m → **v = √(2E/m)**.

        After rearranging, **check the units** and test with known numbers.
    '''),
    pread('Rearranged forms agree', [
        line('import math', ''),
        line('m, v = 1200, 25', ''),
        line('E = 0.5 * m * v ** 2', ''),
        line('print(E, math.sqrt(2 * E / m))', 'Solving back for v returns 25.'),
    ]),
    teach('Explaining the relationship', '''
        A rearranged formula tells you how variables trade off. From τ = P/ω: for a fixed power, torque falls as speed rises. That's why gearboxes exist: an engine making 150 kW at high rpm can produce large torque at the wheels by turning them slowly.

        Read every rearranged formula aloud as a sentence about cause and effect.
    '''),
    pread('Torque from power at different speeds', [
        line('import math', ''),
        line('P = 150_000', 'watts'),
        line('for rpm in (2000, 4000, 8000):', ''),
        line('    w = rpm * 2 * math.pi / 60', ''),
        line('    print(rpm, round(P / w), "N·m")', 'Double the speed, half the torque.'),
    ]),
    drill('Rearranging', [
        P('P = τω. τ for P = 30,000 W, ω = 300 rad/s', '30000/300', 'τ = P/ω.', unit='N·m'),
        P('E = ½mv². v for E = 200,000 J, m = 1,000 kg (one decimal)', 'math.sqrt(2*200000/1000)', 'v = √(2E/m) = √400.', tol=0.05, unit='m/s'),
        P('V = IR. R for V = 24 V, I = 0.8 A', '24/0.8', 'R = V/I.', unit='Ω'),
        P('A = πr². r for A = 50 cm² (two decimals)', 'math.sqrt(50/math.pi)', 'r = √(A/π).', tol=0.005, unit='cm'),
        P('F = (9/5)C + 32. C for F = 212', '(212-32)*5/9', 'C = (F − 32) × 5/9.', unit='°C'),
    ]),
    quiz(
        ('Solve v = u + at for a.', ['a = (v − u)/t', 'a = v/t − u'], 0, ''),
        ('From τ = P/ω, at fixed power doubling speed...', ['halves the torque', 'doubles the torque'], 0, ''),
    ),
    typealong('Formula solver', '''
        ```
        ```
    ''', ['m130.literal'], pwalks('', [
        ('Each rearrangement of P = τω as a function', '', 'solve = {\n    "P": lambda tau, w: tau * w,\n    "tau": lambda P, w: P / w,\n    "w": lambda P, tau: P / tau,\n}', ''),
        ('Round-trip check: compute P, then recover τ and ω', '', 'tau, w = 320, 628.3\nP = solve["P"](tau, w)\nprint(round(P), round(solve["tau"](P, w), 6), round(solve["w"](P, tau), 6))', ''),
    ])),
    passign('Required speed', '''
        Rearrange E = ½mv² and print the speed (m/s) of a 1,500 kg car with 300,000 J of kinetic energy, rounded to 2 decimals.
    ''', 'Prints 20.0', 'import math\nprint(round(math.sqrt(2 * 300_000 / 1500), 2))', ['m130.literal'], ['v = √(2E/m).']),
], [('Rearranging a formula?', 'Apply inverse operations to isolate the variable, then check units and a known case.')])

lesson(2, 'Linear inequalities', 15, ['m130.ineq'], [
    teach('Solving with the flip rule', '''
        Solve like an equation; **flip the sign** when multiplying or dividing by a negative.

        7 − 3x ≥ −8 → −3x ≥ −15 → **x ≤ 5**.

        **Compound** inequalities are two constraints at once: −2 < 2x + 4 ≤ 10 → −6 < 2x ≤ 6 → **−3 < x ≤ 3**. Do the same thing to all three parts.

        Write the answer as an interval: (−3, 3]. Round brackets exclude the end, square brackets include it.
    '''),
    pread('Verifying solution sets', [
        line('xs = [x / 2 for x in range(-20, 21)]', 'Half steps from −10 to 10.'),
        line('print(all((7 - 3 * x >= -8) == (x <= 5) for x in xs))', ''),
        line('print(all((-2 < 2 * x + 4 <= 10) == (-3 < x <= 3) for x in xs))', ''),
    ]),
    teach('Inequalities as design constraints', '''
        A beam's stress must stay below the allowable: F/A ≤ σ_allow → A ≥ F/σ_allow. The inequality directly gives the **minimum** cross-section.

        Constraints like these define a feasible region; optimization (later courses) searches inside it.
    '''),
    pread('Minimum area from allowable stress', [
        line('F, sigma = 50_000, 160e6', 'N, Pa'),
        line('A_min = F / sigma', ''),
        line('print(A_min * 1e6, "mm² minimum")', ''),
    ]),
    drill('Inequalities', [
        P('Largest integer with 7 − 3x ≥ −8', 5, 'x ≤ 5.'),
        P('How many integers satisfy −2 < 2x + 4 ≤ 10?', 6, '−3 < x ≤ 3: −2 … 3.'),
        P('Minimum area (mm²) for 50 kN at 160 MPa (one decimal)', '50000/160e6*1e6', 'A ≥ F/σ = 312.5 mm².', tol=0.05, unit='mm²'),
        P('Smallest integer with 4x − 9 > 3', 4, '4x > 12 → x > 3.'),
    ]),
    quiz(
        ('−2x ≤ 8 gives...', ['x ≥ −4', 'x ≤ −4'], 0, 'Divide by −2 and flip.'),
        ('Interval for 1 ≤ x < 5?', ['[1, 5)', '(1, 5]'], 0, ''),
    ),
    typealong('Feasible sizes', '''
        ```
        ```
    ''', ['m130.ineq'], pwalks('', [
        ('Load, allowable stress and stock bar sizes (mm²)', '', 'F, sigma = 50_000, 160e6\nstock = [150, 250, 320, 400, 500]', ''),
        ('Keep sizes satisfying F/A ≤ σ and pick the smallest', '', 'ok = [a for a in stock if F / (a * 1e-6) <= sigma]\nprint(ok, "->", min(ok), "mm²")', 'mm² → m² is × 1e-6.'),
    ])),
    passign('Count solutions', '''
        Print how many integers x in range(-50, 51) satisfy `3 <= 2 * x - 1 < 15`.
    ''', 'Prints 6', 'print(sum(1 for x in range(-50, 51) if 3 <= 2 * x - 1 < 15))', ['m130.ineq'], ['2 ≤ x < 8.']),
], [('When does an inequality flip?', 'When both sides are multiplied or divided by a negative number.')])

lesson(3, 'Absolute value and tolerances', 15, ['m130.abs'], [
    teach('Distance from a target', '''
        |x − a| is the distance from x to a. Tolerances are absolute-value inequalities:

        A shaft of 25.00 ± 0.05 mm: |d − 25| ≤ 0.05 → **24.95 ≤ d ≤ 25.05**.

        Equations: |2x − 3| = 7 splits into two cases: 2x − 3 = 7 (x = 5) or 2x − 3 = −7 (x = −2).

        |expression| = negative number has **no solution**: distance is never negative.
    '''),
    pread('Two cases', [
        line('sols = [x for x in range(-10, 11) if abs(2 * x - 3) == 7]', ''),
        line('print(sols)', ''),
        line('d = 25.03', ''),
        line('print(abs(d - 25) <= 0.05)', 'In tolerance.'),
    ]),
    teach('Less-than versus greater-than', '''
        - |x − a| ≤ r: **inside** the band, one interval: a − r ≤ x ≤ a + r
        - |x − a| > r: **outside**, two pieces: x < a − r or x > a + r

        In quality control the second describes the rejects.
    '''),
    pread('Accept and reject sets', [
        line('parts = [24.93, 24.98, 25.02, 25.06, 25.00]', ''),
        line('print([p for p in parts if abs(p - 25) <= 0.05])', 'Accepted.'),
        line('print([p for p in parts if abs(p - 25) > 0.05])', 'Rejected.'),
    ]),
    drill('Absolute value', [
        P('Larger solution of |2x − 3| = 7', 5, '2x − 3 = 7.', eq='abs(2*x-3) == 7'),
        P('Smaller solution of |2x − 3| = 7', -2, '2x − 3 = −7.', eq='abs(2*x-3) == 7'),
        P('Upper limit of |d − 40| ≤ 0.2', 40.2, '40 + 0.2.'),
        P('Number of solutions of |x + 1| = −3', 0, 'Distance cannot be negative.'),
    ]),
    quiz(
        ('|x − 5| < 2 means...', ['3 < x < 7', 'x < 3 or x > 7'], 0, ''),
        ('|x| = 4 has how many solutions?', ['2', '1'], 0, '4 and −4.'),
    ),
    typealong('Tolerance inspector', '''
        ```
        ```
    ''', ['m130.abs'], pwalks('', [
        ('A spec and measured parts', '', 'nominal, tol = 25.00, 0.05\nparts = [24.93, 24.98, 25.02, 25.06, 25.00, 24.95]', ''),
        ('Report accepted count, rejected parts and the worst deviation', '', 'accepted = [p for p in parts if abs(p - nominal) <= tol + 1e-9]\nrejected = [p for p in parts if p not in accepted]\nworst = max(parts, key=lambda p: abs(p - nominal))\nprint(len(accepted), rejected, worst)', 'The tiny 1e-9 guards against floating-point error at the exact limit.'),
    ])),
    passign('Both cases', '''
        Print the sorted solutions of |3x + 6| = 12 found by checking integers from −20 to 20.
    ''', 'Prints [-6, 2]', 'print(sorted(x for x in range(-20, 21) if abs(3 * x + 6) == 12))', ['m130.abs'], ['3x + 6 = 12 or −12.']),
], [('|x − a| ≤ r as an interval?', '[a − r, a + r].')])
