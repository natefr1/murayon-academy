# MATH200 Precalculus.

M('m200-m01', {'m200.domain-range': 'domain and range', 'm200.end-behaviour': 'end behaviour and growth', 'm200.asymptotes': 'asymptotes and discontinuities'})

L('Domain and range', 15, ['m200.domain-range'], [
    ('Where a function makes sense', '''
        **Domain**: inputs allowed. Exclude division by zero, even roots of negatives, logs of non-positive numbers, plus whatever the real situation forbids (negative lengths, more than 100% efficiency).

        **Range**: outputs produced.

        f(x) = √(x − 2): domain x ≥ 2, range y ≥ 0. g(x) = 1/(x − 3): domain x ≠ 3, range y ≠ 0.
    ''', 'Testing inputs against the domain', '''
        import math
        def safe(f, x):
            try:
                return round(f(x), 4)
            except (ValueError, ZeroDivisionError):
                return "undefined"
        f = lambda x: math.sqrt(x - 2) + math.log(5 - x)
        print([safe(f, x) for x in (1, 2, 3, 4.9, 5)])
    '''),
    ('Domains in models', '''
        A box with volume V(x) = x(30 − 2x)² only makes sense for 0 < x < 15. The algebra allows more; the physics doesn't. Always state the practical domain.
    ''', 'Physical domain', '''
        V = lambda x: x * (30 - 2 * x) ** 2
        print([(x, V(x)) for x in (-2, 0, 5, 15, 20)])  ## only 0 < x < 15 is a real box
    ''')],
    [P('Smallest x in the domain of √(x − 2)', 2, 'x − 2 ≥ 0.'),
     P('Excluded x for 1/(x − 3)', 3, 'Denominator zero.'),
     P('Upper limit of the domain of ln(5 − x) (excluded)', 5, '5 − x > 0.'),
     P('Minimum of the range of x² + 4', 4, 'x² ≥ 0.')],
    [('log(x) requires...', ['x > 0', 'x ≥ 0'], 0, ''),
     ('A model’s practical domain comes from...', ['the real situation as well as the algebra', 'the algebra only'], 0, '')],
    ('Domain scanner', [
        ('Find where a function is defined on a grid', 'import math\nf = lambda x: math.sqrt(9 - x * x) / (x - 1)\nok = []\nfor k in range(-40, 41):\n    x = k / 10\n    try:\n        f(x)\n        ok.append(x)\n    except (ValueError, ZeroDivisionError):\n        pass'),
        ('Smallest, largest and whether 1 is excluded', 'print(min(ok), max(ok), 1.0 in ok)')]),
    ('Range by sampling', '''
        Sample f(x) = x² − 4x + 7 at x = 0.00, 0.01, …, 5.00 and print the minimum value found, rounded to 4 decimals.
    ''', 'print(round(min((k / 100) ** 2 - 4 * (k / 100) + 7 for k in range(501)), 4))', 'The vertex is at x = 2.'),
    ('Domain?', 'All inputs for which the function is defined and makes sense.'))

L('End behaviour', 15, ['m200.end-behaviour'], [
    ('What happens far out', '''
        For large |x|, a polynomial behaves like its leading term: 3x⁴ − 100x³ eventually looks like 3x⁴.

        - Even degree, positive lead: both ends up
        - Odd degree, positive lead: left down, right up

        Growth hierarchy (MATH210): logs ≪ powers ≪ exponentials. For models, it decides which effect dominates long-term.
    ''', 'Leading term takes over', '''
        f = lambda x: 3 * x ** 4 - 100 * x ** 3
        for x in (10, 100, 1000):
            print(x, round(f(x) / (3 * x ** 4), 4))
    '''),
    ('Comparing growth', '''
        Two algorithms take 50n log₂ n and n² steps. For small n the second wins; past n ≈ 440 the first is faster forever.
    ''', 'Crossover point', '''
        import math
        n = 2
        while 50 * n * math.log2(n) <= n * n:
            n += 1
        while 50 * n * math.log2(n) > n * n:
            n += 1
        print(n)
    ''')],
    [P('Leading coefficient ratio limit of (3x⁴ − 100x³)/(3x⁴)', 1, 'Lower terms vanish.'),
     P('Degree of 5x³ − 2x⁷ + 1', 7, 'Highest power.'),
     P('As x → −∞, sign of x³ (1 for +, −1 for −)', -1, 'Odd power keeps the sign.')],
    [('Far from the origin, a polynomial behaves like...', ['its leading term', 'its constant term'], 0, ''),
     ('Which grows fastest eventually?', ['1.01ˣ', 'x¹⁰⁰'], 0, '')],
    ('Growth race', [
        ('Steps for three algorithms', 'import math\ncosts = {"n log n": lambda n: 50 * n * math.log2(n), "n^2": lambda n: n * n, "2^(n/10)": lambda n: 2 ** (n / 10)}'),
        ('Cheapest algorithm at several sizes', 'for n in (100, 1000, 10000):\n    print(n, min(costs, key=lambda k: costs[k](n)))')]),
    ('Dominant term', '''
        For p(x) = −2x⁵ + 300x⁴, print the ratio p(x)/(−2x⁵) at x = 10⁶, rounded to 4 decimals.
    ''', 'x = 10 ** 6\nprint(round((-2 * x ** 5 + 300 * x ** 4) / (-2 * x ** 5), 4))', 'Close to 1.'),
    ('End behaviour of a polynomial?', 'Determined by its leading term’s sign and degree.'))

