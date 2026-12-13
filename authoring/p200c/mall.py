# PHY200 Electricity and Magnetism.

M('p200-m01', {'p200.coulomb': "charge and Coulomb's law", 'p200.e-field': 'electric fields', 'p200.potential': 'electric potential and energy'})

L("Charge and Coulomb's law", 18, ['p200.coulomb'], [
    ('Electric force', '''
        Charge comes in + and −; like charges repel, unlike attract. Unit: coulomb (C). An electron carries e = 1.602 × 10⁻¹⁹ C.

        **Coulomb's law**: F = k q₁q₂/r², k = 8.99 × 10⁹ N·m²/C².

        Inverse-square, like gravity, but vastly stronger: the electric repulsion between two protons is about 10³⁶ times their gravitational attraction.
    ''', 'Electric vs gravitational force', '''
        k, G, e, mp = 8.99e9, 6.674e-11, 1.602e-19, 1.673e-27
        r = 1e-15
        Fe, Fg = k * e * e / r ** 2, G * mp * mp / r ** 2
        print(f"{Fe:.3g} N", f"{Fg:.3g} N", f"{Fe / Fg:.3g}")
    '''),
    ('Superposition', '''
        With several charges, add the force **vectors** from each one. Symmetry often cancels components.

        Charge is conserved and quantised: rubbing a balloon moves electrons, it doesn't create charge.
    ''', 'Net force from two charges', '''
        import math
        k = 8.99e9
        q = 2e-6  ## test charge at the origin
        sources = [(1e-6, (0.1, 0.0)), (-3e-6, (0.0, 0.2))]
        Fx = Fy = 0.0
        for Q, (x, y) in sources:
            r = math.hypot(x, y)
            F = k * q * Q / r ** 2  ## positive = repulsive (away from the source)
            Fx += -F * x / r
            Fy += -F * y / r
        print(round(Fx, 4), round(Fy, 4))
    ''')],
    [P('Force (N, three decimals) between 1 µC and 2 µC at 0.3 m', '8.99e9*1e-6*2e-6/0.09', 'kq₁q₂/r².', tol=0.0005, unit='N'),
     P('Factor the force changes by if distance doubles', 0.25, 'Inverse square.'),
     P('Charge (nC) of 10¹⁰ electrons (magnitude, three decimals)', 1.602, '10¹⁰ × 1.602 × 10⁻¹⁹ C.', tol=0.0005, unit='nC')],
    [('Two negative charges...', ['repel', 'attract'], 0, ''),
     ('Forces from several charges combine by...', ['vector addition', 'multiplying'], 0, '')],
    ('Force on a charge in a triangle', [
        ('Charges at three corners', 'import math\nk = 8.99e9\nq0, p0 = 1e-6, (0.0, 0.0)\nothers = [(2e-6, (0.05, 0.0)), (2e-6, (0.025, 0.0433))]'),
        ('Net force magnitude on the first charge', 'Fx = Fy = 0.0\nfor Q, (x, y) in others:\n    r = math.hypot(x - p0[0], y - p0[1])\n    F = k * q0 * Q / r ** 2\n    Fx += -F * (x - p0[0]) / r\n    Fy += -F * (y - p0[1]) / r\nprint(round(math.hypot(Fx, Fy), 3))')]),
    ('Hydrogen atom', '''
        Print the electric force (N) between the proton and electron at r = 5.29e−11 m, in scientific notation with 3 significant figures (format `.3e`).
    ''', 'print(f"{8.99e9 * (1.602e-19) ** 2 / 5.29e-11 ** 2:.3e}")', 'ke²/r².'),
    ("Coulomb's law?", 'F = kq₁q₂/r²: inverse-square, repulsive for like charges.'))

L('Electric fields', 18, ['p200.e-field'], [
    ('Force per unit charge', '''
        The **field** E = F/q (N/C or V/m) is what a charge creates around itself; any other charge q placed there feels F = qE.

        Point charge: E = kQ/r², pointing away from + and toward −.

        Between parallel plates the field is uniform: E = V/d. That's how CRTs, inkjet printers and particle accelerators steer charges.
    ''', 'Field falls off with distance', '''
        k, Q = 8.99e9, 5e-9
        for r in (0.01, 0.05, 0.1, 0.5):
            print(r, round(k * Q / r ** 2, 1))
    '''),
    ('Accelerating charges', '''
        An electron in a uniform field accelerates at a = eE/m, enormous because m is tiny.

        Through a potential difference V it gains kinetic energy eV. 1 electronvolt (eV) = 1.602 × 10⁻¹⁹ J.
    ''', 'Electron speed after 100 V', '''
        import math
        e, m = 1.602e-19, 9.109e-31
        V = 100
        print(f"{math.sqrt(2 * e * V / m):.3e}")  ## m/s
    ''')],
    [P('Field (N/C) 0.1 m from 5 nC (one decimal)', '8.99e9*5e-9/0.01', 'kQ/r².', tol=0.05, unit='N/C'),
     P('Field between plates 2 mm apart at 12 V', 6000, 'V/d.', unit='V/m'),
     P('Force on 3 µC in E = 2000 N/C (three decimals)', 0.006, 'qE.', unit='N')],
    [('E points away from...', ['positive charges', 'negative charges'], 0, ''),
     ('Units of electric field?', ['N/C or V/m', 'J/C'], 0, '')],
    ('Field map', [
        ('Field of a dipole at a point', 'import math\nk = 8.99e9\ncharges = [(1e-9, (-0.01, 0.0)), (-1e-9, (0.01, 0.0))]\ndef E(x, y):\n    ex = ey = 0.0\n    for q, (cx, cy) in charges:\n        r = math.hypot(x - cx, y - cy)\n        ex += k * q * (x - cx) / r ** 3\n        ey += k * q * (y - cy) / r ** 3\n    return ex, ey'),
        ('Field along the axis between the charges', 'for x in (-0.005, 0.0, 0.005):\n    print(x, [round(c, 1) for c in E(x, 0.0)])')]),
    ('Deflection', '''
        An electron (e = 1.602e−19 C, m = 9.109e−31 kg) is in E = 500 V/m. Print its acceleration in m/s² with format `.3e`.
    ''', 'print(f"{1.602e-19 * 500 / 9.109e-31:.3e}")', 'a = eE/m.'),
    ('Electric field?', 'Force per unit charge, E = F/q; for a point charge kQ/r².'))

