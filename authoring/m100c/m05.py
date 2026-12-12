# MATH100 Module 5: decimals and percentages.
MOD[0] = 'm100-m05'

CONCEPTS.update({
    'm100.decimals': 'decimal arithmetic',
    'm100.percent': 'percentages',
    'm100.pct-change': 'percentage change and compounding',
})

lesson(1, 'Decimals', 18, ['m100.decimals'], [
    teach('Decimals are fractions over powers of ten', '''
        0.375 = 375/1000 = 3/8. Decimals are just fractions whose denominator is 10, 100, 1000…

        - **Add/subtract**: line up the decimal points
        - **Multiply**: multiply as whole numbers, then place the point so the answer has as many decimal places as both factors together: 0.3 × 0.04 = 0.012 (1 + 2 = 3 places)
        - **Divide**: shift both numbers until the divisor is whole: 4.5 ÷ 0.15 = 450 ÷ 15 = 30

        Estimate first: 0.3 × 0.04 is "a third of four hundredths", so about 0.01.
    '''),
    pread('Placing the decimal point', [
        line('print(3 * 4, 0.3 * 0.04)', 'Digits from the whole-number product; 3 decimal places in total.'),
        line('print(450 / 15, 4.5 / 0.15)', 'Shifting both by the same power of ten keeps the quotient.'),
        line('print(round(0.1 + 0.2, 10))', 'Computers store most decimals in binary, so 0.1 + 0.2 is very slightly off. Round when you display.'),
    ]),
    teach('Floating-point and money', '''
        Binary floating point can't represent 0.1 exactly, so `0.1 + 0.2 == 0.3` is **false** in almost every language. This is not a Python bug; it's how hardware stores numbers.

        For money or anything that must be exact, use **integer cents** or Python's `Decimal`. For measurements, compare with a tolerance: `abs(a - b) < 1e-9`.
    '''),
    pread('Exact decimal money', [
        line('from decimal import Decimal', ''),
        line('print(0.1 + 0.2 == 0.3, Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))', ''),
        line('cents = 1999 * 3', 'Three items at $19.99, in cents.'),
        line('print(cents / 100)', ''),
    ]),
    drill('Decimal arithmetic', [
        P('2.75 + 0.6', '2.75+0.6', 'Line up: 2.75 + 0.60 = 3.35.'),
        P('0.25 × 0.8', '0.25*0.8', '25 × 8 = 200, three decimal places: 0.200.'),
        P('1.2 × 3.5', '1.2*3.5', '12 × 35 = 420, two places: 4.20.'),
        P('7.2 ÷ 0.09', '7.2/0.09', 'Shift two places: 720 ÷ 9 = 80.'),
        P('0.375 as a fraction: what is the denominator in lowest terms?', 8, '375/1000, ÷125 → 3/8.'),
    ]),
    quiz(
        ('0.2 × 0.3 = ?', ['0.06', '0.6'], 0, '2 × 3 = 6, two decimal places.'),
        ('Best way to store money in code?', ['Integer cents or Decimal', 'Floats'], 0, ''),
    ),
    typealong('Invoice totaller', '''
        ```
        ```
    ''', ['m100.decimals'], pwalks('', [
        ('Line items in integer cents', 'Integers keep money exact.', 'items = [("brake pads", 4599, 2), ("rotor", 8950, 2), ("fluid", 1299, 1)]\nprint(len(items), "lines")', ''),
        ('Total in cents, printed as dollars with two decimals', '', 'total = sum(price * qty for name, price, qty in items)\nprint(f"total ${total / 100:.2f}")', '`:.2f` shows two decimal places.'),
    ])),
    passign('Tolerance compare', '''
        Print whether `0.1 * 3` and `0.3` are equal within `1e-9` using `abs(a - b) < 1e-9`.
    ''', 'Prints True', 'print(abs(0.1 * 3 - 0.3) < 1e-9)', ['m100.decimals'], ['Compare the difference to a small tolerance.']),
], [('Why is 0.1 + 0.2 != 0.3 in code?', 'Binary floating point cannot represent 0.1 exactly; compare with a tolerance or use exact types.')])

