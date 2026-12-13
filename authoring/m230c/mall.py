# MATH230 Multivariable Calculus.

M('m230-m01', {'m230.multi-fn': 'functions of several variables', 'm230.partial': 'partial derivatives', 'm230.gradient': 'gradients and directional derivatives'})

L('Functions of several variables', 15, ['m230.multi-fn'], [
    ('Surfaces and level curves', '''
        f(x, y) assigns a number to every point in the plane: temperature on a plate, elevation on a map, cost as a function of two design choices.

        Its graph z = f(x, y) is a surface. Its **level curves** f(x, y) = c are the contour lines of a map.

        f(x, y) = x² + y²: a bowl; level curves are circles of radius √c.
    ''', 'A contour table', '''
        f = lambda x, y: x * x + y * y
        for y in (2, 1, 0, -1, -2):
            print(" ".join(f"{f(x, y):3d}" for x in (-2, -1, 0, 1, 2)))
    '''),
    ('Three variables and fields', '''
        f(x, y, z) gives a value at every point in space: a **scalar field**. Temperature in a room, pressure in a fluid, electric potential.

        Level **surfaces** f = c replace level curves: equipotential surfaces, isotherms.
    ''', 'Potential of a point charge', '''
        import math
        k, q = 8.99e9, 1e-9
        V = lambda x, y, z: k * q / math.sqrt(x * x + y * y + z * z)
        print(round(V(1, 0, 0), 3), round(V(0, 1, 0), 3), round(V(0, 0, 2), 3))  ## same distance, same potential
    ''')],
    [P('f(x, y) = x² + y². f(3, 4)', 25, '9 + 16.'),
     P('Radius of the level curve x² + y² = 49', 7, '√49.'),
     P('f(x, y, z) = xyz + z. f(1, 2, 3)', 9, '6 + 3.')],
    [('Level curves of x² + y² are...', ['circles', 'lines'], 0, ''),
     ('A scalar field assigns...', ['a number to each point', 'an arrow to each point'], 0, '')],
    ('Grid sampler', [
        ('Sample f on a grid and find the lowest point', 'f = lambda x, y: (x - 1) ** 2 + 2 * (y + 0.5) ** 2 + 3\npts = [(f(x / 10, y / 10), x / 10, y / 10) for x in range(-30, 31) for y in range(-30, 31)]'),
        ('Print the minimum value and location', 'print(min(pts))')]),
    ('Level-curve check', '''
        Print how many of the integer points (x, y) with −5 ≤ x, y ≤ 5 lie on the level curve x² + y² = 25.
    ''', 'print(sum(1 for x in range(-5, 6) for y in range(-5, 6) if x * x + y * y == 25))', 'Includes (±5, 0), (±3, ±4), ...'),
    ('Level curve?', 'The set of points where f(x, y) equals a constant: a contour line.'))

L('Partial derivatives', 18, ['m230.partial'], [
    ('One variable at a time', '''
        ∂f/∂x: differentiate with respect to x, holding y fixed. ∂f/∂y: the other way round.

        f(x, y) = x²y + 3y² → f_x = 2xy, f_y = x² + 6y.

        Each partial is a slope along one axis. Second partials f_xx, f_yy, f_xy describe curvature; for smooth f, **f_xy = f_yx** (Clairaut).
    ''', 'Partials numerically', '''
        f = lambda x, y: x * x * y + 3 * y * y
        h = 1e-6
        fx = (f(2 + h, 1) - f(2 - h, 1)) / (2 * h)
        fy = (f(2, 1 + h) - f(2, 1 - h)) / (2 * h)
        print(round(fx, 6), round(fy, 6))  ## 2xy = 4, x² + 6y = 10
    '''),
    ('Sensitivity', '''
        Partials answer "which input matters most?". Volume of a cylinder V = πr²h: ∂V/∂r = 2πrh, ∂V/∂h = πr².

        With r = 2, h = 10: ∂V/∂r ≈ 125.7 vs ∂V/∂h ≈ 12.6. The radius is 10× more sensitive: control its tolerance more tightly.
    ''', 'Total differential', '''
        import math
        r, h = 2.0, 10.0
        dr, dh = 0.01, 0.05
        dV = 2 * math.pi * r * h * dr + math.pi * r * r * dh  ## df ≈ f_r dr + f_h dh
        exact = math.pi * (r + dr) ** 2 * (h + dh) - math.pi * r * r * h
        print(round(dV, 4), round(exact, 4))
    ''')],
    [P('f = x²y + 3y². f_x at (2, 1)', 4, '2xy.'),
     P('Same f. f_y at (2, 1)', 10, 'x² + 6y.'),
     P('∂V/∂h for V = πr²h at r = 2 (two decimals)', '4*math.pi', 'πr².', tol=0.01),
     P('f = x³y². f_xy at (1, 1)', 6, '∂/∂y (3x²y²) = 6x²y.')],
    [('Computing ∂f/∂x treats y as...', ['a constant', 'a function of x'], 0, ''),
     ('For smooth f, f_xy and f_yx are...', ['equal', 'opposite'], 0, 'Clairaut.')],
    ('Sensitivity table', [
        ('Numeric partials of any f', 'def partials(f, p, h=1e-6):\n    out = []\n    for i in range(len(p)):\n        a, b = list(p), list(p)\n        a[i] += h\n        b[i] -= h\n        out.append((f(*a) - f(*b)) / (2 * h))\n    return out'),
        ('Sensitivity of kinetic energy ½mv² at m = 1200, v = 25', 'print([round(d, 3) for d in partials(lambda m, v: 0.5 * m * v * v, [1200, 25])])')]),
    ('Error budget', '''
        Rectangle area A = xy with x = 4.0 ± 0.02, y = 7.0 ± 0.03. Print the worst-case dA = |y|dx + |x|dy.
    ''', 'print(round(7.0 * 0.02 + 4.0 * 0.03, 4))', 'A_x = y, A_y = x.'),
    ('Partial derivative?', 'The derivative with respect to one variable while the others are held fixed.'))

