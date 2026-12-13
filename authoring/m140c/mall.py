# MATH140 Algebra II.

M('m140-m01', {'m140.poly-div': 'polynomial division and the remainder theorem', 'm140.rational-fn': 'rational functions', 'm140.radical': 'radical equations'})

L('Polynomial division', 18, ['m140.poly-div'], [
    ('Dividing polynomials', '''
        Polynomial long division works like numeric long division: divide the leading terms, multiply back, subtract, repeat.

        (x³ − 2x² − 5x + 6) ÷ (x − 1) = x² − x − 6, remainder 0.

        **Remainder theorem**: dividing p(x) by (x − a) leaves remainder p(a). So p(1) = 0 means (x − 1) is a **factor**. This is how you find roots of cubics: test candidates, then divide to get a quadratic you can solve.
    ''', 'Division as coefficient arithmetic', '''
        p = [1, -2, -5, 6]  ## x³ − 2x² − 5x + 6, highest power first
        a = 1  ## divide by (x − 1)
        out = [p[0]]
        for c in p[1:]: out.append(c + a * out[-1])  ## synthetic division: bring down, multiply, add
        print(out[:-1], "remainder", out[-1])
    ''', (4, 'What is the remainder?', ['0', '6'], 0, 'p(1) = 1 − 2 − 5 + 6 = 0.')),
    ('Using the remainder theorem', '''
        Candidates for integer roots divide the constant term (rational root theorem: ±factors of 6 here).

        Test each with p(a); every zero gives a factor. Once you have one factor of a cubic, division leaves a quadratic, and the quadratic formula finishes the job.

        In code, evaluating p(a) is Horner's method: the same loop as synthetic division.
    ''', 'Finding all roots of a cubic', '''
        p = lambda x: x**3 - 2*x**2 - 5*x + 6
        cands = [d for d in range(-6, 7) if d != 0 and 6 % d == 0]  ## divisors of the constant term
        print([a for a in cands if p(a) == 0])
    ''')],
    [P('Remainder of (x³ − 2x² − 5x + 6) ÷ (x − 3)', '27-18-15+6', 'p(3) = 27 − 18 − 15 + 6.'),
     P('Remainder of (2x³ + x − 4) ÷ (x + 2)', '2*(-8)+(-2)-4', 'p(−2) = −16 − 2 − 4.'),
     P('Largest root of x³ − 2x² − 5x + 6', 3, 'Roots −2, 1, 3.', eq='x**3-2*x**2-5*x+6 == 0'),
     P('(x² + 5x + 6) ÷ (x + 2): the constant term of the quotient', 3, 'x² + 5x + 6 = (x + 2)(x + 3).')],
    [('Dividing p(x) by (x − a) leaves remainder...', ['p(a)', 'p(0)'], 0, 'The remainder theorem.'),
     ('p(4) = 0 means...', ['(x − 4) is a factor', '(x + 4) is a factor'], 0, '')],
    ('Synthetic division function', [
        ('Divide coefficients by (x − a)', 'def synth(p, a):\n    out = [p[0]]\n    for c in p[1:]:\n        out.append(c + a * out[-1])\n    return out[:-1], out[-1]'),
        ('Divide x³ − 6x² + 11x − 6 by (x − 1)', 'print(synth([1, -6, 11, -6], 1))')]),
    ('Factor check', '''
        Print the list of integers a in range(-10, 11) for which (x − a) divides x³ − 7x + 6 (p(a) == 0).
    ''', 'print([a for a in range(-10, 11) if a**3 - 7*a + 6 == 0])', 'Evaluate the polynomial at each candidate.'),
    ('Remainder theorem?', 'p(x) ÷ (x − a) leaves remainder p(a); a zero remainder means a factor.'))

L('Rational functions', 18, ['m140.rational-fn'], [
    ('Asymptotes and holes', '''
        A rational function f(x) = p(x)/q(x) is undefined where q(x) = 0.

        - If p doesn't also vanish there: a **vertical asymptote** (the function shoots to ±∞)
        - If both vanish: a **hole** (cancel the common factor)
        - As x → ±∞: compare degrees. Equal degrees → horizontal asymptote at the ratio of leading coefficients; top lower → y = 0

        f(x) = (2x + 1)/(x − 3): vertical asymptote x = 3, horizontal asymptote y = 2.
    ''', 'Approaching the asymptotes', '''
        f = lambda x: (2*x + 1) / (x - 3)
        print([round(f(x), 2) for x in (2.9, 2.99, 3.01, 3.1)])  ## blows up near x = 3
        print([round(f(x), 4) for x in (1e3, 1e6)])  ## settles toward 2
    '''),
    ('Rational functions in engineering', '''
        Rational functions model **diminishing returns** and **saturation**: average cost (F + vx)/x, lens equations, the Michaelis-Menten rate Vx/(K + x), and transfer functions in control.

        The asymptote is usually the physical limit: the cost floor, the maximum rate.
    ''', 'A saturating rate', '''
        V, K = 120.0, 4.0  ## maximum rate and half-saturation constant
        rate = lambda x: V * x / (K + x)
        print([round(rate(x), 1) for x in (1, 4, 16, 400)])  ## half of V at x = K, then approaching V
    ''')],
    [P('Vertical asymptote of (2x + 1)/(x − 3): x = ?', 3, 'Denominator zero, numerator not.'),
     P('Horizontal asymptote of (6x² + 1)/(3x² − 5): y = ?', 2, 'Equal degrees: 6/3.'),
     P('Horizontal asymptote of 5x/(x² + 1): y = ?', 0, 'Lower degree on top.'),
     P('Rate V·x/(K + x) with V = 120, K = 4 at x = 4', '120*4/8', 'Half the maximum at x = K.')],
    [('(x² − 4)/(x − 2) at x = 2 has...', ['a hole', 'a vertical asymptote'], 0, 'The factor cancels.'),
     ('Equal degrees top and bottom give a horizontal asymptote at...', ['the ratio of leading coefficients', 'y = 0'], 0, '')],
    ('Asymptote finder', [
        ('Leading-coefficient comparison', 'def horizontal(p, q):\n    if len(p) < len(q):\n        return 0.0\n    if len(p) == len(q):\n        return p[0] / q[0]\n    return None'),
        ('Report the horizontal asymptote for three functions', 'for p, q in [([2, 1], [1, -3]), ([5, 0], [1, 0, 1]), ([1, 0, 0], [1, 1])]:\n    print(p, q, horizontal(p, q))')]),
    ('Average cost floor', '''
        Average cost is (5000 + 12x)/x. Print the value at x = 1,000,000 rounded to 3 decimals (it approaches the asymptote 12).
    ''', 'x = 1_000_000\nprint(round((5000 + 12 * x) / x, 3))', 'Large x.'),
    ('Holes vs vertical asymptotes?', 'A common factor that cancels gives a hole; a remaining zero of the denominator gives an asymptote.'))

