# MATH310 Numerical Methods.

M('m310-m01', {'m310.float': 'floating-point representation', 'm310.cancellation': 'rounding and catastrophic cancellation', 'm310.error-prop': 'error propagation and stability'})

L('Floating-point numbers', 18, ['m310.float'], [
    ('How computers store reals', '''
        A double (IEEE 754) stores sign, a 52-bit fraction and an 11-bit exponent: about **15–16 significant digits**, range ~10^±308.

        Most decimals are not exact in binary: 0.1 is stored as 0.1000000000000000055…, so 0.1 + 0.2 ≠ 0.3 exactly.

        **Machine epsilon** ε ≈ 2.2 × 10⁻¹⁶: the gap between 1 and the next representable number. Compare floats with a tolerance, never with ==.
    ''', 'The classic surprise', '''
        import sys, math
        print(0.1 + 0.2 == 0.3, abs(0.1 + 0.2 - 0.3) < 1e-12)
        print(sys.float_info.epsilon, 1.0 + sys.float_info.epsilon / 2 == 1.0)
        print(math.isclose(0.1 + 0.2, 0.3))
    '''),
    ('Large and small', '''
        Adding a tiny number to a huge one loses it entirely: 1e16 + 1 == 1e16. Summing many numbers, add small ones first or use compensated (Kahan) summation, or math.fsum.

        Integers in Python are exact at any size; floats are not.
    ''', 'Summation order matters', '''
        import math
        xs = [1e16] + [1.0] * 1000 + [-1e16]
        print(sum(xs), sum(sorted(xs, key=abs)), math.fsum(xs))
    ''')],
    [P('Significant decimal digits in a double (about)', 16, '52 + 1 bits ≈ 15.95 digits.'),
     P('Is 0.1 exactly representable in binary? (1 yes, 0 no)', 0, '1/10 has an infinite binary expansion.'),
     P('1e16 + 1 − 1e16 in double precision', 0, 'The 1 is lost.')],
    [('Compare floats with...', ['a tolerance', '=='], 0, ''),
     ('To sum many floats accurately...', ['use compensated summation (fsum)', 'sum in any order'], 0, '')],
    ('Kahan summation', [
        ('Compensated summation keeps the lost low bits', 'def kahan(xs):\n    s, c = 0.0, 0.0\n    for x in xs:\n        y = x - c\n        t = s + y\n        c = (t - s) - y\n        s = t\n    return s'),
        ('Sum 0.1 ten million times three ways', 'import math\nxs = [0.1] * 10_000_000\nprint(sum(xs), kahan(xs), math.fsum(xs))')]),
    ('Epsilon', '''
        Find machine epsilon by halving: start e = 1.0 and halve while 1.0 + e/2 > 1.0. Print e.
    ''', 'e = 1.0\nwhile 1.0 + e / 2 > 1.0:\n    e /= 2\nprint(e)', 'Should print 2.220446049250313e-16.'),
    ('Machine epsilon?', 'The gap between 1 and the next double, about 2.2 × 10⁻¹⁶: the relative precision of floats.'))

L('Catastrophic cancellation', 18, ['m310.cancellation'], [
    ('Subtracting nearly equal numbers', '''
        When two close numbers are subtracted, their leading digits cancel and only the noisy trailing digits remain.

        (1 − cos x)/x² for x = 10⁻⁸ should be 0.5, but computes as 0. Rewrite: 1 − cos x = 2 sin²(x/2), which has no subtraction.

        The quadratic formula has the same problem when b² ≫ 4ac: compute the larger root normally, the smaller as c/(a·x₁).
    ''', 'Rewrite to avoid cancellation', '''
        import math
        x = 1e-8
        naive = (1 - math.cos(x)) / x ** 2
        stable = 2 * math.sin(x / 2) ** 2 / x ** 2
        print(naive, stable)
    '''),
    ('Stable quadratic roots', '''
        x² − 10⁸x + 1 = 0 has roots ≈ 10⁸ and 10⁻⁸. The textbook formula gets the small root badly wrong.
    ''', 'Naive vs stable small root', '''
        import math
        a, b, c = 1.0, -1e8, 1.0
        d = math.sqrt(b * b - 4 * a * c)
        naive = (-b - d) / (2 * a)
        x1 = (-b + d) / (2 * a)  ## no cancellation for b < 0
        stable = c / (a * x1)
        print(naive, stable)
    ''')],
    [P('Exact limit of (1 − cos x)/x² as x → 0', 0.5, 'Taylor: x²/2.'),
     P('Small root of x² − 10⁸x + 1 (scientific: ×10⁻⁸)', 1, 'c/(a·x₁) ≈ 1/10⁸.'),
     P('Relative error of the naive formula result 0 vs true 0.5', 1, '|0 − 0.5|/0.5.')],
    [('Cancellation happens when...', ['subtracting nearly equal numbers', 'multiplying'], 0, ''),
     ('The fix is usually...', ['an algebraically equivalent formula without the subtraction', 'more decimal places in the output'], 0, '')],
    ('log1p and expm1', [
        ('Small-argument functions exist for this reason', 'import math\nx = 1e-12'),
        ('Naive vs library versions', 'print(math.log(1 + x), math.log1p(x))\nprint(math.exp(x) - 1, math.expm1(x))')]),
    ('Stable variance', '''
        For xs = [1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16], compute the variance as the mean of squared deviations from the mean (stable form) and print it.
    ''', 'xs = [1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]\nm = sum(xs) / len(xs)\nprint(sum((x - m) ** 2 for x in xs) / len(xs))', 'Shift by the mean first; the shortcut E[x²] − m² cancels catastrophically.'),
    ('How do you avoid catastrophic cancellation?', 'Rewrite the expression so nearly equal numbers are never subtracted.'))

