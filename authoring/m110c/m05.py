# MATH110 Module 5: estimation and magnitude.
MOD[0] = 'm110-m05'

CONCEPTS.update({
    'm110.magnitude': 'order-of-magnitude estimation',
    'm110.root-est': 'estimating square roots',
    'm110.log-est': 'estimating logarithms',
})

lesson(1, 'Orders of magnitude', 18, ['m110.magnitude'], [
    teach('Getting the size right', '''
        Most costly mistakes are factor-of-10 errors, not small slips. An **order-of-magnitude estimate** rounds each input to one significant figure and tracks the powers of ten.

        Server storage: 50,000 users × 200 photos × 3 MB = 5 × 10⁴ × 2 × 10² × 3 × 10⁶ = 30 × 10¹² = **3 × 10¹³ bytes ≈ 30 TB**.

        Finish with a reasonableness check: is 30 TB plausible for 10 million photos? About 3 MB each, yes.
    '''),
    pread('Powers of ten bookkeeping', [
        line('users, photos, mb = 5e4, 2e2, 3e6', ''),
        line('total = users * photos * mb', ''),
        line('print(f"{total:.1e} bytes", total / 1e12, "TB")', ''),
    ]),
    teach('Fermi questions', '''
        Break an unknown quantity into factors you can estimate:

        Energy for 40 monitors at 30 W, 10 h/day, 22 days: 40 × 30 = 1,200 W; × 220 h ≈ 264,000 Wh ≈ **260 kWh per month**.

        Errors in different factors partly cancel, so Fermi estimates are usually within a factor of 2 or 3.
    '''),
    pread('A monthly energy estimate', [
        line('watts, hours = 40 * 30, 10 * 22', ''),
        line('print(watts * hours / 1000, "kWh")', ''),
        line('print(round(watts * hours / 1000 * 0.14, 2), "dollars at $0.14/kWh")', ''),
    ]),
    drill('Magnitude', [
        P('50,000 × 200 × 3,000,000 (e.g. 3e13)', '5e4*2e2*3e6', '5 × 2 × 3 = 30; 10⁴⁺²⁺⁶ = 10¹²: 3 × 10¹³.'),
        P('Seconds in a day (within 5%)', '86400', '24 × 3,600 = 86,400 ≈ 10⁵.', tol=4000),
        P('40 devices × 30 W × 220 h, in kWh (within 5%)', '40*30*220/1000', '1,200 W × 220 h = 264 kWh.', tol=13, unit='kWh'),
        P('Bytes in 4 K video at 25 MB/s for one hour, in GB (within 5%)', '25*3600/1000', '25 × 3,600 = 90,000 MB = 90 GB.', tol=4.5, unit='GB'),
    ]),
    quiz(
        ('What kind of error does an order-of-magnitude estimate catch?', ['Factor-of-10 errors', 'Rounding in the last digit'], 0, ''),
        ('10⁴ × 10² × 10⁶ = ?', ['10¹²', '10⁴⁸'], 0, 'Add exponents.'),
    ),
    typealong('Fermi calculator', '''
        ```
        ```
    ''', ['m110.magnitude'], pwalks('', [
        ('Round a number to one significant figure', '', 'import math\n\ndef one_sig(x):\n    p = 10 ** math.floor(math.log10(x))\n    return round(x / p) * p', ''),
        ('Estimate a product from rounded factors and compare with the exact value', '', 'factors = [48_000, 215, 2.8e6]\nest = math.prod(one_sig(f) for f in factors)\nexact = math.prod(factors)\nprint(f"estimate {est:.1e}, exact {exact:.2e}, ratio {exact / est:.2f}")', ''),
    ])),
    passign('Order of magnitude', '''
        Print the order of magnitude (the power of ten) of 3.15e7 using `math.floor(math.log10(x))`.
    ''', 'Prints 7', 'import math\nprint(math.floor(math.log10(3.15e7)))', ['m110.magnitude'], ['log10 gives the exponent.']),
], [('Fermi estimate?', 'Break a quantity into factors, round each to one significant figure, multiply, then sanity-check.')])

