# PHY230 Waves, Acoustics and Optics.

M('p230-m01', {'p230.wave-basics': 'wave speed, frequency and wavelength', 'p230.superposition': 'superposition and interference', 'p230.standing': 'standing waves and resonance'})

L('Wave basics', 15, ['p230.wave-basics'], [
    ('Travelling disturbances', '''
        A wave carries energy without carrying matter along with it.

        **v = fλ**: speed = frequency × wavelength. Period T = 1/f.

        - Sound in air ~343 m/s (20 °C), in water ~1480, in steel ~5900
        - Light in vacuum 3.00 × 10⁸ m/s

        A travelling sine: y(x, t) = A sin(kx − ωt), k = 2π/λ, ω = 2πf.
    ''', 'Wavelengths of familiar waves', '''
        waves = [("middle C in air", 343, 261.6), ("WiFi 2.4 GHz", 3e8, 2.4e9), ("FM radio", 3e8, 100e6), ("ultrasound in tissue", 1540, 5e6)]
        for name, v, f in waves:
            print(name, f"{v / f:.3g} m")
    '''),
    ('Transverse and longitudinal', '''
        - **Transverse**: oscillation perpendicular to travel (strings, light)
        - **Longitudinal**: along travel (sound: compressions and rarefactions)

        Wave speed on a string: v = √(T/μ) (tension over mass per length). Tighten a guitar string and its pitch rises.
    ''', 'String speed and pitch', '''
        import math
        mu, L = 0.0005, 0.65  ## kg/m, scale length
        for T in (50, 70, 90):
            v = math.sqrt(T / mu)
            print(T, round(v, 1), round(v / (2 * L), 1))  ## fundamental frequency
    ''')],
    [P('Wavelength (m, four decimals) of 440 Hz sound at 343 m/s', '343/440', 'v/f.', tol=0.0001, unit='m'),
     P('Wavelength (cm, two decimals) of 2.4 GHz radio', '3e8/2.4e9*100', 'c/f.', tol=0.005, unit='cm'),
     P('Period (ms) of a 50 Hz wave', 20, '1/f.', unit='ms'),
     P('String wave speed: T = 80 N, μ = 0.0005 kg/m', 400, '√(T/μ).', unit='m/s')],
    [('Sound in air is...', ['longitudinal', 'transverse'], 0, ''),
     ('Tightening a string makes its pitch...', ['rise', 'fall'], 0, '')],
    ('Wave table', [
        ('A travelling sine wave', 'import math\nA, lam, f = 0.02, 0.5, 4.0\nk, w = 2 * math.pi / lam, 2 * math.pi * f\ny = lambda x, t: A * math.sin(k * x - w * t)'),
        ('Displacement along the string at two times', 'for t in (0.0, 0.0625):\n    print(t, [round(y(x / 8, t), 4) for x in range(5)])')]),
    ('Echo distance', '''
        An echo returns 0.8 s after a clap (sound 343 m/s). Print the distance to the wall (m).
    ''', 'print(343 * 0.8 / 2)', 'There and back.'),
    ('v = fλ means?', 'Wave speed equals frequency times wavelength.'))

L('Superposition and interference', 18, ['p230.superposition'], [
    ('Waves add', '''
        Where waves overlap, displacements **add**. In phase: constructive (bigger). Half a wavelength out: destructive (cancel).

        Two sources: path difference Δ = mλ → constructive; (m + ½)λ → destructive.

        Noise-cancelling headphones play the inverted sound; two speakers can create dead spots in a room.
    ''', 'Adding two sines with a phase shift', '''
        import math
        for deg in (0, 90, 180):
            ph = math.radians(deg)
            amp = max(abs(math.sin(t / 100) + math.sin(t / 100 + ph)) for t in range(0, 629))
            print(deg, round(amp, 3))
    '''),
    ('Beats', '''
        Two slightly different frequencies interfere to produce a loudness wobble at the **beat frequency** |f₁ − f₂|. Musicians tune by listening for beats to vanish.
    ''', 'Beat frequency', '''
        f1, f2 = 440.0, 443.0
        print(abs(f1 - f2), round(1 / abs(f1 - f2), 4))  ## beats per second, seconds per beat
    ''')],
    [P('Amplitude of two equal unit sines in phase', 2, 'Constructive.'),
     P('Amplitude of two equal unit sines 180° apart', 0, 'Destructive.'),
     P('Beat frequency of 440 and 443 Hz', 3, '|f₁ − f₂|.', unit='Hz'),
     P('Smallest path difference (m, four decimals) for cancellation at 343 Hz', 0.5, 'λ/2 = 1/2.', tol=0.0001, unit='m')],
    [('Path difference of one wavelength gives...', ['constructive interference', 'cancellation'], 0, ''),
     ('Beats occur at...', ['|f₁ − f₂|', 'f₁ + f₂'], 0, '')],
    ('Two-speaker map', [
        ('Two speakers 1 m apart emitting 686 Hz (λ = 0.5 m)', 'import math\nlam = 0.5\nspk = [(0.0, -0.5), (0.0, 0.5)]'),
        ('Relative amplitude at points along a line 4 m away', 'for y in (0.0, 0.25, 0.5, 0.75, 1.0):\n    d = [math.dist((4.0, y), s) for s in spk]\n    phase = 2 * math.pi * (d[0] - d[1]) / lam\n    print(y, round(abs(2 * math.cos(phase / 2)), 3))')]),
    ('Interference check', '''
        Two speakers emit 343 Hz in phase. A listener is 3.5 m from one and 4.0 m from the other. Print the path difference in wavelengths.
    ''', 'print((4.0 - 3.5) / (343 / 343))', 'λ = 1 m.'),
    ('Superposition?', 'Overlapping waves add; in phase they reinforce, half a wavelength apart they cancel.'))

