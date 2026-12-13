# MATH210 Calculus I.

M('m210-m01', {'m210.limit': 'limits', 'm210.continuity': 'continuity', 'm210.limit-inf': 'limits at infinity and growth rates'})

L('What a limit is', 18, ['m210.limit'], [
    ('Approaching without arriving', '''
        lim_{x→a} f(x) = L means f(x) gets as close to L as you like when x is close enough to a (but not equal to it).

        f(x) = (x² − 1)/(x − 1) is undefined at x = 1, but for every other x it equals x + 1. So the limit as x → 1 is **2**.

        The value at a doesn't matter; only the values **near** a do. Limits are how calculus talks about "instantaneous" quantities.
    ''', 'Approaching from both sides', '''
        f = lambda x: (x * x - 1) / (x - 1)
        for h in (0.1, 0.01, 0.001):
            print(h, round(f(1 - h), 6), round(f(1 + h), 6))  ## both sides approach 2
    '''),
    ('Computing limits by algebra', '''
        Techniques, in order of trying:

        1. **Substitute**. If f is continuous at a, the limit is f(a).
        2. **Factor and cancel** a 0/0 form.
        3. **Rationalise** roots: multiply by the conjugate.
        4. Known limits: sin x / x → 1 as x → 0.

        When the left-hand and right-hand limits differ, the limit **does not exist**.
    ''', 'A one-sided disagreement', '''
        f = lambda x: abs(x) / x
        print(f(-0.001), f(0.001))  ## left → −1, right → +1: no limit at 0
    ''', (1, 'Does lim_{x→0} |x|/x exist?', ['No, the one-sided limits differ', 'Yes, it is 0'], 0, '−1 from the left, +1 from the right.'))],
    [P('lim_{x→1} (x² − 1)/(x − 1)', 2, 'Factor: x + 1.'),
     P('lim_{x→3} (x² − 9)/(x − 3)', 6, 'x + 3 at 3.'),
     P('lim_{x→2} (3x² − x)', 10, 'Substitute.'),
     P('lim_{x→0} sin(5x)/x', 5, '5 · sin(5x)/(5x) → 5.')],
    [('The limit at a depends on...', ['values near a', 'the value at a'], 0, ''),
     ('Left limit −1, right limit +1. The limit...', ['does not exist', 'is 0'], 0, '')],
    ('Numerical limit estimator', [
        ('Evaluate closer and closer from both sides', 'def estimate(f, a):\n    return [(round(f(a - 10 ** -k), 8), round(f(a + 10 ** -k), 8)) for k in range(1, 6)]'),
        ('Estimate lim sin x / x at 0', 'import math\nfor pair in estimate(lambda x: math.sin(x) / x, 0):\n    print(pair)')]),
    ('Rationalised limit', '''
        lim_{x→0} (√(x + 9) − 3)/x = 1/6. Print f(1e-6) rounded to 6 decimals for f(x) = (√(x + 9) − 3)/x.
    ''', 'import math\nf = lambda x: (math.sqrt(x + 9) - 3) / x\nprint(round(f(1e-6), 6))', 'Close to 1/6.'),
    ('What is a limit?', 'The value f(x) approaches as x approaches a, regardless of f(a).'))

L('Continuity', 15, ['m210.continuity'], [
    ('No jumps, no holes', '''
        f is **continuous at a** when lim_{x→a} f(x) = f(a): the limit exists, f(a) exists, and they agree.

        Polynomials, eˣ, sin and cos are continuous everywhere; rational functions everywhere except where the denominator is 0.

        Types of discontinuity: **removable** (a hole), **jump** (step), **infinite** (asymptote).
    ''', 'A piecewise function', '''
        def f(x):
            return x * x if x < 2 else 3 * x - 2  ## both pieces give 4 at x = 2
        print(f(1.999), f(2), f(2.001))
    '''),
    ('The Intermediate Value Theorem', '''
        If f is continuous on [a, b] and N is between f(a) and f(b), then f(c) = N for some c in [a, b].

        In particular, a sign change guarantees a root. That theorem is exactly why bisection is guaranteed to work.
    ''', 'A root must exist', '''
        f = lambda x: x ** 3 - x - 1
        print(f(1), f(2))  ## sign change on [1, 2], so a root lies between
    ''')],
    [P('k making f continuous: f(x) = x² for x < 2, kx for x ≥ 2', 2, '4 = 2k.'),
     P('Value filling the hole of (x² − 4)/(x − 2) at x = 2', 4, 'The limit is x + 2 = 4.'),
     P('f(x) = x³ − x − 1: f(1)', -1, 'Negative; f(2) = 5 positive.')],
    [('Continuity at a needs...', ['limit = f(a)', 'f(a) = 0'], 0, ''),
     ('A sign change of a continuous function guarantees...', ['a root in between', 'a maximum'], 0, 'Intermediate Value Theorem.')],
    ('Continuity checker', [
        ('Compare the limit estimate with the value', 'def continuous_at(f, a, eps=1e-6, tol=1e-4):\n    return abs(f(a - eps) - f(a)) < tol and abs(f(a + eps) - f(a)) < tol'),
        ('Test a smooth and a jump function at 2', 'smooth = lambda x: x * x if x < 2 else 4 * x - 4\njump = lambda x: x * x if x < 2 else x\nprint(continuous_at(smooth, 2), continuous_at(jump, 2))')]),
    ('IVT root bracket', '''
        Print the first integer n in 0..10 such that x³ − 5x − 3 changes sign between n and n + 1.
    ''', 'f = lambda x: x ** 3 - 5 * x - 3\nprint(next(n for n in range(10) if f(n) * f(n + 1) < 0))', 'f(2) < 0 < f(3).'),
    ('Intermediate Value Theorem?', 'A continuous function takes every value between f(a) and f(b) on [a, b].'))

