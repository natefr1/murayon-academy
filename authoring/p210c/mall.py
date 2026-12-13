# PHY210 Thermodynamics.

M('p210-m01', {'p210.heat-capacity': 'temperature, heat and heat capacity', 'p210.latent': 'phase changes and latent heat', 'p210.first-law': 'the first law of thermodynamics'})

L('Temperature and heat capacity', 18, ['p210.heat-capacity'], [
    ('Heat is energy in transit', '''
        Temperature measures the average kinetic energy of molecules. **Heat** Q is energy transferred because of a temperature difference.

        Q = mcΔT, where c is the specific heat capacity (J/kg·K). Water's c = 4186 J/kg·K is unusually high, which is why oceans moderate climates and water is the standard coolant.

        Kelvin: K = °C + 273.15. Absolute zero is 0 K.
    ''', 'Heating different materials', '''
        materials = {"water": 4186, "aluminium": 900, "copper": 385, "steel": 490}
        Q = 10_000.0  ## J
        for name, c in materials.items():
            print(name, round(Q / (1.0 * c), 2))  ## temperature rise of 1 kg
    '''),
    ('Mixing', '''
        When hot and cold bodies mix in isolation, heat lost = heat gained:

        m₁c₁(T₁ − T) = m₂c₂(T − T₂) → T = (m₁c₁T₁ + m₂c₂T₂)/(m₁c₁ + m₂c₂).

        It's a weighted average, weighted by heat capacity mc.
    ''', 'Quenching a steel part', '''
        m_s, c_s, T_s = 2.0, 490, 800.0
        m_w, c_w, T_w = 10.0, 4186, 20.0
        T = (m_s * c_s * T_s + m_w * c_w * T_w) / (m_s * c_s + m_w * c_w)
        print(round(T, 2))
    ''')],
    [P('Energy to heat 2 kg of water by 30 K', 251160, 'mcΔT.', unit='J'),
     P('25 °C in kelvin', 298.15, '+ 273.15.', unit='K'),
     P('Final temperature mixing 1 kg water at 80 °C with 1 kg at 20 °C', 50, 'Equal heat capacities.', unit='°C'),
     P('Rise of 1 kg copper given 3850 J', 10, 'Q/(mc).', unit='K')],
    [('Why is water a good coolant?', ['High specific heat capacity', 'Low density'], 0, ''),
     ('Mixing gives a temperature that is...', ['a heat-capacity-weighted average', 'the higher one'], 0, '')],
    ('Kettle model', [
        ('A 2 kW kettle heating 1.5 kg of water from 15 °C at 90% efficiency', 'P, eta, m, c, T0 = 2000.0, 0.9, 1.5, 4186, 15.0'),
        ('Time to boil (s and min)', 't = m * c * (100 - T0) / (P * eta)\nprint(round(t, 1), round(t / 60, 2))')]),
    ('Mixed bath', '''
        40 kg of water at 45 °C mixed with 20 kg at 15 °C. Print the final temperature.
    ''', 'print((40 * 45 + 20 * 15) / 60)', 'Same c cancels.'),
    ('Q = mcΔT means?', 'The heat needed to change the temperature of mass m with specific heat c by ΔT.'))

L('Phase changes', 15, ['p210.latent'], [
    ('Latent heat', '''
        During melting or boiling, added heat breaks bonds instead of raising temperature: Q = mL.

        Water: melting L_f = 334 kJ/kg, boiling L_v = 2260 kJ/kg. Boiling 1 kg of water takes 5× the energy of heating it from 0 to 100 °C.

        Evaporative cooling (sweat, cooling towers, heat pipes) exploits the huge L_v.
    ''', 'Ice at −20 °C to steam', '''
        m = 1.0
        steps = [
            ("warm ice", m * 2100 * 20),
            ("melt", m * 334_000),
            ("heat water", m * 4186 * 100),
            ("boil", m * 2_260_000),
        ]
        for name, q in steps:
            print(name, round(q))
        print("total", round(sum(q for _, q in steps)))
    '''),
    ('Heat pipes and phase-change cooling', '''
        A heat pipe evaporates fluid at the hot end and condenses it at the cold end, moving heat far faster than solid copper. Laptops, spacecraft and high-power LEDs use them.
    ''', 'Water evaporation cooling power', '''
        Lv = 2.26e6  ## J/kg
        for g_per_hour in (100, 500, 1000):
            print(g_per_hour, round(g_per_hour / 1000 * Lv / 3600, 1))  ## watts
    ''')],
    [P('Energy to melt 2 kg of ice at 0 °C (kJ)', 668, '2 × 334.', unit='kJ'),
     P('Energy to boil 0.5 kg of water at 100 °C (kJ)', 1130, '0.5 × 2260.', unit='kJ'),
     P('Cooling power (W, one decimal) evaporating 1 kg/h of water', '2.26e6/3600', 'L_v·rate.', tol=0.05, unit='W')],
    [('During melting, added heat...', ['breaks bonds; temperature stays constant', 'raises temperature'], 0, ''),
     ('Which is larger for water?', ['Latent heat of vaporisation', 'Latent heat of fusion'], 0, '')],
    ('Heating curve', [
        ('Temperature of 1 kg of ice heated at 1 kW, starting at −20 °C', 'def temp_at(t, P=1000.0):\n    Q = P * t\n    for size, slope, start in [(42000, 2100, -20), (334000, None, 0), (418600, 4186, 0), (2260000, None, 100)]:\n        if Q <= size:\n            return start + Q / slope if slope else start\n        Q -= size\n    return 100'),
        ('Sample the curve', 'for t in (0, 30, 200, 500, 700, 2000):\n    print(t, round(temp_at(t), 2))')]),
    ('Ice in a drink', '''
        How much ice (kg) at 0 °C cools 0.3 kg of water from 25 °C to 0 °C? (Ice melts; c = 4186, L = 334000.) Print it rounded to 4 decimals.
    ''', 'print(round(0.3 * 4186 * 25 / 334000, 4))', 'mcΔT = m_ice·L.'),
    ('Latent heat?', 'Energy per kilogram to change phase at constant temperature: Q = mL.'))

