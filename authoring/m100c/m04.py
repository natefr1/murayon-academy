# MATH100 Module 4: fractions.
MOD[0] = 'm100-m04'

CONCEPTS.update({
    'm100.fractions': 'fractions as numbers and simplifying',
    'm100.frac-ops': 'fraction arithmetic',
    'm100.mixed': 'mixed numbers and improper fractions',
})

lesson(1, 'What a fraction is', 18, ['m100.fractions'], [
    teach('A fraction is a division', '''
        3/4 means **3 divided by 4**. It's a single number, 0.75, that sits on the number line between 0 and 1.

        The **denominator** says how many equal parts make a whole; the **numerator** says how many parts you have.

        **Equivalent fractions** name the same number: 3/4 = 6/8 = 75/100. Multiplying or dividing top and bottom by the same number doesn't change the value, because you're multiplying by n/n = 1.

        **Simplify** by dividing top and bottom by their GCF: 18/24 → ÷6 → 3/4.
    '''),
    pread('Exact fractions in Python', [
        line('from fractions import Fraction', 'Exact arithmetic: no rounding at all.'),
        line('print(Fraction(18, 24), Fraction(6, 8) == Fraction(3, 4))', 'Fraction simplifies automatically.'),
        line('print(float(Fraction(3, 4)), 3 / 4)', 'The fraction is a division.'),
    ]),
    teach('Comparing fractions', '''
        Which is bigger, 5/8 or 3/5? Two reliable methods:

        - **Common denominator**: 25/40 vs 24/40 → 5/8 is bigger
        - **Cross-multiply**: 5 × 5 = 25 vs 3 × 8 = 24 → 5/8 is bigger

        Also use **benchmarks**: is each fraction more or less than 1/2? 3/7 < 1/2 < 4/7 tells you the answer immediately.
    '''),
    pread('Cross-multiplication', [
        line('a, b, c, d = 5, 8, 3, 5', '5/8 versus 3/5.'),
        line('print(a * d, c * b, a * d > c * b)', ''),
        line('print(5 / 8, 3 / 5)', 'The decimals agree.', ('Which is larger?', ['5/8', '3/5'], 0, '0.625 > 0.6.')),
    ]),
    drill('Fraction sense', [
        P('Simplify 24/36: give the decimal value', '24/36', 'GCF 12: 24/36 = 2/3 ≈ 0.667.', tol=0.005),
        P('Missing numerator: 3/8 = ?/40', 15, '8 × 5 = 40, so 3 × 5 = 15.'),
        P('5/6 as a decimal (3 places)', '5/6', '1/6 = 0.1666…, so 5/6 = 0.8333…', tol=0.0011),
        P('Which is larger, 7/12 or 4/7? Type the larger as a decimal (3 places).', 'max(7/12, 4/7)', 'Cross-multiply: 7 × 7 = 49 vs 4 × 12 = 48, so 7/12 ≈ 0.583.', tol=0.0011),
    ]),
    quiz(
        ('3/4 and 9/12 are...', ['Equal', 'Different'], 0, 'Both are 0.75.'),
        ('Simplify 20/30.', ['2/3', '1/3'], 0, 'GCF 10.'),
    ),
    typealong('Comparing tolerances', '''
        ```
        ```
    ''', ['m100.fractions'], pwalks('', [
        ('Tolerances in fractions of an inch', '', 'from fractions import Fraction\ntols = [Fraction(1, 64), Fraction(3, 128), Fraction(1, 32)]\nprint([str(t) for t in tols])', ''),
        ('Find the tightest and print it in thousandths of an inch', 'Smaller tolerance means a tighter fit.', 'tight = min(tols)\nprint("tightest:", tight, "=", round(float(tight) * 1000, 2), "thou")', ''),
    ])),
    passign('Simplify a ratio', '''
        Print `Fraction(150, 225)` simplified (Python does it automatically).
    ''', 'Prints 2/3', 'from fractions import Fraction\nprint(Fraction(150, 225))', ['m100.fractions'], ['Import Fraction first.']),
], [('Why are 3/4 and 6/8 equal?', 'Multiplying top and bottom by 2 multiplies the value by 2/2 = 1.')])