L('Radical equations', 15, ['m140.radical'], [
    ('Squaring both sides', '''
        To solve √(x + 3) = x − 3, isolate the root, then **square both sides**:

        x + 3 = x² − 6x + 9 → x² − 7x + 6 = 0 → x = 1 or 6.

        Squaring can create **extraneous solutions**: x = 1 gives √4 = 2 but 1 − 3 = −2. Only **x = 6** works. Always check every candidate in the original equation.
    ''', 'Candidates and checks', '''
        import math
        for x in (1, 6):
            print(x, math.sqrt(x + 3), x - 3, math.sqrt(x + 3) == x - 3)  ## squaring lost the sign information
    ''', (3, 'Which candidate is real?', ['6', '1'], 0, '√9 = 3 = 6 − 3.')),
    ('Radicals in formulas', '''
        Many physics formulas contain roots: pendulum period T = 2π√(L/g), speed from energy v = √(2E/m).

        Solving for the variable under the root: square, then rearrange. T = 2π√(L/g) → L = g(T/2π)².
    ''', 'Pendulum length for a 2-second period', '''
        import math
        T, g = 2.0, 9.81
        L = g * (T / (2 * math.pi)) ** 2  ## square to remove the root
        print(round(L, 4), round(2 * math.pi * math.sqrt(L / g), 6))  ## check
    ''')],
    [P('√(x + 3) = x − 3: the valid solution', 6, 'Check both candidates.', eq='math.sqrt(x+3) == x-3'),
     P('√(2x + 1) = 5', 12, '2x + 1 = 25.', eq='math.sqrt(2*x+1) == 5'),
     P('Pendulum length (m, three decimals) for T = 2 s, g = 9.81', '9.81*(2/(2*math.pi))**2', 'L = g(T/2π)².', tol=0.001)],
    [('Why check solutions of radical equations?', ['Squaring can add extraneous roots', 'Roots are always negative'], 0, ''),
     ('Solve T = 2π√(L/g) for L.', ['L = g(T/2π)²', 'L = gT/2π'], 0, '')],
    ('Radical solver with checks', [
        ('Candidates of √(x + c) = x − d from the squared quadratic', 'import math\n\ndef candidates(c, d):\n    a, b, k = 1, -(2 * d + 1), d * d - c\n    disc = b * b - 4 * a * k\n    return [(-b + s * math.sqrt(disc)) / 2 for s in (1, -1)] if disc >= 0 else []'),
        ('Keep only the ones that satisfy the original', 'for c, d in [(3, 3), (7, 1)]:\n    good = [x for x in candidates(c, d) if x + c >= 0 and abs(math.sqrt(x + c) - (x - d)) < 1e-9]\n    print(c, d, good)')]),
    ('Speed from energy', '''
        Print the speed v = √(2E/m) for E = 450 J and m = 4 kg, rounded to 2 decimals.
    ''', 'import math\nprint(round(math.sqrt(2 * 450 / 4), 2))', '√225.'),
    ('Extraneous solution?', 'A candidate created by squaring that fails the original equation.'))

M('m140-m02', {'m140.complex': 'complex number arithmetic', 'm140.complex-roots': 'complex roots of polynomials', 'm140.polar-complex': 'magnitude, argument and polar form'})

