# MATH220 Calculus II.

M('m220-m01', {'m220.subst': 'integration by substitution', 'm220.parts': 'integration by parts', 'm220.partial-frac': 'partial fractions'})

L('Substitution', 20, ['m220.subst'], [
    ('The chain rule backwards', '''
        If the integrand looks like f(g(x))·g′(x), set u = g(x), du = g′(x) dx:

        ∫ 2x(x² + 1)³ dx: u = x² + 1, du = 2x dx → ∫ u³ du = u⁴/4 = **(x² + 1)⁴/4 + C**.

        For definite integrals, change the limits too: x = 0 → u = 1, x = 1 → u = 2.

        Spot it by looking for a function whose derivative also appears (up to a constant).
    ''', 'Checking by differentiating', '''
        F = lambda x: (x * x + 1) ** 4 / 4
        f = lambda x: 2 * x * (x * x + 1) ** 3
        h = 1e-6
        print(round((F(1.3 + h) - F(1.3 - h)) / (2 * h), 5), round(f(1.3), 5))
    '''),
    ('Constants and changed limits', '''
        ∫₀¹ x e^{x²} dx: u = x², du = 2x dx, so x dx = du/2. Limits 0 → 0, 1 → 1.

        = ½∫₀¹ eᵘ du = ½(e − 1) ≈ 0.859.
    ''', 'Exact vs numeric', '''
        import math
        n = 10_000
        dx = 1 / n
        num = sum((i + 0.5) * dx * math.exp(((i + 0.5) * dx) ** 2) for i in range(n)) * dx
        print(round(num, 6), round((math.e - 1) / 2, 6))
    ''')],
    [P('∫₀¹ 2x(x² + 1)³ dx', '(2**4-1)/4', '[(x² + 1)⁴/4]₀¹.'),
     P('∫₀¹ x e^{x²} dx (four decimals)', '(math.e-1)/2', '½(e − 1).', tol=0.0001),
     P('∫₀^{π/2} sin x cos x dx', 0.5, 'u = sin x: ∫₀¹ u du.'),
     P('∫₀² 3/(3x + 1) dx (four decimals)', 'math.log(7)', 'u = 3x + 1: ln 7.', tol=0.0001)],
    [('Substitution reverses which rule?', ['The chain rule', 'The product rule'], 0, ''),
     ('In a definite integral after substitution, the limits...', ['change to u-values', 'stay the same'], 0, '')],
    ('Substitution checker', [
        ('Simpson integrator', 'def simpson(f, a, b, n=2000):\n    dx = (b - a) / n\n    return (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * dx) for i in range(1, n))) * dx / 3'),
        ('Compare with the exact substitution answers', 'import math\nprint(round(simpson(lambda x: 2 * x * (x * x + 1) ** 3, 0, 1), 8), 15 / 4)\nprint(round(simpson(lambda x: math.sin(x) * math.cos(x), 0, math.pi / 2), 8), 0.5)')]),
    ('Substitution result', '''
        ∫₀¹ 6x²(x³ + 1)⁴ dx = [ (2/5)(x³ + 1)⁵ ]₀¹. Print the value as a float.
    ''', 'print(2 / 5 * (2 ** 5 - 1))', 'u = x³ + 1, du = 3x² dx.'),
    ('When to substitute?', 'When an inner function g(x) appears together with its derivative g′(x).'))

L('Integration by parts', 20, ['m220.parts'], [
    ('The product rule backwards', '''
        ∫ u dv = uv − ∫ v du.

        ∫ x eˣ dx: u = x (gets simpler), dv = eˣ dx → v = eˣ.

        = x eˣ − ∫ eˣ dx = **eˣ(x − 1) + C**.

        Choose u as the factor that simplifies when differentiated. A common order: **L**ogs, **I**nverse trig, **A**lgebraic, **T**rig, **E**xponential (LIATE).
    ''', 'Check by differentiating', '''
        import math
        F = lambda x: math.exp(x) * (x - 1)
        h = 1e-6
        print(round((F(2 + h) - F(2 - h)) / (2 * h), 5), round(2 * math.exp(2), 5))
    '''),
    ('Logs and repeated parts', '''
        ∫ ln x dx: u = ln x, dv = dx → x ln x − ∫ x · (1/x) dx = **x ln x − x + C**.

        ∫ x² eˣ dx needs parts twice. Tabular method: differentiate x² down to 0, integrate eˣ alongside, alternate signs: eˣ(x² − 2x + 2).
    ''', 'Two antiderivatives checked', '''
        import math
        h = 1e-6
        F = lambda x: x * math.log(x) - x
        G = lambda x: math.exp(x) * (x * x - 2 * x + 2)
        print(round((F(3 + h) - F(3 - h)) / (2 * h), 5), round(math.log(3), 5))
        print(round((G(1 + h) - G(1 - h)) / (2 * h), 5), round(math.e, 5))
    ''')],
    [P('∫₀¹ x eˣ dx', 1, '[eˣ(x − 1)]₀¹ = 0 − (−1).'),
     P('∫₁^e ln x dx', 1, '[x ln x − x]₁^e = 0 − (−1).'),
     P('∫₀^π x sin x dx (four decimals)', 'math.pi', '[−x cos x + sin x]₀^π.', tol=0.0001)],
    [('∫ u dv =', ['uv − ∫ v du', 'uv + ∫ v du'], 0, ''),
     ('In ∫ x eˣ dx, choose u =', ['x', 'eˣ'], 0, 'x simplifies when differentiated.')],
    ('Parts vs numeric', [
        ('Midpoint integrator', 'def mid(f, a, b, n=20000):\n    dx = (b - a) / n\n    return sum(f(a + (i + 0.5) * dx) for i in range(n)) * dx'),
        ('Compare three parts results', 'import math\nprint(round(mid(lambda x: x * math.exp(x), 0, 1), 6), 1)\nprint(round(mid(math.log, 1, math.e), 6), 1)\nprint(round(mid(lambda x: x * math.sin(x), 0, math.pi), 6), round(math.pi, 6))')]),
    ('Tabular result', '''
        ∫₀¹ x² eˣ dx = [eˣ(x² − 2x + 2)]₀¹. Print it rounded to 6 decimals.
    ''', 'import math\nprint(round(math.e * 1 - 2, 6))', 'e(1 − 2 + 2) − 1·2.'),
    ('How to pick u in integration by parts?', 'Pick the factor that gets simpler when differentiated (LIATE order).'))