lesson(2, 'Fraction arithmetic', 20, ['m100.frac-ops'], [
    teach('Adding needs a common denominator', '''
        You can only add parts of the **same size**. 1/4 + 1/6: rewrite both in twelfths (the LCM): 3/12 + 2/12 = 5/12.

        Shortcut: a/b + c/d = (ad + bc)/bd, then simplify.

        **Multiplying** needs no common denominator: multiply tops and bottoms. 2/3 × 3/4 = 6/12 = 1/2. "Of" means multiply: 2/3 of 3/4 of a tank.

        **Dividing** by a fraction multiplies by its reciprocal: 3/4 ÷ 1/8 = 3/4 × 8 = 6. How many eighths fit in three quarters? Six.
    '''),
    pread('All four operations, exactly', [
        line('from fractions import Fraction as F', ''),
        line('print(F(1, 4) + F(1, 6), F(5, 6) - F(1, 4))', ''),
        line('print(F(2, 3) * F(3, 4), F(3, 4) / F(1, 8))', '', ('How many 1/8s fit in 3/4?', ['6', '3/32'], 0, '3/4 × 8 = 6.')),
    ]),
    teach('Cancel before multiplying', '''
        Simplify across the multiplication first to keep numbers small:

        15/28 × 14/25: 15 and 25 share 5, 14 and 28 share 14 → 3/2 × 1/5 = 3/10.

        Doing it after would mean simplifying 210/700. Same answer, more work and more chances to slip.
    '''),
    pread('Same result, smaller numbers', [
        line('from fractions import Fraction as F', ''),
        line('print(F(15, 28) * F(14, 25))', ''),
        line('print(F(3, 2) * F(1, 5), F(210, 700))', 'Cancelling first gives the same value.'),
    ]),
    drill('Fraction arithmetic', [
        P('1/3 + 1/4 (decimal, 3 places)', '1/3+1/4', 'Twelfths: 4/12 + 3/12 = 7/12 ≈ 0.583.', tol=0.0011),
        P('3/5 × 10/9 (decimal, 3 places)', '3/5*10/9', 'Cancel: 3 with 9, 5 with 10 → 1/3 × 2/1 = 2/3.', tol=0.0011),
        P('2/3 ÷ 4/9', '(2/3)/(4/9)', 'Multiply by the reciprocal: 2/3 × 9/4 = 18/12 = 1.5.'),
        P('A 3/4-full 60 L tank uses 2/5 of its contents. Litres used?', '60*3/4*2/5', '3/4 × 60 = 45 L, and 2/5 of 45 = 18 L.'),
    ]),
    quiz(
        ('What do you need to add 1/3 + 1/5?', ['A common denominator', 'Nothing special'], 0, 'Fifteenths.'),
        ('Dividing by 1/4 is the same as...', ['Multiplying by 4', 'Dividing by 4'], 0, ''),
    ),
    typealong('Recipe scaler', '''
        ```
        ```
    ''', ['m100.frac-ops', 'm100.fractions'], pwalks('', [
        ('Mixture amounts per batch as exact fractions', 'A coolant mix by parts per litre.', 'from fractions import Fraction as F\nmix = {"coolant": F(1, 2), "water": F(3, 8), "additive": F(1, 8)}\nprint(sum(mix.values()))', 'The parts add up to a whole litre.'),
        ('Scale to 2 1/2 litres and print each amount', '', 'scale = F(5, 2)\nfor name, part in mix.items():\n    print(name, part * scale, "L")', ''),
    ])),
    passign('Total length', '''
        Pipe pieces measure 3/8, 5/16 and 1/4 of a metre. Print their exact total with Fraction.
    ''', 'Prints 15/16', 'from fractions import Fraction as F\nprint(F(3, 8) + F(5, 16) + F(1, 4))', ['m100.frac-ops'], ['Sixteenths.']),
], [('How do you divide by a fraction?', 'Multiply by its reciprocal.')])

