# MATH110 Module 6: multistep reasoning.
MOD[0] = 'm110-m06'

CONCEPTS.update({
    'm110.trig-values': 'common trigonometric values',
    'm110.mental-eq': 'solving equations mentally',
    'm110.multistep': 'multistep calculation and error checking',
})

lesson(1, 'Common trigonometric values', 18, ['m110.trig-values'], [
    teach('Two triangles give everything', '''
        Two right triangles hold every common value:

        - **45-45-90**, sides 1, 1, √2: sin 45° = cos 45° = 1/√2 ≈ **0.707**
        - **30-60-90**, sides 1, √3, 2: sin 30° = **0.5**, cos 30° = √3/2 ≈ **0.866**, tan 60° = √3 ≈ **1.732**

        For small angles in radians, sin x ≈ tan x ≈ x: a 2° slope (0.035 rad) rises about 3.5 m per 100 m.

        Engineering uses these constantly: force components, ramp rises, three-phase power (√3).
    '''),
    pread('Checking the table', [
        line('import math', ''),
        line('for deg in (30, 45, 60):', ''),
        line('    r = math.radians(deg)', ''),
        line('    print(deg, round(math.sin(r), 3), round(math.cos(r), 3), round(math.tan(r), 3))', ''),
    ]),
    teach('Components of a force', '''
        A 200 N force at 30° to the horizontal has horizontal part 200 × cos 30° ≈ 200 × 0.866 = **173 N** and vertical part 200 × 0.5 = **100 N**.

        Check: 173² + 100² ≈ 30,000 + 10,000 = 40,000 = 200². The components must rebuild the original.
    '''),
    pread('Components and the check', [
        line('import math', ''),
        line('f, a = 200, math.radians(30)', ''),
        line('h, v = f * math.cos(a), f * math.sin(a)', ''),
        line('print(round(h, 1), round(v, 1), round(math.hypot(h, v), 6))', ''),
    ]),
    drill('Trigonometric values', [
        P('sin 30°', 0.5, 'Half the hypotenuse in the 30-60-90 triangle.'),
        P('cos 45° (three decimals)', 'math.cos(math.radians(45))', '1/√2 ≈ 0.707.', tol=0.002),
        P('tan 60° (three decimals)', 'math.tan(math.radians(60))', '√3 ≈ 1.732.', tol=0.002),
        P('Horizontal part of 200 N at 30° (nearest N)', '200*math.cos(math.radians(30))', '200 × 0.866 = 173.2.', tol=0.6, unit='N'),
        P('Rise over 100 m at a 2° slope, in m (one decimal)', '100*math.tan(math.radians(2))', 'Small angle: 2° ≈ 0.0349 rad → 3.5 m.', tol=0.1, unit='m'),
    ]),
    quiz(
        ('cos 60° = ?', ['0.5', '0.866'], 0, 'Equal to sin 30°.'),
        ('For small angles in radians, sin x ≈ ?', ['x', '1'], 0, ''),
    ),
    typealong('Force components', '''
        ```
        ```
    ''', ['m110.trig-values'], pwalks('', [
        ('Forces as magnitude and angle', '', 'import math\nforces = [(200, 30), (150, 45), (80, 90)]', ''),
        ('Resolve and sum the components', '', 'hx = sum(f * math.cos(math.radians(a)) for f, a in forces)\nvy = sum(f * math.sin(math.radians(a)) for f, a in forces)\nprint(round(hx, 1), round(vy, 1), round(math.hypot(hx, vy), 1))', ''),
    ])),
    passign('Ramp height', '''
        A 6 m ramp rises at 30°. Print its height (`6 * sin 30°`) rounded to 2 decimals.
    ''', 'Prints 3.0', 'import math\nprint(round(6 * math.sin(math.radians(30)), 2))', ['m110.trig-values'], ['sin 30° = 0.5.']),
], [('Where do sin 30° and cos 30° come from?', 'The 30-60-90 triangle with sides 1, √3, 2.')])

