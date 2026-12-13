# MATH300 Differential Equations.

M('m300-m01', {'m300.slope-field': 'differential equations and slope fields', 'm300.separable': 'separable equations', 'm300.linear-first': 'first-order linear equations'})

L('What a differential equation is', 18, ['m300.slope-field'], [
    ('Equations for rates', '''
        A differential equation relates a function to its derivatives: dy/dt = f(t, y). Its solution is a **function**, not a number.

        Most physical laws are differential equations: Newton's second law, cooling, circuits, population growth.

        A **slope field** draws the slope f(t, y) at grid points; solutions follow the arrows. An **initial condition** y(0) = y₀ picks one solution curve.
    ''', 'A slope field as numbers', '''
        f = lambda t, y: y - t  ## dy/dt = y − t
        for y in (2, 1, 0, -1):
            print(y, [f(t, y) for t in (0, 1, 2, 3)])
    '''),
    ('Checking a solution', '''
        To verify y(t) solves an equation, substitute it in. For dy/dt = y − t, try y = t + 1 + Ce^t: dy/dt = 1 + Ce^t and y − t = 1 + Ce^t. ✓

        Order = highest derivative. Linear = y and its derivatives appear only to the first power, not multiplied together.
    ''', 'Numerical check of a solution', '''
        import math
        C = 2.0
        y = lambda t: t + 1 + C * math.exp(t)
        h = 1e-6
        t = 0.7
        print(round((y(t + h) - y(t - h)) / (2 * h), 6), round(y(t) - t, 6))
    ''')],
    [P('Slope of dy/dt = y − t at (t, y) = (2, 5)', 3, '5 − 2.'),
     P('Order of y″ + 3y′ + y = 0', 2, 'Highest derivative.'),
     P('C so that y = t + 1 + Ce^t has y(0) = 3', 2, '1 + C = 3.')],
    [('A solution of a differential equation is...', ['a function', 'a number'], 0, ''),
     ('Is y″ + y² = 0 linear?', ['No, y is squared', 'Yes'], 0, '')],
    ('Slope-field walker', [
        ('Follow the arrows from an initial point', 'f = lambda t, y: y - t\nt, y, dt = 0.0, 1.5, 0.001'),
        ('Value at t = 1 vs exact (C = 0.5)', 'import math\nwhile t < 1 - 1e-12:\n    y += f(t, y) * dt\n    t += dt\nprint(round(y, 3), round(1 + 1 + 0.5 * math.e, 3))')]),
    ('Verify a solution', '''
        Check y = e^{−2t} solves y′ = −2y: print the numeric derivative and −2y at t = 0.5, rounded to 6 decimals.
    ''', 'import math\ny = lambda t: math.exp(-2 * t)\nh = 1e-6\nprint(round((y(0.5 + h) - y(0.5 - h)) / (2 * h), 6), round(-2 * y(0.5), 6))', 'Central difference.'),
    ('How do you verify a solution?', 'Substitute it into the equation and check both sides agree.'))

L('Separable equations', 20, ['m300.separable'], [
    ('Separate and integrate', '''
        If dy/dt = g(t)h(y), move all y to one side: ∫ dy/h(y) = ∫ g(t) dt.

        dy/dt = ky → ∫dy/y = ∫k dt → ln|y| = kt + C → **y = y₀e^{kt}**.

        Logistic growth dy/dt = ry(1 − y/K) separates with partial fractions: y = K/(1 + Ae^{−rt}). Growth slows as y approaches the capacity K.
    ''', 'Logistic curve', '''
        import math
        K, r, y0 = 1000.0, 0.5, 10.0
        A = (K - y0) / y0
        print([round(K / (1 + A * math.exp(-r * t)), 1) for t in (0, 5, 10, 15, 20)])
    '''),
    ("Newton's law of cooling", '''
        dT/dt = −k(T − T_env). Separate: T = T_env + (T₀ − T_env)e^{−kt}.

        Forensics, food safety and electronics thermal models use it. Two readings find k.
    ''', 'Finding k from two readings', '''
        import math
        T_env, T0, T1, t1 = 20.0, 90.0, 60.0, 10.0
        k = -math.log((T1 - T_env) / (T0 - T_env)) / t1
        print(round(k, 5), round(T_env + (T0 - T_env) * math.exp(-k * 30), 2))  ## temperature at t = 30
    ''')],
    [P('y(3) for y′ = 0.2y, y(0) = 50 (two decimals)', '50*math.exp(0.6)', 'y₀e^{kt}.', tol=0.005),
     P('Logistic limit as t → ∞ with K = 1000', 1000, 'Approaches K.'),
     P('k (five decimals) for cooling 90 → 60 in 10 min at 20 ambient', '-math.log(40/70)/10', 'ln ratio / t.', tol=0.00001),
     P('Time (two decimals) for y′ = 0.1y to double', 'math.log(2)/0.1', 'ln 2/k.', tol=0.005)],
    [('Separation requires dy/dt to factor as...', ['g(t)·h(y)', 'g(t) + h(y)'], 0, ''),
     ('Logistic growth is fastest at...', ['y = K/2', 'y = K'], 0, 'Inflection point.')],
    ('Epidemic model', [
        ('Logistic spread fitted to a capacity of 10,000 and rate 0.3/day', 'import math\nK, r, y0 = 10000.0, 0.3, 5.0\ny = lambda t: K / (1 + (K - y0) / y0 * math.exp(-r * t))'),
        ('Day the count first exceeds half the capacity', 'print(next(t for t in range(200) if y(t) > K / 2))')]),
    ('Drug clearance', '''
        A drug decays by dC/dt = −0.173C (per hour) from 80 mg/L. Print the concentration after 8 hours, rounded to 2 decimals.
    ''', 'import math\nprint(round(80 * math.exp(-0.173 * 8), 2))', 'C₀e^{−kt}.'),
    ('How do you solve a separable equation?', 'Put all y terms on one side, all t terms on the other, and integrate both.'))

