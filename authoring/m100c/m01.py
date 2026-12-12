# MATH100 Module 1: number sense.
MOD[0] = 'm100-m01'

CONCEPTS.update({
    'm100.place-value': 'place value and the size of numbers',
    'm100.negatives': 'negative numbers',
    'm100.order-ops': 'order of operations',
})

lesson(1, 'Place value: what a digit is worth', 18, ['m100.place-value'], [
    teach('Why place value matters', '''
        Every calculation you will ever do, by hand or in code, rests on one idea: **a digit's value depends on its position**. In 4,725 the 7 means 700, not 7.

        Each place is worth **10 times** the place to its right. That is why multiplying by 10 shifts every digit one place left, and why a misplaced decimal point turns $47.25 into $472.50.

        Engineers and programmers think in place value constantly: reading a 13-digit timestamp, sizing a 2.4 TB disk, or spotting that a sensor reading of 0.0031 is three thousandths.

        Before calculating anything, ask: *roughly how big is this number?*
    '''),
    pread('Digits by position', [
        line('n = 4725', 'A four-digit number.'),
        line('print(n // 1000, (n // 100) % 10, (n // 10) % 10, n % 10)', '`//` drops the remainder and `%` keeps only the remainder, so together they pull out each digit.',
             ('What is the hundreds digit?', ['7', '2'], 0, '4725 ÷ 100 = 47 remainder 25, and 47 ends in 7.')),
        line('print(4 * 1000 + 7 * 100 + 2 * 10 + 5)', 'Expanded form rebuilds the number from its place values.'),
    ]),
    teach('Reading big and small numbers', '''
        Group digits in threes: thousand, million, billion. 2,400,000,000 bytes is 2.4 billion bytes (2.4 GB).

        Decimals work the same way to the right: tenths, hundredths, thousandths. 0.0031 is 3 thousandths and 1 ten-thousandth.

        **Comparing** numbers: first compare how many digits sit before the decimal point, then compare digit by digit from the left. 0.31 > 0.0999 because 3 tenths beats 0 tenths, however many digits follow.
    '''),
    pread('Magnitude in code', [
        line('disk = 2_400_000_000', 'Underscores group digits for readability; Python ignores them.'),
        line('print(disk / 1_000_000_000, "GB")', ''),
        line('print(0.31 > 0.0999, len(str(disk)))', '`len(str(n))` counts digits: a quick size check.',
             ('Is 0.31 bigger than 0.0999?', ['Yes', 'No'], 0, 'Compare the tenths first: 3 > 0.')),
    ]),
    drill('Place value', [
        P('What is the value of the 6 in 3,**6**42,105?', 600000, 'The 6 is in the hundred-thousands place: 6 × 100,000.'),
        P('4,725 × 100', '4725*100', 'Multiplying by 100 shifts every digit two places left: 472,500.'),
        P('38,000 ÷ 1,000', '38000/1000', 'Dividing by 1,000 shifts every digit three places right: 38.'),
        P('How many thousandths are in 0.047?', 47, '0.047 = 47 thousandths (the last digit is in the thousandths place).'),
        P('Write 2.4 billion as a plain number (no commas needed).', '2.4e9', 'One billion has 9 zeros: 2.4 × 1,000,000,000 = 2,400,000,000.'),
    ]),
    quiz(
        ('Each place to the left is worth...', ['10 times as much', '2 times as much'], 0, 'Base ten: every step left multiplies by 10.'),
        ('Which is larger: 0.4 or 0.39?', ['0.4', '0.39'], 0, '4 tenths beats 3 tenths.'),
    ),
    typealong('Digit breakdown tool', '''
        ```
        ```
    ''', ['m100.place-value'], pwalks('', [
        ('Store a reading and print its expanded form', 'Seeing each place value makes the size of a number obvious.',
         'n = 58_317\nprint(f"{n:,}")', '`:,` adds thousands separators.'),
        ('Print each digit with the value of its place', '', 'for i, digit in enumerate(reversed(str(n))):\n    print(digit, "x", 10 ** i, "=", int(digit) * 10 ** i)', '`10 ** i` is the value of place i, counting from the right.'),
    ])),
    passign('Count the digits', '''
        Print how many digits the number 2 to the power 64 has (`2 ** 64`), using `len(str(...))`.
    ''', 'Prints 20', 'print(len(str(2 ** 64)))', ['m100.place-value'], ['Turn the number into text, then measure it.']),
], [('What is place value?', 'A digit is worth its face value times the value of its position: ×10 for each place to the left.')])

