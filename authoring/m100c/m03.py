# MATH100 Module 3: factors and multiples.
MOD[0] = 'm100-m03'

CONCEPTS.update({
    'm100.primes': 'primes and prime factorization',
    'm100.gcd': 'greatest common factor',
    'm100.lcm': 'least common multiple',
})

lesson(1, 'Primes and prime factorization', 18, ['m100.primes'], [
    teach('The building blocks of whole numbers', '''
        A **prime** has exactly two factors, 1 and itself: 2, 3, 5, 7, 11, 13… Every whole number above 1 is a product of primes in exactly one way (the Fundamental Theorem of Arithmetic).

        360 = 2³ × 3² × 5.

        Why care? Prime factorizations make fractions, GCFs and LCMs mechanical, and the difficulty of factoring huge numbers is what keeps RSA encryption secure.

        **Factor tree method**: split off the smallest prime repeatedly. 360 → 2 × 180 → 2 × 90 → 2 × 45 → 3 × 15 → 3 × 5.
    '''),
    pread('Factoring by trial division', [
        line('n, factors, p = 360, [], 2', ''),
        line('while n > 1:', ''),
        line('    while n % p == 0: factors.append(p); n //= p', 'Divide out each prime as many times as it goes.'),
        line('    p += 1', ''),
        line('print(factors)', '', ('How many 2s are in 360?', ['3', '2'], 0, '360 = 8 × 45.')),
    ]),
    teach('Only test up to the square root', '''
        To check whether n is prime, you only need to try divisors up to √n. If n = a × b and both a and b were bigger than √n, their product would be bigger than n.

        Is 97 prime? √97 < 10, so test 2, 3, 5, 7. None divide it: 97 is prime. That's four checks instead of ninety-five.
    '''),
    pread('A fast prime test', [
        line('def is_prime(n):', ''),
        line('    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))', '`n % d` is 0 (false) exactly when d divides n.'),
        line('print([k for k in range(90, 110) if is_prime(k)])', ''),
    ]),
    drill('Primes and factors', [
        P('How many prime factors (counted with repeats) does 72 have?', 5, '72 = 2³ × 3²: three 2s and two 3s.'),
        P('Largest prime factor of 91', 13, '91 = 7 × 13 (a common trap: 91 looks prime).'),
        P('Is 221 prime? (1 = yes, 0 = no)', 0, '√221 < 15; 221 = 13 × 17.'),
        P('The product 2³ × 3 × 5²', '2**3*3*5**2', '8 × 3 = 24, × 25 = 600.'),
    ]),
    quiz(
        ('Which is prime?', ['53', '51'], 0, '51 = 3 × 17.'),
        ('To test n for primality you try divisors up to...', ['√n', 'n/2'], 0, ''),
    ),
    typealong('Factor finder', '''
        ```
        ```
    ''', ['m100.primes'], pwalks('', [
        ('A function returning the prime factors of n', '', 'def prime_factors(n):\n    out, p = [], 2\n    while p * p <= n:\n        while n % p == 0:\n            out.append(p)\n            n //= p\n        p += 1\n    if n > 1:\n        out.append(n)\n    return out', 'Stopping at √n and keeping the leftover is the fast version.'),
        ('Factor a few engineering numbers', '', 'for n in (360, 1024, 2310, 9991):\n    print(n, prime_factors(n))', ''),
    ])),
    passign('Distinct primes', '''
        Using trial division, print the sorted list of **distinct** prime factors of 2,310.
    ''', 'Prints [2, 3, 5, 7, 11]', 'n, p, out = 2310, 2, []\nwhile n > 1:\n    if n % p == 0:\n        out.append(p)\n        while n % p == 0:\n            n //= p\n    p += 1\nprint(out)', ['m100.primes'], ['Append p once, then divide it out completely.']),
], [('Fundamental Theorem of Arithmetic?', 'Every integer above 1 is a product of primes in exactly one way.')])