L('Asymptotes and discontinuities', 18, ['m200.asymptotes'], [
    ('Lines a graph approaches', '''
        - **Vertical** asymptote x = a: the function blows up near a
        - **Horizontal** y = L: limit as x → ±∞
        - **Oblique**: when the numerator degree is one more than the denominator's, divide: (x² + 1)/x = x + 1/x → y = x

        Discontinuities: removable (hole), jump, infinite. Real systems with asymptotes usually break before reaching them.
    ''', 'Oblique asymptote', '''
        f = lambda x: (x * x + 1) / x
        print([round(f(x) - x, 6) for x in (10, 100, 1000)])  ## approaches 0
    '''),
    ('Piecewise and step functions', '''
        Tax brackets, shipping rates and thermostats are piecewise. A jump means a small change in input causes a sudden change in output: worth knowing when you're near the edge.
    ''', 'A tiered shipping rate', '''
        def ship(kg):
            if kg <= 1:
                return 5.0
            if kg <= 5:
                return 9.0
            return 9.0 + 1.5 * (kg - 5)
        print([ship(w) for w in (0.5, 1.0, 1.01, 5, 7)])
    ''')],
    [P('Vertical asymptote of 3/(x + 4)', -4, 'Denominator zero.'),
     P('Slope of the oblique asymptote of (x² + 1)/x', 1, 'y = x.'),
     P('Horizontal asymptote of (4x + 1)/(2x − 5)', 2, '4/2.'),
     P('Shipping cost for 7 kg', 12, '9 + 1.5·2.', unit='$')],
    [('An oblique asymptote appears when the numerator degree is...', ['one more than the denominator’s', 'equal'], 0, ''),
     ('A jump discontinuity means...', ['a sudden change in output', 'a hole'], 0, '')],
    ('Asymptote classifier', [
        ('Classify rational functions by degree', 'def classify(top_deg, bottom_deg):\n    if top_deg < bottom_deg:\n        return "horizontal y = 0"\n    if top_deg == bottom_deg:\n        return "horizontal y = ratio of leading coefficients"\n    if top_deg == bottom_deg + 1:\n        return "oblique"\n    return "none (grows faster)"'),
        ('Four cases', 'print([classify(a, b) for a, b in [(1, 2), (2, 2), (3, 2), (5, 2)]])')]),
    ('Tax', '''
        Tax is 10% on the first 10,000 and 20% above that. Print the tax on 25,000.
    ''', 'income = 25000\nprint(0.1 * min(income, 10000) + 0.2 * max(income - 10000, 0))', 'Piecewise.'),
    ('Types of asymptote?', 'Vertical (blow-up), horizontal (limit at infinity), oblique (linear trend).'))

M('m200-m02', {'m200.exp-models': 'exponential and logarithmic models', 'm200.piecewise': 'piecewise models', 'm200.model-choice': 'choosing and fitting models'})

L('Exponential and logarithmic models', 18, ['m200.exp-models'], [
    ('Growth, decay and log scales', '''
        - Exponential: y = ae^{kt} (k > 0 growth, k < 0 decay)
        - Logistic: growth that saturates at a capacity
        - Logarithmic: y = a + b ln x (diminishing returns)

        **Linearise** to fit: if y = ae^{kt} then ln y = ln a + kt is a straight line in t. Plotting ln y vs t reveals exponential data instantly.
    ''', 'Fitting an exponential by linearising', '''
        import math
        t = [0, 1, 2, 3, 4, 5]
        y = [2.0, 2.9, 4.4, 6.5, 9.7, 14.6]
        ly = [math.log(v) for v in y]
        n = len(t)
        mt, ml = sum(t) / n, sum(ly) / n
        k = sum((a - mt) * (b - ml) for a, b in zip(t, ly)) / sum((a - mt) ** 2 for a in t)
        a0 = math.exp(ml - k * mt)
        print(round(a0, 4), round(k, 4))
    '''),
    ('Diminishing returns', '''
        Training-hours vs skill, fertiliser vs yield, extra servers vs throughput: each additional unit helps less. A log model captures it: doubling the input adds a constant amount.
    ''', 'Each doubling adds the same', '''
        import math
        y = lambda x: 20 + 15 * math.log(x)
        print([round(y(x), 3) for x in (1, 2, 4, 8, 16)])
    ''')],
    [P('Growth rate k from ln y = 0.7 + 0.4t', 0.4, 'Slope.'),
     P('a (four decimals) from ln y = 0.7 + 0.4t', 'math.exp(0.7)', 'e^{intercept}.', tol=0.0001),
     P('Gain (three decimals) from doubling x in y = 20 + 15 ln x', '15*math.log(2)', 'b ln 2.', tol=0.0005)],
    [('Exponential data look straight when you plot...', ['ln y against t', 'y against ln t'], 0, ''),
     ('Diminishing returns suggest a...', ['logarithmic model', 'exponential growth model'], 0, '')],
    ('Power-law fit', [
        ('If y = axᵇ then ln y = ln a + b ln x', 'import math\nx = [1, 2, 4, 8, 16]\ny = [3.0, 5.2, 9.1, 15.8, 27.5]\nlx, ly = [math.log(v) for v in x], [math.log(v) for v in y]'),
        ('Fit b and a', 'n = len(x)\nmx, my = sum(lx) / n, sum(ly) / n\nb = sum((p - mx) * (q - my) for p, q in zip(lx, ly)) / sum((p - mx) ** 2 for p in lx)\nprint(round(b, 4), round(math.exp(my - b * mx), 4))')]),
    ('Doubling time', '''
        A model fits y = 2e^{0.39t}. Print the doubling time (ln 2/0.39) rounded to 4 decimals.
    ''', 'import math\nprint(round(math.log(2) / 0.39, 4))', 'ln 2/k.'),
    ('How do you fit an exponential?', 'Take logs: ln y = ln a + kt is linear, then fit a straight line.'))

