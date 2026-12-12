# MATH110 Module 4: percentages, ratios and growth.
MOD[0] = 'm110-m04'

CONCEPTS.update({
    'm110.pct-mental': 'mental percentages',
    'm110.ratio-mental': 'mental ratios and rates',
    'm110.growth-mental': 'compound growth estimation',
})

lesson(1, 'Percentages in your head', 15, ['m110.pct-mental'], [
    teach('Anchor percentages', '''
        Every percentage can be assembled from four anchors you get by moving the decimal point or halving:

        - **10%**: move the point one place (240 → 24)
        - **1%**: two places (2.4)
        - **50%** and **5%**: halve 100% and 10%

        17% of 240 = 10% + 5% + 2 × 1% = 24 + 12 + 4.8 = **40.8**.
        95% of 380 = 100% − 5% = 380 − 19 = **361**.

        And remember the swap: 16% of 25 = 25% of 16 = 4.
    '''),
    pread('Assembling from anchors', [
        line('base = 240', ''),
        line('a10, a5, a1 = base / 10, base / 20, base / 100', ''),
        line('print(a10 + a5 + 2 * a1, 0.17 * base)', ''),
        line('print(380 - 380 / 20, 0.95 * 380)', '100% − 5%.'),
    ]),
    teach('Reverse percentages', '''
        "After 8% tax it costs $54. Price before tax?" The $54 is **108%**, so divide by 1.08: 54 ÷ 1.08 = **$50**.

        A common error is subtracting 8% of 54. That gives 49.68, which is wrong because the tax was 8% of the pre-tax price, not of the total.
    '''),
    pread('Reverse, not subtract', [
        line('total = 54', ''),
        line('print(round(total / 1.08, 2), round(total - 0.08 * total, 2))', 'Dividing is right; subtracting 8% of the total is not.'),
    ]),
    drill('Mental percentages', [
        P('17% of 240', '0.17*240', '24 + 12 + 4.8.'),
        P('95% of 380', '0.95*380', '380 − 19.'),
        P('16% of 25', '0.16*25', 'Swap: 25% of 16 = 4.'),
        P('12.5% of 72', '0.125*72', '12.5% = 1/8: 72 ÷ 8 = 9.'),
        P('$54 includes 8% tax. Pre-tax price?', '54/1.08', '54 ÷ 1.08 = 50.', unit='$'),
    ]),
    quiz(
        ('A total of $110 includes 10% tax. The pre-tax price is...', ['$100', '$99'], 0, '110 ÷ 1.1.'),
        ('Quickest route to 45% of 60?', ['50% − 5% = 30 − 3', '4 × 10% + 5 × 1%'], 0, ''),
    ),
    typealong('Anchor decomposer', '''
        ```
        ```
    ''', ['m110.pct-mental'], pwalks('', [
        ('Break a whole-number percentage into tens and ones', '', 'def anchors(p):\n    tens, ones = divmod(p, 10)\n    return tens, ones', ''),
        ('Print the mental route and the result for some cases', '', 'for p, base in [(17, 240), (34, 150), (8, 625)]:\n    t, o = anchors(p)\n    print(f"{p}% of {base} = {t} x {base / 10:g} + {o} x {base / 100:g} = {t * base / 10 + o * base / 100:g}")', ''),
    ])),
    passign('Pre-discount price', '''
        After a 15% discount an item costs 170. Print the original price.
    ''', 'Prints 200.0', 'print(170 / 0.85)', ['m110.pct-mental'], ['170 is 85% of the original.']),
], [('Price after 8% tax is $54: original?', '54 ÷ 1.08 = $50, not 54 − 8% of 54.')])

lesson(2, 'Ratios and rates mentally', 15, ['m110.ratio-mental'], [
    teach('Unit rates and scale factors', '''
        Most rate problems are one multiplication and one division. Pick the order that keeps numbers friendly:

        - 12 L per 150 km → litres for 400 km: 400/150 = 8/3, × 12 = **32 L**
        - 45 km in 36 min → speed: 45/36 = 1.25 km/min = **75 km/h**

        Reduce the ratio before multiplying: 8/3 × 12 = 8 × 4.
    '''),
    pread('Order of operations for friendly numbers', [
        line('print(400 / 150 * 12, 400 * 12 / 150, 8 * 4)', 'All equal; the last is the mental route.'),
        line('print(45 / 36 * 60)', 'km/min × 60 = km/h.'),
    ]),
    teach('Approximate conversions', '''
        Know a few factors well enough to estimate:

        - 1 mile ≈ 1.6 km (exactly 1.609)
        - 1 kg ≈ 2.2 lb
        - 1 inch = 2.54 cm
        - 1 bar ≈ 14.5 psi
        - 1 kW ≈ 1.34 hp

        65 mph ≈ 65 × 1.6 = 104 km/h. Exact: 104.6. Good enough to judge, not to certify.
    '''),
    pread('Estimate versus exact', [
        line('print(65 * 1.6, round(65 * 1.609344, 1))', ''),
        line('print(250 * 1.34, round(250 / 0.7457, 1))', 'kW → hp.'),
    ]),
    drill('Rates and ratios', [
        P('12 L per 150 km. Litres for 400 km?', '12*400/150', '400/150 = 8/3; 8/3 × 12 = 32.', unit='L'),
        P('45 km in 36 min. Speed in km/h?', '45/36*60', '1.25 km/min × 60.', unit='km/h'),
        P('80 km/h in mph (within 2%)', '80/1.609344', '80 ÷ 1.6 = 50.', tol=1, unit='mph'),
        P('95 kg in lb (within 2%)', '95/0.45359237', '95 × 2.2 = 209.', tol=4, unit='lb'),
        P('A 3:5 mix totals 64 L. Volume of the larger part?', '64/8*5', '8 parts of 8: 40.', unit='L'),
    ]),
    quiz(
        ('60 mph is about...', ['96 km/h', '60 km/h'], 0, '× 1.6.'),
        ('Fastest route for 400/150 × 12?', ['8/3 × 12 = 32', '400 × 12 first'], 0, ''),
    ),
    typealong('Estimate checker', '''
        ```
        ```
    ''', ['m110.ratio-mental'], pwalks('', [
        ('Approximate and exact conversion factors', '', 'factors = {"mi->km": (1.6, 1.609344), "kg->lb": (2.2, 2.2046226), "kW->hp": (1.34, 1.3410221)}', ''),
        ('Print the percentage error of each approximation', 'Knowing the error tells you when the shortcut is acceptable.', 'for name, (approx, exact) in factors.items():\n    print(name, f"{(approx - exact) / exact * 100:+.2f}%")', ''),
    ])),
    passign('Unit rate', '''
        A 2.4 kg bag costs 18. Print the price per kg.
    ''', 'Prints 7.5', 'print(18 / 2.4)', ['m110.ratio-mental'], ['Price ÷ mass.']),
], [('Rule for rate problems?', 'Reduce the ratio first, then multiply, keeping numbers friendly.')])