L('Error propagation and stability', 18, ['m310.error-prop'], [
    ('How errors grow', '''
        Relative errors add under multiplication and division. Under subtraction they can explode (cancellation).

        **Condition number** of a problem: how much output error per unit of input error. For f(x): κ = |x f′(x)/f(x)|. Ill-conditioned problems amplify any error, whatever the algorithm.

        An algorithm is **stable** if it doesn't add much error beyond what the problem's conditioning forces.
    ''', 'Condition numbers of functions', '''
        import math
        kappa = lambda f, fp, x: abs(x * fp(x) / f(x))
        print(round(kappa(math.sqrt, lambda x: 0.5 / math.sqrt(x), 4.0), 3))  ## well conditioned
        print(round(kappa(lambda x: x - 1, lambda x: 1.0, 1.000001), 1))  ## near 1: terrible
    '''),
    ('An unstable recurrence', '''
        Iₙ = ∫₀¹ xⁿeˣ⁻¹ dx satisfies Iₙ = 1 − nIₙ₋₁. Running it forward multiplies the initial rounding error by n!: garbage by n = 20. Running it **backward** (Iₙ₋₁ = (1 − Iₙ)/n) divides the error instead.
    ''', 'Forward vs backward', '''
        import math
        I = 1 - 1 / math.e  ## I_0
        for n in range(1, 21):
            I = 1 - n * I
        J = 0.0  ## a rough guess at I_40, refined going down
        for n in range(40, 20, -1):
            J = (1 - J) / n
        print(I, J)
    ''')],
    [P('Condition number of √x (any x > 0)', 0.5, 'x·(1/(2√x))/√x.'),
     P('Relative error of a product if inputs have 1% and 2% errors (in %)', 3, 'Relative errors add.'),
     P('Error amplification of forward recurrence after 5 steps (5!)', 120, 'Multiplied by n each step.')],
    [('An ill-conditioned problem...', ['amplifies input errors for any algorithm', 'is caused by a bad algorithm'], 0, ''),
     ('A stable algorithm...', ['adds little error beyond the conditioning', 'has no rounding'], 0, '')],
    ('Interval arithmetic', [
        ('Track lower and upper bounds through a calculation', 'def mul(a, b):\n    ps = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]\n    return (min(ps), max(ps))\ndef add(a, b):\n    return (a[0] + b[0], a[1] + b[1])'),
        ('Area ± error of a 4.0 ± 0.02 by 7.0 ± 0.03 plate, plus a 1.5 ± 0.01 strip', 'A = add(mul((3.98, 4.02), (6.97, 7.03)), (1.49, 1.51))\nprint([round(v, 4) for v in A])')]),
    ('Propagated error', '''
        Power P = V²/R with V = 12.0 ± 1% and R = 6.0 ± 2%. Print the worst-case relative error of P in percent (2·1 + 2).
    ''', 'print(2 * 1 + 2)', 'Squaring doubles a relative error.'),
    ('Condition number?', 'How much a problem amplifies relative input errors: κ = |x f′(x)/f(x)|.'))

M('m310-m02', {'m310.bisection': 'bisection', 'm310.newton': "Newton's method and convergence", 'm310.secant': 'secant and hybrid methods'})

L('Bisection', 15, ['m310.bisection'], [
    ('Guaranteed but slow', '''
        If f is continuous and f(a), f(b) have opposite signs, a root lies between (Intermediate Value Theorem). Halve the interval, keep the half with the sign change, repeat.

        After n steps the bracket is (b − a)/2ⁿ wide: about 3.3 steps per decimal digit. Linear convergence, but it never fails.
    ''', 'Bisection with a step count', '''
        import math
        f = lambda x: x ** 3 - 2 * x - 5
        a, b, n = 2.0, 3.0, 0
        while b - a > 1e-10:
            m = (a + b) / 2
            a, b = (a, m) if f(a) * f(m) <= 0 else (m, b)
            n += 1
        print(round((a + b) / 2, 10), n, math.ceil(math.log2(1 / 1e-10)))
    '''),
    ('Robust root finding', '''
        Bisection never diverges and needs no derivative. Its weakness is speed and that it needs a bracket. Production solvers (Brent's method) combine bisection's safety with faster steps.
    ''', 'Finding a bracket', '''
        import math
        f = lambda x: math.cos(x) - x / 3
        xs = [k * 0.5 for k in range(20)]
        print([(a, b) for a, b in zip(xs, xs[1:]) if f(a) * f(b) < 0])
    ''')],
    [P('Steps to shrink a bracket of width 1 below 1e−6', 20, '2²⁰ > 10⁶.'),
     P('Bracket width after 10 halvings of [0, 1] (scientific: value)', '1/2**10', '1/1024.', tol=1e-9),
     P('Root of x² − 9 in [0, 5]', 3, 'Bisection converges to 3.', eq='x*x == 9')],
    [('Bisection needs...', ['a sign change bracket', 'a derivative'], 0, ''),
     ('Bisection convergence is...', ['linear (one bit per step)', 'quadratic'], 0, '')],
    ('Solver with tolerance', [
        ('Bisection returning the root and iterations', 'def bisect(f, a, b, tol=1e-12):\n    n = 0\n    while b - a > tol:\n        m = (a + b) / 2\n        a, b = (a, m) if f(a) * f(m) <= 0 else (m, b)\n        n += 1\n    return (a + b) / 2, n'),
        ('Root of cos x = x/3', 'import math\nr, n = bisect(lambda x: math.cos(x) - x / 3, 1.0, 1.5)\nprint(round(r, 10), n)')]),
    ('Cube root', '''
        Use bisection on x³ − 20 in [2, 3] to tolerance 1e−9. Print the root rounded to 8 decimals.
    ''', 'a, b = 2.0, 3.0\nwhile b - a > 1e-9:\n    m = (a + b) / 2\n    a, b = (a, m) if (a ** 3 - 20) * (m ** 3 - 20) <= 0 else (m, b)\nprint(round((a + b) / 2, 8))', 'Halve and keep the sign change.'),
    ('Why is bisection reliable?', 'With a sign-change bracket and continuity, a root is always trapped and the bracket always halves.'))

L("Newton's method and convergence", 18, ['m310.newton'], [
    ('Quadratic convergence', '''
        x_{n+1} = x_n − f(x_n)/f′(x_n). Near a simple root, the error e_{n+1} ≈ C e_n²: correct digits roughly **double** each step.

        Failure modes: f′ ≈ 0 (huge jumps), cycling, starting far away, multiple roots (convergence becomes linear).

        Newton generalises to systems: x ← x − J⁻¹F(x), with J the Jacobian.
    ''', 'Watching digits double', '''
        import math
        x = 1.0
        for _ in range(5):
            x = x - (x * x - 2) / (2 * x)
            print(f"{abs(x - math.sqrt(2)):.2e}")
    '''),
    ('Newton for systems', '''
        Solve x² + y² = 4 and xy = 1 together: J = [[2x, 2y], [y, x]]. Each step solves a 2×2 linear system.

        Robot inverse kinematics and circuit simulators use exactly this.
    ''', 'Two equations, two unknowns', '''
        x, y = 2.0, 0.5
        for _ in range(8):
            F1, F2 = x * x + y * y - 4, x * y - 1
            a, b, c, d = 2 * x, 2 * y, y, x
            det = a * d - b * c
            dx = (F1 * d - b * F2) / det
            dy = (a * F2 - c * F1) / det
            x, y = x - dx, y - dy
        print(round(x, 10), round(y, 10), round(x * x + y * y, 12), round(x * y, 12))
    ''')],
    [P('Newton step for x² − 2 from x = 1.5 (six decimals)', '1.5-(0.25)/3', 'x − (x² − 2)/(2x).', tol=0.000001),
     P('Error after one more step if e ≈ 2e−3 and C = 0.35 (scientific: ×10⁻⁶, one decimal)', 1.4, '0.35 × (2e−3)².', tol=0.05),
     P('Convergence order of Newton at a simple root', 2, 'Quadratic.')],
    [("Newton struggles when...", ['f′(x) ≈ 0', 'f is smooth'], 0, ''),
     ('Newton for systems uses...', ['the Jacobian', 'only the diagonal'], 0, '')],
    ('Convergence order estimate', [
        ('Errors of Newton for x³ − 2x − 5', 'f = lambda x: x ** 3 - 2 * x - 5\nfp = lambda x: 3 * x * x - 2\nroot = 2.0945514815423265\nx, errs = 3.0, []\nfor _ in range(5):\n    x -= f(x) / fp(x)\n    errs.append(abs(x - root))'),
        ('Order ≈ log(e₃/e₂)/log(e₂/e₁)', 'import math\nprint(round(math.log(errs[2] / errs[1]) / math.log(errs[1] / errs[0]), 2))')]),
    ('Reciprocal without division', '''
        Newton on f(x) = 1/x − 7 gives x ← x(2 − 7x). From x = 0.1, iterate 6 times and print x rounded to 12 decimals.
    ''', 'x = 0.1\nfor _ in range(6):\n    x = x * (2 - 7 * x)\nprint(round(x, 12))', 'Hardware dividers use this idea.'),
    ('Quadratic convergence?', 'The error squares each step: e_{n+1} ≈ C e_n², so correct digits roughly double.'))

