# MATH160 Trigonometry.

M('m160-m01', {'m160.radians': 'degrees and radians', 'm160.right-tri': 'right-triangle ratios', 'm160.exact': 'exact values of special angles'})

L('Degrees and radians', 15, ['m160.radians'], [
    ('Measuring angles by arc length', '''
        A **radian** is the angle whose arc equals the radius. A full turn is 2π rad = 360°, so 1 rad ≈ 57.3°.

        Convert: rad = deg × π/180.

        Radians make formulas clean: arc length s = rθ, sector area ½r²θ, angular speed v = rω. Calculus with sin and cos requires radians.
    ''', 'Conversions', '''
        import math
        for d in (30, 45, 90, 180, 270):
            print(d, round(math.radians(d), 6), round(d * math.pi / 180, 6))
    '''),
    ('Arc length and sectors', '''
        A 0.3 m wrench turned through 40°: the hand moves s = rθ = 0.3 × 0.698 = 0.209 m.

        Pizza slice of radius 18 cm and angle 45°: area ½r²θ = ½ × 324 × π/4 ≈ 127 cm².
    ''', 'Arc and sector', '''
        import math
        r, deg = 0.18, 45
        th = math.radians(deg)
        print(round(r * th, 4), round(0.5 * r * r * th, 5))
    ''')],
    [P('90° in radians (four decimals)', 'math.pi/2', '× π/180.', tol=0.0001),
     P('π/3 rad in degrees', 60, '× 180/π.', tol=1e-9, unit='°'),
     P('Arc length (m, four decimals): r = 0.3, θ = 40°', '0.3*math.radians(40)', 'rθ.', tol=0.0001, unit='m'),
     P('Degrees (one decimal) in 1 radian', 'math.degrees(1)', '180/π.', tol=0.05, unit='°')],
    [('Arc length s = rθ requires θ in...', ['radians', 'degrees'], 0, ''),
     ('A full turn is...', ['2π radians', 'π radians'], 0, '')],
    ('Angle converter', [
        ('Degrees ↔ radians and degrees-minutes-seconds', 'import math\ndef dms(deg):\n    d = int(deg)\n    m = int((deg - d) * 60)\n    s = round(((deg - d) * 60 - m) * 60, 2)\n    return d, m, s'),
        ('Convert 1 rad and 2.5 rad to d°m′s″', 'print(dms(math.degrees(1)), dms(math.degrees(2.5)))')]),
    ('Wheel distance', '''
        A 0.35 m radius wheel turns 7.5 radians. Print the distance rolled in metres.
    ''', 'print(round(0.35 * 7.5, 4))', 's = rθ.'),
    ('Why radians?', 'They make s = rθ and the calculus of sin and cos work without extra constants.'))

L('Right-triangle ratios', 18, ['m160.right-tri'], [
    ('SOH CAH TOA', '''
        In a right triangle with angle θ:

        - sin θ = opposite/hypotenuse
        - cos θ = adjacent/hypotenuse
        - tan θ = opposite/adjacent

        Inverse functions recover the angle: θ = arctan(opp/adj).

        Surveying, ramps, roof pitch and force components all use these.
    ''', 'Height of a tree', '''
        import math
        distance, angle = 25.0, 32.0  ## m from the base, elevation angle
        eye = 1.6
        print(round(distance * math.tan(math.radians(angle)) + eye, 3))
    '''),
    ('Slopes and grades', '''
        A road grade of 8% means 8 m rise per 100 m horizontal: angle arctan(0.08) ≈ 4.57°. Wheelchair ramps are limited to 1:12 (≈ 4.76°).
    ''', 'Grade to angle', '''
        import math
        for grade in (0.05, 0.08, 1 / 12, 0.25):
            print(round(grade, 4), round(math.degrees(math.atan(grade)), 3))
    ''')],
    [P('sin θ for opposite 3, hypotenuse 5', 0.6, 'opp/hyp.'),
     P('tan θ for opposite 3, adjacent 4', 0.75, 'opp/adj.'),
     P('Angle (°, two decimals) with tan θ = 0.75', 'math.degrees(math.atan(0.75))', 'arctan.', tol=0.005, unit='°'),
     P('Ramp length (m, three decimals) for 0.5 m rise at 4.76°', '0.5/math.sin(math.radians(4.76))', 'rise/sin θ.', tol=0.0005, unit='m')],
    [('cos θ =', ['adjacent/hypotenuse', 'opposite/adjacent'], 0, ''),
     ('To find an angle from two sides, use...', ['an inverse trig function', 'the sine rule only'], 0, '')],
    ('Survey calculator', [
        ('Height from two angle readings a known distance apart', 'import math\nd, a1, a2 = 30.0, 28.0, 40.0  # step 30 m closer, angle rises from 28° to 40°\nt1, t2 = math.tan(math.radians(a1)), math.tan(math.radians(a2))'),
        ('Solve h = x·t2 = (x + d)·t1 for x, then h', 'x = d * t1 / (t2 - t1)\nprint(round(x, 3), round(x * t2, 3))')]),
    ('Ladder', '''
        A 6 m ladder leans at 70° to the ground. Print how high it reaches up the wall, rounded to 3 decimals.
    ''', 'import math\nprint(round(6 * math.sin(math.radians(70)), 3))', 'opp = hyp·sin θ.'),
    ('SOH CAH TOA?', 'sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent.'))

