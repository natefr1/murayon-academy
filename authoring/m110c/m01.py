# MATH110 Module 1: mental addition and subtraction.
MOD[0] = 'm110-m01'

CONCEPTS.update({
    'm110.decompose': 'decomposition and left-to-right addition',
    'm110.compensate': 'compensation',
    'm110.complements': 'complements and counting up',
})

lesson(1, 'Decomposition: adding left to right', 15, ['m110.decompose'], [
    teach('Why mental calculation still matters', '''
        A calculator gives exact answers; mental calculation gives you **judgement**. Engineers estimate loads before running a simulation, traders check a P&L before trusting a spreadsheet, programmers notice when an output is ten times too big.

        The core skill is **decomposition**: split numbers by place value and work from the **largest place first**.

        658 + 274: 600 + 200 = 800, 50 + 70 = 120 → 920, 8 + 4 = 12 → **932**.

        Left to right keeps the most important part of the answer in mind first. If you're interrupted, you still know it's "about 900".
    '''),
    pread('Left to right, one place at a time', [
        line('a, b = 658, 274', ''),
        line('total = 0', ''),
        line('for place in (100, 10, 1):', 'Hundreds, then tens, then ones.'),
        line('    part = (a // place % 10 + b // place % 10) * place', 'The two digits in this place, times the place value.'),
        line('    total += part', ''),
        line('    print(place, part, total)', 'The running total is always a usable estimate.'),
    ]),
    teach('Holding numbers in working memory', '''
        Working memory holds roughly four chunks. Make each chunk count:

        - **Say the running total**, not the pieces: "800… 920… 932"
        - **Round partial results** you don't need exactly yet
        - Work **one place at a time**, so you never hold two multi-digit numbers at once

        For long column sums (a list of prices), add pairs that make tens first: 7 + 3, 6 + 4.
    '''),
    pread('Pairing to make tens', [
        line('prices = [17, 43, 26, 34, 58, 12]', ''),
        line('pairs = [(17, 43), (26, 34), (58, 12)]', 'Ones digits 7+3, 6+4, 8+2 all make 10.'),
        line('print([a + b for a, b in pairs], sum(prices))', 'Three round numbers: 60 + 60 + 70 = 190.'),
    ]),
    drill('Left-to-right addition', [
        P('658 + 274', '658+274', '800, 920, 932.'),
        P('3,481 + 2,736', '3481+2736', '5,000 → 6,100 (400+700) → 6,210 (80+30) → 6,217.'),
        P('47 + 38 + 53 + 62', '47+38+53+62', 'Pair 47 + 53 = 100 and 38 + 62 = 100: 200.'),
        P('1.75 + 2.6 + 0.85', '1.75+2.6+0.85', 'Pair 1.75 + 0.85 = 2.6, then + 2.6 = 5.2.'),
        P('Line items 129, 84, 271 and 16. Total?', '129+84+271+16', 'Pair 129 + 271 = 400 and 84 + 16 = 100: 500.'),
    ]),
    quiz(
        ('Why add the largest place first?', ['The running total is always a useful estimate', 'It is the only correct order'], 0, ''),
        ('47 + 38 + 53 + 62: the fastest pairing is...', ['47 + 53 and 38 + 62', '47 + 38 and 53 + 62'], 0, 'Both pairs make 100.'),
    ),
    typealong('Decomposition trace', '''
        ```
        ```
    ''', ['m110.decompose'], pwalks('', [
        ('A function that adds left to right and prints the running total', '', 'def add_ltr(a, b):\n    total = 0\n    for place in (1000, 100, 10, 1):\n        total += (a // place % 10 + b // place % 10) * place\n        print(" ", total)\n    return total', ''),
        ('Trace one sum and check it against Python', '', 'print(add_ltr(3481, 2736) == 3481 + 2736)', ''),
    ])),
    passign('Pairs to ten', '''
        From `prices = [17, 43, 26, 34, 58, 12]`, print the number of index pairs (i < j) whose ones digits add to exactly 10.
    ''', 'Prints 3', 'prices = [17, 43, 26, 34, 58, 12]\ncount = 0\nfor i in range(len(prices)):\n    for j in range(i + 1, len(prices)):\n        if prices[i] % 10 + prices[j] % 10 == 10:\n            count += 1\nprint(count)', ['m110.decompose'], ['`% 10` gives the ones digit.']),
], [('Decomposition?', 'Split by place value and add the largest places first, saying the running total.')])

