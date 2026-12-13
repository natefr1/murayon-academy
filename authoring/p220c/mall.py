# PHY220 Fluid Mechanics.

M('p220-m01', {'p220.pressure': 'pressure and density', 'p220.hydrostatic': 'hydrostatic pressure', 'p220.buoyancy': "buoyancy and Archimedes' principle"})

L('Pressure and density', 15, ['p220.pressure'], [
    ('Force spread over area', '''
        Pressure P = F/A (pascal, Pa = N/m²). 1 atm = 101,325 Pa ≈ 1 bar; 1 psi ≈ 6895 Pa.

        Density ρ = m/V: water 1000 kg/m³, air 1.2, steel 7850.

        **Gauge** pressure is relative to the atmosphere (tyre gauges); **absolute** includes it (gas laws need absolute).

        Pascal's principle: pressure applied to a confined fluid spreads everywhere, so hydraulic presses multiply force: F₂ = F₁A₂/A₁.
    ''', 'Hydraulic jack', '''
        import math
        d1, d2 = 0.01, 0.08  ## piston diameters (m)
        F1 = 200.0  ## N on the small piston
        A1, A2 = math.pi * d1 ** 2 / 4, math.pi * d2 ** 2 / 4
        print(round(F1 / A1), round(F1 * A2 / A1))  ## pressure (Pa) and output force (N)
    '''),
    ('Stress concentration', '''
        The same force on a smaller area gives more pressure: knives cut, stiletto heels dent floors, snowshoes don't sink.

        A 60 kg person on one 1 cm² heel: ~5.9 MPa, about 60 atmospheres.
    ''', 'Pressure under different contacts', '''
        F = 60 * 9.81
        for name, A in [("stiletto heel", 1e-4), ("shoe", 0.02), ("snowshoe", 0.25)]:
            print(name, round(F / A))
    ''')],
    [P('Pressure (Pa) of 500 N on 0.25 m²', 2000, 'F/A.', unit='Pa'),
     P('Output force with area ratio 64 and 200 N input', 12800, 'F·A₂/A₁.', unit='N'),
     P('30 psi in kPa (one decimal)', '30*6.895', '× 6.895.', tol=0.05, unit='kPa'),
     P('Absolute pressure (kPa) for 220 kPa gauge (atm = 101 kPa)', 321, 'Add atmosphere.', unit='kPa')],
    [('Gas laws need...', ['absolute pressure', 'gauge pressure'], 0, ''),
     ('A hydraulic press multiplies...', ['force', 'energy'], 0, 'Work in = work out: the large piston moves less.')],
    ('Hydraulic sizing', [
        ('Piston diameter needed to lift a load with a given pump pressure', 'import math\nd_needed = lambda load_N, P: math.sqrt(4 * load_N / (math.pi * P))'),
        ('Lift a 2000 kg car at 10 MPa', 'print(round(d_needed(2000 * 9.81, 10e6) * 1000, 2))')]),
    ('Bed of nails', '''
        A 70 kg person lies on 500 nails each with a 1 mm² tip. Print the pressure per nail tip in MPa, rounded to 3 decimals.
    ''', 'print(round(70 * 9.81 / (500 * 1e-6) / 1e6, 3))', 'Total area 500 mm².'),
    ("Pascal's principle?", 'Pressure applied to a confined fluid is transmitted equally throughout it.'))

L('Hydrostatic pressure', 18, ['p220.hydrostatic'], [
    ('Pressure grows with depth', '''
        In a fluid at rest: **P = P₀ + ρgh**.

        Every 10 m of water adds about 1 atm. At the deepest ocean (~11 km), ~1100 atm.

        Pressure depends only on depth, not on the container's shape (the hydrostatic paradox). Dams are thicker at the bottom because the pressure there is greatest.
    ''', 'Pressure at depth', '''
        rho, g, P0 = 1025.0, 9.81, 101_325.0  ## seawater
        for h in (10, 100, 1000, 11000):
            print(h, round((P0 + rho * g * h) / 101_325, 1))  ## atmospheres
    '''),
    ('Manometers and barometers', '''
        A U-tube of liquid measures pressure differences: ΔP = ρgΔh. A mercury barometer stands at 760 mm at sea level (ρ = 13,600 kg/m³).

        Force on a submerged wall: the average pressure (at mid-depth) times the area.
    ''', 'Force on a dam face', '''
        rho, g = 1000.0, 9.81
        H, W = 30.0, 100.0  ## depth and width (m)
        F = rho * g * (H / 2) * H * W  ## average pressure × area
        print(f"{F:.3e} N")
    ''')],
    [P('Gauge pressure (kPa, two decimals) 10 m under fresh water', '1000*9.81*10/1000', 'ρgh.', tol=0.005, unit='kPa'),
     P('Mercury column (mm, one decimal) for 101325 Pa', '101325/(13600*9.81)*1000', 'P/(ρg).', tol=0.05, unit='mm'),
     P('Manometer ΔP (Pa, two decimals): water, 0.25 m difference', '1000*9.81*0.25', 'ρgΔh.', tol=0.005, unit='Pa')],
    [('Pressure at a depth depends on...', ['depth and density only', 'the container shape'], 0, ''),
     ('Why are dams thicker at the base?', ['Pressure is highest there', 'For appearance'], 0, '')],
    ('Water tower', [
        ('Pressure at taps below a tower', 'rho, g = 1000.0, 9.81\nheights = {"ground floor": 40, "fifth floor": 25, "tenth floor": 10}'),
        ('Gauge pressure in kPa and psi at each', 'for name, h in heights.items():\n    P = rho * g * h\n    print(name, round(P / 1000, 1), round(P / 6895, 1))')]),
    ('Submarine hatch', '''
        A 0.6 m² hatch at 250 m depth in seawater (ρ = 1025). Print the gauge force on it in kN, rounded to 1 decimal.
    ''', 'print(round(1025 * 9.81 * 250 * 0.6 / 1000, 1))', 'ρgh·A.'),
    ('Hydrostatic pressure?', 'P = P₀ + ρgh: it grows linearly with depth.'))

