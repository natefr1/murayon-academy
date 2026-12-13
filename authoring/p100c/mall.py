# PHY100 Classical Mechanics.

M('p100-m01', {'p100.kinematics': 'position, velocity and acceleration', 'p100.const-accel': 'constant-acceleration motion', 'p100.projectile': 'projectile motion'})

L('Position, velocity and acceleration', 18, ['p100.kinematics'], [
    ('Describing motion', '''
        - **Position** x(t): where (m)
        - **Velocity** v = dx/dt: how fast position changes (m/s), with a direction
        - **Acceleration** a = dv/dt (m/s²)

        Speed is the size of velocity. Displacement is the change in position; distance travelled can be larger if you turn back.

        Going backwards: x = ∫v dt, v = ∫a dt.
    ''', 'Velocity and acceleration from a position log', '''
        t = [0, 1, 2, 3, 4]
        x = [0.0, 2.0, 8.0, 18.0, 32.0]  ## metres
        v = [(x[i + 1] - x[i - 1]) / 2 for i in range(1, 4)]  ## central differences
        a = [(x[i + 1] - 2 * x[i] + x[i - 1]) for i in range(1, 4)]  ## second differences
        print(v, a)
    '''),
    ('Units and checks', '''
        Every physics answer has units. Check them: if the units come out wrong, the formula is wrong.

        Common conversions: 1 km/h = 1/3.6 m/s; 60 mph ≈ 26.8 m/s; g ≈ 9.81 m/s².

        Estimate before computing: a car at highway speed covers about 30 metres every second.
    ''', 'Converting speeds', '''
        kmh = [36, 100, 130]
        print([round(v / 3.6, 2) for v in kmh])
        print(round(60 * 1609.344 / 3600, 2))  ## 60 mph in m/s
    ''')],
    [P('100 km/h in m/s (two decimals)', '100/3.6', 'Divide by 3.6.', tol=0.005, unit='m/s'),
     P('x(t) = 3t² m. Velocity at t = 4 s', 24, 'v = 6t.', unit='m/s'),
     P('x(t) = 3t² m. Acceleration', 6, 'a = 6.', unit='m/s²'),
     P('Walk 30 m east then 10 m west: displacement', 20, 'Net change.', unit='m')],
    [('Acceleration is the derivative of...', ['velocity', 'position'], 0, ''),
     ('Distance travelled vs displacement: which can be larger?', ['Distance', 'Displacement'], 0, '')],
    ('Motion from a sensor', [
        ('A position log at 10 Hz', 'dt = 0.1\nx = [0.5 * 2.0 * (k * dt) ** 2 for k in range(21)]  # constant 2 m/s² from rest'),
        ('Estimate v and a at t = 1 s', 'k = 10\nv = (x[k + 1] - x[k - 1]) / (2 * dt)\na = (x[k + 1] - 2 * x[k] + x[k - 1]) / dt ** 2\nprint(round(v, 6), round(a, 6))')]),
    ('Average velocity', '''
        A runner's position is [0, 3.5, 7.8, 12.0, 16.1] m at t = 0, 1, 2, 3, 4 s. Print the average velocity over the 4 seconds.
    ''', 'x = [0, 3.5, 7.8, 12.0, 16.1]\nprint((x[-1] - x[0]) / 4)', 'Δx/Δt.'),
    ('Velocity vs speed?', 'Velocity is the rate of change of position with direction; speed is its magnitude.'))

L('Constant acceleration', 20, ['p100.const-accel'], [
    ('The four equations', '''
        With constant acceleration a:

        - v = u + at
        - s = ut + ½at²
        - v² = u² + 2as
        - s = ½(u + v)t

        (u = initial velocity, s = displacement.) Pick the one that contains the three things you know and the one you want.
    ''', 'Braking distance', '''
        u = 30.0  ## m/s (108 km/h)
        a = -7.0  ## m/s², good braking on dry road
        s = (0 - u * u) / (2 * a)  ## v² = u² + 2as with v = 0
        t = (0 - u) / a
        print(round(s, 2), round(t, 2))
    '''),
    ('Reaction time matters', '''
        Total stopping distance = reaction distance (u × reaction time) + braking distance (u²/2|a|).

        Braking distance grows with **speed squared**: double the speed, four times the braking distance.
    ''', 'Stopping distance table', '''
        for kmh in (50, 80, 110, 130):
            u = kmh / 3.6
            print(kmh, round(u * 1.2 + u * u / (2 * 7.0), 1))  ## 1.2 s reaction
    ''')],
    [P('Braking distance from 30 m/s at 7 m/s² (two decimals)', '900/14', 'u²/2|a|.', tol=0.005, unit='m'),
     P('Speed after 4 s from rest at 2.5 m/s²', 10, 'v = at.', unit='m/s'),
     P('Distance in 4 s from rest at 2.5 m/s²', 20, '½at².', unit='m'),
     P('Speed after falling 20 m from rest (g = 9.81, two decimals)', 'math.sqrt(2*9.81*20)', 'v² = 2gs.', tol=0.005, unit='m/s')],
    [('Double the speed: braking distance becomes...', ['4×', '2×'], 0, 'It goes as u².'),
     ('Which equation has no time in it?', ['v² = u² + 2as', 's = ut + ½at²'], 0, '')],
    ('Stopping-distance calculator', [
        ('Total stopping distance', 'def stopping(kmh, reaction=1.2, decel=7.0):\n    u = kmh / 3.6\n    return u * reaction + u * u / (2 * decel)'),
        ('Wet road (4 m/s²) vs dry at 100 km/h', 'print(round(stopping(100), 1), round(stopping(100, decel=4.0), 1))')]),
    ('Drop time', '''
        Print the time (s) for a stone to fall 45 m from rest with g = 9.81, rounded to 3 decimals.
    ''', 'import math\nprint(round(math.sqrt(2 * 45 / 9.81), 3))', 's = ½gt².'),
    ('Why does speed matter so much for stopping?', 'Braking distance is u²/2|a|: it grows with the square of speed.'))