L('Limits at infinity and growth rates', 15, ['m210.limit-inf'], [
    ('Long-run behaviour', '''
        lim_{x→∞} f(x) describes what happens far out. Divide by the highest power:

        (3x² + 5)/(x² − 4) → 3. (2x + 1)/(x² + 1) → 0.

        Growth ranking as x → ∞: log x ≪ xᵖ ≪ bˣ ≪ x! . Any exponential beats any polynomial eventually. This is the language of algorithm complexity.
    ''', 'Who wins', '''
        import math
        for x in (10, 50, 100):
            print(x, round(math.log(x), 2), x ** 3, f"{2.0 ** x:.3e}")
    '''),
    ('Infinite limits', '''
        lim_{x→0⁺} 1/x = +∞ means the values grow without bound; the limit doesn't exist as a number, but the notation describes how.

        Physical models: 1/r² forces blow up near r = 0, which tells you the model breaks there.
    ''', 'Blowing up', '''
        print([1 / x for x in (0.1, 0.01, 0.001)])
    ''')],
    [P('lim_{x→∞} (3x² + 5)/(x² − 4)', 3, 'Ratio of leading coefficients.'),
     P('lim_{x→∞} (2x + 1)/(x² + 1)', 0, 'Lower degree on top.'),
     P('lim_{x→∞} (1 + 1/x)ˣ (four decimals)', 'math.e', 'The definition of e.', tol=0.0001),
     P('lim_{x→∞} x/eˣ', 0, 'Exponentials dominate.')],
    [('As x → ∞, which grows fastest?', ['2ˣ', 'x¹⁰⁰'], 0, 'Eventually exponentials win.'),
     ('lim_{x→0⁺} 1/x is...', ['+∞ (unbounded)', '0'], 0, '')],
    ('Crossover finder', [
        ('First x where 2ˣ exceeds x¹⁰', 'x = 2\nwhile 2 ** x <= x ** 10:\n    x += 1'),
        ('Print it', 'print(x)')]),
    ('Ratio limit', '''
        Print (5x³ − x)/(2x³ + 7) at x = 1e6 rounded to 4 decimals (approaching 2.5).
    ''', 'x = 1e6\nprint(round((5 * x ** 3 - x) / (2 * x ** 3 + 7), 4))', 'Leading coefficients.'),
    ('Growth ranking?', 'log ≪ polynomial ≪ exponential ≪ factorial.'))

M('m210-m02', {'m210.deriv-def': 'the derivative as a limit', 'm210.power-rule': 'the power, sum and constant rules', 'm210.prod-quot': 'product and quotient rules'})

L('The derivative', 20, ['m210.deriv-def'], [
    ('Instantaneous rate of change', '''
        Average rate over [x, x + h]: (f(x + h) − f(x))/h, the slope of a secant line.

        Let h → 0 and you get the **derivative**:

        f′(x) = lim_{h→0} (f(x + h) − f(x))/h

        It is the slope of the tangent line, the speed if f is position, the marginal cost if f is cost.

        For f(x) = x²: ((x + h)² − x²)/h = 2x + h → **2x**.
    ''', 'Secant slopes approach the tangent slope', '''
        f = lambda x: x * x
        x = 3
        for h in (1, 0.1, 0.01, 0.001):
            print(h, round((f(x + h) - f(x)) / h, 6))  ## approaching 6 = 2·3
    '''),
    ('Notation and meaning', '''
        f′(x), dy/dx, d/dx f(x) all mean the derivative.

        - f′ > 0: increasing; f′ < 0: decreasing; f′ = 0: flat (possible max or min)
        - Units: (units of f) per (unit of x). Metres per second, dollars per item.

        Not every function is differentiable: |x| has a corner at 0, so no single tangent.
    ''', 'A central difference is more accurate', '''
        import math
        f, x, h = math.sin, 1.0, 1e-5
        fwd = (f(x + h) - f(x)) / h
        cen = (f(x + h) - f(x - h)) / (2 * h)  ## error ~h² instead of ~h
        print(abs(fwd - math.cos(x)), abs(cen - math.cos(x)))
    ''')],
    [P('Derivative of x² at x = 3', 6, '2x.'),
     P('Average rate of x² on [3, 4]', 7, '(16 − 9)/1.'),
     P('s(t) = 5t² metres. Speed at t = 2 (m/s)', 20, 's′ = 10t.', unit='m/s'),
     P('Slope of the secant of x³ on [1, 2]', 7, '(8 − 1)/1.')],
    [('The derivative is the limit of...', ['secant slopes', 'function values'], 0, ''),
     ('Is |x| differentiable at 0?', ['No, it has a corner', 'Yes, slope 0'], 0, '')],
    ('Numerical derivative', [
        ('Central difference', 'def deriv(f, x, h=1e-5):\n    return (f(x + h) - f(x - h)) / (2 * h)'),
        ('Check against known derivatives', 'import math\nprint(round(deriv(lambda x: x ** 3, 2), 6), round(deriv(math.exp, 0), 6), round(deriv(math.sin, 0), 6))')]),
    ('Velocity from position', '''
        s(t) = 4.9t². Print the central-difference velocity at t = 3 rounded to 4 decimals (exact: 29.4).
    ''', 's = lambda t: 4.9 * t * t\nh = 1e-5\nprint(round((s(3 + h) - s(3 - h)) / (2 * h), 4))', 'Central difference.'),
    ('Definition of f′(x)?', 'lim_{h→0} (f(x + h) − f(x))/h: the slope of the tangent.'))