lesson(2, 'Percentages', 18, ['m100.percent'], [
    teach('Per hundred', '''
        Percent means **per hundred**: 17% = 17/100 = 0.17.

        "17% of 240" is 0.17 × 240. To do it mentally, build it from easy pieces:

        - 10% = 24 (divide by 10)
        - 5% = 12 (half of 10%)
        - 1% = 2.4, so 2% = 4.8
        - 17% = 24 + 12 + 4.8 = **40.8**

        A useful trick: **x% of y = y% of x**. 8% of 25 is 25% of 8 = 2.
    '''),
    pread('Building a percentage', [
        line('base = 240', ''),
        line('ten, five, one = base / 10, base / 20, base / 100', ''),
        line('print(ten + five + 2 * one, 0.17 * base)', 'The pieces add to the direct calculation.'),
        line('print(0.08 * 25, 0.25 * 8)', 'x% of y = y% of x.'),
    ]),
    teach('Finding the percent and the whole', '''
        Every percentage problem is **part = rate × whole**. Rearrange for whichever is unknown:

        - rate = part ÷ whole: 45 defective out of 1,500 is 45/1500 = 3%
        - whole = part ÷ rate: if 30 is 12% of a budget, the budget is 30 ÷ 0.12 = 250

        Write the equation first; the arithmetic is then routine.
    '''),
    pread('Three forms of one equation', [
        line('part, rate, whole = 45, None, 1500', ''),
        line('print(part / whole * 100, "%")', 'Rate from part and whole.'),
        line('print(30 / 0.12)', 'Whole from part and rate.', ('If 30 is 12% of a budget, the budget is...', ['250', '3.6'], 0, '30 ÷ 0.12.')),
    ]),
    drill('Percentages', [
        P('17% of 240', '0.17*240', '10% = 24, 5% = 12, 2% = 4.8: total 40.8.'),
        P('35% of 80', '0.35*80', '10% = 8, so 30% = 24, plus 5% = 4: 28.'),
        P('4% of 75', '0.04*75', 'Swap: 75% of 4 = 3.'),
        P('18 out of 240 is what percent?', '18/240*100', '18/240 = 3/40 = 7.5/100: 7.5%.', unit='%'),
        P('42 is 15% of what number?', '42/0.15', '42 ÷ 0.15 = 4200 ÷ 15 = 280.'),
    ]),
    quiz(
        ('8% of 50 equals...', ['50% of 8 = 4', '0.4'], 0, ''),
        ('The general equation is...', ['part = rate × whole', 'whole = part × rate'], 0, ''),
    ),
    typealong('Defect rate report', '''
        ```
        ```
    ''', ['m100.percent'], pwalks('', [
        ('Batches with defects and totals', '', 'batches = {"A": (12, 800), "B": (45, 1500), "C": (3, 400)}\nprint(len(batches), "batches")', ''),
        ('Print each batch\'s defect rate to one decimal place, and flag any over 2%', '', 'for name, (bad, total) in batches.items():\n    rate = bad / total * 100\n    print(f"{name}: {rate:.1f}%", "CHECK" if rate > 2 else "")', ''),
    ])),
    passign('Tip calculator', '''
        Print 18% of a 64.50 bill, rounded to 2 decimals.
    ''', 'Prints 11.61', 'print(round(0.18 * 64.50, 2))', ['m100.percent'], ['0.18 × 64.50.']),
], [('Mental 17% of 240?', '10% + 5% + 2% = 24 + 12 + 4.8 = 40.8.')])

lesson(3, 'Percentage change and compounding', 20, ['m100.pct-change'], [
    teach('Change relative to where you started', '''
        **Percentage change = (new − old) ÷ old × 100**. Always divide by the **old** value.

        A part goes from $80 to $92: +12/80 = +15%.

        Changes **multiply**, they don't add. Up 20% then down 20% is 1.2 × 0.8 = 0.96: a 4% **loss**, not zero. To reverse a 20% drop you need +25% (1/0.8 = 1.25).

        This is why a portfolio that falls 50% needs a 100% gain to recover.
    '''),
    pread('Multipliers, not sums', [
        line('old, new = 80, 92', ''),
        line('print((new - old) / old * 100)', ''),
        line('print(round(1.2 * 0.8, 4), round(1 / 0.8, 4))', '', ('Does +20% then −20% return to the start?', ['No: it ends 4% lower', 'Yes'], 0, '1.2 × 0.8 = 0.96.')),
    ]),
    teach('Compound growth', '''
        Growing r% per period for n periods multiplies by **(1 + r)ⁿ**.

        $1,000 at 7% for 10 years: 1.07¹⁰ ≈ 1.967, about $1,967.

        **Rule of 72**: doubling time ≈ 72 ÷ r (with r in percent). At 7%, about 10.3 years. It works because ln 2 ≈ 0.693 and the approximation is tuned for typical rates.
    '''),
    pread('Compounding and the rule of 72', [
        line('print(round(1000 * 1.07 ** 10, 2))', ''),
        line('import math', ''),
        line('print(round(72 / 7, 2), round(math.log(2) / math.log(1.07), 2))', 'Rule of 72 versus the exact doubling time.'),
    ]),
    drill('Change and growth', [
        P('Price rises from 250 to 285. Percentage increase?', '(285-250)/250*100', '35/250 = 14/100: +14%.', unit='%'),
        P('After a 20% discount an item costs 64. Original price?', '64/0.8', '64 = 0.8 × original, so 64 ÷ 0.8 = 80.'),
        P('Up 10% then up 10% again: total percentage increase?', '(1.1*1.1-1)*100', '1.1 × 1.1 = 1.21: +21%, not +20%.', unit='%'),
        P('Roughly how many years to double at 9% per year?', '72/9', 'Rule of 72: 72 ÷ 9 = 8.', tol=0.5, unit='years'),
        P('A value falls 50%. What percentage gain restores it?', 100, 'From half back to whole is doubling: +100%.', unit='%'),
    ]),
    quiz(
        ('Percentage change divides by...', ['The old value', 'The new value'], 0, ''),
        ('+50% then −50% gives...', ['75% of the original', 'The original'], 0, '1.5 × 0.5 = 0.75.'),
    ),
    typealong('Growth projector', '''
        ```
        ```
    ''', ['m100.pct-change', 'm100.percent'], pwalks('', [
        ('Starting value, yearly rate and a loop over years', '', 'value, rate = 5000.0, 0.06\nfor year in range(1, 6):\n    value *= 1 + rate\n    print(year, round(value, 2))', 'Each year multiplies by 1.06.'),
        ('Compare with the closed formula', '', 'print("formula:", round(5000 * 1.06 ** 5, 2))', ''),
    ])),
    passign('Reverse a discount', '''
        A sale price of 150 is after a 25% discount. Print the original price.
    ''', 'Prints 200.0', 'print(150 / (1 - 0.25))', ['m100.pct-change'], ['Divide by the multiplier 0.75.']),
], [('Why does +20% then −20% lose money?', 'Changes multiply: 1.2 × 0.8 = 0.96.')])