L('First-order linear equations', 20, ['m300.linear-first'], [
    ('The integrating factor', '''
        y′ + p(t)y = q(t). Multiply by μ = e^{∫p dt}: the left side becomes (μy)′, then integrate:

        y = (1/μ)(∫μq dt + C).

        Example: y′ + 2y = 4 → μ = e^{2t} → (e^{2t}y)′ = 4e^{2t} → y = 2 + Ce^{−2t}. The solution approaches the steady state 2.
    ''', 'Approach to steady state', '''
        import math
        C = -2.0  ## y(0) = 0
        print([round(2 + C * math.exp(-2 * t), 4) for t in (0, 0.5, 1, 2, 4)])
    '''),
    ('Mixing tanks', '''
        A tank of 100 L water; brine with 0.2 kg/L salt flows in at 5 L/min, mixed solution flows out at 5 L/min. Salt S(t):

        S′ = 5(0.2) − 5S/100 = 1 − 0.05S → S = 20(1 − e^{−0.05t}).

        Input − output models like this describe pollution, drug dosing and chemical reactors.
    ''', 'Salt over time', '''
        import math
        print([round(20 * (1 - math.exp(-0.05 * t)), 3) for t in (0, 10, 30, 60, 120)])
    ''')],
    [P('Steady state of y′ + 2y = 4', 2, 'Set y′ = 0.'),
     P('Salt (kg) in the tank in the long run', 20, '100 L × 0.2 kg/L.', unit='kg'),
     P('Salt (kg, three decimals) after 20 minutes', '20*(1-math.exp(-1))', '20(1 − e^{−1}).', tol=0.0005, unit='kg'),
     P('Integrating factor exponent for y′ + 3y = t', 3, 'μ = e^{3t}.')],
    [('The integrating factor turns the left side into...', ['(μy)′', 'μ′y'], 0, ''),
     ('As t → ∞ the solution of y′ + 2y = 4 tends to...', ['2', '0'], 0, '')],
    ('Numerical vs exact', [
        ('Step S′ = 1 − 0.05S from 0', 'S, t, dt = 0.0, 0.0, 0.01\nwhile t < 30 - 1e-9:\n    S += (1 - 0.05 * S) * dt\n    t += dt'),
        ('Compare at t = 30', 'import math\nprint(round(S, 3), round(20 * (1 - math.exp(-1.5)), 3))')]),
    ('RC charging', '''
        V′ + V/(RC) = V_in/(RC) with RC = 0.5 s, V_in = 9 V, V(0) = 0. Print V(1) rounded to 4 decimals.
    ''', 'import math\nprint(round(9 * (1 - math.exp(-1 / 0.5)), 4))', 'V = V_in(1 − e^{−t/RC}).'),
    ('Integrating factor?', 'μ = e^{∫p dt}, which makes y′ + py into the derivative of μy.'))

M('m300-m02', {'m300.euler': "Euler's method and error", 'm300.equilibria': 'equilibria and stability', 'm300.modelling': 'modelling with differential equations'})

L("Euler's method", 18, ['m300.euler'], [
    ('Step along the slope', '''
        y_{n+1} = y_n + h f(t_n, y_n).

        Error per step ~h², total error ~h: halving h halves the error (first-order). Simple but slow to converge; RK4 (MATH310) is fourth-order.

        Euler can also be **unstable**: for y′ = −ky it blows up if h > 2/k.
    ''', 'Error halves when h halves', '''
        import math
        def euler(h):
            y, t = 1.0, 0.0
            while t < 1 - 1e-12:
                y += h * y
                t += h
            return y
        for h in (0.1, 0.05, 0.025):
            print(h, round(abs(euler(h) - math.e), 5))
    '''),
    ('Stiffness', '''
        For y′ = −50y with h = 0.05 (> 2/50), Euler oscillates and explodes although the true solution decays to 0 smoothly. Fast-decaying modes force tiny steps: such equations are "stiff" and need implicit methods.
    ''', 'Unstable Euler', '''
        for h in (0.01, 0.05):
            y = 1.0
            for _ in range(10):
                y += h * (-50 * y)
            print(h, round(y, 4))
    ''')],
    [P('One Euler step for y′ = y from y = 1 with h = 0.1', 1.1, '1 + 0.1·1.'),
     P('Stability limit h for y′ = −50y', 0.04, '2/k.'),
     P('Error factor when h halves (Euler)', 0.5, 'First order.')],
    [("Euler's method is...", ['first-order accurate', 'fourth-order accurate'], 0, ''),
     ('Euler on y′ = −ky with h > 2/k...', ['blows up', 'is more accurate'], 0, '')],
    ('Euler solver', [
        ('General Euler for a system written as a function', 'def euler(f, y, t0, t1, h):\n    t = t0\n    while t < t1 - 1e-12:\n        y = [yi + h * di for yi, di in zip(y, f(t, y))]\n        t += h\n    return y'),
        ('Solve y″ = −y as a system from (1, 0) to t = π', 'import math\nprint([round(v, 3) for v in euler(lambda t, s: [s[1], -s[0]], [1.0, 0.0], 0, math.pi, 0.001)])')]),
    ('Euler table', '''
        Use Euler with h = 0.25 on y′ = t − y, y(0) = 1, for 4 steps. Print y(1) rounded to 5 decimals.
    ''', 'y, t = 1.0, 0.0\nfor _ in range(4):\n    y += 0.25 * (t - y)\n    t += 0.25\nprint(round(y, 5))', 'y_{n+1} = y_n + h(t_n − y_n).'),
    ("Euler's method?", 'y_{n+1} = y_n + h f(t_n, y_n); error ∝ h, unstable for large h on decaying problems.'))