L('Standing waves', 18, ['p230.standing'], [
    ('Waves trapped between ends', '''
        A wave reflecting back and forth makes a **standing wave**: fixed nodes (no motion) and antinodes (maximum motion).

        - String fixed at both ends, or an open-open pipe: fₙ = nv/(2L)
        - Pipe closed at one end: only odd harmonics, fₙ = nv/(4L), n = 1, 3, 5…

        These **harmonics** give each instrument its timbre.
    ''', 'Harmonics of a guitar string', '''
        v, L = 330.0, 0.65
        print([round(n * v / (2 * L), 1) for n in range(1, 6)])
    '''),
    ('Resonance in structures', '''
        Every structure has natural frequencies (its standing-wave modes). Shaking at one makes large motion: wine glasses shatter, bridges sway, engines vibrate at certain rpm.

        Engineers shift natural frequencies away from expected forcing, or add damping.
    ''', 'Organ pipe frequencies', '''
        v = 343.0
        for L in (0.5, 1.0, 2.0):
            print(L, round(v / (2 * L), 1), round(v / (4 * L), 1))  ## open pipe vs closed pipe fundamental
    ''')],
    [P('Fundamental (Hz, one decimal) of a 0.65 m string with v = 330 m/s', '330/1.3', 'v/2L.', tol=0.05, unit='Hz'),
     P('Third harmonic of a 100 Hz fundamental', 300, 'n·f₁.', unit='Hz'),
     P('Fundamental (Hz, two decimals) of a 1 m closed pipe (v = 343)', '343/4', 'v/4L.', tol=0.005, unit='Hz')],
    [('A pipe closed at one end has...', ['only odd harmonics', 'all harmonics'], 0, ''),
     ('Nodes are points of...', ['no motion', 'maximum motion'], 0, '')],
    ('Fret positions', [
        ('Each fret raises pitch by a factor 2^(1/12): string length shrinks by that factor', 'L = 0.65\npos = lambda n: L - L / 2 ** (n / 12)'),
        ('Distance from the nut to frets 1, 5, 12', 'print([round(pos(n) * 1000, 1) for n in (1, 5, 12)])')]),
    ('Flute length', '''
        Print the length (m) of an open pipe whose fundamental is 262 Hz (v = 343), rounded to 4 decimals.
    ''', 'print(round(343 / (2 * 262), 4))', 'L = v/(2f).'),
    ('Standing-wave frequencies on a fixed string?', 'fₙ = nv/(2L), whole-number multiples of the fundamental.'))

M('p230-m02', {'p230.intensity': 'sound intensity and decibels', 'p230.doppler': 'the Doppler effect', 'p230.harmonics': 'harmonics and timbre'})

L('Intensity and decibels', 18, ['p230.intensity'], [
    ('A log scale for loudness', '''
        Intensity I (W/m²) spans a huge range: hearing threshold 10⁻¹² W/m², pain ~1 W/m².

        **Sound level β = 10 log₁₀(I/I₀) dB**, I₀ = 10⁻¹² W/m².

        +3 dB doubles the power; +10 dB is 10× the power (and sounds roughly twice as loud). From a point source, I = P/(4πr²): doubling distance loses 6 dB.
    ''', 'Levels of everyday sounds', '''
        import math
        for name, I in [("whisper", 1e-10), ("conversation", 1e-6), ("traffic", 1e-4), ("rock concert", 1e-1)]:
            print(name, round(10 * math.log10(I / 1e-12)))
    '''),
    ('Adding sources', '''
        Uncorrelated sources add **intensities**, not decibels: two 80 dB machines make 83 dB, not 160 dB.

        Hearing damage depends on level and duration: 85 dB for 8 h ≈ 88 dB for 4 h ≈ 91 dB for 2 h.
    ''', 'Adding decibels properly', '''
        import math
        levels = [80, 80, 75]
        total = 10 * math.log10(sum(10 ** (L / 10) for L in levels))
        print(round(total, 2))
    ''')],
    [P('Level (dB) of 1e-6 W/m²', 60, '10 log(10⁶).', unit='dB'),
     P('Two equal 80 dB sources combined (two decimals)', '80+10*math.log10(2)', '+3.01 dB.', tol=0.005, unit='dB'),
     P('Change (dB, two decimals) when distance doubles', '-20*math.log10(2)', 'Inverse square.', tol=0.005, unit='dB'),
     P('Power ratio for +20 dB', 100, '10².')],
    [('Two 80 dB sources make about...', ['83 dB', '160 dB'], 0, ''),
     ('Doubling distance from a point source loses...', ['6 dB', '3 dB'], 0, '')],
    ('Noise map', [
        ('Level at distance r from a source of power P', 'import math\nlevel = lambda P, r: 10 * math.log10(P / (4 * math.pi * r * r) / 1e-12)'),
        ('A 0.01 W source at several distances', 'for r in (1, 2, 4, 8, 16):\n    print(r, round(level(0.01, r), 1))')]),
    ('Safe exposure', '''
        Allowed time halves for every 3 dB above 85 dB (8 h at 85 dB). Print the allowed hours at 97 dB.
    ''', 'print(8 / 2 ** ((97 - 85) / 3))', '12 dB = four halvings.'),
    ('Decibels?', 'β = 10 log₁₀(I/I₀); +10 dB is 10× intensity, +3 dB doubles it.'))