L('Complex numbers', 18, ['m140.complex'], [
    ('Extending the number line', '''
        x² = −1 has no real solution, so define **i** with i² = −1. A **complex number** is a + bi: real part a, imaginary part b.

        Arithmetic follows algebra plus i² = −1:

        (3 + 2i)(1 − 4i) = 3 − 12i + 2i − 8i² = 3 − 10i + 8 = **11 − 10i**

        Complex numbers are not exotic: electrical engineers use them for every AC circuit, and signal processing runs on them.
    ''', 'Python has complex numbers built in', '''
        z, w = 3 + 2j, 1 - 4j  ## Python writes i as j, as engineers do
        print(z * w, z + w, z.conjugate())
        print((1j) ** 2)
    '''),
    ('Division by the conjugate', '''
        The **conjugate** of a + bi is a − bi; their product is a² + b², a real number. To divide, multiply top and bottom by the conjugate of the bottom:

        (5 + 5i)/(1 + 2i) = (5 + 5i)(1 − 2i)/5 = (15 − 5i)/5 = **3 − i**
    ''', 'Dividing', '''
        z = (5 + 5j) / (1 + 2j)
        print(z, (1 + 2j) * (1 - 2j))  ## conjugate product is real
    ''')],
    [P('Real part of (3 + 2i)(1 − 4i)', 11, '3 + 8 = 11.'),
     P('Imaginary part of (3 + 2i)(1 − 4i)', -10, '−12i + 2i.'),
     P('(1 + 2i)(1 − 2i)', 5, '1² + 2².'),
     P('i⁴', 1, 'i² · i² = (−1)(−1).')],
    [('i² equals...', ['−1', '1'], 0, ''),
     ('To divide complex numbers, multiply top and bottom by...', ['the conjugate of the denominator', 'i'], 0, '')],
    ('Complex calculator', [
        ('Two complex numbers', 'z, w = complex(3, 2), complex(1, -4)'),
        ('Print sum, product, quotient and the conjugate product', 'print(z + w, z * w, z / w)\nprint(w * w.conjugate())')]),
    ('Powers of i', '''
        Print the list `[1j ** k for k in range(8)]` with each value's real and imaginary parts rounded to integers as `(re, im)` tuples.
    ''', 'print([(round((1j ** k).real), round((1j ** k).imag)) for k in range(8)])', 'Powers of i cycle with period 4.'),
    ('Complex division?', 'Multiply numerator and denominator by the conjugate of the denominator.'))

L('Complex roots', 15, ['m140.complex-roots'], [
    ('When the discriminant is negative', '''
        x² + 2x + 5 = 0 has D = 4 − 20 = −16. With complex numbers, √−16 = 4i, so

        x = (−2 ± 4i)/2 = **−1 ± 2i**.

        Real polynomials have complex roots in **conjugate pairs**, and a degree-n polynomial always has exactly n roots counted with multiplicity (Fundamental Theorem of Algebra).
    ''', 'The quadratic formula with cmath', '''
        import cmath
        a, b, c = 1, 2, 5
        d = cmath.sqrt(b * b - 4 * a * c)  ## complex square root
        print((-b + d) / (2 * a), (-b - d) / (2 * a))
    '''),
    ('What complex roots mean physically', '''
        In a mass-spring-damper, the roots of ms² + cs + k = 0 decide the motion: real roots → slow return, complex roots −α ± βi → **oscillation** at frequency β decaying at rate α.

        The imaginary part is a frequency; the real part is growth or decay.
    ''', 'An underdamped oscillator', '''
        import cmath
        m, c, k = 1.0, 0.4, 4.0
        r = (-c + cmath.sqrt(c * c - 4 * m * k)) / (2 * m)
        print(round(r.real, 3), round(r.imag, 3))  ## decay rate 0.2, oscillation 1.99 rad/s
    ''')],
    [P('Real part of the roots of x² + 2x + 5 = 0', -1, '−b/2a.'),
     P('Positive imaginary part of those roots', 2, '√16/2.'),
     P('How many roots (with multiplicity) does a degree-5 polynomial have?', 5, 'Fundamental Theorem of Algebra.')],
    [('If 3 + i is a root of a real polynomial, so is...', ['3 − i', '−3 + i'], 0, 'Conjugate pairs.'),
     ('Complex roots of an oscillator equation mean...', ['oscillation', 'no motion'], 0, '')],
    ('Root classifier', [
        ('Roots of ax² + bx + c with cmath', 'import cmath\n\ndef roots(a, b, c):\n    d = cmath.sqrt(b * b - 4 * a * c)\n    return (-b + d) / (2 * a), (-b - d) / (2 * a)'),
        ('Classify three oscillators as oscillating or not', 'for m, c, k in [(1, 0.4, 4), (1, 5, 4), (1, 4, 4)]:\n    r = roots(m, c, k)[0]\n    print((m, c, k), "oscillates" if abs(r.imag) > 1e-12 else "no oscillation")')]),
    ('Conjugate check', '''
        Print whether the two roots of x² − 6x + 13 are conjugates (`r1 == r2.conjugate()`).
    ''', 'import cmath\nd = cmath.sqrt(36 - 52)\nr1, r2 = (6 + d) / 2, (6 - d) / 2\nprint(r1 == r2.conjugate())', 'Use cmath.sqrt.'),
    ('Fundamental Theorem of Algebra?', 'A degree-n polynomial has exactly n complex roots, counted with multiplicity.'))