L('Projectile motion', 20, ['p100.projectile'], [
    ('Two independent motions', '''
        Ignoring air resistance, horizontal and vertical motion are **independent**:

        - x = (v cos θ) t: constant velocity
        - y = (v sin θ) t − ½gt²: constant acceleration downward

        Flight time on level ground T = 2v sin θ/g, range R = v² sin 2θ/g (maximum at 45°), peak height H = v² sin²θ/(2g).
    ''', 'Range for different launch angles', '''
        import math
        v, g = 25.0, 9.81
        for deg in (15, 30, 45, 60, 75):
            print(deg, round(v * v * math.sin(math.radians(2 * deg)) / g, 2))  ## complementary angles give equal range
    '''),
    ('Simulating instead of solving', '''
        Formulas only work for ideal cases. A simulation handles drag, wind and uneven ground: step the state forward by small Δt.

        With drag proportional to v², the range drops and the best angle falls below 45°.
    ''', 'Projectile with air drag', '''
        import math
        def flight(deg, k=0.0, dt=1e-4):
            x, y = 0.0, 0.0
            vx, vy = 25 * math.cos(math.radians(deg)), 25 * math.sin(math.radians(deg))
            while y >= 0:
                v = math.hypot(vx, vy)
                vx += -k * v * vx * dt
                vy += (-9.81 - k * v * vy) * dt
                x += vx * dt
                y += vy * dt
            return round(x, 2)
        print(flight(45), flight(45, k=0.01), flight(38, k=0.01))
    ''')],
    [P('Range at 25 m/s, 45° (two decimals)', '625/9.81', 'v²/g.', tol=0.005, unit='m'),
     P('Flight time at 20 m/s, 30° (three decimals)', '2*20*0.5/9.81', '2v sin θ/g.', tol=0.0005, unit='s'),
     P('Peak height at 20 m/s, 90° (two decimals)', '400/(2*9.81)', 'v²/2g.', tol=0.005, unit='m'),
     P('Angle with the same range as 30° (degrees)', 60, 'Complementary angles.')],
    [('Horizontal velocity of an ideal projectile...', ['stays constant', 'decreases'], 0, 'No horizontal force.'),
     ('With air drag, the best angle is...', ['below 45°', 'above 45°'], 0, '')],
    ('Target solver', [
        ('Range as a function of angle (no drag)', 'import math\nR = lambda deg, v=30: v * v * math.sin(math.radians(2 * deg)) / 9.81'),
        ('Lowest angle that hits a target 70 m away', 'deg = next(d / 100 for d in range(1, 4500) if R(d / 100) >= 70)\nprint(deg)')]),
    ('Cliff launch', '''
        A ball is thrown horizontally at 12 m/s off a 20 m cliff. Print how far from the base it lands (m), rounded to 2 decimals.
    ''', 'import math\nt = math.sqrt(2 * 20 / 9.81)\nprint(round(12 * t, 2))', 'Fall time from the height, then x = vt.'),
    ('Why treat x and y separately?', 'Gravity acts only vertically, so horizontal and vertical motions are independent.'))

M('p100-m02', {'p100.newton': "Newton's laws", 'p100.friction': 'friction and inclines', 'p100.circular': 'circular motion'})

L("Newton's laws", 20, ['p100.newton'], [
    ('Force causes acceleration', '''
        1. An object keeps its velocity unless a net force acts (inertia)
        2. **F_net = ma** (vector sum of forces)
        3. Forces come in equal and opposite pairs acting on **different** objects

        Weight W = mg. A 70 kg person weighs about 687 N.

        Method: draw a **free-body diagram**: every force on one object, then sum components.
    ''', 'Net force and acceleration', '''
        m = 1200.0  ## kg
        forces = [4000.0, -600.0, -900.0]  ## engine, rolling resistance, drag (N)
        F = sum(forces)
        print(F, round(F / m, 4))
    '''),
    ('Lifts and apparent weight', '''
        In a lift accelerating upward at a, the floor pushes N = m(g + a): you feel heavier. Downward: N = m(g − a). Free fall: N = 0, weightlessness.

        Scales measure the normal force, not gravity.
    ''', 'Scale readings in a lift', '''
        m, g = 70.0, 9.81
        for a in (2.0, 0.0, -2.0, -9.81):
            print(a, round(m * (g + a), 1))
    ''')],
    [P('Weight of 70 kg (g = 9.81, one decimal)', '70*9.81', 'mg.', tol=0.05, unit='N'),
     P('Acceleration of 1200 kg under 2500 N net', '2500/1200', 'F/m.', tol=0.001, unit='m/s²'),
     P('Scale reading (N) for 70 kg in a lift accelerating up at 2 m/s² (one decimal)', '70*11.81', 'm(g + a).', tol=0.05, unit='N'),
     P('Force to accelerate 5 kg at 3 m/s²', 15, 'ma.', unit='N')],
    [("Newton's third-law pair forces act on...", ['different objects', 'the same object'], 0, ''),
     ('A scale measures...', ['the normal force', 'mass directly'], 0, '')],
    ('Car acceleration run', [
        ('Forces depending on speed', 'm, F_engine = 1200.0, 4000.0\nnet = lambda v: F_engine - 200 - 0.4 * v * v'),
        ('Simulate 0 → 100 km/h', 'v, t, dt = 0.0, 0.0, 0.001\nwhile v < 100 / 3.6:\n    v += net(v) / m * dt\n    t += dt\nprint(round(t, 2))')]),
    ('Tension', '''
        A 50 kg crate is lifted by a rope with acceleration 1.5 m/s² upward. Print the rope tension T = m(g + a) in N, rounded to 1 decimal.
    ''', 'print(round(50 * (9.81 + 1.5), 1))', 'T − mg = ma.'),
    ("Newton's second law?", 'The net force equals mass times acceleration: F_net = ma.'))