L('The power rule', 18, ['m210.power-rule'], [
    ('Rules instead of limits', '''
        Working out the limit every time is slow. From the definition come rules:

        - **Power**: d/dx xⁿ = n xⁿ⁻¹ (any real n)
        - **Constant multiple**: (c f)′ = c f′
        - **Sum**: (f + g)′ = f′ + g′
        - Constants differentiate to 0

        d/dx (4x³ − 5x + 7) = 12x² − 5.

        Roots and reciprocals are powers: √x = x^{1/2} → ½x^{−1/2}; 1/x² = x⁻² → −2x⁻³.
    ''', 'Rule vs numeric derivative', '''
        f = lambda x: 4 * x ** 3 - 5 * x + 7
        fp = lambda x: 12 * x ** 2 - 5
        h = 1e-5
        print(fp(2), round((f(2 + h) - f(2 - h)) / (2 * h), 6))
    '''),
    ('Tangent lines', '''
        The tangent at x = a is y = f(a) + f′(a)(x − a).

        For f(x) = x² at a = 3: y = 9 + 6(x − 3) = 6x − 9.

        Near a, the tangent is a good approximation to f. That's linearization (module 4).
    ''', 'Tangent close to the curve near the point', '''
        f = lambda x: x * x
        t = lambda x: 6 * x - 9
        print([(x, f(x), t(x)) for x in (2.9, 3.0, 3.1)])
    ''')],
    [P('d/dx (4x³ − 5x + 7) at x = 2', 43, '12·4 − 5.'),
     P('d/dx x⁵ at x = 1', 5, 'n xⁿ⁻¹.'),
     P('d/dx √x at x = 4', '0.5/math.sqrt(4)', '½x^{−1/2}.'),
     P('d/dx (1/x²) at x = 1', -2, '−2x⁻³.'),
     P('y-intercept of the tangent to x² at x = 3', -9, 'y = 6x − 9.')],
    [('d/dx x⁷ is...', ['7x⁶', 'x⁶'], 0, ''),
     ('Derivative of a constant?', ['0', 'the constant'], 0, '')],
    ('Polynomial differentiator', [
        ('Differentiate a coefficient list [a0, a1, a2, ...]', 'def dpoly(c):\n    return [k * c[k] for k in range(1, len(c))]'),
        ('d/dx (7 − 5x + 0x² + 4x³) and its value at 2', 'd = dpoly([7, -5, 0, 4])\nprint(d, sum(a * 2 ** k for k, a in enumerate(d)))')]),
    ('Tangent line', '''
        Print the slope and intercept of the tangent to y = x³ at x = 2 as `12 -16`.
    ''', 'a = 2\nm = 3 * a * a\nb = a ** 3 - m * a\nprint(m, b)', 'y = f(a) + f′(a)(x − a).'),
    ('Power rule?', 'd/dx xⁿ = n xⁿ⁻¹.'))

L('Product and quotient rules', 18, ['m210.prod-quot'], [
    ('Products', '''
        The derivative of a product is **not** the product of derivatives:

        (fg)′ = f′g + fg′

        d/dx [x² sin x] = 2x sin x + x² cos x.

        Picture a rectangle f × g growing: the new area comes from both sides growing.
    ''', 'Checking the product rule', '''
        import math
        f = lambda x: x * x * math.sin(x)
        rule = lambda x: 2 * x * math.sin(x) + x * x * math.cos(x)
        h = 1e-6
        print(round(rule(1.0), 6), round((f(1 + h) - f(1 - h)) / (2 * h), 6))
    '''),
    ('Quotients', '''
        (f/g)′ = (f′g − fg′)/g²

        "Low d-high minus high d-low, over low squared."

        d/dx [x/(x² + 1)] = ((x² + 1) − x·2x)/(x² + 1)² = (1 − x²)/(x² + 1)².
    ''', 'Checking the quotient rule', '''
        f = lambda x: x / (x * x + 1)
        rule = lambda x: (1 - x * x) / (x * x + 1) ** 2
        h = 1e-6
        print(round(rule(2.0), 6), round((f(2 + h) - f(2 - h)) / (2 * h), 6))
    ''')],
    [P('d/dx [x³(2x + 1)] at x = 1', 11, '3x²(2x + 1) + 2x³ = 9 + 2.'),
     P('d/dx [x/(x² + 1)] at x = 0', 1, '(1 − 0)/1.'),
     P('d/dx [(x + 1)/(x − 1)] at x = 3', '-2/4', '((x − 1) − (x + 1))/(x − 1)² = −2/4.')],
    [('(fg)′ equals...', ["f′g + fg′", "f′g′"], 0, ''),
     ('(f/g)′ numerator?', ["f′g − fg′", "fg′ − f′g"], 0, '')],
    ('Rule checker', [
        ('A numeric derivative', 'def d(f, x, h=1e-6):\n    return (f(x + h) - f(x - h)) / (2 * h)'),
        ('Product rule vs numeric for f = x², g = x³ + 1 at x = 2', 'f = lambda x: x * x\ng = lambda x: x ** 3 + 1\nprint(round(d(lambda x: f(x) * g(x), 2), 4), 2 * 2 * g(2) + f(2) * 3 * 4)')]),
    ('Quotient at a point', '''
        Print the exact derivative of (x² + 1)/x at x = 2 using the quotient rule (as a float).
    ''', 'x = 2\nprint((2 * x * x - (x * x + 1)) / (x * x))', '(2x·x − (x² + 1))/x².'),
    ('Quotient rule?', '(f/g)′ = (f′g − fg′)/g².'))