L('The Doppler effect', 18, ['p230.doppler'], [
    ('Moving sources and listeners', '''
        Motion changes the observed frequency:

        f′ = f (v + v_observer)/(v − v_source)

        (signs: positive when moving **toward** each other). An ambulance sounds higher approaching, lower receding.

        Radar speed guns, medical ultrasound of blood flow, and measuring how fast galaxies recede all use the Doppler shift.
    ''', 'Passing siren', '''
        v, f = 343.0, 700.0
        for vs in (20.0, 0.0, -20.0):  ## approaching, stationary, receding
            print(vs, round(f * v / (v - vs), 1))
    '''),
    ('Radar and reflection', '''
        A wave reflected off a moving target is shifted twice (target receives a shifted wave, then re-emits it as a moving source). For speeds much less than the wave speed: Δf ≈ 2fv/c.

        A 24 GHz police radar and a car at 30 m/s: Δf ≈ 4.8 kHz.
    ''', 'Radar gun', '''
        f, c = 24e9, 3e8
        for v in (10, 30, 50):
            print(v, round(2 * f * v / c))  ## Hz
    ''')],
    [P('Heard frequency (Hz, one decimal): 700 Hz source approaching at 20 m/s', '700*343/323', 'f·v/(v − v_s).', tol=0.05, unit='Hz'),
     P('Radar shift (Hz) at 24 GHz for 30 m/s', 4800, '2fv/c.', unit='Hz'),
     P('Speed (m/s) giving a 1600 Hz shift on 24 GHz radar', 10, 'Δf·c/(2f).', unit='m/s')],
    [('An approaching source sounds...', ['higher', 'lower'], 0, ''),
     ('Reflection off a moving target doubles the shift because...', ['the wave is shifted on receipt and re-emission', 'radar is twice as fast'], 0, '')],
    ('Pitch during a pass-by', [
        ('A car at 25 m/s passes 10 m from a listener', 'import math\nv, f0, vs, d = 343.0, 500.0, 25.0, 10.0\ndef heard(x):\n    r = math.hypot(x, d)\n    radial = vs * (-x) / r  # component toward the listener\n    return f0 * v / (v - radial)'),
        ('Pitch at several positions (negative x = approaching)', 'for x in (-100, -20, 0, 20, 100):\n    print(x, round(heard(x), 1))')]),
    ('Moving listener', '''
        A cyclist rides at 10 m/s toward a stationary 400 Hz source. Print the heard frequency (v = 343), rounded to 2 decimals.
    ''', 'print(round(400 * (343 + 10) / 343, 2))', 'Observer term in the numerator.'),
    ('Doppler formula?', "f′ = f(v + v_o)/(v − v_s), signs positive when approaching."))

L('Harmonics and timbre', 15, ['p230.harmonics'], [
    ('Why instruments sound different', '''
        The same note on a flute and a violin has the same fundamental but a different mix of harmonics (overtones). That mix is the **timbre**.

        Any periodic signal is a sum of sines at multiples of its fundamental (Fourier series, MATH330). A square wave contains only odd harmonics with amplitudes 1/n.
    ''', 'Building a square wave from sines', '''
        import math
        def square_approx(t, N):
            return 4 / math.pi * sum(math.sin((2 * k + 1) * t) / (2 * k + 1) for k in range(N))
        for N in (1, 5, 50):
            print(N, round(square_approx(math.pi / 2, N), 4))  ## approaching 1
    '''),
    ('Musical intervals', '''
        Pleasant intervals have simple frequency ratios: octave 2:1, fifth 3:2, fourth 4:3. Their harmonics coincide.

        Equal temperament spaces 12 semitones evenly: ratio 2^(1/12) ≈ 1.0595, a slight compromise on the pure ratios.
    ''', 'Equal temperament vs pure fifth', '''
        print(round(2 ** (7 / 12), 5), 1.5, round(1200 * __import__("math").log2(1.5 / 2 ** (7 / 12)), 3))  ## cents of error
    ''')],
    [P('Frequency an octave above 220 Hz', 440, '× 2.', unit='Hz'),
     P('Pure fifth above 440 Hz', 660, '× 3/2.', unit='Hz'),
     P('Amplitude of the 5th harmonic of a unit square wave (relative to the first)', 0.2, '1/n.'),
     P('Semitone ratio (five decimals)', '2**(1/12)', '2^(1/12).', tol=0.00001)],
    [('Timbre depends on...', ['the mix of harmonics', 'only loudness'], 0, ''),
     ('A square wave contains...', ['odd harmonics', 'even harmonics only'], 0, '')],
    ('Note frequencies', [
        ('Equal-tempered frequency of a note n semitones from A4', 'freq = lambda n: 440 * 2 ** (n / 12)\nnames = ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#"]'),
        ('One octave from A4', 'print([(names[n], round(freq(n), 2)) for n in range(12)])')]),
    ('Middle C', '''
        Middle C is 9 semitones below A4 (440 Hz). Print its frequency rounded to 2 decimals.
    ''', 'print(round(440 * 2 ** (-9 / 12), 2))', '440·2^(−9/12).'),
    ('Why do instruments sound different on the same note?', 'Different relative strengths of the harmonics (timbre).'))