L('Piecewise models', 15, ['m200.piecewise'], [
    ('Different rules in different ranges', '''
        Many real relationships change regime: a spring that stiffens, a tax system, a motor that saturates, a sensor that clips.

        Write each piece with its interval; check continuity at the joins (does the model jump where reality doesn't?).

        Absolute value |x| is the simplest piecewise function.
    ''', 'A saturating motor torque curve', '''
        def torque(rpm):
            if rpm <= 2000:
                return 180.0  ## constant torque region
            if rpm <= 6000:
                return 180.0 * 2000 / rpm  ## constant power region
            return 0.0  ## limiter
        print([round(torque(r), 2) for r in (500, 2000, 3000, 6000, 6500)])
    '''),
    ('Interpolation as a piecewise model', '''
        A lookup table with linear interpolation between points is a piecewise-linear model: engine maps, calibration curves, game physics. Simple, transparent, and easy to update from measurements.
    ''', 'Table lookup', '''
        table = [(0, 0.0), (20, 1.2), (40, 3.1), (60, 6.0), (80, 9.8)]
        def lookup(x):
            for (x0, y0), (x1, y1) in zip(table, table[1:]):
                if x0 <= x <= x1:
                    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        print([round(lookup(x), 3) for x in (10, 30, 55, 80)])
    ''')],
    [P('Torque at 4000 rpm in the constant-power region', 90, '180·2000/4000.', unit='N·m'),
     P('Table lookup at x = 50 between (40, 3.1) and (60, 6.0)', 4.55, 'Midpoint.'),
     P('|−7| + |3|', 10, '7 + 3.')],
    [('At the joins of a piecewise model, check...', ['continuity', 'nothing'], 0, ''),
     ('Linear interpolation in a table is...', ['a piecewise-linear model', 'a polynomial fit'], 0, '')],
    ('Power curve', [
        ('Power from the torque curve: P = τω', 'import math\ndef torque(rpm):\n    if rpm <= 2000:\n        return 180.0\n    if rpm <= 6000:\n        return 180.0 * 2000 / rpm\n    return 0.0\npower_kw = lambda rpm: torque(rpm) * rpm * 2 * math.pi / 60 / 1000'),
        ('Power at several rpm', 'print([round(power_kw(r), 2) for r in (1000, 2000, 4000, 6000)])')]),
    ('Clipping sensor', '''
        A sensor reads 2·x but clips to the range [0, 10]. Print the readings for x = −1, 3, 7.
    ''', 'print([max(0, min(10, 2 * x)) for x in (-1, 3, 7)])', 'Clamp the output.'),
    ('When use a piecewise model?', 'When the relationship changes regime across ranges of the input.'))