L('The first law', 18, ['p210.first-law'], [
    ('Energy conservation for heat', '''
        **ΔU = Q − W**: the change in internal energy equals heat added minus work done **by** the system.

        Compress a gas (work done on it) and it heats up: a bicycle pump warms, diesel engines ignite fuel by compression alone.

        Let a gas expand while doing work and it cools: aerosol cans, refrigeration.
    ''', 'Energy bookkeeping', '''
        cases = [("heat in, no work", 500, 0), ("heat in, expands", 500, 200), ("compressed, insulated", 0, -300)]
        for name, Q, W in cases:
            print(name, Q - W)
    '''),
    ('Work by a gas', '''
        A gas pushing a piston does work W = ∫P dV. At constant pressure, W = PΔV.

        On a P–V diagram, work is the **area under the curve**; around a closed cycle, the enclosed area is the net work per cycle: that's what an engine outputs.
    ''', 'Work at constant pressure', '''
        P = 101_325.0  ## Pa
        V1, V2 = 0.010, 0.015  ## m³
        print(round(P * (V2 - V1), 2))
    ''')],
    [P('ΔU when 500 J heat added and gas does 200 J work', 300, 'Q − W.', unit='J'),
     P('ΔU when 300 J of work is done on an insulated gas', 300, 'W = −300.', unit='J'),
     P('Work (J, two decimals) at 101325 Pa expanding 0.005 m³', '101325*0.005', 'PΔV.', tol=0.005, unit='J')],
    [('Compressing a gas in an insulated cylinder...', ['heats it', 'cools it'], 0, ''),
     ('Net work of a cycle on a P–V diagram is...', ['the enclosed area', 'the highest pressure'], 0, '')],
    ('Cycle work', [
        ('A rectangular cycle on a P–V diagram (Pa, m³)', 'cycle = [(100e3, 0.001), (300e3, 0.001), (300e3, 0.003), (100e3, 0.003)]'),
        ('Net work by the shoelace area', 'W = 0.5 * abs(sum(p1 * v2 - p2 * v1 for (p1, v1), (p2, v2) in zip(cycle, cycle[1:] + cycle[:1])))\nprint(W)')]),
    ('Piston', '''
        A gas absorbs 1200 J and expands from 2 L to 5 L at 200 kPa. Print ΔU in J.
    ''', 'W = 200e3 * (5 - 2) / 1000\nprint(1200 - W)', 'W = PΔV with litres to m³.'),
    ('First law?', 'ΔU = Q − W: internal energy changes by heat added minus work done by the system.'))

M('p210-m02', {'p210.conduction': 'conduction and thermal resistance', 'p210.convection': 'convection and cooling', 'p210.radiation': 'thermal radiation'})

L('Conduction', 18, ['p210.conduction'], [
    ('Heat flowing through solids', '''
        Fourier's law: heat rate through a slab q = kAΔT/L (W). k is thermal conductivity: copper ~400, aluminium ~205, glass ~1, foam insulation ~0.03 W/m·K.

        Thermal **resistance** R_th = L/(kA) (K/W), so q = ΔT/R_th: exactly like Ohm's law. Layers in series add resistances.
    ''', 'Heat loss through a wall', '''
        A, dT = 10.0, 20.0  ## m², K
        layers = [("brick", 0.1, 0.7), ("insulation", 0.08, 0.035), ("plaster", 0.015, 0.25)]
        R = sum(L / (k * A) for _, L, k in layers)
        print(round(R, 4), round(dT / R, 1))  ## K/W and watts
    '''),
    ('Electronics cooling', '''
        A chip's temperature: T_j = T_ambient + P × (R_junction-case + R_case-sink + R_sink-air).

        Thermal paste lowers R_case-sink by filling microscopic air gaps; a bigger heatsink lowers R_sink-air.
    ''', 'Chip temperature', '''
        P, T_amb = 65.0, 30.0
        Rs = {"junction-case": 0.3, "paste": 0.1, "heatsink": 0.5}
        print(round(T_amb + P * sum(Rs.values()), 1))
    ''')],
    [P('Heat through 1 m² of glass, 4 mm, ΔT = 20 K (k = 1)', 5000, 'kAΔT/L.', unit='W'),
     P('R_th (K/W) of 0.1 m foam, k = 0.04, A = 5 m²', 0.5, 'L/(kA).', unit='K/W'),
     P('Chip temperature: 65 W, 0.9 K/W total, 30 °C ambient', 88.5, 'T + PR.', unit='°C')],
    [('Thermal resistances in layers...', ['add', 'multiply'], 0, 'Like resistors in series.'),
     ('Thermal paste helps by...', ['filling air gaps', 'storing heat'], 0, '')],
    ('Heatsink selection', [
        ('Required sink resistance for a maximum junction temperature', 'def max_sink(P, Tj_max, Tamb, R_jc, R_paste):\n    return (Tj_max - Tamb) / P - R_jc - R_paste'),
        ('A 120 W chip, limit 95 °C, 35 °C ambient', 'print(round(max_sink(120, 95, 35, 0.2, 0.08), 4))')]),
    ('Window loss', '''
        A 2 m² double-glazed window has R_th = 0.15 K/W total. Print the heat loss (W) for 21 °C inside and −4 °C outside, rounded to 1 decimal.
    ''', 'print(round(25 / 0.15, 1))', 'ΔT/R.'),
    ("Fourier's law?", 'q = kAΔT/L, equivalently ΔT/R_th with R_th = L/(kA).'))