M('p230-m03', {'p230.reflection': 'reflection and mirrors', 'p230.refraction': "refraction and Snell's law", 'p230.tir': 'total internal reflection and fibre optics'})

L('Reflection', 15, ['p230.reflection'], [
    ('Angle in equals angle out', '''
        Light reflects with **angle of incidence = angle of reflection**, measured from the normal (perpendicular).

        Flat mirror: image as far behind as the object is in front. Curved mirrors focus: a concave mirror with radius R has focal length f = R/2; parallel rays meet at the focus. Satellite dishes, telescopes and car headlights use parabolic reflectors.
    ''', 'Reflecting a ray off a surface', '''
        def reflect(d, n):  ## d direction, n unit normal
            k = 2 * (d[0] * n[0] + d[1] * n[1])
            return (d[0] - k * n[0], d[1] - k * n[1])
        print(reflect((1, -1), (0, 1)))  ## bounces off a floor
    '''),
    ('Retroreflectors', '''
        Three mutually perpendicular mirrors (a corner cube) send light straight back to its source from any angle. Road signs, bike reflectors, and the reflectors left on the Moon for laser ranging.
    ''', 'Corner reflector in 2D', '''
        def reflect(d, n):
            k = 2 * (d[0] * n[0] + d[1] * n[1])
            return (d[0] - k * n[0], d[1] - k * n[1])
        d = (0.6, -0.8)
        d = reflect(d, (0, 1))
        d = reflect(d, (-1, 0))
        print(d)  ## reversed
    ''')],
    [P('Reflection angle for 35° incidence', 35, 'Equal angles.', unit='°'),
     P('Focal length (cm) of a concave mirror with R = 40 cm', 20, 'R/2.', unit='cm'),
     P('Distance (m) between you and your image, standing 1.5 m from a mirror', 3, 'Image 1.5 m behind.', unit='m')],
    [('Angles of reflection are measured from...', ['the normal', 'the surface'], 0, ''),
     ('A corner reflector sends light...', ['back toward its source', 'sideways'], 0, '')],
    ('Periscope', [
        ('Two 45° mirrors', 'import math\ndef reflect(d, n):\n    k = 2 * (d[0] * n[0] + d[1] * n[1])\n    return (d[0] - k * n[0], d[1] - k * n[1])\ns = 1 / math.sqrt(2)'),
        ('A horizontal ray goes up then horizontal again', 'd = (1.0, 0.0)\nd = reflect(d, (-s, s))\nprint([round(c, 6) for c in d])\nd = reflect(d, (s, -s))\nprint([round(c, 6) for c in d])')]),
    ('Mirror image', '''
        Reflect the direction (3, 4) off a vertical wall (normal (1, 0)). Print the new direction.
    ''', 'd, n = (3, 4), (1, 0)\nk = 2 * (d[0] * n[0] + d[1] * n[1])\nprint((d[0] - k * n[0], d[1] - k * n[1]))', 'Flip the x-component.'),
    ('Law of reflection?', 'The angle of reflection equals the angle of incidence, measured from the normal.'))

L("Refraction and Snell's law", 18, ['p230.refraction'], [
    ('Light bends at boundaries', '''
        Light slows in materials: v = c/n (refractive index n: air 1.00, water 1.33, glass ~1.5, diamond 2.42).

        **Snell's law**: n₁ sin θ₁ = n₂ sin θ₂. Entering a denser medium, the ray bends **toward** the normal.

        That's why a straw looks bent in water and pools look shallower than they are (apparent depth ≈ real depth / n).
    ''', 'Refraction angles into water and glass', '''
        import math
        for n2 in (1.33, 1.5, 2.42):
            th2 = math.degrees(math.asin(math.sin(math.radians(45)) / n2))
            print(n2, round(th2, 2))
    '''),
    ('Dispersion', '''
        n depends slightly on wavelength (blue bends more than red), so prisms split white light into colours and rainbows form. In lenses it causes colour fringes (chromatic aberration), fixed by combining two glasses.
    ''', 'Speed of light in materials', '''
        c = 3e8
        for name, n in [("water", 1.33), ("glass", 1.5), ("diamond", 2.42)]:
            print(name, f"{c / n:.3e}")
    ''')],
    [P('Refraction angle (°, two decimals): 45° from air into water', 'math.degrees(math.asin(math.sin(math.radians(45))/1.33))', 'Snell.', tol=0.005, unit='°'),
     P('Speed of light in glass n = 1.5 (×10⁸ m/s)', 2, 'c/n.'),
     P('Apparent depth (m, three decimals) of a 2 m pool (n = 1.33)', '2/1.33', 'Real/n.', tol=0.0005, unit='m')],
    [('Entering a denser medium, light bends...', ['toward the normal', 'away from the normal'], 0, ''),
     ('Dispersion is caused by...', ['n depending on wavelength', 'reflection'], 0, '')],
    ('Ray tracer for layers', [
        ('Pass a ray through air → glass → water → air', 'import math\nlayers = [1.0, 1.5, 1.33, 1.0]\ntheta = math.radians(30)'),
        ('Angle in each layer', 'for n1, n2 in zip(layers, layers[1:]):\n    theta = math.asin(n1 * math.sin(theta) / n2)\n    print(n2, round(math.degrees(theta), 3))')]),
    ('Index from measurement', '''
        A ray at 50° in air refracts to 30.7° in a plastic. Print the refractive index, rounded to 3 decimals.
    ''', 'import math\nprint(round(math.sin(math.radians(50)) / math.sin(math.radians(30.7)), 3))', 'n = sin θ₁/sin θ₂.'),
    ("Snell's law?", 'n₁ sin θ₁ = n₂ sin θ₂.'))