L('Friction and inclines', 20, ['p100.friction'], [
    ('Friction', '''
        Friction opposes sliding: f ≤ μN.

        - **Static** friction (μs) holds things still, up to μsN
        - **Kinetic** friction (μk) acts while sliding, ≈ μkN, usually μk < μs

        That's why something hard to start pushing gets easier once moving, and why ABS (keeping wheels from locking) stops cars shorter.
    ''', 'Will it slide?', '''
        m, g, mu_s, mu_k = 40.0, 9.81, 0.5, 0.35
        N = m * g
        for push in (150, 200, 250):
            moves = push > mu_s * N
            a = (push - mu_k * N) / m if moves else 0.0
            print(push, moves, round(a, 3))
    '''),
    ('Inclines', '''
        On a slope at angle θ, split gravity: mg sin θ down the slope, mg cos θ into it (so N = mg cos θ).

        A block stays put if tan θ ≤ μs. Sliding: a = g(sin θ − μk cos θ).

        Measure μs by tilting until it slides: μs = tan θ.
    ''', 'Acceleration down a ramp', '''
        import math
        g, mu_k = 9.81, 0.2
        for deg in (10, 20, 30, 45):
            th = math.radians(deg)
            a = g * (math.sin(th) - mu_k * math.cos(th))
            print(deg, round(max(a, 0), 3))
    ''')],
    [P('Max static friction on 40 kg with μs = 0.5 (one decimal)', '0.5*40*9.81', 'μsmg.', tol=0.05, unit='N'),
     P('Slip angle for μs = 0.6 (degrees, one decimal)', 'math.degrees(math.atan(0.6))', 'tan θ = μs.', tol=0.05),
     P('Acceleration down a frictionless 30° slope (three decimals)', '9.81*0.5', 'g sin θ.', tol=0.0005, unit='m/s²'),
     P('Normal force on 10 kg on a 60° slope (two decimals)', '10*9.81*0.5', 'mg cos θ.', tol=0.005, unit='N')],
    [('Usually μk compared to μs is...', ['smaller', 'larger'], 0, ''),
     ('On a slope, N equals...', ['mg cos θ', 'mg sin θ'], 0, '')],
    ('Ramp simulator', [
        ('Slide a block down a 4 m ramp at 25°', 'import math\ng, mu, th = 9.81, 0.25, math.radians(25)\na = g * (math.sin(th) - mu * math.cos(th))'),
        ('Time and speed at the bottom', 't = math.sqrt(2 * 4 / a)\nprint(round(a, 4), round(t, 3), round(a * t, 3))')]),
    ('Pushing a crate', '''
        Push 300 N on an 50 kg crate with μk = 0.4. Print the acceleration (m/s²) rounded to 3 decimals.
    ''', 'print(round((300 - 0.4 * 50 * 9.81) / 50, 3))', '(F − μkmg)/m.'),
    ('How do you measure μs with a ramp?', 'Tilt it until the object just slides: μs = tan θ.'))

L('Circular motion', 18, ['p100.circular'], [
    ('Turning needs a force', '''
        Moving in a circle at constant speed v still means **accelerating**: the direction changes. The acceleration points to the centre:

        a = v²/r = ω²r, needing a net inward force F = mv²/r.

        That force is supplied by something real: tension, friction (cars cornering), gravity (orbits), the normal force (banked tracks).
    ''', 'Maximum cornering speed on a flat road', '''
        import math
        mu, g = 0.8, 9.81
        for r in (20, 50, 100):
            v = math.sqrt(mu * g * r)  ## friction provides mv²/r ≤ μmg
            print(r, round(v, 2), round(v * 3.6, 1))
    '''),
    ('Orbits', '''
        For a circular orbit gravity provides the centripetal force: GMm/r² = mv²/r → v = √(GM/r).

        The International Space Station at ~420 km altitude moves at about 7.66 km/s, completing an orbit in ~93 minutes.
    ''', 'Orbital speed and period', '''
        import math
        GM = 3.986e14  ## Earth
        r = 6.371e6 + 420e3
        v = math.sqrt(GM / r)
        print(round(v), round(2 * math.pi * r / v / 60, 1))
    ''')],
    [P('Centripetal acceleration at 20 m/s, r = 50 m', 8, 'v²/r.', unit='m/s²'),
     P('Max speed (m/s, two decimals) on r = 50 m, μ = 0.8', 'math.sqrt(0.8*9.81*50)', '√(μgr).', tol=0.005, unit='m/s'),
     P('Centripetal force on 1000 kg at 15 m/s, r = 45 m', 5000, 'mv²/r.', unit='N'),
     P('ω (rad/s) for 120 rpm (three decimals)', '120*2*math.pi/60', '2π·rev/s.', tol=0.0005)],
    [('In uniform circular motion, acceleration points...', ['toward the centre', 'along the velocity'], 0, ''),
     ('Cornering grip on a flat road comes from...', ['friction', 'a centrifugal force'], 0, 'Centrifugal "force" is the inertial feeling, not a real force.')],
    ('Banked track', [
        ('Ideal speed on a bank (no friction needed): v = √(rg tan θ)', 'import math\nideal = lambda r, deg: math.sqrt(r * 9.81 * math.tan(math.radians(deg)))'),
        ('Speeds for a 200 m curve at several banks', 'for deg in (5, 10, 20, 30):\n    print(deg, round(ideal(200, deg) * 3.6, 1))')]),
    ('Geostationary radius', '''
        A geostationary orbit has period 86164 s. From GM/r² = ω²r, print r in km rounded to the nearest km (GM = 3.986e14).
    ''', 'import math\nw = 2 * math.pi / 86164\nprint(round((3.986e14 / w ** 2) ** (1 / 3) / 1000))', 'r³ = GM/ω².'),
    ('Centripetal force?', 'The net inward force mv²/r needed for circular motion, supplied by a real force.'))