L('Partial fractions', 18, ['m220.partial-frac'], [
    ('Splitting rational functions', '''
        A rational integrand with a factorable denominator splits into simple pieces:

        1/((x − 1)(x + 2)) = A/(x − 1) + B/(x + 2).

        Cover-up: A = 1/(1 + 2) = 1/3 (cover (x − 1), put x = 1); B = 1/(−2 − 1) = −1/3.

        Each piece integrates to a log: ∫ = (1/3) ln|x − 1| − (1/3) ln|x + 2| + C.
    ''', 'Checking the decomposition', '''
        f = lambda x: 1 / ((x - 1) * (x + 2))
        g = lambda x: (1 / 3) / (x - 1) - (1 / 3) / (x + 2)
        print([round(f(x) - g(x), 12) for x in (0, 3, 5.5)])
    '''),
    ('Where they appear', '''
        Partial fractions are how inverse Laplace transforms are done (MATH300), how logistic growth is integrated, and how control engineers read off a system's modes from its transfer function.

        Requirement: degree of top < degree of bottom (otherwise divide first).
    ''', 'Logistic integral', '''
        import math
        F = lambda x: math.log(x / (1 - x))  ## antiderivative of 1/(x(1 − x)) = 1/x + 1/(1 − x)
        h = 1e-6
        print(round((F(0.3 + h) - F(0.3 - h)) / (2 * h), 5), round(1 / (0.3 * 0.7), 5))
    ''')],
    [P('A in 1/((x − 1)(x + 2)) = A/(x − 1) + B/(x + 2)', '1/3', 'Cover-up at x = 1.'),
     P('B in the same decomposition', '-1/3', 'Cover-up at x = −2.'),
     P('∫₂³ 1/((x − 1)(x + 2)) dx (four decimals)', '(math.log(2)-math.log(5)+math.log(4))/3', '(1/3)[ln|x − 1| − ln|x + 2|]₂³.', tol=0.0001)],
    [('Before partial fractions, the top degree must be...', ['less than the bottom degree', 'equal to it'], 0, ''),
     ('Each linear factor integrates to...', ['a logarithm', 'a power'], 0, '')],
    ('Cover-up solver', [
        ('Coefficients for 1/∏(x − rᵢ) with distinct roots', 'def coverup(roots):\n    out = []\n    for i, r in enumerate(roots):\n        p = 1.0\n        for j, s in enumerate(roots):\n            if j != i:\n                p *= r - s\n        out.append(1 / p)\n    return out'),
        ('1/((x − 1)(x + 2)(x − 3))', 'print([round(c, 6) for c in coverup([1, -2, 3])])')]),
    ('Decomposition check', '''
        Verify (2x + 3)/((x + 1)(x + 2)) = 1/(x + 1) + 1/(x + 2) at x = 4. Print both sides rounded to 10 decimals.
    ''', 'x = 4\nprint(round((2 * x + 3) / ((x + 1) * (x + 2)), 10), round(1 / (x + 1) + 1 / (x + 2), 10))', 'Both sides equal 11/30.'),
    ('Cover-up method?', 'For a factor (x − r), cover it and evaluate the rest at x = r.'))

M('m220-m02', {'m220.trig-int': 'trigonometric integrals', 'm220.improper': 'improper integrals', 'm220.numerical': 'numerical integration'})

L('Trigonometric integrals', 18, ['m220.trig-int'], [
    ('Identities do the work', '''
        - sin²x = (1 − cos 2x)/2, cos²x = (1 + cos 2x)/2 → ∫₀^π sin²x dx = π/2
        - Odd power of sin: save one sin, convert the rest with sin² = 1 − cos², substitute u = cos x
        - ∫ sin(mx)sin(nx) over a full period is 0 for m ≠ n (**orthogonality**: the foundation of Fourier series)
    ''', 'Average of sin² over a period is ½', '''
        import math
        n = 100_000
        dx = 2 * math.pi / n
        print(round(sum(math.sin((i + 0.5) * dx) ** 2 for i in range(n)) * dx / (2 * math.pi), 8))
    '''),
    ('Why ½ matters', '''
        The average of sin² over a cycle is ½. That's why AC power uses **RMS** values: V_rms = V_peak/√2. A 170 V peak mains supply is 120 V RMS.
    ''', 'Orthogonality numerically', '''
        import math
        n = 20_000
        dx = 2 * math.pi / n
        inner = lambda m, k: sum(math.sin(m * (i + 0.5) * dx) * math.sin(k * (i + 0.5) * dx) for i in range(n)) * dx
        print(round(inner(2, 3), 8), round(inner(3, 3), 6), round(math.pi, 6))
    ''')],
    [P('∫₀^π sin²x dx (four decimals)', 'math.pi/2', 'Use (1 − cos 2x)/2.', tol=0.0001),
     P('V_rms for a 170 V peak sine (one decimal)', '170/math.sqrt(2)', 'Peak/√2.', tol=0.05, unit='V'),
     P('∫₀^{2π} sin 2x sin 5x dx', 0, 'Orthogonality.'),
     P('∫₀^{π/2} sin³x dx (four decimals)', '2/3', 'u = cos x: ∫₀¹ (1 − u²) du.', tol=0.0001)],
    [('Average of sin² over a period?', ['½', '0'], 0, ''),
     ('∫ sin(mx) sin(nx) over a period, m ≠ n, is...', ['0', 'π'], 0, 'Orthogonality.')],
    ('RMS meter', [
        ('RMS of samples', 'import math\nrms = lambda xs: math.sqrt(sum(x * x for x in xs) / len(xs))'),
        ('RMS of one cycle of 170 sin(t)', 'n = 10000\nprint(round(rms([170 * math.sin(2 * math.pi * k / n) for k in range(n)]), 3))')]),
    ('cos² integral', '''
        Print ∫₀^{2π} cos²x dx using the identity, rounded to 6 decimals (it equals π).
    ''', 'import math\nprint(round(math.pi, 6))', '(1 + cos 2x)/2 integrates to π over a period.'),
    ('Why is V_rms = V_peak/√2?', 'The average of sin² over a cycle is ½, and RMS is the square root of the mean square.'))