lesson(2, 'Negative numbers', 18, ['m100.negatives'], [
    teach('Direction, not just size', '''
        Negative numbers measure **below a reference point**: temperatures below 0 °C, overdrawn balances, positions behind a start line, a motor turning backwards.

        On a number line, numbers increase to the right. −8 is *smaller* than −3 because it lies further left.

        Two rules cover almost everything:

        - Subtracting a number is adding its opposite: 5 − (−3) = 5 + 3 = 8
        - Multiplying or dividing two numbers: **same signs give positive, different signs give negative**
    '''),
    pread('Signs in practice', [
        line('balance = 120', ''),
        line('balance -= 200', 'Spending more than you have.'),
        line('print(balance, balance < 0)', '', ('What is the balance?', ['−80', '80'], 0, '120 − 200 = −80.')),
        line('print(5 - (-3), -4 * -6, -12 / 3)', 'Subtracting a negative adds; same signs multiply to a positive.'),
    ]),
    teach('Absolute value and distance', '''
        The **absolute value** |x| is the distance from zero, ignoring direction: |−7| = 7.

        The **distance between two numbers** is |a − b|. From −4 °C to 9 °C the temperature rose |9 − (−4)| = 13 degrees.

        A quick check for any signed calculation: estimate the sign first. A negative times a positive is negative, so if your answer is positive, something went wrong.
    '''),
    pread('Distance between readings', [
        line('low, high = -4, 9', ''),
        line('print(abs(high - low), abs(low - high))', 'Distance is the same in either order.'),
        line('print(min(-8, -3), max(-8, -3))', '−8 is further left, so it is the minimum.'),
    ]),
    drill('Signed arithmetic', [
        P('−7 + 15', '-7+15', 'Start at −7 and move 15 right: you cross zero after 7 and have 8 left.'),
        P('6 − 14', '6-14', 'Take 6 to reach zero, 8 more to go: −8.'),
        P('−9 × −4', '-9*-4', 'Same signs: positive. 9 × 4 = 36.'),
        P('−56 ÷ 8', '-56/8', 'Different signs: negative. 56 ÷ 8 = 7.'),
        P('Temperature goes from −11 °C to 6 °C. How many degrees did it rise?', '6-(-11)', 'Distance = |6 − (−11)| = 17.'),
    ]),
    quiz(
        ('What is 3 − (−5)?', ['8', '−2'], 0, 'Subtracting −5 is adding 5.'),
        ('Which is smaller: −10 or −2?', ['−10', '−2'], 0, 'It is further left on the number line.'),
    ),
    typealong('Account ledger', '''
        ```
        ```
    ''', ['m100.negatives'], pwalks('', [
        ('Apply a list of signed transactions to a balance', 'Deposits are positive, payments negative.',
         'balance = 250\nfor amount in [-120, -180, 75, -40]:\n    balance += amount\n    print(f"{amount:+} -> {balance}")', '`:+` always shows the sign.'),
        ('Report whether the account is overdrawn and by how much', '', 'if balance < 0:\n    print("overdrawn by", abs(balance))', '`abs` gives the size of the shortfall.'),
    ])),
    passign('Biggest swing', '''
        Readings are `[-6, 4, -11, 9, -2]`. Print the distance between the lowest and highest reading.
    ''', 'Prints 20', 'readings = [-6, 4, -11, 9, -2]\nprint(abs(max(readings) - min(readings)))', ['m100.negatives'], ['max − min, then abs.']),
], [('Rule for multiplying signs?', 'Same signs → positive; different signs → negative.')])

