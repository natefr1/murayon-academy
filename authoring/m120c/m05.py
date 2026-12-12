# MATH120 Module 5: translating problems.
MOD[0] = 'm120-m05'

CONCEPTS.update({
    'm120.words-to-math': 'translating words into expressions',
    'm120.setup': 'setting up equations from problems',
    'm120.verify': 'verifying answers against the problem',
})

lesson(1, 'Words to expressions', 15, ['m120.words-to-math'], [
    teach('A small dictionary', '''
        - "more than", "increased by", "total" → +
        - "less than", "decreased by", "difference" → −
        - "of", "times", "product", "per" (with a count) → ×
        - "per", "ratio", "quotient", "out of" → ÷
        - "is", "equals", "results in" → =

        Order traps: "5 less than x" is **x − 5**, not 5 − x. "The ratio of a to b" is a/b.

        Start every problem by naming the unknown: "let n be the number of units".
    '''),
    pread('Translations as functions', [
        line('five_less_than = lambda x: x - 5', ''),
        line('twice_more_than_three = lambda x: 2 * x + 3', '"three more than twice x"'),
        line('print(five_less_than(12), twice_more_than_three(12))', ''),
    ]),
    teach('Units guide the translation', '''
        "A plan costs $15 per month plus a $40 setup fee." Cost (dollars) = 15 × months + 40. The units tell you 15 multiplies months: dollars/month × months = dollars.

        If the units of your expression don't come out as the quantity you want, the translation is wrong.
    '''),
    pread('Cost model', [
        line('cost = lambda months: 15 * months + 40', ''),
        line('print([cost(m) for m in (1, 6, 12)])', ''),
    ]),
    drill('Translation', [
        P('"5 less than x" at x = 12', '12-5', 'x − 5.'),
        P('"Three more than twice a number" for the number 9', '2*9+3', '2n + 3.'),
        P('$15 per month plus $40 setup. Cost for 12 months?', '15*12+40', '180 + 40.', unit='$'),
        P('"The ratio of 18 to the sum of 4 and 2"', '18/(4+2)', '18/(4 + 2).'),
    ]),
    quiz(
        ('"7 less than y" is...', ['y − 7', '7 − y'], 0, ''),
        ('"x per y" usually means...', ['x ÷ y', 'x × y'], 0, ''),
    ),
    typealong('Phrase translator', '''
        ```
        ```
    ''', ['m120.words-to-math'], pwalks('', [
        ('Translations stored as (phrase, function)', '', 'phrases = [\n    ("5 less than x", lambda x: x - 5),\n    ("half of x, plus 4", lambda x: x / 2 + 4),\n    ("the square of 3 more than x", lambda x: (x + 3) ** 2),\n]', ''),
        ('Evaluate each phrase at x = 6', '', 'for text, f in phrases:\n    print(f"{text}: {f(6):g}")', ''),
    ])),
    passign('Plan cost', '''
        A plan costs 25 per month plus 60 setup. Print the cost of 9 months.
    ''', 'Prints 285', 'print(25 * 9 + 60)', ['m120.words-to-math'], ['rate × months + fee.']),
], [('"5 less than x"?', 'x − 5 (the order trap).')])