L('Gradients and directional derivatives', 18, ['m230.gradient'], [
    ('The gradient vector', '''
        ∇f = (f_x, f_y) (or with f_z in 3D).

        - It points in the direction of **steepest increase**
        - Its length is the steepest rate
        - It is **perpendicular** to level curves

        Directional derivative along a unit vector u: D_u f = ∇f · u.
    ''', 'Steepest direction on a hill', '''
        import math
        f = lambda x, y: 100 - x * x - 2 * y * y
        grad = lambda x, y: (-2 * x, -4 * y)
        g = grad(3, 1)
        print(g, round(math.hypot(*g), 4))
    '''),
    ('Gradient descent preview', '''
        To minimise f, step **against** the gradient: p ← p − α∇f(p). This single idea trains neural networks and fits models (MATH310, MATH350).

        The step size α matters: too large overshoots, too small crawls.
    ''', 'Descending a bowl', '''
        x, y, a = 4.0, -3.0, 0.1
        for _ in range(50):
            gx, gy = 2 * (x - 1), 4 * (y - 2)
            x, y = x - a * gx, y - a * gy
        print(round(x, 6), round(y, 6))  ## minimum at (1, 2)
    ''')],
    [P('|∇f| for f = 100 − x² − 2y² at (3, 1) (four decimals)', 'math.hypot(6,4)', '|(−6, −4)|.', tol=0.0001),
     P('D_u f for ∇f = (3, 4), u = (1, 0)', 3, 'Dot product.'),
     P('Max rate of increase when ∇f = (3, 4)', 5, '|∇f|.'),
     P('Rate along a level curve', 0, 'Gradient ⟂ level curves.')],
    [('The gradient points toward...', ['steepest increase', 'steepest decrease'], 0, ''),
     ('Gradient descent steps...', ['against the gradient', 'along the gradient'], 0, '')],
    ('Numeric gradient descent', [
        ('Numeric gradient', 'def grad(f, p, h=1e-6):\n    return [(f(*[p[j] + (h if j == i else 0) for j in range(len(p))]) - f(*[p[j] - (h if j == i else 0) for j in range(len(p))])) / (2 * h) for i in range(len(p))]'),
        ('Minimise the Rosenbrock function slowly', 'f = lambda x, y: (1 - x) ** 2 + 100 * (y - x * x) ** 2\np = [-1.0, 1.0]\nfor _ in range(20000):\n    g = grad(f, p)\n    p = [p[i] - 0.001 * g[i] for i in range(2)]\nprint([round(v, 3) for v in p])')]),
    ('Directional derivative', '''
        f(x, y) = x²y. Print the directional derivative at (1, 2) in the direction (3, 4)/5.
    ''', 'gx, gy = 2 * 1 * 2, 1 * 1\nprint((gx * 3 + gy * 4) / 5)', '∇f = (2xy, x²) = (4, 1).'),
    ('What does the gradient tell you?', 'The direction of steepest increase and its rate; it is perpendicular to level curves.'))

M('m230-m02', {'m230.critical': 'critical points and the second-derivative test', 'm230.lagrange': 'Lagrange multipliers', 'm230.least-sq': 'least squares as optimization'})

L('Critical points in two variables', 18, ['m230.critical'], [
    ('Where the gradient vanishes', '''
        Critical points: ∇f = 0. Classify with D = f_xx f_yy − f_xy²:

        - D > 0, f_xx > 0: **minimum**
        - D > 0, f_xx < 0: **maximum**
        - D < 0: **saddle point** (up one way, down another)
        - D = 0: inconclusive

        f = x² − y² has a saddle at the origin: the shape of a horse saddle or a mountain pass.
    ''', 'Classifying', '''
        def classify(fxx, fyy, fxy):
            D = fxx * fyy - fxy * fxy
            return "saddle" if D < 0 else "inconclusive" if D == 0 else "min" if fxx > 0 else "max"
        print(classify(2, 4, 0), classify(2, -2, 0), classify(-2, -6, 1))
    '''),
    ('A worked example', '''
        f = x³ − 3x + y² − 4y: f_x = 3x² − 3, f_y = 2y − 4. Critical points (1, 2) and (−1, 2).

        f_xx = 6x, f_yy = 2, f_xy = 0. At (1, 2): D = 12 > 0, min. At (−1, 2): D = −12 < 0, saddle.
    ''', 'Checking the minimum nearby', '''
        f = lambda x, y: x ** 3 - 3 * x + y * y - 4 * y
        print(f(1, 2), min(f(1 + dx, 2 + dy) for dx in (-0.01, 0, 0.01) for dy in (-0.01, 0, 0.01)))
    ''')],
    [P('D for f = x² + 2y² at the origin', 8, '2·4 − 0.'),
     P('Value of x³ − 3x + y² − 4y at its local min', -6, 'f(1, 2) = 1 − 3 + 4 − 8.'),
     P('D at (−1, 2) for that function', -12, '6(−1)·2.')],
    [('D < 0 means...', ['a saddle point', 'a maximum'], 0, ''),
     ('Critical points satisfy...', ['∇f = 0', 'f = 0'], 0, '')],
    ('Critical point finder', [
        ('Newton on the gradient for f = x³ − 3x + y² − 4y', 'def newton2(x, y):\n    for _ in range(30):\n        gx, gy = 3 * x * x - 3, 2 * y - 4\n        x, y = x - gx / (6 * x), y - gy / 2\n    return round(x, 9), round(y, 9)'),
        ('From two starts', 'print(newton2(2.0, 0.0), newton2(-2.0, 5.0))')]),
    ('Classify', '''
        For f = x² + xy + y², f_xx = 2, f_yy = 2, f_xy = 1. Print D and the classification ("min", "max" or "saddle").
    ''', 'D = 2 * 2 - 1\nprint(D, "min" if D > 0 and 2 > 0 else "max" if D > 0 else "saddle")', 'D = 3 > 0, f_xx > 0.'),
    ('Second-derivative test?', 'D = f_xx f_yy − f_xy²: D > 0 with f_xx > 0 min, f_xx < 0 max; D < 0 saddle.'))