L('Magnitude, argument and polar form', 18, ['m140.polar-complex'], [
    ('Complex numbers as arrows', '''
        a + bi is the point (a, b). Its **magnitude** |z| = √(a² + b²) is the length; its **argument** θ = atan2(b, a) is the angle.

        **Polar form**: z = r(cos θ + i sin θ) = re^{iθ} (Euler's formula).

        Multiplying complex numbers **multiplies magnitudes and adds angles**. That's why they describe rotations and phase shifts so neatly.
    ''', 'Magnitude and angle', '''
        import cmath, math
        z = 1 + 1j
        r, th = cmath.polar(z)
        print(round(r, 4), round(math.degrees(th), 1))
        print(cmath.rect(r, th))  ## back to rectangular form
    '''),
    ('Rotation by multiplication', '''
        Multiplying by e^{iθ} rotates a point by θ about the origin. Multiplying by i rotates by 90°.

        This replaces 2×2 rotation matrices in 2D graphics and is the basis of phasors in AC circuits (MATH330, PHY200).
    ''', 'Rotating a point by 30°', '''
        import cmath, math
        p = 4 + 0j
        q = p * cmath.exp(1j * math.radians(30))
        print(round(q.real, 4), round(q.imag, 4))  ## (4 cos 30°, 4 sin 30°)
    ''')],
    [P('|3 + 4i|', 5, '√(9 + 16).'),
     P('Argument of 1 + i in degrees', 45, 'atan2(1, 1).'),
     P('|z·w| when |z| = 3 and |w| = 2', 6, 'Magnitudes multiply.'),
     P('Angle of z·w (degrees) if arg z = 40°, arg w = 25°', 65, 'Angles add.')],
    [('Multiplying by i...', ['rotates by 90°', 'doubles the length'], 0, ''),
     ('e^{iθ} equals...', ['cos θ + i sin θ', 'cos θ − sin θ'], 0, "Euler's formula.")],
    ('Polygon by rotation', [
        ('Start at (1, 0) and a rotation by 72°', 'import cmath, math\np = 1 + 0j\nstep = cmath.exp(1j * 2 * math.pi / 5)'),
        ('Print the 5 vertices of a regular pentagon', 'for _ in range(5):\n    print(round(p.real, 3), round(p.imag, 3))\n    p *= step')]),
    ('Magnitude', '''
        Print |−5 + 12i| using `abs`.
    ''', 'print(abs(-5 + 12j))', 'abs gives the magnitude.'),
    ('What happens to magnitudes and angles when complex numbers multiply?', 'Magnitudes multiply; angles add.'))

M('m140-m03', {'m140.exp-fn': 'exponential functions', 'm140.log-laws': 'logarithm laws', 'm140.exp-eq': 'solving exponential equations'})

L('Exponential functions', 18, ['m140.exp-fn'], [
    ('Constant percentage change', '''
        f(t) = A·bᵗ changes by the **same factor** each step. b > 1 grows, 0 < b < 1 decays.

        The natural form uses e ≈ 2.71828: f(t) = A·e^{kt}. Continuous growth at rate k.

        Examples: compound interest, bacteria, radioactive decay, capacitor discharge (V = V₀e^{−t/RC}), cooling, algorithm costs like 2ⁿ.
    ''', 'Equal ratios, not equal differences', '''
        f = lambda t: 500 * 1.08 ** t
        vals = [f(t) for t in range(5)]
        print([round(b / a, 4) for a, b in zip(vals, vals[1:])])  ## constant ratio 1.08
    '''),
    ('Why e?', '''
        Compounding n times a year at rate r gives (1 + r/n)^{nt}. As n → ∞ this tends to **e^{rt}**. So e is the result of continuous compounding.

        It is also the base whose growth rate equals its own value: the derivative of eˣ is eˣ (MATH210).
    ''', 'More frequent compounding approaches e', '''
        import math
        for n in (1, 12, 365, 1_000_000):
            print(n, round((1 + 1 / n) ** n, 6))
        print(round(math.e, 6))
    ''')],
    [P('500 × 1.08² (two decimals)', '500*1.08**2', '500 × 1.1664.', tol=0.005),
     P('Decay: 80 × 0.5³', '80*0.5**3', 'Halve three times.'),
     P('V₀e^{−t/RC} with V₀ = 10, t = RC (two decimals)', '10*math.exp(-1)', 'One time constant leaves 36.8%.', tol=0.005)],
    [('An exponential has constant...', ['ratios between steps', 'differences between steps'], 0, ''),
     ('(1 + 1/n)ⁿ approaches...', ['e', '1'], 0, '')],
    ('RC discharge table', [
        ('Voltage after t seconds', 'import math\nV0, R, C = 12.0, 10_000, 100e-6\nv = lambda t: V0 * math.exp(-t / (R * C))'),
        ('Print the voltage at 0 to 5 time constants', 'for k in range(6):\n    print(k, round(v(k * R * C), 3))')]),
    ('Doubling', '''
        Print 3 × 2¹⁰ (a population of 3 that doubles 10 times).
    ''', 'print(3 * 2 ** 10)', '2¹⁰ = 1024.'),
    ('What makes a function exponential?', 'Equal steps in the input multiply the output by the same factor.'))

