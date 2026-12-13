# MATH330 Engineering Mathematics.

M('m330-m01', {'m330.dimensional': 'dimensional analysis', 'm330.uncertainty': 'error propagation and uncertainty', 'm330.approx': 'approximation and estimation'})

L('Dimensional analysis', 18, ['m330.dimensional'], [
    ('Units as algebra', '''
        Every equation must balance in dimensions: mass M, length L, time T, temperature Θ, current I.

        Force = MLT⁻², energy = ML²T⁻², power = ML²T⁻³, pressure = ML⁻¹T⁻².

        Uses: catch errors instantly, convert units safely, and **predict the form of a law** before solving it: the pendulum period can only be T ∝ √(L/g), because nothing else combines L and g into a time.
    ''', 'Checking dimensions with exponent tuples', '''
        dims = {"m": (1, 0, 0), "v": (0, 1, -1), "g": (0, 1, -2), "h": (0, 1, 0)}  ## (M, L, T)
        mul = lambda *ds: tuple(sum(c) for c in zip(*ds))
        power = lambda d, k: tuple(k * c for c in d)
        ke = mul(dims["m"], power(dims["v"], 2))
        pe = mul(dims["m"], dims["g"], dims["h"])
        print(ke, pe, ke == pe)
    '''),
    ('Dimensionless groups', '''
        The Buckingham π theorem: a law with n variables and k independent dimensions can be written with n − k dimensionless groups. Reynolds number, Mach number, drag coefficient: all dimensionless.

        Scale models work when the relevant dimensionless numbers match.
    ''', 'Mach number', '''
        import math
        for v in (100, 250, 400):
            print(v, round(v / math.sqrt(1.4 * 287 * 288.15), 3))  ## speed of sound from √(γRT)
    ''')],
    [P('Mass exponent of energy (ML²T⁻²)', 1, 'kg·m²/s².'),
     P('Time exponent of power', -3, 'ML²T⁻³.'),
     P('Dimensionless groups for 5 variables and 3 dimensions', 2, 'n − k.'),
     P('Speed of sound (m/s, one decimal) at 288.15 K in air', 'math.sqrt(1.4*287*288.15)', '√(γRT).', tol=0.05, unit='m/s')],
    [('If dimensions don’t balance, the equation is...', ['wrong', 'possibly fine'], 0, ''),
     ('Scale models need matching...', ['dimensionless numbers', 'sizes'], 0, '')],
    ('Dimension checker', [
        ('Dimensions as (M, L, T) tuples and a multiplier', 'D = {"N": (1, 1, -2), "m": (0, 1, 0), "s": (0, 0, 1), "kg": (1, 0, 0)}\ndef dim(*terms):\n    out = [0, 0, 0]\n    for unit, k in terms:\n        for i in range(3):\n            out[i] += k * D[unit][i]\n    return tuple(out)'),
        ('Is N·m/s a power (ML²T⁻³)?', 'print(dim(("N", 1), ("m", 1), ("s", -1)), dim(("N", 1), ("m", 1), ("s", -1)) == (1, 2, -3))')]),
    ('Pendulum law by dimensions', '''
        Assume T = C·Lᵃgᵇ. Matching L: a + b = 0; matching T: −2b = 1. Print a and b.
    ''', 'b = -1 / 2\na = -b\nprint(a, b)', 'Solve the exponent equations.'),
    ('Dimensional analysis?', 'Checking and deriving equations by requiring both sides to have the same dimensions.'))

L('Error propagation', 20, ['m330.uncertainty'], [
    ('How measurement uncertainty spreads', '''
        For f(x, y, …) with independent uncertainties:

        σ_f² ≈ (∂f/∂x)²σ_x² + (∂f/∂y)²σ_y² + …

        Shortcuts: for products and quotients, **relative** uncertainties add in quadrature; for powers, multiply the relative uncertainty by the exponent.

        Report results like 9.81 ± 0.05 m/s², with sensible significant figures.
    ''', 'Density from mass and volume', '''
        import math
        m, sm = 152.3, 0.1  ## g
        V, sV = 19.4, 0.2  ## cm³
        rho = m / V
        rel = math.sqrt((sm / m) ** 2 + (sV / V) ** 2)
        print(round(rho, 3), round(rho * rel, 3))
    '''),
    ('Monte Carlo propagation', '''
        When the formula is complicated or uncertainties are large, simulate: sample each input from its distribution, compute f many times, take the spread. It also handles correlated inputs and nonlinear effects.
    ''', 'g from a pendulum: formula vs simulation', '''
        import math, random, statistics as st
        random.seed(1)
        L, sL, T, sT = 1.000, 0.002, 2.006, 0.004
        g = 4 * math.pi ** 2 * L / T ** 2
        sg = g * math.sqrt((sL / L) ** 2 + (2 * sT / T) ** 2)
        sims = [4 * math.pi ** 2 * random.gauss(L, sL) / random.gauss(T, sT) ** 2 for _ in range(100000)]
        print(round(g, 4), round(sg, 4), round(st.stdev(sims), 4))
    ''')],
    [P('Relative uncertainty (%) of x² if x has 2%', 4, 'Exponent × 2%.', unit='%'),
     P('Relative uncertainty (%, three decimals) of a product with 3% and 4%', 5, '√(9 + 16).', tol=0.0005, unit='%'),
     P('Uncertainty of x + y: σ_x = 0.3, σ_y = 0.4', 0.5, 'Quadrature.')],
    [('Independent relative uncertainties of a product combine...', ['in quadrature', 'by simple addition always'], 0, 'Simple addition gives a worst case.'),
     ('When formulas get complicated, propagate uncertainty by...', ['Monte Carlo simulation', 'ignoring it'], 0, '')],
    ('Uncertainty calculator', [
        ('General first-order propagation with numerical partials', 'import math\ndef propagate(f, xs, sigmas, h=1e-6):\n    total = 0.0\n    for i in range(len(xs)):\n        up = list(xs)\n        dn = list(xs)\n        up[i] += h\n        dn[i] -= h\n        total += ((f(*up) - f(*dn)) / (2 * h) * sigmas[i]) ** 2\n    return f(*xs), math.sqrt(total)'),
        ('Kinetic energy ½mv² with m = 2.00 ± 0.01 kg, v = 3.50 ± 0.05 m/s', 'val, err = propagate(lambda m, v: 0.5 * m * v * v, [2.0, 3.5], [0.01, 0.05])\nprint(round(val, 4), round(err, 4))')]),
    ('Resistance', '''
        V = 12.0 ± 0.1 V, I = 2.00 ± 0.03 A. Print R = V/I and its uncertainty (relative in quadrature), rounded to 3 decimals.
    ''', 'import math\nR = 12.0 / 2.0\nprint(round(R, 3), round(R * math.sqrt((0.1 / 12) ** 2 + (0.03 / 2) ** 2), 3))', 'Relative uncertainties in quadrature.'),
    ('Propagation formula?', 'σ_f² ≈ Σ(∂f/∂xᵢ)²σᵢ² for independent inputs.'))