L('Choosing and fitting models', 18, ['m200.model-choice'], [
    ('Which shape fits?', '''
        Look at the data's behaviour:

        - Constant differences → linear
        - Constant second differences → quadratic
        - Constant ratios → exponential
        - Levels off → logistic or rational
        - Straight on log-log axes → power law

        Prefer the simplest model that fits and makes physical sense; check residuals; never extrapolate far without a reason.
    ''', 'Diagnosing by differences and ratios', '''
        ys = [3, 7, 13, 21, 31, 43]
        d1 = [b - a for a, b in zip(ys, ys[1:])]
        d2 = [b - a for a, b in zip(d1, d1[1:])]
        print(d1, d2)  ## constant second differences: quadratic
    '''),
    ('Extrapolation danger', '''
        Two models can match the data equally well and disagree wildly outside it. Fit a linear and a quadratic to the same gently curving data: they agree inside the range and diverge beyond it.
    ''', 'Agree inside, disagree outside', '''
        lin = lambda x: 2.1 * x + 0.9
        quad = lambda x: 0.05 * x * x + 1.6 * x + 1.7
        for x in (2, 5, 8, 30, 100):
            print(x, round(lin(x), 2), round(quad(x), 2))
    ''')],
    [P('Second difference of 3, 7, 13, 21', 2, '4, 6, 8 → 2.'),
     P('Ratio of 5, 15, 45, 135', 3, 'Constant ratio: exponential.'),
     P('Next term of 3, 7, 13, 21, 31, 43', 57, 'Differences grow by 2: +14.')],
    [('Constant ratios suggest...', ['an exponential model', 'a linear model'], 0, ''),
     ('Extrapolating far beyond the data is...', ['risky: models can diverge', 'always safe'], 0, '')],
    ('Model selector', [
        ('Classify a sequence', 'def classify(ys):\n    d1 = [b - a for a, b in zip(ys, ys[1:])]\n    d2 = [b - a for a, b in zip(d1, d1[1:])]\n    r = [b / a for a, b in zip(ys, ys[1:]) if a]\n    if max(d1) - min(d1) < 1e-9:\n        return "linear"\n    if max(d2) - min(d2) < 1e-9:\n        return "quadratic"\n    if max(r) - min(r) < 1e-9:\n        return "exponential"\n    return "other"'),
        ('Test four sequences', 'print([classify(s) for s in ([2, 5, 8, 11], [1, 4, 9, 16, 25], [3, 6, 12, 24], [1, 2, 4, 7, 11, 17])])')]),
    ('Quadratic from three points', '''
        Find a, b, c with y = ax² + bx + c through (0, 1), (1, 3), (2, 9). Print a, b, c.
    ''', 'c = 1\na = (9 - 2 * 3 + 1) / 2\nb = 3 - a - c\nprint(a, b, c)', 'c from x = 0, then two equations.'),
    ('How do you choose a model shape?', 'Look at differences, ratios and log plots; pick the simplest that fits and makes physical sense.'))

M('m200-m03', {'m200.polar': 'polar coordinates', 'm200.polar-curves': 'polar curves', 'm200.parametric': 'parametric motion'})

L('Polar coordinates', 15, ['m200.polar'], [
    ('Distance and direction', '''
        A point is (r, θ): distance from the origin and angle from the positive x-axis.

        x = r cos θ, y = r sin θ; r = √(x² + y²), θ = atan2(y, x).

        Radar, lidar, robot sensors and circular motion are naturally polar.
    ''', 'Lidar points to Cartesian', '''
        import math
        scan = [(2.0, 0), (2.5, 30), (3.1, 60), (1.8, 90)]  ## (metres, degrees)
        print([(round(r * math.cos(math.radians(a)), 3), round(r * math.sin(math.radians(a)), 3)) for r, a in scan])
    '''),
    ('Same point, many names', '''
        (r, θ), (r, θ + 360°) and (−r, θ + 180°) are the same point. Choose a convention (r ≥ 0, θ in [0, 360)) and normalise.
    ''', 'Normalising angles', '''
        import math
        x, y = -3.0, -3.0
        theta = math.degrees(math.atan2(y, x)) % 360
        print(round(math.hypot(x, y), 4), round(theta, 4))
    ''')],
    [P('r (four decimals) for (3, 4)', 5, '√(9 + 16).', tol=0.0001),
     P('x (four decimals) of (r, θ) = (2, 60°)', 1, '2 cos 60°.', tol=0.0001),
     P('θ in [0, 360) for (−3, −3)', 225, 'atan2 then mod 360.', unit='°')],
    [('x in terms of polar coordinates is...', ['r cos θ', 'r sin θ'], 0, ''),
     ('(r, θ) and (r, θ + 360°) are...', ['the same point', 'different points'], 0, '')],
    ('Obstacle finder', [
        ('A lidar scan: distance at each degree', 'import math\nscan = [3.0 if not 40 <= a <= 55 else 1.2 for a in range(0, 180)]'),
        ('Closest obstacle and its Cartesian position', 'a = min(range(180), key=lambda k: scan[k])\nprint(a, scan[a], (round(scan[a] * math.cos(math.radians(a)), 3), round(scan[a] * math.sin(math.radians(a)), 3)))')]),
    ('Convert', '''
        Print the polar form (r, θ in degrees in [0, 360)) of (−2, 5), rounded to 4 decimals.
    ''', 'import math\nprint(round(math.hypot(-2, 5), 4), round(math.degrees(math.atan2(5, -2)) % 360, 4))', 'Use atan2.'),
    ('Polar to Cartesian?', 'x = r cos θ, y = r sin θ.'))