L('Exact values', 15, ['m160.exact'], [
    ('Special angles', '''
        From the 45-45-90 triangle (sides 1, 1, √2) and the 30-60-90 triangle (sides 1, √3, 2):

        - sin 30° = ½, cos 30° = √3/2, tan 30° = 1/√3
        - sin 45° = cos 45° = √2/2, tan 45° = 1
        - sin 60° = √3/2, cos 60° = ½, tan 60° = √3

        Knowing these lets you check calculator answers and simplify exactly.
    ''', 'Exact vs decimal', '''
        import math
        print(round(math.sin(math.pi / 6), 12), round(math.cos(math.pi / 4) - math.sqrt(2) / 2, 15), round(math.tan(math.pi / 3) - math.sqrt(3), 12))
    '''),
    ('Pattern for sines', '''
        sin 0°, 30°, 45°, 60°, 90° = √0/2, √1/2, √2/2, √3/2, √4/2. Cosines run the same list backwards.
    ''', 'The √n/2 pattern', '''
        import math
        print([round(math.sqrt(n) / 2, 6) for n in range(5)])
        print([round(math.sin(math.radians(d)), 6) for d in (0, 30, 45, 60, 90)])
    ''')],
    [P('sin 30°', 0.5, 'Half the hypotenuse.'),
     P('cos 60°', 0.5, 'Same as sin 30°.'),
     P('tan 45°', 1, 'Equal legs.'),
     P('sin 60° (four decimals)', 'math.sqrt(3)/2', '√3/2.', tol=0.0001)],
    [('sin 45° equals...', ['√2/2', '½'], 0, ''),
     ('Sides of a 30-60-90 triangle are in ratio...', ['1 : √3 : 2', '1 : 1 : √2'], 0, '')],
    ('Exact-value table', [
        ('Table of sin, cos, tan at special angles', 'import math\nangles = [0, 30, 45, 60, 90]\nrow = lambda f: [round(f(math.radians(a)), 4) if abs(math.cos(math.radians(a))) > 1e-12 or f is not math.tan else "undefined" for a in angles]'),
        ('Print the three rows', 'for name, f in (("sin", math.sin), ("cos", math.cos), ("tan", math.tan)):\n    print(name, row(f))')]),
    ('Equilateral height', '''
        An equilateral triangle has side 10. Print its height (10·sin 60°), rounded to 4 decimals.
    ''', 'import math\nprint(round(10 * math.sin(math.radians(60)), 4))', 'Split into two 30-60-90 triangles.'),
    ('sin of 0°, 30°, 45°, 60°, 90°?', '√0/2, √1/2, √2/2, √3/2, √4/2.'))

M('m160-m02', {'m160.unit-circle': 'the unit circle and reference angles', 'm160.trig-graphs': 'graphs of trigonometric functions', 'm160.inverse-trig': 'inverse trigonometric functions'})

L('The unit circle', 18, ['m160.unit-circle'], [
    ('Trig beyond 90°', '''
        Point at angle θ on the unit circle: (cos θ, sin θ). This defines trig for every angle, including negative ones.

        Signs by quadrant: I all positive; II sin positive; III tan positive; IV cos positive.

        **Reference angle**: the acute angle to the x-axis. sin 150° = sin 30° = ½; cos 210° = −cos 30°.
    ''', 'Signs around the circle', '''
        import math
        for d in (30, 150, 210, 330):
            t = math.radians(d)
            print(d, round(math.cos(t), 4), round(math.sin(t), 4), round(math.tan(t), 4))
    '''),
    ('Periodicity and symmetry', '''
        sin(θ + 360°) = sin θ; sin(−θ) = −sin θ (odd); cos(−θ) = cos θ (even); sin(180° − θ) = sin θ.

        These identities explain why an equation like sin θ = ½ has **two** solutions per turn: 30° and 150°.
    ''', 'Two solutions per turn', '''
        import math
        print([d for d in range(360) if abs(math.sin(math.radians(d)) - 0.5) < 1e-9])
    ''')],
    [P('sin 150°', 0.5, 'Reference angle 30°.', tol=1e-9),
     P('cos 180°', -1, 'Point (−1, 0).', tol=1e-9),
     P('Reference angle of 225°', 45, '225 − 180.', unit='°'),
     P('sin 210°', -0.5, 'Quadrant III, reference 30°.', tol=1e-9)],
    [('In quadrant II, which is positive?', ['sin', 'cos'], 0, ''),
     ('cos(−θ) =', ['cos θ', '−cos θ'], 0, 'Cosine is even.')],
    ('Clock hand', [
        ('Tip of a minute hand (length 12 cm) at each 10 minutes; 0 min points up', 'import math\ntip = lambda m: (round(12 * math.sin(2 * math.pi * m / 60), 3), round(12 * math.cos(2 * math.pi * m / 60), 3))'),
        ('Positions through the hour', 'print([tip(m) for m in range(0, 60, 10)])')]),
    ('Solutions', '''
        Print all whole-degree solutions in [0, 360) of cos θ = −√3/2 (tolerance 1e−9).
    ''', 'import math\nprint([d for d in range(360) if abs(math.cos(math.radians(d)) + math.sqrt(3) / 2) < 1e-9])', 'Reference 30° in quadrants II and III.'),
    ('Unit-circle definition?', 'The point at angle θ on the unit circle is (cos θ, sin θ), defining trig for every angle.'))