L('Electric potential and energy', 18, ['p200.potential'], [
    ('Energy per unit charge', '''
        **Potential** V (volts = J/C) is potential energy per unit charge. Point charge: V = kQ/r (a scalar, so adding is easy).

        Moving charge q through ΔV changes its energy by qΔV.

        The field points downhill in potential: E = −dV/dx. Equipotential surfaces are perpendicular to field lines.
    ''', 'Potential from several charges adds as numbers', '''
        import math
        k = 8.99e9
        charges = [(2e-9, (0.0, 0.0)), (-1e-9, (0.3, 0.0))]
        p = (0.1, 0.1)
        print(round(sum(k * q / math.dist(p, c) for q, c in charges), 3))
    '''),
    ('Capacitors', '''
        A capacitor stores charge Q = CV on two plates; parallel plates C = ε₀A/d. Energy stored U = ½CV².

        Capacitors buffer power supplies, set timing in circuits, and dump energy quickly (camera flashes, defibrillators).
    ''', 'Energy in a capacitor', '''
        for C, V in [(100e-6, 12), (1000e-6, 12), (100e-6, 24)]:
            print(C, V, round(0.5 * C * V * V, 4))  ## doubling V quadruples U
    ''')],
    [P('Potential (V) 0.2 m from 4 nC (one decimal)', '8.99e9*4e-9/0.2', 'kQ/r.', tol=0.05, unit='V'),
     P('Energy (J) of a 1000 µF capacitor at 12 V', 0.072, '½CV².', unit='J'),
     P('Charge on a 47 µF capacitor at 10 V (µC)', 470, 'CV.', unit='µC'),
     P('Work (J) moving 2 C through 9 V', 18, 'qΔV.', unit='J')],
    [('Field points toward...', ['lower potential', 'higher potential'], 0, ''),
     ('Doubling capacitor voltage multiplies energy by...', ['4', '2'], 0, '')],
    ('Field from potential', [
        ('Potential of a point charge and a numeric gradient', 'k, Q = 8.99e9, 1e-9\nV = lambda r: k * Q / r\nh = 1e-6'),
        ('E = −dV/dr vs kQ/r² at r = 0.05', 'r = 0.05\nprint(round(-(V(r + h) - V(r - h)) / (2 * h), 3), round(k * Q / r ** 2, 3))')]),
    ('Parallel-plate capacitor', '''
        Plates of 0.01 m² separated by 0.1 mm in air. Print C = ε₀A/d in pF (ε₀ = 8.854e−12), rounded to 2 decimals.
    ''', 'print(round(8.854e-12 * 0.01 / 1e-4 * 1e12, 2))', 'Convert F to pF.'),
    ('Potential vs field?', 'Potential is energy per charge (a scalar); the field is minus its gradient.'))

M('p200-m02', {'p200.ohm': "current, resistance and Ohm's law", 'p200.kirchhoff': "Kirchhoff's laws", 'p200.rc': 'RC circuits'})

L("Ohm's law and power", 18, ['p200.ohm'], [
    ('Current, voltage, resistance', '''
        - Current I: charge per second (A)
        - Voltage V: energy per charge pushing it (V)
        - Resistance R: opposition (Ω)

        **Ohm's law**: V = IR. **Power** P = VI = I²R = V²/R.

        Resistance of a wire R = ρL/A: longer and thinner means more resistance. That's why high-current cables are thick.
    ''', 'Power in a heater', '''
        V = 120.0
        for R in (10, 14.4, 24):
            I = V / R
            print(R, round(I, 3), round(V * I, 1))
    '''),
    ('Series and parallel', '''
        - Series: R = R₁ + R₂ + … (same current)
        - Parallel: 1/R = 1/R₁ + 1/R₂ + … (same voltage), always less than the smallest

        Household outlets are in parallel, so each device gets the full voltage. Fuses go in series so they cut everything.
    ''', 'Combining resistors', '''
        series = lambda *rs: sum(rs)
        parallel = lambda *rs: 1 / sum(1 / r for r in rs)
        print(series(100, 220), round(parallel(100, 220), 3), round(series(47, parallel(100, 100)), 3))
    ''')],
    [P('Current through 24 Ω at 12 V', 0.5, 'V/R.', unit='A'),
     P('Power at 120 V, 10 A', 1200, 'VI.', unit='W'),
     P('100 Ω ∥ 100 Ω', 50, 'Equal resistors halve.', unit='Ω'),
     P('100 Ω ∥ 220 Ω (two decimals)', '1/(1/100+1/220)', 'Product over sum.', tol=0.005, unit='Ω'),
     P('Power lost in 0.5 Ω wire carrying 20 A', 200, 'I²R.', unit='W')],
    [('Parallel combination is always...', ['less than the smallest resistor', 'more than the largest'], 0, ''),
     ('Why transmit power at high voltage?', ['Lower current means less I²R loss', 'It is safer'], 0, '')],
    ('Transmission losses', [
        ('Deliver 10 kW over 2 Ω of line at different voltages', 'P, R = 10_000.0, 2.0\nvoltages = [240, 2400, 24000]'),
        ('Loss in each case', 'for V in voltages:\n    I = P / V\n    print(V, round(I * I * R, 3))')]),
    ('Wire resistance', '''
        Copper (ρ = 1.68e−8 Ω·m), 50 m long, 1.5 mm² cross-section. Print R in ohms rounded to 4 decimals.
    ''', 'print(round(1.68e-8 * 50 / 1.5e-6, 4))', 'ρL/A with A in m².'),
    ("Ohm's law and power?", 'V = IR; P = VI = I²R = V²/R.'))