L('Polar curves', 15, ['m200.polar-curves'], [
    ('Shapes defined by r(θ)', '''
        - r = a: circle
        - r = a(1 + cos θ): cardioid (microphone pickup pattern)
        - r = cos(kθ): rose with k petals (2k if k even)
        - r = aθ: Archimedean spiral (spring coils, record grooves)

        Sampling θ and converting to (x, y) draws any of them.
    ''', 'Sampling a cardioid', '''
        import math
        pts = [(round((1 + math.cos(t)) * math.cos(t), 3), round((1 + math.cos(t)) * math.sin(t), 3)) for t in [k * math.pi / 4 for k in range(8)]]
        print(pts)
    '''),
    ('Directional patterns', '''
        A cardioid microphone is most sensitive in front (θ = 0, r = 2) and deaf behind (θ = 180°, r = 0): that's why it rejects audience noise.
    ''', 'Sensitivity at several angles', '''
        import math
        print([(d, round(1 + math.cos(math.radians(d)), 3)) for d in (0, 45, 90, 135, 180)])
    ''')],
    [P('Petals of r = cos 3θ', 3, 'k odd: k petals.'),
     P('Petals of r = cos 2θ', 4, 'k even: 2k petals.'),
     P('r of the cardioid 1 + cos θ at θ = 90°', 1, '1 + 0.', tol=1e-9),
     P('r of the cardioid at θ = 180°', 0, '1 − 1.', tol=1e-9)],
    [('A cardioid microphone is deaf...', ['directly behind', 'in front'], 0, ''),
     ('r = aθ draws...', ['a spiral', 'a circle'], 0, '')],
    ('Text plot of a rose', [
        ('Mark grid cells hit by r = cos 2θ', 'import math\nW = 21\ngrid = [[" "] * W for _ in range(W)]\nfor k in range(2000):\n    t = k * 2 * math.pi / 2000\n    r = math.cos(2 * t)\n    x, y = r * math.cos(t), r * math.sin(t)\n    grid[int((1 - y) * 10)][int((x + 1) * 10)] = "*"'),
        ('Print the picture', 'print("\\n".join("".join(row) for row in grid))')]),
    ('Spiral length per turn', '''
        For r = 0.5θ (cm), print the radius after 3 full turns (θ = 6π), rounded to 4 decimals.
    ''', 'import math\nprint(round(0.5 * 6 * math.pi, 4))', 'r = aθ.'),
    ('How do you draw a polar curve?', 'Sample θ, compute r(θ), convert to x = r cos θ, y = r sin θ.'))

L('Parametric motion', 18, ['m200.parametric'], [
    ('Position as a function of time', '''
        x = f(t), y = g(t). Velocity (x′, y′), speed √(x′² + y′²).

        Circular motion: (R cos ωt, R sin ωt). Projectile: (v cos θ t, v sin θ t − ½gt²). A point on a rolling wheel traces a **cycloid**: (R(t − sin t), R(1 − cos t)); its speed is 0 at the bottom.
    ''', 'Cycloid: the rolling-wheel point', '''
        import math
        R = 1.0
        for t in (0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi):
            x, y = R * (t - math.sin(t)), R * (1 - math.cos(t))
            vx, vy = R * (1 - math.cos(t)), R * math.sin(t)
            print(round(t, 3), round(x, 3), round(y, 3), round(math.hypot(vx, vy), 3))
    '''),
    ('Eliminating the parameter', '''
        Sometimes you can remove t to get y as a function of x. Projectile: t = x/(v cos θ), so y = x tan θ − gx²/(2v²cos²θ): a parabola. But the parametric form keeps the timing information.
    ''', 'Same path, two forms', '''
        import math
        v, th, g = 20.0, math.radians(35), 9.81
        x_of_t = lambda t: v * math.cos(th) * t
        y_of_t = lambda t: v * math.sin(th) * t - 0.5 * g * t * t
        y_of_x = lambda x: x * math.tan(th) - g * x * x / (2 * v * v * math.cos(th) ** 2)
        t = 1.3
        print(round(y_of_t(t), 6), round(y_of_x(x_of_t(t)), 6))
    ''')],
    [P('Speed of (3 cos 2t, 3 sin 2t)', 6, 'Rω.'),
     P('Cycloid height at t = π (R = 1)', 2, 'Top of the wheel.'),
     P('Speed of the wheel point at the bottom (t = 0)', 0, 'It is momentarily still.')],
    [('The point of a rolling wheel touching the ground has speed...', ['zero', 'twice the wheel speed'], 0, ''),
     ('Eliminating the parameter loses...', ['timing information', 'the shape'], 0, '')],
    ('Interception', [
        ('Two drones moving in straight lines', 'import math\na = lambda t: (2 + 3 * t, 1 + 1 * t)\nb = lambda t: (10 - 1 * t, 0 + 2 * t)'),
        ('Closest approach time and distance', 'best = min((math.dist(a(k / 1000), b(k / 1000)), k / 1000) for k in range(5000))\nprint(round(best[1], 3), round(best[0], 4))')]),
    ('Circular position', '''
        A point moves as (4 cos(0.5t), 4 sin(0.5t)). Print its position at t = π, rounded to 4 decimals.
    ''', 'import math\nt = math.pi\nprint(round(4 * math.cos(0.5 * t), 4), round(4 * math.sin(0.5 * t), 4))', 'Angle 0.5π.'),
    ('Parametric equations?', 'x and y both given as functions of a parameter such as time, keeping speed and timing information.'))

