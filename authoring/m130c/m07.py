# MATH130 Module 7: rational expressions and modelling.
MOD[0] = 'm130-m07'

CONCEPTS.update({
    'm130.rational': 'rational expressions',
    'm130.word-problems': 'multi-step word problems',
    'm130.modelling': 'building and testing mathematical models',
})

lesson(1, 'Rational expressions', 18, ['m130.rational'], [
    teach('Fractions with polynomials', '''
        A **rational expression** is a polynomial over a polynomial: (x² − 9)/(x − 3).

        - **Simplify** by factoring and cancelling common **factors** (never terms): (x − 3)(x + 3)/(x − 3) = x + 3, **for x ≠ 3**
        - The **domain** excludes values that make the denominator zero
        - Add and multiply exactly like numeric fractions

        Rational expressions model averages, rates and efficiencies: average cost (F + vu)/u.
    '''),
    pread('Cancelling factors, keeping the restriction', [
        line('f = lambda x: (x * x - 9) / (x - 3)', ''),
        line('print([f(x) for x in (0, 1, 2, 4)])', 'Matches x + 3 everywhere it is defined.'),
        line('try: f(3)', ''),
        line('except ZeroDivisionError: print("undefined at x = 3")', ''),
    ]),
    teach('Average cost', '''
        Fixed cost $12,000 plus $35 per unit: average cost A(u) = (12,000 + 35u)/u = 12,000/u + 35.

        As u grows, A approaches $35: the fixed cost is spread thinner. That limit is a **horizontal asymptote**, a first look at limits (MATH200).
    '''),
    pread('Average cost falls toward the unit cost', [
        line('A = lambda u: (12_000 + 35 * u) / u', ''),
        line('for u in (100, 1_000, 10_000, 100_000): print(u, round(A(u), 2))', ''),
    ]),
    drill('Rational expressions', [
        P('(x² − 9)/(x − 3) at x = 7', '7+3', 'Simplifies to x + 3.'),
        P('Value excluded from the domain of 5/(2x − 8)', 4, '2x − 8 = 0.'),
        P('Average cost (12,000 + 35u)/u at u = 600', '(12000+35*600)/600', '20 + 35.', unit='$'),
        P('1/x + 1/(2x) at x = 4', '1/4+1/8', '3/(2x) = 3/8.'),
    ]),
    quiz(
        ('Can you cancel x in (x + 2)/x?', ['No: x is a term, not a factor of the numerator', 'Yes'], 0, ''),
        ('Average cost as units → ∞ approaches...', ['the unit cost', 'zero'], 0, ''),
    ),
    typealong('Average-cost table', '''
        ```
        ```
    ''', ['m130.rational'], pwalks('', [
        ('Average cost function', '', 'def avg_cost(units, fixed=12_000, unit=35):\n    return (fixed + unit * units) / units', ''),
        ('Units needed to bring the average cost under $40', 'Solve 12,000/u + 35 < 40 → u > 2,400.', 'u = 1\nwhile avg_cost(u) >= 40:\n    u += 1\nprint(u, round(avg_cost(u), 4))', ''),
    ])),
    passign('Simplified value', '''
        Print `(x**2 - 4) / (x - 2)` at x = 10.5 and `x + 2` at the same x, on one line.
    ''', 'Prints 12.5 12.5', 'x = 10.5\nprint((x ** 2 - 4) / (x - 2), x + 2)', ['m130.rational'], ['They agree except at x = 2.']),
], [('Cancelling in rational expressions?', 'Factor first and cancel common factors only; note the excluded values.')])