L('Total internal reflection', 15, ['p230.tir'], [
    ('Trapping light', '''
        Going from dense to less dense (n₁ > n₂), beyond the **critical angle** θ_c = arcsin(n₂/n₁) no light escapes: it all reflects.

        Glass to air: θ_c ≈ 41.8°. Diamond: 24.4°, which is why it sparkles.

        **Optical fibres** keep light inside a glass core by total internal reflection, carrying internet traffic across oceans with tiny loss.
    ''', 'Critical angles', '''
        import math
        for name, n1 in [("water", 1.33), ("glass", 1.5), ("diamond", 2.42)]:
            print(name, round(math.degrees(math.asin(1 / n1)), 2))
    '''),
    ('Fibre acceptance', '''
        A fibre with core n₁ and cladding n₂ accepts light within a cone set by its numerical aperture NA = √(n₁² − n₂²). Fibre loss ~0.2 dB/km: after 100 km, 20 dB, so 1% of the light remains and amplifiers are spaced along the line.
    ''', 'Fibre loss budget', '''
        loss_db_per_km = 0.2
        for km in (10, 50, 100):
            print(km, km * loss_db_per_km, round(10 ** (-km * loss_db_per_km / 10) * 100, 2))  ## dB and % remaining
    ''')],
    [P('Critical angle (°, two decimals) glass n = 1.5 to air', 'math.degrees(math.asin(1/1.5))', 'arcsin(1/n).', tol=0.005, unit='°'),
     P('NA (four decimals) for n₁ = 1.48, n₂ = 1.46', 'math.sqrt(1.48**2-1.46**2)', '√(n₁² − n₂²).', tol=0.0001),
     P('% of light left after 20 dB loss', 1, '10⁻².', unit='%')],
    [('TIR requires going from...', ['higher n to lower n', 'lower n to higher n'], 0, ''),
     ('Diamond sparkles because...', ['its critical angle is small', 'it is a mirror'], 0, '')],
    ('Fibre link design', [
        ('Loss budget for a fibre link', 'tx_dbm, rx_min_dbm = 3.0, -28.0\nloss_km, connector_db, margin_db = 0.2, 1.5, 3.0'),
        ('Maximum length', 'print(round((tx_dbm - rx_min_dbm - connector_db - margin_db) / loss_km, 1))')]),
    ('Underwater light', '''
        Print the critical angle (degrees) for light leaving water (n = 1.33) into air, rounded to 2 decimals.
    ''', 'import math\nprint(round(math.degrees(math.asin(1 / 1.33)), 2))', 'arcsin(1/1.33).'),
    ('Total internal reflection?', 'From a denser to a less dense medium beyond θ_c = arcsin(n₂/n₁), all light reflects.'))

M('p230-m04', {'p230.lenses': 'thin lenses and image formation', 'p230.optical-systems': 'optical systems', 'p230.diffraction': 'diffraction and resolution'})

L('Thin lenses', 20, ['p230.lenses'], [
    ('Image formation', '''
        **Thin lens equation**: 1/f = 1/d_o + 1/d_i. Magnification m = −d_i/d_o.

        Converging lens (f > 0): an object beyond f gives a real, inverted image; inside f gives a virtual, upright, magnified image (a magnifying glass).

        Lens power in dioptres = 1/f (metres). Glasses for −2 D are diverging lenses with f = −0.5 m.
    ''', 'Where does the image form?', '''
        f = 0.1
        for do in (0.5, 0.2, 0.15, 0.05):
            di = 1 / (1 / f - 1 / do)
            print(do, round(di, 4), round(-di / do, 3))  ## negative di = virtual image
    '''),
    ('Cameras and focusing', '''
        A camera focuses by moving the lens: for a distant object d_i ≈ f; closer objects need d_i a little larger.

        Field of view depends on focal length and sensor size: longer f, narrower view (telephoto).
    ''', 'Camera field of view', '''
        import math
        sensor_w = 36.0  ## mm
        for f in (24, 50, 200):
            print(f, round(math.degrees(2 * math.atan(sensor_w / (2 * f))), 1))
    ''')],
    [P('Image distance (m): f = 0.1, object at 0.5 m', 0.125, '1/(1/f − 1/d_o).', unit='m'),
     P('Magnification for d_o = 0.5, d_i = 0.125', -0.25, '−d_i/d_o.'),
     P('Power (dioptres) of a lens with f = 0.25 m', 4, '1/f.'),
     P('Image distance (m) for an object at 2f with f = 0.1', 0.2, 'Image also at 2f.', unit='m')],
    [('An object inside the focal length of a converging lens gives...', ['a virtual upright image', 'a real inverted image'], 0, ''),
     ('Longer focal length means a field of view that is...', ['narrower', 'wider'], 0, '')],
    ('Lens table', [
        ('Image distance and magnification function', 'def image(f, do):\n    di = 1 / (1 / f - 1 / do)\n    return di, -di / do'),
        ('Projector: f = 0.05 m, slide 0.052 m from the lens', 'di, m = image(0.05, 0.052)\nprint(round(di, 3), round(m, 1))')]),
    ('Magnifier', '''
        A magnifier with f = 5 cm holds an object 4 cm away. Print the image distance (cm) and magnification, rounded to 2 decimals.
    ''', 'di = 1 / (1 / 5 - 1 / 4)\nprint(round(di, 2), round(-di / 4, 2))', 'Negative d_i: virtual image.'),
    ('Thin lens equation?', '1/f = 1/d_o + 1/d_i, magnification −d_i/d_o.'))