M('m200-m04', {'m200.sigma': 'sequences and sigma notation', 'm200.convergence': 'convergence of sequences and series', 'm200.binomial': 'the binomial theorem'})

L('Sigma notation', 15, ['m200.sigma'], [
    ('Writing sums compactly', '''
        Σ_{k=1}^{n} aₖ = a₁ + a₂ + … + aₙ. It's a loop: start, stop, term.

        Rules: Σ(c·aₖ) = cΣaₖ; Σ(aₖ + bₖ) = Σaₖ + Σbₖ.

        Standard sums: Σk = n(n + 1)/2, Σk² = n(n + 1)(2n + 1)/6, Σk³ = (n(n + 1)/2)².
    ''', 'Sigma is a loop', '''
        n = 20
        print(sum(k for k in range(1, n + 1)), n * (n + 1) // 2)
        print(sum(k * k for k in range(1, n + 1)), n * (n + 1) * (2 * n + 1) // 6)
        print(sum(k ** 3 for k in range(1, n + 1)), (n * (n + 1) // 2) ** 2)
    '''),
    ('Index shifts', '''
        Σ_{k=1}^{n} aₖ = Σ_{j=0}^{n−1} a_{j+1}. Off-by-one errors in loops are index-shift errors in sigma notation.
    ''', 'Shifted sums agree', '''
        a = lambda k: 2 * k + 1
        n = 10
        print(sum(a(k) for k in range(1, n + 1)), sum(a(j + 1) for j in range(0, n)))
    ''')],
    [P('Σ_{k=1}^{100} k', 5050, 'n(n + 1)/2.'),
     P('Σ_{k=1}^{10} k²', 385, '10·11·21/6.'),
     P('Σ_{k=1}^{5} 3', 15, 'Five threes.'),
     P('Σ_{k=1}^{4} k³', 100, '(4·5/2)².')],
    [('Σ_{k=1}^{n} (c·aₖ) =', ['cΣaₖ', 'Σaₖ + c'], 0, ''),
     ('Sigma notation corresponds in code to...', ['a loop accumulating a total', 'an if statement'], 0, '')],
    ('Sum formulas', [
        ('Verify the three formulas for many n', 'ok = all(sum(range(1, n + 1)) == n * (n + 1) // 2 and sum(k * k for k in range(1, n + 1)) == n * (n + 1) * (2 * n + 1) // 6 and sum(k ** 3 for k in range(1, n + 1)) == (n * (n + 1) // 2) ** 2 for n in range(1, 200))'),
        ('Print the result', 'print(ok)')]),
    ('Stacked pipes', '''
        Pipes stacked in rows of 20, 19, …, 1. Print the total number of pipes using the formula.
    ''', 'print(20 * 21 // 2)', 'Σk for k = 1..20.'),
    ('Σk from 1 to n?', 'n(n + 1)/2.'))

L('Convergence', 18, ['m200.convergence'], [
    ('Do infinite processes settle?', '''
        A sequence converges if its terms approach a limit. A series converges if its partial sums do.

        - Geometric series Σarᵏ converges iff |r| < 1, to a/(1 − r)
        - Harmonic Σ1/k diverges (slowly!)
        - Σ1/k² converges (to π²/6)

        Terms going to zero is necessary, not sufficient.
    ''', 'Partial sums', '''
        import math
        for N in (10, 1000, 100000):
            print(N, round(sum(1 / k for k in range(1, N + 1)), 4), round(sum(1 / k ** 2 for k in range(1, N + 1)), 6))
        print(round(math.pi ** 2 / 6, 6))
    '''),
    ("Zeno's paradox", '''
        Walk half the distance, then half the rest… infinitely many steps, but ½ + ¼ + ⅛ + … = 1: you arrive. Infinite sums can be finite.
    ''', 'Halves add to one', '''
        from fractions import Fraction as F
        s = F(0)
        for k in range(1, 21):
            s += F(1, 2 ** k)
        print(s, float(1 - s))
    ''')],
    [P('Σ_{k=0}^∞ (1/2)ᵏ', 2, '1/(1 − ½).'),
     P('Σ_{k=1}^∞ (1/3)ᵏ', 0.5, '(1/3)/(1 − 1/3).'),
     P('Does Σ1/k converge? (1 yes, 0 no)', 0, 'Harmonic series diverges.'),
     P('Σ1/k² (four decimals)', 'math.pi**2/6', 'Basel.', tol=0.0001)],
    [('Terms tending to zero guarantee convergence?', ['No', 'Yes'], 0, 'The harmonic series is the counterexample.'),
     ('A geometric series converges when...', ['|r| < 1', 'r > 0'], 0, '')],
    ('Bouncing ball', [
        ('Each bounce reaches 70% of the previous height, starting at 10 m', 'h, total, bounces = 10.0, 10.0, 0\nwhile h > 1e-9:\n    h *= 0.7\n    total += 2 * h\n    bounces += 1'),
        ('Total distance vs the geometric-series formula', 'print(round(total, 6), round(10 + 2 * 10 * 0.7 / (1 - 0.7), 6))')]),
    ('Repeating decimal', '''
        0.454545… = 45/100 + 45/10000 + … Print its value as a Fraction.
    ''', 'from fractions import Fraction as F\nprint(F(45, 100) / (1 - F(1, 100)))', 'a/(1 − r).'),
    ('When does a geometric series converge?', 'When |r| < 1; its sum is a/(1 − r).'))