lesson(3, 'Mixed numbers', 15, ['m100.mixed'], [
    teach('Wholes and parts', '''
        2 3/4 means 2 + 3/4. Convert to an **improper fraction** for calculation: 2 × 4 + 3 = 11, so 11/4.

        Going back: 11 ÷ 4 = 2 remainder 3 → 2 3/4. That's just `divmod`.

        Rule: **calculate with improper fractions, report with mixed numbers** (people read 2 3/4 inches more easily than 11/4).
    '''),
    pread('Converting both ways', [
        line('whole, num, den = 2, 3, 4', ''),
        line('print(whole * den + num, "/", den)', 'Mixed → improper.'),
        line('print(divmod(11, 4))', 'Improper → mixed: 2 wholes, 3 left over.'),
    ]),
    teach('Multiplying mixed numbers', '''
        Never multiply the parts separately: 2 1/2 × 3 1/3 is **not** 6 1/6.

        Convert: 5/2 × 10/3 = 50/6 = 8 1/3. The separate-parts method misses the cross terms (2 × 1/3 and 1/2 × 3), exactly like the area model for whole numbers.
    '''),
    pread('The cross terms matter', [
        line('from fractions import Fraction as F', ''),
        line('print(F(5, 2) * F(10, 3))', 'The correct product, 25/3.'),
        line('print(2 * 3 + F(1, 2) * F(1, 3))', 'The wrong "parts" method.', ('Is 6 1/6 correct?', ['No', 'Yes'], 0, 'It misses 2·1/3 and 1/2·3.')),
    ]),
    drill('Mixed numbers', [
        P('3 2/5 as an improper fraction: numerator over 5?', '3*5+2', '3 × 5 + 2 = 17 → 17/5.'),
        P('29/6 as a mixed number: the whole part?', '29//6', '29 ÷ 6 = 4 remainder 5 → 4 5/6.'),
        P('1 1/2 + 2 3/4 (decimal)', '1.5+2.75', 'Wholes 3, parts 1/2 + 3/4 = 1 1/4: total 4 1/4 = 4.25.'),
        P('2 1/2 × 1 1/5 (decimal)', '2.5*1.2', '5/2 × 6/5 = 3.'),
    ]),
    quiz(
        ('2 3/4 as an improper fraction?', ['11/4', '6/4'], 0, '2 × 4 + 3 = 11.'),
        ('Can you multiply mixed numbers part by part?', ['No: convert to improper first', 'Yes'], 0, ''),
    ),
    typealong('Inch formatter', '''
        ```
        ```
    ''', ['m100.mixed', 'm100.frac-ops'], pwalks('', [
        ('A function that formats a fraction as a mixed number', '', 'from fractions import Fraction as F\n\ndef mixed(x):\n    whole, rem = divmod(x.numerator, x.denominator)\n    return f"{whole} {rem}/{x.denominator}" if rem else str(whole)', ''),
        ('Add some board lengths and print each running total in inches', '', 'total = F(0)\nfor piece in [F(23, 4), F(9, 8), F(5, 2)]:\n    total += piece\n    print(mixed(total), "in")', ''),
    ])),
    passign('To improper', '''
        Print 7 3/8 as a Fraction by computing `Fraction(7 * 8 + 3, 8)`.
    ''', 'Prints 59/8', 'from fractions import Fraction\nprint(Fraction(7 * 8 + 3, 8))', ['m100.mixed'], ['whole × den + num.']),
], [('Why convert mixed numbers before multiplying?', 'Multiplying parts separately misses the cross terms.')])
