# MATH100 Module 2: whole-number operations.
MOD[0] = 'm100-m02'

CONCEPTS.update({
    'm100.add-sub': 'fluent addition and subtraction',
    'm100.mul-div': 'multiplication and division strategies',
    'm100.divisibility': 'divisibility rules and remainders',
})

lesson(1, 'Adding and subtracting fluently', 18, ['m100.add-sub'], [
    teach('Work with the structure of numbers', '''
        Fluent calculation is not memorised tables: it is **breaking numbers into friendly parts**.

        - **Left to right**: 347 + 258 = 500 + 90 + 15 = 605. You keep the big part in mind first, which is also the part that matters most.
        - **Compensation**: 463 − 198 = 463 − 200 + 2 = 265. Round to a friendly number, then correct.
        - **Counting up**: 1,000 − 637: from 637 up to 700 is 63, then 300 more, so 363. This is how change is counted.

        Always check with a rough estimate: 347 + 258 ≈ 350 + 250 = 600.
    '''),
    pread('Three strategies, one answer', [
        line('print(300 + 200, 40 + 50, 7 + 8)', 'Left to right: hundreds, tens, ones.'),
        line('print(500 + 90 + 15, 347 + 258)', 'The parts recombine to the exact answer.'),
        line('print(463 - 200 + 2, 463 - 198)', 'Compensation: subtract 200, give 2 back.', ('Why add 2 back?', ['We subtracted 2 too many', 'To round'], 0, '200 is 2 more than 198.')),
    ]),
    teach('Checking with inverse operations', '''
        Subtraction undoes addition. If 605 − 258 = 347, then 347 + 258 = 605 is correct.

        Professionals use this constantly: reconcile a budget by adding the parts back up, verify a code result by reversing it.

        A second check is **casting out nines**: a number's digit sum (repeated until one digit) behaves like the number under + and ×. 347 → 14 → 5, 258 → 15 → 6; 5 + 6 = 11 → 2, and 605 → 11 → 2. Match.
    '''),
    pread('Digit-sum check', [
        line('def droot(n): return 1 + (n - 1) % 9 if n else 0', 'The repeated digit sum ("digital root") in one formula.'),
        line('print(droot(347), droot(258), droot(605))', ''),
        line('print(droot(droot(347) + droot(258)) == droot(605))', 'Matches, so the sum is probably right.'),
    ]),
    drill('Mental addition and subtraction', [
        P('476 + 389', '476+389', 'Left to right: 400 + 300 = 700, 70 + 80 = 150, 6 + 9 = 15. Total 865.'),
        P('1,248 + 597', '1248+597', 'Compensation: + 600 = 1,848, then − 3 = 1,845.'),
        P('802 − 397', '802-397', '802 − 400 = 402, then + 3 = 405.'),
        P('1,000 − 463', '1000-463', 'Count up: 463 → 500 is 37, → 1,000 is 500 more: 537.'),
        P('5,030 − 1,986', '5030-1986', '5,030 − 2,000 = 3,030, then + 14 = 3,044.'),
    ]),
    quiz(
        ('A quick way to compute 724 − 299?', ['724 − 300 + 1', '724 − 300 − 1'], 0, '299 is 1 less than 300, so give 1 back.'),
        ('How do you check 605 − 258 = 347?', ['347 + 258 = 605', '605 + 258'], 0, 'Addition undoes subtraction.'),
    ),
    typealong('Budget reconciliation', '''
        ```
        ```
    ''', ['m100.add-sub'], pwalks('', [
        ('Monthly costs and a stated total', '', 'costs = {"rent": 1450, "power": 186, "internet": 75, "parts": 398}\nstated_total = 2109\nprint(sum(costs.values()))', ''),
        ('Check the stated total and report the difference', 'Reconciling means adding the parts back up.',
         'diff = stated_total - sum(costs.values())\nprint("matches" if diff == 0 else f"off by {diff}")', ''),
    ])),
    passign('Change to give', '''
        A part costs 637 and the customer pays 1,000. Print the change.
    ''', 'Prints 363', 'print(1000 - 637)', ['m100.add-sub'], ['Count up from 637 if doing it by hand.']),
], [('What is compensation?', 'Round one number to a friendly value, compute, then correct for the rounding.')])