L('Logarithm laws', 18, ['m140.log-laws'], [
    ('Logs undo exponentials', '''
        log_b(x) is the power you raise b to, to get x. ln is log base e.

        - log(xy) = log x + log y
        - log(x/y) = log x − log y
        - log(xᵏ) = k log x
        - change of base: log_b(x) = ln x / ln b

        All follow from the exponent laws. They turn multiplication into addition, which is why slide rules and decibels work.
    ''', 'Checking the laws numerically', '''
        import math
        x, y = 40.0, 7.0
        print(math.isclose(math.log(x * y), math.log(x) + math.log(y)))
        print(math.isclose(math.log(x ** 3), 3 * math.log(x)))
        print(round(math.log(1000) / math.log(10), 6))  ## change of base
    '''),
    ('Log scales', '''
        When a quantity spans many orders of magnitude, use its log: decibels (10 log₁₀ of a power ratio), pH, magnitude scales, log-log plots.

        On a log scale, equal distances mean equal **ratios**.
    ''', 'Decibels', '''
        import math
        db = lambda ratio: 10 * math.log10(ratio)
        print([round(db(r), 1) for r in (2, 10, 100, 1e6)])  ## 3 dB per doubling
    ''')],
    [P('log₂ 64', 6, '2⁶ = 64.'),
     P('log₁₀ 0.001', -3, '10⁻³.'),
     P('ln(e⁵)', 5, 'ln undoes e^.'),
     P('log₂ 50 (three decimals, change of base)', 'math.log(50)/math.log(2)', 'ln 50 / ln 2.', tol=0.001)],
    [('log(x³) equals...', ['3 log x', 'log 3x'], 0, ''),
     ('Each 10 dB step means a power ratio of...', ['10×', '2×'], 0, '')],
    ('Log toolkit', [
        ('A change-of-base function', 'import math\nlogb = lambda x, b: math.log(x) / math.log(b)'),
        ('Bits needed to index n items: ceil(log₂ n)', 'for n in (8, 1000, 1_000_000):\n    print(n, math.ceil(logb(n, 2)))')]),
    ('Decibel gain', '''
        An amplifier turns 2 mW into 500 mW. Print the gain in dB rounded to 1 decimal.
    ''', 'import math\nprint(round(10 * math.log10(500 / 2), 1))', '10 log₁₀(250).'),
    ('Why do logs turn multiplication into addition?', 'Because exponents add when powers of the same base multiply.'))

L('Solving exponential equations', 18, ['m140.exp-eq'], [
    ('Take logs of both sides', '''
        To find when 500·1.08ᵗ = 2000:

        1.08ᵗ = 4 → t ln 1.08 = ln 4 → t = ln 4 / ln 1.08 ≈ **18.01**.

        For continuous models A e^{kt} = B: t = ln(B/A)/k.

        Half-life from a decay rate: t½ = ln 2 / k. Time constant τ = 1/k is the time to fall to 1/e ≈ 37%.
    ''', 'Solving and checking', '''
        import math
        t = math.log(4) / math.log(1.08)
        print(round(t, 3), round(500 * 1.08 ** t, 6))
    '''),
    ('Fitting an exponential from two points', '''
        Given y = 200 at t = 0 and y = 50 at t = 6: 50 = 200 e^{6k} → k = ln(0.25)/6 ≈ −0.231. Half-life ln 2/0.231 = **3 units**.

        Two measurements determine an exponential, just as two points determine a line.
    ''', 'Half-life from measurements', '''
        import math
        k = math.log(50 / 200) / 6
        print(round(k, 4), round(math.log(2) / -k, 4))
    ''')],
    [P('Years for 1.08ᵗ = 4 (two decimals)', 'math.log(4)/math.log(1.08)', 'ln 4 / ln 1.08.', tol=0.01),
     P('Solve 3ˣ = 81', 4, '3⁴ = 81.', eq='3**x == 81'),
     P('Half-life (two decimals) when k = 0.1 per hour', 'math.log(2)/0.1', 'ln 2 / k.', tol=0.01, unit='h'),
     P('Solve e^{2x} = 20 (three decimals)', 'math.log(20)/2', 'x = ln 20 / 2.', tol=0.001, eq='math.exp(2*x) == 20')],
    [('First step to solve 5ˣ = 30?', ['Take logs of both sides', 'Divide by 5'], 0, ''),
     ('Two points determine...', ['an exponential model', 'nothing'], 0, '')],
    ('Doubling-time calculator', [
        ('Time to multiply by a factor at a given rate', 'import math\n\ndef time_to(factor, rate):\n    return math.log(factor) / math.log(1 + rate)'),
        ('Time to double and to triple at 5%, 7% and 10%', 'for r in (0.05, 0.07, 0.10):\n    print(r, round(time_to(2, r), 2), round(time_to(3, r), 2))')]),
    ('Fit and predict', '''
        A culture grows from 1,000 to 8,000 in 9 hours. Fit y = 1000·e^{kt} and print y at t = 12 rounded to the nearest whole number.
    ''', 'import math\nk = math.log(8) / 9\nprint(round(1000 * math.exp(k * 12)))', 'k = ln 8 / 9.'),
    ('Half-life from a continuous rate k?', 't½ = ln 2 / k.'))

M('m140-m04', {'m140.inverse': 'inverse functions', 'm140.compose': 'composite functions', 'm140.transform': 'function transformations and parametric equations'})