lesson(2, 'Compensation', 15, ['m110.compensate'], [
    teach('Round, then correct', '''
        Many numbers sit just below a round one. Use that:

        - **Adding**: 467 + 298 = 467 + 300 − 2 = **765**
        - **Subtracting**: 812 − 396 = 812 − 400 + 4 = **416**

        The direction of the correction is the part people get wrong. Ask: "did I add/subtract too much or too little?" Subtracting 400 instead of 396 took away 4 too many, so give 4 back.

        Compensation works anywhere: $19.99 × 3 = $60 − 3¢ = $59.97.
    '''),
    pread('Too much or too little?', [
        line('print(467 + 300 - 2, 467 + 298)', 'Added 2 too many, take 2 away.'),
        line('print(812 - 400 + 4, 812 - 396)', 'Subtracted 4 too many, give 4 back.'),
        line('print(round(20 * 3 - 0.01 * 3, 2), round(19.99 * 3, 2))', 'Compensation with prices.'),
    ]),
    teach('Same-difference subtraction', '''
        Shifting **both** numbers by the same amount keeps their difference:

        503 − 287 = 516 − 300 = **216** (add 13 to both)

        This turns awkward borrowing into subtracting a round number. It's the same reason a temperature difference is the same in °C and K.
    '''),
    pread('Shifting both numbers', [
        line('a, b = 503, 287', ''),
        line('shift = 300 - b', 'Make b round.'),
        line('print(shift, (a + shift) - (b + shift), a - b)', ''),
    ]),
    drill('Compensation', [
        P('467 + 298', '467+298', '467 + 300 = 767, minus 2 = 765.'),
        P('812 − 396', '812-396', '812 − 400 = 412, plus 4 = 416.'),
        P('503 − 287', '503-287', 'Add 13 to both: 516 − 300 = 216.'),
        P('2,350 + 1,997', '2350+1997', '+ 2,000 = 4,350, − 3 = 4,347.'),
        P('$49.95 × 4', '49.95*4', '$200 − 4 × 5¢ = $199.80.'),
    ]),
    quiz(
        ('812 − 396 via 812 − 400. Then...', ['add 4', 'subtract 4'], 0, 'You subtracted 4 too many.'),
        ('Adding the same number to both parts of a subtraction...', ['keeps the difference', 'doubles it'], 0, ''),
    ),
    typealong('Compensation helper', '''
        ```
        ```
    ''', ['m110.compensate'], pwalks('', [
        ('A function that finds the nearest round hundred and the correction', '', 'def compensate(a, b):\n    rounded = round(b, -2)\n    fix = rounded - b\n    return rounded, fix', ''),
        ('Show the mental steps for a few subtractions', '', 'for a, b in [(812, 396), (1503, 698), (950, 412)]:\n    r, fix = compensate(a, b)\n    print(f"{a} - {b} = {a} - {r} + {fix} = {a - r + fix}")', ''),
    ])),
    passign('Same difference', '''
        Print `503 - 287` computed as `(503 + 13) - (287 + 13)`.
    ''', 'Prints 216', 'print((503 + 13) - (287 + 13))', ['m110.compensate'], ['Shift both by 13.']),
], [('Compensation rule?', 'Round one number, calculate, then correct by the amount you rounded, in the right direction.')])

lesson(3, 'Complements and counting up', 15, ['m110.complements'], [
    teach('Making change in your head', '''
        The **complement** of a number is what it needs to reach a round target. To 100: 37 → 63. To 1,000: 384 → 616.

        Rule for 1,000: each digit to **9**, the last non-zero digit to **10**. 384 → 6, 1, 6 → 616.

        **Counting up** solves subtraction as "how far from b to a?": 1,000 − 384: 384 → 400 (16), → 1,000 (600): 616. Cashiers do this, and it rarely needs borrowing.
    '''),
    pread('The all-from-9, last-from-10 rule', [
        line('def complement(n, target=1000):', ''),
        line('    return target - n', ''),
        line('print(complement(384), complement(57, 100), complement(2_750, 10_000))', ''),
        line('print(9 - 3, 9 - 8, 10 - 4)', 'Digit by digit for 384: 6, 1, 6.'),
    ]),
    teach('Counting up across hours and money', '''
        Counting up shines with irregular bases like time. From 08:47 to 13:15:

        08:47 → 09:00 is 13 min, → 13:00 is 4 h, → 13:15 is 15 min. Total **4 h 28 min**.

        Break the gap at friendly landmarks, then add the pieces.
    '''),
    pread('Time differences by counting up', [
        line('start, end = 8 * 60 + 47, 13 * 60 + 15', 'Minutes since midnight.'),
        line('gap = end - start', ''),
        line('print(divmod(gap, 60))', 'Hours and minutes.', ('What is the gap?', ['4 h 28 min', '5 h 32 min'], 0, '')),
    ]),
    drill('Complements', [
        P('1,000 − 384', '1000-384', '9−3, 9−8, 10−4: 616.'),
        P('100 − 57', '100-57', '9−5, 10−7: 43.'),
        P('10,000 − 2,750', '10000-2750', 'Count up: 2,750 → 3,000 (250), → 10,000 (7,000): 7,250.'),
        P('Minutes from 08:47 to 13:15', '13*60+15-(8*60+47)', '13 + 240 + 15 = 268 minutes (4 h 28 min).', unit='min'),
        P('Change from $50 for $17.35', '50-17.35', '17.35 → 18 (0.65) → 50 (32): $32.65.', unit='$'),
    ]),
    quiz(
        ('Complement of 472 to 1,000?', ['528', '638'], 0, '9−4, 9−7, 10−2.'),
        ('Counting up is subtraction done as...', ['distance from the smaller to the larger number', 'adding the numbers'], 0, ''),
    ),
    typealong('Shift timer', '''
        ```
        ```
    ''', ['m110.complements'], pwalks('', [
        ('Convert hh:mm strings to minutes', '', 'def minutes(t):\n    h, m = map(int, t.split(":"))\n    return h * 60 + m', ''),
        ('Print the length of each shift as hours and minutes', '', 'for a, b in [("08:47", "13:15"), ("22:10", "23:55")]:\n    h, m = divmod(minutes(b) - minutes(a), 60)\n    print(f"{a}-{b}: {h} h {m} min")', ''),
    ])),
    passign('Overnight shift', '''
        Print the length in minutes of a shift from 22:30 to 06:15 the next morning.
    ''', 'Prints 465', 'start, end = 22 * 60 + 30, 6 * 60 + 15\nprint((end - start) % (24 * 60))', ['m110.complements'], ['Wrap around midnight with % 1440.']),
], [('Complement to 1,000?', 'Each digit from 9, the last non-zero digit from 10.')])
