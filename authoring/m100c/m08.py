# MATH100 Module 8: measurement.
MOD[0] = 'm100-m08'

CONCEPTS.update({
    'm100.rounding': 'rounding and estimation',
    'm100.units': 'unit conversion',
    'm100.sigfigs': 'significant figures and precision',
})

lesson(1, 'Rounding and estimation', 15, ['m100.rounding'], [
    teach('Estimate before you calculate', '''
        A quick estimate catches most errors: a misplaced decimal, a wrong unit, a slipped key.

        **Rounding**: look at the digit after the place you keep; 5 or more rounds up. 3,846 → 3,800 (nearest hundred).

        **Estimation**: round to friendly numbers, calculate, then sanity-check. 487 × 21 ≈ 500 × 20 = 10,000 (exact 10,227).

        Know the direction of your error: rounding both factors up gives an over-estimate.
    '''),
    pread('Estimates versus exact', [
        line('print(round(3846, -2), round(2.675, 2))', 'Negative digits round to tens, hundreds…; 2.675 is stored as 2.67499…, so it rounds down.'),
        line('print(500 * 20, 487 * 21)', ''),
        line('print(abs(500 * 20 - 487 * 21) / (487 * 21) * 100)', 'The estimate is within about 2.2%.'),
    ]),
    teach("Banker's rounding", '''
        Python's `round` uses **round half to even**: 2.5 → 2, 3.5 → 4. Over many values this avoids a systematic upward bias, which is why finance and science use it.

        School rounding (always up at .5) is still what most people expect on a receipt. Know which one your tool uses.
    '''),
    pread('Half to even', [
        line('print([round(x) for x in (0.5, 1.5, 2.5, 3.5)])', ''),
        line('from decimal import Decimal, ROUND_HALF_UP', ''),
        line('print(Decimal("2.5").quantize(Decimal("1"), rounding=ROUND_HALF_UP))', 'School rounding, when you need it.'),
    ]),
    drill('Estimation', [
        P('Estimate 398 × 51 (within 5%)', '398*51', '400 × 50 = 20,000; exact 20,298.', tol=1015),
        P('Round 7,451 to the nearest hundred', 'round(7451,-2)', 'The tens digit is 5: round up to 7,500.'),
        P('Estimate 6,210 ÷ 29 (within 5%)', '6210/29', '6,000 ÷ 30 = 200; exact ≈ 214.', tol=11),
        P('Estimate 0.48 × 205 (within 5%)', '0.48*205', 'About half of 200: 100; exact 98.4.', tol=5),
    ]),
    quiz(
        ('487 × 21 is roughly...', ['10,000', '1,000'], 0, ''),
        ("Python's round(2.5) gives...", ['2', '3'], 0, 'Half to even.'),
    ),
    typealong('Sanity checker', '''
        ```
        ```
    ''', ['m100.rounding'], pwalks('', [
        ('A function that estimates a product with one significant figure per factor', '', 'import math\n\ndef rough(x):\n    p = 10 ** math.floor(math.log10(abs(x)))\n    return round(x / p) * p', ''),
        ('Flag results that differ from the estimate by more than 50%', 'A cheap test that catches decimal-point errors.', 'for a, b, claimed in [(487, 21, 10227), (3.2, 410, 131.2)]:\n    est = rough(a) * rough(b)\n    print(a, b, claimed, "OK" if abs(claimed - est) / est < 0.5 else "SUSPICIOUS")', ''),
    ])),
    passign('Nearest thousand', '''
        Print 1,234,567 rounded to the nearest thousand using `round(x, -3)`.
    ''', 'Prints 1235000', 'print(round(1234567, -3))', ['m100.rounding'], ['A negative second argument rounds to the left of the point.']),
], [('Why estimate first?', 'A rough answer catches decimal-point and unit errors in the exact one.')])