M('m210-m03', {'m210.chain': 'the chain rule', 'm210.transc': 'derivatives of exponential, logarithmic and trigonometric functions', 'm210.implicit': 'implicit differentiation'})

L('The chain rule', 20, ['m210.chain'], [
    ('Derivatives of composites', '''
        For y = f(g(x)): **dy/dx = f′(g(x)) · g′(x)**. Outer derivative (inner left alone) times inner derivative.

        d/dx (3x² + 1)⁵ = 5(3x² + 1)⁴ · 6x.

        In Leibniz form with u = g(x): dy/dx = dy/du · du/dx. Rates multiply along a chain: if a gear turns 3× as fast as the shaft and the shaft 2× as fast as the motor, the gear turns 6× as fast as the motor.
    ''', 'Checking the chain rule', '''
        f = lambda x: (3 * x * x + 1) ** 5
        rule = lambda x: 5 * (3 * x * x + 1) ** 4 * 6 * x
        h = 1e-7
        print(rule(1), round((f(1 + h) - f(1 - h)) / (2 * h), 2))
    '''),
    ('Chains of three', '''
        Apply it repeatedly, outside in: d/dx sin(√(x² + 1)) = cos(√(x² + 1)) · 1/(2√(x² + 1)) · 2x.

        The chain rule is backpropagation: neural networks compute derivatives through long chains of compositions (MATH350).
    ''', 'A three-link chain', '''
        import math
        f = lambda x: math.sin(math.sqrt(x * x + 1))
        u = lambda x: math.sqrt(x * x + 1)
        rule = lambda x: math.cos(u(x)) * (1 / (2 * u(x))) * 2 * x
        h = 1e-6
        print(round(rule(1.5), 6), round((f(1.5 + h) - f(1.5 - h)) / (2 * h), 6))
    ''')],
    [P('d/dx (3x² + 1)⁵ at x = 1', 7680, '5·4⁴·6.'),
     P('d/dx (2x + 1)³ at x = 0', 6, '3(1)²·2.'),
     P('d/dx √(x² + 9) at x = 4', '4/5', 'x/√(x² + 9).'),
     P('If dy/du = 3 and du/dx = 4, dy/dx', 12, 'Rates multiply.')],
    [('Chain rule for f(g(x))?', ["f′(g(x))·g′(x)", "f′(x)·g′(x)"], 0, ''),
     ('Which field depends on the chain rule at scale?', ['Neural-network training', 'Sorting algorithms'], 0, 'Backpropagation.')],
    ('Composite derivative', [
        ('Derivative of f(g(x)) from f′ and g′', 'def chain(fp, g, gp):\n    return lambda x: fp(g(x)) * gp(x)'),
        ('d/dx (x³ + 2)⁴ at x = 1', 'dh = chain(lambda u: 4 * u ** 3, lambda x: x ** 3 + 2, lambda x: 3 * x * x)\nprint(dh(1))')]),
    ('Chain at a point', '''
        Print the derivative of (5x − 2)⁴ at x = 1 (exact, integer).
    ''', 'print(4 * (5 * 1 - 2) ** 3 * 5)', '4(5x − 2)³ · 5.'),
    ('Chain rule in Leibniz notation?', 'dy/dx = dy/du · du/dx.'))

L('Exponential, logarithmic and trigonometric derivatives', 20, ['m210.transc'], [
    ('The standard table', '''
        - d/dx eˣ = **eˣ** (the function that is its own derivative)
        - d/dx aˣ = aˣ ln a
        - d/dx ln x = **1/x**
        - d/dx sin x = **cos x**, d/dx cos x = **−sin x**
        - d/dx tan x = sec² x

        Combined with the chain rule: d/dx e^{kx} = k e^{kx}; d/dx sin(ωt) = ω cos(ωt).

        Trig derivatives assume **radians**.
    ''', 'Verifying the table', '''
        import math
        h = 1e-6
        d = lambda f, x: (f(x + h) - f(x - h)) / (2 * h)
        print(round(d(math.exp, 1), 6), round(math.e, 6))
        print(round(d(math.log, 4), 6), 1 / 4)
        print(round(d(math.sin, 0.5), 6), round(math.cos(0.5), 6))
    '''),
    ('Why these matter', '''
        e^{kt} solves "rate proportional to amount": dy/dt = ky. Every decay, growth and RC circuit.

        sin and cos are the derivatives of each other (with a sign), so they describe anything that oscillates: springs, AC voltages, sound.
    ''', 'Rate proportional to amount', '''
        import math
        k = -0.3
        y = lambda t: 50 * math.exp(k * t)
        h = 1e-6
        t = 2.0
        print(round((y(t + h) - y(t - h)) / (2 * h), 6), round(k * y(t), 6))  ## y′ = k y
    ''')],
    [P('d/dx e^{3x} at x = 0', 3, 'k e^{kx}.'),
     P('d/dx ln x at x = 5', 0.2, '1/x.'),
     P('d/dx sin(2x) at x = 0', 2, '2 cos 0.'),
     P('d/dx ln(x² + 1) at x = 1', 1, '2x/(x² + 1).'),
     P('d/dx cos x at x = π/2', -1, '−sin(π/2).')],
    [('Which function equals its own derivative?', ['eˣ', 'ln x'], 0, ''),
     ('d/dx cos x =', ['−sin x', 'sin x'], 0, '')],
    ('Derivative table check', [
        ('Pairs of function and claimed derivative', 'import math\npairs = [(math.exp, math.exp), (math.log, lambda x: 1 / x), (math.sin, math.cos), (math.cos, lambda x: -math.sin(x)), (math.tan, lambda x: 1 / math.cos(x) ** 2)]'),
        ('Verify each at x = 0.7', 'h = 1e-6\nfor f, fp in pairs:\n    print(abs((f(0.7 + h) - f(0.7 - h)) / (2 * h) - fp(0.7)) < 1e-6)')]),
    ('Oscillator velocity', '''
        x(t) = 0.2 cos(5t) metres. Print the velocity x′(t) = −1.0 sin(5t) at t = 0.3, rounded to 4 decimals.
    ''', 'import math\nprint(round(-0.2 * 5 * math.sin(5 * 0.3), 4))', 'Chain rule gives the factor 5.'),
    ('d/dx ln x?', '1/x.'))