L('Equilibria and stability', 18, ['m300.equilibria'], [
    ('Where nothing changes', '''
        For autonomous y′ = f(y), **equilibria** are the y* with f(y*) = 0.

        Stable if nearby solutions return (f′(y*) < 0); unstable if they move away (f′(y*) > 0).

        Logistic y′ = ry(1 − y/K): y = 0 unstable, y = K stable. A phase line shows arrows between equilibria.
    ''', 'Classifying equilibria', '''
        r, K = 0.5, 100.0
        f = lambda y: r * y * (1 - y / K)
        fp = lambda y: r * (1 - 2 * y / K)
        for ys in (0.0, K):
            print(ys, f(ys), "stable" if fp(ys) < 0 else "unstable")
    '''),
    ('Harvesting', '''
        Fishing at a constant rate H: y′ = ry(1 − y/K) − H. The equilibria move closer; beyond H = rK/4 they vanish and the population collapses. A small change in a parameter causing a sudden qualitative change is a **bifurcation**.
    ''', 'Critical harvest', '''
        r, K = 0.5, 100.0
        print(r * K / 4)
        for H in (5, 10, 12.5, 13):
            disc = 1 - 4 * H / (r * K)
            print(H, "two equilibria" if disc > 0 else "one" if disc == 0 else "collapse")
    ''')],
    [P('Stable equilibrium of y′ = 0.5y(1 − y/100)', 100, 'f′(K) < 0.'),
     P('Equilibrium of y′ = 3 − 0.5y', 6, '3 − 0.5y = 0.'),
     P('Maximum sustainable harvest rK/4 for r = 0.5, K = 100', 12.5, '0.5 × 100 / 4.')],
    [("f′(y*) < 0 means the equilibrium is...", ['stable', 'unstable'], 0, ''),
     ('A bifurcation is...', ['a sudden qualitative change as a parameter varies', 'a numerical error'], 0, '')],
    ('Phase-line explorer', [
        ('Equilibria of y′ = y³ − 4y by sign changes', 'f = lambda y: y ** 3 - 4 * y\nys = [k / 100 for k in range(-300, 301)]\neq = [round(a, 2) for a, b in zip(ys, ys[1:]) if f(a) == 0 or f(a) * f(b) < 0]'),
        ('Classify each', 'h = 1e-6\nfor e in sorted(set(round(v) for v in eq)):\n    d = (f(e + h) - f(e - h)) / (2 * h)\n    print(e, "stable" if d < 0 else "unstable")')]),
    ('Equilibrium temperature', '''
        A heated plate obeys T′ = 2 − 0.05(T − 20). Print its equilibrium temperature.
    ''', 'print(20 + 2 / 0.05)', 'Set T′ = 0.'),
    ('Stable equilibrium?', 'A y* with f(y*) = 0 and f′(y*) < 0: nearby solutions return to it.'))

L('Modelling', 20, ['m300.modelling'], [
    ('From a situation to an equation', '''
        1. Identify the quantity and its rate of change
        2. Write rate = (rate in) − (rate out), or force balance
        3. State assumptions (well-mixed, constant parameters…)
        4. Solve analytically or numerically
        5. Check units, limiting cases, and against data

        A model is a tool with a range of validity, not the truth.
    ''', 'A leaking tank', '''
        import math
        A, a, g = 1.0, 0.001, 9.81
        h, t, dt = 2.0, 0.0, 0.1
        while h > 0:
            h -= a / A * math.sqrt(2 * g * max(h, 0)) * dt  ## Torricelli outflow
            t += dt
        print(round(t / 60, 2), round(A / a * math.sqrt(2 * 2.0 / g) / 60, 2))  ## simulated vs exact empty time (min)
    '''),
    ('Checking a model', '''
        - Units consistent on both sides?
        - Limiting cases sensible (no inflow → decay; infinite time → steady state)?
        - Does it match measurements? If not, which assumption failed?

        A falling object: y″ = −g − (c/m)y′|y′| fits a skydiver far better than y″ = −g.
    ''', 'Two models vs a measured fall', '''
        import math
        data = [(1, 4.8), (2, 18.5), (3, 38.0), (4, 60.2)]  ## (s, m) fallen
        def fall(t, k):
            if k == 0:
                return 0.5 * 9.81 * t * t
            vt = math.sqrt(9.81 / k)
            return vt * vt / 9.81 * math.log(math.cosh(9.81 * t / vt))
        for k in (0, 0.004):
            print(k, round(sum((fall(t, k) - d) ** 2 for t, d in data), 2))  ## squared error
    ''')],
    [P('Empty time (s, one decimal) of a 1 m² tank, 0.001 m² hole, 2 m deep', '1000*math.sqrt(2*2/9.81)', '(A/a)√(2h₀/g).', tol=0.05, unit='s'),
     P('Steady state of S′ = 2 − 0.1S', 20, 'Rate in = rate out.'),
     P('Fall distance (m, two decimals) in 3 s with no drag', '0.5*9.81*9', '½gt².', tol=0.005, unit='m')],
    [('A model is best thought of as...', ['a tool with a range of validity', 'exact truth'], 0, ''),
     ('Which check catches a missing factor of g?', ['Units', 'A longer simulation'], 0, '')],
    ('Caffeine model', [
        ('Two coffees: dose at t = 0 and t = 4 h, half-life 5 h', 'import math\nk = math.log(2) / 5\ndoses = [(0, 95), (4, 95)]\nC = lambda t: sum(d * math.exp(-k * (t - t0)) for t0, d in doses if t >= t0)'),
        ('Caffeine (mg) at bedtime, 14 hours after the first cup', 'print(round(C(14), 1))')]),
    ('Savings model', '''
        A balance grows at 5%/yr continuously with $2000/yr added continuously: B′ = 0.05B + 2000, B(0) = 0. Print B(10) rounded to 2 decimals (B = 40000(e^{0.05t} − 1)).
    ''', 'import math\nprint(round(40000 * (math.exp(0.5) - 1), 2))', 'Linear equation, steady-state style.'),
    ('Modelling checklist?', 'Rates in minus out, stated assumptions, solve, then check units, limits and data.'))