L("Kirchhoff's laws", 20, ['p200.kirchhoff'], [
    ('Conservation in circuits', '''
        - **Current law (KCL)**: current into a node = current out (charge is conserved)
        - **Voltage law (KVL)**: voltages around any closed loop sum to zero (energy is conserved)

        Together they turn any resistor network into a linear system, solved with elimination (MATH240).

        **Voltage divider**: V_out = V_in · R₂/(R₁ + R₂). The basis of sensors, volume knobs and level shifting.
    ''', 'Voltage divider', '''
        Vin, R1 = 5.0, 10_000
        for R2 in (1_000, 10_000, 47_000):
            print(R2, round(Vin * R2 / (R1 + R2), 4))
    '''),
    ('Nodal analysis', '''
        Pick a ground node. Write KCL at every other node with node voltages as unknowns: Σ(V_node − V_neighbour)/R = injected current. Solve.

        This is exactly what circuit simulators (SPICE) do, at enormous scale.
    ''', 'Two-node circuit', '''
        ## 12 V source through R1 = 2 to node A; A–B through R2 = 4; A to ground R3 = 6; B to ground R4 = 3
        from fractions import Fraction as F
        R1, R2, R3, R4, Vs = F(2), F(4), F(6), F(3), F(12)
        ## KCL at A: (A − Vs)/R1 + A/R3 + (A − B)/R2 = 0; at B: (B − A)/R2 + B/R4 = 0
        a11, a12, b1 = 1 / R1 + 1 / R3 + 1 / R2, -1 / R2, Vs / R1
        a21, a22, b2 = -1 / R2, 1 / R2 + 1 / R4, F(0)
        det = a11 * a22 - a12 * a21
        A = (b1 * a22 - a12 * b2) / det
        B = (a11 * b2 - a21 * b1) / det
        print(A, B, float(A), float(B))
    ''')],
    [P('Divider output: 5 V, R1 = 10 kΩ, R2 = 10 kΩ', 2.5, 'Half.', unit='V'),
     P('Divider output: 12 V, R1 = 2 kΩ, R2 = 1 kΩ', 4, '12·1/3.', unit='V'),
     P('Currents into a node: 3 A, 2 A in; one wire out carries...', 5, 'KCL.', unit='A')],
    [('KCL expresses conservation of...', ['charge', 'energy'], 0, ''),
     ('KVL expresses conservation of...', ['energy', 'charge'], 0, '')],
    ('General nodal solver', [
        ('Build G·v = i from a resistor list (node 0 is ground)', 'def solve(n, resistors, sources):\n    G = [[0.0] * n for _ in range(n)]\n    i = [0.0] * n\n    for a, b, R in resistors:\n        for x, y in ((a, b), (b, a)):\n            if x:\n                G[x - 1][x - 1] += 1 / R\n                if y:\n                    G[x - 1][y - 1] -= 1 / R\n    for node, cur in sources:\n        i[node - 1] += cur\n    M = [G[r] + [i[r]] for r in range(n)]\n    for c in range(n):\n        for r in range(c + 1, n):\n            f = M[r][c] / M[c][c]\n            M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]\n    v = [0.0] * n\n    for r in range(n - 1, -1, -1):\n        v[r] = (M[r][n] - sum(M[r][k] * v[k] for k in range(r + 1, n))) / M[r][r]\n    return v'),
        ('The two-node circuit with the source as a Norton current 6 A into node 1 through 2 Ω', 'print([round(x, 6) for x in solve(2, [(1, 0, 2), (1, 2, 4), (1, 0, 6), (2, 0, 3)], [(1, 6)])])')]),
    ('Sensor divider', '''
        A thermistor reads 6.8 kΩ in a divider below a 10 kΩ resistor from 3.3 V. Print V_out rounded to 4 decimals.
    ''', 'print(round(3.3 * 6800 / (10000 + 6800), 4))', 'V_in·R₂/(R₁ + R₂).'),
    ("Kirchhoff's laws?", 'KCL: currents into a node sum to zero. KVL: voltages around a loop sum to zero.'))