lesson(2, 'Word problems', 18, ['m130.word-problems'], [
    teach('A disciplined method', '''
        1. **Read twice**; list knowns and unknowns with units
        2. **Sketch** if anything is spatial
        3. **Name variables** and write every relationship as an equation
        4. **Solve**, keeping units
        5. **Check** against the words and for reasonableness

        Motion: two vehicles 360 km apart drive toward each other at 70 and 50 km/h. They meet when the distances add to 360: 70t + 50t = 360 → **t = 3 h**.
    '''),
    pread('Closing speeds add', [
        line('t = 360 / (70 + 50)', ''),
        line('print(t, 70 * t + 50 * t)', ''),
    ]),
    teach('Mixtures and investments', '''
        Mixture problems are weighted averages: x L at 20% + y L at 50% = (x + y) L at the target %.

        Investment problems are the same: $10,000 split between 4% and 7% earning $580: 0.04x + 0.07(10,000 − x) = 580 → x = $4,000 at 4%.
    '''),
    pread('Split investment', [
        line('x = (0.07 * 10_000 - 580) / (0.07 - 0.04)', ''),
        line('print(round(x, 2), round(10_000 - x, 2), round(0.04 * x + 0.07 * (10_000 - x), 2))', ''),
    ]),
    drill('Word problems', [
        P('Vehicles 360 km apart at 70 and 50 km/h toward each other. Hours to meet?', 3, '120t = 360.', eq='70*x+50*x == 360', unit='h'),
        P('$10,000 at 4% and 7% earns $580. Amount at 4%?', 4000, '0.04x + 0.07(10,000 − x) = 580.', eq='0.04*x+0.07*(10000-x) == 580', unit='$'),
        P('A cyclist rides 30 km out at 20 km/h and back at 15 km/h. Average speed (two decimals)?', '60/(30/20+30/15)', '60 km in 1.5 + 2 = 3.5 h: not the mean of the speeds.', tol=0.005, unit='km/h'),
        P('A pipe fills a tank in 4 h; a drain empties it in 6 h. Hours to fill with both open?', 12, '1/4 − 1/6 = 1/12 per hour.', unit='h'),
    ]),
    quiz(
        ('Average speed for equal distances at 20 and 15 km/h is...', ['less than 17.5 km/h', '17.5 km/h'], 0, 'More time is spent at the slower speed.'),
        ('In a mixture problem the result is...', ['a weighted average', 'a simple average'], 0, ''),
    ),
    typealong('Meeting-point solver', '''
        ```
        ```
    ''', ['m130.word-problems'], pwalks('', [
        ('Two vehicles starting apart and moving toward each other', '', 'def meet(distance, v1, v2):\n    t = distance / (v1 + v2)\n    return t, v1 * t', 'Returns time and the distance covered by the first vehicle.'),
        ('Solve and report the meeting point', '', 't, d1 = meet(360, 70, 50)\nprint(f"meet after {t:g} h, {d1:g} km from the first start")', ''),
    ])),
    passign('Round-trip average', '''
        Print the average speed for 40 km out at 80 km/h and 40 km back at 40 km/h, rounded to 2 decimals.
    ''', 'Prints 53.33', 'print(round(80 / (40 / 80 + 40 / 40), 2))', ['m130.word-problems'], ['Total distance ÷ total time.']),
], [('Average speed over equal distances?', 'Total distance ÷ total time, not the mean of the speeds.')])

lesson(3, 'Building a model', 20, ['m130.modelling'], [
    teach('From situation to equations', '''
        A **mathematical model** states assumptions, then relationships, then predictions you can test.

        Charging an EV battery at constant power: energy E = P·t, with 90% efficiency → E_stored = 0.9·P·t. From 20% to 80% of 60 kWh at 11 kW: 36 kWh = 0.9 × 11 × t → **t ≈ 3.64 h**.

        Assumptions to state: constant power, constant efficiency. Real chargers taper above 80%, which is exactly where this model stops being valid.
    '''),
    pread('A charging model', [
        line('capacity, p_kw, eff = 60, 11, 0.9', ''),
        line('need = capacity * (0.8 - 0.2)', 'kWh to add.'),
        line('print(round(need / (p_kw * eff), 2), "h")', ''),
    ]),
    teach('Test the model against data', '''
        A model earns trust by predicting measurements it wasn't built from. Compare predicted and measured values; if errors are systematic (always low), an assumption is wrong.

        Report the **error**, not just the prediction.
    '''),
    pread('Prediction against measurement', [
        line('model = lambda t: 0.9 * 11 * t', 'kWh added after t hours.'),
        line('measured = [(1, 9.8), (2, 19.9), (3, 29.5)]', ''),
        line('print([round(m - model(t), 2) for t, m in measured])', 'Small, mixed-sign errors: the model is adequate here.'),
    ]),
    drill('Modelling', [
        P('60 kWh battery, 20% → 80% at 11 kW, 90% efficient. Hours (two decimals)?', '36/(11*0.9)', '36 / 9.9.', tol=0.005, unit='h'),
        P('Same battery at 7.4 kW. Hours (two decimals)?', '36/(7.4*0.9)', '36 / 6.66.', tol=0.005, unit='h'),
        P('Model error at t = 2 h if measured 19.9 kWh and predicted 19.8 kWh', '19.9-19.8', '+0.1 kWh.', tol=1e-9, unit='kWh'),
    ]),
    quiz(
        ('What must a model state alongside its equations?', ['Its assumptions and limits', 'Only the answer'], 0, ''),
        ('Errors that are always positive suggest...', ['a systematic flaw in an assumption', 'random noise'], 0, ''),
    ),
    typealong('Charging planner', '''
        ```
        ```
    ''', ['m130.modelling', 'm130.literal'], pwalks('', [
        ('A function: hours to charge between two levels', '', 'def charge_hours(capacity_kwh, start, end, power_kw, eff=0.9):\n    return capacity_kwh * (end - start) / (power_kw * eff)', 'Valid only while charging power is constant (roughly below 80%).'),
        ('Compare home and public chargers for the same session', '', 'for name, kw in [("home 7.4 kW", 7.4), ("public 11 kW", 11), ("DC 50 kW", 50)]:\n    print(name, round(charge_hours(60, 0.2, 0.8, kw), 2), "h")', ''),
    ])),
    passign('Model residuals', '''
        For the model `0.9 * 11 * t` and measurements `[(1, 9.8), (2, 19.9), (3, 29.5)]`, print the largest absolute error rounded to 2 decimals.
    ''', 'Prints 0.2', 'model = lambda t: 0.9 * 11 * t\ndata = [(1, 9.8), (2, 19.9), (3, 29.5)]\nprint(round(max(abs(m - model(t)) for t, m in data), 2))', ['m130.modelling'], ['abs(measured − predicted).']),
], [('What makes a model trustworthy?', 'Stated assumptions and predictions that match data it was not built from.')])