lesson(2, 'Multiplying and dividing', 20, ['m100.mul-div'], [
    teach('Multiplication is area', '''
        34 × 26 is the area of a 34 by 26 rectangle. Split each side into tens and ones and you get four smaller rectangles:

        30×20 + 30×6 + 4×20 + 4×6 = 600 + 180 + 80 + 24 = 884.

        This is the **distributive law**: a × (b + c) = a×b + a×c. Every multiplication method, including long multiplication and the way CPUs multiply, is a version of it.

        Useful shortcuts: ×5 is ×10 ÷ 2; ×25 is ×100 ÷ 4; ×9 is ×10 minus once.
    '''),
    pread('The area model', [
        line('print(30 * 20, 30 * 6, 4 * 20, 4 * 6)', 'The four partial products.'),
        line('print(600 + 180 + 80 + 24, 34 * 26)', ''),
        line('print(48 * 25, 48 * 100 // 4)', '×25 = ×100 then ÷4.', ('Same result?', ['Yes', 'No'], 0, '25 is a quarter of 100.')),
    ]),
    teach('Division is sharing or grouping', '''
        924 ÷ 7 asks "how many 7s fit in 924?". Take out big, easy chunks:

        - 7 × 100 = 700, leaving 224
        - 7 × 30 = 210, leaving 14
        - 7 × 2 = 14, leaving 0

        So 924 ÷ 7 = 132. When it doesn't divide evenly, the leftover is the **remainder**: 47 ÷ 5 = 9 remainder 2. In code, `//` gives the whole-number quotient and `%` the remainder.
    '''),
    pread('Quotient and remainder', [
        line('print(924 // 7, 924 % 7)', ''),
        line('print(47 // 5, 47 % 5, divmod(47, 5))', '`divmod` returns both at once.'),
        line('print(5 * (47 // 5) + 47 % 5)', 'Divisor × quotient + remainder rebuilds the number.'),
    ]),
    drill('Mental multiplication and division', [
        P('34 × 26', '34*26', 'Area model: 600 + 180 + 80 + 24 = 884.'),
        P('48 × 25', '48*25', '48 × 100 = 4,800, ÷ 4 = 1,200.'),
        P('17 × 9', '17*9', '17 × 10 − 17 = 170 − 17 = 153.'),
        P('924 ÷ 7', '924/7', 'Chunks: 700 (100×), 210 (30×), 14 (2×): 132.'),
        P('A 1,500-byte packet is split into 64-byte cells. How many full cells?', '1500//64', '64 × 20 = 1,280, 64 × 3 = 192, total 1,472 for 23 cells; 28 bytes left over.'),
    ]),
    quiz(
        ('Which law lets you split 34 × 26 into four products?', ['The distributive law', 'The commutative law'], 0, ''),
        ('47 % 5 in Python is...', ['2', '9'], 0, '47 = 5 × 9 + 2.'),
    ),
    typealong('Packing calculator', '''
        ```
        ```
    ''', ['m100.mul-div'], pwalks('', [
        ('How many boxes of 24 for 1,000 parts?', 'Full boxes are the quotient; the partly filled box holds the remainder.',
         'parts, per_box = 1000, 24\nfull, left = divmod(parts, per_box)\nprint(full, "full boxes,", left, "left over")', ''),
        ('Boxes needed in total (round up when anything is left)', '', 'boxes = full + (1 if left else 0)\nprint("boxes needed:", boxes)', 'This is ceiling division.'),
    ])),
    passign('Ceiling division', '''
        Print how many 64 GB drives are needed to store 1,000 GB, using `-(-a // b)` (ceiling division).
    ''', 'Prints 16', 'print(-(-1000 // 64))', ['m100.mul-div'], ['1000 ÷ 64 = 15.6, so 16 drives.']),
], [('What do // and % give?', 'The whole-number quotient and the remainder.')])