L('Lagrange multipliers', 20, ['m230.lagrange'], [
    ('Optimising on a constraint', '''
        Maximise f subject to g = c. At the optimum, the level curve of f just touches the constraint curve, so their gradients are parallel:

        **∇f = λ∇g**, together with g = c.

        Max xy on x + y = 10: (y, x) = λ(1, 1) → x = y = 5, xy = **25**.

        λ has a meaning: the rate the optimum improves per unit loosening of the constraint (a "shadow price").
    ''', 'Checking along the constraint', '''
        best = max((x * (10 - x), x) for x in [i / 1000 for i in range(10001)])
        print(best)
    '''),
    ('An engineering example', '''
        Cheapest closed box of volume 32 m³: minimise surface S = 2(xy + yz + xz) with xyz = 32.

        Symmetry and Lagrange give a cube: x = y = z = 32^{1/3} ≈ 3.175.

        With an open top, S = xy + 2yz + 2xz: the answer becomes x = y = 4, z = 2.
    ''', 'Open box numerically', '''
        best = (1e9, 0, 0)
        for i in range(100, 800):
            for j in range(100, 800):
                x, y = i / 100, j / 100
                z = 32 / (x * y)
                best = min(best, (x * y + 2 * y * z + 2 * x * z, x, y))
        print([round(v, 2) for v in best])
    ''')],
    [P('Max xy on x + y = 10', 25, 'x = y = 5.'),
     P('Min x² + y² on x + y = 4', 8, 'x = y = 2.'),
     P('Open box volume 32: optimal height z', 2, 'x = y = 4, z = 32/16.'),
     P('Max x + y on x² + y² = 2', 2, 'x = y = 1.')],
    [('At a constrained optimum...', ['∇f is parallel to ∇g', '∇f = 0'], 0, ''),
     ('λ measures...', ['sensitivity of the optimum to the constraint', 'nothing physical'], 0, 'Shadow price.')],
    ('Constrained search', [
        ('Parametrise the circle x² + y² = 1 and search', 'import math\nf = lambda x, y: 3 * x + 4 * y\nbest = max((f(math.cos(t), math.sin(t)), round(math.cos(t), 4), round(math.sin(t), 4)) for t in [k * 2 * math.pi / 100000 for k in range(100000)])'),
        ('The maximum should be 5 at (0.6, 0.8)', 'print(round(best[0], 6), best[1], best[2])')]),
    ('Shadow price', '''
        Max xy on x + y = c has value c²/4. Print the change in the optimum when c goes from 10 to 11, and λ = c/2 at c = 10.
    ''', 'print(11 ** 2 / 4 - 10 ** 2 / 4, 10 / 2)', 'λ ≈ the improvement per unit of c.'),
    ('Lagrange condition?', '∇f = λ∇g together with the constraint g = c.'))

L('Least squares as optimization', 18, ['m230.least-sq'], [
    ('Fitting a line', '''
        Given points (xᵢ, yᵢ), choose m and b to minimise E = Σ(yᵢ − (mxᵢ + b))².

        Setting ∂E/∂m = ∂E/∂b = 0 gives the **normal equations**:

        m = (nΣxy − ΣxΣy)/(nΣx² − (Σx)²), b = (Σy − mΣx)/n.

        Squared error is chosen because it is smooth (so calculus works) and has a unique minimum.
    ''', 'Fitting by the formulas', '''
        xs = [1, 2, 3, 4, 5]
        ys = [2.2, 4.1, 6.2, 7.9, 10.1]
        n = len(xs)
        sx, sy = sum(xs), sum(ys)
        sxy, sxx = sum(x * y for x, y in zip(xs, ys)), sum(x * x for x in xs)
        m = (n * sxy - sx * sy) / (n * sxx - sx * sx)
        b = (sy - m * sx) / n
        print(round(m, 4), round(b, 4))
    '''),
    ('Residuals', '''
        After fitting, inspect the **residuals** yᵢ − ŷᵢ. A pattern in them (a curve, a funnel) means the model is wrong, even if the error is small.

        R² = 1 − SS_res/SS_tot: the fraction of variance explained.
    ''', 'R² of the fit', '''
        xs = [1, 2, 3, 4, 5]
        ys = [2.2, 4.1, 6.2, 7.9, 10.1]
        m, b = 1.97, 0.17
        mean = sum(ys) / 5
        ss_res = sum((y - (m * x + b)) ** 2 for x, y in zip(xs, ys))
        ss_tot = sum((y - mean) ** 2 for y in ys)
        print(round(1 - ss_res / ss_tot, 5))
    ''')],
    [P('Slope of the least-squares line through (0, 1), (1, 3), (2, 5)', 2, 'They lie exactly on y = 2x + 1.'),
     P('Intercept of that line', 1, 'The points lie on y = 2x + 1.'),
     P('R² for a perfect fit', 1, 'SS_res = 0.')],
    [('Least squares minimises...', ['the sum of squared residuals', 'the largest residual'], 0, ''),
     ('A curved pattern in residuals suggests...', ['the model form is wrong', 'a perfect fit'], 0, '')],
    ('Fit by gradient descent', [
        ('Data and the error gradient', 'xs = [1, 2, 3, 4, 5]\nys = [2.2, 4.1, 6.2, 7.9, 10.1]\nm, b = 0.0, 0.0'),
        ('Descend and compare with the formula (1.97, 0.17)', 'for _ in range(20000):\n    gm = sum(-2 * x * (y - m * x - b) for x, y in zip(xs, ys))\n    gb = sum(-2 * (y - m * x - b) for x, y in zip(xs, ys))\n    m, b = m - 0.005 * gm, b - 0.005 * gb\nprint(round(m, 4), round(b, 4))')]),
    ('Through-origin fit', '''
        Fit y = kx (no intercept) to xs = [1, 2, 3], ys = [2, 3.9, 6.3]: k = Σxy/Σx². Print k rounded to 4 decimals.
    ''', 'xs, ys = [1, 2, 3], [2, 3.9, 6.3]\nprint(round(sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs), 4))', 'Set dE/dk = 0.'),
    ('Why squared errors?', 'They are smooth, so setting derivatives to zero gives a unique closed-form minimum.'))