L('Graphs of trig functions', 18, ['m160.trig-graphs'], [
    ('Waves on axes', '''
        y = A sin(B(x − C)) + D:

        - Amplitude |A|
        - Period 2π/B
        - Phase shift C (right)
        - Vertical shift D (midline)

        tan has period π and vertical asymptotes where cos = 0.

        Tides, daylight hours, AC voltage, and seasonal temperature all fit this model.
    ''', 'Daylight hours model', '''
        import math
        day = lambda n: 12 + 2.4 * math.sin(2 * math.pi * (n - 80) / 365)  ## n = day of year
        print([round(day(n), 2) for n in (1, 80, 172, 266, 355)])
    '''),
    ('Reading parameters from data', '''
        Amplitude = (max − min)/2; midline = (max + min)/2; period = time between peaks.

        A tide from 0.4 m to 3.2 m every 12.4 hours: A = 1.4, D = 1.8, B = 2π/12.4.
    ''', 'Tide model', '''
        import math
        A, D, P = 1.4, 1.8, 12.4
        h = lambda t: D + A * math.cos(2 * math.pi * t / P)  ## high tide at t = 0
        print([round(h(t), 3) for t in (0, 3.1, 6.2, 9.3, 12.4)])
    ''')],
    [P('Period of sin(3x) (four decimals)', '2*math.pi/3', '2π/B.', tol=0.0001),
     P('Amplitude of −4 sin x', 4, '|A|.'),
     P('Midline of a tide from 0.4 to 3.2 m', 1.8, '(max + min)/2.', unit='m'),
     P('Period of tan x (four decimals)', 'math.pi', 'π.', tol=0.0001)],
    [('In y = A sin(Bx), the period is...', ['2π/B', 'B/2π'], 0, ''),
     ('tan x has asymptotes where...', ['cos x = 0', 'sin x = 0'], 0, '')],
    ('Fitting a seasonal model', [
        ('Monthly mean temperatures', 'import math\ntemps = [3, 4, 8, 12, 16, 19, 22, 21, 17, 12, 7, 4]\nA = (max(temps) - min(temps)) / 2\nD = (max(temps) + min(temps)) / 2\npeak = temps.index(max(temps))'),
        ('Model vs data', 'model = [D + A * math.cos(2 * math.pi * (m - peak) / 12) for m in range(12)]\nprint(round(A, 2), round(D, 2), round(max(abs(a - b) for a, b in zip(model, temps)), 2))')]),
    ('Parameters', '''
        For y = 5 sin(4(x − 1)) + 2 print amplitude, period (rounded to 4 decimals), phase shift and midline.
    ''', 'import math\nprint(5, round(2 * math.pi / 4, 4), 1, 2)', 'Read A, 2π/B, C, D.'),
    ('Parameters of y = A sin(B(x − C)) + D?', 'Amplitude |A|, period 2π/B, phase shift C, midline D.'))

L('Inverse trig functions', 15, ['m160.inverse-trig'], [
    ('Angles from ratios', '''
        arcsin, arccos, arctan return **one** angle (the principal value):

        - arcsin: [−90°, 90°]
        - arccos: [0°, 180°]
        - arctan: (−90°, 90°)

        Other solutions come from symmetry. For directions in the plane use **atan2(y, x)**: it returns the correct angle in all four quadrants.
    ''', 'atan vs atan2', '''
        import math
        for x, y in [(1, 1), (-1, 1), (-1, -1), (1, -1)]:
            print((x, y), round(math.degrees(math.atan(y / x)), 1), round(math.degrees(math.atan2(y, x)), 1))
    '''),
    ('Domain limits', '''
        arcsin(1.2) is undefined: no angle has a sine above 1. In code, rounding can push a value like 1.0000000002 past the limit: clamp before calling acos/asin.
    ''', 'Clamping', '''
        import math
        v = 1.0000000002
        try:
            math.acos(v)
        except ValueError as err:
            print("error:", err)
        print(math.acos(max(-1.0, min(1.0, v))))
    ''')],
    [P('arcsin(0.5) in degrees', 30, 'Principal value.', tol=1e-9, unit='°'),
     P('arccos(−1) in degrees', 180, 'cos 180° = −1.', tol=1e-9, unit='°'),
     P('atan2(1, −1) in degrees', 135, 'Quadrant II.', tol=1e-9, unit='°'),
     P('Second solution in [0, 360) of sin θ = 0.5', 150, '180 − 30.', unit='°')],
    [('For a direction from (x, y), use...', ['atan2(y, x)', 'atan(y/x)'], 0, ''),
     ('arccos returns angles in...', ['[0°, 180°]', '[−90°, 90°]'], 0, '')],
    ('Bearing calculator', [
        ('Compass bearing (clockwise from north) from point A to B', 'import math\ndef bearing(a, b):\n    dx, dy = b[0] - a[0], b[1] - a[1]  # x east, y north\n    return round(math.degrees(math.atan2(dx, dy)) % 360, 2)'),
        ('Bearings to four points', 'print([bearing((0, 0), p) for p in [(0, 5), (5, 5), (-3, -3), (-4, 1)]])')]),
    ('Angle between vectors', '''
        Print the angle (degrees) between (2, 1) and (1, 3) using arccos of the normalised dot product, clamped, rounded to 4 decimals.
    ''', 'import math\na, b = (2, 1), (1, 3)\nc = (a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))\nprint(round(math.degrees(math.acos(max(-1, min(1, c)))), 4))', 'cos θ = a·b/(|a||b|).'),
    ('Why atan2?', 'It uses the signs of both coordinates to return the angle in the correct quadrant.'))

M('m160-m03', {'m160.pythag-id': 'Pythagorean identities', 'm160.sum-angle': 'sum and difference identities', 'm160.double-angle': 'double-angle and product identities'})