M('m300-m03', {'m300.second-order': 'second-order linear equations', 'm300.damping': 'damped oscillation', 'm300.forced': 'forced oscillation and resonance'})

L('Second-order linear equations', 20, ['m300.second-order'], [
    ('The characteristic equation', '''
        ay″ + by′ + cy = 0. Try y = e^{rt}: ar² + br + c = 0.

        - Two real roots r₁, r₂: y = C₁e^{r₁t} + C₂e^{r₂t}
        - Repeated root r: y = (C₁ + C₂t)e^{rt}
        - Complex roots α ± βi: y = e^{αt}(C₁ cos βt + C₂ sin βt)

        Two initial conditions (y(0), y′(0)) fix C₁, C₂.
    ''', 'Roots decide the shape', '''
        import cmath
        for a, b, c in [(1, 3, 2), (1, 2, 1), (1, 2, 5)]:
            d = cmath.sqrt(b * b - 4 * a * c)
            print((a, b, c), (-b + d) / (2 * a), (-b - d) / (2 * a))
    '''),
    ('Simple harmonic motion', '''
        y″ + ω²y = 0 → roots ±iω → y = A cos ωt + B sin ωt. A mass on a spring: ω = √(k/m).

        Write it as R cos(ωt − φ): amplitude R = √(A² + B²).
    ''', 'Fitting initial conditions', '''
        import math
        w = 3.0
        y0, v0 = 2.0, 6.0
        A, B = y0, v0 / w
        print(A, B, round(math.hypot(A, B), 4))  ## amplitude
    ''')],
    [P('Larger root of r² + 3r + 2 = 0', -1, '(r + 1)(r + 2).', eq='x*x+3*x+2 == 0'),
     P('Oscillation frequency β for y″ + 2y′ + 5y = 0', 2, 'Roots −1 ± 2i.'),
     P('Amplitude for y″ + 9y = 0, y(0) = 2, y′(0) = 6 (four decimals)', 'math.hypot(2,2)', '√(A² + B²) with B = 6/3.', tol=0.0001),
     P('ω for k = 200 N/m, m = 2 kg', 10, '√(k/m).', unit='rad/s')],
    [('Complex roots α ± βi mean...', ['oscillation with growth or decay', 'no oscillation'], 0, ''),
     ('How many initial conditions does a second-order equation need?', ['2', '1'], 0, '')],
    ('Solution builder', [
        ('General solution evaluator for real distinct roots', 'import math\ndef solution(r1, r2, y0, v0):\n    C2 = (v0 - r1 * y0) / (r2 - r1)\n    C1 = y0 - C2\n    return lambda t: C1 * math.exp(r1 * t) + C2 * math.exp(r2 * t)'),
        ('y″ + 3y′ + 2y = 0 with y(0) = 1, y′(0) = 0', 'y = solution(-1, -2, 1, 0)\nprint([round(y(t), 4) for t in (0, 1, 2, 4)])')]),
    ('Spring solution', '''
        y″ + 16y = 0, y(0) = 0.1, y′(0) = 0. Print y(0.5) rounded to 6 decimals.
    ''', 'import math\nprint(round(0.1 * math.cos(4 * 0.5), 6))', 'y = 0.1 cos 4t.'),
    ('Characteristic equation?', 'Substitute e^{rt} into ay″ + by′ + cy = 0 to get ar² + br + c = 0.'))

L('Damped oscillation', 18, ['m300.damping'], [
    ('Three regimes', '''
        my″ + cy′ + ky = 0. Damping ratio **ζ = c/(2√(km))**.

        - ζ < 1 underdamped: oscillates while decaying
        - ζ = 1 critically damped: fastest return, no overshoot
        - ζ > 1 overdamped: slow return

        Car suspensions aim for ζ ≈ 0.2–0.4 (comfort), door closers near 1, measuring instruments ~0.7.
    ''', 'Same spring, three dampers', '''
        import math
        m, k = 1.0, 25.0
        for c in (2.0, 10.0, 30.0):
            print(c, round(c / (2 * math.sqrt(k * m)), 3))
    '''),
    ('Measuring damping', '''
        For light damping, successive peaks shrink by a constant ratio. The **logarithmic decrement** δ = ln(x₁/x₂) gives ζ ≈ δ/(2π).

        Tap a structure, record the ringing, and you can read its damping.
    ''', 'Damping from a recording', '''
        import math
        peaks = [10.0, 7.3, 5.33, 3.89]
        d = sum(math.log(a / b) for a, b in zip(peaks, peaks[1:])) / 3
        print(round(d, 4), round(d / (2 * math.pi), 4))
    ''')],
    [P('ζ for m = 1, k = 25, c = 10', 1, 'c/(2√(km)).'),
     P('c for critical damping, m = 2, k = 50', 20, '2√(km).'),
     P('ζ (four decimals) from δ = 0.314', '0.314/(2*math.pi)', 'δ/2π.', tol=0.0001)],
    [('Fastest return without overshoot?', ['ζ = 1', 'ζ = 0.2'], 0, ''),
     ('Logarithmic decrement measures...', ['damping', 'frequency'], 0, '')],
    ('Damped simulation', [
        ('Simulate my″ + cy′ + ky = 0', 'def run(c, m=1.0, k=25.0, dt=1e-4, T=3.0):\n    y, v, t, peak_over = 1.0, 0.0, 0.0, 0.0\n    while t < T:\n        v += (-c * v - k * y) / m * dt\n        y += v * dt\n        t += dt\n        peak_over = min(peak_over, y)\n    return round(y, 4), round(-peak_over, 4)'),
        ('Final value and overshoot for three dampers', 'for c in (2.0, 10.0, 30.0):\n    print(c, run(c))')]),
    ('Suspension', '''
        A 300 kg quarter-car on a 30000 N/m spring. Print the damper c (N·s/m) for ζ = 0.3, rounded to 1 decimal.
    ''', 'import math\nprint(round(0.3 * 2 * math.sqrt(30000 * 300), 1))', 'c = 2ζ√(km).'),
    ('Damping ratio?', 'ζ = c/(2√(km)); below 1 oscillates, 1 is critical, above 1 is sluggish.'))