L('Convection and cooling', 18, ['p210.convection'], [
    ('Heat carried by moving fluid', '''
        Convection: q = hAΔT, with h the heat-transfer coefficient (W/m²·K):

        - still air: 5–25
        - forced air (fans): 25–250
        - water: 500–10,000+

        That's why liquid cooling handles far more power than air for the same area.

        **Newton's law of cooling**: an object cools as T(t) = T_env + (T₀ − T_env)e^{−t/τ}, τ = mc/(hA).
    ''', 'Coffee cooling', '''
        import math
        T_env, T0, tau = 21.0, 90.0, 900.0  ## τ in seconds
        for minutes in (0, 5, 10, 20, 40):
            print(minutes, round(T_env + (T0 - T_env) * math.exp(-minutes * 60 / tau), 1))
    '''),
    ('Carrying heat away with flow', '''
        A coolant flow removes q = ṁ c ΔT (ṁ in kg/s). To remove 1 kW with water warming by 10 K: ṁ = 1000/(4186 × 10) ≈ 0.024 kg/s ≈ 1.4 L/min.
    ''', 'Coolant flow sizing', '''
        q, c = 1000.0, 4186
        for dT in (5, 10, 20):
            mdot = q / (c * dT)
            print(dT, round(mdot, 4), round(mdot * 60, 2))  ## kg/s and L/min
    ''')],
    [P('Convective loss: h = 10, A = 2 m², ΔT = 15 K', 300, 'hAΔT.', unit='W'),
     P('Water flow (kg/s, four decimals) to remove 2 kW at ΔT = 10 K', '2000/(4186*10)', 'q/(cΔT).', tol=0.0001, unit='kg/s'),
     P('Fraction of the initial temperature excess left after one τ (four decimals)', 'math.exp(-1)', 'e⁻¹.', tol=0.0001)],
    [('Which has the highest h?', ['Water flow', 'Still air'], 0, ''),
     ("Newton's cooling is...", ['exponential approach to ambient', 'linear'], 0, '')],
    ('Cooling time', [
        ('Time for an object to cool to a target', 'import math\n\ndef time_to(T_target, T0, T_env, m, c, h, A):\n    tau = m * c / (h * A)\n    return -tau * math.log((T_target - T_env) / (T0 - T_env))'),
        ('An aluminium part (0.5 kg) from 200 °C to 50 °C in still vs fan air', 'for h in (10, 60):\n    print(h, round(time_to(50, 200, 25, 0.5, 900, h, 0.03) / 60, 1))')]),
    ('Fan cooling', '''
        A board dissipates 40 W from 0.05 m² of surface at h = 80 W/m²·K. Print the steady surface temperature rise ΔT = q/(hA).
    ''', 'print(40 / (80 * 0.05))', 'Rearrange q = hAΔT.'),
    ('Why does liquid cooling outperform air?', 'Liquids have far higher heat-transfer coefficients and heat capacities.'))

L('Thermal radiation', 18, ['p210.radiation'], [
    ('Everything glows', '''
        Every surface emits radiation: q = εσAT⁴ (T in **kelvin**), σ = 5.67 × 10⁻⁸ W/m²K⁴, emissivity 0 ≤ ε ≤ 1.

        Net exchange with surroundings: q = εσA(T⁴ − T_s⁴).

        Because of T⁴, radiation dominates at high temperatures and in vacuum (spacecraft can only cool by radiating).

        Wien's law: peak wavelength λ_max = 2.898 × 10⁻³/T: the Sun (5800 K) peaks in visible light, people (310 K) in infrared.
    ''', 'Radiated power vs temperature', '''
        sigma = 5.67e-8
        for T in (300, 600, 1200, 2400):
            print(T, round(sigma * T ** 4))  ## W/m² for a black body
    '''),
    ('Spacecraft radiators', '''
        A satellite must radiate all its waste heat. Radiator area A = P/(εσ(T⁴ − T_space⁴)). Coatings with low solar absorption and high infrared emissivity keep it cool in sunlight.
    ''', 'Radiator area', '''
        sigma, eps = 5.67e-8, 0.9
        P, T = 2000.0, 300.0
        print(round(P / (eps * sigma * (T ** 4 - 3 ** 4)), 3))  ## m²
    ''')],
    [P('Black-body emission at 300 K (W/m², one decimal)', '5.67e-8*300**4', 'σT⁴.', tol=0.05, unit='W/m²'),
     P('Factor emission rises when kelvin temperature doubles', 16, '2⁴.'),
     P('Wien peak (µm, three decimals) at 5800 K', '2.898e-3/5800*1e6', 'b/T.', tol=0.0005, unit='µm')],
    [('Radiated power scales as...', ['T⁴', 'T'], 0, ''),
     ('In space, the only way to dump heat is...', ['radiation', 'convection'], 0, '')],
    ('Equilibrium temperature', [
        ('Absorbed sunlight balances emitted infrared: (1 − albedo)S/4 = σT⁴', 'S, albedo, sigma = 1361.0, 0.3, 5.67e-8'),
        ("Earth's equilibrium temperature without a greenhouse effect", 'T = ((1 - albedo) * S / 4 / sigma) ** 0.25\nprint(round(T, 1), round(T - 273.15, 1))')]),
    ('Hot plate', '''
        A 0.04 m² plate (ε = 0.85) at 500 K in a 300 K room. Print the net radiated power (W), rounded to 1 decimal.
    ''', 'print(round(0.85 * 5.67e-8 * 0.04 * (500 ** 4 - 300 ** 4), 1))', 'εσA(T⁴ − T_s⁴).'),
    ('Stefan-Boltzmann law?', 'q = εσAT⁴ with T in kelvin.'))