L('Secant and hybrid methods', 15, ['m310.secant'], [
    ('Newton without derivatives', '''
        Replace f′ with the slope through the last two points:

        x_{n+1} = x_n − f(x_n)(x_n − x_{n−1})/(f(x_n) − f(x_{n−1})).

        Convergence order ≈ 1.618 (the golden ratio): slower per step than Newton but needs only one new f evaluation per step, so often faster overall.
    ''', 'Secant iteration', '''
        f = lambda x: x ** 3 - 2 * x - 5
        x0, x1 = 2.0, 3.0
        while f(x1) != f(x0):  ## stop once converged (the slope would be 0/0)
            x0, x1 = x1, x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        print(round(x1, 12))
    '''),
    ('Choosing a method', '''
        - Need guaranteed convergence, have a bracket: bisection or Brent
        - Have a cheap derivative and a good start: Newton
        - No derivative, smooth function: secant
        - Production code: hybrid (Brent's method): fast when safe, falls back to bisection when not
    ''', 'Safeguarded Newton', '''
        def safe_newton(f, fp, a, b, tol=1e-12):
            x = (a + b) / 2
            for _ in range(100):
                step = x - f(x) / fp(x) if fp(x) != 0 else None
                if step is None or not (a < step < b):
                    step = (a + b) / 2  ## fall back to bisection
                if f(a) * f(step) <= 0:
                    b = step
                else:
                    a = step
                if abs(step - x) < tol:
                    return step
                x = step
            return x
        print(round(safe_newton(lambda x: x ** 3 - 2 * x - 5, lambda x: 3 * x * x - 2, 2, 3), 12))
    ''')],
    [P('Secant convergence order (three decimals)', '(1+math.sqrt(5))/2', 'Golden ratio.', tol=0.0005),
     P('Secant step from x₀ = 2, x₁ = 3 on x³ − 2x − 5 (five decimals)', '3-16*(1)/(16-(-1))', 'x₁ − f(x₁)(x₁ − x₀)/(f(x₁) − f(x₀)).', tol=0.00001),
     P('Function evaluations per secant step', 1, 'Reuse the previous one.')],
    [('The secant method approximates f′ by...', ['the slope through the last two points', 'zero'], 0, ''),
     ("Brent's method combines...", ['speed with bisection safety', 'Newton with Euler'], 0, '')],
    ('Method race', [
        ('Count evaluations to reach 1e−12 for bisection, Newton, secant', 'f = lambda x: x ** 3 - 2 * x - 5\nfp = lambda x: 3 * x * x - 2\nroot = 2.0945514815423265\nevals = {}\na, b, n = 2.0, 3.0, 0\nwhile abs((a + b) / 2 - root) > 1e-12:\n    m = (a + b) / 2\n    a, b = (a, m) if f(a) * f(m) <= 0 else (m, b)\n    n += 1\nevals["bisection"] = n\nx, n = 3.0, 0\nwhile abs(x - root) > 1e-12:\n    x -= f(x) / fp(x)\n    n += 2\nevals["newton"] = n'),
        ('Secant and the comparison', 'x0, x1, n = 2.0, 3.0, 2\nwhile abs(x1 - root) > 1e-12:\n    x0, x1 = x1, x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))\n    n += 1\nevals["secant"] = n\nprint(evals)')]),
    ('Secant root', '''
        Use the secant method on cos x − x from 0 and 1, iterating until f(x₁) equals f(x₀). Print the root rounded to 10 decimals.
    ''', 'import math\nf = lambda x: math.cos(x) - x\nx0, x1 = 0.0, 1.0\nwhile f(x1) != f(x0):\n    x0, x1 = x1, x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))\nprint(round(x1, 10))', 'Replace f′ with the secant slope; stop when the last two values agree.'),
    ('Secant method?', 'Newton with f′ replaced by the slope through the two latest points; order ≈ 1.618.'))

M('m310-m03', {'m310.interp': 'polynomial and spline interpolation', 'm310.num-diff': 'numerical differentiation', 'm310.quadrature': 'numerical integration (quadrature)'})