L('Forced oscillation and resonance', 22, ['m300.forced'], [
    ('Driving an oscillator', '''
        my″ + cy′ + ky = F₀ cos ωt. After transients die, the system oscillates at the **driving** frequency with amplitude

        X = F₀ / √((k − mω²)² + (cω)²).

        Near ω₀ = √(k/m), X peaks: **resonance**. Light damping means a tall, sharp peak; at exactly ω₀ with no damping, the amplitude grows without bound.
    ''', 'Amplitude vs driving frequency', '''
        import math
        m, k, F0 = 1.0, 100.0, 1.0
        for c in (0.5, 4.0):
            print(c, [round(F0 / math.sqrt((k - m * w * w) ** 2 + (c * w) ** 2), 4) for w in (5, 9, 10, 11, 15)])
    '''),
    ('Living with resonance', '''
        - Avoid it: keep operating frequencies away from natural ones (machine mounts, rotating shafts)
        - Damp it: tuned mass dampers in skyscrapers
        - Use it: radio tuning, MRI, musical instruments, energy harvesters

        **Transmissibility** for vibration isolation: mounts only isolate when ω > √2·ω₀, so isolators are made soft.
    ''', 'Isolation needs soft mounts', '''
        import math
        zeta = 0.05
        for r in (0.5, 1.0, 1.41, 3.0):  ## r = ω/ω₀
            T = math.sqrt((1 + (2 * zeta * r) ** 2) / ((1 - r * r) ** 2 + (2 * zeta * r) ** 2))
            print(r, round(T, 3))
    ''')],
    [P('Natural frequency ω₀ for m = 1, k = 100', 10, '√(k/m).', unit='rad/s'),
     P('Amplitude at resonance: F₀ = 1, c = 0.5, ω = 10', 0.2, 'F₀/(cω).'),
     P('Static deflection F₀/k for F₀ = 1, k = 100', 0.01, 'ω → 0.'),
     P('Isolation starts above r = ω/ω₀ = (four decimals)', 'math.sqrt(2)', '√2.', tol=0.0001)],
    [('At steady state, a forced oscillator moves at...', ['the driving frequency', 'its natural frequency'], 0, ''),
     ('Vibration isolators are made soft so that...', ['ω₀ is well below the forcing', 'they look better'], 0, '')],
    ('Resonance sweep', [
        ('Simulate the forced response and measure the late amplitude', 'import math\ndef amp(w, m=1.0, c=1.0, k=100.0, dt=1e-3):\n    y, v, t, big = 0.0, 0.0, 0.0, 0.0\n    while t < 40:\n        v += (math.cos(w * t) - c * v - k * y) / m * dt\n        y += v * dt\n        t += dt\n        if t > 30:\n            big = max(big, abs(y))\n    return big'),
        ('Simulated vs formula at three frequencies', 'for w in (5.0, 10.0, 15.0):\n    exact = 1 / math.sqrt((100 - w * w) ** 2 + (w) ** 2)\n    print(w, round(amp(w), 4), round(exact, 4))')]),
    ('Peak frequency', '''
        For m = 2, k = 800, c = 8, the amplitude peak is at ω = √(k/m − c²/(2m²)). Print it rounded to 4 decimals.
    ''', 'import math\nprint(round(math.sqrt(800 / 2 - 64 / 8), 4))', 'Slightly below ω₀ = 20.'),
    ('Resonance?', 'Large response when the driving frequency is near the natural frequency √(k/m), limited by damping.'))

M('m300-m04', {'m300.systems': 'systems of differential equations', 'm300.laplace': 'Laplace transforms', 'm300.laplace-solve': 'solving equations with Laplace transforms'})