L('Buoyancy', 18, ['p220.buoyancy'], [
    ("Archimedes' principle", '''
        A submerged or floating object is pushed up by a force equal to the **weight of fluid it displaces**: F_b = ρ_fluid g V_displaced.

        It floats if its average density is less than the fluid's. A floating object sinks until it displaces its own weight: the submerged fraction = ρ_object/ρ_fluid.

        Ice (917) in seawater (1025): about 89% under water.
    ''', 'Floating fractions', '''
        rho_sea = 1025.0
        for name, rho in [("ice", 917), ("oak", 750), ("pine", 500), ("steel", 7850)]:
            frac = rho / rho_sea
            print(name, "sinks" if frac > 1 else round(frac, 3))
    '''),
    ('Steel ships float', '''
        A steel hull encloses air, so its average density is low. Load it and it sits lower: the load line (Plimsoll mark) shows the safe depth.

        Submarines change density by flooding or emptying ballast tanks.
    ''', 'Barge load capacity', '''
        L, W, H, rho = 20.0, 6.0, 2.0, 1000.0
        hull_mass = 40_000.0
        freeboard = 0.5  ## keep 0.5 m above water
        V = L * W * (H - freeboard)
        print(round(rho * V - hull_mass))  ## kg of cargo
    ''')],
    [P('Buoyant force (N, two decimals) on 0.002 m³ fully under fresh water', '1000*9.81*0.002', 'ρgV.', tol=0.005, unit='N'),
     P('Fraction of ice (917) submerged in fresh water (four decimals)', '917/1000', 'ρ_obj/ρ_fluid.', tol=0.0001),
     P('Apparent weight (N, two decimals) of 1 kg steel (V = 1.274e-4 m³) in water', '9.81-1000*9.81*1.274e-4', 'mg − F_b.', tol=0.005, unit='N')],
    [('Buoyant force equals...', ['weight of displaced fluid', 'weight of the object'], 0, ''),
     ('A steel ship floats because...', ['its average density is low', 'steel floats'], 0, '')],
    ('Density from weighing', [
        ('Weigh in air and in water to find density (how Archimedes tested a crown)', 'm_air, m_water = 1.000, 0.948  # kg readings\nV = (m_air - m_water) / 1000.0'),
        ('Density and a guess at the material', 'rho = m_air / V\nprint(round(rho), "gold" if rho > 18000 else "something else")')]),
    ('Balloon payload', '''
        A 10 m³ helium balloon (ρ_He = 0.18) in air (ρ = 1.2) with a 2 kg envelope. Print the extra mass (kg) it can lift.
    ''', 'print(round(10 * (1.2 - 0.18) - 2, 3))', 'Displaced air mass − helium − envelope.'),
    ("Archimedes' principle?", 'The buoyant force equals the weight of the displaced fluid.'))

M('p220-m02', {'p220.continuity': 'flow rate and continuity', 'p220.bernoulli': "Bernoulli's equation", 'p220.flow-measure': 'Venturi and Pitot measurement'})

L('Continuity', 15, ['p220.continuity'], [
    ('What goes in comes out', '''
        Volume flow rate Q = Av (m³/s). For an incompressible fluid in a pipe, **A₁v₁ = A₂v₂**.

        Narrow the pipe and the fluid speeds up: thumb over a hose, river rapids at narrows, nozzles.

        Mass flow ṁ = ρAv applies to compressible flow too.
    ''', 'Nozzle speed-up', '''
        import math
        Q = 0.0005  ## m³/s (30 L/min)
        for d in (0.02, 0.01, 0.005):
            A = math.pi * d * d / 4
            print(d, round(Q / A, 3))
    '''),
    ('Branches', '''
        At a junction, flows add: Q_in = Q₁ + Q₂. The same as Kirchhoff's current law, because both are conservation laws. Pipe networks are solved like circuits.
    ''', 'Filling time', '''
        import math
        Q = math.pi * 0.0125 ** 2 * 1.5  ## 25 mm pipe at 1.5 m/s
        tank = 2.0  ## m³
        print(round(Q * 1000, 3), round(tank / Q / 60, 1))  ## L/s and minutes
    ''')],
    [P('Exit speed when area halves and inlet speed is 2 m/s', 4, 'A₁v₁ = A₂v₂.', unit='m/s'),
     P('Flow (L/s, three decimals) through a 25 mm pipe at 1.5 m/s', 'math.pi*0.0125**2*1.5*1000', 'Av.', tol=0.0005, unit='L/s'),
     P('Speed factor when diameter halves', 4, 'Area quarters.')],
    [('Halving pipe diameter multiplies speed by...', ['4', '2'], 0, ''),
     ('Continuity expresses conservation of...', ['mass', 'energy'], 0, '')],
    ('Irrigation manifold', [
        ('Main pipe splitting equally into 6 sprinklers', 'import math\nQ_main = 0.003  # m³/s\nd_branch = 0.012\nQ_branch = Q_main / 6'),
        ('Speed in each branch', 'print(round(Q_branch / (math.pi * d_branch ** 2 / 4), 3))')]),
    ('Hose', '''
        Water leaves a 16 mm hose at 2 m/s into a 4 mm nozzle. Print the nozzle exit speed (m/s).
    ''', 'print(2 * (16 / 4) ** 2)', 'Speed scales with (d₁/d₂)².'),
    ('Continuity equation?', 'A₁v₁ = A₂v₂ for incompressible flow.'))