L('Improper integrals', 18, ['m220.improper'], [
    ('Infinite ranges', '''
        ∫₁^∞ f dx = lim_{b→∞} ∫₁ᵇ f dx. If the limit is finite, the integral **converges**.

        ∫₁^∞ 1/x² dx = lim (1 − 1/b) = **1**. But ∫₁^∞ 1/x dx = lim ln b = ∞ (diverges).

        p-test: ∫₁^∞ 1/xᵖ dx converges exactly when **p > 1**.
    ''', 'Watching the partial integrals', '''
        import math
        for b in (10, 100, 1000, 10000):
            print(b, round(1 - 1 / b, 6), round(math.log(b), 3))  ## 1/x² settles, 1/x keeps growing
    '''),
    ('Infinite integrands and physics', '''
        ∫₀¹ 1/√x dx = [2√x]₀¹ = 2 converges, even though the integrand blows up at 0. ∫₀¹ 1/x dx diverges.

        Physics: escape energy ∫_R^∞ GMm/r² dr = GMm/R is finite, which is why escape velocity exists.
    ''', 'Escape velocity from Earth', '''
        import math
        G, M, R = 6.674e-11, 5.972e24, 6.371e6
        print(round(math.sqrt(2 * G * M / R)))  ## m/s, from ½mv² = GMm/R
    ''')],
    [P('∫₁^∞ 1/x² dx', 1, 'lim (1 − 1/b).'),
     P('∫₁^∞ 1/x³ dx', 0.5, '[−1/(2x²)]₁^∞.'),
     P('∫₀^∞ e^{−2x} dx', 0.5, '1/2.'),
     P('∫₀¹ 1/√x dx', 2, '[2√x]₀¹.')],
    [('∫₁^∞ 1/xᵖ dx converges when...', ['p > 1', 'p ≥ 1'], 0, 'p = 1 gives ln, which diverges.'),
     ('∫₀¹ 1/√x dx...', ['converges to 2', 'diverges'], 0, '')],
    ('Convergence probe', [
        ('Partial integral of 1/xᵖ from 1 to b', 'import math\n\ndef partial(p, b):\n    return math.log(b) if p == 1 else (b ** (1 - p) - 1) / (1 - p)'),
        ('Compare p = 0.5, 1, 1.5, 2 as b grows', 'for p in (0.5, 1, 1.5, 2):\n    print(p, [round(partial(p, 10 ** k), 3) for k in (2, 4, 6)])')]),
    ('Exponential tail', '''
        Print ∫₀^∞ 5e^{−0.25t} dt exactly (it is 5/0.25).
    ''', 'print(5 / 0.25)', 'Antiderivative −20e^{−0.25t}.'),
    ('p-test?', '∫₁^∞ x^{−p} dx converges iff p > 1.'))

L('Numerical integration', 18, ['m220.numerical'], [
    ('When there is no antiderivative', '''
        e^{−x²} has no elementary antiderivative, yet ∫₀¹ e^{−x²} dx is a definite number (≈ 0.746824). Compute it numerically:

        - **Trapezoid**: error ∝ h²
        - **Simpson**: error ∝ h⁴ (fit parabolas through triples of points)

        Halving h cuts the trapezoid error by 4 and the Simpson error by 16.
    ''', 'Error vs step size', '''
        import math
        f = lambda x: math.exp(-x * x)
        exact = 0.7468241328124271
        def trap(n):
            h = 1 / n
            return h * (f(0) / 2 + sum(f(i * h) for i in range(1, n)) + f(1) / 2)
        def simp(n):
            h = 1 / n
            return h / 3 * (f(0) + f(1) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n)))
        for n in (4, 8, 16):
            print(n, f"{abs(trap(n) - exact):.2e}", f"{abs(simp(n) - exact):.2e}")
    '''),
    ('Integrating data', '''
        With measured samples there is no formula at all: integrate the data with the trapezoid rule (or Simpson for evenly spaced samples).

        Error estimate in practice: compute with n and 2n; the difference tells you roughly how far off you are.
    ''', 'Fuel used from a flow log', '''
        flow = [0.0, 1.2, 2.5, 3.1, 3.0, 2.2, 0.8]  ## litres per minute, every 5 minutes
        h = 5
        print(sum((a + b) / 2 * h for a, b in zip(flow, flow[1:])))
    ''')],
    [P('Trapezoid with n = 1 for x² on [0, 2]', 4, '2·(0 + 4)/2.'),
     P('Simpson with n = 2 for x² on [0, 2]', '8/3', 'Exact for cubics and below.'),
     P('Factor by which Simpson error drops when h halves', 16, 'Error ∝ h⁴.')],
    [('Simpson error scales as...', ['h⁴', 'h²'], 0, ''),
     ('Practical error estimate?', ['Compare results with n and 2n', 'Use a bigger n once'], 0, '')],
    ('Adaptive integrator', [
        ('Simpson on one panel', 'def s(f, a, b):\n    m = (a + b) / 2\n    return (b - a) / 6 * (f(a) + 4 * f(m) + f(b))'),
        ('Adaptive refinement where needed', 'def adapt(f, a, b, tol=1e-10):\n    m = (a + b) / 2\n    whole, left, right = s(f, a, b), s(f, a, m), s(f, m, b)\n    if abs(left + right - whole) < 15 * tol:\n        return left + right\n    return adapt(f, a, m, tol / 2) + adapt(f, m, b, tol / 2)\n\nimport math\nprint(round(adapt(lambda x: math.exp(-x * x), 0, 1), 10))')]),
    ('Gaussian integral', '''
        Print Simpson's rule with n = 100 for ∫₀¹ e^{−x²} dx, rounded to 8 decimals.
    ''', 'import math\nf = lambda x: math.exp(-x * x)\nn, h = 100, 0.01\nprint(round(h / 3 * (f(0) + f(1) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))), 8))', 'Even n, weights 1-4-2-4-...-1.'),
    ('Trapezoid vs Simpson error?', 'Trapezoid error ∝ h², Simpson ∝ h⁴.'))