M('p100-m03', {'p100.energy': 'work, kinetic and potential energy', 'p100.power': 'power and efficiency', 'p100.momentum': 'momentum, impulse and collisions'})

L('Work and energy', 20, ['p100.energy'], [
    ('Energy accounting', '''
        - Work W = Fd cos θ (J)
        - Kinetic energy KE = ½mv²
        - Gravitational PE = mgh
        - Spring PE = ½kx²

        **Work-energy theorem**: net work = ΔKE. With only conservative forces, **KE + PE is constant**.

        Energy methods skip time entirely: a roller-coaster's speed at the bottom depends only on height, not track shape.
    ''', 'Speed at the bottom of a drop', '''
        import math
        g = 9.81
        for h in (5, 20, 45):
            print(h, round(math.sqrt(2 * g * h), 2))  ## mgh = ½mv²
    '''),
    ('Losses', '''
        Friction turns mechanical energy into heat: KE₁ + PE₁ = KE₂ + PE₂ + E_lost.

        A car braking from 30 m/s turns ½mv² into heat in the brakes: for 1500 kg, 675 kJ, enough to boil about 2 L of water from room temperature.
    ''', 'Brake heat', '''
        m, v = 1500.0, 30.0
        E = 0.5 * m * v * v
        print(E, round(E / (4186 * 80), 2))  ## litres of water heated by 80 °C
    ''')],
    [P('KE of 1500 kg at 30 m/s', 675000, '½mv².', unit='J'),
     P('PE of 2 kg at 10 m (g = 9.81)', 196.2, 'mgh.', unit='J'),
     P('Speed (m/s, two decimals) after a frictionless 20 m drop', 'math.sqrt(2*9.81*20)', '√(2gh).', tol=0.005, unit='m/s'),
     P('Spring PE: k = 500 N/m, x = 0.2 m', 10, '½kx².', unit='J')],
    [('Net work equals...', ['change in kinetic energy', 'change in potential energy'], 0, ''),
     ('Speed at the bottom of a frictionless slide depends on...', ['only the height', 'the shape'], 0, '')],
    ('Energy audit', [
        ('A cart rolls down a track with friction losses', 'm, g = 2.0, 9.81\nheights = [12.0, 7.0, 9.0, 2.0]\nloss_per_segment = 15.0  # J'),
        ('Speed at each point', 'import math\nE = m * g * heights[0]\nfor h in heights[1:]:\n    E -= loss_per_segment\n    ke = E - m * g * h\n    print(h, round(math.sqrt(2 * ke / m), 3) if ke > 0 else "stops")')]),
    ('Spring launcher', '''
        A spring (k = 800 N/m) compressed 0.1 m launches a 0.05 kg ball straight up. Print the max height (m), rounded to 3 decimals.
    ''', 'print(round(0.5 * 800 * 0.1 ** 2 / (0.05 * 9.81), 3))', '½kx² = mgh.'),
    ('Conservation of energy?', 'With only conservative forces, KE + PE stays constant; friction converts some to heat.'))

L('Power and efficiency', 15, ['p100.power'], [
    ('Rate of doing work', '''
        Power P = W/t = Fv (W). 1 hp ≈ 746 W.

        **Efficiency** η = useful output / input. Petrol engines ≈ 25–35%, electric motors ≈ 90%+, LEDs much better than filament bulbs.

        Energy (kWh) = power (kW) × time (h): what electricity bills charge for.
    ''', 'Power to hold a speed', '''
        rho, Cd, A, Crr, m, g = 1.225, 0.3, 2.2, 0.01, 1500, 9.81
        for kmh in (50, 100, 130):
            v = kmh / 3.6
            F = 0.5 * rho * Cd * A * v * v + Crr * m * g
            print(kmh, round(F * v / 1000, 2))  ## kW
    '''),
    ('Chains of efficiency', '''
        Efficiencies multiply: power plant 40% × transmission 95% × motor 90% = 34% overall.

        Losses become heat, which then needs cooling (PHY210).
    ''', 'Overall efficiency', '''
        stages = {"plant": 0.40, "grid": 0.95, "charger": 0.90, "motor": 0.92}
        total = 1.0
        for name, eta in stages.items():
            total *= eta
        print(round(total, 4))
    ''')],
    [P('Power to lift 100 kg by 3 m in 4 s (g = 9.81)', '100*9.81*3/4', 'mgh/t.', unit='W'),
     P('200 hp in kW (one decimal)', '200*0.746', '× 0.746.', tol=0.05, unit='kW'),
     P('Energy of a 2 kW heater for 3 h', 6, 'kW × h.', unit='kWh'),
     P('Overall η of 0.4 × 0.95 × 0.9', '0.4*0.95*0.9', 'Multiply.', tol=0.0001)],
    [('Power equals force times...', ['velocity', 'distance'], 0, 'P = Fv.'),
     ('Efficiencies in a chain...', ['multiply', 'add'], 0, '')],
    ('Motor sizing', [
        ('Power for a conveyor lifting 20 kg/s by 4 m at 85% efficiency', 'P_useful = 20 * 9.81 * 4\nP_in = P_useful / 0.85'),
        ('Print both in kW', 'print(round(P_useful / 1000, 3), round(P_in / 1000, 3))')]),
    ('Cost of running', '''
        A 1.5 kW pump runs 6 h/day for 30 days at $0.14/kWh. Print the cost in dollars, rounded to 2 decimals.
    ''', 'print(round(1.5 * 6 * 30 * 0.14, 2))', 'kWh × price.'),
    ('Efficiency?', 'Useful output energy divided by input energy; stages multiply.'))