lesson(3, 'Order of operations', 18, ['m100.order-ops'], [
    teach('One expression, one meaning', '''
        2 + 3 × 4 must mean the same thing to everyone, or engineering formulas and code would be ambiguous. The agreed order:

        1. **Parentheses** (innermost first)
        2. **Exponents** (powers and roots)
        3. **Multiplication and division**, left to right
        4. **Addition and subtraction**, left to right

        So 2 + 3 × 4 = 14, not 20. Python follows the same rules, with `**` for powers.

        When in doubt, add parentheses. They cost nothing and remove ambiguity for the next reader.
    '''),
    pread('Python obeys the same order', [
        line('print(2 + 3 * 4, (2 + 3) * 4)', '', ('What does `2 + 3 * 4` give?', ['14', '20'], 0, 'Multiplication first.')),
        line('print(100 / 10 / 2, 2 ** 3 ** 2)', 'Division goes left to right; powers go right to left: 3² = 9 first, then 2⁹.'),
        line('print(-3 ** 2, (-3) ** 2)', 'The power binds tighter than the minus sign.'),
    ]),
    teach('Reading formulas', '''
        Formulas are written with the order of operations in mind. Average speed over two legs:

        v = (d₁ + d₂) / (t₁ + t₂)

        The parentheses force the sums first. Without them, d₁ + d₂ / t₁ + t₂ would divide only d₂ by t₁, a classic bug in spreadsheets and code.

        When translating a formula into code, put a pair of parentheses around every numerator and denominator.
    '''),
    pread('A formula bug', [
        line('d1, d2, t1, t2 = 60, 90, 1, 2', 'Kilometres and hours.'),
        line('print((d1 + d2) / (t1 + t2))', 'Correct: total distance over total time.'),
        line('print(d1 + d2 / t1 + t2)', 'Missing parentheses: a very different number.', ('Which line is the real average speed?', ['The first', 'The second'], 0, '150 km in 3 h = 50 km/h.')),
    ]),
    drill('Order of operations', [
        P('8 + 2 × 5', '8+2*5', 'Multiply first: 2 × 5 = 10, then 8 + 10.'),
        P('(8 + 2) × 5', '(8+2)*5', 'Parentheses first: 10 × 5.'),
        P('48 ÷ 6 ÷ 2', '48/6/2', 'Left to right: 48 ÷ 6 = 8, then 8 ÷ 2.'),
        P('3 × 2³', '3*2**3', 'Exponent first: 2³ = 8, then × 3.'),
        P('20 − 4 × 3 + 6 ÷ 2', '20-4*3+6/2', '4 × 3 = 12 and 6 ÷ 2 = 3, then 20 − 12 + 3, left to right.'),
    ]),
    quiz(
        ('What is 10 − 2 × 3?', ['4', '24'], 0, 'Multiply first: 10 − 6.'),
        ('In Python, `2 ** 3 ** 2` equals...', ['512', '64'], 0, 'Powers group right to left: 2 ** 9.'),
    ),
    typealong('Average speed calculator', '''
        ```
        ```
    ''', ['m100.order-ops'], pwalks('', [
        ('Store two legs of a trip', '', 'legs = [(120, 1.5), (80, 2.5)]  # (km, hours)', ''),
        ('Total distance over total time, with parentheses', 'A mean of speeds would be wrong: the legs take different times.',
         'total_d = sum(d for d, t in legs)\ntotal_t = sum(t for d, t in legs)\nprint("average speed:", total_d / total_t, "km/h")', ''),
    ])),
    passign('Fix the formula', '''
        The cost per unit is (fixed + variable × units) ÷ units. Print it for fixed = 500, variable = 12, units = 50.
    ''', 'Prints 22.0', 'fixed, variable, units = 500, 12, 50\nprint((fixed + variable * units) / units)', ['m100.order-ops'], ['Parentheses around the whole numerator.']),
], [('Order of operations?', 'Parentheses, exponents, × and ÷ left to right, + and − left to right.')])