M('m220-m03', {'m220.area': 'area between curves', 'm220.volume': 'volumes of revolution', 'm220.arc-work': 'arc length and work'})

L('Area between curves', 18, ['m220.area'], [
    ('Top minus bottom', '''
        Area between f (top) and g (bottom) on [a, b] = ∫ₐᵇ (f − g) dx.

        Find a and b where the curves cross. Between y = x and y = x²: crossing at 0 and 1, top is x, so area = ∫₀¹ (x − x²) dx = **1/6**.

        If the curves swap order, split the interval at each crossing (or integrate |f − g|).
    ''', 'Area numerically', '''
        n = 100_000
        dx = 1 / n
        print(round(sum(((i + 0.5) * dx - ((i + 0.5) * dx) ** 2) for i in range(n)) * dx, 8), round(1 / 6, 8))
    '''),
    ('Economic and engineering areas', '''
        Area between supply and demand curves gives consumer and producer surplus; between a power curve and a baseline gives excess energy; between two velocity graphs gives the gap between two vehicles.
    ''', 'Gap between two cars', '''
        va = lambda t: 2 * t  ## m/s
        vb = lambda t: 10.0
        n, T = 10_000, 5
        dt = T / n
        print(round(sum((vb((i + 0.5) * dt) - va((i + 0.5) * dt)) for i in range(n)) * dt, 6))  ## lead of b after 5 s
    ''')],
    [P('Area between y = x and y = x²', '1/6', '∫₀¹ (x − x²).'),
     P('Area between y = 4 − x² and y = 0', '32/3', '∫₋₂² (4 − x²).'),
     P('Area between y = √x and y = x²', '1/3', '∫₀¹ (√x − x²) = 2/3 − 1/3.')],
    [('Area between curves integrates...', ['top − bottom', 'bottom − top'], 0, ''),
     ('When curves cross inside the interval...', ['split at the crossing', 'ignore it'], 0, '')],
    ('Area tool', [
        ('Integrate |f − g| with the midpoint rule', 'def area_between(f, g, a, b, n=100000):\n    dx = (b - a) / n\n    return sum(abs(f(a + (i + 0.5) * dx) - g(a + (i + 0.5) * dx)) for i in range(n)) * dx'),
        ('sin vs cos on [0, π]', 'import math\nprint(round(area_between(math.sin, math.cos, 0, math.pi), 6), round(2 * math.sqrt(2), 6))')]),
    ('Parabola cap', '''
        Print the exact area between y = 9 − x² and the x-axis.
    ''', 'print(2 * (9 * 3 - 27 / 3))', '∫₋₃³ (9 − x²) dx = 36.'),
    ('Area between curves?', '∫ (top − bottom) dx between crossing points.'))

L('Volumes of revolution', 20, ['m220.volume'], [
    ('Slicing into discs', '''
        Spin y = f(x) around the x-axis: each slice is a disc of radius f(x), volume π f(x)² dx.

        V = π ∫ₐᵇ f(x)² dx.

        Cone from y = (r/h)x on [0, h]: V = π(r/h)² h³/3 = **πr²h/3**. Sphere from y = √(R² − x²): **4πR³/3**.

        Washers (hollow): π∫(R² − r²) dx. Shells (around the y-axis): 2π∫ x f(x) dx.
    ''', 'The cone formula from slices', '''
        import math
        r, h, n = 2.0, 6.0, 100_000
        dx = h / n
        V = sum(math.pi * (r / h * (i + 0.5) * dx) ** 2 for i in range(n)) * dx
        print(round(V, 4), round(math.pi * r * r * h / 3, 4))
    '''),
    ('General slicing', '''
        Any solid: V = ∫ A(x) dx where A(x) is the cross-section area. This is how tank volumes and fuel-level gauges are calibrated: volume as a function of fill height.
    ''', 'Fill volume of a horizontal cylinder tank', '''
        import math
        R, L = 1.0, 4.0  ## radius and length (m)
        def volume(depth):
            seg = R * R * math.acos((R - depth) / R) - (R - depth) * math.sqrt(2 * R * depth - depth * depth)
            return seg * L
        print([round(volume(d), 3) for d in (0.5, 1.0, 1.5, 2.0)])
    ''')],
    [P('Cone volume r = 2, h = 6 (two decimals)', 'math.pi*4*6/3', 'πr²h/3.', tol=0.01),
     P('Sphere volume R = 3 (two decimals)', '4*math.pi*27/3', '4πR³/3.', tol=0.01),
     P('Volume of y = √x on [0, 4] spun about the x-axis (two decimals)', 'math.pi*8', 'π∫₀⁴ x dx = 8π.', tol=0.01)],
    [('Disc method volume?', ['π∫ f² dx', '∫ f dx'], 0, ''),
     ('Volume of any solid from cross-sections?', ['∫ A(x) dx', 'A(x)·length'], 0, '')],
    ('Volume integrator', [
        ('Disc method', 'import math\n\ndef discs(f, a, b, n=100000):\n    dx = (b - a) / n\n    return math.pi * sum(f(a + (i + 0.5) * dx) ** 2 for i in range(n)) * dx'),
        ('Sphere of radius 3', 'print(round(discs(lambda x: math.sqrt(max(9 - x * x, 0)), -3, 3), 4), round(36 * math.pi, 4))')]),
    ('Paraboloid dish', '''
        Spin y = √x on [0, 9] about the x-axis. Print the volume rounded to 4 decimals (π∫₀⁹ x dx).
    ''', 'import math\nprint(round(math.pi * 81 / 2, 4))', 'π·81/2.'),
    ('Disc vs washer?', 'Disc: π∫f²; washer subtracts the hole: π∫(R² − r²).'))