lesson(2, 'Greatest common factor', 15, ['m100.gcd'], [
    teach('The biggest shared factor', '''
        The **greatest common factor** (GCF, or GCD) of two numbers is the largest number that divides both. GCF(48, 180) = 12.

        From factorizations: take each shared prime to the **lower** power. 48 = 2⁴ × 3, 180 = 2² × 3² × 5 → 2² × 3 = 12.

        Uses: simplifying fractions (48/180 = 4/15), cutting material into the largest equal pieces, gear tooth counts.
    '''),
    pread('GCF from factorizations', [
        line('import math', ''),
        line('print(2 ** 2 * 3, math.gcd(48, 180))', 'Shared primes at the lower power, and Python\'s built-in.'),
        line('print(48 // 12, 180 // 12)', 'Dividing both by the GCF gives the simplest ratio.'),
    ]),
    teach("Euclid's algorithm", '''
        Factoring big numbers is slow. Euclid's 2,300-year-old trick is fast: **GCF(a, b) = GCF(b, a mod b)**, repeated until the remainder is 0.

        GCF(180, 48): 180 mod 48 = 36 → GCF(48, 36): 48 mod 36 = 12 → GCF(36, 12): 36 mod 12 = 0 → **12**.

        It works because anything dividing a and b also divides a − kb.
    '''),
    pread("Euclid in four lines", [
        line('a, b = 180, 48', ''),
        line('while b:', ''),
        line('    print(a, b)', ''),
        line('    a, b = b, a % b', ''),
        line('print("gcd", a)', ''),
    ]),
    drill('Greatest common factor', [
        P('GCF(36, 60)', 'math.gcd(36, 60)', '36 = 2²×3², 60 = 2²×3×5 → 2²×3 = 12.'),
        P('GCF(84, 126)', 'math.gcd(84, 126)', '126 mod 84 = 42, 84 mod 42 = 0 → 42.'),
        P('Simplify 45/75: what is the new numerator?', '45//math.gcd(45,75)', 'GCF 15: 45/75 = 3/5.'),
        P('Largest equal square tiles to cover a 240 cm × 180 cm floor exactly (side in cm)', 'math.gcd(240,180)', 'GCF(240, 180) = 60.'),
    ]),
    quiz(
        ('GCF(a, b) equals...', ['GCF(b, a mod b)', 'a × b'], 0, "Euclid's step."),
        ('GCF of two different primes is...', ['1', 'their product'], 0, 'They share no factor but 1.'),
    ),
    typealong('Gear ratio simplifier', '''
        ```
        ```
    ''', ['m100.gcd'], pwalks('', [
        ('A Euclid function', '', 'def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a', ''),
        ('Reduce gear tooth counts to their simplest ratio', 'Teeth 45:30 turn exactly like 3:2.', 'for drive, driven in [(45, 30), (52, 39), (17, 51)]:\n    g = gcd(drive, driven)\n    print(f"{drive}:{driven} = {drive // g}:{driven // g}")', ''),
    ])),
    passign('GCF of a list', '''
        Print the GCF of 84, 126 and 210 using `math.gcd` (it accepts several numbers).
    ''', 'Prints 42', 'import math\nprint(math.gcd(84, 126, 210))', ['m100.gcd'], ['GCF of all three.']),
], [("Euclid's algorithm?", 'Replace (a, b) with (b, a mod b) until b is 0; a is the GCF.')])

lesson(3, 'Least common multiple', 15, ['m100.lcm'], [
    teach('When cycles line up', '''
        The **least common multiple** (LCM) is the smallest number both numbers divide into. LCM(4, 6) = 12.

        It answers "when do two cycles coincide?": two machines serviced every 12 and 18 days are both serviced every LCM = 36 days. It's also the common denominator for adding fractions.

        From factorizations take each prime to the **higher** power. Or use **LCM(a, b) = a × b ÷ GCF(a, b)**.
    '''),
    pread('LCM two ways', [
        line('import math', ''),
        line('print(12 * 18 // math.gcd(12, 18), math.lcm(12, 18))', 'a·b / GCF, and the built-in (Python 3.9+).'),
        line('print(2 ** 2 * 3 ** 2)', '12 = 2²·3 and 18 = 2·3²: higher powers give 2²·3² = 36.'),
    ]),
    teach('GCF × LCM = a × b', '''
        For two numbers, GCF × LCM equals their product: the shared primes count once in each, the unshared ones once in the LCM. So computing one gives you the other for free.

        Check with 12 and 18: GCF 6, LCM 36, and 6 × 36 = 216 = 12 × 18.
    '''),
    pread('Checking the identity', [
        line('import math', ''),
        line('for a, b in [(12, 18), (21, 6), (8, 9)]:', ''),
        line('    print(a, b, math.gcd(a, b) * math.lcm(a, b) == a * b)', ''),
    ]),
    drill('Least common multiple', [
        P('LCM(6, 8)', 'math.lcm(6, 8)', 'Multiples of 8: 8, 16, 24; 24 is divisible by 6.'),
        P('LCM(15, 20)', 'math.lcm(15, 20)', '15 × 20 ÷ GCF 5 = 60.'),
        P('Two indicator lights flash every 9 s and 12 s. After how many seconds do they flash together?', 'math.lcm(9, 12)', 'LCM(9, 12) = 36.'),
        P('Lowest common denominator of 5/12 and 7/18', 'math.lcm(12, 18)', 'LCM(12, 18) = 36.'),
    ]),
    quiz(
        ('LCM(a, b) equals...', ['a × b ÷ GCF(a, b)', 'a + b'], 0, ''),
        ('LCM of 7 and 5?', ['35', '12'], 0, 'Coprime numbers: LCM is the product.'),
    ),
    typealong('Maintenance scheduler', '''
        ```
        ```
    ''', ['m100.lcm', 'm100.gcd'], pwalks('', [
        ('Service intervals in days', '', 'import math\nintervals = {"oil": 30, "filters": 45, "belts": 90}\nprint(intervals)', ''),
        ('Day when everything is due together, and the first few joint days', '', 'together = math.lcm(*intervals.values())\nprint("all due every", together, "days")\nprint([together * k for k in range(1, 4)])', '`*` unpacks the values as separate arguments.'),
    ])),
    passign('Sync period', '''
        Three sensors sample every 4, 6 and 10 milliseconds. Print the first time (ms) when all three sample together.
    ''', 'Prints 60', 'import math\nprint(math.lcm(4, 6, 10))', ['m100.lcm'], ['LCM of all three.']),
], [('LCM from factorizations?', 'Take every prime to the highest power it appears.')])