L('Implicit differentiation', 15, ['m210.implicit'], [
    ('When y is not isolated', '''
        x² + y² = 25 defines a circle; y isn't a single function of x. Differentiate both sides with respect to x, treating y as a function of x (so y² → 2y·y′):

        2x + 2y y′ = 0 → **y′ = −x/y**.

        At (3, 4): slope −3/4. The tangent is perpendicular to the radius, as geometry says it should be.
    ''', 'Slope on a circle', '''
        import math
        upper = lambda x: math.sqrt(25 - x * x)
        h = 1e-6
        print(round((upper(3 + h) - upper(3 - h)) / (2 * h), 6), -3 / 4)
    '''),
    ('Derivatives of inverse functions', '''
        Implicit differentiation gives inverse-function derivatives: y = ln x means eʸ = x, so eʸ y′ = 1, y′ = 1/eʸ = 1/x.

        Likewise d/dx arctan x = 1/(1 + x²) and d/dx arcsin x = 1/√(1 − x²).
    ''', 'arctan check', '''
        import math
        h = 1e-6
        print(round((math.atan(2 + h) - math.atan(2 - h)) / (2 * h), 6), 1 / (1 + 4))
    ''')],
    [P('Slope of x² + y² = 25 at (3, 4)', -0.75, '−x/y.'),
     P('Slope of xy = 12 at (3, 4)', '-4/3', 'y + xy′ = 0 → y′ = −y/x.'),
     P('d/dx arctan x at x = 1', 0.5, '1/(1 + 1).')],
    [('Differentiating y² with respect to x gives...', ['2y·y′', '2y'], 0, 'Chain rule: y depends on x.'),
     ('d/dx arctan x =', ['1/(1 + x²)', '1/√(1 − x²)'], 0, '')],
    ('Implicit slope solver', [
        ('Slope from partial derivatives: y′ = −F_x / F_y', 'def slope(Fx, Fy, x, y):\n    return -Fx(x, y) / Fy(x, y)'),
        ('Slope of x³ + y³ = 9 at (1, 2)', 'print(slope(lambda x, y: 3 * x * x, lambda x, y: 3 * y * y, 1, 2))')]),
    ('Ellipse slope', '''
        For x²/9 + y²/4 = 1, y′ = −4x/(9y). Print the slope at (0, 2) and at (√(4.5), √2) rounded to 4 decimals.
    ''', 'import math\nslope = lambda x, y: -4 * x / (9 * y)\nprint(slope(0, 2), round(slope(math.sqrt(4.5), math.sqrt(2)), 4))', 'Plug into −4x/(9y).'),
    ('How do you differentiate y² with respect to x?', '2y·dy/dx: the chain rule, since y is a function of x.'))

M('m210-m04', {'m210.related': 'related rates', 'm210.linear-approx': "linear approximation and Newton's method", 'm210.optimize': 'optimization and curve sketching'})