M('p210-m03', {'p210.ideal-gas': 'the ideal gas law', 'p210.processes': 'gas processes and work', 'p210.kinetic': 'kinetic theory'})

L('The ideal gas law', 18, ['p210.ideal-gas'], [
    ('PV = nRT', '''
        For most gases at ordinary conditions: **PV = nRT** (R = 8.314 J/mol·K, T in kelvin).

        Equivalent forms: PV = mR_sT with the specific gas constant (air: 287 J/kg·K), or P₁V₁/T₁ = P₂V₂/T₂ for a fixed amount.

        One mole at 0 °C and 1 atm occupies 22.4 L.
    ''', 'Tyre pressure rises when hot', '''
        P1, T1 = 220e3 + 101e3, 288.15  ## absolute pressure, 15 °C
        T2 = 333.15  ## 60 °C after hard driving
        P2 = P1 * T2 / T1  ## constant volume
        print(round((P2 - 101e3) / 1000, 1))  ## gauge kPa
    '''),
    ('Density of air', '''
        ρ = P/(R_s T). At sea level and 15 °C, ρ ≈ 1.225 kg/m³. Hot air is less dense: hot-air balloons and chimney draught. Engines make less power at altitude because each intake stroke holds less air.
    ''', 'Air density vs altitude and temperature', '''
        Rs = 287.05
        for P, T in [(101325, 288.15), (101325, 308.15), (79500, 288.15)]:
            print(P, T, round(P / (Rs * T), 4))
    ''')],
    [P('Moles (four decimals) in 1 m³ at 101325 Pa and 273.15 K', '101325/(8.314*273.15)', 'PV/RT.', tol=0.0001, unit='mol'),
     P('Air density (four decimals) at 101325 Pa, 288.15 K', '101325/(287.05*288.15)', 'P/(R_sT).', tol=0.0001, unit='kg/m³'),
     P('New pressure (kPa) when 300 kPa gas is heated from 300 K to 400 K at fixed volume', 400, 'P ∝ T.', unit='kPa')],
    [('Gas law temperatures must be in...', ['kelvin', 'Celsius'], 0, ''),
     ('Hot air is...', ['less dense', 'denser'], 0, '')],
    ('Balloon lift', [
        ('Density inside and outside', 'Rs, P = 287.05, 101325.0\nrho = lambda T: P / (Rs * T)\nV = 2800.0  # m³'),
        ('Lift (kg) with 100 °C inside and 15 °C outside', 'print(round(V * (rho(288.15) - rho(373.15)), 1))')]),
    ('Scuba tank', '''
        A 12 L tank at 200 bar (gauge ≈ absolute here) and 293 K. Print how many litres of air at 1 bar it releases at the same temperature.
    ''', 'print(12 * 200 / 1)', 'P₁V₁ = P₂V₂.'),
    ('Ideal gas law?', 'PV = nRT, with T in kelvin.'))

L('Gas processes', 20, ['p210.processes'], [
    ('Four standard processes', '''
        - **Isobaric** (constant P): W = PΔV
        - **Isochoric** (constant V): W = 0, Q = ΔU
        - **Isothermal** (constant T): W = nRT ln(V₂/V₁), Q = W
        - **Adiabatic** (no heat): PV^γ = constant, γ = 1.4 for air; W = (P₁V₁ − P₂V₂)/(γ − 1)

        Fast compressions (engine strokes) are nearly adiabatic; slow ones in good contact with surroundings are nearly isothermal.
    ''', 'Compressing air in an engine', '''
        T1, r, g = 300.0, 10.0, 1.4  ## compression ratio 10
        T2 = T1 * r ** (g - 1)  ## adiabatic: TV^(γ−1) constant
        print(round(T2, 1), round(T2 - 273.15, 1))
    '''),
    ('Comparing work', '''
        Compressing the same gas from V to V/2: isothermal needs less work than adiabatic, because in the adiabatic case the gas heats and pushes back harder. Multi-stage compressors with intercooling approach the isothermal ideal and save energy.
    ''', 'Isothermal vs adiabatic compression work', '''
        import math
        P1, V1, V2, g = 100e3, 0.001, 0.0005, 1.4
        W_iso = P1 * V1 * math.log(V1 / V2)
        P2 = P1 * (V1 / V2) ** g
        W_ad = (P2 * V2 - P1 * V1) / (g - 1)
        print(round(W_iso, 2), round(W_ad, 2))  ## work done on the gas
    ''')],
    [P('Work in an isochoric process', 0, 'No volume change.', unit='J'),
     P('Adiabatic final temperature (K, one decimal) for 300 K, ratio 10, γ = 1.4', '300*10**0.4', 'T·r^(γ−1).', tol=0.05, unit='K'),
     P('Isothermal work (J, two decimals) halving 1 L at 100 kPa', '100*math.log(2)', 'PV ln 2.', tol=0.005, unit='J')],
    [('In an isothermal process of an ideal gas, Q equals...', ['W', '0'], 0, 'ΔU = 0.'),
     ('Which compression needs less work?', ['Isothermal', 'Adiabatic'], 0, '')],
    ('Diesel ignition', [
        ('Adiabatic compression temperature for several ratios', 'T1, g = 320.0, 1.4\nratios = [8, 14, 18, 22]'),
        ('Which ratios exceed diesel autoignition (~ 520 K)?', 'for r in ratios:\n    T = T1 * r ** (g - 1)\n    print(r, round(T, 1), T > 520)')]),
    ('Adiabatic pressure', '''
        Air at 100 kPa is adiabatically compressed to 1/8 of its volume. Print the final pressure in kPa rounded to 1 decimal (γ = 1.4).
    ''', 'print(round(100 * 8 ** 1.4, 1))', 'PV^γ constant.'),
    ('Adiabatic process?', 'No heat exchange; PV^γ stays constant, so compression heats the gas.'))