L('The binomial theorem', 15, ['m200.binomial'], [
    ('Expanding powers', '''
        (a + b)ⁿ = Σ_{k=0}^{n} C(n, k) a^{n−k} bᵏ. The coefficients are Pascal's triangle.

        (x + 2)⁴ = x⁴ + 8x³ + 24x² + 32x + 16.

        For small x: (1 + x)ⁿ ≈ 1 + nx + n(n − 1)x²/2: the approximation used for compound interest, relativity corrections and error estimates.
    ''', "Pascal's triangle", '''
        from math import comb
        for n in range(6):
            print([comb(n, k) for k in range(n + 1)])
    '''),
    ('Counting connection', '''
        C(n, k) counts the ways to choose which k of the n factors contribute b. Same numbers as in probability (MATH260): the binomial distribution.
    ''', 'Coefficients of (x + 2)⁴', '''
        from math import comb
        print([comb(4, k) * 2 ** k for k in range(5)])  ## coefficients of x⁴, x³, …, x⁰
    ''')],
    [P('Coefficient of x² in (x + 2)⁴', 24, 'C(4, 2)·2².'),
     P('C(6, 3)', 20, '6!/(3!3!).'),
     P('Sum of row 7 of Pascal’s triangle', 128, '2⁷.'),
     P('(1.01)⁵ by 1 + nx + n(n−1)x²/2 (four decimals)', '1+0.05+10*0.0001', 'Two-term correction.', tol=0.0001)],
    [('Pascal’s triangle row n gives...', ['the coefficients of (a + b)ⁿ', 'powers of 2 only'], 0, ''),
     ('The sum of row n is...', ['2ⁿ', 'n²'], 0, '')],
    ('Expansion printer', [
        ('Coefficients of (ax + b)ⁿ', 'from math import comb\ndef expand(a, b, n):\n    return [comb(n, k) * a ** (n - k) * b ** k for k in range(n + 1)]'),
        ('Expand (2x − 1)⁵', 'print(expand(2, -1, 5))')]),
    ('Specific term', '''
        Print the coefficient of x³ in (3x + 2)⁵.
    ''', 'from math import comb\nprint(comb(5, 2) * 3 ** 3 * 2 ** 2)', 'k = 2 for x³.'),
    ('Binomial theorem?', '(a + b)ⁿ = Σ C(n, k) a^{n−k} bᵏ.'))

M('m200-m05', {'m200.avg-rate': 'average and instantaneous rates of change', 'm200.limits-intro': 'limits by experiment', 'm200.area-intro': 'area under a curve by rectangles'})

L('Rates of change', 18, ['m200.avg-rate'], [
    ('Slope of a secant', '''
        Average rate of change over [a, b]: (f(b) − f(a))/(b − a): average speed, average growth.

        Shrinking the interval gives the **instantaneous** rate: the slope of the tangent. This is the doorway to calculus (MATH210).
    ''', 'Average speed over shrinking intervals', '''
        s = lambda t: 4.9 * t * t  ## distance fallen
        for h in (1, 0.1, 0.01, 0.001):
            print(h, round((s(2 + h) - s(2)) / h, 4))  ## approaching 19.6
    '''),
    ('Rates from data', '''
        With measurements only, estimate rates with differences between neighbouring readings. Central differences (using points on both sides) are more accurate than one-sided ones.
    ''', 'Rates from a temperature log', '''
        times = [0, 5, 10, 15, 20]  ## minutes
        temps = [90.0, 78.1, 68.6, 61.0, 54.9]
        print([round((temps[i + 1] - temps[i - 1]) / (times[i + 1] - times[i - 1]), 3) for i in range(1, 4)])
    ''')],
    [P('Average rate of x² on [1, 3]', 4, '(9 − 1)/2.'),
     P('Average speed (m/s) falling 0–2 s with s = 4.9t²', 9.8, '19.6/2.', unit='m/s'),
     P('Instantaneous speed at t = 2 (estimate as h → 0)', 19.6, 'Approaches 9.8·2.', unit='m/s')],
    [('Instantaneous rate is the limit of...', ['average rates over shrinking intervals', 'the function value'], 0, ''),
     ('Central differences are...', ['more accurate than one-sided', 'less accurate'], 0, '')],
    ('Rate table', [
        ('A population model', 'import math\nP = lambda t: 1000 * math.exp(0.03 * t)'),
        ('Average growth per year over shrinking intervals from t = 10', 'for h in (10, 1, 0.1, 0.001):\n    print(h, round((P(10 + h) - P(10)) / h, 4))')]),
    ('Fuel rate', '''
        A tank reads 52.0 L at 14:00 and 47.5 L at 14:30. Print the average consumption rate in L/h.
    ''', 'print((52.0 - 47.5) / 0.5)', 'Change / time.'),
    ('Average vs instantaneous rate?', 'Average is the secant slope over an interval; instantaneous is its limit as the interval shrinks.'))