L('Approximation and estimation', 18, ['m330.approx'], [
    ('Good-enough answers fast', '''
        Engineering runs on approximations, each valid within limits:

        - (1 + x)ⁿ ≈ 1 + nx for small x
        - sin θ ≈ θ, cos θ ≈ 1 − θ²/2 (radians, small θ)
        - √(1 + x) ≈ 1 + x/2
        - Keep the largest terms; drop the ones 100× smaller

        **Fermi estimation**: break an unknown into factors you can guess within a factor of a few; errors partly cancel.
    ''', 'Where approximations hold', '''
        import math
        for x in (0.01, 0.1, 0.3):
            print(x, round((1 + x) ** 5, 5), round(1 + 5 * x, 5), round(math.sin(x), 5), x)
    '''),
    ('A Fermi estimate', '''
        Energy to charge every phone in a city of 2 million people per year: ~1.5 phones per person × 15 Wh/day × 365 days ≈ 16 GWh/year. Check the order of magnitude, not the decimals.
    ''', 'The estimate as code', '''
        people, phones_per, wh_per_day = 2e6, 1.5, 15
        print(f"{people * phones_per * wh_per_day * 365 / 1e9:.1f} GWh per year")
    ''')],
    [P('(1.02)¹⁰ by 1 + nx', 1.2, '1 + 10·0.02.'),
     P('√1.06 by 1 + x/2', 1.03, '1 + 0.03.'),
     P('sin(0.1) by the small-angle rule', 0.1, 'sin θ ≈ θ.'),
     P('Percentage error (two decimals) of 1 + nx for (1.3)⁵', '(1.3**5-2.5)/1.3**5*100', 'Large x: poor.', tol=0.005, unit='%')],
    [('Small-angle approximations need angles in...', ['radians', 'degrees'], 0, ''),
     ('A Fermi estimate aims for...', ['the right order of magnitude', 'exact decimals'], 0, '')],
    ('Approximation error table', [
        ('Compare exp(x) with 1 + x and 1 + x + x²/2', 'import math\nrows = [(x, math.exp(x) - (1 + x), math.exp(x) - (1 + x + x * x / 2)) for x in (0.01, 0.1, 0.5)]'),
        ('Errors in scientific format', 'for x, e1, e2 in rows:\n    print(x, f"{e1:.2e}", f"{e2:.2e}")')]),
    ('Thermal expansion', '''
        A 25 m steel rail (α = 12e−6 /K) warms by 40 K. Print the length increase in mm using ΔL ≈ αLΔT.
    ''', 'print(round(12e-6 * 25 * 40 * 1000, 2))', 'Linear approximation.'),
    ('Why approximate?', 'Simple forms valid in a known range give quick answers and insight; always check the range.'))

M('m330-m02', {'m330.complex-exp': 'complex exponentials', 'm330.phasors': 'phasors', 'm330.impedance-net': 'impedance networks'})

L('Complex exponentials', 18, ['m330.complex-exp'], [
    ('Oscillations as rotations', '''
        e^{iθ} = cos θ + i sin θ. A rotating complex number Ae^{i(ωt + φ)} has real part A cos(ωt + φ): any sinusoid is the shadow of a rotating arrow.

        Differentiating e^{iωt} multiplies by iω: calculus on sinusoids becomes multiplication. That's the reason engineers love complex numbers.
    ''', 'Real part of a rotating phasor', '''
        import cmath, math
        A, w, phi = 2.0, 3.0, math.radians(30)
        for t in (0.0, 0.5, 1.0):
            z = A * cmath.exp(1j * (w * t + phi))
            print(t, round(z.real, 6), round(A * math.cos(w * t + phi), 6))
    '''),
    ('Adding sinusoids', '''
        Two sinusoids of the same frequency add to another sinusoid. Add their complex amplitudes; read off amplitude and phase. No trig identities needed.
    ''', 'Sum of two sinusoids', '''
        import cmath, math
        z = 3 * cmath.exp(1j * 0) + 4 * cmath.exp(1j * math.pi / 2)  ## 3 cos ωt + 4 cos(ωt + 90°)
        print(round(abs(z), 6), round(math.degrees(cmath.phase(z)), 4))
    ''')],
    [P('Amplitude of 3 cos ωt + 4 cos(ωt + 90°)', 5, '|3 + 4i|.'),
     P('Phase (degrees, two decimals) of that sum', 'math.degrees(math.atan2(4,3))', 'atan2(4, 3).', tol=0.005, unit='°'),
     P('Re(e^{iπ})', -1, "Euler's identity."),
     P('|e^{iθ}|', 1, 'Unit circle.')],
    [('d/dt e^{iωt} =', ['iωe^{iωt}', 'ωe^{iωt}'], 0, ''),
     ('Same-frequency sinusoids add to...', ['another sinusoid of that frequency', 'a square wave'], 0, '')],
    ('Phasor adder', [
        ('Sum a list of (amplitude, phase in degrees) sinusoids', 'import cmath, math\ndef add(parts):\n    z = sum(a * cmath.exp(1j * math.radians(p)) for a, p in parts)\n    return round(abs(z), 4), round(math.degrees(cmath.phase(z)), 2)'),
        ('Three-phase power: three equal phases 120° apart cancel', 'print(add([(1, 0), (1, 120), (1, 240)]), add([(2, 0), (1, 60)]))')]),
    ('Polar to rectangular', '''
        Print the real and imaginary parts of 10e^{i·45°}, rounded to 4 decimals.
    ''', 'import cmath, math\nz = 10 * cmath.exp(1j * math.radians(45))\nprint(round(z.real, 4), round(z.imag, 4))', '10 cos 45°, 10 sin 45°.'),
    ("Why use e^{iωt} for oscillations?", 'Derivatives become multiplication by iω and same-frequency sinusoids add as complex numbers.'))