L('Interpolation', 18, ['m310.interp'], [
    ('Through the points', '''
        n + 1 points determine a unique polynomial of degree ≤ n. **Lagrange form**: p(x) = Σ yᵢ Lᵢ(x), with Lᵢ = 1 at xᵢ and 0 at the other nodes.

        Warning (**Runge's phenomenon**): high-degree polynomials through equally spaced points oscillate wildly near the ends. Use piecewise methods (linear, cubic splines) or Chebyshev-spaced nodes.
    ''', 'Lagrange interpolation', '''
        def lagrange(xs, ys, x):
            total = 0.0
            for i, (xi, yi) in enumerate(zip(xs, ys)):
                L = 1.0
                for j, xj in enumerate(xs):
                    if j != i:
                        L *= (x - xj) / (xi - xj)
                total += yi * L
            return total
        xs, ys = [0, 1, 2, 3], [1, 2, 0, 5]
        print([lagrange(xs, ys, x) for x in xs], round(lagrange(xs, ys, 1.5), 4))
    '''),
    ("Runge's phenomenon", '''
        Interpolating 1/(1 + 25x²) at 11 equally spaced points on [−1, 1] gives errors near the ends larger than the function itself. Piecewise-linear interpolation of the same points is boring but safe.
    ''', 'High-degree interpolation goes wrong', '''
        def lagrange(xs, ys, x):
            s = 0.0
            for i, xi in enumerate(xs):
                L = 1.0
                for j, xj in enumerate(xs):
                    if j != i:
                        L *= (x - xj) / (xi - xj)
                s += ys[i] * L
            return s
        f = lambda x: 1 / (1 + 25 * x * x)
        xs = [-1 + 2 * k / 10 for k in range(11)]
        ys = [f(x) for x in xs]
        print(round(lagrange(xs, ys, 0.95), 4), round(f(0.95), 4))
    ''')],
    [P('Linear interpolation between (2, 10) and (4, 18) at x = 3', 14, 'Midpoint.'),
     P('Degree of the polynomial through 5 points (at most)', 4, 'n + 1 points → degree n.'),
     P('Linear interpolation of (0, 0), (10, 50) at x = 7', 35, '50·0.7.')],
    [("Runge's phenomenon is...", ['wild oscillation of high-degree interpolants near the ends', 'a rounding error'], 0, ''),
     ('Safer than one high-degree polynomial?', ['Piecewise (spline) interpolation', 'Even higher degree'], 0, '')],
    ('Table lookup', [
        ('Piecewise-linear interpolation in a sorted table', 'import bisect\ndef interp(xs, ys, x):\n    i = max(1, min(bisect.bisect_left(xs, x), len(xs) - 1))\n    x0, x1, y0, y1 = xs[i - 1], xs[i], ys[i - 1], ys[i]\n    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)'),
        ('Steam saturation pressure table (°C → kPa)', 'T = [20, 40, 60, 80, 100]\nP = [2.339, 7.384, 19.946, 47.416, 101.42]\nprint([round(interp(T, P, t), 3) for t in (30, 75, 95)])')]),
    ('Midpoint estimate', '''
        Interpolate linearly between (1.0, 2.718) and (1.2, 3.320) at x = 1.1. Print the result rounded to 4 decimals.
    ''', 'print(round(2.718 + (3.320 - 2.718) * 0.5, 4))', 'Halfway.'),
    ('Why avoid high-degree polynomial interpolation on equal spacing?', "Runge's phenomenon: large oscillations near the ends."))

L('Numerical differentiation', 15, ['m310.num-diff'], [
    ('Differences and their errors', '''
        - Forward: (f(x + h) − f(x))/h, error ~h
        - Central: (f(x + h) − f(x − h))/(2h), error ~h²

        But smaller h is not always better: rounding error grows like ε/h. The best h balances them: ~10⁻⁸ for forward, ~10⁻⁵ for central differences in double precision.

        Differentiating noisy data amplifies noise: smooth or fit first.
    ''', 'The error U-curve', '''
        import math
        x = 1.0
        for k in range(1, 13, 2):
            h = 10.0 ** -k
            cen = (math.sin(x + h) - math.sin(x - h)) / (2 * h)
            print(f"{h:.0e}", f"{abs(cen - math.cos(x)):.1e}")
    '''),
    ('Richardson extrapolation', '''
        Combine two step sizes to cancel the leading error term: D = (4D(h/2) − D(h))/3 turns an h² method into h⁴. The same trick powers Romberg integration.
    ''', 'Extrapolating', '''
        import math
        D = lambda h: (math.exp(1 + h) - math.exp(1 - h)) / (2 * h)
        h = 0.1
        print(f"{abs(D(h) - math.e):.2e}", f"{abs((4 * D(h / 2) - D(h)) / 3 - math.e):.2e}")
    ''')],
    [P('Central-difference error factor when h halves', 4, 'h².'),
     P('Forward difference of x² at 3 with h = 0.1 (two decimals)', 6.1, '(9.61 − 9)/0.1.', tol=0.005),
     P('Central difference of x² at 3 with h = 0.1', 6, 'Exact for quadratics.', tol=1e-9)],
    [('Making h extremely small...', ['eventually increases error (rounding)', 'always helps'], 0, ''),
     ('Differentiating noisy data...', ['amplifies the noise', 'removes the noise'], 0, '')],
    ('Velocity from noisy GPS', [
        ('Noisy position samples of x = 3t', 'import random\nrandom.seed(7)\ndt = 0.1\nxs = [3 * k * dt + random.gauss(0, 0.05) for k in range(101)]'),
        ('Raw differences vs a least-squares slope', 'raw = [(b - a) / dt for a, b in zip(xs, xs[1:])]\nts = [k * dt for k in range(101)]\nn = 101\nslope = (n * sum(t * x for t, x in zip(ts, xs)) - sum(ts) * sum(xs)) / (n * sum(t * t for t in ts) - sum(ts) ** 2)\nprint(round(min(raw), 2), round(max(raw), 2), round(slope, 3))')]),
    ('Best step', '''
        Try h = 10⁻ᵏ for k = 1..12 with the central difference of exp at 0. Print the k with the smallest error.
    ''', 'import math\nerr = {k: abs((math.exp(10.0 ** -k) - math.exp(-10.0 ** -k)) / (2 * 10.0 ** -k) - 1) for k in range(1, 13)}\nprint(min(err, key=err.get))', 'Truncation falls, rounding rises.'),
    ('Why not use the tiniest h possible?', 'Rounding error grows like ε/h, so too small an h makes the derivative worse.'))

L('Quadrature', 20, ['m310.quadrature'], [
    ('Integrating numerically', '''
        - Trapezoid: error ~h²
        - Simpson: error ~h⁴
        - **Gauss-Legendre**: n carefully placed points integrate polynomials of degree 2n − 1 exactly. Two points: ±1/√3 on [−1, 1].
        - Adaptive: refine only where the function is hard

        Romberg: trapezoid + Richardson extrapolation, repeatedly.
    ''', 'Gauss-Legendre two-point', '''
        import math
        def gauss2(f, a, b):
            m, r = (a + b) / 2, (b - a) / 2
            x = 1 / math.sqrt(3)
            return r * (f(m - r * x) + f(m + r * x))
        print(gauss2(lambda x: x ** 3 + x * x, 0, 2), 4 + 8 / 3)  ## exact for cubics
    '''),
    ('Monte Carlo integration', '''
        Average f at random points: error ~1/√N regardless of dimension. Terrible in 1D, but the only practical choice in high dimensions (finance, physics).
    ''', 'Monte Carlo vs exact', '''
        import random, math
        random.seed(0)
        for N in (100, 10_000, 1_000_000):
            est = sum(math.sin(random.random() * math.pi) for _ in range(N)) / N * math.pi
            print(N, round(abs(est - 2), 4))
    ''')],
    [P('Two-point Gauss on [−1, 1] of x²', '2/3', '2·(1/3).', tol=1e-9),
     P('Highest polynomial degree n-point Gauss integrates exactly (n = 3)', 5, '2n − 1.'),
     P('Monte Carlo error factor when N grows 100×', 0.1, '1/√100.')],
    [('Monte Carlo integration error scales as...', ['1/√N', '1/N²'], 0, ''),
     ('Gauss quadrature gains accuracy by...', ['choosing the point locations', 'using more digits'], 0, '')],
    ('Romberg', [
        ('Trapezoid with 2^k panels', 'import math\ndef trap(f, a, b, n):\n    h = (b - a) / n\n    return h * (f(a) / 2 + sum(f(a + i * h) for i in range(1, n)) + f(b) / 2)'),
        ('Romberg table for ∫₀^π sin x dx', 'R = [[trap(math.sin, 0, math.pi, 2 ** k)] for k in range(5)]\nfor k in range(1, 5):\n    for j in range(1, k + 1):\n        R[k].append(R[k][j - 1] + (R[k][j - 1] - R[k - 1][j - 1]) / (4 ** j - 1))\nprint(R[4][4])')]),
    ('Gauss on [0, 1]', '''
        Use two-point Gauss-Legendre on ∫₀¹ eˣ dx. Print the result rounded to 8 decimals (exact e − 1 = 1.71828183).
    ''', 'import math\nm, r, x = 0.5, 0.5, 1 / math.sqrt(3)\nprint(round(r * (math.exp(m - r * x) + math.exp(m + r * x)), 8))', 'Map ±1/√3 onto [0, 1].'),
    ('Gauss-Legendre quadrature?', 'n points at special locations integrate polynomials up to degree 2n − 1 exactly.'))