L('RC circuits', 18, ['p200.rc'], [
    ('Charging and discharging', '''
        A capacitor charging through a resistor: V_C(t) = V₀(1 − e^{−t/RC}). Discharging: V₀e^{−t/RC}.

        **Time constant** τ = RC. After τ: 63% charged; after 5τ: effectively full (99.3%).

        RC sets timer delays, debounces switches, and filters signals (an RC low-pass passes slow signals, blocks fast ones; cutoff f = 1/(2πRC)).
    ''', 'Charging curve', '''
        import math
        R, C, V0 = 10_000, 100e-6, 5.0
        tau = R * C
        for k in range(6):
            print(k, round(V0 * (1 - math.exp(-k)), 4))  ## at t = k·τ
    '''),
    ('Simulating the circuit', '''
        The circuit equation is dV/dt = (V_in − V)/(RC). Stepping it numerically lets you feed any input: a square wave, a noisy sensor signal.
    ''', 'Low-pass filtering a noisy signal', '''
        import math, random
        random.seed(2)
        R, C, dt = 1000, 100e-6, 1e-4
        v, out = 0.0, []
        for k in range(3000):
            vin = 1.0 + random.gauss(0, 0.5)  ## noisy 1 V
            v += (vin - v) / (R * C) * dt
            out.append(v)
        print(round(sum(out[-1000:]) / 1000, 3), round(max(out[-1000:]) - min(out[-1000:]), 3))
    ''')],
    [P('τ for 10 kΩ and 100 µF', 1, 'RC.', unit='s'),
     P('Fraction charged after one τ (four decimals)', '1-math.exp(-1)', '1 − e⁻¹.', tol=0.0001),
     P('Cutoff (Hz, two decimals) of RC = 1 kΩ, 100 nF', '1/(2*math.pi*1000*100e-9)', '1/(2πRC).', tol=0.005, unit='Hz'),
     P('Voltage left (four decimals) after 2τ discharging from 10 V', '10*math.exp(-2)', 'V₀e⁻².', tol=0.0001, unit='V')],
    [('After 5τ a capacitor is...', ['about 99% charged', 'half charged'], 0, ''),
     ('An RC low-pass filter blocks...', ['fast signals', 'slow signals'], 0, '')],
    ('Timer design', [
        ('Time to reach a threshold while charging', 'import math\n\ndef time_to(frac, R, C):\n    return -R * C * math.log(1 - frac)'),
        ('A 555-style threshold at 2/3 of supply', 'print(round(time_to(2 / 3, 47_000, 10e-6), 4))')]),
    ('Discharge time', '''
        A 2200 µF capacitor discharges from 12 V through 1 kΩ. Print the time (s) to fall to 1 V, rounded to 3 decimals.
    ''', 'import math\nprint(round(1000 * 2200e-6 * math.log(12 / 1), 3))', 't = RC ln(V₀/V).'),
    ('Time constant?', 'τ = RC: the time to reach 63% of the final value.'))

M('p200-m03', {'p200.magnetic-force': 'magnetic force on charges and currents', 'p200.b-field': 'magnetic fields from currents', 'p200.induction': "Faraday's law and induction"})

L('Magnetic force', 18, ['p200.magnetic-force'], [
    ('Moving charges feel magnets', '''
        A charge moving through a magnetic field B (tesla) feels **F = qv × B**: perpendicular to both v and B, size qvB sin θ.

        Because it is always perpendicular to motion, it does no work: it bends paths into circles of radius r = mv/(qB). That's how mass spectrometers sort ions.

        A current-carrying wire feels F = ILB sin θ: the principle of every electric motor.
    ''', 'Circle radius of a proton', '''
        m, q = 1.673e-27, 1.602e-19
        v, B = 2e6, 0.5
        print(round(m * v / (q * B), 5))  ## metres
    '''),
    ('The right-hand rule', '''
        For a positive charge: point fingers along v, curl them toward B, thumb gives F. For negative charges, reverse.

        For a wire: current direction replaces v.
    ''', 'Force on a wire', '''
        import math
        I, L, B = 8.0, 0.25, 0.4
        for deg in (90, 45, 0):
            print(deg, round(I * L * B * math.sin(math.radians(deg)), 4))
    ''')],
    [P('Force on a 1 µC charge at 1000 m/s ⟂ to 0.5 T (four decimals)', 0.0005, 'qvB.', unit='N'),
     P('Force (N) on 8 A, 0.25 m wire ⟂ to 0.4 T', 0.8, 'ILB.', unit='N'),
     P('Proton orbit radius (mm, two decimals): v = 2e6 m/s, B = 0.5 T', '1.673e-27*2e6/(1.602e-19*0.5)*1000', 'mv/qB.', tol=0.005, unit='mm')],
    [('Magnetic force on a moving charge does...', ['no work', 'positive work'], 0, 'It is always perpendicular to velocity.'),
     ('A charge moving parallel to B feels...', ['no force', 'maximum force'], 0, 'sin 0 = 0.')],
    ('Particle in a field', [
        ('Step a charge through a uniform B along z', 'q, m, B = 1.602e-19, 1.673e-27, 0.5\nvx, vy, x, y = 2e6, 0.0, 0.0, 0.0\ndt = 1e-11'),
        ('After one period, check it returns to the start', 'import math\nT = 2 * math.pi * m / (q * B)\nfor _ in range(int(T / dt)):\n    ax, ay = q / m * vy * B, -q / m * vx * B\n    vx += ax * dt\n    vy += ay * dt\n    x += vx * dt\n    y += vy * dt\nprint(round(math.hypot(x, y) * 1000, 2))')]),
    ('Cyclotron frequency', '''
        Print the cyclotron frequency f = qB/(2πm) in MHz for a proton in 1.5 T, rounded to 3 decimals.
    ''', 'import math\nprint(round(1.602e-19 * 1.5 / (2 * math.pi * 1.673e-27) / 1e6, 3))', 'Independent of speed.'),
    ('Magnetic force on a charge?', 'F = qv × B: perpendicular to motion, so it bends paths without changing speed.'))