L('Kinetic theory', 15, ['p210.kinetic'], [
    ('Molecules explain the gas law', '''
        Pressure is molecules hitting walls. Average kinetic energy per molecule: ½m⟨v²⟩ = (3/2)k_BT, k_B = 1.381 × 10⁻²³ J/K.

        RMS speed v_rms = √(3RT/M) (M in kg/mol). Nitrogen at room temperature: ~515 m/s, faster than sound.

        Lighter molecules move faster at the same temperature: why hydrogen and helium escape Earth's atmosphere.
    ''', 'Molecular speeds', '''
        import math
        R, T = 8.314, 293.15
        for gas, M in [("H2", 0.002), ("He", 0.004), ("N2", 0.028), ("CO2", 0.044)]:
            print(gas, round(math.sqrt(3 * R * T / M)))
    '''),
    ('Simulating molecules', '''
        A random walk of molecules reproduces diffusion: the spread grows like √t. That square root is why diffusion is fast over a cell but painfully slow across a room (which is why rooms mix by convection).
    ''', 'Random walk spread', '''
        import random, math
        random.seed(4)
        for steps in (100, 400, 1600):
            ds = []
            for _ in range(500):
                x = sum(random.choice((-1, 1)) for _ in range(steps))
                ds.append(x * x)
            print(steps, round(math.sqrt(sum(ds) / len(ds)), 1))  ## ≈ √steps
    ''')],
    [P('v_rms of N₂ at 293.15 K (m/s, nearest whole)', 'round(math.sqrt(3*8.314*293.15/0.028))', '√(3RT/M).'),
     P('Average KE per molecule (scientific: ×10⁻²¹ J, three decimals) at 300 K', '1.5*1.381e-23*300*1e21', '(3/2)k_BT.', tol=0.0005),
     P('Factor speed rises when kelvin temperature quadruples', 2, '√4.')],
    [('At the same temperature, lighter molecules...', ['move faster', 'move slower'], 0, ''),
     ('Diffusion distance grows like...', ['√t', 't'], 0, '')],
    ('Speed distribution sampler', [
        ('Sample molecular velocities: each component normal with variance kT/m', 'import random, math\nrandom.seed(1)\nk, T, m = 1.381e-23, 300.0, 4.65e-26  # N2 molecule\ns = math.sqrt(k * T / m)\nspeeds = [math.sqrt(sum(random.gauss(0, s) ** 2 for _ in range(3))) for _ in range(20000)]'),
        ('Mean and RMS speed vs theory', 'print(round(sum(speeds) / len(speeds)), round(math.sqrt(sum(v * v for v in speeds) / len(speeds))), round(math.sqrt(3 * k * T / m)))')]),
    ('Helium speed', '''
        Print the RMS speed of helium (M = 0.004 kg/mol) at 300 K, rounded to the nearest m/s.
    ''', 'import math\nprint(round(math.sqrt(3 * 8.314 * 300 / 0.004)))', '√(3RT/M).'),
    ('What is temperature in kinetic theory?', 'A measure of average molecular kinetic energy: ½m⟨v²⟩ = (3/2)k_BT.'))

M('p210-m04', {'p210.entropy': 'entropy and the second law', 'p210.carnot': 'heat engines and the Carnot limit', 'p210.refrigeration': 'refrigerators and heat pumps'})