L('Phasors', 18, ['m330.phasors'], [
    ('Steady-state AC without differential equations', '''
        In a circuit driven at one frequency ω, every voltage and current is a sinusoid at ω. Represent each by its **phasor** (complex amplitude). Then:

        V = IZ (Ohm's law with impedances), and Kirchhoff's laws hold for phasors.

        The time signal is Re(V e^{iωt}).
    ''', 'RC circuit at 50 Hz', '''
        import cmath, math
        R, C, f, V = 1000.0, 2e-6, 50.0, 10.0
        w = 2 * math.pi * f
        Z = R + 1 / (1j * w * C)
        I = V / Z
        Vc = I / (1j * w * C)
        print(round(abs(I) * 1000, 4), round(abs(Vc), 4), round(math.degrees(cmath.phase(Vc)), 2))
    '''),
    ('Power with phasors', '''
        Complex power S = V·I*/2 (peak phasors) = P + jQ. P (watts) does work; Q (VAR) sloshes back and forth. Power factor = P/|S|.

        Capacitors are added to industrial plants to cancel the inductive Q of motors.
    ''', 'Power factor correction', '''
        import math
        P, pf_old, pf_new, V, f = 50_000.0, 0.75, 0.95, 400.0, 50.0
        Q_old = P * math.tan(math.acos(pf_old))
        Q_new = P * math.tan(math.acos(pf_new))
        C = (Q_old - Q_new) / (V * V * 2 * math.pi * f)
        print(round(Q_old), round(Q_new), round(C * 1e6, 1))  ## VAR, VAR, µF
    ''')],
    [P('|Z| (two decimals) of 1 kΩ in series with 2 µF at 50 Hz', 'abs(1000+1/(1j*2*math.pi*50*2e-6))', '|R + 1/(jωC)|.', tol=0.005, unit='Ω'),
     P('Reactive power (VAR, nearest whole) of 50 kW at pf 0.75', 'round(50000*math.tan(math.acos(0.75)))', 'P tan φ.'),
     P('Phase (degrees) of an ideal inductor’s impedance', 90, 'jωL.', unit='°')],
    [("Phasor analysis applies to...", ['steady-state single-frequency signals', 'any transient'], 0, ''),
     ('Capacitors correct power factor by...', ['cancelling inductive reactive power', 'adding real power'], 0, '')],
    ('RL filter response', [
        ('Output across R in a series RL circuit, as a function of frequency', 'import math\nR, L = 100.0, 0.05\nH = lambda f: R / (R + 1j * 2 * math.pi * f * L)'),
        ('Gain in dB at several frequencies', 'for f in (10, 100, 318, 1000, 10000):\n    print(f, round(20 * math.log10(abs(H(f))), 2))')]),
    ('Inductor current', '''
        A 230 V RMS, 50 Hz supply across a 0.5 H inductor. Print the RMS current (A), rounded to 4 decimals.
    ''', 'import math\nprint(round(230 / (2 * math.pi * 50 * 0.5), 4))', 'V/(ωL).'),
    ('What is a phasor?', 'The complex amplitude of a sinusoid at a fixed frequency; circuits then obey V = IZ.'))

L('Impedance networks', 18, ['m330.impedance-net'], [
    ('Series, parallel, dividers', '''
        Impedances combine exactly like resistors: series add; parallel 1/Z = Σ1/Zᵢ. Voltage dividers become **frequency-dependent filters**:

        - RC low-pass: H = 1/(1 + iωRC), cutoff ω_c = 1/RC, falling 20 dB per decade above
        - RC high-pass: H = iωRC/(1 + iωRC)

        At the cutoff, gain is 1/√2 (−3 dB) and phase is ∓45°.
    ''', 'Low-pass Bode data', '''
        import cmath, math
        R, C = 1000.0, 1e-6
        fc = 1 / (2 * math.pi * R * C)
        for k in (0.1, 1, 10, 100):
            H = 1 / (1 + 1j * 2 * math.pi * k * fc * R * C)
            print(round(k * fc, 1), round(20 * math.log10(abs(H)), 2), round(math.degrees(cmath.phase(H)), 1))
    '''),
    ('Second-order filters', '''
        An RLC network gives a sharper, second-order roll-off (40 dB/decade) and can resonate. Quality factor Q controls the peak. Audio crossovers, anti-aliasing filters and radio front-ends use these.
    ''', 'Band-pass RLC', '''
        import math
        R, L, C = 50.0, 1e-3, 1e-6
        f0 = 1 / (2 * math.pi * math.sqrt(L * C))
        H = lambda f: R / (R + 1j * (2 * math.pi * f * L - 1 / (2 * math.pi * f * C)))
        print(round(f0, 1), [round(abs(H(f0 * k)), 3) for k in (0.5, 0.9, 1.0, 1.1, 2.0)])
    ''')],
    [P('RC cutoff (Hz, two decimals): 1 kΩ, 1 µF', '1/(2*math.pi*1e-3)', '1/(2πRC).', tol=0.005, unit='Hz'),
     P('Low-pass gain (dB, two decimals) at the cutoff', '20*math.log10(1/math.sqrt(2))', '−3 dB.', tol=0.005, unit='dB'),
     P('Roll-off (dB per decade) of a first-order filter', 20, 'Gain ∝ 1/f.')],
    [('A first-order low-pass at its cutoff has phase...', ['−45°', '−90°'], 0, ''),
     ('Second-order filters roll off at...', ['40 dB/decade', '20 dB/decade'], 0, '')],
    ('Filter designer', [
        ('Choose C for a target cutoff with a standard resistor', 'import math\nR = 10_000\nC_for = lambda fc: 1 / (2 * math.pi * R * fc)'),
        ('Capacitors for 100 Hz, 1 kHz and 20 kHz cutoffs (nF)', 'print([round(C_for(f) * 1e9, 2) for f in (100, 1000, 20000)])')]),
    ('Parallel impedance', '''
        Print the magnitude of a 100 Ω resistor in parallel with a 10 µF capacitor at 159.15 Hz, rounded to 3 decimals.
    ''', 'import math\nZr = 100\nZc = 1 / (1j * 2 * math.pi * 159.15 * 10e-6)\nprint(round(abs(1 / (1 / Zr + 1 / Zc)), 3))', '1/Z = 1/Z₁ + 1/Z₂.'),
    ('Cutoff of an RC filter?', 'ω_c = 1/RC (f_c = 1/(2πRC)), where the gain is −3 dB.'))