L('Optical systems', 18, ['p230.optical-systems'], [
    ('Combining lenses', '''
        Lenses in contact: powers add (1/f = 1/f₁ + 1/f₂). Separated lenses: the image of the first is the object of the second.

        **Telescope**: objective f_o, eyepiece f_e, angular magnification M = f_o/f_e. **Microscope**: magnification ≈ (L/f_o)(25 cm/f_e).

        Real systems also manage aberrations, brightness (f-number = f/D) and field of view.
    ''', 'Telescope magnification', '''
        for fo, fe in [(900, 25), (900, 10), (1200, 6)]:
            print(fo, fe, fo / fe)
    '''),
    ('f-number and light', '''
        Image brightness ∝ 1/N², with N = f/D. Each full stop (×√2 in N) halves the light. f/2 lets in 4× the light of f/4, but with a thinner depth of focus.
    ''', 'Stops', '''
        import math
        stops = [1.4, 2, 2.8, 4, 5.6, 8]
        print([round((stops[0] / N) ** 2, 3) for N in stops])  ## relative light
    ''')],
    [P('Telescope magnification: f_o = 900 mm, f_e = 25 mm', 36, 'f_o/f_e.'),
     P('Combined focal length (m) of 0.2 m and 0.3 m lenses in contact', 0.12, '1/(5 + 3.333…).', tol=0.0005, unit='m'),
     P('f-number of a 50 mm lens with 25 mm aperture', 2, 'f/D.'),
     P('Light ratio of f/2 vs f/4', 4, '(4/2)².')],
    [('Lens powers in contact...', ['add', 'multiply'], 0, ''),
     ('A larger f-number lets in...', ['less light', 'more light'], 0, '')],
    ('Two-lens system', [
        ('Image through two separated lenses', 'def image(f, do):\n    return 1 / (1 / f - 1 / do)\nf1, f2, gap = 0.1, 0.05, 0.3'),
        ('Object 0.4 m before lens 1: final image position after lens 2', 'di1 = image(f1, 0.4)\ndo2 = gap - di1\ndi2 = image(f2, do2)\nprint(round(di1, 4), round(do2, 4), round(di2, 4))')]),
    ('Binoculars', '''
        A 10×50 binocular has 10× magnification and 50 mm objectives. Print the exit pupil diameter (mm) = objective / magnification.
    ''', 'print(50 / 10)', 'Aperture divided by magnification.'),
    ('Telescope magnification?', 'M = f_objective/f_eyepiece.'))

L('Diffraction and resolution', 18, ['p230.diffraction'], [
    ('Waves spread around obstacles', '''
        Waves bend around edges and spread through openings: **diffraction**. It is strong when the opening is comparable to the wavelength. Sound (λ ~ 1 m) goes around doors; light (λ ~ 500 nm) mostly doesn't.

        Double slit: bright fringes at d sin θ = mλ. Diffraction gratings with many slits separate wavelengths precisely: spectrometers.
    ''', 'Grating angles', '''
        import math
        d = 1e-3 / 600  ## 600 lines per mm
        for name, lam in [("violet", 400e-9), ("green", 532e-9), ("red", 650e-9)]:
            print(name, round(math.degrees(math.asin(lam / d)), 2))  ## first order
    '''),
    ('The resolution limit', '''
        A circular aperture of diameter D cannot resolve angles smaller than **θ ≈ 1.22λ/D** (Rayleigh criterion). Bigger telescopes and shorter wavelengths see finer detail.

        Same limit for cameras, eyes, radar and antennas: why radio telescopes are huge and why chip lithography uses ultraviolet light.
    ''', 'What can a telescope resolve?', '''
        lam = 550e-9
        for D in (0.007, 0.2, 2.4, 10.0):  ## eye pupil, amateur scope, Hubble, large telescope
            th = 1.22 * lam / D
            print(D, f"{th:.2e} rad", round(th * 206265, 3))  ## arcseconds
    ''')],
    [P('First-order angle (°, two decimals) for 532 nm on 600 lines/mm', 'math.degrees(math.asin(532e-9*600e3))', 'sin θ = λ/d.', tol=0.005, unit='°'),
     P('Rayleigh limit (µrad, two decimals) for λ = 550 nm, D = 2.4 m', '1.22*550e-9/2.4*1e6', '1.22λ/D.', tol=0.005, unit='µrad'),
     P('Fringe order m at sin θ = 0.6 with d = 2.5λ', 1.5, 'd sin θ/λ (half-order: dark region).')],
    [('Diffraction is strongest when the opening is...', ['comparable to the wavelength', 'much larger than it'], 0, ''),
     ('Finer resolution needs...', ['a larger aperture or shorter wavelength', 'a longer wavelength'], 0, '')],
    ('Spectrometer', [
        ('Wavelength from a measured first-order angle', 'import math\nd = 1e-3 / 1200\nlam = lambda deg: d * math.sin(math.radians(deg))'),
        ('Identify lines at 36.9°, 45.1°, 51.3°', 'for a in (36.9, 45.1, 51.3):\n    print(a, round(lam(a) * 1e9, 1))')]),
    ('Car headlights', '''
        Two headlights 1.5 m apart, viewed with a 5 mm pupil at 550 nm. Print the maximum distance (km) at which they are resolved: L = 1.5/(1.22λ/D), rounded to 2 decimals.
    ''', 'print(round(1.5 / (1.22 * 550e-9 / 0.005) / 1000, 2))', 'Separation / angular limit.'),
    ('Rayleigh criterion?', 'Smallest resolvable angle ≈ 1.22λ/D.'))