L('Pythagorean identities', 15, ['m160.pythag-id'], [
    ('Why sin² + cos² = 1', '''
        The point (cos θ, sin θ) is on the unit circle, so cos²θ + sin²θ = 1. Divide by cos²θ: 1 + tan²θ = sec²θ.

        Use it to find one ratio from another: if sin θ = 3/5 in quadrant II, cos θ = −4/5.

        Identities are statements true for **every** angle, not equations to solve.
    ''', 'Checking an identity at many angles', '''
        import math
        print(max(abs(math.sin(t) ** 2 + math.cos(t) ** 2 - 1) for t in [k * 0.37 for k in range(100)]) < 1e-14)
        print(max(abs(1 + math.tan(t) ** 2 - 1 / math.cos(t) ** 2) for t in [0.1, 0.7, 1.2, 2.5]) < 1e-9)
    '''),
    ('Proof vs numerical check', '''
        A numerical check at many points builds confidence, and catches false identities quickly, but only an algebraic argument proves it for all θ. Use checks to test your algebra, not replace it.
    ''', 'Catching a false identity', '''
        import math
        claim = lambda t: math.sin(2 * t) - 2 * math.sin(t)  ## false "identity"
        print([round(claim(t), 4) for t in (0.0, 0.5, 1.0)])
    ''')],
    [P('cos θ if sin θ = 3/5 in quadrant II', -0.8, '−√(1 − 9/25).'),
     P('tan θ in that case', -0.75, 'sin/cos.'),
     P('sin²(1.234) + cos²(1.234)', 1, 'Identity.', tol=1e-12)],
    [('An identity holds...', ['for every angle', 'for one angle'], 0, ''),
     ('A numerical check of an identity...', ['builds confidence but is not a proof', 'is a proof'], 0, '')],
    ('Identity tester', [
        ('Test a claimed identity at random angles', 'import math, random\nrandom.seed(1)\ndef holds(lhs, rhs, n=1000):\n    for _ in range(n):\n        t = random.uniform(-6, 6)\n        if abs(math.cos(t)) < 1e-3:\n            continue\n        if abs(lhs(t) - rhs(t)) > 1e-9:\n            return False\n    return True'),
        ('Three claims', 'print(holds(lambda t: math.sin(t) ** 2, lambda t: 1 - math.cos(t) ** 2), holds(lambda t: math.tan(t) ** 2 + 1, lambda t: 1 / math.cos(t) ** 2), holds(lambda t: math.sin(2 * t), lambda t: 2 * math.sin(t)))')]),
    ('From one ratio to another', '''
        cos θ = 5/13 with θ in quadrant IV. Print sin θ and tan θ as fractions using Fraction.
    ''', 'from fractions import Fraction as F\nprint(F(-12, 13), F(-12, 5))', 'sin = −√(1 − 25/169).'),
    ('Pythagorean identity?', 'sin²θ + cos²θ = 1, because (cos θ, sin θ) lies on the unit circle.'))

L('Sum and difference identities', 18, ['m160.sum-angle'], [
    ('Angles that add', '''
        - sin(a ± b) = sin a cos b ± cos a sin b
        - cos(a ± b) = cos a cos b ∓ sin a sin b

        Why they hold: rotating by a then b is rotating by a + b, and composing rotation matrices (MATH240) gives exactly these formulas.

        sin 75° = sin(45° + 30°) = (√6 + √2)/4.
    ''', 'Rotation composition gives the identities', '''
        import math
        a, b = 0.4, 0.9
        R = lambda t: [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]
        A, B = R(a), R(b)
        AB = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        print(round(AB[0][0], 12), round(math.cos(a + b), 12), round(AB[1][0], 12), round(math.sin(a + b), 12))
    '''),
    ('Combining sinusoids', '''
        a sin x + b cos x = R sin(x + φ), with R = √(a² + b²), φ = atan2(b, a). Any mix of sine and cosine at one frequency is a single shifted sine.
    ''', 'Harmonic form', '''
        import math
        a, b = 3.0, 4.0
        R, phi = math.hypot(a, b), math.atan2(b, a)
        print(R, round(math.degrees(phi), 4), max(abs(a * math.sin(x) + b * math.cos(x) - R * math.sin(x + phi)) for x in [k / 10 for k in range(63)]) < 1e-12)
    ''')],
    [P('sin 75° (four decimals)', '(math.sqrt(6)+math.sqrt(2))/4', 'sin(45° + 30°).', tol=0.0001),
     P('cos 15° (four decimals)', '(math.sqrt(6)+math.sqrt(2))/4', 'cos(45° − 30°).', tol=0.0001),
     P('R for 3 sin x + 4 cos x', 5, '√(9 + 16).'),
     P('cos(a + b) for cos a = 0.6, sin a = 0.8, cos b = 0, sin b = 1', -0.8, '0 − 0.8.')],
    [('sin(a + b) =', ['sin a cos b + cos a sin b', 'sin a + sin b'], 0, ''),
     ('a sin x + b cos x is...', ['a single shifted sine', 'not periodic'], 0, '')],
    ('Exact values table', [
        ('Exact sin and cos at multiples of 15° via sums', 'import math\nexact = {15: ((math.sqrt(6) - math.sqrt(2)) / 4, (math.sqrt(6) + math.sqrt(2)) / 4), 75: ((math.sqrt(6) + math.sqrt(2)) / 4, (math.sqrt(6) - math.sqrt(2)) / 4)}'),
        ('Compare with the library', 'for d, (s, c) in exact.items():\n    print(d, round(s - math.sin(math.radians(d)), 14), round(c - math.cos(math.radians(d)), 14))')]),
    ('Phase', '''
        Write 5 sin x − 12 cos x as R sin(x + φ). Print R and φ in degrees rounded to 4 decimals.
    ''', 'import math\nprint(math.hypot(5, -12), round(math.degrees(math.atan2(-12, 5)), 4))', 'R = √(a² + b²), φ = atan2(b, a).'),
    ('Where do the sum identities come from?', 'Composing rotations: rotating by a then b equals rotating by a + b.'))