L('Entropy and the second law', 18, ['p210.entropy'], [
    ('Why heat flows one way', '''
        Heat flows spontaneously from hot to cold, never the reverse. Entropy makes this precise: ΔS = Q/T for heat Q at temperature T.

        Heat Q leaving hot (T_h) and entering cold (T_c): ΔS = −Q/T_h + Q/T_c > 0.

        **Second law**: total entropy of an isolated system never decreases. Real processes always generate entropy: friction, mixing, heat flow across a temperature difference.
    ''', 'Entropy generated by heat flow', '''
        Q, Th, Tc = 1000.0, 400.0, 300.0
        print(round(-Q / Th + Q / Tc, 4))  ## J/K, positive
    '''),
    ('Entropy as counting', '''
        Microscopically, S = k_B ln Ω, where Ω counts the arrangements consistent with what you observe. Disordered states vastly outnumber ordered ones, so systems drift toward them.

        Shuffle a sorted deck and it essentially never returns to sorted order.
    ''', 'Counting arrangements', '''
        import math
        n = 100
        for k in (0, 10, 50):
            print(k, math.comb(n, k))  ## ways to have k "heads" out of 100
    ''')],
    [P('Entropy change (J/K, four decimals): 1000 J from 400 K to 300 K', '1000/300-1000/400', '−Q/T_h + Q/T_c.', tol=0.0001, unit='J/K'),
     P('Entropy of melting 1 kg ice at 273.15 K (J/K, two decimals)', '334000/273.15', 'Q/T.', tol=0.005, unit='J/K'),
     P('Arrangements of 4 coins with exactly 2 heads', 6, 'C(4, 2).')],
    [('Total entropy of an isolated system...', ['never decreases', 'always stays constant'], 0, ''),
     ('Heat flowing from cold to hot by itself would...', ['decrease total entropy (impossible)', 'increase it'], 0, '')],
    ('Mixing entropy', [
        ('Mix 1 kg water at 80 °C with 1 kg at 20 °C', 'import math\nc, T1, T2 = 4186, 353.15, 293.15\nTf = (T1 + T2) / 2'),
        ('ΔS of each part and the total (always positive)', 'dS1 = c * math.log(Tf / T1)\ndS2 = c * math.log(Tf / T2)\nprint(round(dS1, 3), round(dS2, 3), round(dS1 + dS2, 3))')]),
    ('Boiling entropy', '''
        Print the entropy change (J/K) when 0.5 kg of water boils at 373.15 K (L = 2.26e6 J/kg), rounded to 1 decimal.
    ''', 'print(round(0.5 * 2.26e6 / 373.15, 1))', 'ΔS = mL/T.'),
    ('Second law?', 'The total entropy of an isolated system never decreases; heat flows from hot to cold on its own.'))

L('Heat engines and the Carnot limit', 20, ['p210.carnot'], [
    ('Turning heat into work', '''
        An engine takes heat Q_h from a hot source, does work W, rejects Q_c to a cold sink: W = Q_h − Q_c. Efficiency η = W/Q_h.

        The second law caps it: **η ≤ 1 − T_c/T_h** (Carnot), temperatures in kelvin.

        A power plant with steam at 820 K and cooling at 300 K: η ≤ 63%. Real plants reach ~40%; combined-cycle gas plants ~60%.
    ''', 'Carnot limits', '''
        for Th, Tc in [(820, 300), (1500, 300), (373, 293)]:
            print(Th, Tc, round(1 - Tc / Th, 4))
    '''),
    ('Why waste heat is unavoidable', '''
        Even a perfect engine must dump heat to the cold side. Raising T_h (better materials) or lowering T_c is the only way up.

        The "waste" heat can still be used: combined heat and power plants heat buildings with it.
    ''', 'Energy flows in a power plant', '''
        P_elec, eta = 500e6, 0.38
        Qh = P_elec / eta
        print(round(Qh / 1e6), round((Qh - P_elec) / 1e6))  ## MW in, MW rejected
    ''')],
    [P('Carnot efficiency (four decimals): 820 K and 300 K', '1-300/820', '1 − T_c/T_h.', tol=0.0001),
     P('Work (J) from 1000 J input at η = 0.35', 350, 'ηQ_h.', unit='J'),
     P('Heat rejected (MW) by a 500 MW plant at 40% efficiency', 750, 'Q_h − W = 1250 − 500.', unit='MW')],
    [('Carnot efficiency depends only on...', ['the two temperatures', 'the working fluid'], 0, ''),
     ('Could an engine reach η = 1?', ['No, only with T_c = 0 K', 'Yes, with good design'], 0, '')],
    ('Otto cycle', [
        ('Ideal petrol-engine efficiency: 1 − 1/r^(γ−1)', 'otto = lambda r, g=1.4: 1 - 1 / r ** (g - 1)'),
        ('Efficiency for several compression ratios', 'for r in (8, 10, 12, 14):\n    print(r, round(otto(r), 4))')]),
    ('Real vs ideal', '''
        An engine runs between 900 K and 320 K and actually achieves 30%. Print the fraction of the Carnot limit it reaches, rounded to 4 decimals.
    ''', 'print(round(0.30 / (1 - 320 / 900), 4))', 'η/η_Carnot.'),
    ('Carnot limit?', 'No heat engine between T_h and T_c can exceed η = 1 − T_c/T_h.'))