lesson(2, 'Solving equations in your head', 15, ['m110.mental-eq'], [
    teach('Undo in reverse order', '''
        Simple equations can be solved by **undoing operations in reverse**:

        3x + 7 = 31 → undo +7: 24 → undo ×3: **x = 8**.

        Formulas work the same way. P = τω: what speed gives 30 kW from 100 N·m? ω = P/τ = 30,000/100 = **300 rad/s** (≈ 2,865 rpm).

        Always substitute back: 3 × 8 + 7 = 31. ✓
    '''),
    pread('Undo and check', [
        line('x = (31 - 7) / 3', ''),
        line('print(x, 3 * x + 7 == 31)', ''),
        line('import math', ''),
        line('omega = 30_000 / 100', ''),
        line('print(omega, round(omega * 60 / (2 * math.pi)), "rpm")', ''),
    ]),
    teach('Proportional reasoning shortcuts', '''
        When one variable doubles, what happens to the others? Answer from the formula's shape before calculating:

        - P = τω: double the torque at the same speed → double the power
        - KE = ½mv²: double the speed → **four times** the energy
        - I = V/R: double the resistance → half the current
    '''),
    pread('Scaling by formula shape', [
        line('ke = lambda m, v: 0.5 * m * v ** 2', ''),
        line('print(ke(1200, 20), ke(1200, 40), ke(1200, 40) / ke(1200, 20))', 'Double speed, four times the energy.'),
    ]),
    drill('Mental equations', [
        P('3x + 7 = 31. x = ?', '(31-7)/3', 'Undo +7, then ×3.'),
        P('x/4 − 5 = 10. x = ?', '(10+5)*4', 'Undo −5: 15; undo ÷4: 60.'),
        P('Speed in rad/s for 30 kW at 100 N·m', '30000/100', 'ω = P/τ.', unit='rad/s'),
        P('A car doubles its speed. Factor increase in kinetic energy?', 4, 'KE ∝ v².'),
        P('V = 12 V, I = 0.5 A. R in ohms?', '12/0.5', 'R = V/I.', unit='Ω'),
    ]),
    quiz(
        ('To solve 5x − 3 = 22, first...', ['add 3', 'divide by 5'], 0, 'Undo the last operation applied to x first.'),
        ('Halving the resistance at fixed voltage...', ['doubles the current', 'halves the current'], 0, ''),
    ),
    typealong('Reverse-operation solver', '''
        ```
        ```
    ''', ['m110.mental-eq'], pwalks('', [
        ('Solve a·x + b = c by undoing', '', 'def solve(a, b, c):\n    return (c - b) / a', ''),
        ('Solve and check several equations', '', 'for a, b, c in [(3, 7, 31), (5, -3, 22), (0.5, 4, 9)]:\n    x = solve(a, b, c)\n    print(f"{a}x + {b} = {c}: x = {x:g}", a * x + b == c)', ''),
    ])),
    passign('Required torque', '''
        Print the torque (N·m) needed for 45,000 W at 250 rad/s.
    ''', 'Prints 180.0', 'print(45_000 / 250)', ['m110.mental-eq'], ['τ = P/ω.']),
], [('Solving 3x + 7 = 31?', 'Undo in reverse: subtract 7, divide by 3, then check.')])

lesson(3, 'Multistep problems and error checking', 18, ['m110.multistep'], [
    teach('Plan, chunk, check', '''
        Multistep mental problems fail in working memory, not arithmetic. A routine:

        1. **Plan** the steps before calculating
        2. **Simplify units** first (minutes to hours, W to kW)
        3. **Round intermediate results** you only need roughly
        4. **Check** with an independent estimate

        Monthly cost of a 400 W server: 0.4 kW × 720 h = 288 kWh; × $0.15 = **$43.20**. Check: about 300 kWh × 0.15 = 45. ✓
    '''),
    pread('One plan, step by step', [
        line('kw, hours, price = 400 / 1000, 24 * 30, 0.15', ''),
        line('kwh = kw * hours', ''),
        line('print(kwh, round(kwh * price, 2), 300 * 0.15)', 'Exact, and the rough check.'),
    ]),
    teach('Independent checks', '''
        Good checks use a **different route**, so the same mistake can't happen twice:

        - **Estimate** with rounded numbers
        - **Units**: does the final unit match the question?
        - **Limits**: what if a quantity were 0 or doubled?
        - **Last digit**: 47 × 53 must end in 1 (7 × 3 = 21)
        - **Parity and casting out nines** for exact arithmetic
    '''),
    pread('Last-digit and nines checks', [
        line('claimed = 2491', '47 × 53'),
        line('print(claimed % 10 == (7 * 3) % 10)', 'The last digit must match.'),
        line('root = lambda n: 1 + (n - 1) % 9', ''),
        line('print(root(root(47) * root(53)) == root(claimed))', 'Casting out nines.'),
    ]),
    drill('Multistep', [
        P('400 W for 30 days at $0.15/kWh: monthly cost', '0.4*720*0.15', '288 kWh × 0.15.', tol=0.01, unit='$'),
        P('Download 18 GB at 120 Mbit/s: minutes (one decimal; 1 byte = 8 bits)', '18*8000/120/60', '144,000 Mbit ÷ 120 = 1,200 s = 20 min.', tol=0.1, unit='min'),
        P('A car uses 7 L/100 km. Cost of 450 km at $1.60/L?', '450/100*7*1.6', '31.5 L × 1.6 = 50.4.', tol=0.01, unit='$'),
        P('Power in kW of 320 N·m at 6,000 rpm (one decimal)', '320*6000*2*math.pi/60/1000', 'ω ≈ 628 rad/s; 320 × 628 ≈ 201 kW.', tol=0.5, unit='kW'),
    ]),
    quiz(
        ('A good check uses...', ['a different route than the calculation', 'the same steps again'], 0, ''),
        ('47 × 53 must end in...', ['1', '3'], 0, '7 × 3 = 21.'),
    ),
    typealong('Server cost model', '''
        ```
        ```
    ''', ['m110.multistep'], pwalks('', [
        ('Inputs with units in the names', '', 'watts, servers, price_per_kwh, hours_per_month = 400, 12, 0.15, 24 * 30', ''),
        ('Compute the monthly cost and an independent rough check', 'The check rounds everything to one significant figure.', 'kwh = watts / 1000 * servers * hours_per_month\ncost = kwh * price_per_kwh\nrough = 0.4 * 10 * 700 * 0.15\nprint(f"{kwh:.0f} kWh, ${cost:.2f}; rough check ${rough:.0f}")', ''),
    ])),
    passign('Last-digit check', '''
        Print whether the claim `38 * 42 == 1594` passes the last-digit check (compare `1594 % 10` with `(8 * 2) % 10`).
    ''', 'Prints False', 'print(1594 % 10 == (8 * 2) % 10)', ['m110.multistep'], ['The true product is 1,596.']),
], [('Routine for multistep mental problems?', 'Plan, simplify units, round what you can, then check by a different route.')])