L('Double-angle and product identities', 15, ['m160.double-angle'], [
    ('Doubling', '''
        - sin 2θ = 2 sin θ cos θ
        - cos 2θ = cos²θ − sin²θ = 2cos²θ − 1 = 1 − 2sin²θ
        - Power reduction: sin²θ = (1 − cos 2θ)/2, cos²θ = (1 + cos 2θ)/2

        Projectile range v² sin 2θ/g peaks at 45° because sin 2θ peaks at 90°. Power reduction is how ∫sin² is done (MATH220).
    ''', 'Range uses sin 2θ', '''
        import math
        v, g = 20.0, 9.81
        for d in (30, 45, 60):
            t = math.radians(d)
            print(d, round(2 * v * v * math.sin(t) * math.cos(t) / g, 4), round(v * v * math.sin(2 * t) / g, 4))
    '''),
    ('Products to sums', '''
        sin A sin B = ½[cos(A − B) − cos(A + B)]. Multiplying two frequencies gives their sum and difference: how radios mix signals and why beats appear.
    ''', 'Mixing two frequencies', '''
        import math
        A, B = 2 * math.pi * 1000, 2 * math.pi * 900
        t = 0.00123
        print(round(math.sin(A * t) * math.sin(B * t), 12), round(0.5 * (math.cos((A - B) * t) - math.cos((A + B) * t)), 12))
    ''')],
    [P('sin 2θ if sin θ = 0.6, cos θ = 0.8', 0.96, '2·0.6·0.8.'),
     P('cos 2θ for the same θ', 0.28, '0.64 − 0.36.'),
     P('Frequencies produced by mixing 1000 Hz and 900 Hz: the lower one', 100, 'Difference.', unit='Hz')],
    [('sin²θ =', ['(1 − cos 2θ)/2', '(1 + cos 2θ)/2'], 0, ''),
     ('Multiplying two sinusoids produces...', ['sum and difference frequencies', 'the same frequency'], 0, '')],
    ('Identity check', [
        ('Compare both sides of three double-angle identities', 'import math\nts = [k * 0.21 for k in range(30)]\nchecks = [\n    max(abs(math.sin(2 * t) - 2 * math.sin(t) * math.cos(t)) for t in ts),\n    max(abs(math.cos(2 * t) - (1 - 2 * math.sin(t) ** 2)) for t in ts),\n    max(abs(math.cos(t) ** 2 - (1 + math.cos(2 * t)) / 2) for t in ts),\n]'),
        ('All errors tiny?', 'print(all(c < 1e-14 for c in checks))')]),
    ('Half angle', '''
        Using cos²(θ/2) = (1 + cos θ)/2 with θ = 60°, print cos 30° rounded to 6 decimals.
    ''', 'import math\nprint(round(math.sqrt((1 + 0.5) / 2), 6))', 'cos 60° = ½.'),
    ('Double-angle formulas?', 'sin 2θ = 2 sin θ cos θ; cos 2θ = cos²θ − sin²θ.'))

M('m160-m04', {'m160.sine-rule': 'the law of sines', 'm160.cosine-rule': 'the law of cosines', 'm160.vectors': 'vector components and resolution'})

L('The law of sines', 18, ['m160.sine-rule'], [
    ('Any triangle, not just right ones', '''
        a/sin A = b/sin B = c/sin C (side opposite each angle).

        Use when you know an angle and its opposite side plus one more piece. Triangulation (surveying, GPS-free positioning) is built on it.

        Ambiguous case (SSA): two different triangles may fit; check whether 180° − B also works.
    ''', 'Triangulating a distance', '''
        import math
        base = 200.0  ## m between two observers
        A, B = math.radians(62), math.radians(71)
        C = math.pi - A - B
        a = base * math.sin(A) / math.sin(C)  ## side opposite A
        b = base * math.sin(B) / math.sin(C)
        print(round(math.degrees(C), 2), round(a, 3), round(b, 3))
    '''),
    ('The ambiguous case', '''
        Given a = 7, b = 10, A = 30°: sin B = 10 sin 30°/7 = 0.714, so B = 45.6° or 134.4°. Both leave room for C, so two triangles exist.
    ''', 'Two possible triangles', '''
        import math
        a, b, A = 7.0, 10.0, math.radians(30)
        sB = b * math.sin(A) / a
        B1 = math.asin(sB)
        B2 = math.pi - B1
        for B in (B1, B2):
            C = math.pi - A - B
            if C > 0:
                print(round(math.degrees(B), 2), round(math.degrees(C), 2), round(a * math.sin(C) / math.sin(A), 4))
    ''')],
    [P('Third angle when A = 62°, B = 71°', 47, '180 − 133.', unit='°'),
     P('Side b (four decimals): a = 10, A = 30°, B = 45°', '10*math.sin(math.radians(45))/0.5', 'a sin B/sin A.', tol=0.0001),
     P('Number of triangles for a = 7, b = 10, A = 30°', 2, 'Ambiguous case.')],
    [('The law of sines relates each side to...', ['the sine of its opposite angle', 'the adjacent angle'], 0, ''),
     ('The ambiguous case occurs with...', ['two sides and a non-included angle (SSA)', 'three sides'], 0, '')],
    ('Distance across a river', [
        ('Baseline AB = 120 m on one bank; angles to a tree C on the far bank', 'import math\nAB = 120.0\nA, B = math.radians(55), math.radians(68)\nC = math.pi - A - B\nAC = AB * math.sin(B) / math.sin(C)'),
        ('Perpendicular width of the river', 'print(round(AC, 3), round(AC * math.sin(A), 3))')]),
    ('Missing side', '''
        In a triangle with A = 40°, B = 75° and side a = 12, print side c rounded to 4 decimals.
    ''', 'import math\nC = 180 - 40 - 75\nprint(round(12 * math.sin(math.radians(C)) / math.sin(math.radians(40)), 4))', 'c = a sin C/sin A.'),
    ('Law of sines?', 'a/sin A = b/sin B = c/sin C in any triangle.'))