lesson(3, 'Divisibility', 15, ['m100.divisibility'], [
    teach('Spotting factors instantly', '''
        Divisibility rules let you check factors without dividing:

        - **2**: last digit even
        - **3**: digit sum divisible by 3 (1+2+6 = 9, so 126 works)
        - **4**: last two digits divisible by 4
        - **5**: ends in 0 or 5
        - **9**: digit sum divisible by 9
        - **10**: ends in 0

        They work because 10 leaves remainder 1 when divided by 3 or 9, so only the digits matter. You'll use them to simplify fractions and to factorise quickly.
    '''),
    pread('Testing the rules', [
        line('n = 7_452', ''),
        line('print(sum(int(d) for d in str(n)), n % 3 == 0, n % 9 == 0)', 'Digit sum 18: divisible by 3 and by 9.'),
        line('print(int(str(n)[-2:]) % 4 == 0, n % 4 == 0)', 'Last two digits 52 → divisible by 4.', ('Is 7,452 divisible by 4?', ['Yes', 'No'], 0, '52 = 4 × 13.')),
    ]),
    teach('Remainders as clock arithmetic', '''
        Remainders repeat in cycles, like a clock. 100 hours from 9:00 lands at the same time as 100 % 24 = 4 hours from 9:00: 13:00.

        Software uses this everywhere: wrapping an index around a circular buffer, finding the day of the week, distributing items across servers (`id % servers`).
    '''),
    pread('Wrapping around', [
        line('print((9 + 100) % 24)', 'Hour of day, 100 hours after 9:00.'),
        line('servers = 4', ''),
        line('print([order_id % servers for order_id in range(100, 106)])', 'Orders spread evenly across 4 servers.'),
    ]),
    drill('Divisibility', [
        P('Is 4,815 divisible by 9? (1 = yes, 0 = no)', '1 if 4815 % 9 == 0 else 0', 'Digit sum 4+8+1+5 = 18, divisible by 9: yes.'),
        P('Remainder of 1,000 ÷ 7', '1000 % 7', '7 × 142 = 994, remainder 6.'),
        P('What day number (0 = Monday) is 45 days after a Monday?', '45 % 7', '45 = 6 weeks + 3 days: Thursday, day 3.'),
        P('Smallest number to add to 7,451 to make it divisible by 3', '(3 - 7451 % 3) % 3', 'Digit sum 17; the next multiple of 3 is 18, so add 1.'),
    ]),
    quiz(
        ('A number is divisible by 3 when...', ['its digit sum is divisible by 3', 'it ends in 3'], 0, ''),
        ('What is 26 % 24?', ['2', '1'], 0, ''),
    ),
    typealong('Divisibility report', '''
        ```
        ```
    ''', ['m100.divisibility'], pwalks('', [
        ('Pick a number and its digit sum', '', 'n = 31_416\ndigits = sum(int(d) for d in str(n))\nprint("digit sum", digits)', ''),
        ('Report which of 2, 3, 4, 5, 9 divide it', '', 'for k in (2, 3, 4, 5, 9):\n    print(k, n % k == 0)', ''),
    ])),
    passign('Next multiple', '''
        Print the smallest multiple of 8 that is at least 1,001.
    ''', 'Prints 1008', 'n, k = 1001, 8\nprint(n + (-n) % k)', ['m100.divisibility'], ['`(-n) % k` is how far n is below the next multiple.']),
], [('Why does the digit-sum rule work for 9?', 'Every power of 10 leaves remainder 1 when divided by 9, so only the digits count.')])