M('m330-m03', {'m330.fourier-series': 'Fourier series', 'm330.dft': 'the discrete Fourier transform', 'm330.spectral': 'spectral analysis and filtering'})

L('Fourier series', 20, ['m330.fourier-series'], [
    ('Any periodic signal as sines', '''
        A periodic f(t) with period T:

        f(t) = a₀/2 + Σ (aₙ cos nω₀t + bₙ sin nω₀t), ω₀ = 2π/T,

        aₙ = (2/T)∫f cos nω₀t dt, bₙ = (2/T)∫f sin nω₀t dt (orthogonality from MATH220 makes this work).

        Square wave: (4/π)(sin t + sin 3t/3 + sin 5t/5 + …). The ~9% overshoot at jumps never disappears: the Gibbs phenomenon.
    ''', 'Coefficients by numerical integration', '''
        import math
        f = lambda t: 1.0 if (t % (2 * math.pi)) < math.pi else -1.0  ## square wave
        n_pts = 20000
        dt = 2 * math.pi / n_pts
        b = [sum(f(k * dt) * math.sin(n * k * dt) for k in range(n_pts)) * dt / math.pi for n in range(1, 6)]
        print([round(v, 4) for v in b], [round(4 / (math.pi * n), 4) if n % 2 else 0 for n in range(1, 6)])
    '''),
    ('Gibbs phenomenon', '''
        Partial sums overshoot a jump by about 9% of the jump height no matter how many terms you add; the overshoot just gets narrower. Smoothing (windowing) the coefficients removes it at the cost of a softer edge.
    ''', 'Overshoot near the jump', '''
        import math
        sq = lambda t, N: 4 / math.pi * sum(math.sin((2 * k + 1) * t) / (2 * k + 1) for k in range(N))
        for N in (5, 50, 500):
            peak = max(sq(i * 0.0005, N) for i in range(1, 2000))
            print(N, round(peak, 4))
    ''')],
    [P('b₁ (four decimals) of the ±1 square wave', '4/math.pi', '4/π.', tol=0.0001),
     P('b₂ of the square wave', 0, 'Only odd harmonics.'),
     P('Fundamental frequency (Hz) of a signal with period 20 ms', 50, '1/T.', unit='Hz'),
     P('Approximate Gibbs overshoot (%)', 9, 'About 9% of the jump.', unit='%')],
    [('Fourier coefficients come from...', ['orthogonality of sines and cosines', 'curve fitting by eye'], 0, ''),
     ('Adding more terms to a square-wave series...', ['narrows but does not remove the overshoot', 'removes the overshoot'], 0, 'Gibbs phenomenon.')],
    ('Sawtooth synthesis', [
        ('Sawtooth f(t) = t on (−π, π): bₙ = 2(−1)^{n+1}/n', 'import math\nsaw = lambda t, N: sum(2 * (-1) ** (n + 1) / n * math.sin(n * t) for n in range(1, N + 1))'),
        ('Partial sums at t = π/2 approach π/2', 'print([round(saw(math.pi / 2, N), 4) for N in (1, 5, 50, 500)], round(math.pi / 2, 4))')]),
    ('Harmonic amplitudes', '''
        Print the amplitudes of the first four odd harmonics (n = 1, 3, 5, 7) of a ±1 square wave, rounded to 4 decimals.
    ''', 'import math\nprint([round(4 / (math.pi * n), 4) for n in (1, 3, 5, 7)])', '4/(πn).'),
    ('Fourier series?', 'A periodic signal written as a sum of sines and cosines at multiples of its fundamental frequency.'))

L('The discrete Fourier transform', 20, ['m330.dft'], [
    ('Spectra of sampled data', '''
        X_k = Σₙ xₙ e^{−2πikn/N}, k = 0…N − 1. Bin k corresponds to frequency k·f_s/N. For real signals, bins above N/2 mirror those below.

        Direct computation costs N²; the **FFT** costs N log₂ N: for N = 1,048,576 that's ~50,000× faster.

        Amplitude of a sinusoid A cos(2πf₀t) in bin k: |X_k| = AN/2.
    ''', 'A DFT from scratch', '''
        import cmath, math
        N, fs = 64, 64.0
        x = [3 * math.cos(2 * math.pi * 5 * n / fs) + math.sin(2 * math.pi * 12 * n / fs) for n in range(N)]
        X = [sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N)) for k in range(N // 2)]
        print([(k, round(abs(v) * 2 / N, 3)) for k, v in enumerate(X) if abs(v) > 1e-6])
    '''),
    ('The FFT idea', '''
        Split the sum into even and odd samples: two half-size DFTs, combined with "twiddle factors". Recurse. It needs N to be a power of two in the simplest version.
    ''', 'A recursive FFT', '''
        import cmath, math
        def fft(x):
            n = len(x)
            if n == 1:
                return x
            even, odd = fft(x[0::2]), fft(x[1::2])
            tw = [cmath.exp(-2j * math.pi * k / n) * odd[k] for k in range(n // 2)]
            return [even[k] + tw[k] for k in range(n // 2)] + [even[k] - tw[k] for k in range(n // 2)]
        x = [math.cos(2 * math.pi * 3 * n / 16) for n in range(16)]
        print([round(abs(v), 3) for v in fft(x)])
    ''')],
    [P('Bin spacing (Hz): f_s = 1000, N = 250', 4, 'f_s/N.', unit='Hz'),
     P('|X_k| of 3cos at an exact bin with N = 64', 96, 'AN/2.'),
     P('Speed-up N²/(N log₂ N) for N = 1024 (two decimals)', '1024/10', 'N/log₂N.', tol=0.005)],
    [('For real signals, the DFT is...', ['symmetric (mirrored above N/2)', 'all zero above N/2'], 0, ''),
     ('The FFT reduces cost from...', ['N² to N log N', 'N to log N'], 0, '')],
    ('FFT vs direct', [
        ('Recursive FFT and direct DFT', 'import cmath, math, random\ndef fft(x):\n    n = len(x)\n    if n == 1:\n        return x\n    e, o = fft(x[0::2]), fft(x[1::2])\n    t = [cmath.exp(-2j * math.pi * k / n) * o[k] for k in range(n // 2)]\n    return [e[k] + t[k] for k in range(n // 2)] + [e[k] - t[k] for k in range(n // 2)]\ndft = lambda x: [sum(x[n] * cmath.exp(-2j * math.pi * k * n / len(x)) for n in range(len(x))) for k in range(len(x))]'),
        ('They agree on random data', 'random.seed(1)\nx = [random.gauss(0, 1) for _ in range(128)]\nprint(max(abs(a - b) for a, b in zip(fft(x), dft(x))) < 1e-9)')]),
    ('Bin of a tone', '''
        A 440 Hz tone sampled at 8000 Hz with N = 800. Print the bin index where it appears.
    ''', 'print(440 * 800 // 8000)', 'k = f·N/f_s.'),
    ('DFT bin frequency?', 'Bin k corresponds to k·f_s/N.'))

