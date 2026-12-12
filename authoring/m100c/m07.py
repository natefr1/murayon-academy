# MATH100 Module 7: exponents, roots and scientific notation.
MOD[0] = 'm100-m07'

CONCEPTS.update({
    'm100.exponents': 'exponents and their laws',
    'm100.roots': 'square roots and estimation',
    'm100.sci': 'scientific notation',
})

lesson(1, 'Exponents', 18, ['m100.exponents'], [
    teach('Repeated multiplication', '''
        2⁵ = 2 × 2 × 2 × 2 × 2 = 32. The laws follow from counting the factors:

        - aᵐ × aⁿ = aᵐ⁺ⁿ (2³ × 2⁴ = 2⁷)
        - aᵐ ÷ aⁿ = aᵐ⁻ⁿ
        - (aᵐ)ⁿ = aᵐⁿ
        - a⁰ = 1 (from a³ ÷ a³)
        - a⁻ⁿ = 1/aⁿ (2⁻³ = 1/8)

        Powers of two run computing: 2¹⁰ = 1,024 ≈ 1 thousand, so 2²⁰ ≈ 1 million and 2³⁰ ≈ 1 billion.
    '''),
    pread('The laws in action', [
        line('print(2 ** 3 * 2 ** 4, 2 ** 7)', 'Exponents add.'),
        line('print(5 ** 0, 2 ** -3, (3 ** 2) ** 3, 3 ** 6)', ''),
        line('print(2 ** 10, 2 ** 20, 2 ** 32)', 'Memory sizes: 1 KiB, 1 MiB, 4 GiB addresses.', ('Roughly how big is 2³²?', ['4 billion', '4 million'], 0, '2³⁰ ≈ 10⁹, × 4.')),
    ]),
    teach('Exponents and growth', '''
        Exponential growth eventually dwarfs everything linear. A process that doubles every step reaches a million in 20 steps. An algorithm taking 2ⁿ steps becomes impossible around n = 60, while n² steps is still easy.

        This is why algorithm complexity matters as much as raw speed.
    '''),
    pread('Linear, squared, exponential', [
        line('for n in (10, 20, 40):', ''),
        line('    print(n, n * 10, n ** 2, 2 ** n)', ''),
    ]),
    drill('Exponents', [
        P('3⁴', '3**4', '9 × 9 = 81.'),
        P('2¹⁰ × 2⁶ ÷ 2¹⁴', '2**(10+6-14)', 'Exponents: 10 + 6 − 14 = 2, so 2² = 4.'),
        P('10⁻³ as a decimal', '10**-3', '1/1000 = 0.001.'),
        P('(2³)⁴ = 2^?', 12, 'Multiply exponents: 3 × 4.'),
        P('Approximately how many bytes in 2³⁰ (to the nearest power of ten written as 1e9 etc.)?', '1e9', '2¹⁰ ≈ 10³, so 2³⁰ ≈ 10⁹.', tol=1e8),
    ]),
    quiz(
        ('a⁰ equals...', ['1', '0'], 0, 'aⁿ ÷ aⁿ = 1.'),
        ('2⁻² equals...', ['1/4', '−4'], 0, ''),
    ),
    typealong('Storage units', '''
        ```
        ```
    ''', ['m100.exponents'], pwalks('', [
        ('Binary unit sizes as powers of two', '', 'units = ["KiB", "MiB", "GiB", "TiB"]\nfor i, u in enumerate(units, start=1):\n    print(u, 2 ** (10 * i))', ''),
        ('How much larger a TiB is than a TB (10¹²), as a percentage', 'Drive makers use powers of ten; operating systems often use powers of two.', 'print(round((2 ** 40 / 10 ** 12 - 1) * 100, 1), "%")', ''),
    ])),
    passign('Doublings to a million', '''
        Print how many doublings from 1 it takes to exceed 1,000,000 (use a loop).
    ''', 'Prints 20', 'n, steps = 1, 0\nwhile n <= 1_000_000:\n    n *= 2\n    steps += 1\nprint(steps)', ['m100.exponents'], ['2¹⁰ ≈ 1000.']),
], [('Why does 2¹⁰ ≈ 10³ matter?', 'It converts between binary sizes and powers of ten instantly.')])