L('Fields from currents', 18, ['p200.b-field'], [
    ('Currents make magnetic fields', '''
        - Long straight wire: B = μ₀I/(2πr), circling the wire
        - Centre of a loop: B = μ₀I/(2R)
        - Long solenoid: B = μ₀nI (n = turns per metre), uniform inside

        μ₀ = 4π × 10⁻⁷ T·m/A. Iron cores multiply B hundreds of times: electromagnets, relays, MRI.
    ''', 'Field near a power cable', '''
        import math
        mu0 = 4 * math.pi * 1e-7
        I = 100.0
        for r in (0.01, 0.1, 1.0):
            print(r, f"{mu0 * I / (2 * math.pi * r):.3e}")  ## Earth's field is ~5e-5 T
    '''),
    ('Parallel wires', '''
        Two parallel currents attract if in the same direction and repel if opposite: F/L = μ₀I₁I₂/(2πd).

        This force was the historical definition of the ampere.
    ''', 'Solenoid field', '''
        import math
        mu0 = 4 * math.pi * 1e-7
        N, L, I = 500, 0.2, 2.0
        print(round(mu0 * N / L * I * 1000, 4))  ## mT
    ''')],
    [P('B (µT, two decimals) 5 cm from a 10 A wire', '4e-7*math.pi*10/(2*math.pi*0.05)*1e6', 'μ₀I/2πr.', tol=0.005, unit='µT'),
     P('Solenoid B (mT, four decimals): 500 turns, 0.2 m, 2 A', '4e-7*math.pi*2500*2*1000', 'μ₀nI.', tol=0.0001, unit='mT'),
     P('Factor B changes by when distance from a wire triples', '1/3', '1/r.')],
    [('Parallel currents in the same direction...', ['attract', 'repel'], 0, ''),
     ('Inside a long solenoid the field is...', ['uniform', 'zero'], 0, '')],
    ('Electromagnet design', [
        ('Turns needed for a target field', 'import math\nmu0 = 4 * math.pi * 1e-7\nturns = lambda B, L, I: B * L / (mu0 * I)'),
        ('Coreless coil for 10 mT, 0.1 m long, 3 A', 'print(round(turns(0.01, 0.1, 3.0)))')]),
    ('Wire force', '''
        Two wires 1 cm apart each carry 20 A. Print the force per metre in N/m (μ₀I₁I₂/(2πd)), rounded to 5 decimals.
    ''', 'import math\nprint(round(4e-7 * math.pi * 20 * 20 / (2 * math.pi * 0.01), 5))', '2 × 10⁻⁷ · 400/0.01.'),
    ('Field of a long straight wire?', 'B = μ₀I/(2πr), circling the wire.'))

L("Faraday's law", 20, ['p200.induction'], [
    ('Changing flux makes voltage', '''
        Magnetic flux Φ = BA cos θ (weber). **Faraday's law**: a changing flux through a coil of N turns induces

        ε = −N dΦ/dt.

        **Lenz's law** (the minus sign): the induced current opposes the change. Drop a magnet through a copper pipe and it falls slowly.

        Every generator, transformer, induction cooktop and wireless charger runs on this.
    ''', 'EMF from a changing field', '''
        N, A = 200, 0.01  ## turns, m²
        B1, B2, dt = 0.0, 0.5, 0.1
        print(N * A * (B2 - B1) / dt)  ## volts
    '''),
    ('Motional EMF', '''
        A rod of length L sliding at v through B: ε = BLv. The current it drives makes a force opposing the motion: braking.

        Regenerative braking and eddy-current brakes on trains use exactly this.
    ''', 'Sliding rod', '''
        B, L, v, R = 0.8, 0.5, 4.0, 2.0
        emf = B * L * v
        I = emf / R
        print(emf, I, round(I * L * B, 4), round(emf * I, 4))  ## force opposing motion, power dissipated
    ''')],
    [P('EMF of 200 turns, 0.01 m², B from 0 to 0.5 T in 0.1 s', 10, 'NAΔB/Δt.', unit='V'),
     P('Motional EMF: B = 0.8 T, L = 0.5 m, v = 4 m/s', 1.6, 'BLv.', unit='V'),
     P('Flux through 0.02 m² at 0.3 T, 60° between B and the normal', 0.003, 'BA cos θ.', unit='Wb')],
    [("Lenz's law: induced current...", ['opposes the change in flux', 'adds to it'], 0, ''),
     ('A constant magnetic field through a stationary coil induces...', ['no EMF', 'a steady EMF'], 0, 'Flux must change.')],
    ('Generator output', [
        ('A coil rotating in a field: Φ = NBA cos ωt', 'import math\nN, B, A, f = 100, 0.2, 0.05, 50\nw = 2 * math.pi * f\nemf = lambda t: N * B * A * w * math.sin(w * t)'),
        ('Peak and RMS voltage', 'peak = N * B * A * w\nprint(round(peak, 3), round(peak / math.sqrt(2), 3))')]),
    ('Induction braking', '''
        A rod (L = 1 m) slides at 10 m/s through 0.5 T on rails with 0.5 Ω total resistance. Print the braking force (N).
    ''', 'emf = 0.5 * 1 * 10\nI = emf / 0.5\nprint(I * 1 * 0.5)', 'F = ILB with I = BLv/R.'),
    ("Faraday's law?", 'ε = −N dΦ/dt: a changing magnetic flux induces a voltage opposing the change.'))

M('p200-m04', {'p200.inductor': 'inductors and RL circuits', 'p200.motor-gen': 'motors and generators', 'p200.transformer': 'transformers and power distribution'})