L('The law of cosines', 18, ['m160.cosine-rule'], [
    ('Pythagoras, generalised', '''
        c² = a² + b² − 2ab cos C.

        When C = 90°, the cos term vanishes: Pythagoras. Use it for two sides and the included angle (SAS), or all three sides (SSS) to find an angle:

        cos C = (a² + b² − c²)/(2ab).

        **Heron's formula** gives area from three sides: √(s(s − a)(s − b)(s − c)), s = half the perimeter.
    ''', 'Distance between two ships', '''
        import math
        a, b, C = 8.0, 11.0, math.radians(52)  ## km from port and angle between their courses
        print(round(math.sqrt(a * a + b * b - 2 * a * b * math.cos(C)), 4))
    '''),
    ('Angles from sides', '''
        A triangle with sides 5, 7, 9: largest angle opposite 9: cos C = (25 + 49 − 81)/70 = −0.1, C ≈ 95.7° (obtuse).
    ''', 'All three angles and the area', '''
        import math
        a, b, c = 5.0, 7.0, 9.0
        C = math.degrees(math.acos((a * a + b * b - c * c) / (2 * a * b)))
        A = math.degrees(math.acos((b * b + c * c - a * a) / (2 * b * c)))
        s = (a + b + c) / 2
        print(round(A, 3), round(180 - A - C, 3), round(C, 3), round(math.sqrt(s * (s - a) * (s - b) * (s - c)), 4))
    ''')],
    [P('Side c (four decimals): a = 8, b = 11, C = 52°', 'math.sqrt(64+121-176*math.cos(math.radians(52)))', 'c² = a² + b² − 2ab cos C.', tol=0.0001),
     P('cos of the largest angle of the 5-7-9 triangle', -0.1, '(25 + 49 − 81)/70.'),
     P("Heron area of a 3-4-5 triangle", 6, 's = 6: √(6·3·2·1).'),
     P('c when a = 3, b = 4, C = 90°', 5, 'Pythagoras.')],
    [('With C = 90°, the law of cosines becomes...', ["Pythagoras' theorem", 'the law of sines'], 0, ''),
     ('Use the law of cosines when you know...', ['three sides or SAS', 'two angles'], 0, '')],
    ('Triangle solver', [
        ('Solve a triangle from three sides', 'import math\ndef solve_sss(a, b, c):\n    A = math.degrees(math.acos((b * b + c * c - a * a) / (2 * b * c)))\n    B = math.degrees(math.acos((a * a + c * c - b * b) / (2 * a * c)))\n    return round(A, 3), round(B, 3), round(180 - A - B, 3)'),
        ('Three triangles', 'print(solve_sss(3, 4, 5), solve_sss(6, 6, 6), solve_sss(7, 8, 13))')]),
    ('Field area', '''
        A triangular field has sides 120 m, 95 m, 150 m. Print its area by Heron's formula, rounded to 2 decimals.
    ''', 'import math\na, b, c = 120, 95, 150\ns = (a + b + c) / 2\nprint(round(math.sqrt(s * (s - a) * (s - b) * (s - c)), 2))', 's = half the perimeter.'),
    ('Law of cosines?', 'c² = a² + b² − 2ab cos C, generalising Pythagoras.'))