M('m310-m04', {'m310.ode-euler': 'Euler methods for ODEs', 'm310.rk4': 'Runge-Kutta methods', 'm310.adaptive': 'adaptive step size'})

L('Euler methods', 15, ['m310.ode-euler'], [
    ('Forward, backward, symplectic', '''
        - **Forward Euler**: y_{n+1} = y_n + h f(y_n). Explicit, first order, can be unstable.
        - **Backward Euler**: y_{n+1} = y_n + h f(y_{n+1}). Implicit (solve each step), very stable: good for stiff problems.
        - **Symplectic Euler** (for mechanics): update velocity then position: keeps energy bounded over long runs.
    ''', 'Stiff decay: forward vs backward', '''
        k, h = 100.0, 0.05
        yf = yb = 1.0
        for _ in range(10):
            yf = yf + h * (-k * yf)
            yb = yb / (1 + h * k)  ## backward Euler solved exactly for linear decay
        print(round(yf, 3), f"{yb:.3e}")
    '''),
    ('Global error', '''
        Local error per step ~h²; after T/h steps the global error ~h. To check order empirically, halve h and see the error ratio: 2 for first order, 4 for second, 16 for fourth.
    ''', 'Empirical order', '''
        import math
        def euler(h):
            y = 1.0
            for _ in range(int(round(1 / h))):
                y += h * y
            return y
        e1, e2 = abs(euler(0.01) - math.e), abs(euler(0.005) - math.e)
        print(round(e1 / e2, 3))
    ''')],
    [P('Backward Euler step for y′ = −100y, h = 0.05, from y = 1 (four decimals)', '1/6', 'y/(1 + hk).', tol=0.0001),
     P('Forward Euler growth factor |1 − hk| for h = 0.05, k = 100', 4, '|1 − 5|.'),
     P('Error ratio when h halves for a first-order method', 2, 'Error ∝ h.')],
    [('For stiff problems use...', ['implicit methods like backward Euler', 'forward Euler with large h'], 0, ''),
     ('Symplectic Euler is good for...', ['long mechanics simulations', 'stiff chemistry'], 0, '')],
    ('Orbit energy test', [
        ('Simulate a circular orbit (GM = 1, r = 1) with plain and symplectic Euler', 'def orbit(symp, h=0.01, steps=6283):\n    x, y, vx, vy = 1.0, 0.0, 0.0, 1.0\n    for _ in range(steps):\n        r3 = (x * x + y * y) ** 1.5\n        ax, ay = -x / r3, -y / r3\n        if symp:\n            vx += h * ax\n            vy += h * ay\n            x += h * vx\n            y += h * vy\n        else:\n            x, y, vx, vy = x + h * vx, y + h * vy, vx + h * ax, vy + h * ay\n    return 0.5 * (vx * vx + vy * vy) - 1 / (x * x + y * y) ** 0.5'),
        ('Energy after 10 orbits (exact −0.5)', 'print(round(orbit(False), 4), round(orbit(True), 4))')]),
    ('Backward Euler', '''
        Apply backward Euler to y′ = −2y with h = 0.5 for 4 steps from y = 1. Print y.
    ''', 'y = 1.0\nfor _ in range(4):\n    y = y / (1 + 0.5 * 2)\nprint(y)', 'y_{n+1} = y_n/(1 + hk).'),
    ('Forward vs backward Euler?', 'Forward is explicit and can be unstable; backward is implicit and stable for stiff problems.'))