L('Spectral analysis and filtering', 20, ['m330.spectral'], [
    ('Working in the frequency domain', '''
        Filtering by spectrum: FFT, zero (or scale) unwanted bins, inverse FFT. Convolution in time = multiplication in frequency.

        Practical issues:
        - **Leakage**: non-integer cycles smear peaks; apply a window (Hann)
        - **Resolution**: f_s/N, so record longer for finer detail
        - Removing mains hum (50/60 Hz) or isolating a machine's vibration frequency
    ''', 'Removing hum by zeroing bins', '''
        import cmath, math
        N, fs = 256, 256.0
        x = [math.sin(2 * math.pi * 10 * n / fs) + 0.8 * math.sin(2 * math.pi * 60 * n / fs) for n in range(N)]
        X = [sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N)) for k in range(N)]
        for k in (60, N - 60):
            X[k] = 0
        y = [sum(X[k] * cmath.exp(2j * math.pi * k * n / N) for k in range(N)).real / N for n in range(N)]
        clean = [math.sin(2 * math.pi * 10 * n / fs) for n in range(N)]
        print(round(max(abs(a - b) for a, b in zip(y, clean)), 9))
    '''),
    ('Windowing', '''
        A Hann window w(n) = ½(1 − cos(2πn/(N − 1))) tapers the ends to zero, reducing leakage from a tone that doesn't fit an integer number of cycles.
    ''', 'Leakage with and without a window', '''
        import cmath, math
        N = 64
        x = [math.sin(2 * math.pi * 10.5 * n / N) for n in range(N)]  ## between bins
        w = [0.5 * (1 - math.cos(2 * math.pi * n / (N - 1))) for n in range(N)]
        mag = lambda s: [abs(sum(s[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N))) for k in range(N // 2)]
        a, b = mag(x), mag([xi * wi for xi, wi in zip(x, w)])
        print(round(a[20] / max(a), 4), round(b[20] / max(b), 4))  ## leakage 10 bins away
    ''')],
    [P('Frequency resolution (Hz) of a 2-second recording', 0.5, '1/T.', unit='Hz'),
     P('Hann window value at the middle (n = (N − 1)/2)', 1, '½(1 − cos π).'),
     P('Hann window value at n = 0', 0, '½(1 − cos 0).')],
    [('Windowing reduces...', ['spectral leakage', 'the sample rate'], 0, ''),
     ('Convolution in time equals...', ['multiplication in frequency', 'addition in frequency'], 0, '')],
    ('Vibration diagnosis', [
        ('A machine signal: 25 Hz shaft, 75 Hz bearing tone, noise', 'import cmath, math, random\nrandom.seed(2)\nfs, N = 512, 512\nx = [math.sin(2 * math.pi * 25 * n / fs) + 0.3 * math.sin(2 * math.pi * 75 * n / fs) + random.gauss(0, 0.3) for n in range(N)]'),
        ('The two strongest frequencies', 'mags = [(abs(sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N))), k * fs / N) for k in range(1, N // 2)]\nprint(sorted(f for _, f in sorted(mags, reverse=True)[:2]))')]),
    ('Moving average as a filter', '''
        A 4-point moving average has gain |Σₙ e^{−iωn}|/4 (n = 0..3). Print it at ω = π/2 (a quarter of the sample rate), rounded to 6 decimals.
    ''', 'import cmath, math\nw = math.pi / 2\nprint(round(abs(sum(cmath.exp(-1j * w * n) for n in range(4))) / 4, 6))', 'The four phasors cancel.'),
    ('How do you filter in the frequency domain?', 'Transform, scale or zero unwanted bins, transform back; window first to reduce leakage.'))

M('m330-m04', {'m330.transfer': 'transfer functions and responses', 'm330.feedback': 'feedback and PID control', 'm330.stability': 'stability of control systems'})

L('Transfer functions and responses', 18, ['m330.transfer'], [
    ('Systems as G(s)', '''
        A linear system's transfer function G(s) = Y(s)/U(s) (MATH300). Standard forms:

        - First-order: G = K/(τs + 1). Step response K(1 − e^{−t/τ}), 63% at t = τ.
        - Second-order: G = Kω_n²/(s² + 2ζω_n s + ω_n²). ζ and ω_n set overshoot and speed.

        Overshoot % = 100 e^{−ζπ/√(1 − ζ²)}; settling time ≈ 4/(ζω_n).
    ''', 'Second-order step response', '''
        import math
        wn, zeta = 10.0, 0.3
        y, v, dt, peak = 0.0, 0.0, 1e-4, 0.0
        for _ in range(int(3 / dt)):
            a = wn ** 2 * (1 - y) - 2 * zeta * wn * v
            v += a * dt
            y += v * dt
            peak = max(peak, y)
        print(round((peak - 1) * 100, 2), round(100 * math.exp(-zeta * math.pi / math.sqrt(1 - zeta ** 2)), 2))
    '''),
    ('Frequency response', '''
        Substitute s = iω: |G(iω)| is the gain, arg G(iω) the phase at frequency ω. Bode plots show both on log scales; engineers read stability margins from them.
    ''', 'Gain of a first-order system', '''
        import math
        K, tau = 2.0, 0.1
        for w in (1, 10, 100):
            G = K / (1j * w * tau + 1)
            print(w, round(abs(G), 4), round(math.degrees(math.atan2(G.imag, G.real)), 1))
    ''')],
    [P('Overshoot (%, two decimals) for ζ = 0.3', '100*math.exp(-0.3*math.pi/math.sqrt(1-0.09))', 'e^{−ζπ/√(1 − ζ²)}.', tol=0.005, unit='%'),
     P('Settling time (s, four decimals): ζ = 0.3, ω_n = 10', '4/3', '4/(ζω_n).', tol=0.0001, unit='s'),
     P('First-order step response fraction (four decimals) at t = τ', '1-math.exp(-1)', '1 − e⁻¹.', tol=0.0001)],
    [('Lower ζ (less damping) gives...', ['more overshoot', 'less overshoot'], 0, ''),
     ('|G(iω)| is the...', ['gain at frequency ω', 'time constant'], 0, '')],
    ('Design for overshoot', [
        ('ζ needed for a target overshoot: ζ = −ln(OS)/√(π² + ln²(OS))', 'import math\nzeta_for = lambda os: -math.log(os) / math.sqrt(math.pi ** 2 + math.log(os) ** 2)'),
        ('ζ for 20%, 10%, 5%, 1% overshoot', 'print([round(zeta_for(o), 4) for o in (0.2, 0.1, 0.05, 0.01)])')]),
    ('Natural frequency', '''
        A system has G = 25/(s² + 4s + 25). Print ω_n and ζ.
    ''', 'import math\nwn = math.sqrt(25)\nprint(wn, 4 / (2 * wn))', 'Match s² + 2ζω_n s + ω_n².'),
    ('First-order step response?', 'K(1 − e^{−t/τ}), reaching 63% at one time constant.'))

