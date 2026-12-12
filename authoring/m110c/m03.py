# MATH110 Module 3: division and fractions.
MOD[0] = 'm110-m03'

CONCEPTS.update({
    'm110.mental-div': 'mental division',
    'm110.frac-dec': 'fraction, decimal and percent conversion',
    'm110.simplify': 'fast fraction simplification',
})

lesson(1, 'Mental division', 15, ['m110.mental-div'], [
    teach('Chunks and factor steps', '''
        **Chunking**: remove easy multiples. 952 ÷ 8: 800 is 100 eights, 152 is 19 eights → **119**.

        **Factor steps**: divide by the divisor's factors one at a time. ÷ 24 = ÷ 4 then ÷ 6. 1,680 ÷ 24 = 420 ÷ 6 = **70**.

        **Scale both**: 4.5 ÷ 0.15 = 450 ÷ 15 = 30. Multiplying both by the same number keeps the quotient.

        Always estimate the size first: 952 ÷ 8 is a bit over 100.
    '''),
    pread('Three routes to a quotient', [
        line('print(800 // 8 + 152 // 8, 952 // 8)', 'Chunking.'),
        line('print(1680 / 4 / 6, 1680 / 24)', 'Factor steps.'),
        line('print(450 / 15, 4.5 / 0.15)', 'Scaling both (floating point may show a tiny error).'),
    ]),
    teach('Dividing by 5, 25 and 125', '''
        Division by these is multiplication in disguise:

        - ÷ 5 = × 2 ÷ 10: 370 ÷ 5 = 74
        - ÷ 25 = × 4 ÷ 100: 875 ÷ 25 = 35
        - ÷ 125 = × 8 ÷ 1,000: 3,000 ÷ 125 = 24
    '''),
    pread('Division as multiplication', [
        line('print(370 * 2 / 10, 875 * 4 / 100, 3000 * 8 / 1000)', ''),
        line('print(370 / 5, 875 / 25, 3000 / 125)', ''),
    ]),
    drill('Mental division', [
        P('952 ÷ 8', '952/8', '800 → 100, 152 → 19: 119.'),
        P('1,680 ÷ 24', '1680/24', '÷4 = 420, ÷6 = 70.'),
        P('875 ÷ 25', '875/25', '× 4 = 3,500, ÷ 100 = 35.'),
        P('7.2 ÷ 0.08', '7.2/0.08', 'Scale by 100: 720 ÷ 8 = 90.'),
        P('A 1,440-minute day split into 18 equal shifts: minutes each?', '1440/18', '÷ 2 = 720, ÷ 9 = 80.', unit='min'),
    ]),
    quiz(
        ('÷ 25 equals...', ['× 4 ÷ 100', '÷ 5 ÷ 4'], 0, ''),
        ('4.5 ÷ 0.15 equals 450 ÷ 15 because...', ['both were multiplied by 100', 'decimals can be dropped'], 0, ''),
    ),
    typealong('Factor-step divider', '''
        ```
        ```
    ''', ['m110.mental-div'], pwalks('', [
        ('Divide by a list of factors, printing each step', '', 'def divide_by_steps(n, factors):\n    for f in factors:\n        n = n / f\n        print(f"  / {f} -> {n:g}")\n    return n', ''),
        ('Divide 1,680 by 24 as 4 then 6, and 5,040 by 36 as 4 then 9', '', 'print(divide_by_steps(1680, [4, 6]))\nprint(divide_by_steps(5040, [4, 9]))', ''),
    ])),
    passign('Divide by 125', '''
        Print `3000 / 125` computed as `3000 * 8 / 1000`.
    ''', 'Prints 24.0', 'print(3000 * 8 / 1000)', ['m110.mental-div'], ['125 = 1000 / 8.']),
], [('÷ 24 by factor steps?', 'Divide by 4, then by 6.')])