L('Systems of ODEs', 20, ['m300.systems'], [
    ('Coupled rates', '''
        Many problems couple several quantities: x′ = Ax for a vector x.

        - Eigenvalues of A decide behaviour: all real parts negative → decays to 0 (stable); any positive → grows
        - Complex eigenvalues → spiralling

        Any higher-order equation becomes a first-order system: y″ = f becomes (y, v)′ = (v, f). That's how numerical solvers handle everything.
    ''', 'Predator and prey', '''
        a, b, c, d = 1.0, 0.1, 1.5, 0.075  ## Lotka-Volterra
        x, y, dt = 10.0, 5.0, 0.001
        out = []
        for k in range(20000):
            x, y = x + (a * x - b * x * y) * dt, y + (-c * y + d * x * y) * dt
            if k % 4000 == 0:
                out.append((round(x, 1), round(y, 1)))
        print(out)
    '''),
    ('Stability from eigenvalues', '''
        For a 2×2 system: trace T and determinant D. Stable when **T < 0 and D > 0**. Spiral when T² < 4D.

        Linearising a nonlinear system at an equilibrium (Jacobian) tells you its local behaviour.
    ''', 'Classify a few systems', '''
        def classify(a, b, c, d):
            T, D = a + d, a * d - b * c
            kind = "saddle" if D < 0 else "spiral" if T * T < 4 * D else "node"
            return kind, "stable" if T < 0 and D > 0 else "unstable"
        for A in [(-1, 2, -2, -1), (1, 0, 0, -2), (-3, 1, 1, -3)]:
            print(A, classify(*A))
    ''')],
    [P('Trace of [[−1, 2], [−2, −1]]', -2, 'Sum of the diagonal.'),
     P('Determinant of the same matrix', 5, '1 + 4.'),
     P('Prey equilibrium x* = c/d for c = 1.5, d = 0.075', 20, 'y′ = 0.'),
     P('Predator equilibrium y* = a/b for a = 1, b = 0.1', 10, 'x′ = 0.')],
    [('A 2×2 linear system is stable when...', ['T < 0 and D > 0', 'D < 0'], 0, ''),
     ('y″ = f(y, y′) becomes a system by...', ['introducing v = y′', 'integrating twice'], 0, '')],
    ('Two-tank cascade', [
        ('Tank 1 drains into tank 2, which drains out', 'k1, k2 = 0.5, 0.2\nx, y, dt, t = 10.0, 0.0, 0.001, 0.0\npeak = (0.0, 0.0)'),
        ('When is tank 2 fullest?', 'while t < 20:\n    x, y = x - k1 * x * dt, y + (k1 * x - k2 * y) * dt\n    t += dt\n    if y > peak[1]:\n        peak = (round(t, 2), round(y, 3))\nprint(peak)')]),
    ('Stability check', '''
        For x′ = −2x + y, y′ = x − 2y print the trace, determinant and whether it is stable.
    ''', 'T, D = -4, 4 - 1\nprint(T, D, T < 0 and D > 0)', 'A = [[−2, 1], [1, −2]].'),
    ('When is x′ = Ax stable?', 'When all eigenvalues have negative real part (for 2×2: trace < 0, det > 0).'))

L('Laplace transforms', 20, ['m300.laplace'], [
    ('Turning calculus into algebra', '''
        L{f}(s) = ∫₀^∞ e^{−st} f(t) dt.

        Key pairs: L{1} = 1/s, L{e^{at}} = 1/(s − a), L{sin ωt} = ω/(s² + ω²), L{cos ωt} = s/(s² + ω²), L{t} = 1/s².

        And the magic: **L{f′} = sF(s) − f(0)**. Derivatives become multiplication by s; differential equations become algebra.
    ''', 'Checking a transform numerically', '''
        import math
        s, a = 2.0, -1.0
        n, T = 200_000, 40.0
        dt = T / n
        num = sum(math.exp(-s * (i + 0.5) * dt) * math.exp(a * (i + 0.5) * dt) for i in range(n)) * dt
        print(round(num, 6), round(1 / (s - a), 6))
    '''),
    ('Transfer functions', '''
        For a system with zero initial conditions, output Y(s) = G(s) U(s). G(s) is the **transfer function**: an RC low-pass is 1/(RCs + 1); a mass-spring-damper 1/(ms² + cs + k).

        Poles (roots of the denominator) are the system's natural modes: their real parts set decay rates, imaginary parts oscillation frequencies.
    ''', 'Poles of a mass-spring-damper', '''
        import cmath
        m, c, k = 1.0, 2.0, 26.0
        d = cmath.sqrt(c * c - 4 * m * k)
        print((-c + d) / (2 * m), (-c - d) / (2 * m))  ## decay rate 1, oscillation 5 rad/s
    ''')],
    [P('L{e^{3t}} at s = 5', 0.5, '1/(s − 3).'),
     P('L{sin 2t} at s = 0 (as a number)', 0.5, '2/(0 + 4).'),
     P('L{t} at s = 2', 0.25, '1/s².'),
     P('Imaginary part of the poles of s² + 2s + 26', 5, 'Roots −1 ± 5i.')],
    [('L{f′} =', ['sF(s) − f(0)', 'F(s)/s'], 0, ''),
     ('Poles with negative real parts mean...', ['decaying modes', 'growing modes'], 0, '')],
    ('Transform table checker', [
        ('Numerical Laplace transform', 'import math\ndef laplace(f, s, T=60.0, n=200000):\n    dt = T / n\n    return sum(math.exp(-s * (i + 0.5) * dt) * f((i + 0.5) * dt) for i in range(n)) * dt'),
        ('Check sin, cos and t at s = 3', 'print(round(laplace(lambda t: math.sin(2 * t), 3), 5), round(2 / 13, 5))\nprint(round(laplace(lambda t: math.cos(2 * t), 3), 5), round(3 / 13, 5))\nprint(round(laplace(lambda t: t, 3), 5), round(1 / 9, 5))')]),
    ('Transfer function value', '''
        For G(s) = 1/(0.5s + 1), print |G(jω)| at ω = 2 rad/s, rounded to 4 decimals.
    ''', 'print(round(abs(1 / (0.5 * 2j + 1)), 4))', 'Substitute s = jω.'),
    ('Why use Laplace transforms?', 'They turn derivatives into multiplication by s, so differential equations become algebra.'))