L("Bernoulli's equation", 20, ['p220.bernoulli'], [
    ('Energy along a streamline', '''
        For steady, incompressible, frictionless flow along a streamline:

        **P + ½ρv² + ρgh = constant**.

        Faster flow means lower pressure. Assumptions matter: no viscosity losses, no pumps or turbines in between, steady flow. Real pipes need a loss term (next module).
    ''', 'Pressure drop in a narrowing', '''
        rho = 1000.0
        v1, v2 = 1.0, 4.0
        P1 = 200_000.0
        P2 = P1 + 0.5 * rho * (v1 ** 2 - v2 ** 2)
        print(P2)
    '''),
    ("Torricelli's law", '''
        Water leaving a hole at depth h below the surface of a large tank: v = √(2gh), the same as falling from height h.

        The tank drains faster when full and slower as it empties.
    ''', 'Draining a tank', '''
        import math
        A_tank, a_hole, h, t, dt = 1.0, 0.0005, 2.0, 0.0, 0.1
        while h > 0.01:
            h -= a_hole * math.sqrt(2 * 9.81 * h) / A_tank * dt
            t += dt
        print(round(t / 60, 2))  ## minutes
    ''')],
    [P('Downstream pressure (Pa): 200 kPa at 1 m/s, then 4 m/s', 192500, 'P + ½ρv².', unit='Pa'),
     P('Exit speed (m/s, three decimals) 5 m below the surface', 'math.sqrt(2*9.81*5)', '√(2gh).', tol=0.0005, unit='m/s'),
     P('Dynamic pressure (Pa) of air (1.2) at 30 m/s', 540, '½ρv².', unit='Pa')],
    [('Where flow speeds up, pressure...', ['drops', 'rises'], 0, ''),
     ('Bernoulli assumes...', ['no friction losses, steady flow', 'turbulent flow'], 0, '')],
    ('Siphon', [
        ('Exit speed and flow of a siphon draining 1.5 m below the surface', 'import math\nh, d = 1.5, 0.012\nv = math.sqrt(2 * 9.81 * h)'),
        ('Flow in L/min', 'print(round(v, 3), round(v * math.pi * d * d / 4 * 60000, 2))')]),
    ('Roof lift', '''
        Wind at 40 m/s over a flat roof (air 1.2 kg/m³) with still air inside. Print the upward force on a 150 m² roof in kN, rounded to 1 decimal.
    ''', 'print(round(0.5 * 1.2 * 40 ** 2 * 150 / 1000, 1))', 'ΔP = ½ρv².'),
    ("Bernoulli's equation?", 'P + ½ρv² + ρgh is constant along a streamline (steady, incompressible, frictionless).'))

L('Venturi and Pitot measurement', 15, ['p220.flow-measure'], [
    ('Measuring flow with pressure', '''
        **Venturi meter**: a narrowing; the pressure drop gives the speed: v₁ = √(2ΔP/(ρ((A₁/A₂)² − 1))).

        **Pitot tube**: faces into the flow; the stagnation pressure minus static pressure = ½ρv², so v = √(2ΔP/ρ). Aircraft airspeed indicators work this way.
    ''', 'Pitot airspeed', '''
        import math
        rho = 1.225
        for dP in (100, 600, 2400):
            v = math.sqrt(2 * dP / rho)
            print(dP, round(v, 2), round(v * 1.944, 1))  ## m/s and knots
    '''),
    ('Calibration', '''
        Real meters lose a little to friction: a **discharge coefficient** C_d ≈ 0.95–0.99 multiplies the ideal flow. Engineers calibrate against a known flow.

        At altitude, air density drops, so indicated airspeed differs from true airspeed.
    ''', 'Venturi flow rate', '''
        import math
        rho, d1, d2, dP, Cd = 1000.0, 0.05, 0.025, 15_000.0, 0.97
        A1, A2 = math.pi * d1 ** 2 / 4, math.pi * d2 ** 2 / 4
        v1 = math.sqrt(2 * dP / (rho * ((A1 / A2) ** 2 - 1)))
        print(round(Cd * A1 * v1 * 1000, 3))  ## L/s
    ''')],
    [P('Pitot speed (m/s, two decimals) for ΔP = 600 Pa in air (1.225)', 'math.sqrt(1200/1.225)', '√(2ΔP/ρ).', tol=0.005, unit='m/s'),
     P('Area ratio A₁/A₂ when diameter halves', 4, '(d₁/d₂)².'),
     P('Venturi inlet speed (m/s, three decimals): water, ΔP = 15 kPa, area ratio 4', 'math.sqrt(30000/(1000*15))', '√(2ΔP/(ρ(r² − 1))).', tol=0.0005, unit='m/s')],
    [('A Pitot tube measures...', ['stagnation minus static pressure', 'temperature'], 0, ''),
     ('Why the discharge coefficient?', ['Real losses reduce flow slightly', 'Units'], 0, '')],
    ('Flow logger', [
        ('Convert a series of Venturi readings to flow', 'import math\nA1, A2, rho, Cd = math.pi * 0.05 ** 2 / 4, math.pi * 0.025 ** 2 / 4, 1000.0, 0.97\nflow = lambda dP: Cd * A1 * math.sqrt(2 * dP / (rho * ((A1 / A2) ** 2 - 1)))'),
        ('Readings over a day (Pa) to total volume (m³), one reading per hour', 'readings = [5000, 8000, 15000, 12000, 6000, 3000]\nprint(round(sum(flow(p) * 3600 for p in readings), 2))')]),
    ('True airspeed', '''
        At 3000 m, air density is 0.909 kg/m³. A Pitot reads ΔP = 2000 Pa. Print the true airspeed (m/s), rounded to 2 decimals.
    ''', 'import math\nprint(round(math.sqrt(2 * 2000 / 0.909), 2))', 'Use the local density.'),
    ('How does a Pitot tube measure speed?', 'Stagnation minus static pressure equals ½ρv², so v = √(2ΔP/ρ).'))