L('Momentum and collisions', 22, ['p100.momentum'], [
    ('Momentum and impulse', '''
        Momentum p = mv. Impulse J = FΔt = Δp.

        A long stopping time means a small force for the same Δp: airbags, crumple zones, bending your knees on landing.

        With no external force, **total momentum is conserved**, in every collision.
    ''', 'Airbag force', '''
        m, v = 70.0, 15.0
        for dt in (0.01, 0.05, 0.15):  ## hitting the dash vs an airbag
            print(dt, round(m * v / dt))
    '''),
    ('Elastic and inelastic', '''
        - **Perfectly inelastic**: objects stick. v = (m₁u₁ + m₂u₂)/(m₁ + m₂). KE is lost.
        - **Elastic**: KE conserved too. In 1D: v₁ = ((m₁ − m₂)u₁ + 2m₂u₂)/(m₁ + m₂), and symmetrically for v₂.

        Equal masses in an elastic head-on collision swap velocities (Newton's cradle).
    ''', 'Both kinds of collision', '''
        m1, u1, m2, u2 = 2.0, 3.0, 1.0, 0.0
        v = (m1 * u1 + m2 * u2) / (m1 + m2)
        v1 = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v2 = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
        ke = lambda *mv: sum(0.5 * m * x * x for m, x in mv)
        print(v, ke((m1, u1)), ke((m1 + m2, v)))
        print(v1, v2, ke((m1, v1), (m2, v2)))
    ''')],
    [P('Momentum of 1500 kg at 20 m/s', 30000, 'mv.', unit='kg·m/s'),
     P('Average force stopping 70 kg from 15 m/s in 0.05 s', 21000, 'mv/Δt.', unit='N'),
     P('Stick-together speed: 2 kg at 3 m/s hits 1 kg at rest', 2, '6/3.', unit='m/s'),
     P('Elastic: speed of the 1 kg ball after being hit by 2 kg at 3 m/s', 4, '2m₁u₁/(m₁ + m₂).', unit='m/s')],
    [('In every collision (no external force), what is conserved?', ['Momentum', 'Kinetic energy'], 0, ''),
     ('Airbags reduce force by...', ['increasing stopping time', 'reducing momentum change'], 0, '')],
    ('1D collision simulator', [
        ('Elastic collision function', 'def elastic(m1, u1, m2, u2):\n    return ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2), ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)'),
        ('Check momentum and energy are conserved', 'm1, u1, m2, u2 = 3.0, 4.0, 5.0, -2.0\nv1, v2 = elastic(m1, u1, m2, u2)\nprint(round(m1 * u1 + m2 * u2 - m1 * v1 - m2 * v2, 12), round(0.5 * m1 * u1 ** 2 + 0.5 * m2 * u2 ** 2 - 0.5 * m1 * v1 ** 2 - 0.5 * m2 * v2 ** 2, 12))')]),
    ('Recoil', '''
        A 4 kg rifle fires a 0.01 kg bullet at 800 m/s from rest. Print the rifle's recoil speed (m/s).
    ''', 'print(0.01 * 800 / 4)', 'Total momentum stays 0.'),
    ('Impulse?', 'J = FΔt = Δp: the change in momentum.'))

M('p100-m04', {'p100.rot-kin': 'rotational kinematics', 'p100.torque': 'torque and rotational dynamics', 'p100.ang-mom': 'angular momentum and rotational energy'})