lesson(2, 'Estimating square roots', 15, ['m110.root-est'], [
    teach('Bracket, then interpolate', '''
        For √83: bracket between squares you know, 9² = 81 and 10² = 100. Then use the tangent-line step:

        √(a² + d) ≈ a + d / (2a) = 9 + 2/18 = **9.11** (true 9.110)

        For larger numbers, pair digits from the decimal point: √8,300 = √83 × 10 ≈ **91.1**.

        The step slightly over-estimates; for d larger than about a, bracket from the square above instead.
    '''),
    pread('Estimate versus true', [
        line('import math', ''),
        line('for n in (83, 50, 120, 8300):', ''),
        line('    a = math.isqrt(n)', 'Largest whole number whose square is at most n.'),
        line('    print(n, round(a + (n - a * a) / (2 * a), 3), round(math.sqrt(n), 3))', ''),
    ]),
    teach('From the square above', '''
        √95: 10² = 100 is closer than 9² = 81. Step down: √(b² − d) ≈ b − d/(2b) = 10 − 5/20 = **9.75** (true 9.747).
    '''),
    pread('Stepping down', [
        line('import math', ''),
        line('print(10 - 5 / 20, round(math.sqrt(95), 3))', ''),
    ]),
    drill('Square roots', [
        P('√83 (two decimals)', 'math.sqrt(83)', '9 + 2/18 ≈ 9.11.', tol=0.02),
        P('√95 (two decimals)', 'math.sqrt(95)', '10 − 5/20 = 9.75.', tol=0.02),
        P('√8,300 (one decimal)', 'math.sqrt(8300)', '√83 × 10 ≈ 91.1.', tol=0.2),
        P('√0.5 (two decimals)', 'math.sqrt(0.5)', '√2/2 ≈ 0.707.', tol=0.01),
        P('Side of a square 2,000 m² plot (one decimal)', 'math.sqrt(2000)', '45² = 2,025: 45 − 25/90 ≈ 44.7.', tol=0.15, unit='m'),
    ]),
    quiz(
        ('√(a² + d) ≈ ?', ['a + d/(2a)', 'a + d/a'], 0, 'The tangent line of √x.'),
        ('√8,300 relates to √83 how?', ['10 times larger', '100 times larger'], 0, 'Pairs of digits: √100 = 10.'),
    ),
    typealong('Root estimator accuracy', '''
        ```
        ```
    ''', ['m110.root-est'], pwalks('', [
        ('Estimate from the nearer square', '', 'import math\n\ndef estimate(n):\n    lo = math.isqrt(n)\n    hi = lo + 1\n    if n - lo * lo <= hi * hi - n:\n        return lo + (n - lo * lo) / (2 * lo)\n    return hi - (hi * hi - n) / (2 * hi)', ''),
        ('Worst relative error for n from 2 to 999', '', 'worst = max(abs(estimate(n) - math.sqrt(n)) / math.sqrt(n) for n in range(2, 1000))\nprint(f"worst error {worst * 100:.2f}%")', ''),
    ])),
    passign('Newton step', '''
        Starting from g = 9, apply one Newton step `g = (g + 83 / g) / 2` and print g rounded to 4 decimals.
    ''', 'Prints 9.1111', 'g = 9\ng = (g + 83 / g) / 2\nprint(round(g, 4))', ['m110.root-est'], ['One step only.']),
], [('Estimate √83?', '9 + 2/18 ≈ 9.11.')])

lesson(3, 'Estimating logarithms', 18, ['m110.log-est'], [
    teach('Counting digits, then refining', '''
        log₁₀ x answers "10 to what power gives x?". Its whole-number part is the number of digits minus one: log 4,500 is 3.something.

        Memorise three values; the laws build the rest:

        - log 2 ≈ 0.301, log 3 ≈ 0.477, log 7 ≈ 0.845
        - log(ab) = log a + log b: log 6 = 0.301 + 0.477 = 0.778
        - log 5 = log 10 − log 2 = 0.699

        So log 4,500 = log 4.5 + 3 = (2 × 0.477 − 0.301) + 3 ≈ **3.653**.
    '''),
    pread('Building logs from three values', [
        line('import math', ''),
        line('L2, L3, L7 = 0.301, 0.477, 0.845', ''),
        line('print(round(L2 + L3, 3), round(math.log10(6), 3))', ''),
        line('print(round(2 * L3 - L2 + 3, 3), round(math.log10(4500), 3))', 'log 4.5 = log 9 − log 2.'),
    ]),
    teach('Why logs matter', '''
        Logs turn multiplication into addition and growth into straight lines. They measure **decibels** (10 log of a power ratio), **pH**, earthquake magnitudes, and **algorithm complexity**: binary search on a million items takes log₂ 10⁶ ≈ 20 steps.

        log₂ x = log₁₀ x / log₁₀ 2 ≈ 3.32 × log₁₀ x.
    '''),
    pread('Base 2 and decibels', [
        line('import math', ''),
        line('print(round(6 * 3.32, 1), round(math.log2(1e6), 2))', 'Binary search steps for a million items.'),
        line('print(round(10 * math.log10(2), 2), "dB for doubling the power")', ''),
    ]),
    drill('Logarithms', [
        P('log₁₀ 6 (three decimals)', 'math.log10(6)', '0.301 + 0.477.', tol=0.002),
        P('log₁₀ 5 (three decimals)', 'math.log10(5)', '1 − 0.301.', tol=0.002),
        P('log₁₀ 4,500 (three decimals)', 'math.log10(4500)', '2 × 0.477 − 0.301 + 3.', tol=0.003),
        P('log₂ of 1,000,000 (one decimal)', 'math.log2(1e6)', '6 × 3.32 ≈ 19.9.', tol=0.15),
        P('Decibel gain for 100× the power', '10*math.log10(100)', '10 × 2 = 20 dB.', unit='dB'),
    ]),
    quiz(
        ('log(ab) equals...', ['log a + log b', 'log a × log b'], 0, ''),
        ('How many steps does binary search take on 1,000,000 items?', ['About 20', 'About 1,000'], 0, 'log₂ 10⁶ ≈ 20.'),
    ),
    typealong('Log table from three values', '''
        ```
        ```
    ''', ['m110.log-est'], pwalks('', [
        ('Approximate logs of 1-10 from log 2, 3 and 7', '', 'L = {1: 0.0, 2: 0.301, 3: 0.477, 7: 0.845}\nL[4], L[5], L[6] = 2 * L[2], 1 - L[2], L[2] + L[3]\nL[8], L[9], L[10] = 3 * L[2], 2 * L[3], 1.0', ''),
        ('Compare with math.log10', '', 'import math\nfor k in sorted(L):\n    print(k, f"{L[k]:.3f}", f"{math.log10(k):.3f}")', ''),
    ])),
    passign('Digits from logs', '''
        Print the number of digits in 2 ** 100 using `math.floor(100 * math.log10(2)) + 1`.
    ''', 'Prints 31', 'import math\nprint(math.floor(100 * math.log10(2)) + 1)', ['m110.log-est'], ['Digits = floor(log₁₀ x) + 1.']),
], [('log 4,500 mentally?', 'log 4.5 + 3 = 2·log 3 − log 2 + 3 ≈ 3.653.')])