M('p220-m03', {'p220.viscosity': 'viscosity', 'p220.reynolds': 'Reynolds number and flow regimes', 'p220.pipe-loss': 'pipe flow and losses'})

L('Viscosity', 15, ['p220.viscosity'], [
    ('Fluid friction', '''
        Viscosity μ (Pa·s) is a fluid's resistance to shearing. Water ~0.001, olive oil ~0.08, honey ~10.

        Shear stress τ = μ du/dy: layers sliding past each other drag on one another. At a wall the fluid sticks (no-slip condition).

        Viscosity falls sharply with temperature for liquids (engine oil grades describe this) and rises slightly for gases.
    ''', 'Drag on a sliding plate', '''
        mu, A, U, gap = 0.08, 0.5, 2.0, 0.001  ## oil film
        tau = mu * U / gap
        print(tau, tau * A)  ## shear stress (Pa) and force (N)
    '''),
    ('Kinematic viscosity', '''
        ν = μ/ρ (m²/s) appears in flow comparisons. Water ~1 × 10⁻⁶, air ~1.5 × 10⁻⁵: air is more "viscous" per unit density, so small air flows stay smooth more easily.
    ''', 'Temperature dependence of water viscosity', '''
        import math
        mu = lambda T: 2.414e-5 * 10 ** (247.8 / (T - 140))  ## empirical fit, T in kelvin
        for C in (10, 20, 50, 90):
            print(C, round(mu(C + 273.15) * 1000, 3))  ## mPa·s
    ''')],
    [P('Shear stress (Pa) with μ = 0.08, U = 2 m/s, gap 1 mm', 160, 'μU/h.', unit='Pa'),
     P('Kinematic viscosity (×10⁻⁶ m²/s) of water: μ = 0.001, ρ = 1000', 1, 'μ/ρ.'),
     P('Force (N) on a 0.5 m² plate at 160 Pa shear', 80, 'τA.', unit='N')],
    [('No-slip condition: fluid at a wall...', ['moves with the wall', 'slides freely'], 0, ''),
     ('Heating a liquid usually makes viscosity...', ['fall', 'rise'], 0, '')],
    ('Bearing friction', [
        ('A journal bearing: torque from shear in an oil film', 'import math\nmu, R, L, gap, rpm = 0.03, 0.025, 0.05, 50e-6, 3000\nw = rpm * 2 * math.pi / 60'),
        ('Friction torque and power lost', 'tau = mu * w * R / gap\nT = tau * 2 * math.pi * R * L * R\nprint(round(T, 4), round(T * w, 2))')]),
    ('Oil film', '''
        A 0.2 m² plate slides at 0.5 m/s on a 0.5 mm film of oil (μ = 0.3 Pa·s). Print the drag force (N).
    ''', 'print(0.3 * 0.5 / 0.0005 * 0.2)', 'τ = μU/h, F = τA.'),
    ('Viscosity?', "A fluid's resistance to shear: τ = μ du/dy."))

L('Reynolds number', 18, ['p220.reynolds'], [
    ('Smooth or chaotic?', '''
        **Re = ρvD/μ = vD/ν**: the ratio of inertial to viscous effects.

        In pipes: Re < ~2300 laminar (smooth layers), > ~4000 turbulent (chaotic eddies), transitional between.

        Re lets you compare flows: a scale model behaves like the real thing if Re matches (dynamic similarity). That's how wind tunnels work.
    ''', 'Reynolds numbers of everyday flows', '''
        flows = [("blood in a capillary", 1e-3, 8e-6, 3.3e-6), ("water in a 25 mm pipe", 1.5, 0.025, 1e-6), ("air over a car", 30, 4.5, 1.5e-5)]
        for name, v, D, nu in flows:
            print(name, f"{v * D / nu:.3g}")
    '''),
    ('Why it matters', '''
        Turbulent flow mixes better (good for heat transfer, combustion) but costs more pumping energy and makes more noise.

        Laminar pressure drop is proportional to speed; turbulent closer to speed squared.
    ''', 'Classify pipe flows', '''
        nu, D = 1e-6, 0.02
        for v in (0.05, 0.15, 0.5, 2.0):
            Re = v * D / nu
            print(v, round(Re), "laminar" if Re < 2300 else "turbulent" if Re > 4000 else "transitional")
    ''')],
    [P('Re: water (ν = 1e-6) at 1.5 m/s in a 25 mm pipe', 37500, 'vD/ν.'),
     P('Re: air (ν = 1.5e-5) at 2 m/s over 0.1 m (two decimals)', '2*0.1/1.5e-5', 'vL/ν.', tol=0.005),
     P('Max speed (m/s) for laminar flow (Re = 2300) in a 20 mm water pipe', 0.115, 'Re·ν/D.', unit='m/s')],
    [('Re compares...', ['inertial to viscous effects', 'pressure to gravity'], 0, ''),
     ('Scale models match the real flow when...', ['Re matches', 'speeds match'], 0, '')],
    ('Wind-tunnel scaling', [
        ('A 1:10 model car in the same air', 'v_real, L_real = 30.0, 4.5\nscale = 10'),
        ('Tunnel speed to match Re (and why that is a problem)', 'v_model = v_real * scale\nprint(v_model, round(v_model / 343, 3))  # Mach number gets too high')]),
    ('Oil pipe', '''
        Oil (ν = 1e−4 m²/s) flows at 1 m/s in a 0.1 m pipe. Print Re and its regime.
    ''', 'Re = 1 * 0.1 / 1e-4\nprint(round(Re), "laminar" if Re < 2300 else "turbulent" if Re > 4000 else "transitional")', 'vD/ν.'),
    ('Reynolds number?', 'Re = vD/ν; low means laminar, high means turbulent.'))