L('Related rates', 18, ['m210.related'], [
    ('Rates linked by a formula', '''
        When quantities are linked by an equation, their rates are linked by its derivative with respect to time.

        A circle's radius grows at 2 cm/s. How fast is the area growing when r = 5?

        A = πr² → dA/dt = 2πr · dr/dt = 2π(5)(2) = **20π ≈ 62.8 cm²/s**.

        Method: draw it, write the equation linking the quantities, differentiate with respect to t, substitute the values **after** differentiating.
    ''', 'Checking with a small time step', '''
        import math
        r = lambda t: 5 + 2 * t  ## r = 5 at t = 0, growing 2 cm/s
        A = lambda t: math.pi * r(t) ** 2
        h = 1e-6
        print(round((A(h) - A(-h)) / (2 * h), 4), round(20 * math.pi, 4))
    '''),
    ('The ladder problem', '''
        A 10 m ladder slides down a wall. The base moves out at 1 m/s. How fast does the top drop when the base is 6 m out?

        x² + y² = 100 → 2x x′ + 2y y′ = 0 → y′ = −x x′/y = −6·1/8 = **−0.75 m/s**.
    ''', 'Simulating the ladder', '''
        import math
        x = lambda t: 6 + t
        y = lambda t: math.sqrt(100 - x(t) ** 2)
        h = 1e-6
        print(round((y(h) - y(-h)) / (2 * h), 6))
    ''')],
    [P('dA/dt (cm²/s, two decimals) for r = 5, dr/dt = 2', '20*math.pi', '2πr dr/dt.', tol=0.01, unit='cm²/s'),
     P('Ladder top speed (m/s) when base is 6 m out, 10 m ladder, base speed 1 m/s', -0.75, '−x x′/y.', unit='m/s'),
     P('Sphere volume rate when r = 3, dr/dt = 0.5 (two decimals)', '4*math.pi*9*0.5', 'dV/dt = 4πr² dr/dt.', tol=0.01)],
    [('When do you substitute the numbers?', ['After differentiating', 'Before differentiating'], 0, 'Substituting first turns variables into constants.'),
     ('dA/dt for A = πr²?', ['2πr dr/dt', 'πr² dr/dt'], 0, '')],
    ('Related-rate simulator', [
        ('A cone tank: V = (π/12) h³ (for a cone with r = h/2)', 'import math\nV = lambda h: math.pi / 12 * h ** 3'),
        ('Inflow 2 m³/min: dh/dt at h = 3 from dV/dt = (π/4)h² dh/dt', 'h = 3\nprint(round(2 / (math.pi / 4 * h * h), 4))')]),
    ('Shadow rate', '''
        A 1.8 m person walks away from a 6 m lamp post at 1.4 m/s. By similar triangles the shadow length s = 1.8x/4.2. Print ds/dt rounded to 4 decimals.
    ''', 'print(round(1.8 / 4.2 * 1.4, 4))', 'Differentiate s = (1.8/4.2)x.'),
    ('Related-rates method?', 'Relate the quantities, differentiate with respect to time, then substitute values.'))

L("Linear approximation and Newton's method", 18, ['m210.linear-approx'], [
    ('The tangent as an estimate', '''
        Near a: f(x) ≈ f(a) + f′(a)(x − a).

        √4.1 ≈ √4 + (1/(2√4))(0.1) = 2 + 0.025 = **2.025** (true: 2.02485).

        Engineers do this constantly: small-angle approximation sin θ ≈ θ, linearised models of nonlinear systems, error propagation.
    ''', 'Linear estimate vs truth', '''
        import math
        est = 2 + 0.1 / (2 * 2)
        print(est, round(math.sqrt(4.1), 6), round(abs(est - math.sqrt(4.1)), 6))
    '''),
    ("Newton's method", '''
        To solve f(x) = 0: follow the tangent to where it hits zero, and repeat.

        xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)

        It converges very fast near a simple root (the number of correct digits roughly doubles each step), but can fail from a bad start or where f′ ≈ 0.
    ''', 'Newton for √2', '''
        x = 1.0
        for _ in range(5):
            x = x - (x * x - 2) / (2 * x)  ## f = x² − 2, f′ = 2x
            print(repr(x))
    ''', (3, 'How fast do correct digits grow?', ['Roughly double each step', 'One more per step'], 0, 'Quadratic convergence.'))],
    [P('Linear estimate of √4.1', 2.025, '2 + 0.1/4.'),
     P('Linear estimate of (1.02)¹⁰ using f(x) = x¹⁰ at 1', 1.2, '1 + 10·0.02.'),
     P('One Newton step for x² − 2 from x₀ = 1', 1.5, '1 − (−1)/2.'),
     P('sin(0.05) by the small-angle approximation', 0.05, 'sin θ ≈ θ.')],
    [('Linear approximation uses...', ['the tangent line', 'the secant line'], 0, ''),
     ("Newton's method can fail when...", ["f′(x) is near zero", 'f is a polynomial'], 0, '')],
    ("Newton solver", [
        ('Newton with a stopping tolerance', 'def newton(f, fp, x, tol=1e-12):\n    for i in range(50):\n        step = f(x) / fp(x)\n        x -= step\n        if abs(step) < tol:\n            return x, i + 1\n    return x, 50'),
        ('Solve x³ − 2x − 5 = 0 from 2', 'print(newton(lambda x: x ** 3 - 2 * x - 5, lambda x: 3 * x * x - 2, 2.0))')]),
    ('Cube root by Newton', '''
        Use Newton on f(x) = x³ − 10 from x = 2 for 6 steps; print x rounded to 10 decimals.
    ''', 'x = 2.0\nfor _ in range(6):\n    x -= (x ** 3 - 10) / (3 * x * x)\nprint(round(x, 10))', 'x − (x³ − 10)/(3x²).'),
    ("Newton's update?", 'xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ).'))