L('Inductors and RL circuits', 18, ['p200.inductor'], [
    ('Electrical inertia', '''
        An inductor (a coil) resists changes in current: V = L dI/dt (henries).

        In an RL circuit current rises as I = (V/R)(1 − e^{−t/τ}), τ = L/R. Energy stored: ½LI².

        Interrupting an inductor's current suddenly makes a huge voltage spike: why relays need flyback diodes, and how ignition coils make sparks.
    ''', 'Current rise in an RL circuit', '''
        import math
        V, R, L = 12.0, 4.0, 0.2
        tau = L / R
        for k in (0, 1, 2, 5):
            print(k, round(V / R * (1 - math.exp(-k)), 4))
    '''),
    ('The spike', '''
        Cut 2 A through 0.2 H in 1 µs: V = L ΔI/Δt = 0.2 × 2/10⁻⁶ = 400,000 V (in theory; in reality something arcs). A diode across the coil lets the current decay gently instead.
    ''', 'Inductor energy', '''
        L, I = 0.2, 2.0
        print(0.5 * L * I * I, L * I / 1e-6)
    ''')],
    [P('τ for L = 0.2 H, R = 4 Ω', 0.05, 'L/R.', unit='s'),
     P('Final current: 12 V, 4 Ω', 3, 'V/R.', unit='A'),
     P('Energy in 0.5 H at 4 A', 4, '½LI².', unit='J'),
     P('Voltage across 10 mH when current changes 2 A in 1 ms', 20, 'L ΔI/Δt.', unit='V')],
    [('An inductor opposes changes in...', ['current', 'voltage'], 0, ''),
     ('A flyback diode protects against...', ['voltage spikes when switching off', 'overcurrent'], 0, '')],
    ('RL simulation', [
        ('Step L dI/dt = V − IR', 'V, R, L, dt = 12.0, 4.0, 0.2, 1e-5\nI, t = 0.0, 0.0'),
        ('Current after one time constant vs exact', 'import math\nwhile t < L / R:\n    I += (V - I * R) / L * dt\n    t += dt\nprint(round(I, 4), round(3 * (1 - math.exp(-1)), 4))')]),
    ('Rise time', '''
        Print the time (ms) for an RL circuit (L = 50 mH, R = 10 Ω) to reach 90% of final current, rounded to 3 decimals.
    ''', 'import math\nprint(round(-0.05 / 10 * math.log(0.1) * 1000, 3))', 't = −τ ln(0.1).'),
    ('Time constant of an RL circuit?', 'τ = L/R.'))

L('Motors and generators', 18, ['p200.motor-gen'], [
    ('Two directions of one machine', '''
        **Motor**: current in a coil in a magnetic field → torque (F = ILB on each side).

        **Generator**: turning a coil in a field → EMF (Faraday).

        A spinning motor also generates a **back-EMF** proportional to speed (ε = kω). That's why a stalled motor draws huge current, and why the current falls as it speeds up.
    ''', 'DC motor current vs speed', '''
        V, R, k = 12.0, 0.5, 0.02  ## supply, winding resistance, V per rad/s
        for w in (0, 200, 400, 550):
            I = (V - k * w) / R
            print(w, round(I, 2), round(k * I, 4))  ## current and torque (τ = kI)
    '''),
    ('Efficiency of a motor', '''
        Electrical power in = VI. Mechanical out = τω. Losses: I²R in the windings, friction, iron losses.

        DC motor maximum power occurs at half the no-load speed; maximum efficiency at a higher speed.
    ''', 'Motor efficiency curve', '''
        V, R, k = 12.0, 0.5, 0.02
        for w in (100, 300, 450, 550):
            I = (V - k * w) / R
            print(w, round(k * I * w / (V * I), 3))  ## friction ignored
    ''')],
    [P('Stall current: 12 V, 0.5 Ω', 24, 'V/R with no back-EMF.', unit='A'),
     P('No-load speed when k = 0.02 V·s/rad at 12 V', 600, 'V/k.', unit='rad/s'),
     P('Torque at 10 A with k = 0.02', 0.2, 'τ = kI.', unit='N·m')],
    [('Back-EMF grows with...', ['speed', 'load'], 0, ''),
     ('A stalled motor draws...', ['maximum current', 'no current'], 0, '')],
    ('Motor spin-up', [
        ('Motor with inertia J driving a load', 'V, R, k, J, b = 12.0, 0.5, 0.02, 1e-4, 1e-5\nw, t, dt = 0.0, 0.0, 1e-5'),
        ('Time to reach 95% of steady speed', 'w_ss = V * k / (k * k + R * b)\nwhile w < 0.95 * w_ss:\n    I = (V - k * w) / R\n    w += (k * I - b * w) / J * dt\n    t += dt\nprint(round(w_ss, 2), round(t, 4))')]),
    ('Mechanical power', '''
        Print the mechanical power (W) of the motor at ω = 300 rad/s (V = 12, R = 0.5, k = 0.02): P = kIω.
    ''', 'I = (12 - 0.02 * 300) / 0.5\nprint(round(0.02 * I * 300, 2))', 'I = (V − kω)/R.'),
    ('Why does a motor draw less current as it speeds up?', 'Back-EMF kω rises with speed, reducing the voltage driving current through the windings.'))