L('Pipe flow and losses', 20, ['p220.pipe-loss'], [
    ('Pressure drop in pipes', '''
        **Darcy-Weisbach**: ΔP = f (L/D)(½ρv²).

        - Laminar: f = 64/Re (exact)
        - Turbulent: f from the Moody chart or Colebrook equation; smooth pipes ~0.02

        Fittings (elbows, valves) add losses K·½ρv². Pump power = ΔP × Q / η.
    ''', 'Pressure drop along a pipe', '''
        rho, nu, D, L, v = 1000.0, 1e-6, 0.025, 50.0, 1.5
        Re = v * D / nu
        f = 64 / Re if Re < 2300 else 0.316 / Re ** 0.25  ## Blasius for smooth turbulent pipes
        dP = f * L / D * 0.5 * rho * v * v
        print(round(Re), round(f, 5), round(dP / 1000, 2))  ## kPa
    '''),
    ('Pipe sizing trade-off', '''
        Bigger pipes cost more but lose far less: at fixed flow, ΔP ∝ 1/D⁵ roughly (turbulent). Doubling the diameter cuts friction losses by about 30×.

        Poiseuille's law for laminar flow: Q = πD⁴ΔP/(128μL). The fourth power is why narrowed arteries matter so much.
    ''', 'Pump power vs pipe size', '''
        import math
        rho, nu, L, Q, eta = 1000.0, 1e-6, 100.0, 0.002, 0.7
        for D in (0.025, 0.04, 0.05):
            v = Q / (math.pi * D * D / 4)
            Re = v * D / nu
            f = 0.316 / Re ** 0.25
            dP = f * L / D * 0.5 * rho * v * v
            print(D, round(v, 2), round(dP * Q / eta))  ## W
    ''')],
    [P('Laminar friction factor at Re = 1600', 0.04, '64/Re.'),
     P('Blasius f (five decimals) at Re = 37500', '0.316/37500**0.25', '0.316 Re^{−1/4}.', tol=0.00001),
     P('Pump power (W): ΔP = 50 kPa, Q = 0.002 m³/s, η = 0.7 (two decimals)', '50000*0.002/0.7', 'ΔP·Q/η.', tol=0.005, unit='W'),
     P('Poiseuille flow factor when diameter doubles', 16, 'D⁴.')],
    [('Laminar friction factor equals...', ['64/Re', '0.02 always'], 0, ''),
     ('Doubling pipe diameter at fixed flow...', ['cuts losses dramatically', 'doubles losses'], 0, '')],
    ('Colebrook solver', [
        ('Solve 1/√f = −2 log10(ε/(3.7D) + 2.51/(Re√f)) by iteration', 'import math\n\ndef colebrook(Re, rel_rough):\n    x = 7.0  # x = 1/√f\n    for _ in range(50):\n        x = -2 * math.log10(rel_rough / 3.7 + 2.51 * x / Re)\n    return 1 / (x * x)'),
        ('Friction factor for smooth and rough pipes at Re = 1e5', 'print(round(colebrook(1e5, 0.0), 5), round(colebrook(1e5, 0.001), 5), round(0.316 / 1e5 ** 0.25, 5))')]),
    ('Laminar drop', '''
        Oil (μ = 0.1 Pa·s) flows at Q = 1e−4 m³/s through a 10 m pipe of D = 0.02 m. Print ΔP in kPa from Poiseuille (ΔP = 128μLQ/(πD⁴)), rounded to 2 decimals.
    ''', 'import math\nprint(round(128 * 0.1 * 10 * 1e-4 / (math.pi * 0.02 ** 4) / 1000, 2))', 'Rearrange Q = πD⁴ΔP/(128μL).'),
    ('Darcy-Weisbach?', 'ΔP = f(L/D)(½ρv²), with f = 64/Re for laminar flow.'))

M('p220-m04', {'p220.drag': 'the drag equation', 'p220.terminal': 'terminal velocity', 'p220.lift': 'lift'})

L('Drag', 18, ['p220.drag'], [
    ('Air resistance', '''
        **F_D = ½ρv²C_D A**. Drag grows with speed **squared**, so drag power (F·v) grows with speed **cubed**.

        C_D depends on shape: flat plate ~1.2, sphere ~0.47, car ~0.25–0.35, streamlined body ~0.04.

        Driving 130 km/h instead of 100 km/h needs ~2.2× the power to overcome drag.
    ''', 'Drag power vs speed', '''
        rho, Cd, A = 1.225, 0.3, 2.2
        for kmh in (50, 100, 130, 200):
            v = kmh / 3.6
            F = 0.5 * rho * v * v * Cd * A
            print(kmh, round(F), round(F * v / 1000, 1))  ## N and kW
    '''),
    ('Reducing drag', '''
        Lower C_D (smooth shapes, tapered tails), lower frontal area, or lower density (altitude). Cyclists draft because the leader's wake has slower air. Golf balls have dimples: the turbulent boundary layer clings longer and shrinks the wake.
    ''', 'Cyclist power', '''
        rho, CdA, m, Crr = 1.225, 0.32, 80, 0.004
        for kmh in (25, 35, 45):
            v = kmh / 3.6
            print(kmh, round((0.5 * rho * CdA * v ** 3 + Crr * m * 9.81 * v)))  ## watts
    ''')],
    [P('Drag (N, one decimal): ρ = 1.225, v = 30 m/s, C_D = 0.3, A = 2.2', '0.5*1.225*900*0.3*2.2', '½ρv²C_DA.', tol=0.05, unit='N'),
     P('Drag force factor when speed doubles', 4, 'v².'),
     P('Drag power factor when speed doubles', 8, 'v³.')],
    [('Drag force grows with...', ['v²', 'v'], 0, ''),
     ('Why do golf balls have dimples?', ['A turbulent boundary layer shrinks the wake', 'Decoration'], 0, '')],
    ('Range vs speed', [
        ('An electric car: drag + rolling power and a 60 kWh battery', 'rho, CdA, m, Crr, E = 1.225, 0.6, 1800, 0.009, 60e3 * 3600 * 0.9\npower = lambda v: 0.5 * rho * CdA * v ** 3 + Crr * m * 9.81 * v'),
        ('Range in km at several speeds', 'for kmh in (80, 100, 120, 140):\n    v = kmh / 3.6\n    print(kmh, round(E / power(v) * v / 1000))')]),
    ('Parachute', '''
        Print the drag (N) on a parachute with C_D = 1.5, A = 30 m² at 5 m/s in air (ρ = 1.225), rounded to 2 decimals.
    ''', 'print(round(0.5 * 1.225 * 25 * 1.5 * 30, 2))', '½ρv²C_DA.'),
    ('Drag equation?', 'F_D = ½ρv²C_DA: force ∝ v², power ∝ v³.'))