L('Arc length and work', 18, ['m220.arc-work'], [
    ('Length of a curve', '''
        A small piece has length √(dx² + dy²) = √(1 + f′(x)²) dx. So

        L = ∫ₐᵇ √(1 + f′(x)²) dx.

        Usually computed numerically: arc length integrals rarely have neat antiderivatives. Cable length, road length on a hill, toolpath length for a CNC machine.
    ''', 'Length of y = x² on [0, 1]', '''
        import math
        n = 100_000
        dx = 1 / n
        L = sum(math.sqrt(1 + (2 * (i + 0.5) * dx) ** 2) for i in range(n)) * dx
        print(round(L, 6))  ## exact ≈ 1.478943
    '''),
    ('Work by a varying force', '''
        W = ∫ F(x) dx. Springs: F = kx → W = ½kx². Pumping water out of a tank: each slice lifted its own distance: W = ∫ ρ g A(y) (distance) dy.
    ''', 'Pumping out a tank', '''
        rho, g = 1000, 9.81
        A, H = 2.0, 3.0  ## 2 m² base, 3 m deep, pump to the top
        n = 100_000
        dy = H / n
        W = sum(rho * g * A * (H - (i + 0.5) * dy) * dy for i in range(n))
        print(round(W), round(rho * g * A * H * H / 2))
    ''')],
    [P('Arc length of y = x² on [0, 1] (four decimals)', '1.478943', 'Numerical.', tol=0.0001),
     P('Length of y = 2x on [0, 3] (four decimals)', 'math.sqrt(5)*3', '√(1 + 4)·3.', tol=0.0001),
     P('Work stretching a 400 N/m spring by 0.2 m', 8, '½·400·0.04.', unit='J'),
     P('Work pumping out the 2 m² × 3 m tank (kJ, one decimal)', '1000*9.81*2*9/2/1000', 'ρgAH²/2.', tol=0.05, unit='kJ')],
    [('Arc length integrand?', ['√(1 + f′²)', 'f′²'], 0, ''),
     ('Work by force F(x)?', ['∫ F dx', 'F·x always'], 0, 'Only for constant force is it F·x.')],
    ('Arc length tool', [
        ('Polyline approximation', 'import math\n\ndef arc(f, a, b, n=100000):\n    xs = [a + (b - a) * i / n for i in range(n + 1)]\n    return sum(math.hypot(x2 - x1, f(x2) - f(x1)) for x1, x2 in zip(xs, xs[1:]))'),
        ('Quarter circle of radius 1 (should be π/2)', 'print(round(arc(lambda x: math.sqrt(max(1 - x * x, 0)), 0, 1), 5), round(math.pi / 2, 5))')]),
    ('Sine wave length', '''
        Print the arc length of y = sin x on [0, π] with the polyline method (n = 100000) rounded to 5 decimals.
    ''', 'import math\nn = 100000\nxs = [math.pi * i / n for i in range(n + 1)]\nprint(round(sum(math.hypot(b - a, math.sin(b) - math.sin(a)) for a, b in zip(xs, xs[1:])), 5))', 'Sum the segment lengths.'),
    ('Work done by a spring stretched x?', '½kx².'))

M('m220-m04', {'m220.sequences': 'sequences and their limits', 'm220.series-tests': 'series convergence tests', 'm220.alt-series': 'alternating series and absolute convergence'})