L('Transformers and power distribution', 15, ['p200.transformer'], [
    ('Changing voltage with coils', '''
        Two coils on a shared iron core: V_s/V_p = N_s/N_p, and (ideally) power in = power out, so I_s/I_p = N_p/N_s.

        Transformers only work with **AC**: they need changing flux.

        Grid: generate at ~20 kV, step up to 100s of kV for transmission (tiny current, tiny I²R loss), step down to 120/240 V at homes.
    ''', 'Step-down transformer', '''
        Np, Ns, Vp = 2000, 100, 2400.0
        Vs = Vp * Ns / Np
        P = 1200.0  ## load power
        print(Vs, P / Vs, P / Vp)  ## secondary voltage, secondary and primary current
    '''),
    ('Why the grid is AC', '''
        Before efficient power electronics, transformers were the only practical way to change voltage, and they need AC. Today high-voltage DC links are used for very long distances and undersea cables.
    ''', 'Loss at two transmission voltages', '''
        P, R = 50e6, 5.0  ## 50 MW over a line of 5 Ω
        for V in (20e3, 400e3):
            I = P / V
            print(int(V), round(I), round(I * I * R / P * 100, 3))  ## % lost
    ''')],
    [P('Secondary voltage: 2400 V, 2000:100 turns', 120, '2400·100/2000.', unit='V'),
     P('Secondary current for 1200 W at 120 V', 10, 'P/V.', unit='A'),
     P('Turns ratio Np/Ns to go from 11 kV to 230 V (two decimals)', '11000/230', 'Vp/Vs.', tol=0.005)],
    [('Transformers need...', ['AC', 'DC'], 0, 'Only changing flux induces voltage.'),
     ('Stepping voltage up makes the current...', ['smaller', 'larger'], 0, 'Power is conserved.')],
    ('Distribution planner', [
        ('Percentage loss for a power, voltage and line resistance', 'loss = lambda P, V, R: (P / V) ** 2 * R / P * 100'),
        ('Lowest standard voltage keeping loss under 2% for 10 MW over 8 Ω', 'for V in (11e3, 33e3, 66e3, 132e3):\n    print(int(V), round(loss(10e6, V, 8), 3))')]),
    ('Ideal transformer', '''
        A 230 V primary with 460 turns feeds a 12 V secondary. Print the secondary turns.
    ''', 'print(460 * 12 / 230)', 'Ns = Np·Vs/Vp.'),
    ('Transformer equations?', 'Vs/Vp = Ns/Np and, ideally, Vp·Ip = Vs·Is.'))

M('p200-m05', {'p200.ac': 'AC, RMS and phase', 'p200.impedance': 'impedance and RLC resonance', 'p200.circuit-sim': 'circuit simulation'})

L('AC and RMS', 15, ['p200.ac'], [
    ('Alternating current', '''
        Mains voltage is v(t) = V_peak sin(2πft): 60 Hz in the US, 50 Hz in most other countries.

        **RMS** (root-mean-square) is the equivalent DC heating value: V_rms = V_peak/√2 for a sine. "120 V" means 120 V RMS ≈ 170 V peak.

        Average power in a resistor: P = V_rms²/R.
    ''', 'RMS by sampling', '''
        import math
        Vp, f, n = 170.0, 60, 10_000
        samples = [Vp * math.sin(2 * math.pi * f * k / (f * n)) for k in range(n)]
        print(round(math.sqrt(sum(s * s for s in samples) / n), 3), round(Vp / math.sqrt(2), 3))
    '''),
    ('Phase', '''
        In capacitors and inductors, current and voltage are out of step: in a capacitor current **leads** voltage by 90°, in an inductor it **lags** by 90°.

        Power factor cos φ: the fraction of apparent power doing real work. Utilities penalise poor power factor.
    ''', 'Real power with a phase shift', '''
        import math
        Vrms, Irms = 230.0, 10.0
        for deg in (0, 30, 60, 90):
            print(deg, round(Vrms * Irms * math.cos(math.radians(deg)), 1))
    ''')],
    [P('V_rms of a 340 V peak sine (one decimal)', '340/math.sqrt(2)', 'Peak/√2.', tol=0.05, unit='V'),
     P('Peak of 120 V RMS (one decimal)', '120*math.sqrt(2)', '× √2.', tol=0.05, unit='V'),
     P('Average power: 120 V RMS across 60 Ω', 240, 'V²/R.', unit='W'),
     P('Real power: 230 V, 10 A, φ = 60°', 1150, 'VI cos φ.', unit='W')],
    [('In a capacitor, current...', ['leads voltage by 90°', 'lags voltage by 90°'], 0, ''),
     ('"120 V" mains refers to...', ['RMS voltage', 'peak voltage'], 0, '')],
    ('Power analyser', [
        ('Samples of voltage and a lagging current', 'import math\nn, f = 1000, 60\nv = [325 * math.sin(2 * math.pi * k / n) for k in range(n)]\ni = [14 * math.sin(2 * math.pi * k / n - math.radians(36.87)) for k in range(n)]'),
        ('Real power, apparent power, power factor', 'P = sum(a * b for a, b in zip(v, i)) / n\nS = math.sqrt(sum(a * a for a in v) / n) * math.sqrt(sum(b * b for b in i) / n)\nprint(round(P, 1), round(S, 1), round(P / S, 3))')]),
    ('Heater current', '''
        A 1500 W heater on 120 V RMS. Print the RMS current and the peak current, rounded to 3 decimals.
    ''', 'import math\nI = 1500 / 120\nprint(round(I, 3), round(I * math.sqrt(2), 3))', 'P/V, then × √2.'),
    ('What is RMS?', 'The DC value that delivers the same average power; for a sine, peak/√2.'))