L('Terminal velocity', 15, ['p220.terminal'], [
    ('When drag balances weight', '''
        A falling object accelerates until drag equals weight: mg = ½ρv_t²C_DA, so **v_t = √(2mg/(ρC_DA))**.

        Skydiver belly-down ~55 m/s; head-down ~80 m/s; with an open parachute ~5 m/s.

        Small particles reach terminal speed almost instantly: why dust hangs in air and fine sediment settles slowly.
    ''', 'Terminal speeds', '''
        import math
        rho = 1.225
        for name, m, Cd, A in [("skydiver", 80, 1.0, 0.5), ("parachute", 90, 1.5, 30), ("hailstone 2 cm", 0.0038, 0.5, 3.14e-4)]:
            print(name, round(math.sqrt(2 * m * 9.81 / (rho * Cd * A)), 2))
    '''),
    ('Approaching terminal velocity', '''
        With quadratic drag the speed is v(t) = v_t tanh(gt/v_t). After about 3v_t/g seconds you're within 1%.
    ''', 'Simulation vs formula', '''
        import math
        vt, g, dt = 55.0, 9.81, 0.001
        v, t = 0.0, 0.0
        while t < 10:
            v += g * (1 - (v / vt) ** 2) * dt
            t += dt
        print(round(v, 4), round(vt * math.tanh(g * 10 / vt), 4))
    ''')],
    [P('Terminal speed (m/s, two decimals): 80 kg, C_D = 1, A = 0.5, ρ = 1.225', 'math.sqrt(2*80*9.81/(1.225*0.5))', '√(2mg/ρC_DA).', tol=0.005, unit='m/s'),
     P('Factor v_t changes by if mass quadruples', 2, '√m.'),
     P('Speed (m/s, three decimals) after 5 s with v_t = 55', '55*math.tanh(9.81*5/55)', 'v_t tanh(gt/v_t).', tol=0.0005, unit='m/s')],
    [('At terminal velocity, acceleration is...', ['zero', 'g'], 0, ''),
     ('Opening a parachute increases...', ['C_D·A', 'mass'], 0, '')],
    ('Skydive profile', [
        ('Freefall then canopy opening at 60 s', 'rho, m, dt = 1.225, 85.0, 0.01\nv, t, out = 0.0, 0.0, []\nwhile t < 90:\n    CdA = 0.5 if t < 60 else 40.0\n    v += (9.81 - 0.5 * rho * CdA * v * v / m) * dt\n    t += dt\n    if abs(t - round(t)) < dt / 2 and round(t) % 15 == 0:\n        out.append((round(t), round(v, 1)))'),
        ('Speed every 15 s', 'print(out)')]),
    ('Raindrop', '''
        A 4 mm raindrop (m = 3.35e−5 kg, C_D = 0.5, A = 1.257e−5 m²) falls in air (1.225). Print its terminal speed rounded to 2 decimals.
    ''', 'import math\nprint(round(math.sqrt(2 * 3.35e-5 * 9.81 / (1.225 * 0.5 * 1.257e-5)), 2))', 'Same formula.'),
    ('Terminal velocity?', 'The speed where drag equals weight: v_t = √(2mg/(ρC_DA)).'))

