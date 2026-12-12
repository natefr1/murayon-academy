# MATH110 Module 2: mental multiplication.
MOD[0] = 'm110-m02'

CONCEPTS.update({
    'm110.mult-split': 'splitting factors and near-round multiplication',
    'm110.special': 'special factors: 5, 25, 9, 11, doubling and halving',
    'm110.squares': 'squares and the difference of squares',
})

lesson(1, 'Splitting factors', 18, ['m110.mult-split'], [
    teach('One hard product becomes two easy ones', '''
        Split one factor and multiply each part (the distributive law):

        - 7 × 68 = 7 × 70 − 7 × 2 = 490 − 14 = **476**
        - 23 × 14 = 23 × 10 + 23 × 4 = 230 + 92 = **322**

        Choose the split that makes **round numbers**, whether that means adding or subtracting. 7 × 68 is easier as 70 − 2 than as 60 + 8.

        For two 2-digit numbers, split the one that gives the friendlier partial products.
    '''),
    pread('Up or down to a round number', [
        line('print(7 * 70 - 7 * 2, 7 * 68)', ''),
        line('print(23 * 10 + 23 * 4, 23 * 14)', ''),
        line('print(36 * 50 - 36, 36 * 49)', '×49 is ×50 minus once.'),
    ]),
    teach('Factor to make it easier', '''
        Rearranging factors (commutative and associative laws) often removes the hard part:

        16 × 35 = 8 × 70 = **560** (halve one, double the other)
        4 × 13 × 25 = (4 × 25) × 13 = **1,300**

        Look for pairs that make 10, 100 or 1,000: 2 × 5, 4 × 25, 8 × 125.
    '''),
    pread('Regrouping', [
        line('print(16 * 35, 8 * 70, 4 * 70 * 2)', 'Halving and doubling.'),
        line('print(4 * 13 * 25, 4 * 25 * 13)', ''),
        line('print(8 * 125, 125 * 8 * 3, 125 * 24)', '8 × 125 = 1,000, so 125 × 24 = 1,000 × 3.'),
    ]),
    drill('Splitting', [
        P('7 × 68', '7*68', '7 × 70 − 7 × 2 = 490 − 14.'),
        P('23 × 14', '23*14', '230 + 92.'),
        P('36 × 49', '36*49', '36 × 50 = 1,800, minus 36 = 1,764.'),
        P('16 × 35', '16*35', 'Halve and double: 8 × 70 = 560.'),
        P('125 × 24', '125*24', '125 × 8 = 1,000, × 3 = 3,000.'),
    ]),
    quiz(
        ('Best split for 9 × 79?', ['9 × 80 − 9', '9 × 70 + 9 × 9'], 0, 'Round number, one small correction.'),
        ('16 × 35 equals...', ['8 × 70', '8 × 35'], 0, 'Halve one, double the other.'),
    ),
    typealong('Split finder', '''
        ```
        ```
    ''', ['m110.mult-split'], pwalks('', [
        ('Find the nearest multiple of 10 for the second factor and the correction', '', 'def plan(a, b):\n    r = round(b, -1)\n    return r, b - r', ''),
        ('Print the mental steps and check them', '', 'for a, b in [(7, 68), (36, 49), (12, 53)]:\n    r, d = plan(a, b)\n    print(f"{a} x {b} = {a} x {r} + {a} x {d} = {a * r + a * d}", a * r + a * d == a * b)', ''),
    ])),
    passign('Halve and double', '''
        Print `48 * 25` computed as `12 * 100` (halve 48 twice, double 25 twice).
    ''', 'Prints 1200', 'print(12 * 100)', ['m110.mult-split'], ['48 → 24 → 12, 25 → 50 → 100.']),
], [('Halve-and-double rule?', 'Halving one factor and doubling the other keeps the product.')])