L('Feedback and PID control', 22, ['m330.feedback'], [
    ('Closing the loop', '''
        Measure the output, compare with the setpoint, act on the error e = r − y:

        u = K_p e + K_i ∫e dt + K_d de/dt

        - P: reacts to present error (alone often leaves a steady-state offset)
        - I: removes steady-state error (too much → overshoot, oscillation)
        - D: damps by reacting to the trend (amplifies noise)

        Thermostats, cruise control, drones and motor drives all run some version of PID.
    ''', 'PID on a first-order plant', '''
        def simulate(Kp, Ki, Kd, T=10.0, dt=0.001):
            y, integ, prev_e = 0.0, 0.0, 1.0
            tau, out = 1.0, []
            for k in range(int(T / dt)):
                e = 1.0 - y
                integ += e * dt
                u = Kp * e + Ki * integ + Kd * (e - prev_e) / dt
                prev_e = e
                y += (u - y) / tau * dt
                out.append(y)
            return round(max(out), 3), round(out[-1], 4)
        print(simulate(2, 0, 0), simulate(2, 2, 0), simulate(2, 2, 0.1))
    '''),
    ('Tuning and practicalities', '''
        Start with P, raise until it responds briskly; add I to remove offset; add a little D to reduce overshoot.

        Real controllers need: output limits, **anti-windup** (stop integrating while saturated), filtered derivative, and a fixed sample rate.
    ''', 'Integral windup', '''
        def run(antiwindup):
            y, integ, dt = 0.0, 0.0, 0.01
            peak = 0.0
            for _ in range(2000):
                e = 1.0 - y
                u_raw = 1.0 * e + 3.0 * integ
                u = max(-0.5, min(0.5, u_raw))  ## actuator limit
                if not antiwindup or u == u_raw:
                    integ += e * dt
                y += (u - 0.1 * y) * dt
                peak = max(peak, y)
            return round(peak, 3)
        print(run(False), run(True))
    ''')],
    [P('Steady-state output with P only: K_p = 2, plant gain 1', '2/3', 'K_p/(1 + K_p).', tol=0.0001),
     P('Steady-state error with P only, K_p = 9', 0.1, '1/(1 + K_p).'),
     P('Steady-state error with integral action', 0, 'The integral removes it.')],
    [('Which term removes steady-state error?', ['Integral', 'Derivative'], 0, ''),
     ('Anti-windup prevents...', ['the integral growing while the actuator is saturated', 'noise'], 0, '')],
    ('Cruise control', [
        ('A car: m dv/dt = u − 0.5·c·v² with force limited to ±4000 N', 'm, c = 1200.0, 0.8\ndef cruise(Kp, Ki, target=25.0, T=60.0, dt=0.01):\n    v, integ, peak = 20.0, 0.0, 0.0\n    for _ in range(int(T / dt)):\n        e = target - v\n        u = max(-4000.0, min(4000.0, Kp * e + Ki * integ))\n        if abs(u) < 4000.0:\n            integ += e * dt\n        v += (u - 0.5 * c * v * v) / m * dt\n        peak = max(peak, v)\n    return round(peak, 3), round(v, 3)'),
        ('Responses with two tunings', 'print(cruise(800, 0), cruise(800, 120))')]),
    ('P controller offset', '''
        A plant with gain 4 under proportional control K_p = 3 tracks a setpoint of 10. Print the steady-state output (K·K_p/(1 + K·K_p) × setpoint), rounded to 4 decimals.
    ''', 'print(round(4 * 3 / (1 + 4 * 3) * 10, 4))', 'Closed-loop gain.'),
    ('Roles of P, I and D?', 'P reacts to error, I removes steady-state offset, D damps by reacting to the error’s trend.'))