L('Optimization and curve sketching', 22, ['m210.optimize'], [
    ('Finding maxima and minima', '''
        At an interior max or min of a differentiable function, **f′ = 0**. Those points are **critical points**.

        Classify with the second derivative: f″ > 0 → minimum (concave up), f″ < 0 → maximum.

        On a closed interval, also check the **endpoints**: the absolute extreme is the best of the critical points and the endpoints.
    ''', 'Critical points of a cubic', '''
        f = lambda x: x ** 3 - 6 * x * x + 9 * x + 1
        fp = lambda x: 3 * x * x - 12 * x + 9  ## zero at x = 1 and 3
        fpp = lambda x: 6 * x - 12
        for c in (1, 3):
            print(c, f(c), "max" if fpp(c) < 0 else "min")
    '''),
    ('Applied optimization', '''
        Recipe: write the quantity to optimise as a function of **one** variable (use the constraint to eliminate others), find critical points, check endpoints.

        Open box from a 30 × 30 cm sheet by cutting squares x from corners: V = x(30 − 2x)². V′ = (30 − 2x)(30 − 6x) = 0 → x = 5, V = **2000 cm³**.
    ''', 'Brute-force check of the box', '''
        V = lambda x: x * (30 - 2 * x) ** 2
        best = max((V(x / 1000), x / 1000) for x in range(1, 15000))
        print(best)
    ''')],
    [P('x of the local max of x³ − 6x² + 9x + 1', 1, 'f″(1) = −6 < 0.', eq='3*x*x-12*x+9 == 0'),
     P('Best cut x (cm) for the 30 cm box', 5, 'V′ = 0 at x = 5.', eq='(30-2*x)*(30-6*x) == 0'),
     P('Maximum box volume (cm³)', 2000, '5·20².'),
     P('Max area of a rectangle with perimeter 40', 100, 'A square, 10 × 10.')],
    [('At an interior maximum, f′ is...', ['0', 'negative'], 0, ''),
     ('f″ > 0 at a critical point means...', ['a minimum', 'a maximum'], 0, 'Concave up.')],
    ('Optimizer', [
        ('Golden-section search for the maximum on [a, b]', 'import math\n\ndef golden_max(f, a, b, n=80):\n    g = (math.sqrt(5) - 1) / 2\n    for _ in range(n):\n        c, d = b - g * (b - a), a + g * (b - a)\n        a, b = (a, d) if f(c) > f(d) else (c, b)\n    return (a + b) / 2'),
        ('Maximise the box volume', 'x = golden_max(lambda x: x * (30 - 2 * x) ** 2, 0, 15)\nprint(round(x, 6))')]),
    ('Cheapest can', '''
        A can holds 500 cm³; surface area S(r) = 2πr² + 1000/r. S′ = 0 gives r = (250/π)^{1/3}. Print r rounded to 3 decimals.
    ''', 'import math\nprint(round((250 / math.pi) ** (1 / 3), 3))', 'Set 4πr − 1000/r² = 0.'),
    ('Optimization recipe?', 'One-variable function from the constraint, f′ = 0, check endpoints, classify with f″.'))

M('m210-m05', {'m210.antideriv': 'antiderivatives', 'm210.riemann': 'Riemann sums and the definite integral', 'm210.ftc': 'the Fundamental Theorem of Calculus'})

L('Antiderivatives', 18, ['m210.antideriv'], [
    ('Running derivatives backwards', '''
        F is an antiderivative of f if F′ = f. Since constants vanish when differentiated, antiderivatives come with **+ C**.

        - ∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C (n ≠ −1)
        - ∫ 1/x dx = ln|x| + C
        - ∫ eˣ dx = eˣ + C
        - ∫ cos x dx = sin x + C, ∫ sin x dx = −cos x + C

        Check any antiderivative by differentiating it.
    ''', 'Differentiate to check', '''
        F = lambda x: x ** 4 / 4 + 3 * x  ## proposed antiderivative of x³ + 3
        h = 1e-6
        print(round((F(2 + h) - F(2 - h)) / (2 * h), 6), 2 ** 3 + 3)
    '''),
    ('Initial conditions', '''
        Physics: acceleration a(t) = −9.8. Then v(t) = −9.8t + v₀ and s(t) = −4.9t² + v₀t + s₀.

        The constants come from initial conditions: launched at 20 m/s from 1.5 m, s(t) = −4.9t² + 20t + 1.5.
    ''', 'Height over time', '''
        s = lambda t: -4.9 * t * t + 20 * t + 1.5
        print([round(s(t), 2) for t in (0, 1, 2, 3, 4)])
    ''')],
    [P('∫₀ antiderivative of 6x² with C = 0, evaluated at x = 2', 16, '2x³ at 2.'),
     P('v(t) for a = −9.8, v₀ = 20 at t = 2', '20-9.8*2', 'v = v₀ − 9.8t.', unit='m/s'),
     P('Max height (m, two decimals) launched at 20 m/s from 1.5 m', '1.5+20**2/(2*9.8)', 's at t = 20/9.8.', tol=0.01, unit='m')],
    [('Why + C?', ['Constants differentiate to 0', 'For convention only'], 0, ''),
     ('∫ 1/x dx =', ['ln|x| + C', 'x⁰/0'], 0, '')],
    ('Polynomial antiderivative', [
        ('Integrate a coefficient list with constant C', 'from fractions import Fraction\n\ndef ipoly(c, C=0):\n    return [Fraction(C)] + [Fraction(a, k + 1) for k, a in enumerate(c)]'),
        ('Antiderivative of 3 + 2x + 6x²', 'print([str(a) for a in ipoly([3, 2, 6])])')]),
    ('Flight time', '''
        s(t) = −4.9t² + 20t + 1.5. Print the positive time it lands (s = 0) rounded to 3 decimals.
    ''', 'import math\na, b, c = -4.9, 20, 1.5\nprint(round((-b - math.sqrt(b * b - 4 * a * c)) / (2 * a), 3))', 'Quadratic formula, positive root.'),
    ('Antiderivative of xⁿ?', 'xⁿ⁺¹/(n + 1) + C for n ≠ −1.'))