L('Solving with Laplace transforms', 20, ['m300.laplace-solve'], [
    ('Transform, solve, invert', '''
        y′ + 2y = 4, y(0) = 0:

        sY − 0 + 2Y = 4/s → Y = 4/(s(s + 2)) = 2/s − 2/(s + 2) (partial fractions) → **y = 2 − 2e^{−2t}**.

        Initial conditions are built in, and step or switched inputs are easy: that's why control and circuit engineers use this method.
    ''', 'Check the solution against a simulation', '''
        import math
        y, t, dt = 0.0, 0.0, 1e-4
        while t < 1:
            y += (4 - 2 * y) * dt
            t += dt
        print(round(y, 4), round(2 - 2 * math.exp(-2), 4))
    '''),
    ('Second-order example', '''
        y″ + 3y′ + 2y = 0, y(0) = 1, y′(0) = 0:

        (s²Y − s) + 3(sY − 1) + 2Y = 0 → Y = (s + 3)/((s + 1)(s + 2)) = 2/(s + 1) − 1/(s + 2) → **y = 2e^{−t} − e^{−2t}**.

        The **final value theorem**: lim_{t→∞} y(t) = lim_{s→0} sY(s), useful for steady-state error in control systems.
    ''', 'Final value theorem', '''
        s = 1e-9
        Y = lambda s: 4 / (s * (s + 2))
        print(round(s * Y(s), 6))  ## y(∞) = 2
    ''')],
    [P('y(∞) for y′ + 2y = 4', 2, 'Final value theorem.'),
     P('y(1) (four decimals) for y = 2e^{−t} − e^{−2t}', '2*math.exp(-1)-math.exp(-2)', 'Substitute.', tol=0.0001),
     P('Partial-fraction coefficient A in 4/(s(s + 2)) = A/s + B/(s + 2)', 2, 'Cover-up at s = 0.')],
    [('Initial conditions in the Laplace method are...', ['built into the transformed equation', 'applied at the end'], 0, ''),
     ('Final value theorem: y(∞) =', ['lim_{s→0} sY(s)', 'Y(0)'], 0, '')],
    ('Step response by partial fractions', [
        ('First-order system G = 1/(τs + 1) with a unit step: Y = 1/(s(τs + 1))', 'import math\ntau = 0.5\ny = lambda t: 1 - math.exp(-t / tau)'),
        ('Compare with a simulation at t = 1', 'v, t, dt = 0.0, 0.0, 1e-4\nwhile t < 1:\n    v += (1 - v) / tau * dt\n    t += dt\nprint(round(v, 4), round(y(1), 4))')]),
    ('Inverse transform', '''
        Y(s) = 3/(s + 4) + 1/s. Print y(0.5) rounded to 6 decimals.
    ''', 'import math\nprint(round(3 * math.exp(-2) + 1, 6))', 'y = 3e^{−4t} + 1.'),
    ('Laplace method steps?', 'Transform the equation (with initial conditions), solve for Y(s), split by partial fractions, invert.'))

M('m300-m05', {'m300.heat-eq': 'the heat equation', 'm300.wave-eq': 'the wave equation', 'm300.numeric-pde': 'numerical PDE solutions'})

L('The heat equation', 20, ['m300.heat-eq'], [
    ('Diffusion of temperature', '''
        u_t = α u_xx: the temperature changes where the profile is curved. Hot spots (concave down) cool; cold spots warm.

        On a rod of length L with ends held at 0, separation of variables gives modes sin(nπx/L)e^{−α(nπ/L)²t}. Higher modes (sharper wiggles) decay much faster, so profiles smooth out quickly.
    ''', 'Mode decay rates', '''
        import math
        alpha, L = 1e-4, 1.0
        for n in (1, 2, 5, 10):
            rate = alpha * (n * math.pi / L) ** 2
            print(n, f"{rate:.3e}", round(1 / rate))  ## per second, and time constant in seconds
    '''),
    ('Steady state', '''
        As t → ∞, u_t = 0 so u_xx = 0: a straight line between the boundary temperatures. With a heat source, u_xx = −q/k gives a parabola.
    ''', 'Steady profile with an internal source', '''
        L, q, k = 1.0, 1000.0, 50.0
        u = lambda x: q / (2 * k) * x * (L - x)  ## ends at 0
        print([round(u(x / 4), 3) for x in range(5)])
    ''')],
    [P('Decay rate ratio of mode 3 to mode 1', 9, 'n².'),
     P('Steady temperature at the middle of a rod with ends 0 and 100', 50, 'Linear.'),
     P('Peak steady temperature q L²/(8k) for q = 1000, L = 1, k = 50', 2.5, 'Parabola vertex.')],
    [('Under the heat equation, sharp features...', ['decay fastest', 'grow'], 0, ''),
     ('Steady state without sources is...', ['linear', 'sinusoidal'], 0, '')],
    ('Fourier solution', [
        ('Initial profile u(x, 0) = 1 on (0, 1), ends at 0: coefficients 4/(nπ) for odd n', 'import math\nalpha = 0.01\nu = lambda x, t: sum(4 / (n * math.pi) * math.sin(n * math.pi * x) * math.exp(-alpha * (n * math.pi) ** 2 * t) for n in range(1, 400, 2))'),
        ('Centre temperature over time', 'for t in (0.1, 1, 5, 20):\n    print(t, round(u(0.5, t), 4))')]),
    ('Time constant', '''
        Print how long (s) the slowest mode of a 0.1 m steel bar (α = 1.2e−5 m²/s) takes to decay by e: 1/(α(π/L)²), rounded to 1 decimal.
    ''', 'import math\nprint(round(1 / (1.2e-5 * (math.pi / 0.1) ** 2), 1))', 'n = 1 mode.'),
    ('Heat equation?', 'u_t = αu_xx: temperature changes in proportion to the curvature of the profile.'))