L('Inverse functions', 15, ['m140.inverse'], [
    ('Undoing a function', '''
        f⁻¹ reverses f: if f(a) = b then f⁻¹(b) = a. To find it: write y = f(x), swap x and y, solve for y.

        f(x) = 3x − 4 → x = 3y − 4 → f⁻¹(x) = (x + 4)/3.

        A function has an inverse only if it is **one-to-one** (no two inputs give the same output). x² on all reals isn't; on x ≥ 0 it is, with inverse √x.
    ''', 'Round trips', '''
        f = lambda x: 3 * x - 4
        finv = lambda x: (x + 4) / 3
        print([finv(f(x)) for x in (-2, 0, 5)], [f(finv(x)) for x in (1, 8)])  ## both orders return the input
    '''),
    ('Inverses in practice', '''
        Sensor calibration gives reading = f(quantity); you need quantity = f⁻¹(reading). Temperature conversions, encryption and decryption, and logarithms (the inverse of exponentials) are all inverse pairs.

        Graphically, f⁻¹ is f reflected in the line y = x.
    ''', 'Inverting a calibration', '''
        f = lambda T: 0.01 * T + 0.5  ## volts from °C
        finv = lambda V: (V - 0.5) / 0.01  ## °C from volts
        print(round(finv(1.23), 6), round(f(finv(1.23)), 6))
    ''')],
    [P('f(x) = 3x − 4. f⁻¹(11)', 5, '(11 + 4)/3.'),
     P('f(x) = (x − 2)/5. f⁻¹(3)', 17, 'x = 5y + 2.'),
     P('f(x) = 2ˣ. f⁻¹(32)', 5, 'log₂ 32.')],
    [('An inverse exists when f is...', ['one-to-one', 'continuous'], 0, ''),
     ('The graph of f⁻¹ is f reflected in...', ['y = x', 'the x-axis'], 0, '')],
    ('Numeric inverse by bisection', [
        ('Invert any increasing function on an interval', 'def inverse(f, y, lo, hi):\n    for _ in range(60):\n        mid = (lo + hi) / 2\n        lo, hi = (mid, hi) if f(mid) < y else (lo, mid)\n    return (lo + hi) / 2'),
        ('Invert x³ + x at y = 10', 'x = inverse(lambda x: x ** 3 + x, 10, 0, 10)\nprint(round(x, 6), round(x ** 3 + x, 6))')]),
    ('Celsius inverse', '''
        f(C) = 9C/5 + 32. Print f⁻¹(212).
    ''', 'print((212 - 32) * 5 / 9)', 'Swap and solve.'),
    ('How to find an inverse?', 'Write y = f(x), swap x and y, solve for y; check f(f⁻¹(x)) = x.'))

L('Composite functions', 15, ['m140.compose'], [
    ('Functions in a pipeline', '''
        (f ∘ g)(x) = f(g(x)): apply g first, then f. Order matters: f(g(x)) ≠ g(f(x)) in general.

        f(x) = x², g(x) = x + 3: f(g(2)) = 25, g(f(2)) = 7.

        Composition is how real systems chain: sensor → amplifier → converter, or a data pipeline of transforms.
    ''', 'Order matters', '''
        f = lambda x: x ** 2
        g = lambda x: x + 3
        compose = lambda f, g: (lambda x: f(g(x)))
        print(compose(f, g)(2), compose(g, f)(2))
    '''),
    ('Decomposing', '''
        Recognising a composite is the key to the chain rule in calculus: √(3x² + 1) is √u with u = 3x² + 1.

        Practise seeing "outer" and "inner" functions.
    ''', 'Inner and outer', '''
        import math
        inner = lambda x: 3 * x ** 2 + 1
        outer = math.sqrt
        print(round(outer(inner(2)), 6), round(math.sqrt(3 * 4 + 1), 6))
    ''')],
    [P('f(x) = x², g(x) = x + 3. f(g(2))', 25, '(2 + 3)².'),
     P('Same f, g. g(f(2))', 7, '2² + 3.'),
     P('f(x) = 2x + 1. f(f(3))', 15, 'f(3) = 7, f(7) = 15.')],
    [('(f ∘ g)(x) means...', ['f(g(x))', 'g(f(x))'], 0, ''),
     ('In √(3x² + 1), the inner function is...', ['3x² + 1', '√x'], 0, '')],
    ('Pipeline builder', [
        ('Compose a list of functions, applied left to right', 'from functools import reduce\n\ndef pipeline(*fs):\n    return lambda x: reduce(lambda acc, f: f(acc), fs, x)'),
        ('Sensor → gain → offset → clamp', 'signal = pipeline(lambda v: v * 1000, lambda v: v + 50, lambda v: min(v, 4095))\nprint([signal(v) for v in (0.5, 2.0, 5.0)])')]),
    ('Composite value', '''
        With f(x) = 3x − 1 and g(x) = x², print f(g(4)) and g(f(4)) on one line.
    ''', 'f = lambda x: 3 * x - 1\ng = lambda x: x * x\nprint(f(g(4)), g(f(4)))', 'Apply the inner one first.'),
    ('Is composition commutative?', 'No: f(g(x)) and g(f(x)) usually differ.'))