L('Rotational kinematics', 15, ['p100.rot-kin'], [
    ('Angles instead of distances', '''
        Rotation mirrors straight-line motion: angle θ (rad), angular velocity ω (rad/s), angular acceleration α (rad/s²).

        The same equations: ω = ω₀ + αt, θ = ω₀t + ½αt², ω² = ω₀² + 2αθ.

        Link to a point at radius r: arc s = rθ, speed v = rω, tangential acceleration a = rα.
    ''', 'Wheel speed to road speed', '''
        import math
        r = 0.32  ## tyre radius, m
        for rpm in (500, 1000, 1500):
            w = rpm * 2 * math.pi / 60
            print(rpm, round(w, 2), round(r * w * 3.6, 1))  ## rad/s and km/h
    '''),
    ('Gears and belts', '''
        Meshed gears share edge speed: r₁ω₁ = r₂ω₂. Torque scales the opposite way (with no losses): a small gear driving a large one trades speed for torque.

        Gear ratio = teeth_out/teeth_in.
    ''', 'Gear train', '''
        motor_rpm = 3000
        stages = [(12, 36), (15, 45)]  ## (driver teeth, driven teeth)
        rpm = motor_rpm
        for a, b in stages:
            rpm *= a / b
        print(rpm, round(motor_rpm / rpm, 2))
    ''')],
    [P('ω (rad/s) for 3000 rpm (two decimals)', '3000*2*math.pi/60', '× 2π/60.', tol=0.005),
     P('Edge speed of a 0.3 m wheel at 10 rad/s', 3, 'v = rω.', unit='m/s'),
     P('Output rpm: 3000 rpm through a 12:36 gear', 1000, '× 12/36.'),
     P('Angle turned in 4 s from rest at α = 2 rad/s²', 16, '½αt².', unit='rad')],
    [('v at radius r is...', ['rω', 'ω/r'], 0, ''),
     ('A small gear driving a big gear...', ['reduces speed, increases torque', 'increases speed and torque'], 0, '')],
    ('Drivetrain calculator', [
        ('Road speed from engine rpm, gear and final drive', 'import math\n\ndef speed_kmh(rpm, gear, final=3.9, r=0.32):\n    w_wheel = rpm * 2 * math.pi / 60 / (gear * final)\n    return w_wheel * r * 3.6'),
        ('Speeds at 6000 rpm in each gear', 'for g in (3.5, 2.1, 1.4, 1.0, 0.8):\n    print(g, round(speed_kmh(6000, g), 1))')]),
    ('Turntable', '''
        A turntable spins up from rest to 33.3 rpm in 2 s. Print α in rad/s² rounded to 4 decimals.
    ''', 'import math\nprint(round(33.3 * 2 * math.pi / 60 / 2, 4))', 'α = ω/t.'),
    ('Linear speed of a point at radius r?', 'v = rω.'))

L('Torque and rotational dynamics', 20, ['p100.torque'], [
    ('Turning force', '''
        **Torque** τ = rF sin θ (N·m): force times lever arm. A longer wrench gives more torque for the same push.

        Rotational Newton's law: **τ_net = Iα**, with moment of inertia I playing the role of mass (I = Σmr²).

        Standard I: rod about centre ML²/12, about end ML²/3; disc ½MR²; hoop MR²; sphere (2/5)MR².
    ''', 'Spinning up a flywheel', '''
        M, R = 20.0, 0.25
        I = 0.5 * M * R * R
        tau = 15.0  ## N·m
        alpha = tau / I
        print(I, round(alpha, 3), round(alpha * 5 * 60 / (2 * 3.14159265), 1))  ## rpm after 5 s
    '''),
    ('Rolling races', '''
        Rolling down a slope, energy splits between translation and rotation: mgh = ½mv² + ½Iω² with v = Rω.

        v = √(2gh/(1 + I/(mR²))). A solid sphere (I/mR² = 2/5) beats a disc (1/2), which beats a hoop (1). Mass and radius don't matter, only shape.
    ''', 'Who wins down a 2 m drop?', '''
        import math
        g, h = 9.81, 2.0
        for name, k in [("sphere", 0.4), ("disc", 0.5), ("hoop", 1.0), ("sliding block", 0.0)]:
            print(name, round(math.sqrt(2 * g * h / (1 + k)), 3))
    ''')],
    [P('Torque from 50 N at 0.4 m, perpendicular', 20, 'rF.', unit='N·m'),
     P('Torque at 30° (50 N, 0.4 m)', 10, 'rF sin 30°.', unit='N·m'),
     P('I of a 20 kg disc, R = 0.25 m', 0.625, '½MR².', unit='kg·m²'),
     P('Speed of a rolling hoop after a 2 m drop (three decimals)', 'math.sqrt(9.81*2)', '√(2gh/2).', tol=0.0005, unit='m/s')],
    [('Rotational analogue of mass?', ['Moment of inertia', 'Torque'], 0, ''),
     ('Fastest down a slope?', ['Solid sphere', 'Hoop'], 0, 'Least energy goes into rotation.')],
    ('Lever balance', [
        ('Net torque about a pivot', 'loads = [(-1.5, 200), (-0.5, 100), (1.0, 150)]  # (position m, weight N), pivot at 0\nnet = sum(x * w for x, w in loads)'),
        ('Where to add 120 N to balance', 'print(net, round(-net / 120, 4))')]),
    ('Wrench', '''
        A bolt needs 90 N·m. Print the force (N) required with a 0.3 m wrench pushed at 60° to the handle, rounded to 2 decimals.
    ''', 'import math\nprint(round(90 / (0.3 * math.sin(math.radians(60))), 2))', 'F = τ/(r sin θ).'),
    ('τ = Iα means?', 'Net torque produces angular acceleration in proportion to the moment of inertia.'))