L('Lift', 18, ['p220.lift'], [
    ('How wings work', '''
        A wing turns the airflow downward; by Newton's third law the air pushes the wing up. The pressure is lower above and higher below.

        **L = ½ρv²C_L S** (S = wing area). C_L rises with angle of attack up to the **stall** (~15°), where flow separates and lift collapses.

        Level flight: L = mg. So a plane must fly faster in thinner air, or with flaps out to raise C_L at low speed.
    ''', 'Stall speed', '''
        import math
        m, S, CLmax = 1100.0, 16.2, 1.6  ## small aircraft
        for rho in (1.225, 1.007, 0.736):  ## sea level, 2 km, 5 km
            print(rho, round(math.sqrt(2 * m * 9.81 / (rho * S * CLmax)), 2))
    '''),
    ('Lift and drag together', '''
        Lift-to-drag ratio L/D measures efficiency. Gliders reach 40–60; airliners ~17. In a glide, distance per height lost equals L/D.

        Producing lift also produces induced drag; long, slender wings (high aspect ratio) reduce it.
    ''', 'Glide range', '''
        for name, LD in [("hang glider", 12), ("airliner", 17), ("sailplane", 50)]:
            print(name, LD * 1.0)  ## km of glide per km of height
    ''')],
    [P('Lift (N, one decimal): ρ = 1.225, v = 50, C_L = 0.5, S = 16.2', '0.5*1.225*2500*0.5*16.2', '½ρv²C_LS.', tol=0.05, unit='N'),
     P('Stall speed (m/s, two decimals): 1100 kg, S = 16.2, C_L,max = 1.6, sea level', 'math.sqrt(2*1100*9.81/(1.225*16.2*1.6))', '√(2mg/ρSC_L).', tol=0.005, unit='m/s'),
     P('Glide distance (km) from 2 km with L/D = 17', 34, 'L/D × height.', unit='km')],
    [('Beyond the stall angle, lift...', ['collapses', 'keeps rising'], 0, ''),
     ('In thinner air, a plane must fly...', ['faster', 'slower'], 0, 'ρ drops, so v² must rise.')],
    ('Takeoff speed', [
        ('Required speed for lift = weight with flaps (C_L = 2.0)', 'import math\nv_to = lambda m, S, rho, CL=2.0: math.sqrt(2 * m * 9.81 / (rho * S * CL))'),
        ('A 70 t airliner (S = 122 m²) at sea level vs a hot high airport (ρ = 0.95)', 'print(round(v_to(70000, 122, 1.225), 1), round(v_to(70000, 122, 0.95), 1))')]),
    ('Banked turn', '''
        In a 30° banked level turn, lift must be mg/cos 30°. Print the load factor (lift/weight) rounded to 4 decimals.
    ''', 'import math\nprint(round(1 / math.cos(math.radians(30)), 4))', 'Vertical component balances weight.'),
    ('Lift equation?', 'L = ½ρv²C_LS; C_L rises with angle of attack until the stall.'))

M('p220-m05', {'p220.fd': 'finite differences for fluid models', 'p220.adv-diff': 'advection and diffusion', 'p220.cfl': 'numerical stability and the CFL condition'})

L('Finite differences', 18, ['p220.fd'], [
    ('From calculus to grids', '''
        CFD (computational fluid dynamics) replaces derivatives with differences on a grid:

        - ∂u/∂x ≈ (u_{i+1} − u_{i−1})/(2Δx)
        - ∂²u/∂x² ≈ (u_{i+1} − 2u_i + u_{i−1})/Δx²

        Errors shrink like Δx² for these centred formulas. Finer grids are more accurate and much more expensive.
    ''', 'Second derivative on a grid', '''
        import math
        dx = 0.01
        xs = [i * dx for i in range(101)]
        u = [math.sin(x) for x in xs]
        i = 50
        print(round((u[i + 1] - 2 * u[i] + u[i - 1]) / dx ** 2, 6), round(-math.sin(xs[i]), 6))
    '''),
    ('Boundary conditions', '''
        Every grid needs values at its edges: fixed values (Dirichlet: a wall at 20 °C), fixed fluxes (Neumann: an insulated wall), or periodic.

        Wrong boundary conditions are the most common reason a simulation gives confident nonsense.
    ''', 'Steady temperature in a rod by relaxation', '''
        n = 11
        T = [0.0] * n
        T[0], T[-1] = 100.0, 20.0  ## fixed ends
        for _ in range(2000):
            T = [T[0]] + [(T[i - 1] + T[i + 1]) / 2 for i in range(1, n - 1)] + [T[-1]]
        print([round(t, 2) for t in T])  ## linear profile
    ''')],
    [P('Centred-difference error factor when Δx halves', 4, 'Error ∝ Δx².'),
     P('Steady rod temperature at the midpoint between 100 and 20', 60, 'Linear profile.'),
     P('Grid points in [0, 1] with Δx = 0.01, including ends', 101, '1/0.01 + 1.')],
    [('An insulated wall is a...', ['Neumann (zero-flux) condition', 'Dirichlet condition'], 0, ''),
     ('Halving Δx in a 2D grid multiplies the points by...', ['4', '2'], 0, '')],
    ('Convergence study', [
        ('Error of the centred second difference for several Δx', 'import math\nerr = lambda dx: abs((math.sin(1 + dx) - 2 * math.sin(1) + math.sin(1 - dx)) / dx ** 2 + math.sin(1))'),
        ('Ratio of errors when Δx halves (≈ 4)', 'for dx in (0.1, 0.05, 0.025):\n    print(dx, f"{err(dx):.3e}", round(err(dx) / err(dx / 2), 2))')]),
    ('Rod with a heater', '''
        Relax a 21-point rod with ends at 0 and a fixed 50 at the middle point (index 10) for 5000 iterations. Print the value at index 5 rounded to 2 decimals.
    ''', 'n = 21\nT = [0.0] * n\nfor _ in range(5000):\n    T = [0.0] + [(T[i - 1] + T[i + 1]) / 2 for i in range(1, n - 1)] + [0.0]\n    T[10] = 50.0\nprint(round(T[5], 2))', 'Linear between fixed points.'),
    ('Finite difference for ∂²u/∂x²?', '(u_{i+1} − 2u_i + u_{i−1})/Δx², error ∝ Δx².'))