L('Limits by experiment', 15, ['m200.limits-intro'], [
    ('What a function approaches', '''
        lim_{x→a} f(x) is the value f(x) approaches as x gets close to a, even if f(a) itself is undefined.

        Experiment: evaluate at a ± 0.1, ± 0.01, ± 0.001… and watch. (sin x)/x → 1 as x → 0, although 0/0 is undefined.

        Experiments suggest; algebra proves (MATH210). Floating-point can also fool you when x is extremely small.
    ''', 'Two famous limits', '''
        import math
        for h in (0.1, 0.01, 0.001):
            print(h, round(math.sin(h) / h, 8), round((1 + h) ** (1 / h), 6))
        print(round(math.e, 6))
    '''),
    ('When experiments mislead', '''
        (1 − cos x)/x² → ½, but at x = 10⁻⁸ floating point gives 0 (cancellation, MATH310). If numbers suddenly jump to nonsense as x shrinks, suspect rounding, not the maths.
    ''', 'Rounding breaks the pattern', '''
        import math
        for h in (1e-2, 1e-4, 1e-6, 1e-8):
            print(h, (1 - math.cos(h)) / h ** 2)
    ''')],
    [P('lim_{x→0} sin x/x', 1, 'Famous limit.'),
     P('lim_{x→2} (x² − 4)/(x − 2)', 4, 'Factor: x + 2.'),
     P('lim_{x→0} (1 − cos x)/x²', 0.5, 'Not 0, despite rounding.')],
    [('A limit can exist even when...', ['f(a) is undefined', 'f is never defined near a'], 0, ''),
     ('Sudden nonsense at tiny x usually means...', ['floating-point rounding', 'the limit does not exist'], 0, '')],
    ('Limit estimator', [
        ('Evaluate from both sides at shrinking steps', 'def probe(f, a):\n    return [(round(f(a - 10 ** -k), 6), round(f(a + 10 ** -k), 6)) for k in range(1, 6)]'),
        ('lim_{x→1} (x³ − 1)/(x − 1)', 'print(probe(lambda x: (x ** 3 - 1) / (x - 1), 1))')]),
    ('Estimate e', '''
        Print (1 + 1/n)ⁿ for n = 10, 1000, 100000, each rounded to 6 decimals, as a list.
    ''', 'print([round((1 + 1 / n) ** n, 6) for n in (10, 1000, 100000)])', 'Approaches e = 2.718282.'),
    ('How do you estimate a limit numerically?', 'Evaluate closer and closer from both sides and watch the values settle (beware rounding).'))

L('Area by rectangles', 15, ['m200.area-intro'], [
    ('Adding up thin strips', '''
        To find the area under a curve, slice it into thin rectangles and add their areas. More, thinner rectangles → closer to the true area. That limit is the integral (MATH210).

        The same idea turns rates into totals: speed × time slices give distance; power × time slices give energy.
    ''', 'Area under x² on [0, 1]', '''
        for n in (4, 40, 400, 4000):
            dx = 1 / n
            print(n, round(sum(((i + 0.5) * dx) ** 2 for i in range(n)) * dx, 6))  ## approaches 1/3
    '''),
    ('Distance from a speed log', '''
        A car's speed every 10 seconds: multiply each speed by 10 s and add (or average neighbours: the trapezoid rule) to get distance travelled.
    ''', 'Distance from samples', '''
        speeds = [0, 8, 15, 21, 25, 27, 27]  ## m/s every 10 s
        print(sum((a + b) / 2 * 10 for a, b in zip(speeds, speeds[1:])))
    ''')],
    [P('Exact area under x² on [0, 1] (four decimals)', '1/3', 'The limit of the sums.', tol=0.0001),
     P('Area of 4 rectangles of width 0.5 and heights 1, 2, 3, 4', 5, '0.5 × 10.'),
     P('Distance (m) at a constant 12 m/s for 30 s', 360, 'Rectangle area.', unit='m')],
    [('More, thinner rectangles make the estimate...', ['closer to the true area', 'worse'], 0, ''),
     ('Speed × time slices add up to...', ['distance', 'acceleration'], 0, '')],
    ('Energy from power', [
        ('Power drawn by a device every minute (W)', 'power = [120, 180, 450, 460, 300, 150, 120]'),
        ('Energy in watt-hours by the trapezoid rule', 'print(round(sum((a + b) / 2 * 60 for a, b in zip(power, power[1:])) / 3600, 3))')]),
    ('Left sum', '''
        Print the left-rectangle sum of f(x) = 2x + 1 on [0, 2] with 4 rectangles.
    ''', 'dx = 0.5\nprint(sum((2 * (i * dx) + 1) * dx for i in range(4)))', 'Heights at 0, 0.5, 1, 1.5.'),
    ('How does area connect to totals?', 'Summing thin rectangles of rate × width turns a rate into an accumulated total.'))