L('Angular momentum and rotational energy', 18, ['p100.ang-mom'], [
    ('Spinning things keep spinning', '''
        Angular momentum L = Iω. With no external torque, **L is conserved**.

        A skater pulling in their arms reduces I, so ω rises. Neutron stars spin hundreds of times per second for the same reason.

        Rotational KE = ½Iω². When I drops and ω rises, KE increases: the skater does work pulling in.
    ''', 'Skater spin-up', '''
        I1, w1 = 3.5, 2.0  ## arms out
        I2 = 1.2  ## arms in
        w2 = I1 * w1 / I2
        print(round(w2, 3), 0.5 * I1 * w1 ** 2, round(0.5 * I2 * w2 ** 2, 3))
    '''),
    ('Flywheels and gyroscopes', '''
        Flywheels store energy as ½Iω²: smoothing engine pulses, grid storage, regenerative braking.

        A spinning wheel resists changes to its axis (gyroscopic stability): bicycles, satellites' reaction wheels, inertial navigation.
    ''', 'Flywheel energy storage', '''
        import math
        M, R, rpm = 100.0, 0.5, 20000
        w = rpm * 2 * math.pi / 60
        E = 0.5 * (0.5 * M * R * R) * w * w
        print(round(E / 3.6e6, 3))  ## kWh
    ''')],
    [P('L of I = 2 kg·m² at 5 rad/s', 10, 'Iω.'),
     P('New ω when I drops from 3.5 to 1.2 at 2 rad/s (three decimals)', '7/1.2', 'L conserved.', tol=0.0005, unit='rad/s'),
     P('Rotational KE: I = 0.5, ω = 40', 400, '½Iω².', unit='J')],
    [('Pulling arms in makes a skater spin faster because...', ['L is conserved and I drops', 'energy is conserved'], 0, 'KE actually increases.'),
     ('Flywheels store energy as...', ['½Iω²', 'mgh'], 0, '')],
    ('Merry-go-round', [
        ('A 60 kg child jumps onto the rim of a spinning platform', 'I_disc, R, w0 = 0.5 * 200 * 2 ** 2, 2.0, 1.5\nI_total = I_disc + 60 * R * R'),
        ('New angular speed and energy lost', 'w = I_disc * w0 / I_total\nprint(round(w, 4), round(0.5 * I_disc * w0 ** 2 - 0.5 * I_total * w ** 2, 2))')]),
    ('Spin-down', '''
        A flywheel with I = 0.8 kg·m² at 300 rad/s slows under a 2 N·m friction torque. Print the seconds to stop.
    ''', 'print(0.8 * 300 / 2)', 't = L/τ.'),
    ('Conservation of angular momentum?', 'With no external torque, Iω stays constant.'))

M('p100-m05', {'p100.statics': 'static equilibrium', 'p100.shm': 'springs and simple harmonic motion', 'p100.sim': 'numerical simulation of mechanical systems'})

L('Static equilibrium', 18, ['p100.statics'], [
    ('Nothing moves', '''
        For a body at rest: **ΣF = 0 and Στ = 0** (about any point).

        Choose the pivot point where unknown forces act: their torques vanish, leaving fewer unknowns.

        A 4 m beam on two supports with a 600 N load 1 m from the left: Στ about left gives R_right·4 = 600·1 → R_right = 150 N, R_left = 450 N.
    ''', 'Support reactions of a beam', '''
        L = 4.0
        loads = [(1.0, 600.0), (2.0, 200.0)]  ## (distance from left support, N), second is the beam's own weight at its centre
        R_right = sum(x * w for x, w in loads) / L
        R_left = sum(w for _, w in loads) - R_right
        print(R_left, R_right)
    '''),
    ('Cables and angles', '''
        A sign hung by two cables at angles: resolve each tension into x and y components and solve the two equations.

        Shallow cables need huge tension: a nearly horizontal rope holding even a small weight is under enormous stress.
    ''', 'Tension vs cable angle', '''
        import math
        W = 100.0  ## N, hung from the middle of a rope
        for deg in (60, 30, 10, 2):
            print(deg, round(W / (2 * math.sin(math.radians(deg))), 1))
    ''')],
    [P('Right support reaction: 600 N at 1 m on a 4 m beam', 150, '600·1/4.', unit='N'),
     P('Left support reaction', 450, '600 − 150.', unit='N'),
     P('Tension (N, one decimal) in each side holding 100 N at 10° below horizontal', '100/(2*math.sin(math.radians(10)))', 'W/(2 sin θ).', tol=0.05, unit='N')],
    [('Equilibrium requires...', ['ΣF = 0 and Στ = 0', 'only ΣF = 0'], 0, ''),
     ('Where should you take torques?', ['Where unknown forces act', 'Always at the centre'], 0, '')],
    ('Beam solver', [
        ('General simply supported beam', 'def reactions(L, loads):\n    Rr = sum(x * w for x, w in loads) / L\n    return sum(w for _, w in loads) - Rr, Rr'),
        ('A 6 m beam with three loads', 'print(reactions(6, [(1, 500), (3, 1200), (5.5, 300)]))')]),
    ('Ladder', '''
        A 300 N uniform ladder leans on a frictionless wall at 60° to the ground. Wall force = (W/2)/tan 60°. Print it rounded to 2 decimals.
    ''', 'import math\nprint(round(150 / math.tan(math.radians(60)), 2))', 'Torques about the foot.'),
    ('Conditions for static equilibrium?', 'Zero net force and zero net torque.'))