L('Refrigerators and heat pumps', 18, ['p210.refrigeration'], [
    ('Pumping heat uphill', '''
        A refrigerator uses work W to move heat Q_c from cold to hot. Performance is the **coefficient of performance**:

        - Refrigerator: COP = Q_c/W ≤ T_c/(T_h − T_c)
        - Heat pump (heating): COP = Q_h/W ≤ T_h/(T_h − T_c)

        COPs above 1 are normal: a heat pump with COP 3.5 delivers 3.5 kW of heat for 1 kW of electricity, because it moves heat rather than making it.
    ''', 'Ideal heat-pump COP vs outdoor temperature', '''
        Th = 308.15  ## 35 °C delivery water
        for Tc_c in (10, 0, -10, -20):
            Tc = Tc_c + 273.15
            print(Tc_c, round(Th / (Th - Tc), 2))
    '''),
    ('The vapour-compression cycle', '''
        Compressor squeezes refrigerant vapour (hot) → condenser releases heat outside → expansion valve drops pressure (cold) → evaporator absorbs heat inside.

        It uses latent heat: the refrigerant boils at low pressure inside and condenses at high pressure outside.
    ''', 'Running cost comparison', '''
        heat_needed = 15_000  ## kWh per year
        price = 0.15
        for name, cop in [("resistive heater", 1.0), ("heat pump", 3.2)]:
            print(name, round(heat_needed / cop * price))
    ''')],
    [P('Ideal fridge COP (two decimals) between 275 K and 300 K', '275/25', 'T_c/(T_h − T_c).', tol=0.005),
     P('Heat delivered by a COP-3.5 heat pump using 2 kW', 7, 'COP × W.', unit='kW'),
     P('Ideal heating COP (two decimals) from 273.15 K to 308.15 K', '308.15/35', 'T_h/(T_h − T_c).', tol=0.005)],
    [('A heat pump COP of 3 means...', ['3 units of heat per unit of work', 'it breaks the first law'], 0, 'It moves heat; it does not create energy.'),
     ('COP drops when...', ['the temperature difference grows', 'the indoor temperature falls'], 0, '')],
    ('Cold-room sizing', [
        ('Heat leaking into a cold room, and compressor power at a realistic COP', 'Q_leak = 25 / 0.05  # ΔT 25 K across R_th 0.05 K/W\ncop_ideal = 268.15 / (303.15 - 268.15)\ncop_real = 0.45 * cop_ideal'),
        ('Compressor power needed', 'print(round(Q_leak, 1), round(cop_real, 3), round(Q_leak / cop_real, 1))')]),
    ('Fridge energy', '''
        A fridge removes 200 W of heat with COP 2.5. Print the heat (W) dumped into the kitchen.
    ''', 'W = 200 / 2.5\nprint(200 + W)', 'Q_h = Q_c + W.'),
    ('Why can COP exceed 1?', 'A heat pump moves existing heat rather than converting work into heat.'))

M('p210-m05', {'p210.cycles': 'power cycles', 'p210.cooling-design': 'cooling-system design', 'p210.energy-chain': 'energy conversion chains'})

L('Power cycles', 18, ['p210.cycles'], [
    ('Real engines as cycles', '''
        - **Otto** (petrol): η = 1 − 1/r^(γ−1)
        - **Diesel**: higher compression, fuel injected at constant pressure
        - **Brayton** (gas turbine, jet): η = 1 − 1/r_p^((γ−1)/γ), r_p the pressure ratio
        - **Rankine** (steam): boil water, expand through a turbine, condense

        Combined cycle: a gas turbine's hot exhaust boils water for a steam turbine, extracting work twice.
    ''', 'Brayton efficiency vs pressure ratio', '''
        g = 1.4
        for rp in (5, 10, 20, 40):
            print(rp, round(1 - 1 / rp ** ((g - 1) / g), 4))
    '''),
    ('Combined efficiency', '''
        If the first stage has efficiency η₁ and the second recovers η₂ of the rejected heat: η = η₁ + (1 − η₁)η₂.

        38% + 62% × 35% ≈ 60%.
    ''', 'Combined cycle', '''
        e1, e2 = 0.38, 0.35
        print(round(e1 + (1 - e1) * e2, 4))
    ''')],
    [P('Otto efficiency (four decimals) at r = 10, γ = 1.4', '1-1/10**0.4', '1 − r^{−0.4}.', tol=0.0001),
     P('Brayton efficiency (four decimals) at r_p = 20', '1-1/20**(0.4/1.4)', '1 − r_p^{−(γ−1)/γ}.', tol=0.0001),
     P('Combined η (four decimals): 0.38 then 0.35 of the rest', '0.38+0.62*0.35', 'η₁ + (1 − η₁)η₂.', tol=0.0001)],
    [('Higher compression ratio gives...', ['higher ideal efficiency', 'lower efficiency'], 0, ''),
     ('A combined cycle works by...', ['using one cycle’s waste heat to drive another', 'burning fuel twice'], 0, '')],
    ('Otto cycle states', [
        ('State temperatures of an ideal Otto cycle', 'g, r = 1.4, 9.0\nT1 = 300.0\nT2 = T1 * r ** (g - 1)\nT3 = T2 + 1800  # heat addition raises temperature by 1800 K\nT4 = T3 / r ** (g - 1)'),
        ('Efficiency from heat in and out vs the formula', 'q_in, q_out = T3 - T2, T4 - T1\nprint(round(1 - q_out / q_in, 6), round(1 - 1 / r ** (g - 1), 6))')]),
    ('Fuel to electricity', '''
        A plant burns fuel releasing 1200 MW with 58% efficiency. Print the electrical output in MW.
    ''', 'print(1200 * 0.58)', 'ηQ.'),
    ('Why are combined cycles more efficient?', "The second cycle extracts work from the first cycle's rejected heat."))