lesson(2, 'Setting up equations', 18, ['m120.setup'], [
    teach('A method for word problems', '''
        1. **Name the unknown** with units: "let h be hours worked"
        2. **Write the relationship** in words, then symbols
        3. **Solve**
        4. **Answer the question asked**, with units

        "A technician charges $45 call-out plus $60/hour. The bill was $285. How long?"
        45 + 60h = 285 → 60h = 240 → **h = 4 hours**.
    '''),
    pread('The four steps in code', [
        line('fee, rate, bill = 45, 60, 285', 'Step 1-2: 45 + 60h = 285.'),
        line('h = (bill - fee) / rate', 'Step 3.'),
        line('print(h, "hours")', 'Step 4, with units.'),
    ]),
    teach('Two unknowns, one relation', '''
        "Two parts weigh 13 kg together; one is 3 kg heavier." Let the lighter be w: w + (w + 3) = 13 → 2w = 10 → w = 5, so the parts are **5 kg and 8 kg**.

        Express every unknown in terms of **one** variable when you can.
    '''),
    pread('One variable, two quantities', [
        line('w = (13 - 3) / 2', ''),
        line('print(w, w + 3, w + (w + 3))', ''),
    ]),
    drill('Setting up', [
        P('$45 call-out plus $60/h, bill $285. Hours?', 4, '45 + 60h = 285.', unit='h'),
        P('Two parts total 13 kg; one is 3 kg heavier. Lighter part?', 5, 'w + w + 3 = 13.', unit='kg'),
        P('A rectangle is 4 m longer than wide, perimeter 40 m. Width?', 8, '2(w + w + 4) = 40 → 4w = 32.', unit='m'),
        P('Three consecutive integers sum to 72. The largest?', 25, 'n + n+1 + n+2 = 72 → n = 23.'),
    ]),
    quiz(
        ('First step in a word problem?', ['Name the unknown with units', 'Start calculating'], 0, ''),
        ('One part is 3 kg heavier than w. Its weight is...', ['w + 3', '3w'], 0, ''),
    ),
    typealong('Billing solver', '''
        ```
        ```
    ''', ['m120.setup', 'm120.two-step'], pwalks('', [
        ('A function solving fee + rate·h = bill', '', 'def hours(fee, rate, bill):\n    return (bill - fee) / rate', ''),
        ('Solve several bills and check each', '', 'for fee, rate, bill in [(45, 60, 285), (30, 75, 255), (0, 50, 175)]:\n    h = hours(fee, rate, bill)\n    print(f"{h:g} h", fee + rate * h == bill)', ''),
    ])),
    passign('Consecutive integers', '''
        Find n such that n + (n + 1) + (n + 2) = 147 and print n.
    ''', 'Prints 48', 'print((147 - 3) // 3)', ['m120.setup'], ['3n + 3 = 147.']),
], [('Four steps for word problems?', 'Name unknowns, write the relation, solve, answer the question with units.')])

lesson(3, 'Verifying answers', 12, ['m120.verify'], [
    teach('Check against the problem, not your equation', '''
        Substituting into **your** equation only checks the algebra. If the equation was set up wrong, the check passes anyway.

        Check against the **original words**: "Two parts total 13 kg and one is 3 kg heavier." 5 + 8 = 13 ✓ and 8 − 5 = 3 ✓.

        Also ask: is the answer **reasonable**? A negative length, 26 hours in a day, or a part heavier than the total means a setup error.
    '''),
    pread('Checking against each stated fact', [
        line('lighter, heavier = 5, 8', ''),
        line('facts = [lighter + heavier == 13, heavier - lighter == 3, lighter > 0]', ''),
        line('print(facts, all(facts))', ''),
    ]),
    teach('Reasonableness ranges', '''
        Before solving, write a range you'd believe: "the call took between 1 and 8 hours". An answer outside it gets a second look.

        This is the same habit as estimating before calculating, applied to setup.
    '''),
    pread('A plausibility check', [
        line('answer_hours = (285 - 45) / 60', ''),
        line('print(answer_hours, 1 <= answer_hours <= 8)', ''),
    ]),
    drill('Verification', [
        P('Someone claims 6 h for "$45 + $60/h = $285". The bill that 6 h would actually give?', '45+60*6', '45 + 360 = 405 ≠ 285: wrong.', unit='$'),
        P('A width of 8 m and length 12 m: perimeter?', '2*(8+12)', 'Should be 40 m if the answer was right.', unit='m'),
        P('Consecutive integers 23, 24, 25: sum?', '23+24+25', '72 ✓.'),
    ]),
    quiz(
        ('Substituting into your own equation checks...', ['only the algebra', 'the whole setup'], 0, ''),
        ('A computed length of −3 m means...', ['a setup error', 'the answer is 3 m'], 0, ''),
    ),
    typealong('Answer checker', '''
        ```
        ```
    ''', ['m120.verify', 'm120.setup'], pwalks('', [
        ('Facts from a problem as checks on a candidate answer', '', 'def checks(width):\n    length = width + 4\n    return {"perimeter is 40": 2 * (width + length) == 40, "positive": width > 0}', ''),
        ('Test a correct and an incorrect candidate', '', 'for w in (8, 9):\n    print(w, checks(w))', ''),
    ])),
    passign('All facts hold', '''
        For parts 5 kg and 8 kg, print whether all of: total is 13, difference is 3, both positive.
    ''', 'Prints True', 'a, b = 5, 8\nprint(all([a + b == 13, b - a == 3, a > 0, b > 0]))', ['m120.verify'], ['Combine the checks with all().']),
], [('Why check against the original problem?', 'Your equation might be set up wrong; only the original facts catch that.')])