M('p230-m05', {'p230.attenuation': 'signal propagation and attenuation', 'p230.sampling': 'sampling and aliasing', 'p230.spectra': 'spectra and frequency analysis'})

L('Signal propagation', 18, ['p230.attenuation'], [
    ('How signals weaken', '''
        - **Spreading**: a point source spreads its power over 4πr², so intensity falls as 1/r² (−6 dB per doubling of distance)
        - **Absorption**: the medium turns energy into heat; loss in dB grows **linearly** with distance (fibre 0.2 dB/km, coax cable more, high frequencies in air more)

        Free-space path loss for radio: FSPL(dB) = 20 log₁₀(4πd/λ).
    ''', 'WiFi path loss', '''
        import math
        lam = 3e8 / 2.4e9
        for d in (1, 10, 50, 100):
            print(d, round(20 * math.log10(4 * math.pi * d / lam), 1))
    '''),
    ('Link budgets', '''
        Received power (dBm) = transmit power + antenna gains − path loss − other losses. Compare with the receiver's sensitivity; the difference is the **margin**.

        dBm: decibels relative to 1 mW. 0 dBm = 1 mW, 20 dBm = 100 mW, −90 dBm = 1 pW.
    ''', 'A simple link budget', '''
        import math
        tx, g_tx, g_rx, sens = 20.0, 2.0, 2.0, -85.0
        lam = 3e8 / 2.4e9
        for d in (50, 200, 800):
            fspl = 20 * math.log10(4 * math.pi * d / lam)
            rx = tx + g_tx + g_rx - fspl - 5  ## 5 dB walls
            print(d, round(rx, 1), round(rx - sens, 1))
    ''')],
    [P('Spreading loss change (dB, two decimals) from 10 m to 40 m', '20*math.log10(4)', '6.02 dB per doubling × 2.', tol=0.005, unit='dB'),
     P('Absorption over 30 km of fibre at 0.2 dB/km', 6, 'Linear in dB.', unit='dB'),
     P('20 dBm in milliwatts', 100, '10^(20/10).', unit='mW'),
     P('FSPL (dB, one decimal) at 2.4 GHz over 100 m', '20*math.log10(4*math.pi*100/(3e8/2.4e9))', '20 log(4πd/λ).', tol=0.05, unit='dB')],
    [('Absorption loss in dB grows with distance...', ['linearly', 'logarithmically'], 0, ''),
     ('Link margin is...', ['received power minus sensitivity', 'transmit power'], 0, '')],
    ('Range finder', [
        ('Free-space received power vs distance', 'import math\ndef rx(d, f=2.4e9, tx=20, gains=4, extra=5):\n    lam = 3e8 / f\n    return tx + gains - 20 * math.log10(4 * math.pi * d / lam) - extra'),
        ('Maximum range with −85 dBm sensitivity and 10 dB margin, at 2.4 and 5 GHz', 'for f in (2.4e9, 5e9):\n    d = 1.0\n    while rx(d, f) > -75:\n        d *= 1.01\n    print(f, round(d))')]),
    ('dBm to watts', '''
        Print −30 dBm in microwatts.
    ''', 'print(10 ** (-30 / 10) * 1000)', 'mW = 10^(dBm/10), then × 1000.'),
    ('Two ways signals weaken?', 'Spreading (1/r², −6 dB per doubling) and absorption (dB loss linear in distance).'))