L('Impedance and resonance', 20, ['p200.impedance'], [
    ('Complex resistance', '''
        With phasors (complex numbers from MATH140), each component has an **impedance**:

        - Resistor: Z = R
        - Inductor: Z = jωL
        - Capacitor: Z = 1/(jωC)

        Series and parallel rules then work exactly like resistors. |Z| gives the current size; arg Z the phase.
    ''', 'Impedance of a series RLC', '''
        import math, cmath
        R, L, C = 10.0, 0.1, 10e-6
        for f in (100, 159.15, 500):
            w = 2 * math.pi * f
            Z = R + 1j * w * L + 1 / (1j * w * C)
            print(f, round(abs(Z), 2), round(math.degrees(cmath.phase(Z)), 1))
    '''),
    ('Resonance', '''
        At ω₀ = 1/√(LC) the inductor and capacitor cancel: Z = R, current peaks. Resonant frequency f₀ = 1/(2π√(LC)).

        Radios tune by adjusting C to resonate at a station's frequency. The **quality factor** Q = (1/R)√(L/C) measures how sharp the peak is.
    ''', 'Current vs frequency', '''
        import math
        R, L, C, V = 10.0, 0.1, 10e-6, 1.0
        f0 = 1 / (2 * math.pi * math.sqrt(L * C))
        for f in (f0 * 0.5, f0 * 0.9, f0, f0 * 1.1, f0 * 2):
            w = 2 * math.pi * f
            print(round(f, 1), round(V / abs(R + 1j * (w * L - 1 / (w * C))) * 1000, 2))  ## mA
    ''')],
    [P('Resonant frequency (Hz, two decimals): L = 0.1 H, C = 10 µF', '1/(2*math.pi*math.sqrt(0.1*10e-6))', '1/(2π√LC).', tol=0.005, unit='Hz'),
     P('|Z| of a 0.1 H inductor at 50 Hz (two decimals)', '2*math.pi*50*0.1', 'ωL.', tol=0.005, unit='Ω'),
     P('|Z| of 10 µF at 50 Hz (two decimals)', '1/(2*math.pi*50*10e-6)', '1/ωC.', tol=0.005, unit='Ω'),
     P('Q of R = 10, L = 0.1, C = 10 µF', 10, '(1/R)√(L/C) = 100/10.')],
    [('At resonance a series RLC has impedance...', ['R', '0'], 0, ''),
     ("A capacitor's impedance at high frequency is...", ['small', 'large'], 0, '1/ωC.')],
    ('Bandwidth finder', [
        ('Current response of a series RLC', 'import math\nR, L, C = 10.0, 0.1, 10e-6\ncur = lambda f: 1 / abs(R + 1j * (2 * math.pi * f * L - 1 / (2 * math.pi * f * C)))\nf0 = 1 / (2 * math.pi * math.sqrt(L * C))'),
        ('Half-power points (current ≥ peak/√2) and bandwidth', 'fs = [f0 * (0.5 + k / 10000) for k in range(10001)]\nband = [f for f in fs if cur(f) >= cur(f0) / math.sqrt(2)]\nprint(round(band[-1] - band[0], 2), round(R / (2 * math.pi * L), 2))')]),
    ('Tuning', '''
        Print the capacitance (pF) needed with a 250 µH coil to resonate at 1 MHz, rounded to 2 decimals.
    ''', 'import math\nprint(round(1 / ((2 * math.pi * 1e6) ** 2 * 250e-6) * 1e12, 2))', 'C = 1/(ω²L).'),
    ('Resonant frequency of an LC circuit?', 'f₀ = 1/(2π√(LC)).'))

L('Circuit simulation', 20, ['p200.circuit-sim'], [
    ('Time-stepping a circuit', '''
        Write each component's equation and step in time:

        - Capacitor: dV_C/dt = I/C
        - Inductor: dI/dt = V_L/L

        A series RLC driven by v(t): L dI/dt = v − IR − V_C. Two state variables (I and V_C), stepped with a small Δt.

        Check against known results: resonance frequency, decay rate R/(2L).
    ''', 'Ringing of an RLC circuit', '''
        import math
        R, L, C = 2.0, 0.01, 100e-6
        I, Vc, dt = 0.0, 5.0, 1e-6  ## capacitor starts charged at 5 V
        peaks, prev, rising = [], 0.0, False
        for k in range(20000):
            I += (-Vc - I * R) / L * dt  ## semi-implicit Euler
            Vc += I / C * dt
            if prev < Vc and not rising:
                rising = True
            if rising and Vc < prev:
                peaks.append(round(prev, 3))
                rising = False
            prev = Vc
        print(peaks[:4], round(1 / (2 * math.pi * math.sqrt(L * C)), 1))
    '''),
    ('Damping regimes', '''
        Series RLC: ζ = (R/2)√(C/L).

        - ζ < 1: underdamped, rings
        - ζ = 1: critically damped, fastest without overshoot
        - ζ > 1: overdamped, sluggish

        The same mathematics as a mass-spring-damper (PHY100, MATH300): inductance ↔ mass, capacitance ↔ spring compliance, resistance ↔ friction.
    ''', 'Choosing R for critical damping', '''
        import math
        L, C = 0.01, 100e-6
        print(round(2 * math.sqrt(L / C), 3))  ## ζ = 1
    ''')],
    [P('Damping ratio for R = 2, L = 0.01, C = 100 µF', 0.1, '(R/2)√(C/L).'),
     P('R for critical damping with L = 0.01 H, C = 100 µF', 20, '2√(L/C).', unit='Ω'),
     P('Decay rate R/(2L) for R = 2, L = 0.01', 100, '2/0.02.', unit='1/s')],
    [('ζ < 1 means...', ['the circuit rings', 'no oscillation'], 0, ''),
     ('Inductance is analogous to...', ['mass', 'friction'], 0, '')],
    ('Step response', [
        ('Series RLC switched onto 10 V at t = 0', 'R, L, C = 8.0, 0.01, 100e-6\nI, Vc, dt = 0.0, 0.0, 1e-6\nmax_v = 0.0'),
        ('Overshoot of the capacitor voltage', 'for _ in range(50000):\n    I += (10 - Vc - I * R) / L * dt\n    Vc += I / C * dt\n    max_v = max(max_v, Vc)\nprint(round(max_v, 3), round(Vc, 3))')]),
    ('Energy check', '''
        A 100 µF capacitor at 5 V discharges fully through a resistor. Print the energy (J) the resistor dissipates.
    ''', 'print(0.5 * 100e-6 * 5 ** 2)', '½CV².'),
    ('How is a circuit simulated in time?', 'Write dV_C/dt = I/C and dI/dt = V_L/L, then step the state forward with a small time step.'))