L('Stability', 18, ['m330.stability'], [
    ('Will it settle or run away?', '''
        A linear system is stable if all poles (roots of the closed-loop denominator) have **negative real parts**.

        Feedback can stabilise an unstable system, or destabilise a stable one if the gain is too high, especially with delays.

        Discrete-time systems (digital controllers): poles must lie inside the unit circle |z| < 1.
    ''', 'Closed-loop poles vs gain', '''
        import cmath
        ## plant 1/(s(s + 2)(s + 4)) with gain K: s³ + 6s² + 8s + K = 0
        def poles(K):
            ## Durand-Kerner root finding
            r = [complex(0.4, 0.9) ** k for k in range(3)]
            for _ in range(200):
                r = [ri - (ri ** 3 + 6 * ri ** 2 + 8 * ri + K) / ((ri - r[(i + 1) % 3]) * (ri - r[(i + 2) % 3])) for i, ri in enumerate(r)]
            return max(p.real for p in r)
        for K in (10, 40, 47, 48, 60):
            print(K, round(poles(K), 4))
    '''),
    ('Delay is dangerous', '''
        A time delay adds phase lag without reducing gain. Too much lag at the frequency where loop gain is 1 makes feedback push in the wrong direction: oscillation. Gain and phase margins quantify the safety buffer.
    ''', 'Delayed feedback oscillates', '''
        def run(delay_steps, K=1.5, dt=0.01, n=3000):
            y = [0.0] * (delay_steps + 1)
            for _ in range(n):
                e = 1.0 - y[-1 - delay_steps]
                y.append(y[-1] + (K * e - y[-1]) * dt * 5)
            tail = y[-500:]
            return round(max(tail) - min(tail), 4)
        print(run(0), run(20), run(60))
    ''')],
    [P('Critical gain K for s³ + 6s² + 8s + K (Routh: 6·8)', 48, 'Stable while K < 48.'),
     P('Is a pole at s = −2 + 3i stable? (1 yes, 0 no)', 1, 'Negative real part.'),
     P('Is a discrete pole at z = 1.1 stable? (1 yes, 0 no)', 0, 'Outside the unit circle.')],
    [('Continuous-time stability requires poles with...', ['negative real parts', 'positive real parts'], 0, ''),
     ('Adding time delay to a feedback loop tends to...', ['reduce stability', 'improve it'], 0, '')],
    ('Routh-Hurwitz for cubics', [
        ('s³ + a s² + b s + c is stable iff a, b, c > 0 and ab > c', 'stable = lambda a, b, c: a > 0 and b > 0 and c > 0 and a * b > c'),
        ('Check several gains for s³ + 6s² + 8s + K', 'print([(K, stable(6, 8, K)) for K in (10, 40, 47, 48, 60)])')]),
    ('Discrete stability', '''
        A digital filter y[n] = 1.2·y[n − 1] − 0.5·y[n − 2] + x[n] has poles at the roots of z² − 1.2z + 0.5. Print the largest pole magnitude rounded to 4 decimals.
    ''', 'import cmath\nd = cmath.sqrt(1.44 - 2)\nprint(round(max(abs((1.2 + d) / 2), abs((1.2 - d) / 2)), 4))', 'Stable if below 1.'),
    ('Stability condition?', 'All poles in the left half-plane (continuous) or inside the unit circle (discrete).'))

M('m330-m05', {'m330.coord-transform': 'coordinate transformations', 'm330.tensors': 'tensors and stress', 'm330.num-model': 'numerical modelling workflow'})

L('Coordinate transformations', 18, ['m330.coord-transform'], [
    ('Same object, different frames', '''
        - Polar/cylindrical/spherical ↔ Cartesian
        - Rotation matrices R (orthogonal, det 1): world ↔ body frame
        - Homogeneous 4×4 matrices combine rotation and translation for robotics and graphics

        Rotations about different axes don't commute: order matters. For 3D orientation, robotics often uses quaternions to avoid gimbal lock.
    ''', 'Spherical to Cartesian', '''
        import math
        def sph(r, theta, phi):  ## theta from +z, phi around z
            return (r * math.sin(theta) * math.cos(phi), r * math.sin(theta) * math.sin(phi), r * math.cos(theta))
        print([round(c, 4) for c in sph(2, math.radians(60), math.radians(45))])
    '''),
    ('Forward kinematics', '''
        A two-link robot arm: the hand position is found by chaining rotations and translations from the base.

        x = L₁cos θ₁ + L₂cos(θ₁ + θ₂), y = L₁sin θ₁ + L₂sin(θ₁ + θ₂).

        **Inverse kinematics** (angles from a target position) needs solving these equations, often numerically with Newton (MATH310).
    ''', 'Two-link arm', '''
        import math
        L1, L2 = 0.5, 0.3
        for a1, a2 in [(0, 0), (30, 45), (90, -90)]:
            t1, t2 = math.radians(a1), math.radians(a2)
            print(a1, a2, round(L1 * math.cos(t1) + L2 * math.cos(t1 + t2), 4), round(L1 * math.sin(t1) + L2 * math.sin(t1 + t2), 4))
    ''')],
    [P('x of the arm (four decimals): L₁ = 0.5, L₂ = 0.3, θ₁ = 30°, θ₂ = 45°', '0.5*math.cos(math.radians(30))+0.3*math.cos(math.radians(75))', 'Chain the links.', tol=0.0001, unit='m'),
     P('Max reach of a 0.5 m + 0.3 m arm', 0.8, 'Fully extended.', unit='m'),
     P('det of any rotation matrix', 1, 'Orthogonal, no reflection.')],
    [('Rotations about different axes...', ['do not commute', 'always commute'], 0, ''),
     ('Inverse kinematics finds...', ['joint angles for a target position', 'the position from angles'], 0, '')],
    ('Inverse kinematics', [
        ('Closed-form elbow angle from the law of cosines', 'import math\nL1, L2 = 0.5, 0.3\ndef ik(x, y):\n    c2 = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)\n    t2 = math.acos(c2)\n    t1 = math.atan2(y, x) - math.atan2(L2 * math.sin(t2), L1 + L2 * math.cos(t2))\n    return t1, t2'),
        ('Reach (0.4, 0.4) and verify', 't1, t2 = ik(0.4, 0.4)\nprint(round(math.degrees(t1), 3), round(math.degrees(t2), 3), round(L1 * math.cos(t1) + L2 * math.cos(t1 + t2), 6), round(L1 * math.sin(t1) + L2 * math.sin(t1 + t2), 6))')]),
    ('Polar conversion', '''
        Print the polar coordinates (r, θ in degrees) of the point (−3, 3), rounded to 4 decimals.
    ''', 'import math\nprint(round(math.hypot(-3, 3), 4), round(math.degrees(math.atan2(3, -3)), 4))', 'atan2 handles the quadrant.'),
    ('Forward vs inverse kinematics?', 'Forward: position from joint angles. Inverse: joint angles needed for a position.'))