L('Transformations and parametric equations', 18, ['m140.transform'], [
    ('Moving and stretching graphs', '''
        Starting from y = f(x):

        - y = f(x) + k shifts **up** by k
        - y = f(x − h) shifts **right** by h (inside the bracket, the opposite sign)
        - y = a·f(x) stretches vertically by a (a < 0 also flips)
        - y = f(bx) compresses horizontally by b

        So y = 2(x − 3)² + 1 is the parabola x² shifted right 3, up 1, stretched ×2.
    ''', 'Shifted vertex', '''
        f = lambda x: 2 * (x - 3) ** 2 + 1
        print(min(range(-10, 11), key=f), f(3))  ## vertex at (3, 1)
    '''),
    ('Parametric equations', '''
        Instead of y as a function of x, give both as functions of a parameter t: x = f(t), y = g(t). This describes motion and curves that loop back.

        A projectile: x = v cos θ · t, y = v sin θ · t − ½gt². A circle: x = cos t, y = sin t.
    ''', 'A projectile path', '''
        import math
        v, th, g = 20, math.radians(45), 9.81
        for t in (0, 0.5, 1.0, 1.5, 2.0, 2.5):
            print(t, round(v * math.cos(th) * t, 2), round(v * math.sin(th) * t - 0.5 * g * t * t, 2))
    ''')],
    [P('Vertex x-coordinate of y = 2(x − 3)² + 1', 3, 'Shift right by 3.'),
     P('y = f(x) + 4 shifts the graph up by how many units?', 4, 'Adding outside f moves every point up 4.'),
     P('Projectile range (m, one decimal) at v = 20 m/s, 45°, g = 9.81', '20**2/9.81', 'R = v² sin 2θ / g.', tol=0.05, unit='m')],
    [('y = f(x − 2) shifts the graph...', ['right 2', 'left 2'], 0, ''),
     ('Parametric equations give x and y as functions of...', ['a parameter t', 'each other'], 0, '')],
    ('Projectile solver', [
        ('Position at time t', 'import math\n\ndef pos(t, v=25, deg=30, g=9.81):\n    th = math.radians(deg)\n    return v * math.cos(th) * t, v * math.sin(th) * t - 0.5 * g * t * t'),
        ('Flight time, then landing distance', 'T = 2 * 25 * math.sin(math.radians(30)) / 9.81\nprint(round(T, 3), round(pos(T)[0], 2))')]),
    ('Circle points', '''
        Print the 4 points of x = 2cos t, y = 2sin t at t = 0, π/2, π, 3π/2, rounded to integers.
    ''', 'import math\nprint([(round(2 * math.cos(t)), round(2 * math.sin(t))) for t in (0, math.pi / 2, math.pi, 3 * math.pi / 2)])', 'Radius 2.'),
    ('f(x − h) shifts which way?', 'Right by h: the opposite of the sign inside.'))

M('m140-m05', {'m140.arith-geo': 'arithmetic and geometric sequences', 'm140.series': 'series and sums', 'm140.nonlinear': 'nonlinear systems'})

L('Arithmetic and geometric sequences', 15, ['m140.arith-geo'], [
    ('Two basic patterns', '''
        **Arithmetic**: add a constant difference d. aₙ = a₁ + (n − 1)d. (Linear growth.)

        **Geometric**: multiply by a constant ratio r. aₙ = a₁ rⁿ⁻¹. (Exponential growth.)

        Test: constant differences → arithmetic; constant ratios → geometric.
    ''', 'Identify by differences and ratios', '''
        a = [5, 9, 13, 17, 21]
        g = [3, 6, 12, 24, 48]
        print({y - x for x, y in zip(a, a[1:])}, {y / x for x, y in zip(g, g[1:])})
    '''),
    ('Formulas from patterns', '''
        Depreciation of 15% per year from $30,000 is geometric: a₁ = 30,000, r = 0.85. After 5 years: 30,000 × 0.85⁵ ≈ $13,311.

        A machine adding 40 units per week to stock is arithmetic.
    ''', 'Depreciation', '''
        value = 30_000
        print([round(value * 0.85 ** n) for n in range(6)])
    ''')],
    [P('Arithmetic: a₁ = 5, d = 4. a₂₀', '5+19*4', 'a₁ + 19d.'),
     P('Geometric: a₁ = 3, r = 2. a₁₀', '3*2**9', 'a₁ r⁹.'),
     P('$30,000 depreciating 15%/year after 2 years', '30000*0.85**2', '× 0.7225.', unit='$')],
    [('Constant ratios mean the sequence is...', ['geometric', 'arithmetic'], 0, ''),
     ('aₙ for an arithmetic sequence?', ['a₁ + (n − 1)d', 'a₁ dⁿ'], 0, '')],
    ('Sequence identifier', [
        ('Classify a list', 'def kind(xs):\n    diffs = {round(b - a, 9) for a, b in zip(xs, xs[1:])}\n    ratios = {round(b / a, 9) for a, b in zip(xs, xs[1:]) if a}\n    return "arithmetic" if len(diffs) == 1 else "geometric" if len(ratios) == 1 else "neither"'),
        ('Classify three sequences', 'for s in ([2, 5, 8, 11], [81, 27, 9, 3], [1, 4, 9, 16]):\n    print(s, kind(s))')]),
    ('Term', '''
        Print the 15th term of the geometric sequence 2, 6, 18, ...
    ''', 'print(2 * 3 ** 14)', 'a₁ r¹⁴.'),
    ('Arithmetic vs geometric?', 'Arithmetic adds a constant; geometric multiplies by a constant.'))