L('Advection and diffusion', 20, ['p220.adv-diff'], [
    ('Two ways things spread', '''
        - **Diffusion** ∂c/∂t = D ∂²c/∂x²: spreading from high to low concentration (heat in a solid, dye in still water)
        - **Advection** ∂c/∂t = −u ∂c/∂x: being carried along by the flow

        Real flows do both. The **Péclet number** Pe = uL/D says which dominates.
    ''', 'Diffusing a spike', '''
        n, D, dx, dt = 51, 1e-3, 0.02, 0.1
        c = [0.0] * n
        c[25] = 1.0 / dx
        for _ in range(200):
            c = [0.0] + [c[i] + D * dt / dx ** 2 * (c[i + 1] - 2 * c[i] + c[i - 1]) for i in range(1, n - 1)] + [0.0]
        print(round(sum(c) * dx, 6), round(max(c), 4))  ## total conserved, peak falling
    '''),
    ('Validating against an exact solution', '''
        A point release diffuses into a Gaussian with variance σ² = 2Dt. Compare the simulation's spread with √(2Dt): that's how you validate a solver before trusting it on problems without exact answers.
    ''', 'Measured spread vs theory', '''
        import math
        n, D, dx, dt = 201, 1e-3, 0.01, 0.02
        c = [0.0] * n
        c[100] = 1.0 / dx
        steps = 1000
        for _ in range(steps):
            c = [0.0] + [c[i] + D * dt / dx ** 2 * (c[i + 1] - 2 * c[i] + c[i - 1]) for i in range(1, n - 1)] + [0.0]
        xs = [(i - 100) * dx for i in range(n)]
        var = sum(x * x * ci for x, ci in zip(xs, c)) * dx
        print(round(math.sqrt(var), 4), round(math.sqrt(2 * D * steps * dt), 4))
    ''')],
    [P('Spread σ (four decimals) for D = 1e-3 after 20 s', 'math.sqrt(2*1e-3*20)', '√(2Dt).', tol=0.0001),
     P('Péclet number: u = 0.1, L = 1, D = 1e-3', 100, 'uL/D.'),
     P('Factor spread grows when time quadruples', 2, '√t.')],
    [('High Péclet number means...', ['advection dominates', 'diffusion dominates'], 0, ''),
     ('Validating a solver means...', ['comparing with a known exact solution', 'running it longer'], 0, '')],
    ('Pollutant in a river', [
        ('Upwind advection plus diffusion', 'n, u, D, dx, dt = 200, 0.5, 0.01, 0.1, 0.05\nc = [0.0] * n\nfor i in range(10, 20):\n    c[i] = 1.0'),
        ('Where is the peak after 20 s?', 'for _ in range(400):\n    c = [0.0] + [c[i] - u * dt / dx * (c[i] - c[i - 1]) + D * dt / dx ** 2 * (c[i + 1] - 2 * c[i] + c[i - 1]) for i in range(1, n - 1)] + [0.0]\nk = max(range(n), key=lambda i: c[i])\nprint(round(k * dx, 1), round(c[k], 3))')]),
    ('Mass conservation', '''
        Diffuse a unit spike (n = 31, D·dt/dx² = 0.25) for 100 steps with zero ends far away. Print the total (sum of c) rounded to 6 decimals.
    ''', 'n = 31\nc = [0.0] * n\nc[15] = 1.0\nfor _ in range(100):\n    c = [0.0] + [c[i] + 0.25 * (c[i + 1] - 2 * c[i] + c[i - 1]) for i in range(1, n - 1)] + [0.0]\nprint(round(sum(c), 6))', 'Some may leak at the edges after many steps.'),
    ('Advection vs diffusion?', 'Advection carries a quantity with the flow; diffusion spreads it from high to low concentration.'))

L('Numerical stability and the CFL condition', 18, ['p220.cfl'], [
    ('When simulations blow up', '''
        Explicit schemes have a time-step limit. Exceed it and errors grow exponentially: the result fills with huge oscillating numbers.

        - Diffusion: **D Δt/Δx² ≤ ½**
        - Advection: **Courant number u Δt/Δx ≤ 1** (the CFL condition: information may not jump more than one cell per step)

        Halving Δx forces Δt down by 2 (advection) or 4 (diffusion): fine grids get expensive fast.
    ''', 'Stable vs unstable diffusion', '''
        def run(r, steps=60):
            n = 21
            c = [0.0] * n
            c[10] = 1.0
            for _ in range(steps):
                c = [0.0] + [c[i] + r * (c[i + 1] - 2 * c[i] + c[i - 1]) for i in range(1, n - 1)] + [0.0]
            return round(max(abs(v) for v in c), 4)
        print(run(0.4), run(0.6))  ## r = DΔt/Δx²
    '''),
    ('Implicit methods', '''
        Implicit schemes (solve a linear system each step) are stable for any Δt; accuracy still limits Δt, but they can take much bigger steps for slow processes.

        Choosing between them is a trade: cheap small steps vs expensive large steps.
    ''', 'Maximum stable time step', '''
        D, u = 1e-3, 0.5
        for dx in (0.1, 0.05, 0.01):
            print(dx, round(0.5 * dx * dx / D, 4), round(dx / u, 4))  ## diffusion and advection limits
    ''')],
    [P('Max stable Δt (s) for diffusion: D = 1e-3, Δx = 0.01', 0.05, 'Δx²/(2D).', unit='s'),
     P('Courant number: u = 2, Δt = 0.01, Δx = 0.05', 0.4, 'uΔt/Δx.'),
     P('Max Δt (s) for advection: u = 0.5, Δx = 0.05', 0.1, 'Δx/u.', unit='s')],
    [('Courant number above 1 means...', ['instability', 'more accuracy'], 0, ''),
     ('Implicit schemes are...', ['stable for large steps but cost more per step', 'always cheaper'], 0, '')],
    ('Stability explorer', [
        ('Amplification of the worst-case mode for explicit diffusion: |1 − 4r|', 'amp = lambda r: abs(1 - 4 * r)'),
        ('Find the largest stable r', 'rs = [k / 1000 for k in range(1, 1000)]\nprint(max(r for r in rs if amp(r) <= 1))')]),
    ('Step budget', '''
        A diffusion model needs 100 s simulated with D = 2e−5 and Δx = 0.001. Print the minimum number of explicit steps (Δt = Δx²/(2D)).
    ''', 'import math\ndt = 0.001 ** 2 / (2 * 2e-5)\nprint(math.ceil(100 / dt))', 'Total time / max Δt.'),
    ('CFL condition?', 'uΔt/Δx ≤ 1: information must not travel more than one cell per time step.'))