L('Sequences', 15, ['m220.sequences'], [
    ('Infinite lists', '''
        A sequence aₙ converges if aₙ → L as n → ∞.

        - 1/n → 0
        - (1 + 1/n)ⁿ → e
        - rⁿ → 0 if |r| < 1, diverges if |r| > 1
        - n!/nⁿ → 0

        Iterative algorithms produce sequences: Newton's iterates, gradient descent losses. "Does it converge, and how fast?" is the central question.
    ''', 'Watching sequences', '''
        import math
        for n in (1, 10, 100, 1000):
            print(n, round(1 / n, 4), round((1 + 1 / n) ** n, 4), round(math.factorial(min(n, 170)) / min(n, 170) ** min(n, 170), 6))
    '''),
    ('Recursive sequences', '''
        xₙ₊₁ = g(xₙ). If it converges to L and g is continuous, then L = g(L): a **fixed point**.

        xₙ₊₁ = cos xₙ converges to about 0.739085 from any start.
    ''', 'A fixed-point iteration', '''
        import math
        x = 1.0
        for _ in range(60):
            x = math.cos(x)
        print(round(x, 6), round(math.cos(x) - x, 10))
    ''')],
    [P('lim (3n + 1)/(n + 2)', 3, 'Leading coefficients.'),
     P('lim (0.9)ⁿ', 0, '|r| < 1.'),
     P('Fixed point of xₙ₊₁ = xₙ/2 + 3', 6, 'L = L/2 + 3.', eq='x == x/2+3'),
     P('lim (1 + 2/n)ⁿ (four decimals)', 'math.exp(2)', 'e².', tol=0.0001)],
    [('A recursive sequence converging to L must satisfy...', ['L = g(L)', 'L = 0'], 0, ''),
     ('rⁿ → 0 when...', ['|r| < 1', 'r > 0'], 0, '')],
    ('Fixed-point solver', [
        ('Iterate until the change is tiny', 'def fixed(g, x, tol=1e-12):\n    for i in range(1000):\n        nx = g(x)\n        if abs(nx - x) < tol:\n            return nx, i\n        x = nx\n    return x, 1000'),
        ('Solve x = cos x and x = e^{−x}', 'import math\nprint(fixed(math.cos, 1.0))\nprint(fixed(lambda x: math.exp(-x), 1.0))')]),
    ('Babylonian square root', '''
        xₙ₊₁ = (xₙ + 7/xₙ)/2 converges to √7. Iterate 6 times from 2 and print x rounded to 12 decimals.
    ''', 'x = 2.0\nfor _ in range(6):\n    x = (x + 7 / x) / 2\nprint(round(x, 12))', 'Fixed point L = (L + 7/L)/2.'),
    ('Fixed point?', 'A value L with g(L) = L; the limit of a convergent iteration xₙ₊₁ = g(xₙ).'))

L('Series convergence tests', 20, ['m220.series-tests'], [
    ('Does the sum settle?', '''
        Σaₙ converges if its partial sums Sₙ converge.

        - **Divergence test**: if aₙ ↛ 0, the series diverges. (aₙ → 0 is necessary, **not** sufficient.)
        - **p-series**: Σ1/nᵖ converges iff p > 1. The harmonic series Σ1/n diverges.
        - **Geometric**: Σrⁿ converges iff |r| < 1
        - **Comparison**: smaller than a convergent series → converges
        - **Ratio test**: |aₙ₊₁/aₙ| → ρ; ρ < 1 converges, ρ > 1 diverges, ρ = 1 inconclusive
    ''', 'Harmonic vs p = 2', '''
        import math
        for N in (10, 1000, 100000):
            print(N, round(sum(1 / n for n in range(1, N + 1)), 4), round(sum(1 / n ** 2 for n in range(1, N + 1)), 6))
        print(round(math.pi ** 2 / 6, 6))  ## the p = 2 limit
    '''),
    ('The ratio test for factorials', '''
        Σ 2ⁿ/n!: ratio = 2/(n + 1) → 0 < 1, so it converges (to e² − 1 starting at n = 1).

        Ratio tests decide power series (next module): anything with factorials or powers.
    ''', 'Ratios shrinking', '''
        import math
        terms = [2 ** n / math.factorial(n) for n in range(1, 12)]
        print([round(b / a, 3) for a, b in zip(terms, terms[1:])])
        print(round(sum(2 ** n / math.factorial(n) for n in range(1, 40)), 8), round(math.e ** 2 - 1, 8))
    ''')],
    [P('Σ1/n² (four decimals)', 'math.pi**2/6', 'Basel problem.', tol=0.0001),
     P('Σ_{n≥0} (1/3)ⁿ', 1.5, '1/(1 − 1/3).'),
     P('Ratio-test limit ρ for Σ 3ⁿ/n!', 0, '3/(n + 1) → 0.'),
     P('Smallest integer p making Σ1/nᵖ converge', 2, 'p > 1.')],
    [('aₙ → 0 guarantees convergence?', ['No (harmonic series)', 'Yes'], 0, ''),
     ('Ratio test with ρ = 1 is...', ['inconclusive', 'convergent'], 0, '')],
    ('Series explorer', [
        ('Partial sums at checkpoints', 'def partials(term, checkpoints):\n    s, out, n = 0.0, [], 1\n    for N in checkpoints:\n        while n <= N:\n            s += term(n)\n            n += 1\n        out.append(round(s, 6))\n    return out'),
        ('Compare 1/n, 1/n^1.1, 1/n²', 'for p in (1, 1.1, 2):\n    print(p, partials(lambda n: 1 / n ** p, [10, 1000, 100000]))')]),
    ('Geometric tail', '''
        Print Σ_{n=1}^∞ 5·(0.2)ⁿ exactly (a/(1 − r) with a = 1).
    ''', 'print(5 * 0.2 / (1 - 0.2))', 'First term 1, ratio 0.2.'),
    ('Ratio test?', 'ρ = lim |aₙ₊₁/aₙ|: converges if ρ < 1, diverges if ρ > 1.'))