L('Sampling and aliasing', 20, ['p230.sampling'], [
    ('Turning waves into numbers', '''
        A digital system samples a signal at rate f_s. The **Nyquist-Shannon** theorem: you can reconstruct frequencies below f_s/2 (the Nyquist frequency).

        Anything above f_s/2 **aliases**: it appears as a false lower frequency |f − k f_s|. Wagon wheels spinning backwards on film are aliasing.

        CD audio samples at 44.1 kHz to capture up to 22.05 kHz, just above human hearing. An analogue **anti-aliasing filter** removes higher frequencies before sampling.
    ''', 'An alias in action', '''
        import math
        fs = 1000.0
        f_true = 900.0
        alias = abs(f_true - round(f_true / fs) * fs)
        samples_true = [round(math.cos(2 * math.pi * f_true * n / fs), 6) for n in range(6)]
        samples_alias = [round(math.cos(2 * math.pi * alias * n / fs), 6) for n in range(6)]
        print(alias, samples_true == samples_alias)
    '''),
    ('Choosing a sample rate', '''
        Sample at least 2× the highest frequency of interest, in practice 2.5–10× so the anti-aliasing filter can roll off. Vibration monitoring of a 3000 rpm machine (50 Hz plus harmonics) might sample at 2–5 kHz.
    ''', 'Aliased frequency calculator', '''
        def alias(f, fs):
            f = f % fs
            return min(f, fs - f)
        for f in (400, 600, 1100, 1900):
            print(f, alias(f, 1000))
    ''')],
    [P('Nyquist frequency (kHz) for 44.1 kHz sampling', 22.05, 'f_s/2.', unit='kHz'),
     P('Apparent frequency (Hz) of 900 Hz sampled at 1000 Hz', 100, '|900 − 1000|.', unit='Hz'),
     P('Apparent frequency (Hz) of 1100 Hz sampled at 1000 Hz', 100, '1100 − 1000.', unit='Hz'),
     P('Minimum sample rate (Hz) to capture 3 kHz', 6000, '2 × 3 kHz.', unit='Hz')],
    [('Frequencies above f_s/2...', ['alias to lower frequencies', 'are captured fine'], 0, ''),
     ('An anti-aliasing filter goes...', ['before the sampler', 'after the sampler'], 0, '')],
    ('Aliasing demo', [
        ('Sample a 1300 Hz tone at 1000 Hz', 'import math\nfs, f = 1000.0, 1300.0\nx = [math.sin(2 * math.pi * f * n / fs) for n in range(1000)]'),
        ('Estimate the apparent frequency by counting zero crossings', 'crossings = sum(1 for a, b in zip(x, x[1:]) if a < 0 <= b)\nprint(crossings)  # per second, since 1000 samples = 1 s')]),
    ('Rotor aliasing', '''
        A camera at 30 frames/s films a rotor turning 29 revolutions per second. Print the apparent rotation rate (rev/s) using f − round(f/fs)·fs.
    ''', 'f, fs = 29, 30\nprint(f - round(f / fs) * fs)', 'Negative means it seems to turn backwards.'),
    ('Nyquist theorem?', 'Sampling at f_s captures frequencies below f_s/2; higher ones alias.'))

L('Spectra and frequency analysis', 22, ['p230.spectra'], [
    ('Which frequencies are in a signal?', '''
        The **discrete Fourier transform** (DFT) turns N samples into N frequency bins spaced f_s/N apart:

        X_k = Σ x_n e^{−2πikn/N}

        Peaks in |X_k| reveal the frequencies present: a machine's vibration tones, a voice's formants, interference on a sensor line. The FFT computes it fast (N log N).
    ''', 'Finding two tones', '''
        import cmath, math
        fs, N = 1000, 200
        x = [math.sin(2 * math.pi * 50 * n / fs) + 0.5 * math.sin(2 * math.pi * 120 * n / fs) for n in range(N)]
        mags = [abs(sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N))) * 2 / N for k in range(N // 2)]
        peaks = sorted(range(len(mags)), key=lambda k: -mags[k])[:2]
        print(sorted((k * fs / N, round(mags[k], 3)) for k in peaks))
    '''),
    ('Resolution and leakage', '''
        Bin spacing f_s/N: longer recordings give finer frequency resolution. A tone between bins "leaks" into neighbours; multiplying by a window (Hann) reduces leakage at the cost of slightly wider peaks.

        Signal-to-noise: averaging several spectra makes real peaks stand out from random noise.
    ''', 'Bin spacing', '''
        fs = 48_000
        for N in (256, 4096, 65536):
            print(N, round(fs / N, 3), round(N / fs, 4))  ## Hz per bin, seconds recorded
    ''')],
    [P('Bin spacing (Hz) for f_s = 1000, N = 200', 5, 'f_s/N.', unit='Hz'),
     P('Recording length (s) for 0.5 Hz resolution', 2, '1/Δf.', unit='s'),
     P('Bin index of 120 Hz with f_s = 1000, N = 200', 24, 'f·N/f_s.')],
    [('Finer frequency resolution needs...', ['a longer recording', 'a higher sample rate'], 0, ''),
     ('A window function reduces...', ['spectral leakage', 'the sample rate'], 0, '')],
    ('Vibration analyser', [
        ('A noisy machine signal with a 47 Hz tone', 'import cmath, math, random\nrandom.seed(9)\nfs, N = 500, 500\nx = [0.3 * math.sin(2 * math.pi * 47 * n / fs) + random.gauss(0, 0.5) for n in range(N)]'),
        ('Find the strongest frequency', 'mags = [abs(sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N))) for k in range(1, N // 2)]\nk = max(range(len(mags)), key=lambda i: mags[i]) + 1\nprint(k * fs / N)')]),
    ('Mains hum', '''
        A 1-second recording at 2000 Hz has N = 2000 samples. Print the bin index where 60 Hz hum appears.
    ''', 'print(60 * 2000 // 2000)', 'k = f·N/f_s.'),
    ('What does the DFT do?', 'Decomposes N samples into frequency components spaced f_s/N apart.'))