lesson(3, 'Compound growth estimation', 18, ['m110.growth-mental'], [
    teach('Growth multiplies', '''
        r% per period for n periods multiplies by (1 + r)ⁿ. Three mental tools:

        - **Rule of 72**: doubling time ≈ 72 ÷ r. At 6%: 12 years
        - **Small r**: (1 + r)ⁿ ≈ 1 + nr + n(n−1)r²/2. 3% for 5 years ≈ 1 + 0.15 + 0.009 ≈ 1.159 (exact 1.1593)
        - **Doublings**: 10 years at 7.2% ≈ one doubling; 30 years ≈ three doublings = ×8

        Compound growth always beats simple growth; the gap grows with n.
    '''),
    pread('The approximations against the exact value', [
        line('r, n = 0.03, 5', ''),
        line('print(round(1 + n * r, 4), round(1 + n * r + n * (n - 1) / 2 * r * r, 4), round((1 + r) ** n, 4))', 'Simple, second-order, exact.'),
        line('import math', ''),
        line('print(72 / 6, round(math.log(2) / math.log(1.06), 2))', 'Rule of 72 versus exact doubling time.'),
    ]),
    teach('Decay works the same way', '''
        Losing r% per period multiplies by (1 − r)ⁿ. A component losing 10% of its capacity per year keeps 0.9³ ≈ 0.73 after three years, not 70%.

        **Half-life** is the decay version of doubling time: ≈ 70 ÷ r for small r.
    '''),
    pread('Decay', [
        line('print(round(0.9 ** 3, 3))', ''),
        line('import math', ''),
        line('print(round(70 / 5, 1), round(math.log(0.5) / math.log(0.95), 1))', 'Half-life at 5% per period.'),
    ]),
    drill('Growth estimation', [
        P('Doubling time at 8% per year', '72/8', 'Rule of 72: 9 years.', tol=0.5, unit='years'),
        P('$1,000 at 7.2% for 30 years ≈ ? (within 5%)', '1000*1.072**30', 'Three doublings: × 8 ≈ $8,000.', tol=400, unit='$'),
        P('1.03⁵ (three decimals)', '1.03**5', '1 + 0.15 + 0.009 ≈ 1.159.', tol=0.002),
        P('A sensor loses 10% sensitivity per year. Fraction left after 3 years (two decimals)?', '0.9**3', '0.9 × 0.9 = 0.81, × 0.9 = 0.729.', tol=0.005),
    ]),
    quiz(
        ('At 9% growth, doubling takes about...', ['8 years', '11 years'], 0, '72 ÷ 9.'),
        ('Losing 10% per year for 3 years leaves...', ['about 73%', '70%'], 0, '0.9³.'),
    ),
    typealong('Rule-of-72 accuracy', '''
        ```
        ```
    ''', ['m110.growth-mental'], pwalks('', [
        ('Exact doubling time for a rate', '', 'import math\n\ndef doubling(rate_pct):\n    return math.log(2) / math.log(1 + rate_pct / 100)', ''),
        ('Compare with 72 ÷ r across rates', 'The rule is most accurate near 8%.', 'for r in (2, 4, 8, 12, 20):\n    print(r, round(72 / r, 2), round(doubling(r), 2))', ''),
    ])),
    passign('Years to triple', '''
        Print how many whole years it takes 100 to exceed 300 at 10% per year (use a loop).
    ''', 'Prints 12', 'v, years = 100.0, 0\nwhile v <= 300:\n    v *= 1.1\n    years += 1\nprint(years)', ['m110.growth-mental'], ['Multiply by 1.1 each year.']),
], [('Rule of 72?', 'Doubling time ≈ 72 ÷ growth rate in percent.')])