L('Cooling-system design', 20, ['p210.cooling-design'], [
    ('A design method', '''
        1. Find the heat load P (W) and the maximum allowed temperature
        2. Build the thermal resistance chain from source to ambient
        3. Required total R ≤ (T_max − T_ambient)/P
        4. Pick parts (paste, heatsink, fan, radiator, coolant flow) to meet it with margin
        5. Check transients: heat capacity buys time for short spikes

        Write down every assumption (ambient temperature, airflow, altitude). Most cooling failures come from wrong assumptions, not wrong formulas.
    ''', 'Required resistance', '''
        P, Tmax, Tamb = 250.0, 85.0, 40.0
        R_needed = (Tmax - Tamb) / P
        chain = {"die-case": 0.05, "paste": 0.03, "cold plate": 0.04}
        print(round(R_needed, 4), round(R_needed - sum(chain.values()), 4))  ## left for the radiator
    '''),
    ('Transients', '''
        A lumped model: C dT/dt = P − (T − T_amb)/R. Time constant τ = RC. A short 10 s burst with τ = 60 s barely moves the temperature; a sustained load reaches T_amb + PR.
    ''', 'Burst vs sustained load', '''
        R, C, Tamb, dt = 0.2, 300.0, 25.0, 0.1
        T, peak = Tamb, Tamb
        for k in range(int(600 / dt)):
            t = k * dt
            P = 400.0 if t < 10 else 100.0
            T += (P - (T - Tamb) / R) / C * dt
            peak = max(peak, T)
        print(round(peak, 2), round(T, 2), Tamb + 100 * R)
    ''')],
    [P('Required R (K/W) for 250 W, 85 °C max, 40 °C ambient', 0.18, '45/250.', unit='K/W'),
     P('Steady temperature: 100 W through 0.2 K/W at 25 °C', 45, 'T + PR.', unit='°C'),
     P('τ (s) for R = 0.2 K/W, C = 300 J/K', 60, 'RC.', unit='s')],
    [('Most cooling failures come from...', ['wrong assumptions', 'wrong formulas'], 0, ''),
     ('Heat capacity helps with...', ['short power spikes', 'sustained loads'], 0, '')],
    ('Radiator check', [
        ('Water loop: flow, coolant rise and radiator', 'P = 250.0\nmdot = 0.02  # kg/s water\ndT_water = P / (mdot * 4186)\nhA_radiator = 25.0  # W/K'),
        ('Coolant temperatures with 40 °C air', 'T_cool_out = 40 + P / hA_radiator\nprint(round(dT_water, 3), round(T_cool_out, 2), round(T_cool_out + dT_water, 2))')]),
    ('Fan upgrade', '''
        A heatsink has R = 0.6 K/W in still air and 0.25 K/W with a fan. For 80 W at 30 °C ambient, print both sink temperatures.
    ''', 'print(30 + 80 * 0.6, 30 + 80 * 0.25)', 'T + PR.'),
    ('Steps of cooling design?', 'Heat load and limit, resistance chain, required R, pick parts with margin, check transients.'))

L('Energy conversion chains', 18, ['p210.energy-chain'], [
    ('Following energy from source to use', '''
        Every system is a chain of conversions, each with an efficiency, and losses end up as heat.

        Petrol car: chemical → heat (engine ~30%) → mechanical → wheels (drivetrain ~90%).

        Battery EV: grid → charger (~90%) → battery (~95%) → motor/inverter (~90%) → wheels.

        Overall efficiency is the product. Find the weakest link: it dominates.
    ''', 'Well-to-wheel comparison', '''
        chains = {
            "petrol car": [0.85, 0.30, 0.90],
            "electric car, gas-fired grid": [0.55, 0.92, 0.90, 0.95, 0.88],
        }
        for name, effs in chains.items():
            total = 1.0
            for e in effs:
                total *= e
            print(name, round(total, 3))
    '''),
    ('Order-of-magnitude reasoning', '''
        Useful anchors: a person ~100 W at rest; 1 L petrol ≈ 9.7 kWh; a home ~1 kW average; sunlight ~1 kW/m² at noon; a car at highway speed ~15–20 kW.

        Estimate first, then compute. If the answer is 1000× off from your estimate, find out why before trusting either.
    ''', 'Solar panel output', '''
        area, irradiance, eta, sun_hours = 1.7, 1000.0, 0.21, 5.0
        print(round(area * irradiance * eta * sun_hours / 1000, 3))  ## kWh per day
    ''')],
    [P('Overall efficiency of 0.85 × 0.30 × 0.90 (four decimals)', '0.85*0.30*0.90', 'Multiply.', tol=0.0001),
     P('Energy in 40 L of petrol (kWh)', 388, '40 × 9.7.', unit='kWh'),
     P('Daily output (kWh, three decimals) of a 1.7 m², 21% panel with 5 sun-hours', '1.7*0.21*5', 'A·η·hours.', tol=0.0005, unit='kWh')],
    [('In a chain of conversions, overall efficiency is...', ['the product', 'the average'], 0, ''),
     ('Where does lost energy end up?', ['As heat', 'It disappears'], 0, '')],
    ('Energy audit', [
        ('A small workshop’s daily loads', 'loads = {"lathe": (2.2, 3), "lights": (0.4, 9), "compressor": (1.5, 2), "heater": (3.0, 4)}  # kW, hours'),
        ('Daily kWh per load and the largest share', 'kwh = {k: p * h for k, (p, h) in loads.items()}\nprint(kwh, max(kwh, key=kwh.get), round(sum(kwh.values()), 2))')]),
    ('Battery run time', '''
        A 75 kWh battery (95% usable, 90% drivetrain) powers a car needing 16 kW at highway speed. Print the hours of driving, rounded to 3 decimals.
    ''', 'print(round(75 * 0.95 * 0.9 / 16, 3))', 'Usable energy to the wheels / power.'),
    ('How do you find the weakest link?', 'Multiply the stage efficiencies and look for the smallest factor; it dominates the total.'))