M('m230-m03', {'m230.double': 'double integrals', 'm230.polar-int': 'polar coordinates and Jacobians', 'm230.triple': 'triple integrals and centres of mass'})

L('Double integrals', 18, ['m230.double'], [
    ('Volume under a surface', '''
        ∬_R f(x, y) dA adds f over a region: the volume under the surface, total mass of a plate with density f, total rainfall over an area.

        On a rectangle, integrate one variable at a time (**Fubini**):

        ∫₀² ∫₀³ (x + y) dy dx = ∫₀² (3x + 4.5) dx = 6 + 9 = **15**.
    ''', 'Midpoint grid sum', '''
        f = lambda x, y: x + y
        n = 400
        dx, dy = 2 / n, 3 / n
        print(round(sum(f((i + 0.5) * dx, (j + 0.5) * dy) for i in range(n) for j in range(n)) * dx * dy, 6))
    '''),
    ('Non-rectangular regions', '''
        For a triangle 0 ≤ y ≤ x ≤ 1, the inner limits depend on the outer variable: ∫₀¹ ∫₀ˣ f dy dx.

        Draw the region first; that tells you the limits. Swapping order can turn an impossible integral into an easy one.
    ''', 'Area of the triangle as ∬ 1 dA', '''
        n = 1000
        h = 1 / n
        print(round(sum(1 for i in range(n) for j in range(n) if (j + 0.5) * h <= (i + 0.5) * h) * h * h, 4))
    ''')],
    [P('∫₀² ∫₀³ (x + y) dy dx', 15, 'Fubini.'),
     P('∬ over [0, 1]×[0, 1] of xy', 0.25, '(½)(½).'),
     P('∫₀¹ ∫₀ˣ 1 dy dx', 0.5, 'Triangle area.'),
     P('Mass of a 2 × 3 plate with density 4 kg/m²', 24, '4·6.', unit='kg')],
    [('Fubini says you can...', ['integrate one variable at a time', 'only use rectangles'], 0, ''),
     ('Non-rectangular region inner limits...', ['depend on the outer variable', 'are always constants'], 0, '')],
    ('Monte Carlo area', [
        ('Random points in a box', 'import random\nrandom.seed(1)\nN = 200000\ninside = sum(1 for _ in range(N) if (lambda x, y: x * x + y * y <= 1)(random.uniform(-1, 1), random.uniform(-1, 1)))'),
        ('Estimate the unit disc area (π)', 'print(round(4 * inside / N, 3))')]),
    ('Grid integral', '''
        Print the midpoint-grid estimate (n = 200 per side) of ∬ over [0, 1]×[0, 2] of x²y, rounded to 4 decimals (exact 2/3).
    ''', 'n = 200\ndx, dy = 1 / n, 2 / n\nprint(round(sum(((i + 0.5) * dx) ** 2 * (j + 0.5) * dy for i in range(n) for j in range(n)) * dx * dy, 4))', '(1/3)·2.'),
    ('Fubini?', 'A double integral over a rectangle can be computed as iterated single integrals, in either order.'))

L('Polar coordinates and Jacobians', 20, ['m230.polar-int'], [
    ('Circles want polar coordinates', '''
        x = r cos θ, y = r sin θ. The area element is **dA = r dr dθ** (the polar rectangle has width r dθ).

        ∬_{disc} e^{−(x² + y²)} dA = ∫₀^{2π} ∫₀^∞ e^{−r²} r dr dθ = **π**.

        That's how ∫ e^{−x²} dx = √π is proved: the normal distribution's constant comes from here.
    ''', 'Gaussian integral check', '''
        import math
        n = 200_000
        dx = 20 / n
        print(round(sum(math.exp(-((-10 + (i + 0.5) * dx) ** 2)) for i in range(n)) * dx, 8), round(math.sqrt(math.pi), 8))
    '''),
    ('The Jacobian in general', '''
        Any change of variables (u, v) → (x, y) scales area by |det J|, where J is the matrix of partials ∂(x, y)/∂(u, v).

        Polar: det J = r. Spherical (ρ, φ, θ): ρ² sin φ.

        The Jacobian is also how probability densities transform and how robot arms map joint speeds to hand speeds.
    ''', 'Polar Jacobian numerically', '''
        import math
        r, t, h = 2.0, 0.7, 1e-6
        x = lambda r, t: r * math.cos(t)
        y = lambda r, t: r * math.sin(t)
        J = [[(x(r + h, t) - x(r - h, t)) / (2 * h), (x(r, t + h) - x(r, t - h)) / (2 * h)],
             [(y(r + h, t) - y(r - h, t)) / (2 * h), (y(r, t + h) - y(r, t - h)) / (2 * h)]]
        print(round(J[0][0] * J[1][1] - J[0][1] * J[1][0], 6))  ## equals r
    ''')],
    [P('Area of a disc of radius 3 via ∫₀^{2π}∫₀³ r dr dθ (four decimals)', '9*math.pi', '2π·9/2.', tol=0.0001),
     P('∬ over the unit disc of (x² + y²) dA (four decimals)', 'math.pi/2', '∫∫ r³ dr dθ = 2π/4.', tol=0.0001),
     P('Jacobian determinant for polar at r = 5', 5, 'det J = r.')],
    [('dA in polar coordinates?', ['r dr dθ', 'dr dθ'], 0, ''),
     ('∫ e^{−x²} dx over all reals equals...', ['√π', 'π'], 0, '')],
    ('Polar integrator', [
        ('Integrate f(r, θ) r over a disc', 'import math\n\ndef polar_int(f, R, n=400):\n    dr, dt = R / n, 2 * math.pi / n\n    return sum(f((i + 0.5) * dr, (j + 0.5) * dt) * (i + 0.5) * dr for i in range(n) for j in range(n)) * dr * dt'),
        ('Volume of a hemisphere of radius 2 (should be 16π/3)', 'print(round(polar_int(lambda r, t: math.sqrt(max(4 - r * r, 0)), 2), 3), round(16 * math.pi / 3, 3))')]),
    ('Annulus area', '''
        Print the area of the ring 1 ≤ r ≤ 3 as ∫₀^{2π} ∫₁³ r dr dθ, rounded to 4 decimals.
    ''', 'import math\nprint(round(2 * math.pi * (9 - 1) / 2, 4))', '2π·(9 − 1)/2 = 8π.'),
    ('Why the extra r in polar integrals?', 'A polar cell has sides dr and r dθ, so its area is r dr dθ (the Jacobian).'))