L('Series', 18, ['m140.series'], [
    ('Adding up a sequence', '''
        - Arithmetic series: Sₙ = n(a₁ + aₙ)/2 (average of first and last, times the count)
        - Geometric series: Sₙ = a₁(1 − rⁿ)/(1 − r)
        - Infinite geometric series with |r| < 1: S = a₁/(1 − r)

        1 + 1/2 + 1/4 + … = 2. An infinite sum can be finite.
    ''', 'Formulas against brute force', '''
        n = 100
        print(sum(range(1, n + 1)), n * (1 + n) // 2)
        a, r = 3, 0.5
        print(round(sum(a * r ** k for k in range(60)), 9), a / (1 - r))  ## partial sum approaches the limit
    '''),
    ('Series in finance and computing', '''
        Saving $200 a month at 0.5% monthly interest for 10 years is a geometric series: FV = 200(1.005¹²⁰ − 1)/0.005 ≈ $32,776.

        Doubling a dynamic array's capacity costs 1 + 2 + 4 + … + n < 2n copies in total: that's why appends are cheap on average.
    ''', 'Savings plan', '''
        p, i, n = 200, 0.005, 120
        print(round(p * ((1 + i) ** n - 1) / i, 2))
        print(round(sum(p * (1 + i) ** k for k in range(n)), 2))  ## same, month by month
    ''')],
    [P('1 + 2 + … + 200', '200*201//2', 'n(n + 1)/2.'),
     P('Sum of 3 + 6 + 12 + … (8 terms)', '3*(2**8-1)', 'a₁(rⁿ − 1)/(r − 1).'),
     P('Infinite sum 5 + 2.5 + 1.25 + …', 10, 'a/(1 − r) = 5/0.5.'),
     P('Infinite sum 0.9 + 0.09 + 0.009 + …', 1, '0.9/(1 − 0.1).')],
    [('An infinite geometric series converges when...', ['|r| < 1', 'r > 1'], 0, ''),
     ('Sum of 1..n?', ['n(n + 1)/2', 'n²'], 0, '')],
    ('Series calculator', [
        ('Geometric partial sum', 'def geo_sum(a, r, n):\n    return a * n if r == 1 else a * (1 - r ** n) / (1 - r)'),
        ('Partial sums of 1 + 1/2 + 1/4 + … approaching 2', 'for n in (1, 2, 5, 10, 30):\n    print(n, geo_sum(1, 0.5, n))')]),
    ('Repeating decimal', '''
        0.272727… = 27/100 + 27/10000 + … Print its value as a fraction using `Fraction(27, 100) / (1 - Fraction(1, 100))`.
    ''', 'from fractions import Fraction\nprint(Fraction(27, 100) / (1 - Fraction(1, 100)))', 'a = 27/100, r = 1/100.'),
    ('Infinite geometric sum?', 'a₁/(1 − r) when |r| < 1.'))

L('Nonlinear systems', 15, ['m140.nonlinear'], [
    ('Curves that cross', '''
        A nonlinear system mixes curves: y = x² − 1 and y = x + 1. Substitute: x² − 1 = x + 1 → x² − x − 2 = 0 → x = 2 or −1.

        Points: (2, 3) and (−1, 0). A line and a parabola can meet 0, 1 or 2 times; two circles up to 2 times.

        GPS positioning solves a nonlinear system: distances to satellites define spheres that intersect at your position.
    ''', 'Substitution', '''
        import math
        a, b, c = 1, -1, -2  ## x² − x − 2 = 0
        d = math.sqrt(b * b - 4 * a * c)
        xs = [(-b + d) / 2, (-b - d) / 2]
        print([(x, x + 1) for x in xs])
    '''),
    ('Numerical solving', '''
        When substitution gets messy, search numerically: define g(x) = f₁(x) − f₂(x) and find sign changes, then bisect. You built this in the workspace grapher; here it is in code.
    ''', 'Where does eˣ cross 3x?', '''
        import math
        g = lambda x: math.exp(x) - 3 * x
        xs = [i / 100 for i in range(0, 300)]
        print([round(x, 2) for x, y in zip(xs, xs[1:]) if g(x) * g(y) < 0])  ## approximate crossings
    ''')],
    [P('Larger x where y = x² − 1 meets y = x + 1', 2, 'x² − x − 2 = 0.', eq='x*x-1 == x+1'),
     P('Number of intersections of y = x² + 5 and y = 2x', 0, 'x² − 2x + 5 has D < 0.'),
     P('Positive x where x² + y² = 25 meets y = 3', 4, 'x² = 16.')],
    [('A line and a parabola can meet at most...', ['2 times', '3 times'], 0, ''),
     ('GPS finds position by intersecting...', ['spheres', 'lines'], 0, '')],
    ('Intersection finder', [
        ('Bisection for a root of g between a and b', 'def bisect(g, a, b):\n    for _ in range(60):\n        m = (a + b) / 2\n        a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)\n    return (a + b) / 2'),
        ('Both crossings of eˣ and 3x', 'import math\ng = lambda x: math.exp(x) - 3 * x\nprint(round(bisect(g, 0, 1), 6), round(bisect(g, 1, 2), 6))')]),
    ('Circle and line', '''
        Print the sorted x-coordinates where x² + y² = 25 meets y = x + 1 (solve the quadratic 2x² + 2x − 24 = 0).
    ''', 'import math\nd = math.sqrt(4 + 4 * 2 * 24)\nprint(sorted([(-2 + d) / 4, (-2 - d) / 4]))', 'x = 3 or −4.'),
    ('Solving a nonlinear system?', 'Substitute one equation into the other, or find sign changes of the difference numerically.'))