L('Runge-Kutta methods', 20, ['m310.rk4'], [
    ('Classical RK4', '''
        Sample the slope four times per step and average:

        k₁ = f(t, y), k₂ = f(t + h/2, y + hk₁/2), k₃ = f(t + h/2, y + hk₂/2), k₄ = f(t + h, y + hk₃)
        y ← y + h(k₁ + 2k₂ + 2k₃ + k₄)/6

        Fourth order: halving h cuts error 16×. The default workhorse for smooth, non-stiff problems.
    ''', 'RK4 on y′ = y', '''
        import math
        def rk4(f, y, t, h, n):
            for _ in range(n):
                k1 = f(t, y)
                k2 = f(t + h / 2, y + h * k1 / 2)
                k3 = f(t + h / 2, y + h * k2 / 2)
                k4 = f(t + h, y + h * k3)
                y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
                t += h
            return y
        for n in (5, 10, 20):
            print(n, f"{abs(rk4(lambda t, y: y, 1.0, 0.0, 1 / n, n) - math.e):.2e}")
    '''),
    ('RK4 for systems', '''
        The same formulas work with vectors: apply each stage to every component. Any mechanical or circuit model written as a first-order system can be integrated with one RK4 function.
    ''', 'Pendulum with RK4', '''
        import math
        def f(s):
            th, w = s
            return [w, -9.81 * math.sin(th)]
        s, h = [math.radians(60), 0.0], 0.01
        for _ in range(100):
            k1 = f(s)
            k2 = f([s[i] + h * k1[i] / 2 for i in range(2)])
            k3 = f([s[i] + h * k2[i] / 2 for i in range(2)])
            k4 = f([s[i] + h * k3[i] for i in range(2)])
            s = [s[i] + h * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6 for i in range(2)]
        print([round(v, 6) for v in s])
    ''')],
    [P('Error ratio when h halves for RK4', 16, 'Fourth order.'),
     P('Slope evaluations per RK4 step', 4, 'k₁ to k₄.'),
     P('Weight of k₂ in the RK4 average (out of 6)', 2, '(k₁ + 2k₂ + 2k₃ + k₄)/6.')],
    [('RK4 is a good default for...', ['smooth non-stiff problems', 'stiff problems'], 0, ''),
     ('Applying RK4 to a system means...', ['each stage acts on the whole state vector', 'solving one equation at a time'], 0, '')],
    ('Generic RK4', [
        ('RK4 for state lists', 'def rk4(f, s, h, n):\n    for _ in range(n):\n        k1 = f(s)\n        k2 = f([a + h * b / 2 for a, b in zip(s, k1)])\n        k3 = f([a + h * b / 2 for a, b in zip(s, k2)])\n        k4 = f([a + h * b for a, b in zip(s, k3)])\n        s = [a + h * (p + 2 * q + 2 * r + w) / 6 for a, p, q, r, w in zip(s, k1, k2, k3, k4)]\n    return s'),
        ('Damped spring y″ = −4y − 0.4y′ to t = 5', 'print([round(v, 6) for v in rk4(lambda s: [s[1], -4 * s[0] - 0.4 * s[1]], [1.0, 0.0], 0.01, 500)])')]),
    ('RK4 accuracy', '''
        Use RK4 with h = 0.1 on y′ = −2ty, y(0) = 1, to t = 1. Print |y − e^{−1}| in `.1e` format.
    ''', 'import math\nf = lambda t, y: -2 * t * y\ny, t, h = 1.0, 0.0, 0.1\nfor _ in range(10):\n    k1 = f(t, y)\n    k2 = f(t + h / 2, y + h * k1 / 2)\n    k3 = f(t + h / 2, y + h * k2 / 2)\n    k4 = f(t + h, y + h * k3)\n    y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6\n    t += h\nprint(f"{abs(y - math.exp(-1)):.1e}")', 'Exact solution e^{−t²}.'),
    ('RK4 update?', 'y ← y + h(k₁ + 2k₂ + 2k₃ + k₄)/6 with four slope samples; fourth-order accurate.'))

L('Adaptive step size', 18, ['m310.adaptive'], [
    ('Small steps only where needed', '''
        Take a step two ways (e.g. one full step vs two half steps, or an embedded RK pair). Their difference estimates the error. If too big, reject and shrink h; if tiny, grow h.

        h_new = h · (tol/err)^{1/(p+1)} × safety factor.

        Comet orbits, rocket launches and chemical spikes all have quiet stretches and violent moments: adaptive steps make them affordable.
    ''', 'Step doubling with RK4', '''
        import math
        def step(f, t, y, h):
            k1 = f(t, y); k2 = f(t + h / 2, y + h * k1 / 2); k3 = f(t + h / 2, y + h * k2 / 2); k4 = f(t + h, y + h * k3)
            return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        f = lambda t, y: -50 * (y - math.cos(t))
        t, y, h, tol, steps = 0.0, 0.0, 0.1, 1e-8, 0
        while t < 2:
            h = min(h, 2 - t)
            big = step(f, t, y, h)
            small = step(f, t + h / 2, step(f, t, y, h / 2), h / 2)
            err = abs(big - small)
            if err < tol:
                t, y = t + h, small
                steps += 1
            h *= min(2.0, max(0.2, 0.9 * (tol / max(err, 1e-16)) ** 0.2))
        print(steps, round(y, 6))
    '''),
    ('Tolerances', '''
        Use both absolute and relative tolerances: err ≤ atol + rtol·|y|. Too loose: wrong answers; too tight: slow, and below ~1e−13 rounding dominates.

        Stiff problems defeat explicit adaptive solvers (h stays tiny everywhere): switch to an implicit method.
    ''', 'Step count vs tolerance', '''
        import math
        f = lambda t, y: y * math.cos(t)
        def count(tol):
            def step(t, y, h):
                k1 = f(t, y); k2 = f(t + h / 2, y + h * k1 / 2); k3 = f(t + h / 2, y + h * k2 / 2); k4 = f(t + h, y + h * k3)
                return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
            t, y, h, n = 0.0, 1.0, 0.5, 0
            while t < 10:
                h = min(h, 10 - t)
                a, b = step(t, y, h), step(t + h / 2, step(t, y, h / 2), h / 2)
                err = abs(a - b)
                if err < tol:
                    t, y, n = t + h, b, n + 1
                h *= min(2.0, max(0.2, 0.9 * (tol / max(err, 1e-16)) ** 0.2))
            return n
        print([count(t) for t in (1e-4, 1e-8, 1e-12)])
    ''')],
    [P('New step factor (tol/err)^{1/5} when err = 32·tol', 0.5, '(1/32)^{0.2}.'),
     P('Exponent 1/(p + 1) for a fourth-order method', 0.2, '1/5.'),
     P('Combined tolerance: atol 1e−6 + rtol 1e−3 × |y| with |y| = 2 (scientific: value)', 0.002001, '1e−6 + 2e−3.', tol=1e-9)],
    [('An adaptive solver estimates error by...', ['comparing two approximations of the same step', 'using the exact solution'], 0, ''),
     ('Stiff problems need...', ['implicit methods', 'tighter tolerances'], 0, '')],
    ('Orbit with adaptive steps', [
        ('Eccentric orbit: tiny steps near the sun, large far away', 'import math\ndef acc(x, y):\n    r3 = (x * x + y * y) ** 1.5\n    return -x / r3, -y / r3\ndef rk4(s, h):\n    def f(s):\n        ax, ay = acc(s[0], s[1])\n        return [s[2], s[3], ax, ay]\n    k1 = f(s); k2 = f([a + h * b / 2 for a, b in zip(s, k1)]); k3 = f([a + h * b / 2 for a, b in zip(s, k2)]); k4 = f([a + h * b for a, b in zip(s, k3)])\n    return [a + h * (p + 2 * q + 2 * r + w) / 6 for a, p, q, r, w in zip(s, k1, k2, k3, k4)]'),
        ('Steps taken and energy drift over one orbit', 's, t, h, tol, n, hs = [1.0, 0.0, 0.0, 0.4], 0.0, 0.01, 1e-9, 0, []\nE0 = 0.5 * 0.16 - 1.0\nT = 2 * math.pi * (1 / (2 - 0.16)) ** 1.5\nwhile t < T:\n    h = min(h, T - t)\n    a = rk4(s, h)\n    b = rk4(rk4(s, h / 2), h / 2)\n    err = max(abs(p - q) for p, q in zip(a, b))\n    if err < tol:\n        s, t, n = b, t + h, n + 1\n        hs.append(h)\n    h *= min(2.0, max(0.2, 0.9 * (tol / max(err, 1e-16)) ** 0.2))\nE = 0.5 * (s[2] ** 2 + s[3] ** 2) - 1 / math.hypot(s[0], s[1])\nprint(n, f"{min(hs):.1e}", f"{max(hs):.1e}", f"{abs(E - E0):.1e}")')]),
    ('Step update', '''
        With h = 0.1, tolerance 1e−8 and error estimate 1e−6 for a fourth-order method, print the new step 0.9·h·(tol/err)^{0.2}, rounded to 6 decimals.
    ''', 'print(round(0.9 * 0.1 * (1e-8 / 1e-6) ** 0.2, 6))', 'Shrink because err > tol.'),
    ('How does adaptive stepping work?', 'Estimate each step’s error by comparing two methods; shrink h when it is too big, grow it when it is tiny.'))