L('Springs and simple harmonic motion', 20, ['p100.shm'], [
    ("Hooke's law and oscillation", '''
        A spring pulls back with F = −kx. Then ma = −kx, whose solution is

        x(t) = A cos(ωt + φ), ω = √(k/m), period T = 2π√(m/k).

        The period does **not** depend on amplitude. A simple pendulum (small angles): T = 2π√(L/g).

        Energy sloshes between ½kx² and ½mv², total ½kA².
    ''', 'Period of a mass on a spring', '''
        import math
        for m, k in [(0.5, 50), (2.0, 50), (0.5, 200)]:
            print(m, k, round(2 * math.pi * math.sqrt(m / k), 4))
    '''),
    ('Damping and resonance', '''
        Real oscillators lose energy (damping). Lightly damped: decaying oscillation. Heavily damped: slow creep back.

        Driven at its **natural frequency**, an oscillator's amplitude grows hugely: resonance. Useful in radios and instruments, dangerous in bridges, engines and buildings (MATH300 treats it fully).
    ''', 'Pendulum clock length', '''
        import math
        T = 2.0  ## seconds per full swing
        L = 9.81 * (T / (2 * math.pi)) ** 2
        print(round(L, 4))
    ''')],
    [P('Period (s, four decimals) for m = 0.5 kg, k = 50 N/m', '2*math.pi*math.sqrt(0.01)', '2π√(m/k).', tol=0.0001, unit='s'),
     P('Spring constant if 2 N stretches it 0.04 m', 50, 'k = F/x.', unit='N/m'),
     P('Period of a 1 m pendulum (four decimals)', '2*math.pi*math.sqrt(1/9.81)', '2π√(L/g).', tol=0.0001, unit='s'),
     P('Max speed for A = 0.1 m, ω = 10 rad/s', 1, 'Aω.', unit='m/s')],
    [('Does the period of a spring depend on amplitude?', ['No', 'Yes'], 0, ''),
     ('Driving at the natural frequency causes...', ['resonance', 'damping'], 0, '')],
    ('Oscillator energy check', [
        ('Exact solution x = A cos ωt', 'import math\nm, k, A = 0.5, 50.0, 0.1\nw = math.sqrt(k / m)\nx = lambda t: A * math.cos(w * t)\nv = lambda t: -A * w * math.sin(w * t)'),
        ('Total energy at several times', 'for t in (0, 0.1, 0.37, 1.0):\n    print(round(0.5 * k * x(t) ** 2 + 0.5 * m * v(t) ** 2, 10))')]),
    ('Car suspension', '''
        A 1200 kg car settles 0.04 m when loaded onto its springs. Print the bounce frequency f = (1/2π)√(g/0.04) in Hz, rounded to 3 decimals.
    ''', 'import math\nprint(round(math.sqrt(9.81 / 0.04) / (2 * math.pi), 3))', 'k/m = g/static sag.'),
    ('Period of a mass on a spring?', 'T = 2π√(m/k), independent of amplitude.'))

L('Simulating mechanical systems', 22, ['p100.sim'], [
    ('Stepping through time', '''
        Most real systems have no neat formula. Simulate: from the forces, get acceleration; update velocity; update position; repeat with small Δt.

        **Semi-implicit (symplectic) Euler**: v += a·Δt, then x += v·Δt. It keeps oscillator energy bounded, unlike plain Euler, which pumps energy in.

        Always check a simulation against a case you can solve exactly.
    ''', 'Plain vs symplectic Euler on a spring', '''
        k, m, dt = 50.0, 0.5, 0.01
        def run(symplectic):
            x, v = 0.1, 0.0
            for _ in range(2000):
                a = -k / m * x
                if symplectic:
                    v += a * dt
                    x += v * dt
                else:
                    x, v = x + v * dt, v + a * dt
            return round(0.5 * k * x * x + 0.5 * m * v * v, 5)
        print(run(False), run(True), 0.5 * k * 0.1 ** 2)  ## energy should stay 0.25
    '''),
    ('A nonlinear pendulum', '''
        For large swings the pendulum equation is θ″ = −(g/L) sin θ: no closed form, but easy to simulate. Its period grows with amplitude: about 18% longer at 90°.

        Checking: at small amplitude the simulated period should match 2π√(L/g).
    ''', 'Period vs amplitude', '''
        import math
        def period(deg, L=1.0, g=9.81, dt=1e-4):
            th, w, t = math.radians(deg), 0.0, 0.0
            while True:  ## time to reach the bottom is a quarter period
                w -= g / L * math.sin(th) * dt
                th += w * dt
                t += dt
                if th <= 0:
                    return 4 * t
        print(round(period(5), 4), round(period(90), 4), round(2 * math.pi * math.sqrt(1 / 9.81), 4))
    ''')],
    [P('Small-angle period of a 1 m pendulum (four decimals)', '2*math.pi*math.sqrt(1/9.81)', '2π√(L/g).', tol=0.0001, unit='s'),
     P('Energy of a spring k = 50, amplitude 0.1', 0.25, '½kA².', unit='J'),
     P('Steps needed to simulate 20 s at Δt = 0.01', 2000, '20/0.01.')],
    [('Plain Euler on an oscillator tends to...', ['add energy', 'remove energy exactly right'], 0, ''),
     ('How do you check a simulation?', ['Compare with a case you can solve exactly', 'Use a bigger time step'], 0, '')],
    ('Bouncing ball', [
        ('Drop from 2 m, 80% of speed kept per bounce', 'y, v, dt, t, bounces = 2.0, 0.0, 1e-4, 0.0, 0\nwhile bounces < 5:\n    v -= 9.81 * dt\n    y += v * dt\n    t += dt\n    if y < 0:\n        y, v = 0.0, -0.8 * v\n        bounces += 1'),
        ('Time of the fifth bounce', 'print(round(t, 2))')]),
    ('Drag-limited fall', '''
        Simulate a 0.1 kg object falling with drag force 0.002v² (N) using Δt = 0.001 for 20 s. Print the final speed rounded to 3 decimals (terminal speed √(mg/0.002)).
    ''', 'v = 0.0\nfor _ in range(20000):\n    v += (9.81 - 0.002 * v * v / 0.1) * 0.001\nprint(round(v, 3))', 'Forward Euler is fine here.'),
    ('Semi-implicit Euler?', 'Update velocity from the acceleration first, then position from the new velocity; it keeps oscillator energy bounded.'))