lesson(2, 'Unit conversion', 18, ['m100.units'], [
    teach('Multiplying by one', '''
        A conversion factor is a fraction equal to 1: (25.4 mm / 1 in). Multiplying by it changes units without changing the quantity.

        Chain factors so unwanted units cancel:

        65 mph × (1.609 km / 1 mi) = 104.6 km/h

        For areas and volumes, **square or cube the factor**: 1 m² = 100 cm × 100 cm = 10,000 cm², not 100.

        A unit mismatch destroyed NASA's Mars Climate Orbiter in 1999: one team used pound-force seconds, another newton-seconds.
    '''),
    pread('Chaining factors', [
        line('MI_KM, IN_MM, LB_KG = 1.609344, 25.4, 0.45359237', 'Exact definitions.'),
        line('print(round(65 * MI_KM, 1), "km/h")', ''),
        line('print(1 * 100 ** 2, "cm² per m²", 1 * 100 ** 3, "cm³ per m³")', 'Square and cube the factor.'),
    ]),
    teach('Dimensional analysis', '''
        Carry units through every formula. If the final unit is wrong, the formula is wrong.

        Power from torque and speed: P = τ × ω, with τ in N·m and ω in rad/s gives N·m/s = J/s = **W**. If you plug in rpm without converting (× 2π/60), the units warn you before the answer does.
    '''),
    pread('Units catch mistakes', [
        line('import math', ''),
        line('torque_nm, rpm = 300, 6000', ''),
        line('omega = rpm * 2 * math.pi / 60', 'rpm → rad/s.'),
        line('print(round(torque_nm * omega / 1000, 1), "kW")', ''),
        line('print(torque_nm * rpm / 1000, "(wrong: rpm is not rad/s)")', ''),
    ]),
    drill('Conversions', [
        P('5.5 inches in mm', '5.5*25.4', '5 × 25.4 = 127, plus half of 25.4 = 12.7: 139.7.', unit='mm'),
        P('2.3 m² in cm²', '2.3*10000', '1 m² = 10,000 cm².', unit='cm²'),
        P('180 lb in kg (one decimal)', '180*0.45359237', 'Halve (90), subtract 10% (81): 81.6.', tol=0.1, unit='kg'),
        P('3.5 L in cm³', '3.5*1000', '1 L = 1,000 cm³.', unit='cm³'),
        P('A pressure of 30 psi in bar (two decimals; 1 bar ≈ 14.504 psi)', '30/14.5038', '30 ÷ 14.5 ≈ 2.07.', tol=0.01, unit='bar'),
    ]),
    quiz(
        ('1 m³ equals how many litres?', ['1,000', '100'], 0, '1 m³ = 1,000,000 cm³ = 1,000 L.'),
        ('If your final unit is wrong, the formula is...', ['Wrong', 'Probably fine'], 0, ''),
    ),
    typealong('Unit converter', '''
        ```
        ```
    ''', ['m100.units'], pwalks('', [
        ('A table of factors to SI units', '', 'TO_SI = {"in": 0.0254, "ft": 0.3048, "mi": 1609.344, "mm": 0.001, "km": 1000.0, "m": 1.0}', ''),
        ('Convert by going through metres', 'Two lookups handle every pair of units.', 'def convert(x, src, dst):\n    return x * TO_SI[src] / TO_SI[dst]\n\nprint(round(convert(6, "ft", "mm"), 1))\nprint(round(convert(26.2, "mi", "km"), 2))', ''),
    ])),
    passign('Area conversion', '''
        Print 1,500 cm² in m² (divide by 100², not 100).
    ''', 'Prints 0.15', 'print(1500 / 100 ** 2)', ['m100.units'], ['Square the factor.']),
], [('How do you convert areas?', 'Square the length conversion factor.')])

lesson(3, 'Significant figures and precision', 15, ['m100.sigfigs'], [
    teach('An answer is only as precise as its inputs', '''
        **Significant figures** are the digits that carry meaning. 0.00340 has three (3, 4 and the final 0); 4,500 is ambiguous, so write 4.5 × 10³ or 4.50 × 10³.

        Rules for results:

        - **× and ÷**: keep as many significant figures as the least precise input
        - **+ and −**: keep as many decimal places as the least precise input

        A length measured as 12.3 cm divided by 7 s is 1.76 cm/s, not 1.757142857 cm/s. Extra digits claim precision you don't have.
    '''),
    pread('Rounding to significant figures', [
        line('def sig(x, n): return float(f"{x:.{n}g}")', 'The `g` format keeps n significant figures.'),
        line('print(sig(12.3 / 7, 3), sig(0.0034049, 3), sig(98765, 2))', ''),
        line('print(12.3 / 7)', 'Unrounded: false precision.'),
    ]),
    teach('Accuracy versus precision', '''
        **Precision** is how many digits or how tightly repeated measurements agree. **Accuracy** is how close they are to the true value.

        A scale that always reads 2.000 kg for a 2.5 kg part is precise and inaccurate. Engineering specs state both: 25.00 ± 0.05 mm gives a tolerance band, not just a number.
    '''),
    pread('A tolerance check', [
        line('nominal, tol = 25.00, 0.05', 'mm'),
        line('parts = [24.97, 25.04, 25.06, 24.94]', ''),
        line('print([abs(p - nominal) <= tol for p in parts])', ''),
    ]),
    drill('Precision', [
        P('How many significant figures in 0.04050?', 4, 'Leading zeros don\'t count; 4, 0, 5 and the trailing 0 do.'),
        P('Round 3.14159 to 3 significant figures', 3.14, '3.14.'),
        P('Round 0.0067891 to 2 significant figures', 0.0068, '6.8 × 10⁻³.'),
        P('12.0 cm × 3.1 cm, reported to the right number of significant figures', 37, '37.2 has 3 figures; 3.1 limits it to 2: 37 cm².', unit='cm²'),
    ]),
    quiz(
        ('When multiplying, keep...', ['the fewest significant figures of the inputs', 'all digits'], 0, ''),
        ('A scale reads 2.000 kg every time for a 2.5 kg mass. It is...', ['Precise but inaccurate', 'Accurate but imprecise'], 0, ''),
    ),
    typealong('Measurement reporter', '''
        ```
        ```
    ''', ['m100.sigfigs', 'm100.rounding'], pwalks('', [
        ('A sig-fig function and two measurements', '', 'def sig(x, n):\n    return float(f"{x:.{n}g}")\n\nmass_kg, volume_l = 4.82, 1.9', ''),
        ('Report density to the precision the inputs allow', '1.9 has two significant figures, so the result gets two.', 'density = mass_kg / volume_l\nprint("raw", density)\nprint("report", sig(density, 2), "kg/L")', ''),
    ])),
    passign('Sig figs', '''
        Print 299792458 rounded to 3 significant figures using the `g` format and `float(...)`.
    ''', 'Prints 300000000.0', 'print(float(f"{299792458:.3g}"))', ['m100.sigfigs'], ['`f"{x:.3g}"`.']),
], [('Precision vs accuracy?', 'Precision is repeatability and resolution; accuracy is closeness to the true value.')])