L('Tensors and stress', 18, ['m330.tensors'], [
    ('Quantities with direction pairs', '''
        A **tensor** (rank 2) relates two directions: stress σᵢⱼ is the force in direction j on a surface facing direction i. In 2D it's a symmetric matrix [[σ_x, τ], [τ, σ_y]].

        Rotating axes transforms it as σ′ = RσRᵀ. Its eigenvalues are the **principal stresses** (maximum and minimum normal stress) and the eigenvectors their directions: where cracks start.

        Other tensors: inertia, strain, conductivity in anisotropic materials.
    ''', 'Principal stresses', '''
        import math
        sx, sy, txy = 80.0, 20.0, 40.0  ## MPa
        c = (sx + sy) / 2
        r = math.sqrt(((sx - sy) / 2) ** 2 + txy ** 2)
        angle = 0.5 * math.degrees(math.atan2(2 * txy, sx - sy))
        print(c + r, c - r, round(angle, 3), r)  ## σ1, σ2, direction, max shear
    '''),
    ('Rotating a stress state', '''
        The same physical stress looks different in rotated axes, but invariants don't change: trace (σ_x + σ_y) and determinant. Mohr's circle is a picture of this transformation.
    ''', 'Rotation preserves invariants', '''
        import math
        S = [[80.0, 40.0], [40.0, 20.0]]
        t = math.radians(25)
        R = [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]
        mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        RT = [[R[0][0], R[1][0]], [R[0][1], R[1][1]]]
        S2 = mm(mm(R, S), RT)
        tr = lambda A: A[0][0] + A[1][1]
        det = lambda A: A[0][0] * A[1][1] - A[0][1] * A[1][0]
        print([[round(v, 3) for v in row] for row in S2], round(tr(S2), 6), round(det(S2), 6))
    ''')],
    [P('σ₁ for σ_x = 80, σ_y = 20, τ = 40 MPa', 100, 'c + r = 50 + 50.', unit='MPa'),
     P('σ₂ for the same state', 0, 'c − r.', unit='MPa'),
     P('Max in-plane shear for that state', 50, 'r.', unit='MPa')],
    [('Principal stresses are the stress tensor’s...', ['eigenvalues', 'diagonal entries in any frame'], 0, ''),
     ('Under rotation of axes, the trace...', ['stays the same', 'changes'], 0, 'It is an invariant.')],
    ('Von Mises check', [
        ('Equivalent stress for a 2D state: √(σ₁² − σ₁σ₂ + σ₂²)', 'import math\ndef von_mises(sx, sy, txy):\n    c = (sx + sy) / 2\n    r = math.sqrt(((sx - sy) / 2) ** 2 + txy ** 2)\n    s1, s2 = c + r, c - r\n    return math.sqrt(s1 * s1 - s1 * s2 + s2 * s2)'),
        ('Safety factor against a 250 MPa yield strength for three load cases', 'for case in [(80, 20, 40), (150, -50, 60), (200, 100, 90)]:\n    vm = von_mises(*case)\n    print(case, round(vm, 2), round(250 / vm, 3))')]),
    ('Mohr centre and radius', '''
        For σ_x = 120, σ_y = −40, τ = 60 MPa, print the Mohr circle centre and radius.
    ''', 'import math\nprint((120 - 40) / 2, math.sqrt(((120 + 40) / 2) ** 2 + 60 ** 2))', 'c = (σ_x + σ_y)/2, r = √(((σ_x − σ_y)/2)² + τ²).'),
    ('What are principal stresses?', 'The eigenvalues of the stress tensor: the maximum and minimum normal stresses, on planes with no shear.'))

L('Numerical modelling workflow', 20, ['m330.num-model'], [
    ('From physics to trustworthy numbers', '''
        1. **Model**: governing equations, assumptions, boundary/initial conditions
        2. **Discretise**: grid or time step; pick a method
        3. **Verify**: does the code solve the equations correctly? (exact solutions, convergence order)
        4. **Validate**: do the equations describe reality? (compare with measurements)
        5. **Quantify uncertainty**: inputs, parameters, numerical error
        6. **Report** with assumptions stated

        Verification ≠ validation: a perfectly coded wrong model is still wrong.
    ''', 'Convergence check (verification)', '''
        import math
        def solve(n):  ## heat equation, first mode, to t = 0.05
            dx = 1 / (n - 1)
            dt = 0.25 * dx * dx
            u = [math.sin(math.pi * i * dx) for i in range(n)]
            t = 0.0
            while t < 0.05 - 1e-12:
                u = [0.0] + [u[i] + dt / dx ** 2 * (u[i + 1] - 2 * u[i] + u[i - 1]) for i in range(1, n - 1)] + [0.0]
                t += dt
            return abs(u[(n - 1) // 2] - math.exp(-math.pi ** 2 * t))
        e1, e2 = solve(21), solve(41)
        print(f"{e1:.2e}", f"{e2:.2e}", round(e1 / e2, 2))  ## ≈ 4 for second order
    '''),
    ('Sensitivity analysis', '''
        Which inputs matter? Vary each by ±10% and watch the output. Spend measurement effort on the inputs the result is most sensitive to.
    ''', 'One-at-a-time sensitivity', '''
        import math
        def cooling_time(m=0.5, c=900, h=25, A=0.03, T0=200, Tenv=25, Tt=50):
            return -m * c / (h * A) * math.log((Tt - Tenv) / (T0 - Tenv))
        base = cooling_time()
        for name in ("m", "c", "h", "A"):
            hi = cooling_time(**{name: {"m": 0.55, "c": 990, "h": 27.5, "A": 0.033}[name]})
            print(name, round((hi - base) / base * 100, 2))
    ''')],
    [P('Error ratio when Δx halves for a second-order method', 4, '2².'),
     P('Error ratio when Δx halves for a fourth-order method', 16, '2⁴.'),
     P('Change (%) in cooling time when h rises 10% (three decimals)', '(1/1.1-1)*100', 't ∝ 1/h.', tol=0.0005, unit='%')],
    [('Verification asks...', ['is the code solving the equations correctly?', 'is the model realistic?'], 0, ''),
     ('Validation compares the model with...', ['measurements', 'another run of the same code'], 0, '')],
    ('Model report', [
        ('A beam deflection model δ = FL³/(3EI) with uncertain inputs', 'import random, statistics as st\nrandom.seed(3)\ndef deflection(F, L, E, I):\n    return F * L ** 3 / (3 * E * I)\nsims = [deflection(random.gauss(1000, 50), random.gauss(2.0, 0.005), random.gauss(200e9, 10e9), random.gauss(8e-6, 0.2e-6)) for _ in range(50000)]'),
        ('Nominal value, mean and 95% range in mm', 'nominal = deflection(1000, 2.0, 200e9, 8e-6)\ns = sorted(sims)\nprint(round(nominal * 1000, 3), round(st.mean(sims) * 1000, 3), round(s[1250] * 1000, 3), round(s[48750] * 1000, 3))')]),
    ('Observed order', '''
        Errors 3.2e−3 at Δx = 0.1 and 2.0e−4 at Δx = 0.025. Print the observed order log(e₁/e₂)/log(Δx₁/Δx₂), rounded to 3 decimals.
    ''', 'import math\nprint(round(math.log(3.2e-3 / 2.0e-4) / math.log(0.1 / 0.025), 3))', 'Two halvings.'),
    ('Verification vs validation?', 'Verification: the code solves the equations right. Validation: the equations match reality.'))