L('Triple integrals and centres of mass', 18, ['m230.triple'], [
    ('Integrating over solids', '''
        ∭_V f dV adds f over a solid: mass from density, charge from charge density.

        Centre of mass: x̄ = (1/M)∭ x ρ dV (same for ȳ, z̄).

        Moment of inertia about the z-axis: I = ∭ (x² + y²) ρ dV. It decides how hard an object is to spin (PHY100).
    ''', 'Mass of a cube with varying density', '''
        n = 60
        h = 1 / n
        rho = lambda x, y, z: 1 + z  ## heavier toward the top
        cells = [((i + 0.5) * h, (j + 0.5) * h, (k + 0.5) * h) for i in range(n) for j in range(n) for k in range(n)]
        M = sum(rho(*c) for c in cells) * h ** 3
        zbar = sum(c[2] * rho(*c) for c in cells) * h ** 3 / M
        print(round(M, 6), round(zbar, 6))  ## 1.5 and 5/9
    '''),
    ('Moments of inertia', '''
        Standard results come from these integrals:

        - Solid cylinder about its axis: ½MR²
        - Thin hoop: MR²
        - Solid sphere: (2/5)MR²
        - Rod about its centre: ML²/12

        A hoop is harder to spin up than a disc of the same mass: its mass sits farther out.
    ''', 'Disc inertia by integration', '''
        import math
        M, R, n = 2.0, 0.5, 100_000
        sigma = M / (math.pi * R * R)
        dr = R / n
        I = sum(((i + 0.5) * dr) ** 2 * sigma * 2 * math.pi * (i + 0.5) * dr for i in range(n)) * dr
        print(round(I, 6), 0.5 * M * R * R)
    ''')],
    [P('Mass of the unit cube with ρ = 1 + z', 1.5, '∫₀¹(1 + z)dz.'),
     P('z̄ of that cube', '5/9', '(∫z(1 + z))/1.5 = (5/6)/1.5.'),
     P('I of a 2 kg disc, R = 0.5 m', 0.25, '½MR².', unit='kg·m²'),
     P('I of a 3 kg rod, L = 2 m, about its centre', 1, 'ML²/12.', unit='kg·m²')],
    [('Moment of inertia weighs mass by...', ['distance² from the axis', 'distance from the axis'], 0, ''),
     ('Hoop vs disc of equal mass and radius: harder to spin?', ['The hoop', 'The disc'], 0, '')],
    ('Inertia calculator', [
        ('Rod inertia by summing slices', 'def rod_inertia(M, L, n=100000):\n    dx = L / n\n    return sum(((i + 0.5) * dx - L / 2) ** 2 * (M / L) * dx for i in range(n))'),
        ('Compare with ML²/12', 'print(round(rod_inertia(3, 2), 6), 3 * 4 / 12)')]),
    ('Composite centre of mass', '''
        Masses 2 kg at x = 0, 3 kg at x = 4, 5 kg at x = 10. Print x̄.
    ''', 'print((2 * 0 + 3 * 4 + 5 * 10) / 10)', 'Σmx/Σm.'),
    ('Centre of mass?', 'x̄ = (1/M)∭ xρ dV: the density-weighted average position.'))

M('m230-m04', {'m230.vector-field': 'vector fields', 'm230.line-int': 'line integrals and work', 'm230.conservative': 'conservative fields and potentials'})