L('Alternating series', 15, ['m220.alt-series'], [
    ('Signs that alternate', '''
        Σ(−1)ⁿ⁺¹bₙ converges if bₙ decreases to 0 (**alternating series test**).

        1 − 1/2 + 1/3 − 1/4 + … = ln 2.

        Error bound: stopping after N terms, the error is at most the next term b_{N+1}. A free accuracy guarantee.
    ''', 'Alternating harmonic', '''
        import math
        s = 0.0
        for n in range(1, 1001):
            s += (-1) ** (n + 1) / n
        print(round(s, 6), round(math.log(2), 6), abs(s - math.log(2)) <= 1 / 1001)
    '''),
    ('Absolute vs conditional', '''
        **Absolutely convergent**: Σ|aₙ| converges. Rearranging terms doesn't change the sum.

        **Conditionally convergent**: converges, but Σ|aₙ| diverges (like the alternating harmonic). Rearranging can change the sum to anything: order matters, which matters for floating-point summation too.
    ''', 'Order changes floating-point sums', '''
        xs = [1e16, 1.0, -1e16, 1.0]
        print(sum(xs), sum(sorted(xs, key=abs)))  ## naive order loses the 1.0
    ''')],
    [P('Error bound after 99 terms of the alternating harmonic series', 0.01, 'Next term 1/100.'),
     P('1 − 1/2 + 1/3 − … (four decimals)', 'math.log(2)', 'ln 2.', tol=0.0001),
     P('Terms of 1 − 1/3 + 1/5 − … needed for error < 0.001 (first n with 1/(2n + 1) < 0.001)', 500, '2n + 1 > 1000.')],
    [('Alternating series error after N terms is at most...', ['the next term', 'the first term'], 0, ''),
     ('Conditionally convergent series can be rearranged to...', ['change the sum', 'nothing different'], 0, 'Riemann rearrangement theorem.')],
    ('Leibniz π', [
        ('π/4 = 1 − 1/3 + 1/5 − …', 'def leibniz(N):\n    return 4 * sum((-1) ** k / (2 * k + 1) for k in range(N))'),
        ('Error vs the bound 4/(2N + 1)', 'import math\nfor N in (10, 100, 1000):\n    print(N, round(abs(leibniz(N) - math.pi), 6), round(4 / (2 * N + 1), 6))')]),
    ('Error bound', '''
        Print how many terms of Σ(−1)ⁿ⁺¹/n² are needed so that the next term is below 1e−6 (smallest N with 1/(N + 1)² < 1e−6).
    ''', 'N = 1\nwhile 1 / (N + 1) ** 2 >= 1e-6:\n    N += 1\nprint(N)', '(N + 1)² > 10⁶.'),
    ('Alternating series test?', 'If bₙ decreases to 0, Σ(−1)ⁿbₙ converges, with error at most the next term.'))

M('m220-m05', {'m220.power-series': 'power series', 'm220.taylor': 'Taylor and Maclaurin series', 'm220.param-polar-calc': 'parametric and polar calculus'})

L('Power series', 18, ['m220.power-series'], [
    ('Polynomials of infinite degree', '''
        Σcₙ(x − a)ⁿ converges for |x − a| < R (the **radius of convergence**), found by the ratio test.

        1/(1 − x) = 1 + x + x² + … for |x| < 1 (R = 1).

        Inside the radius you can differentiate and integrate term by term: integrating 1/(1 + x) = 1 − x + x² − … gives ln(1 + x) = x − x²/2 + x³/3 − …
    ''', 'Inside and outside the radius', '''
        approx = lambda x, N: sum(x ** n for n in range(N))
        for x in (0.5, 0.9, 1.1):
            print(x, round(approx(x, 50), 4), round(1 / (1 - x), 4))  ## good inside, wrong outside
    '''),
    ('Finding R', '''
        Σ xⁿ/n!: ratio |x|/(n + 1) → 0 for every x, so R = ∞.

        Σ n xⁿ: ratio → |x|, so R = 1.

        Σ xⁿ/2ⁿ: ratio → |x|/2, so R = 2.
    ''', 'Term ratios', '''
        x = 3.0
        t = lambda n: x ** n / 2 ** n
        print([round(t(n + 1) / t(n), 3) for n in range(1, 5)])  ## 1.5 > 1, so x = 3 is outside R = 2
    ''')],
    [P('Radius of Σ xⁿ/2ⁿ', 2, '|x|/2 < 1.'),
     P('Radius of Σ n xⁿ', 1, 'Ratio → |x|.'),
     P('Σ_{n≥0} (0.5)ⁿ', 2, '1/(1 − 0.5).'),
     P('Coefficient of x³ in ln(1 + x)', '1/3', 'x − x²/2 + x³/3.')],
    [('Inside the radius, a power series can be...', ['differentiated term by term', 'not integrated'], 0, ''),
     ('Radius of Σ xⁿ/n!?', ['∞', '1'], 0, '')],
    ('Series from integration', [
        ('ln(1 + x) partial sums', 'def ln1p(x, N):\n    return sum((-1) ** (n + 1) * x ** n / n for n in range(1, N + 1))'),
        ('Compare with math.log1p', 'import math\nfor x in (0.1, 0.5, 0.9):\n    print(x, round(ln1p(x, 200), 8), round(math.log1p(x), 8))')]),
    ('arctan series', '''
        arctan x = x − x³/3 + x⁵/5 − … Print the 50-term value at x = 0.5 rounded to 10 decimals.
    ''', 'x = 0.5\nprint(round(sum((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(50)), 10))', 'Integrate 1/(1 + x²) term by term.'),
    ('Radius of convergence?', 'The R with convergence for |x − a| < R; found with the ratio test.'))