L('The wave equation', 18, ['m300.wave-eq'], [
    ('Vibrating strings and pressure waves', '''
        u_tt = c² u_xx. Any shape f(x − ct) + g(x + ct) solves it: two waves travelling at speed c in opposite directions (d'Alembert).

        On a string fixed at both ends: modes sin(nπx/L)cos(nπct/L) with frequencies f_n = nc/(2L): the harmonics from PHY230.

        Unlike heat, waves don't smooth out: energy is conserved (without damping).
    ''', "d'Alembert solution", '''
        import math
        c = 2.0
        f = lambda x: math.exp(-x * x * 10)
        u = lambda x, t: 0.5 * (f(x - c * t) + f(x + c * t))  ## a pulse splitting in two
        print([round(u(x / 2, 1.0), 3) for x in range(-6, 7, 2)])
    '''),
    ('Energy', '''
        E = ½∫(u_t² + c²u_x²) dx stays constant: kinetic and potential energy trade places. A good numerical scheme should keep E nearly constant too.
    ''', 'String harmonics', '''
        T, mu, L = 80.0, 0.0005, 0.65
        c = (T / mu) ** 0.5
        print([round(n * c / (2 * L), 1) for n in range(1, 5)])
    ''')],
    [P('Wave speed c for T = 80 N, μ = 0.0005 kg/m', 400, '√(T/μ).', unit='m/s'),
     P('Second harmonic (Hz, one decimal) of a 0.65 m string with c = 400', '2*400/1.3', 'nc/2L.', tol=0.05, unit='Hz'),
     P('Distance (m) each half of a pulse travels in 3 s at c = 2', 6, 'ct.', unit='m')],
    [("D'Alembert's solution is...", ['two waves travelling in opposite directions', 'a decaying exponential'], 0, ''),
     ('The undamped wave equation conserves...', ['energy', 'temperature'], 0, '')],
    ('Plucked string', [
        ('Triangle pluck at the middle as a Fourier sum', 'import math\nL, c = 1.0, 1.0\ncoef = lambda n: 8 / (n * math.pi) ** 2 * math.sin(n * math.pi / 2)\nu = lambda x, t: sum(coef(n) * math.sin(n * math.pi * x) * math.cos(n * math.pi * c * t) for n in range(1, 200))'),
        ('Middle displacement over half a period', 'for t in (0, 0.25, 0.5, 0.75, 1.0):\n    print(t, round(u(0.5, t), 4))')]),
    ('Period', '''
        A string with c = 300 m/s and L = 0.75 m: print the period (ms) of its fundamental, 2L/c in ms.
    ''', 'print(2 * 0.75 / 300 * 1000)', 'T = 1/f₁.'),
    ('Wave equation solutions?', 'Any f(x − ct) + g(x + ct); on a fixed string, modes with frequencies nc/(2L).'))

L('Numerical PDE solutions', 22, ['m300.numeric-pde'], [
    ('Explicit schemes', '''
        Discretise space (Δx) and time (Δt):

        - Heat: u_i^{n+1} = u_i^n + r(u_{i+1}^n − 2u_i^n + u_{i−1}^n), r = αΔt/Δx² ≤ ½
        - Wave: u_i^{n+1} = 2u_i^n − u_i^{n−1} + C²(u_{i+1}^n − 2u_i^n + u_{i−1}^n), Courant C = cΔt/Δx ≤ 1

        Always validate against an exact solution before trusting a solver.
    ''', 'Heat solver vs exact mode', '''
        import math
        n, alpha, L = 51, 1.0, 1.0
        dx = L / (n - 1)
        dt = 0.4 * dx * dx / alpha
        u = [math.sin(math.pi * i * dx) for i in range(n)]
        t = 0.0
        while t < 0.1:
            u = [0.0] + [u[i] + alpha * dt / dx ** 2 * (u[i + 1] - 2 * u[i] + u[i - 1]) for i in range(1, n - 1)] + [0.0]
            t += dt
        print(round(u[25], 5), round(math.exp(-math.pi ** 2 * t), 5))
    '''),
    ('Wave solver', '''
        With the Courant number exactly 1, the 1D explicit wave scheme is exact for travelling pulses. Above 1 it blows up; below 1 pulses slowly smear (numerical dispersion).
    ''', 'Pulse travelling on a grid', '''
        import math
        n, C = 201, 1.0
        u0 = [math.exp(-((i - 50) / 5) ** 2) for i in range(n)]
        um = [math.exp(-((i - 50 + C) / 5) ** 2) for i in range(n)]  ## previous step: shifted back one cell
        for _ in range(80):
            up = [0.0] + [2 * u0[i] - um[i] + C * C * (u0[i + 1] - 2 * u0[i] + u0[i - 1]) for i in range(1, n - 1)] + [0.0]
            um, u0 = u0, up
        print(max(range(n), key=lambda i: u0[i]), round(max(u0), 4))  ## moved 80 cells, unchanged height
    ''')],
    [P('Max stable Δt (s, six decimals): α = 1, Δx = 0.02, heat equation', '0.5*0.02**2', 'Δx²/(2α).', tol=0.000001, unit='s'),
     P('Courant number: c = 340, Δt = 1e-5, Δx = 0.005', 0.68, 'cΔt/Δx.'),
     P('Exact decay factor (five decimals) of the first mode after t = 0.1 (α = 1, L = 1)', 'math.exp(-math.pi**2*0.1)', 'e^{−π²t}.', tol=0.00001)],
    [('Exceeding r = ½ in the explicit heat scheme...', ['makes it unstable', 'makes it more accurate'], 0, ''),
     ('Before trusting a PDE solver...', ['validate it against an exact solution', 'run it with larger steps'], 0, '')],
    ('2D plate', [
        ('Steady temperature of a square plate by relaxation: top edge 100, others 0', 'n = 21\nu = [[0.0] * n for _ in range(n)]\nfor j in range(n):\n    u[0][j] = 100.0\nfor _ in range(2000):\n    for i in range(1, n - 1):\n        for j in range(1, n - 1):\n            u[i][j] = 0.25 * (u[i - 1][j] + u[i + 1][j] + u[i][j - 1] + u[i][j + 1])'),
        ('Centre temperature (exact is 25 by symmetry)', 'print(round(u[10][10], 2))')]),
    ('Stable step count', '''
        Simulate heat on a rod with α = 1e−4, Δx = 0.01 for 60 s using r = 0.4. Print the number of steps needed.
    ''', 'import math\ndt = 0.4 * 0.01 ** 2 / 1e-4\nprint(math.ceil(60 / dt))', 'Δt = rΔx²/α.'),
    ('Stability limits for explicit PDE schemes?', 'Heat: αΔt/Δx² ≤ ½. Wave: cΔt/Δx ≤ 1.'))