L('Vector fields', 15, ['m230.vector-field'], [
    ('An arrow at every point', '''
        F(x, y) = (P(x, y), Q(x, y)) attaches a vector to each point: wind velocity, water flow, gravitational and electric force.

        F = (−y, x) circulates around the origin. F = (x, y) points straight outward. The gradient of a scalar field is a vector field.
    ''', 'Sampling a rotating field', '''
        F = lambda x, y: (-y, x)
        for p in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            print(p, F(*p))
    '''),
    ('Flow lines', '''
        A **flow line** follows the arrows: dr/dt = F(r). Simulate by stepping: r ← r + F(r)Δt.

        Small Euler steps drift off circles (energy creeps up). Better integrators fix that (MATH310).
    ''', 'Tracing a flow line', '''
        import math
        x, y, dt = 1.0, 0.0, 0.001
        for _ in range(int(2 * math.pi / dt)):
            x, y = x - y * dt, y + x * dt
        print(round(x, 4), round(y, 4), round(math.hypot(x, y), 4))  ## nearly back at the start, radius drifted
    ''')],
    [P('F = (−y, x). Magnitude at (3, 4)', 5, '|(−4, 3)|.'),
     P('F = (x, y). x-component at (2, −5)', 2, 'P(x, y) = x.'),
     P('Gradient field of f = x² + y²: y-component at (1, 3)', 6, '2y.')],
    [('The field (−y, x) describes...', ['rotation about the origin', 'outward flow'], 0, ''),
     ('A flow line satisfies...', ['dr/dt = F(r)', 'F(r) = 0'], 0, '')],
    ('Better flow line', [
        ('Midpoint (RK2) step', 'def step(x, y, dt):\n    mx, my = x - y * dt / 2, y + x * dt / 2\n    return x - my * dt, y + mx * dt'),
        ('One lap and the radius drift', 'import math\nx, y = 1.0, 0.0\nfor _ in range(6283):\n    x, y = step(x, y, 0.001)\nprint(round(math.hypot(x, y), 6))')]),
    ('Field at a point', '''
        F(x, y) = (x² − y, xy). Print F(2, 3) as a tuple.
    ''', 'print((2 ** 2 - 3, 2 * 3))', 'Plug in.'),
    ('Vector field?', 'A function giving a vector at every point, like velocity or force.'))

L('Line integrals and work', 18, ['m230.line-int'], [
    ('Work along a path', '''
        A force field F pushing an object along a curve C does work

        W = ∫_C F · dr = ∫ₐᵇ F(r(t)) · r′(t) dt.

        Only the component of force along the path contributes. A force perpendicular to motion does no work (magnetic force on a charge).
    ''', 'Work around a circle in a rotating field', '''
        import math
        n = 100_000
        dt = 2 * math.pi / n
        W = 0.0
        for i in range(n):
            t = (i + 0.5) * dt
            x, y = math.cos(t), math.sin(t)
            Fx, Fy = -y, x
            dx, dy = -math.sin(t), math.cos(t)
            W += (Fx * dx + Fy * dy) * dt
        print(round(W, 6), round(2 * math.pi, 6))
    '''),
    ('Circulation', '''
        A closed-loop line integral ∮ F · dr measures **circulation**: how much the field pushes around the loop. Non-zero circulation is what drives current in a generator coil (Faraday's law).
    ''', 'Straight path in a constant field', '''
        F = (3.0, 4.0)  ## newtons
        displacement = (2.0, 1.0)  ## metres
        print(F[0] * displacement[0] + F[1] * displacement[1])  ## W = F · d for constant F
    ''')],
    [P('Work by F = (3, 4) N over displacement (2, 1) m', 10, 'Dot product.', unit='J'),
     P('Circulation of (−y, x) around the unit circle (four decimals)', '2*math.pi', '∮ = 2π.', tol=0.0001),
     P('Work by a force perpendicular to the path', 0, 'F · dr = 0.')],
    [('Work along a path is...', ['∫ F · dr', '∫ |F| ds always'], 0, ''),
     ('A force always perpendicular to motion does...', ['no work', 'maximum work'], 0, '')],
    ('Line integral tool', [
        ('∫ F · r′ dt for a parametrised path', 'def line_integral(F, r, rp, a, b, n=100000):\n    dt = (b - a) / n\n    s = 0.0\n    for i in range(n):\n        t = a + (i + 0.5) * dt\n        f, v = F(*r(t)), rp(t)\n        s += (f[0] * v[0] + f[1] * v[1]) * dt\n    return s'),
        ('Work by F = (y, x) along y = x² from (0, 0) to (1, 1)', 'print(round(line_integral(lambda x, y: (y, x), lambda t: (t, t * t), lambda t: (1, 2 * t), 0, 1), 6))')]),
    ('Gravity work', '''
        Gravity F = (0, −9.81 · 2) on a 2 kg mass moving from (0, 10) to (5, 0). Print the work (only height change matters).
    ''', 'print(-9.81 * 2 * (0 - 10))', 'F · Δr = −19.62 · (−10).'),
    ('Line integral of a force?', 'The work done along the path: ∫ F · dr.'))