M('m310-m05', {'m310.lu': 'LU decomposition', 'm310.iterative': 'iterative linear solvers', 'm310.grad-opt': 'conditioning and optimization algorithms'})

L('LU decomposition', 18, ['m310.lu'], [
    ('Factor once, solve many times', '''
        Gaussian elimination records itself as A = LU (L lower-triangular with the multipliers, U upper-triangular). With pivoting: PA = LU.

        Then Ax = b becomes two triangular solves: Ly = b (forward), Ux = y (back). Factoring costs ~n³/3; each new b only ~n².

        Use when solving with the same matrix repeatedly: time steps, many load cases.
    ''', 'LU without pivoting', '''
        def lu(A):
            n = len(A)
            L = [[float(i == j) for j in range(n)] for i in range(n)]
            U = [row[:] for row in A]
            for c in range(n):
                for r in range(c + 1, n):
                    m = U[r][c] / U[c][c]
                    L[r][c] = m
                    U[r] = [U[r][k] - m * U[c][k] for k in range(n)]
            return L, U
        L, U = lu([[4.0, 3.0, 0.0], [8.0, 7.0, 2.0], [0.0, 2.0, 5.0]])
        print(L, U)
    '''),
    ('Cost', '''
        n = 1000: LU ~3 × 10⁸ operations (a fraction of a second in optimised code); each extra solve ~10⁶. Forming the inverse is never cheaper and is less accurate.
    ''', 'Triangular solves', '''
        L = [[1, 0, 0], [2, 1, 0], [0, 2, 1]]
        U = [[4, 3, 0], [0, 1, 2], [0, 0, 1]]
        b = [7, 17, 7]
        y = []
        for i in range(3):
            y.append(b[i] - sum(L[i][k] * y[k] for k in range(i)))
        x = [0.0] * 3
        for i in (2, 1, 0):
            x[i] = (y[i] - sum(U[i][k] * x[k] for k in range(i + 1, 3))) / U[i][i]
        print(y, x)
    ''')],
    [P('Multiplier L₂₁ when eliminating 8 below a pivot 4', 2, '8/4.'),
     P('Approximate operations for LU of n = 300 (n³/3, in millions)', 9, '27e6/3.'),
     P('Cost of each extra solve for n = 1000 (n², in millions)', 1, '10⁶.')],
    [('LU is worth it when...', ['solving many systems with the same matrix', 'solving one system once'], 0, ''),
     ('Should you compute A⁻¹ to solve systems?', ['No, LU is cheaper and more accurate', 'Yes, always'], 0, '')],
    ('Reuse a factorisation', [
        ('LU with partial pivoting returning P, L, U', 'def plu(A):\n    n = len(A)\n    U = [list(map(float, r)) for r in A]\n    L = [[0.0] * n for _ in range(n)]\n    P = list(range(n))\n    for c in range(n):\n        p = max(range(c, n), key=lambda r: abs(U[r][c]))\n        U[c], U[p] = U[p], U[c]\n        L[c], L[p] = L[p], L[c]\n        P[c], P[p] = P[p], P[c]\n        for r in range(c + 1, n):\n            m = U[r][c] / U[c][c]\n            L[r][c] = m\n            U[r] = [U[r][k] - m * U[c][k] for k in range(n)]\n    for i in range(n):\n        L[i][i] = 1.0\n    return P, L, U\ndef solve(P, L, U, b):\n    n = len(b)\n    bp = [b[P[i]] for i in range(n)]\n    y = []\n    for i in range(n):\n        y.append(bp[i] - sum(L[i][k] * y[k] for k in range(i)))\n    x = [0.0] * n\n    for i in range(n - 1, -1, -1):\n        x[i] = (y[i] - sum(U[i][k] * x[k] for k in range(i + 1, n))) / U[i][i]\n    return x'),
        ('Factor once, solve for three loads', 'P, L, U = plu([[0, 2, 1], [1, 1, 1], [2, 1, 0]])\nfor b in ([3, 3, 3], [1, 0, 0], [5, 6, 4]):\n    print([round(v, 10) for v in solve(P, L, U, b)])')]),
    ('Forward substitution', '''
        Solve Ly = b with L = [[1, 0], [0.5, 1]] and b = [4, 7]. Print y.
    ''', 'y0 = 4\ny1 = 7 - 0.5 * y0\nprint([y0, y1])', 'Top row first.'),
    ('Why LU?', 'Factor A = LU once (~n³/3), then each new right-hand side costs only two triangular solves (~n²).'))