L('Vector components', 18, ['m160.vectors'], [
    ('Splitting into x and y', '''
        A vector of size F at angle θ from the x-axis: Fx = F cos θ, Fy = F sin θ. Recombine: F = √(Fx² + Fy²), θ = atan2(Fy, Fx).

        To add forces, add components, then recombine. That's how a sign hanging from two cables, a boat crossing a current, or wind on a plane is analysed.
    ''', 'Resultant of three forces', '''
        import math
        forces = [(50, 0), (80, 60), (40, 200)]  ## (newtons, degrees)
        fx = sum(F * math.cos(math.radians(a)) for F, a in forces)
        fy = sum(F * math.sin(math.radians(a)) for F, a in forces)
        print(round(fx, 3), round(fy, 3), round(math.hypot(fx, fy), 3), round(math.degrees(math.atan2(fy, fx)), 3))
    '''),
    ('Navigation with a current', '''
        A boat heads north at 4 m/s; current flows east at 1.5 m/s. Actual velocity: (1.5, 4), speed 4.27 m/s, 20.6° east of north. To go straight north, aim upstream so the east components cancel.
    ''', 'Heading to cross straight', '''
        import math
        boat, current = 4.0, 1.5
        aim = math.degrees(math.asin(current / boat))  ## degrees west of north
        print(round(aim, 3), round(math.sqrt(boat ** 2 - current ** 2), 4))
    ''')],
    [P('x-component (three decimals) of 80 N at 60°', 40, '80 cos 60°.', tol=0.0005, unit='N'),
     P('Magnitude of (6, 8)', 10, '√(36 + 64).'),
     P('Ground speed (m/s, four decimals): 4 north + 1.5 east', 'math.hypot(4,1.5)', '√(16 + 2.25).', tol=0.0001, unit='m/s'),
     P('Aim angle (°, three decimals) upstream to cross straight', 'math.degrees(math.asin(1.5/4))', 'arcsin(current/boat).', tol=0.0005, unit='°')],
    [('To add vectors...', ['add components', 'add magnitudes'], 0, ''),
     ('Fx for a force F at angle θ is...', ['F cos θ', 'F sin θ'], 0, '')],
    ('Cable tensions', [
        ('A 500 N sign hangs from two cables at 30° and 45° above horizontal', 'import math\nW = 500.0\na, b = math.radians(30), math.radians(45)'),
        ('Solve T1 cos a = T2 cos b and T1 sin a + T2 sin b = W', 'T1 = W / (math.sin(a) + math.cos(a) * math.tan(b))\nT2 = T1 * math.cos(a) / math.cos(b)\nprint(round(T1, 3), round(T2, 3))')]),
    ('Wind correction', '''
        An aircraft flies at 220 km/h airspeed heading east; wind blows north at 40 km/h. Print ground speed (km/h) and track angle north of east, rounded to 3 decimals.
    ''', 'import math\nprint(round(math.hypot(220, 40), 3), round(math.degrees(math.atan2(40, 220)), 3))', 'Add components.'),
    ('How do you add forces at angles?', 'Resolve each into x and y components, add, then recombine with √ and atan2.'))

M('m160-m05', {'m160.periodic': 'periodic motion and phase', 'm160.superposition': 'superposition of waves', 'm160.harmonic': 'harmonic motion modelling'})

L('Periodic motion and phase', 15, ['m160.periodic'], [
    ('Frequency, period, phase', '''
        x(t) = A sin(ωt + φ): angular frequency ω = 2πf, period T = 1/f, phase φ (where in the cycle it starts).

        Two signals at the same frequency differ by a phase. A 90° phase difference means one peaks when the other crosses zero (current and voltage in a capacitor).
    ''', 'Phase lead and lag', '''
        import math
        f = 50
        w = 2 * math.pi * f
        for t_ms in (0, 2.5, 5, 7.5):
            t = t_ms / 1000
            print(t_ms, round(math.sin(w * t), 4), round(math.sin(w * t + math.pi / 2), 4))
    '''),
    ('Time delay as phase', '''
        A delay of Δt shifts phase by ωΔt. At 1 kHz, a 0.25 ms delay is a quarter cycle (90°). That's why sound from two speakers can cancel at certain spots.
    ''', 'Delay to phase', '''
        import math
        for f, dt in [(50, 0.005), (1000, 0.00025), (1000, 0.0005)]:
            print(f, dt, round(math.degrees(2 * math.pi * f * dt), 2))
    ''')],
    [P('Angular frequency (rad/s, three decimals) of 50 Hz', '2*math.pi*50', '2πf.', tol=0.0005),
     P('Period (ms) of 400 Hz', 2.5, '1/f.', unit='ms'),
     P('Phase (°) of a 0.25 ms delay at 1 kHz', 90, '360·f·Δt.', unit='°')],
    [('A 90° phase difference means one signal peaks when the other...', ['crosses zero', 'also peaks'], 0, ''),
     ('A time delay corresponds to a phase shift of...', ['ωΔt', 'Δt/ω'], 0, '')],
    ('Phase meter', [
        ('Two sampled sinusoids with an unknown phase difference', 'import math\nf, fs = 50.0, 10000.0\na = [math.sin(2 * math.pi * f * n / fs) for n in range(400)]\nb = [math.sin(2 * math.pi * f * n / fs - math.radians(35)) for n in range(400)]'),
        ('Estimate the phase from the correlation: cos φ = 2·mean(a·b)', 'c = 2 * sum(x * y for x, y in zip(a, b)) / len(a)\nprint(round(math.degrees(math.acos(c)), 2))')]),
    ('Phase from delay', '''
        A 60 Hz signal is delayed 2 ms. Print the phase shift in degrees.
    ''', 'print(round(360 * 60 * 0.002, 2))', '360 f Δt.'),
    ('Phase?', 'Where in its cycle a sinusoid is; a delay Δt corresponds to a phase shift ωΔt.'))