L('Conservative fields', 18, ['m230.conservative'], [
    ('Path independence', '''
        F is **conservative** if F = ∇φ for some potential φ. Then

        ∫_C F · dr = φ(end) − φ(start),

        for **any** path: the Fundamental Theorem for line integrals. Around any closed loop, the work is 0.

        Test in 2D: F = (P, Q) is conservative (on a simply connected region) iff ∂Q/∂x = ∂P/∂y.

        Gravity and electrostatic forces are conservative: that's why potential energy exists.
    ''', 'Two paths, same work', '''
        F = lambda x, y: (2 * x * y, x * x)  ## the gradient of φ = x²y
        def work(path, n=100000):
            W = 0.0
            for i in range(n):
                (x0, y0), (x1, y1) = path(i / n), path((i + 1) / n)
                fx, fy = F((x0 + x1) / 2, (y0 + y1) / 2)
                W += fx * (x1 - x0) + fy * (y1 - y0)
            return W
        print(round(work(lambda t: (t, t)), 6), round(work(lambda t: (t, t ** 3)), 6), 1 * 1)  ## φ(1, 1) − φ(0, 0)
    '''),
    ('Finding the potential', '''
        For F = (2xy, x²): integrate P with respect to x: φ = x²y + g(y). Then φ_y = x² + g′(y) must equal Q = x², so g is constant.

        φ = x²y. Work from (0, 0) to (2, 3) is φ(2, 3) = 12.
    ''', 'Curl test', '''
        h = 1e-6
        P = lambda x, y: 2 * x * y
        Q = lambda x, y: x * x
        x, y = 1.3, -0.7
        print(round((Q(x + h, y) - Q(x - h, y)) / (2 * h), 6), round((P(x, y + h) - P(x, y - h)) / (2 * h), 6))
    ''')],
    [P('Work by F = ∇(x²y) from (0, 0) to (2, 3)', 12, 'φ(2, 3) − φ(0, 0).'),
     P('Work by a conservative field around a closed loop', 0, 'Path independence.'),
     P('Is (−y, x) conservative? Q_x − P_y =', 2, '1 − (−1) ≠ 0, so no.')],
    [('In a conservative field, work depends on...', ['only the endpoints', 'the path taken'], 0, ''),
     ('Why does potential energy exist for gravity?', ['Gravity is conservative', 'Gravity is constant'], 0, '')],
    ('Potential checker', [
        ('Curl test for a 2D field', 'def is_conservative(P, Q, pts, h=1e-6, tol=1e-6):\n    return all(abs((Q(x + h, y) - Q(x - h, y)) / (2 * h) - (P(x, y + h) - P(x, y - h)) / (2 * h)) < tol for x, y in pts)'),
        ('Test (2xy, x²) and (−y, x)', 'pts = [(0.3, 0.4), (1.2, -2.0), (-1.5, 0.7)]\nprint(is_conservative(lambda x, y: 2 * x * y, lambda x, y: x * x, pts), is_conservative(lambda x, y: -y, lambda x, y: x, pts))')]),
    ('Gravitational potential', '''
        Near Earth, gravity on 3 kg is ∇(−29.43·y). Print the work done by gravity moving from height 12 m to 2 m.
    ''', 'phi = lambda y: -3 * 9.81 * y\nprint(round(phi(2) - phi(12), 2))', 'Potential difference.'),
    ('Test for a conservative 2D field?', '∂Q/∂x = ∂P/∂y on a simply connected region.'))

M('m230-m05', {'m230.div-curl': 'divergence and curl', 'm230.green': "Green's theorem", 'm230.stokes-gauss': 'Stokes and the divergence theorem'})

L('Divergence and curl', 18, ['m230.div-curl'], [
    ('Sources and swirls', '''
        For F = (P, Q, R):

        - **div F** = ∇·F = P_x + Q_y + R_z: net outflow per unit volume (sources positive, sinks negative)
        - **curl F** = ∇×F: local rotation; in 2D, the scalar Q_x − P_y

        (x, y) has divergence 2 (spreading out), curl 0. (−y, x) has divergence 0, curl 2 (pure rotation).
    ''', 'Divergence and curl numerically', '''
        h = 1e-6
        def div_curl(P, Q, x, y):
            div = (P(x + h, y) - P(x - h, y)) / (2 * h) + (Q(x, y + h) - Q(x, y - h)) / (2 * h)
            curl = (Q(x + h, y) - Q(x - h, y)) / (2 * h) - (P(x, y + h) - P(x, y - h)) / (2 * h)
            return round(div, 6), round(curl, 6)
        print(div_curl(lambda x, y: x, lambda x, y: y, 0.5, 0.5))
        print(div_curl(lambda x, y: -y, lambda x, y: x, 0.5, 0.5))
    '''),
    ('In physics', '''
        - Incompressible fluid: div v = 0
        - Gauss's law: div E = ρ/ε₀ (charges are sources of electric field)
        - No magnetic monopoles: div B = 0
        - Curl of a gradient is always 0; divergence of a curl is always 0

        Maxwell's equations are written entirely in divergence and curl.
    ''', 'Curl of a gradient vanishes', '''
        import math
        phi = lambda x, y: math.sin(x) * y * y
        h = 1e-4
        P = lambda x, y: (phi(x + h, y) - phi(x - h, y)) / (2 * h)
        Q = lambda x, y: (phi(x, y + h) - phi(x, y - h)) / (2 * h)
        x, y = 0.8, 1.1
        print(round((Q(x + h, y) - Q(x - h, y)) / (2 * h) - (P(x, y + h) - P(x, y - h)) / (2 * h), 5))
    ''')],
    [P('div (x, y)', 2, '1 + 1.'),
     P('2D curl of (−y, x)', 2, '1 − (−1).'),
     P('div (x², y², z²) at (1, 2, 3)', 12, '2x + 2y + 2z.'),
     P('Divergence of the velocity of an incompressible fluid', 0, 'No net outflow anywhere.')],
    [('Positive divergence means...', ['a source (net outflow)', 'rotation'], 0, ''),
     ('curl(∇φ) is always...', ['0', '1'], 0, '')],
    ('Field analyser', [
        ('Divergence and curl on a grid', 'h = 1e-6\nP = lambda x, y: x * x - y\nQ = lambda x, y: x + y * y\ndef dc(x, y):\n    d = (P(x + h, y) - P(x - h, y) + Q(x, y + h) - Q(x, y - h)) / (2 * h)\n    c = (Q(x + h, y) - Q(x - h, y) - P(x, y + h) + P(x, y - h)) / (2 * h)\n    return round(d, 4), round(c, 4)'),
        ('Print at three points', 'for p in [(0, 0), (1, 1), (2, -1)]:\n    print(p, dc(*p))')]),
    ('Divergence', '''
        Print div F at (1, 2) for F = (3x²y, xy²) (exact: 6xy + 2xy).
    ''', 'x, y = 1, 2\nprint(6 * x * y + 2 * x * y)', 'P_x + Q_y.'),
    ('Divergence vs curl?', 'Divergence measures outflow (sources); curl measures rotation.'))