lesson(2, 'Roots and estimation', 15, ['m100.roots'], [
    teach('Undoing a power', '''
        √x is the number that squares to x: √144 = 12. ∛x undoes a cube: ∛27 = 3. In general, roots are fractional powers: √x = x^½.

        **Estimating √83**: it's between 9² = 81 and 10² = 100, much closer to 81. Use the linear step √(a² + d) ≈ a + d/(2a): 9 + 2/18 ≈ 9.11. True value 9.110.

        Know the squares to 20² by heart: they make every estimate fast.
    '''),
    pread('Roots as fractional powers', [
        line('import math', ''),
        line('print(math.sqrt(144), 27 ** (1 / 3), 16 ** 0.25)', 'Floating point may show tiny rounding.'),
        line('print(9 + 2 / 18, math.sqrt(83))', 'The estimate and the real value.', ('How close is the estimate?', ['Within 0.001', 'Within 1'], 0, '')),
    ]),
    teach("Newton's method", '''
        Repeating the estimate improves it fast: guess g, then g ← (g + x/g) / 2. Each step roughly **doubles the number of correct digits**.

        It's how calculators and CPUs compute roots, and you'll meet it again in calculus as a general equation solver.
    '''),
    pread('Newton steps for √83', [
        line('x, g = 83, 9.0', ''),
        line('for _ in range(4):', ''),
        line('    g = (g + x / g) / 2', ''),
        line('    print(g)', ''),
    ]),
    drill('Roots', [
        P('√196', 'math.sqrt(196)', '14² = 196.'),
        P('Estimate √50 (one decimal)', 'math.sqrt(50)', '7² = 49: 7 + 1/14 ≈ 7.07.', tol=0.1),
        P('Estimate √120 (one decimal)', 'math.sqrt(120)', '11² = 121: just under 11, ≈ 11 − 1/22 = 10.95.', tol=0.1),
        P('∛125', 5, '5³ = 125.'),
        P('A square plot has area 300 m². Side length to the nearest 0.1 m?', 'math.sqrt(300)', '17² = 289: 17 + 11/34 ≈ 17.3.', tol=0.1, unit='m'),
    ]),
    quiz(
        ('√x is the same as...', ['x^(1/2)', 'x/2'], 0, ''),
        ('√90 is between...', ['9 and 10', '8 and 9'], 0, '81 < 90 < 100.'),
    ),
    typealong('Root estimator', '''
        ```
        ```
    ''', ['m100.roots'], pwalks('', [
        ("Newton's method as a function", '', 'def root(x, steps=5):\n    g = x / 2 or 1.0\n    for _ in range(steps):\n        g = (g + x / g) / 2\n    return g', ''),
        ('Compare with math.sqrt', '', 'import math\nfor x in (2, 83, 1000):\n    print(x, round(root(x), 6), round(math.sqrt(x), 6))', ''),
    ])),
    passign('Diagonal', '''
        A screen is 1,920 × 1,080 pixels. Print the diagonal in pixels to the nearest whole number using `math.hypot`.
    ''', 'Prints 2203', 'import math\nprint(round(math.hypot(1920, 1080)))', ['m100.roots'], ['hypot computes √(a² + b²).']),
], [('Linear estimate for √(a² + d)?', 'a + d/(2a).')])

lesson(3, 'Scientific notation', 18, ['m100.sci'], [
    teach('Very big and very small', '''
        Scientific notation writes a number as **m × 10ⁿ** with 1 ≤ m < 10: 6,370,000 m = 6.37 × 10⁶ m; 0.00042 s = 4.2 × 10⁻⁴ s.

        The exponent is the **order of magnitude**: it tells you the size at a glance.

        - Multiply: multiply the m's, **add** exponents
        - Divide: divide the m's, **subtract** exponents
        - Re-normalise: 32 × 10⁵ = 3.2 × 10⁶

        Python and most tools write it as `6.37e6`.
    '''),
    pread('E-notation in code', [
        line('earth_r = 6.37e6', 'metres'),
        line('print(earth_r, 4.2e-4, 3e8 * 2e-9)', 'Light travels about 0.6 m in 2 nanoseconds.'),
        line('print(f"{123456789:.3e}")', 'Formatting any number in scientific notation.'),
    ]),
    teach('Order-of-magnitude estimation', '''
        **Fermi estimation**: round every input to one significant figure or a power of ten, multiply, and you get the right order of magnitude.

        Requests per day for a service with 2 million users making 30 requests each: 2 × 10⁶ × 3 × 10¹ = 6 × 10⁷. Per second: ÷ 86,400 ≈ ÷ 10⁵ → about 600 per second.

        Always finish with a **reasonableness check**: is the answer plausible?
    '''),
    pread('A Fermi estimate', [
        line('users, per_user, day = 2e6, 30, 86_400', ''),
        line('print(users * per_user, users * per_user / day)', ''),
        line('print(6e7 / 1e5)', 'The power-of-ten version is close enough to plan capacity.'),
    ]),
    drill('Scientific notation', [
        P('(3 × 10⁴) × (5 × 10³), e.g. 1.5e8', '3e4*5e3', '15 × 10⁷ = 1.5 × 10⁸.'),
        P('(8 × 10⁹) ÷ (2 × 10³)', '8e9/2e3', '4 × 10⁶.'),
        P('0.000075 in scientific notation: the exponent of 10?', -5, '7.5 × 10⁻⁵.'),
        P('Seconds in a year, order-of-magnitude estimate (within 10%)', '365*86400', '≈ 3.15 × 10⁷ (π × 10⁷ is a famous approximation).', tol=3.2e6),
        P('Bytes for 1,000 photos of 4 MB each, in scientific notation', '1000*4e6', '10³ × 4 × 10⁶ = 4 × 10⁹ bytes = 4 GB.'),
    ]),
    quiz(
        ('6.0 × 10³ × 2.0 × 10⁻⁵ = ?', ['1.2 × 10⁻¹', '1.2 × 10⁸'], 0, 'Add exponents: 3 − 5 = −2; 12 × 10⁻² = 1.2 × 10⁻¹.'),
        ('What is the point of an order-of-magnitude estimate?', ['Getting the scale right quickly', 'An exact answer'], 0, ''),
    ),
    typealong('Capacity estimate', '''
        ```
        ```
    ''', ['m100.sci', 'm100.exponents'], pwalks('', [
        ('Inputs for a logging system', '', 'devices, events_per_s, bytes_per_event = 5e3, 2, 200', ''),
        ('Daily volume in bytes and in GB, in scientific notation', '', 'per_day = devices * events_per_s * bytes_per_event * 86_400\nprint(f"{per_day:.2e} bytes/day")\nprint(f"{per_day / 1e9:.1f} GB/day")', ''),
    ])),
    passign('Light-seconds', '''
        Light travels 3.0e8 m/s. The Moon is 3.84e8 m away. Print the travel time in seconds rounded to 2 decimals.
    ''', 'Prints 1.28', 'print(round(3.84e8 / 3.0e8, 2))', ['m100.sci'], ['Distance over speed.']),
], [('Multiply in scientific notation?', 'Multiply the mantissas, add the exponents, re-normalise.')])