L('Superposition of waves', 18, ['m160.superposition'], [
    ('Adding sinusoids', '''
        Same frequency: the sum is a sinusoid with amplitude √(A₁² + A₂² + 2A₁A₂cos Δφ). In phase: A₁ + A₂; opposite: |A₁ − A₂|.

        Different frequencies: the sum is not a simple sinusoid. Close frequencies make **beats** at |f₁ − f₂|: sin a + sin b = 2 sin((a + b)/2) cos((a − b)/2).
    ''', 'Resultant amplitude vs phase difference', '''
        import math
        A1, A2 = 3.0, 2.0
        for d in (0, 60, 90, 180):
            print(d, round(math.sqrt(A1 ** 2 + A2 ** 2 + 2 * A1 * A2 * math.cos(math.radians(d))), 4))
    '''),
    ('Beats', '''
        Two tuning forks at 440 Hz and 444 Hz: the loudness rises and falls 4 times per second. The envelope is 2cos(2π·2t).
    ''', 'Envelope from the identity', '''
        import math
        f1, f2 = 440.0, 444.0
        t = 0.0371
        lhs = math.sin(2 * math.pi * f1 * t) + math.sin(2 * math.pi * f2 * t)
        rhs = 2 * math.sin(math.pi * (f1 + f2) * t) * math.cos(math.pi * (f1 - f2) * t)
        print(round(lhs, 12), round(rhs, 12), abs(f1 - f2))
    ''')],
    [P('Resultant amplitude of 3 and 2 in phase', 5, 'A₁ + A₂.'),
     P('Resultant amplitude of 3 and 2 at 180°', 1, '|A₁ − A₂|.'),
     P('Resultant amplitude (four decimals) of 3 and 2 at 90°', 'math.sqrt(13)', '√(9 + 4).', tol=0.0001),
     P('Beat frequency of 440 and 444 Hz', 4, '|f₁ − f₂|.', unit='Hz')],
    [('Close frequencies added together produce...', ['beats', 'a pure tone'], 0, ''),
     ('Opposite-phase equal waves...', ['cancel', 'double'], 0, '')],
    ('Noise cancellation', [
        ('A noise tone and an anti-noise tone with a small timing error', 'import math\nf = 200.0\nnoise = lambda t: math.sin(2 * math.pi * f * t)\nanti = lambda t, err: -math.sin(2 * math.pi * f * (t - err))'),
        ('Residual amplitude for several timing errors (µs)', 'for err_us in (0, 10, 50, 200):\n    err = err_us * 1e-6\n    peak = max(abs(noise(n / 100000) + anti(n / 100000, err)) for n in range(1000))\n    print(err_us, round(peak, 4))')]),
    ('Combined amplitude', '''
        Two waves of amplitude 4 and 4 differ in phase by 120°. Print the resultant amplitude rounded to 4 decimals.
    ''', 'import math\nprint(round(math.sqrt(16 + 16 + 32 * math.cos(math.radians(120))), 4))', 'Use the phasor formula.'),
    ('Beats?', 'Loudness fluctuation at |f₁ − f₂| when two close frequencies add.'))

L('Harmonic motion modelling', 18, ['m160.harmonic'], [
    ('Things that oscillate', '''
        Simple harmonic motion: x = A cos(ωt + φ), velocity −Aω sin(ωt + φ), acceleration −Aω² cos(ωt + φ) = −ω²x.

        Maximum speed Aω at the centre; maximum acceleration Aω² at the ends.

        Ferris wheels, pistons (approximately), pendulums and AC circuits all follow this pattern.
    ''', 'A Ferris wheel rider', '''
        import math
        R, hub, T = 20.0, 22.0, 120.0  ## m, m, seconds per turn
        h = lambda t: hub - R * math.cos(2 * math.pi * t / T)  ## starts at the bottom
        print([round(h(t), 3) for t in (0, 30, 60, 90, 120)])
    '''),
    ('Piston motion', '''
        A crank of radius r and connecting rod L: x = r cos θ + √(L² − r² sin²θ). For long rods it's nearly harmonic; short rods add a second harmonic, one reason engines vibrate.
    ''', 'Exact piston position vs harmonic approximation', '''
        import math
        r, L = 0.04, 0.14
        for d in (0, 45, 90, 135, 180):
            th = math.radians(d)
            exact = r * math.cos(th) + math.sqrt(L * L - (r * math.sin(th)) ** 2)
            approx = r * math.cos(th) + L
            print(d, round(exact, 5), round(approx, 5))
    ''')],
    [P('Max speed (m/s, four decimals): A = 0.05 m, f = 2 Hz', '0.05*2*math.pi*2', 'Aω.', tol=0.0001, unit='m/s'),
     P('Max acceleration (m/s², three decimals) for the same', '0.05*(4*math.pi)**2', 'Aω².', tol=0.0005, unit='m/s²'),
     P('Ferris wheel height at the top (R = 20, hub 22)', 42, 'hub + R.', unit='m')],
    [('In SHM, acceleration is proportional to...', ['−x', 'x²'], 0, ''),
     ('Maximum speed occurs...', ['at the centre', 'at the ends'], 0, '')],
    ('Time above a height', [
        ('Ferris wheel height function', 'import math\nh = lambda t: 22 - 20 * math.cos(2 * math.pi * t / 120)'),
        ('Seconds per turn spent above 32 m (exact: solve cos θ = −0.5)', 'above = sum(1 for k in range(120000) if h(k / 1000) > 32) / 1000\nprint(round(above, 2), round(120 * (2 * math.pi / 3) / (2 * math.pi), 2))')]),
    ('Spring speed', '''
        A mass on a spring oscillates with amplitude 0.08 m and period 0.5 s. Print its speed at x = 0.04 m: ω√(A² − x²), rounded to 4 decimals.
    ''', 'import math\nw = 2 * math.pi / 0.5\nprint(round(w * math.sqrt(0.08 ** 2 - 0.04 ** 2), 4))', 'Energy gives v = ω√(A² − x²).'),
    ('Simple harmonic motion?', 'x = A cos(ωt + φ) with acceleration −ω²x: speed peaks at the centre, acceleration at the ends.'))