L('Iterative solvers', 18, ['m310.iterative'], [
    ('Huge sparse systems', '''
        Systems from PDEs have millions of unknowns but each equation involves only a few neighbours (sparse). Factoring would fill in the zeros; iterate instead:

        - **Jacobi**: xᵢ ← (bᵢ − Σⱼ≠ᵢ aᵢⱼxⱼ)/aᵢᵢ using old values
        - **Gauss-Seidel**: same, using new values as soon as available (usually ~2× faster)

        Converge when A is diagonally dominant. Conjugate gradient is far faster for symmetric positive-definite A.
    ''', 'Jacobi vs Gauss-Seidel', '''
        A = [[4, -1, 0], [-1, 4, -1], [0, -1, 4]]
        b = [15, 10, 10]
        def run(seidel, iters=25):
            x = [0.0, 0.0, 0.0]
            for _ in range(iters):
                new = x[:] if not seidel else x
                for i in range(3):
                    s = sum(A[i][j] * (new[j] if seidel else x[j]) for j in range(3) if j != i)
                    new[i] = (b[i] - s) / A[i][i]
                x = new
            return [round(v, 8) for v in x]
        print(run(False), run(True))
    '''),
    ('Residuals and stopping', '''
        Stop when the residual ‖b − Ax‖ is small relative to ‖b‖. A small residual doesn't guarantee a small error if A is ill-conditioned.
    ''', 'Convergence history', '''
        A = [[4, -1, 0], [-1, 4, -1], [0, -1, 4]]
        b = [15, 10, 10]
        x = [0.0] * 3
        for k in range(8):
            for i in range(3):
                x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(3) if j != i)) / A[i][i]
            r = max(abs(b[i] - sum(A[i][j] * x[j] for j in range(3))) for i in range(3))
            print(k, f"{r:.1e}")
    ''')],
    [P('Jacobi update x₁ = (15 − (−1)(0))/4 from zero', 3.75, '(b₁ − a₁₂x₂)/a₁₁.'),
     P('Is [[4, −1], [−1, 4]] diagonally dominant? (1 yes, 0 no)', 1, '|4| > |−1| in each row.'),
     P('Exact x₁ of the 3×3 system (four decimals)', '275/56', 'Solve directly.', tol=0.0001)],
    [('Iterative solvers suit...', ['large sparse systems', 'small dense systems'], 0, ''),
     ('Gauss-Seidel differs from Jacobi by...', ['using updated values immediately', 'using a random order'], 0, '')],
    ('Conjugate gradient', [
        ('CG for a symmetric positive-definite system', 'def cg(A, b, iters=50):\n    n = len(b)\n    mv = lambda v: [sum(A[i][j] * v[j] for j in range(n)) for i in range(n)]\n    dot = lambda u, v: sum(p * q for p, q in zip(u, v))\n    x = [0.0] * n\n    r = b[:]\n    p = r[:]\n    for _ in range(iters):\n        if dot(r, r) < 1e-24:\n            break\n        Ap = mv(p)\n        a = dot(r, r) / dot(p, Ap)\n        x = [xi + a * pi for xi, pi in zip(x, p)]\n        rn = [ri - a * qi for ri, qi in zip(r, Ap)]\n        p = [ri + dot(rn, rn) / dot(r, r) * pi for ri, pi in zip(rn, p)]\n        r = rn\n    return x'),
        ('Solve the 3×3 system (CG finishes in ≤ 3 steps)', 'print([round(v, 10) for v in cg([[4, -1, 0], [-1, 4, -1], [0, -1, 4]], [15, 10, 10])])')]),
    ('Gauss-Seidel', '''
        Run 30 Gauss-Seidel sweeps on [[10, 2], [3, 8]]x = [14, 19] from zero. Print x rounded to 8 decimals.
    ''', 'x = [0.0, 0.0]\nfor _ in range(30):\n    x[0] = (14 - 2 * x[1]) / 10\n    x[1] = (19 - 3 * x[0]) / 8\nprint([round(v, 8) for v in x])', 'Exact: (1, 2).'),
    ('When do Jacobi and Gauss-Seidel converge?', 'Reliably when A is diagonally dominant (or symmetric positive-definite for Gauss-Seidel).'))

L('Conditioning and optimization algorithms', 20, ['m310.grad-opt'], [
    ('Condition number of a matrix', '''
        κ(A) = σ_max/σ_min. Solving Ax = b can lose about log₁₀ κ digits. κ = 10¹⁰ in double precision leaves ~6 trustworthy digits.

        The Hilbert matrix Hᵢⱼ = 1/(i + j − 1) is notoriously ill-conditioned: n = 10 gives κ ≈ 10¹³.
    ''', 'Losing digits', '''
        from fractions import Fraction as F
        n = 8
        H = [[1.0 / (i + j + 1) for j in range(n)] for i in range(n)]
        x_true = [1.0] * n
        b = [sum(H[i][j] for j in range(n)) for i in range(n)]
        M = [H[i][:] + [b[i]] for i in range(n)]
        for c in range(n):
            p = max(range(c, n), key=lambda r: abs(M[r][c]))
            M[c], M[p] = M[p], M[c]
            for r in range(c + 1, n):
                f = M[r][c] / M[c][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
        x = [0.0] * n
        for r in range(n - 1, -1, -1):
            x[r] = (M[r][n] - sum(M[r][k] * x[k] for k in range(r + 1, n))) / M[r][r]
        print(f"{max(abs(v - 1) for v in x):.1e}")
    '''),
    ('Gradient methods', '''
        Minimising f: **gradient descent** x ← x − α∇f. On an ill-conditioned bowl it zig-zags (steps scale with κ).

        - **Momentum**: accumulate velocity to smooth the zig-zag
        - **Newton**: x ← x − H⁻¹∇f (H = Hessian): fast near the minimum, expensive in high dimensions
        - **Quasi-Newton (BFGS)**: builds an approximate H from gradients
    ''', 'Zig-zag vs momentum', '''
        def run(beta, iters=200):
            x, y, vx, vy, a = 10.0, 1.0, 0.0, 0.0, 0.018
            for _ in range(iters):
                gx, gy = x, 50 * y  ## f = ½x² + 25y², condition number 50
                vx, vy = beta * vx - a * gx, beta * vy - a * gy
                x, y = x + vx, y + vy
            return round(abs(x) + abs(y), 6)
        print(run(0.0), run(0.8))
    ''')],
    [P('Digits lost solving with κ = 10⁸ (about)', 8, 'log₁₀ κ.'),
     P('Condition number of diag(100, 0.5)', 200, 'σ_max/σ_min.'),
     P('Newton step for f = (x − 3)² from x = 10 lands at', 3, 'Exact for quadratics.')],
    [('High condition number means...', ['solutions are sensitive to small errors', 'the matrix is large'], 0, ''),
     ('Momentum helps gradient descent by...', ['damping the zig-zag in narrow valleys', 'computing the Hessian'], 0, '')],
    ('Gradient descent with line search', [
        ('Backtracking line search on f = ½x² + 25y²', 'f = lambda p: 0.5 * p[0] ** 2 + 25 * p[1] ** 2\ng = lambda p: [p[0], 50 * p[1]]\np, it = [10.0, 1.0], 0'),
        ('Iterate until the gradient is tiny', 'while max(abs(v) for v in g(p)) > 1e-8 and it < 10000:\n    d = g(p)\n    a = 1.0\n    while f([p[0] - a * d[0], p[1] - a * d[1]]) > f(p) - 0.5 * a * (d[0] ** 2 + d[1] ** 2):\n        a /= 2\n    p = [p[0] - a * d[0], p[1] - a * d[1]]\n    it += 1\nprint(it, [f"{v:.1e}" for v in p])')]),
    ('Newton minimisation', '''
        Minimise f(x) = x⁴ − 3x² + x with Newton (x ← x − f′/f″) from x = 2 for 10 steps. Print x rounded to 8 decimals.
    ''', 'x = 2.0\nfor _ in range(10):\n    x -= (4 * x ** 3 - 6 * x + 1) / (12 * x * x - 6)\nprint(round(x, 8))', "f′ = 4x³ − 6x + 1, f″ = 12x² − 6."),
    ('What does a large condition number cost you?', 'About log₁₀ κ digits of accuracy, and slow zig-zagging for gradient methods.'))