lesson(2, 'Special factors', 15, ['m110.special'], [
    teach('Shortcuts worth memorising', '''
        - **× 5** = × 10 ÷ 2: 86 × 5 = 430
        - **× 25** = × 100 ÷ 4: 64 × 25 = 1,600
        - **× 9** = × 10 − once: 47 × 9 = 423
        - **× 11** (2-digit): write the digits apart and put their sum between: 53 × 11 = 5|8|3 = 583; if the sum is 10 or more, carry: 78 × 11 = 7|15|8 = 858
        - **× 1.5** = add half: 48 × 1.5 = 72

        Each works because the special factor is a simple fraction or near-neighbour of a power of 10.
    '''),
    pread('Why the shortcuts work', [
        line('print(86 * 10 // 2, 86 * 5)', '5 = 10 / 2.'),
        line('print(64 * 100 // 4, 64 * 25)', '25 = 100 / 4.'),
        line('print(47 * 10 - 47, 47 * 9)', '9 = 10 − 1.'),
    ]),
    teach('The × 11 pattern', '''
        53 × 11 = 53 × 10 + 53 = 530 + 53. The tens digit of the result collects **5 + 3**: that's why the digit sum goes in the middle.

        With a carry: 78 × 11 = 780 + 78 = 858: 7 + 8 = 15, so the 1 carries into the hundreds.
    '''),
    pread('× 11 by digits', [
        line('def times11(n):', ''),
        line('    tens, ones = divmod(n, 10)', ''),
        line('    return tens * 100 + (tens + ones) * 10 + ones', 'The middle digit is the sum; carrying happens automatically.'),
        line('print(times11(53), times11(78), 78 * 11)', ''),
    ]),
    drill('Special factors', [
        P('86 × 5', '86*5', '860 ÷ 2.'),
        P('64 × 25', '64*25', '6,400 ÷ 4.'),
        P('47 × 9', '47*9', '470 − 47.'),
        P('78 × 11', '78*11', '7 | 15 | 8 → 858.'),
        P('A part costs $36; tax and shipping add 50%. Total?', '36*1.5', '36 + 18 = 54.', unit='$'),
    ]),
    quiz(
        ('× 25 is the same as...', ['× 100 ÷ 4', '× 20 + 5'], 0, ''),
        ('62 × 11 = ?', ['682', '6,212'], 0, '6 | 8 | 2.'),
    ),
    typealong('Shortcut verifier', '''
        ```
        ```
    ''', ['m110.special'], pwalks('', [
        ('Shortcut functions for 5, 25 and 9', '', 'shortcuts = {\n    5: lambda n: n * 10 // 2,\n    25: lambda n: n * 100 // 4,\n    9: lambda n: n * 10 - n,\n}', 'n × 10 is always even and n × 100 always divisible by 4, so the integer division is exact.'),
        ('Check each shortcut against real multiplication for 1..200', '', 'for k, f in shortcuts.items():\n    ok = all(f(n) == n * k for n in range(1, 201))\n    print(k, ok)', 'Checking a shortcut over many inputs is how you trust it.'),
    ])),
    passign('× 11 check', '''
        Using `tens * 100 + (tens + ones) * 10 + ones`, check the × 11 rule for every 2-digit number and print whether all match.
    ''', 'Prints True', 'print(all((n // 10) * 100 + (n // 10 + n % 10) * 10 + n % 10 == n * 11 for n in range(10, 100)))', ['m110.special'], ['Use all() over range(10, 100).']),
], [('× 9 shortcut?', 'Multiply by 10 and subtract the number once.')])

lesson(3, 'Squares and the difference of squares', 18, ['m110.squares'], [
    teach('47 × 53 in five seconds', '''
        Numbers equally spaced around a round middle multiply by the **difference of squares**:

        (m − d)(m + d) = m² − d²

        47 × 53 = 50² − 3² = 2,500 − 9 = **2,491**.

        It's the same identity that factors x² − 9 in algebra. Mental tricks and algebra are the same mathematics.
    '''),
    pread('Checking the identity', [
        line('m, d = 50, 3', ''),
        line('print((m - d) * (m + d), m ** 2 - d ** 2)', ''),
        line('print(all((m - d) * (m + d) == m * m - d * d for m in range(100) for d in range(20)))', 'It holds for every case: it is an identity.'),
    ]),
    teach('Squaring any 2-digit number', '''
        - **Ending in 5**: n5² = n(n+1) then 25. 65² = 6 × 7 = 42 → **4,225**
        - **Near a round number**: a² = (a − d)(a + d) + d². 47² = 44 × 50 + 9 = 2,200 + 9 = **2,209**
        - **Near 50**: 50² ± 100 × (distance) + distance². 53² = 2,500 + 300 + 9 = **2,809**
    '''),
    pread('Three squaring methods', [
        line('print(6 * 7 * 100 + 25, 65 ** 2)', 'Ending in 5.'),
        line('print(44 * 50 + 9, 47 ** 2)', 'Move to a round partner.'),
        line('print(2500 + 300 + 9, 53 ** 2)', 'Around 50.'),
    ]),
    drill('Squares', [
        P('47 × 53', '47*53', '50² − 3² = 2,491.'),
        P('38 × 42', '38*42', '40² − 2² = 1,596.'),
        P('65²', '65**2', '6 × 7 = 42, append 25: 4,225.'),
        P('47²', '47**2', '44 × 50 + 3² = 2,209.'),
        P('103²', '103**2', '(100 + 3)² = 10,000 + 600 + 9 = 10,609.'),
    ]),
    quiz(
        ('(m − d)(m + d) equals...', ['m² − d²', 'm² + d²'], 0, ''),
        ('85² = ?', ['7,225', '7,025'], 0, '8 × 9 = 72, then 25.'),
    ),
    typealong('Squaring trainer', '''
        ```
        ```
    ''', ['m110.squares'], pwalks('', [
        ('A function that squares via the nearest multiple of 10', '', 'def square(a):\n    r = round(a, -1)\n    d = a - r\n    return (a - d) * (a + d) + d * d', '(a − d)(a + d) puts one factor on a round number.'),
        ('Check it against ** for every number 1 to 199', '', 'print(all(square(a) == a ** 2 for a in range(1, 200)))\nprint(square(47), square(96))', ''),
    ])),
    passign('Ending in 5', '''
        For every 2-digit number ending in 5, check `n * (n + 1) * 100 + 25 == (10 * n + 5) ** 2` (n is the tens digit) and print the result.
    ''', 'Prints True', 'print(all(n * (n + 1) * 100 + 25 == (10 * n + 5) ** 2 for n in range(1, 10)))', ['m110.squares'], ['n runs from 1 to 9.']),
], [('47 × 53 mentally?', '50² − 3² = 2,491 (difference of squares).')])