L('Taylor series', 22, ['m220.taylor'], [
    ('Functions as polynomials', '''
        The Taylor series of f around a matches every derivative at a:

        f(x) = Σ f⁽ⁿ⁾(a)/n! · (x − a)ⁿ   (Maclaurin when a = 0)

        - eˣ = 1 + x + x²/2! + x³/3! + …
        - sin x = x − x³/3! + x⁵/5! − …
        - cos x = 1 − x²/2! + x⁴/4! − …

        This is literally how calculators and maths libraries compute these functions (with range reduction first).
    ''', 'Building eˣ from its series', '''
        import math
        def exp_series(x, N):
            term, s = 1.0, 1.0
            for n in range(1, N):
                term *= x / n  ## each term from the previous: x^n/n!
                s += term
            return s
        print(exp_series(1, 20), math.e)
    '''),
    ('How good is the approximation?', '''
        **Taylor remainder**: stopping after the degree-N term, the error is at most M|x − a|^{N+1}/(N + 1)!, where M bounds |f^{(N+1)}| between a and x.

        For sin with N = 5 at x = 0.5: error ≤ 0.5⁷/7! ≈ 1.55 × 10⁻⁶.

        The small-angle approximations (sin θ ≈ θ, cos θ ≈ 1 − θ²/2) are just the first Taylor terms.
    ''', 'Error vs the bound', '''
        import math
        x = 0.5
        approx = x - x ** 3 / 6 + x ** 5 / 120
        print(f"{abs(math.sin(x) - approx):.3e}", f"{x ** 7 / math.factorial(7):.3e}")
    ''', (3, 'Is the actual error within the bound?', ['Yes', 'No'], 0, 'Actual error ≈ 1.5e−6, bound ≈ 1.55e−6.'))],
    [P('Degree-2 Maclaurin value of eˣ at x = 0.1', '1+0.1+0.01/2', '1 + x + x²/2.'),
     P('Coefficient of x⁴ in cos x', '1/24', '1/4!.'),
     P('Remainder bound for sin to degree 5 at x = 0.5 (scientific: value)', '0.5**7/math.factorial(7)', 'x⁷/7!.', tol=1e-9),
     P('Terms of the eˣ series needed so 1/n! < 1e−8 (smallest n)', 12, '12! ≈ 4.8 × 10⁸.')],
    [('A Taylor series matches f at a in...', ['every derivative', 'only the value'], 0, ''),
     ('sin θ ≈ θ comes from...', ['the first Taylor term', 'the unit circle only'], 0, '')],
    ('Your own sin', [
        ('Range reduction then a short series', 'import math\n\ndef my_sin(x):\n    x = math.fmod(x, 2 * math.pi)\n    if x > math.pi:\n        x -= 2 * math.pi\n    if x < -math.pi:\n        x += 2 * math.pi\n    term, s = x, x\n    for n in range(1, 12):\n        term *= -x * x / ((2 * n) * (2 * n + 1))\n        s += term\n    return s'),
        ('Worst error over many inputs', 'print(max(abs(my_sin(k / 7) - math.sin(k / 7)) for k in range(-700, 700)) < 1e-12)')]),
    ('Taylor cos', '''
        Print 1 − x²/2 + x⁴/24 at x = 0.3, and math.cos(0.3), both rounded to 8 decimals.
    ''', 'import math\nx = 0.3\nprint(round(1 - x * x / 2 + x ** 4 / 24, 8), round(math.cos(x), 8))', 'The first three Maclaurin terms.'),
    ('Taylor remainder bound?', 'M|x − a|^{N+1}/(N + 1)!, with M bounding the next derivative.'))

L('Parametric and polar calculus', 18, ['m220.param-polar-calc'], [
    ('Slopes and lengths of parametric curves', '''
        For x(t), y(t):

        - slope dy/dx = (dy/dt)/(dx/dt)
        - speed = √(x′² + y′²)
        - arc length = ∫ √(x′² + y′²) dt

        A circle x = R cos t, y = R sin t has speed R, so one lap has length 2πR.
    ''', 'Circumference by integration', '''
        import math
        R, n = 3.0, 100_000
        dt = 2 * math.pi / n
        L = sum(math.hypot(-R * math.sin((i + 0.5) * dt), R * math.cos((i + 0.5) * dt)) for i in range(n)) * dt
        print(round(L, 6), round(2 * math.pi * R, 6))
    '''),
    ('Polar area', '''
        For r = f(θ), the area swept is A = ½ ∫ r² dθ (thin wedges of area ½r² dθ).

        Cardioid r = 1 + cos θ: A = ½ ∫₀^{2π} (1 + cos θ)² dθ = **3π/2**.

        Polar coordinates fit antenna radiation patterns, microphone pickup patterns and orbital paths.
    ''', 'Cardioid area', '''
        import math
        n = 100_000
        dth = 2 * math.pi / n
        A = 0.5 * sum((1 + math.cos((i + 0.5) * dth)) ** 2 for i in range(n)) * dth
        print(round(A, 6), round(3 * math.pi / 2, 6))
    ''')],
    [P('Slope of x = t², y = t³ at t = 2', 3, '3t²/2t = 3t/2.'),
     P('Speed of x = 3cos t, y = 3sin t', 3, '√(9 sin² + 9 cos²).'),
     P('Area of the cardioid r = 1 + cos θ (four decimals)', '3*math.pi/2', '½∫(1 + cos θ)².', tol=0.0001),
     P('Area inside r = 2 (circle, four decimals)', '4*math.pi', '½∫₀^{2π} 4 dθ.', tol=0.0001)],
    [('Parametric slope dy/dx =', ['(dy/dt)/(dx/dt)', '(dx/dt)/(dy/dt)'], 0, ''),
     ('Polar area element?', ['½r² dθ', 'r dθ'], 0, '')],
    ('Path length from a trajectory', [
        ('Projectile path', 'import math\nv, th, g = 30, math.radians(40), 9.81\nx = lambda t: v * math.cos(th) * t\ny = lambda t: v * math.sin(th) * t - 0.5 * g * t * t\nT = 2 * v * math.sin(th) / g'),
        ('Arc length of the flight path', 'n = 100000\npts = [(x(T * i / n), y(T * i / n)) for i in range(n + 1)]\nprint(round(sum(math.dist(a, b) for a, b in zip(pts, pts[1:])), 3))')]),
    ('Rose area', '''
        Print ½∫₀^{2π} cos²(2θ) dθ for the four-petal rose r = cos 2θ, rounded to 6 decimals (exact π/2).
    ''', 'import math\nn = 100000\nd = 2 * math.pi / n\nprint(round(0.5 * sum(math.cos(2 * (i + 0.5) * d) ** 2 for i in range(n)) * d, 6))', 'Midpoint rule over a full turn.'),
    ('Polar area formula?', 'A = ½∫ r² dθ.'))