L("Green's theorem", 18, ['m230.green'], [
    ('Boundary equals inside', '''
        For a region D with boundary C (counter-clockwise):

        ∮_C P dx + Q dy = ∬_D (Q_x − P_y) dA.

        Circulation around the edge = total curl inside.

        Special case: area = ½∮(x dy − y dx). That's the **shoelace formula** for polygon area and how planimeters measure maps.
    ''', 'Shoelace formula', '''
        pts = [(0, 0), (4, 0), (4, 3), (1, 5)]
        A = 0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])))
        print(A)
    '''),
    ('Checking both sides', '''
        F = (−y, x) on the unit disc: curl = 2, so ∬ 2 dA = 2π. And the line integral around the circle is 2π (computed earlier). They agree.
    ''', 'Flux form', '''
        import math
        n = 100_000
        dt = 2 * math.pi / n
        flux = 0.0
        for i in range(n):
            t = (i + 0.5) * dt
            x, y = math.cos(t), math.sin(t)
            P, Q = x, y  ## F = (x, y), divergence 2
            flux += (P * math.cos(t) + Q * math.sin(t)) * dt  ## F · outward normal ds
        print(round(flux, 6), round(2 * math.pi, 6))  ## equals ∬ div F dA
    ''')],
    [P('Shoelace area of (0,0), (4,0), (4,3), (1,5)', 14.5, 'Sum of cross products / 2.'),
     P('∮ of (−y, x) around a circle of radius 2 (four decimals)', '8*math.pi', 'curl 2 × area 4π.', tol=0.0001),
     P('Area of triangle (0,0), (6,0), (0,4) by shoelace', 12, '½·6·4.')],
    [("Green's theorem relates a boundary integral to...", ['the curl integrated over the inside', 'the boundary length'], 0, ''),
     ('The shoelace formula is a case of...', ["Green's theorem", 'Fubini'], 0, '')],
    ('Polygon area tool', [
        ('Shoelace', 'def area(pts):\n    return 0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])))'),
        ('A regular hexagon of side 1 (should be 3√3/2)', 'import math\nhexa = [(math.cos(k * math.pi / 3), math.sin(k * math.pi / 3)) for k in range(6)]\nprint(round(area(hexa), 6), round(3 * math.sqrt(3) / 2, 6))')]),
    ('Lot area', '''
        A plot has corners (0,0), (30,0), (36,20), (10,28), (−4,14) in metres. Print its area by the shoelace formula.
    ''', 'pts = [(0, 0), (30, 0), (36, 20), (10, 28), (-4, 14)]\nprint(0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))))', 'Go around in order.'),
    ("Green's theorem?", '∮ P dx + Q dy = ∬ (Q_x − P_y) dA: edge circulation equals total curl inside.'))

L('Stokes and the divergence theorem', 20, ['m230.stokes-gauss'], [
    ('The same idea in 3D', '''
        **Divergence theorem**: flux out of a closed surface = total divergence inside.

        ∯_S F · n dS = ∭_V div F dV.

        **Stokes' theorem**: circulation around a loop = flux of curl through any surface it bounds.

        ∮_C F · dr = ∬_S (curl F) · n dS.

        Together with Green's theorem and the FTC, these say: the total of a derivative inside equals the original on the boundary.
    ''', 'Divergence theorem on a cube', '''
        ## F = (x, y, z): div F = 3, unit cube volume 1 → flux 3
        faces = 0.0
        for axis in range(3):
            faces += 1.0 * 1.0  ## face at coordinate 1: F · n = 1 over area 1
            faces += 0.0  ## face at coordinate 0: F · n = 0
        print(faces, 3 * 1)
    '''),
    ("Gauss's law", '''
        For a point charge, the flux of E through any closed surface around it is q/ε₀, whatever the surface's shape. That follows from the divergence theorem with div E = 0 away from the charge.

        This is how you get E = q/(4πε₀r²) from symmetry alone.
    ''', 'Flux through a sphere is independent of radius', '''
        import math
        k, q = 8.99e9, 1e-9
        for r in (0.1, 1.0, 10.0):
            E = k * q / r ** 2
            print(r, round(E * 4 * math.pi * r * r, 6), round(q / 8.854e-12, 3))
    ''')],
    [P('Flux of (x, y, z) out of the unit cube', 3, 'div 3 × volume 1.'),
     P('Flux of (x, y, z) out of a sphere of radius 2 (two decimals)', '3*4*math.pi*8/3', 'div 3 × 32π/3.', tol=0.01),
     P('Flux of a divergence-free field out of any closed surface', 0, 'Divergence theorem with div F = 0.')],
    [('The divergence theorem relates surface flux to...', ['volume integral of divergence', 'curl on the boundary'], 0, ''),
     ("Gauss's law flux through a closed surface depends on...", ['the enclosed charge', 'the surface shape'], 0, '')],
    ('Numerical flux through a sphere', [
        ('Integrate F · n over a sphere of radius R', 'import math\n\ndef flux(F, R, n=300):\n    s = 0.0\n    dp, dt = math.pi / n, 2 * math.pi / n\n    for i in range(n):\n        p = (i + 0.5) * dp\n        for j in range(n):\n            t = (j + 0.5) * dt\n            nx, ny, nz = math.sin(p) * math.cos(t), math.sin(p) * math.sin(t), math.cos(p)\n            f = F(R * nx, R * ny, R * nz)\n            s += (f[0] * nx + f[1] * ny + f[2] * nz) * R * R * math.sin(p) * dp * dt\n    return s'),
        ('F = (x, y, z) on R = 1: expect 4π', 'print(round(flux(lambda x, y, z: (x, y, z), 1), 4), round(4 * math.pi, 4))')]),
    ('Gauss box', '''
        F = (2x, 0, −z) has divergence 1. Print the flux out of a box 2 × 3 × 4.
    ''', 'print((2 - 1) * 2 * 3 * 4)', 'div F × volume.'),
    ('The big theorems share which idea?', 'The integral of a derivative over a region equals the original quantity on its boundary.'))