L('Riemann sums', 18, ['m210.riemann'], [
    ('Area by rectangles', '''
        To find the area under f on [a, b], cut it into n strips of width Δx = (b − a)/n and add rectangle areas f(xᵢ)Δx.

        As n → ∞, the sum approaches the **definite integral** ∫ₐᵇ f(x) dx.

        Left, right and midpoint sums differ in where each rectangle's height is taken; the midpoint is usually much more accurate.
    ''', 'Three Riemann sums for x² on [0, 3]', '''
        f = lambda x: x * x
        a, b, n = 0, 3, 100
        dx = (b - a) / n
        left = sum(f(a + i * dx) for i in range(n)) * dx
        right = sum(f(a + (i + 1) * dx) for i in range(n)) * dx
        mid = sum(f(a + (i + 0.5) * dx) for i in range(n)) * dx
        print(round(left, 4), round(right, 4), round(mid, 4))  ## exact 9
    '''),
    ('What integrals measure', '''
        The integral accumulates a rate: ∫ velocity dt = displacement; ∫ power dt = energy; ∫ flow rate dt = volume.

        Area **below** the axis counts negative: the integral is **signed**.
    ''', 'Distance from a speed log', '''
        speeds = [0, 4, 9, 13, 16, 18, 19]  ## m/s every 2 s
        dt = 2
        print(sum((a + b) / 2 * dt for a, b in zip(speeds, speeds[1:])))  ## trapezoids
    ''')],
    [P('Left sum of x on [0, 4] with n = 4', 6, '0 + 1 + 2 + 3.'),
     P('Right sum of x on [0, 4] with n = 4', 10, '1 + 2 + 3 + 4.'),
     P('Exact ∫₀⁴ x dx', 8, 'Triangle area.'),
     P('∫₀^{2π} sin x dx', 0, 'Equal positive and negative areas.')],
    [('As n → ∞, Riemann sums approach...', ['the definite integral', 'the derivative'], 0, ''),
     ('∫ velocity dt gives...', ['displacement', 'acceleration'], 0, '')],
    ('Riemann sum function', [
        ('Midpoint sum', 'def midpoint(f, a, b, n):\n    dx = (b - a) / n\n    return sum(f(a + (i + 0.5) * dx) for i in range(n)) * dx'),
        ('Convergence for x² on [0, 3]', 'for n in (4, 16, 64, 256):\n    print(n, round(midpoint(lambda x: x * x, 0, 3, n), 8))')]),
    ('Energy from power', '''
        Power samples (W) every 10 s: [0, 50, 120, 150, 150, 90]. Print the energy in joules using the trapezoid rule.
    ''', 'p = [0, 50, 120, 150, 150, 90]\nprint(sum((a + b) / 2 * 10 for a, b in zip(p, p[1:])))', 'Average of neighbours × 10 s.'),
    ('Riemann sum?', 'Σ f(xᵢ)Δx: rectangles whose total approaches the integral as Δx → 0.'))

L('The Fundamental Theorem of Calculus', 20, ['m210.ftc'], [
    ('Integrals from antiderivatives', '''
        If F′ = f, then

        **∫ₐᵇ f(x) dx = F(b) − F(a)**.

        ∫₀³ x² dx = [x³/3]₀³ = 9. No limits of sums needed.

        The other half: d/dx ∫ₐˣ f(t) dt = f(x). Accumulating a rate and then taking its rate gives the original back. Differentiation and integration are inverse processes.
    ''', 'Theorem vs Riemann sum', '''
        F = lambda x: x ** 3 / 3
        print(F(3) - F(0))
        n = 100_000
        dx = 3 / n
        print(round(sum(((i + 0.5) * dx) ** 2 for i in range(n)) * dx, 8))
    '''),
    ('Average value and net change', '''
        Average value of f on [a, b] = (1/(b − a)) ∫ₐᵇ f dx.

        Net change: ∫ₐᵇ F′(x) dx = F(b) − F(a). The integral of a rate is the total change in the quantity.

        Average of sin on [0, π] = (1/π)·2 ≈ 0.637: the factor that relates average and peak AC voltage.
    ''', 'Average value of sin', '''
        import math
        print(round((-math.cos(math.pi) + math.cos(0)) / math.pi, 6))
    ''')],
    [P('∫₀³ x² dx', 9, '27/3.'),
     P('∫₁² (3x² + 2x) dx', 10, '[x³ + x²]₁² = 12 − 2.'),
     P('∫₀^π sin x dx', 2, '[−cos x]₀^π.'),
     P('∫₁^e (1/x) dx', 1, 'ln e − ln 1.'),
     P('Average of x² on [0, 3]', 3, '9/3.')],
    [('∫ₐᵇ f dx equals...', ['F(b) − F(a)', 'F(a) − F(b)'], 0, ''),
     ('d/dx ∫ₐˣ f(t) dt =', ['f(x)', 'F(x)'], 0, '')],
    ('Integral checker', [
        ('Simpson\'s rule for comparison', 'def simpson(f, a, b, n=1000):\n    dx = (b - a) / n\n    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * dx) for i in range(1, n))\n    return s * dx / 3'),
        ('FTC values vs Simpson', 'import math\nprint(round(simpson(math.sin, 0, math.pi), 8), 2)\nprint(round(simpson(lambda x: 3 * x * x + 2 * x, 1, 2), 8), 10)')]),
    ('Work from a force', '''
        A spring force F(x) = 200x N. Print the work ∫₀^{0.15} 200x dx in joules, rounded to 4 decimals.
    ''', 'print(round(100 * 0.15 ** 2, 4))', 'Antiderivative 100x².'),
    ('Fundamental Theorem?', '∫ₐᵇ f = F(b) − F(a) for any antiderivative F; integration and differentiation undo each other.'))