lesson(2, 'Fractions, decimals and percentages', 18, ['m110.frac-dec'], [
    teach('Know the common ones cold', '''
        Memorise this table and conversions become recall, not calculation:

        | fraction | decimal | percent |
        |---|---|---|
        | 1/2, 1/4, 3/4 | 0.5, 0.25, 0.75 | 50, 25, 75 |
        | 1/5, 1/8 | 0.2, 0.125 | 20, 12.5 |
        | 1/3, 2/3 | 0.333…, 0.667… | 33⅓, 66⅔ |
        | 1/6, 1/9 | 0.1667, 0.111… | 16⅔, 11⅑ |
        | 1/7, 1/11 | 0.142857…, 0.0909… | 14.3, 9.1 |

        Then build others: 5/8 = 5 × 0.125 = 0.625; 7/9 = 0.777…
    '''),
    pread('Building from the table', [
        line('print(5 * 0.125, 5 / 8)', ''),
        line('print(7 * (1 / 9), 7 / 9)', 'Ninths repeat the numerator.'),
        line('print([round(k / 7, 6) for k in range(1, 7)])', 'Sevenths are rotations of 142857.'),
    ]),
    teach('Converting the other way', '''
        Decimal → fraction: write it over a power of ten and simplify. 0.375 = 375/1000 = 3/8.

        Percent → decimal: divide by 100 (move the point two places). 6.5% = 0.065.

        For quick checks, compare against 1/2: is 0.47 more or less than half? Benchmarks catch slips.
    '''),
    pread('Decimal to fraction', [
        line('from fractions import Fraction', ''),
        line('print(Fraction("0.375"), Fraction("0.0625"), Fraction("2.45"))', 'Fraction can read decimal text exactly.'),
        line('print(6.5 / 100)', ''),
    ]),
    drill('Conversions', [
        P('5/8 as a decimal', '5/8', '5 × 0.125.'),
        P('7/9 as a decimal (3 places)', '7/9', 'Ninths repeat: 0.777…', tol=0.0011),
        P('3/16 as a percent', '3/16*100', '1/16 = 6.25%, × 3 = 18.75%.', unit='%'),
        P('0.45 as a fraction: denominator in lowest terms', 20, '45/100 = 9/20.'),
        P('2/7 as a percent (one decimal)', '2/7*100', '1/7 ≈ 14.29%, doubled ≈ 28.6%.', tol=0.06, unit='%'),
    ]),
    quiz(
        ('1/8 as a percent?', ['12.5%', '18%'], 0, ''),
        ('3/11 as a decimal?', ['0.2727…', '0.333…'], 0, 'Elevenths repeat 9 × numerator: 27.'),
    ),
    typealong('Conversion table', '''
        ```
        ```
    ''', ['m110.frac-dec'], pwalks('', [
        ('A list of common fractions', '', 'from fractions import Fraction as F\nfracs = [F(1, 8), F(1, 6), F(2, 7), F(5, 12)]', ''),
        ('Print each as decimal and percent', '', 'for f in fracs:\n    print(f"{str(f):>5}  {float(f):.4f}  {float(f) * 100:.2f}%")', ''),
    ])),
    passign('Repeating digits', '''
        Print the first 12 digits after the decimal point of 1/7, using integer long division (remainder × 10 each step).
    ''', 'Prints 142857142857', 'r, digits = 1, ""\nfor _ in range(12):\n    r *= 10\n    digits += str(r // 7)\n    r %= 7\nprint(digits)', ['m110.frac-dec'], ['Each digit is (remainder × 10) // 7.']),
], [('Why do 1/7 digits repeat?', 'Long division has at most 6 non-zero remainders, so the cycle repeats.')])

lesson(3, 'Simplifying fractions fast', 12, ['m110.simplify'], [
    teach('Divide out the obvious first', '''
        To simplify 84/126 quickly, divide by factors you can see, in any order:

        84/126 → ÷2 → 42/63 → ÷3 → 14/21 → ÷7 → **2/3**.

        Use divisibility rules: both even → 2; digit sums divisible by 3 → 3; both end in 0 or 5 → 5. You don't need the GCF up front; repeated small steps reach it.
    '''),
    pread('Small steps reach the GCF', [
        line('import math', ''),
        line('print(84 // 2, 126 // 2, 42 // 3, 63 // 3, 14 // 7, 21 // 7)', ''),
        line('print(math.gcd(84, 126), 84 // 42, 126 // 42)', 'The steps 2 × 3 × 7 = 42 multiply to the GCF.'),
    ]),
    teach('Cancel before you multiply', '''
        14/15 × 25/28 → cancel 14 with 28 (→ 1/2) and 25 with 15 (→ 5/3) → 5/6.

        Cancelling across keeps every number small enough to hold in working memory.
    '''),
    pread('Cross-cancelling', [
        line('from fractions import Fraction as F', ''),
        line('print(F(14, 15) * F(25, 28))', ''),
    ]),
    drill('Simplifying', [
        P('84/126 as a decimal (3 places)', '84/126', '÷2, ÷3, ÷7 → 2/3.', tol=0.0011),
        P('Simplify 75/120: numerator in lowest terms', '75//math.gcd(75,120)', '÷5 → 15/24, ÷3 → 5/8.'),
        P('14/15 × 25/28 (decimal, 3 places)', '14/15*25/28', 'Cancel 14 with 28 (→ 1/2) and 25 with 15 (→ 5/3): 5/6.', tol=0.0011),
        P('Simplify 144/360: denominator in lowest terms', '360//math.gcd(144,360)', '÷72 → 2/5.'),
    ]),
    quiz(
        ('Do you need the GCF before simplifying?', ['No: repeated small divisions get there', 'Yes, always'], 0, ''),
        ('48/64 simplifies to...', ['3/4', '2/3'], 0, '÷16.'),
    ),
    typealong('Step simplifier', '''
        ```
        ```
    ''', ['m110.simplify'], pwalks('', [
        ('Divide out small primes one at a time, printing each step', '', 'def simplify(a, b):\n    for p in (2, 3, 5, 7, 11, 13):\n        while a % p == 0 and b % p == 0:\n            a, b = a // p, b // p\n            print(f"  /{p} -> {a}/{b}")\n    return a, b', ''),
        ('Simplify two fractions', '', 'print(simplify(84, 126))\nprint(simplify(144, 360))', ''),
    ])),
    passign('Lowest terms', '''
        Print 210/462 in lowest terms using `Fraction`.
    ''', 'Prints 5/11', 'from fractions import Fraction\nprint(Fraction(210, 462))', ['m110.simplify'], ['Fraction simplifies automatically.']),
], [('Fast simplification?', 'Divide out visible small factors repeatedly; cancel across before multiplying.')])
