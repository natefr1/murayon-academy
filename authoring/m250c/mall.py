# MATH250 Discrete Mathematics and Logic.

M('m250-m01', {'m250.prop-logic': 'propositional logic', 'm250.predicate': 'predicates and quantifiers', 'm250.proof-methods': 'proof techniques'})

L('Propositional logic', 18, ['m250.prop-logic'], [
    ('Statements and connectives', '''
        A proposition is true or false. Connectives: ¬ (not), ∧ (and), ∨ (or), → (implies), ↔ (iff).

        **p → q** is false only when p is true and q is false. "If it rains, the ground is wet" says nothing when it doesn't rain.

        Truth tables settle any question about a formula by checking every combination. Equivalences: ¬(p ∧ q) ≡ ¬p ∨ ¬q (De Morgan); p → q ≡ ¬q → ¬p (contrapositive).
    ''', 'A truth table in code', '''
        from itertools import product
        imp = lambda p, q: (not p) or q
        for p, q in product((True, False), repeat=2):
            print(p, q, imp(p, q), imp(not q, not p))  ## the contrapositive agrees
    '''),
    ('Tautologies and validity', '''
        A **tautology** is true in every row. An argument is **valid** if whenever all premises are true, the conclusion is true. Modus ponens: p, p → q ⊢ q.

        Fallacy: affirming the consequent (q, p → q ⊢ p) is invalid.
    ''', 'Checking arguments by truth table', '''
        from itertools import product
        imp = lambda a, b: (not a) or b
        valid = lambda prem, concl: all(concl(p, q) for p, q in product((True, False), repeat=2) if prem(p, q))
        print(valid(lambda p, q: p and imp(p, q), lambda p, q: q))  ## modus ponens
        print(valid(lambda p, q: q and imp(p, q), lambda p, q: p))  ## affirming the consequent
    ''')],
    [P('Rows in a truth table with 4 variables', 16, '2⁴.'),
     P('Truth value of (True → False) (1 true, 0 false)', 0, 'Only false case of →.'),
     P('Truth value of (False → False)', 1, 'Vacuously true.'),
     P('Rows where p ∧ q is true (2 variables)', 1, 'Both true.')],
    [('p → q is equivalent to...', ['¬q → ¬p', 'q → p'], 0, 'The contrapositive.'),
     ('¬(p ∧ q) ≡', ['¬p ∨ ¬q', '¬p ∧ ¬q'], 0, 'De Morgan.')],
    ('Tautology checker', [
        ('Evaluate a formula over every assignment', 'from itertools import product\ndef tautology(f, n):\n    return all(f(*vals) for vals in product((True, False), repeat=n))\nimp = lambda a, b: (not a) or b'),
        ('Test three formulas', 'print(tautology(lambda p, q: imp(p and imp(p, q), q), 2), tautology(lambda p, q: imp(p or q, p), 2), tautology(lambda p, q, r: imp(imp(p, q) and imp(q, r), imp(p, r)), 3))')]),
    ('De Morgan check', '''
        Print True if not (p or q) equals (not p and not q) for all four combinations of p and q.
    ''', 'from itertools import product\nprint(all((not (p or q)) == ((not p) and (not q)) for p, q in product((True, False), repeat=2)))', 'Check every row.'),
    ('When is p → q false?', 'Only when p is true and q is false.'))

L('Predicates and quantifiers', 15, ['m250.predicate'], [
    ('Statements about many things', '''
        A predicate P(x) becomes true or false once x is given. Quantifiers:

        - ∀x P(x): for all x
        - ∃x P(x): there exists an x

        Negation swaps them: ¬∀x P(x) ≡ ∃x ¬P(x). To disprove "all primes are odd", one counterexample (2) suffices.

        Order matters: ∀x ∃y (y > x) is true for integers; ∃y ∀x (y > x) is false.
    ''', 'Quantifiers as all() and any()', '''
        nums = range(1, 50)
        is_prime = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
        print(all(n % 2 == 1 for n in nums if is_prime(n)), next(n for n in nums if is_prime(n) and n % 2 == 0))
    '''),
    ('Precise specifications', '''
        "Every request gets a response within 2 s" is ∀r (response_time(r) ≤ 2). Testing can find counterexamples but can't check every r: that's why proofs and formal methods exist for critical systems.
    ''', 'Order of quantifiers', '''
        xs = range(0, 10)
        print(all(any(y > x for y in range(0, 11)) for x in xs))  ## ∀x ∃y
        print(any(all(y > x for x in xs) for y in range(0, 10)))  ## ∃y ∀x within 0..9
    ''')],
    [P('Counterexamples needed to disprove a ∀ statement', 1, 'One suffices.'),
     P('Smallest even prime', 2, 'The counterexample.'),
     P('Truth of ∃x (x² = 2) over the integers (1 true, 0 false)', 0, '√2 is not an integer.')],
    [('¬∀x P(x) ≡', ['∃x ¬P(x)', '∀x ¬P(x)'], 0, ''),
     ('In code, ∀ corresponds to...', ['all()', 'any()'], 0, '')],
    ('Specification tester', [
        ('A sorting spec: output is ordered and a permutation of the input', 'import random\nrandom.seed(1)\nordered = lambda xs: all(a <= b for a, b in zip(xs, xs[1:]))\nsame = lambda a, b: sorted(a) == sorted(b)'),
        ('Test a buggy sort that drops duplicates against 200 random inputs', 'buggy = lambda xs: sorted(set(xs))\nfails = [xs for xs in ([random.randint(0, 5) for _ in range(6)] for _ in range(200)) if not (ordered(buggy(xs)) and same(xs, buggy(xs)))]\nprint(len(fails) > 0, fails[0])')]),
    ('Existence', '''
        Print the smallest positive integer n with n² > 1000 (an ∃ witness).
    ''', 'print(next(n for n in range(1, 100) if n * n > 1000))', '32² = 1024.'),
    ('How do you disprove a universal statement?', 'Find a single counterexample.'))

L('Proof techniques', 20, ['m250.proof-methods'], [
    ('Ways to prove things', '''
        - **Direct**: assume p, derive q. (The sum of two even numbers is even: 2a + 2b = 2(a + b).)
        - **Contrapositive**: prove ¬q → ¬p. (If n² is even then n is even: if n is odd, n² = 4k² + 4k + 1 is odd.)
        - **Contradiction**: assume the opposite and derive something impossible. (√2 is irrational; infinitely many primes.)
        - **Cases**: split into exhaustive cases.
        - **Counterexample**: to refute a universal claim.
    ''', 'Euclid: no largest prime', '''
        import math
        primes = [2, 3, 5, 7, 11, 13]
        N = math.prod(primes) + 1  ## not divisible by any listed prime
        print(N, [N % p for p in primes])
        print(min(d for d in range(2, N + 1) if N % d == 0))  ## its smallest prime factor is a new prime
    '''),
    ('Checking is not proving', '''
        n² + n + 41 is prime for n = 0…39, then fails at n = 40. Patterns that hold for many cases can still break: proofs give certainty.
    ''', "Euler's prime-generating polynomial", '''
        is_prime = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
        print(next(n for n in range(100) if not is_prime(n * n + n + 41)))
    ''')],
    [P('First n where n² + n + 41 is not prime', 40, '40² + 40 + 41 = 41².'),
     P('2·3·5·7·11·13 + 1', 30031, 'Euclid’s number.'),
     P('Smallest prime factor of 30031', 59, '30031 = 59 × 509.')],
    [('Proof by contradiction assumes...', ['the opposite of what you want to prove', 'the conclusion'], 0, ''),
     ('Checking 1000 cases of a claim...', ['is evidence, not proof', 'is a proof'], 0, '')],
    ('Brute-force conjecture checks', [
        ('Goldbach: every even number > 2 is a sum of two primes (unproven!)', 'is_prime = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))\ngoldbach = lambda n: next((p, n - p) for p in range(2, n) if is_prime(p) and is_prime(n - p))'),
        ('Check up to 2000 and show one decomposition', 'print(all(goldbach(n) for n in range(4, 2001, 2)), goldbach(1000))')]),
    ('Parity proof by cases', '''
        n(n + 1) is always even. Print True if it holds for every n from 0 to 10,000.
    ''', 'print(all(n * (n + 1) % 2 == 0 for n in range(10001)))', 'One of two consecutive numbers is even.'),
    ('Contrapositive?', 'Proving ¬q → ¬p, which is equivalent to p → q.'))

M('m250-m02', {'m250.sets': 'sets and set operations', 'm250.relations': 'relations and their properties', 'm250.functions': 'functions, injections and cardinality'})

L('Sets', 15, ['m250.sets'], [
    ('Collections without order or repeats', '''
        A ∪ B (union), A ∩ B (intersection), A \\ B (difference), Aᶜ (complement), A × B (pairs).

        |A ∪ B| = |A| + |B| − |A ∩ B| (inclusion-exclusion).

        The power set of A (all subsets) has 2^|A| elements. Python's set type implements all of this.
    ''', 'Set operations', '''
        A, B = {1, 2, 3, 4, 5}, {4, 5, 6, 7}
        print(A | B, A & B, A - B, A ^ B)
        print(len(A | B) == len(A) + len(B) - len(A & B))
    '''),
    ('Inclusion-exclusion in practice', '''
        Of 120 parts, 45 have scratches, 30 have dents, 12 have both. Parts with a defect: 45 + 30 − 12 = 63; perfect: 57.
    ''', 'Power set', '''
        from itertools import combinations
        S = ["a", "b", "c"]
        subsets = [list(c) for k in range(len(S) + 1) for c in combinations(S, k)]  ## lists print in a stable order
        print(len(subsets), subsets)
    ''')],
    [P('|A ∪ B| for |A| = 45, |B| = 30, |A ∩ B| = 12', 63, 'Inclusion-exclusion.'),
     P('Subsets of a 5-element set', 32, '2⁵.'),
     P('|A × B| for |A| = 4, |B| = 3', 12, '4·3.')],
    [('|A ∪ B| =', ['|A| + |B| − |A ∩ B|', '|A| + |B|'], 0, ''),
     ('The power set of an n-element set has...', ['2ⁿ elements', 'n² elements'], 0, '')],
    ('Survey analysis', [
        ('Customers using three products', 'web = set(range(0, 60))\napp = set(range(40, 90))\nstore = set(range(80, 120)) | set(range(0, 10))'),
        ('Customers using exactly one channel, and all three', 'only_one = (web - app - store) | (app - web - store) | (store - web - app)\nprint(len(web | app | store), len(only_one), len(web & app & store))')]),
    ('Defect count', '''
        Of 200 boards, 70 fail test A, 50 fail test B, 20 fail both. Print how many pass both tests.
    ''', 'print(200 - (70 + 50 - 20))', 'Total minus the union.'),
    ('Inclusion-exclusion for two sets?', '|A ∪ B| = |A| + |B| − |A ∩ B|.'))

L('Relations', 18, ['m250.relations'], [
    ('Pairs that are related', '''
        A relation R on a set is a set of pairs. Properties:

        - Reflexive: a R a for all a
        - Symmetric: a R b → b R a
        - Transitive: a R b and b R c → a R c

        **Equivalence relation**: all three; it splits the set into classes (same remainder mod 3, same colour). **Partial order**: reflexive, antisymmetric, transitive (≤, "is a subset of", task dependencies).
    ''', 'Testing properties', '''
        S = range(6)
        R = {(a, b) for a in S for b in S if (a - b) % 3 == 0}
        refl = all((a, a) in R for a in S)
        sym = all((b, a) in R for a, b in R)
        trans = all((a, d) in R for a, b in R for c, d in R if b == c)
        print(refl, sym, trans)
    '''),
    ('Topological order', '''
        Dependencies form a partial order. A **topological sort** lists items so each comes after everything it depends on: build systems, course prerequisites, spreadsheet recalculation.
    ''', "Kahn's algorithm", '''
        deps = {"pcb": [], "case": [], "firmware": ["pcb"], "assembly": ["pcb", "case"], "test": ["assembly", "firmware"]}
        order, done = [], set()
        while len(order) < len(deps):
            ready = sorted(t for t, d in deps.items() if t not in done and all(x in done for x in d))
            order.extend(ready)
            done.update(ready)
        print(order)
    ''')],
    [P('Equivalence classes of "same remainder mod 3" on 0..5', 3, 'Remainders 0, 1, 2.'),
     P('Is "<" reflexive on integers? (1 yes, 0 no)', 0, '3 < 3 is false.'),
     P('Is "divides" transitive? (1 yes, 0 no)', 1, 'a | b, b | c ⇒ a | c.')],
    [('An equivalence relation is...', ['reflexive, symmetric and transitive', 'only symmetric'], 0, ''),
     ('Topological sort orders items so that...', ['each comes after its dependencies', 'they are alphabetical'], 0, '')],
    ('Equivalence classes', [
        ('Group words by their sorted letters (anagram classes)', 'words = ["stop", "pots", "tops", "listen", "silent", "enlist", "gear", "rage", "motor"]\nclasses = {}\nfor w in words:\n    classes.setdefault("".join(sorted(w)), []).append(w)'),
        ('Print the classes', 'print(sorted(classes.values()))')]),
    ('Cycle detection', '''
        Dependencies {a: [b], b: [c], c: [a]} form a cycle. Print True if a topological order is impossible (some items never become ready).
    ''', 'deps = {"a": ["b"], "b": ["c"], "c": ["a"]}\nready = [t for t, d in deps.items() if not d]\nprint(len(ready) == 0)', 'Nothing has zero dependencies.'),
    ('Equivalence relation?', 'A reflexive, symmetric, transitive relation; it partitions the set into classes.'))

L('Functions and cardinality', 18, ['m250.functions'], [
    ('Kinds of functions', '''
        f: A → B assigns each element of A exactly one element of B.

        - **Injective** (one-to-one): different inputs give different outputs
        - **Surjective** (onto): every element of B is hit
        - **Bijective**: both; then f has an inverse and |A| = |B|

        **Pigeonhole principle**: if n + 1 items go into n boxes, some box gets two. Hash collisions are guaranteed once there are more keys than slots.
    ''', 'Checking injective and surjective', '''
        A, B = range(6), range(6)
        f = lambda x: (2 * x + 1) % 6
        g = lambda x: (5 * x + 1) % 6
        for h in (f, g):
            img = [h(x) for x in A]
            print(img, len(set(img)) == len(img), set(img) == set(B))
    '''),
    ('Infinite sizes', '''
        Two sets have the same size if a bijection exists. The integers and the even numbers are the same size (n ↦ 2n). The real numbers are strictly bigger than the integers (Cantor's diagonal argument): some infinities are larger.
    ''', 'Pigeonhole in hashing', '''
        keys = [f"user{i}" for i in range(11)]
        slots = 10
        buckets = {}
        for k in keys:
            buckets.setdefault(sum(map(ord, k)) % slots, []).append(k)
        print(max(len(v) for v in buckets.values()) >= 2)
    ''')],
    [P('Minimum people to guarantee two share a birth month', 13, '12 + 1.'),
     P('Bijections from a 4-element set to itself', 24, '4!.'),
     P('Functions from a 3-element set to a 2-element set', 8, '2³.')],
    [('A bijection is...', ['both injective and surjective', 'only injective'], 0, ''),
     ('More keys than hash slots guarantees...', ['a collision', 'no collisions'], 0, 'Pigeonhole.')],
    ('Inverse of a bijection', [
        ('The map x ↦ (5x + 1) mod 6 on 0..5', 'f = {x: (5 * x + 1) % 6 for x in range(6)}\ninv = {v: k for k, v in f.items()}'),
        ('Check the inverse undoes f', 'print(f, all(inv[f[x]] == x for x in range(6)))')]),
    ('Counting functions', '''
        Print the number of injective functions from a 3-element set into a 5-element set (5·4·3).
    ''', 'print(5 * 4 * 3)', 'Choose distinct images in order.'),
    ('Pigeonhole principle?', 'Putting n + 1 items into n boxes forces some box to contain at least two.'))

M('m250-m03', {'m250.induction': 'mathematical induction', 'm250.strong-induction': 'strong induction and well-ordering', 'm250.recurrences': 'recurrence relations'})

L('Induction', 20, ['m250.induction'], [
    ('Dominoes', '''
        To prove P(n) for all n ≥ 1:

        1. **Base case**: prove P(1)
        2. **Inductive step**: assume P(k), prove P(k + 1)

        Example: 1 + 2 + … + n = n(n + 1)/2. Step: k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2. ✓

        Induction proves loops correct too: a **loop invariant** holds before the loop and is preserved by each iteration.
    ''', 'A loop invariant', '''
        def total(n):
            s, k = 0, 0
            while k < n:
                assert s == k * (k + 1) // 2  ## invariant: s is the sum of 1..k
                k += 1
                s += k
            return s
        print(total(100), 100 * 101 // 2)
    '''),
    ('Inequalities', '''
        Prove 2ⁿ > n² for n ≥ 5. Base: 32 > 25. Step: 2^{k+1} = 2·2^k > 2k² ≥ (k + 1)² when k ≥ 3. A starting point other than 1 is fine.
    ''', 'Where the inequality starts holding', '''
        print([n for n in range(1, 12) if 2 ** n > n * n])
    ''')],
    [P('Σ_{k=1}^{50} k', 1275, 'n(n + 1)/2.'),
     P('Σ_{k=1}^{n} (2k − 1) for n = 12', 144, 'Sum of odd numbers is n².'),
     P('Smallest n ≥ 5 base case for 2ⁿ > n²', 5, '32 > 25.')],
    [('Induction needs...', ['a base case and an inductive step', 'only examples'], 0, ''),
     ('A loop invariant is...', ['a statement true before and after every iteration', 'the loop counter'], 0, '')],
    ('Invariant-checked algorithm', [
        ('Fast exponentiation with an invariant: result·base^e stays equal to the answer', 'def power(b, e):\n    target = b ** e\n    result = 1\n    while e:\n        assert result * b ** e == target\n        if e & 1:\n            result *= b\n        b *= b\n        e >>= 1\n    return result'),
        ('Compute and verify', 'print(power(3, 13), 3 ** 13)')]),
    ('Odd sums', '''
        Print True if 1 + 3 + 5 + … + (2n − 1) == n² for every n from 1 to 500.
    ''', 'print(all(sum(range(1, 2 * n, 2)) == n * n for n in range(1, 501)))', 'Proved by induction.'),
    ('Steps of induction?', 'Prove the base case, then show P(k) implies P(k + 1).'))

L('Strong induction', 15, ['m250.strong-induction'], [
    ('Using all earlier cases', '''
        **Strong induction**: assume P(1), …, P(k) to prove P(k + 1). Natural when a case breaks into smaller pieces of any size.

        Every integer n ≥ 2 is a product of primes: if n is prime, done; otherwise n = ab with smaller a, b, each already a product of primes.

        **Well-ordering**: every non-empty set of positive integers has a least element. It's equivalent to induction and powers "smallest counterexample" proofs.
    ''', 'Prime factorisation by recursion', '''
        def factor(n):
            for d in range(2, int(n ** 0.5) + 1):
                if n % d == 0:
                    return factor(d) + factor(n // d)  ## both parts are smaller
            return [n]
        print(factor(360), factor(9973), factor(1001))
    '''),
    ('Postage stamps', '''
        Every amount ≥ 12 can be made with 4s and 5s. Base cases 12, 13, 14, 15; then n + 4 from n. Strong induction (four base cases) handles it.
    ''', 'Making amounts with 4 and 5', '''
        can = lambda n: any((n - 5 * b) % 4 == 0 and n - 5 * b >= 0 for b in range(n // 5 + 1))
        print([n for n in range(1, 30) if not can(n)])
    ''')],
    [P('Number of prime factors (with repetition) of 360', 6, '2·2·2·3·3·5.'),
     P('Largest amount not makeable from 4s and 5s', 11, 'Frobenius number 4·5 − 4 − 5.'),
     P('Smallest prime factor of 1001', 7, '7·11·13.')],
    [('Strong induction assumes...', ['all cases up to k', 'only case k'], 0, ''),
     ('Well-ordering says every non-empty set of positive integers has...', ['a least element', 'a largest element'], 0, '')],
    ('Change-making table', [
        ('Ways to make each amount with coins 1, 2, 5 (DP uses all smaller amounts)', 'coins = [1, 2, 5]\nways = [1] + [0] * 20\nfor c in coins:\n    for n in range(c, 21):\n        ways[n] += ways[n - c]'),
        ('Ways to make 0..20', 'print(ways)')]),
    ('Factorise', '''
        Print the prime factorisation of 7560 as a list.
    ''', 'def factor(n):\n    out, d = [], 2\n    while d * d <= n:\n        while n % d == 0:\n            out.append(d)\n            n //= d\n        d += 1\n    if n > 1:\n        out.append(n)\n    return out\nprint(factor(7560))', 'Trial division.'),
    ('Strong induction?', 'Assume the statement for all smaller cases to prove the next one.'))

L('Recurrence relations', 20, ['m250.recurrences'], [
    ('Sequences defined by earlier terms', '''
        aₙ = 3aₙ₋₁ with a₀ = 2 → aₙ = 2·3ⁿ. Fibonacci: Fₙ = Fₙ₋₁ + Fₙ₋₂.

        Linear recurrences: try aₙ = rⁿ → characteristic equation. For Fibonacci r² = r + 1, r = φ, 1 − φ.

        Algorithm costs are recurrences: merge sort T(n) = 2T(n/2) + n → n log n. Binary search T(n) = T(n/2) + 1 → log n.
    ''', 'Recurrence vs closed form', '''
        import math
        phi = (1 + math.sqrt(5)) / 2
        a, b = 0, 1
        for n in range(1, 31):
            a, b = b, a + b
        print(a, round((phi ** 30 - (1 - phi) ** 30) / math.sqrt(5)))
    '''),
    ('Divide and conquer', '''
        Master theorem shortcut for T(n) = aT(n/b) + n^d: compare a with b^d. Merge sort (a = 2, b = 2, d = 1): equal → n log n. Counting the work by levels of the recursion tree gives the same answer.
    ''', 'Counting merge-sort comparisons', '''
        import math
        def T(n):
            return 0 if n <= 1 else 2 * T(n // 2) + n
        for n in (16, 256, 4096):
            print(n, T(n), int(n * math.log2(n)))
    ''')],
    [P('a₅ for aₙ = 3aₙ₋₁, a₀ = 2', 486, '2·3⁵.'),
     P('F₂₀', 6765, 'Fibonacci.'),
     P('T(16) for T(n) = 2T(n/2) + n, T(1) = 0', 64, '16·log₂16.'),
     P('Steps of binary search on 1024 items (log₂)', 10, 'T(n) = T(n/2) + 1.')],
    [('Merge sort’s recurrence solves to...', ['n log n', 'n²'], 0, ''),
     ('A linear recurrence is solved by trying...', ['aₙ = rⁿ', 'aₙ = n'], 0, '')],
    ('Tower of Hanoi', [
        ('Moves satisfy M(n) = 2M(n − 1) + 1', 'def moves(n, a="A", b="B", c="C", out=None):\n    if out is None:\n        out = []\n    if n:\n        moves(n - 1, a, c, b, out)\n        out.append((a, c))\n        moves(n - 1, b, a, c, out)\n    return out'),
        ('Count moves vs 2ⁿ − 1', 'print([(n, len(moves(n)), 2 ** n - 1) for n in (1, 3, 5, 10)])')]),
    ('Loan recurrence', '''
        A balance follows Bₙ = 1.01·Bₙ₋₁ − 300 with B₀ = 10000. Print B₁₂ rounded to 2 decimals.
    ''', 'B = 10000.0\nfor _ in range(12):\n    B = 1.01 * B - 300\nprint(round(B, 2))', 'Iterate the recurrence.'),
    ('Merge sort cost?', 'T(n) = 2T(n/2) + n, which solves to Θ(n log n).'))

M('m250-m04', {'m250.counting': 'combinatorics and counting', 'm250.graphs': 'graphs and their properties', 'm250.trees': 'trees and traversal'})

L('Combinatorics', 18, ['m250.counting'], [
    ('Counting without listing', '''
        - Product rule: k₁·k₂·… choices
        - Permutations of n: n!; of k from n: n!/(n − k)!
        - Combinations: C(n, k)
        - With repetition: "stars and bars": ways to put n identical items in k boxes = C(n + k − 1, k − 1)

        Counting tells you how big a search space is before you try to search it: 20! ≈ 2.4 × 10¹⁸ route orders makes brute force hopeless.
    ''', 'How fast search spaces grow', '''
        import math
        for n in (5, 10, 15, 20):
            print(n, math.factorial(n), math.comb(n, n // 2), 2 ** n)
    '''),
    ('Stars and bars', '''
        Distributing 10 identical tasks among 4 machines: C(13, 3) = 286 ways. If each machine needs at least one: C(9, 3) = 84.
    ''', 'Checking stars and bars by brute force', '''
        from itertools import product
        from math import comb
        brute = sum(1 for c in product(range(11), repeat=4) if sum(c) == 10)
        print(brute, comb(13, 3))
    ''')],
    [P('Arrangements of the letters in "GEAR"', 24, '4!.'),
     P('Podium orders (1st, 2nd, 3rd) from 8 runners', 336, '8·7·6.'),
     P('Ways to choose 3 of 8', 56, 'C(8, 3).'),
     P('Ways to split 10 identical items among 4 boxes', 286, 'C(13, 3).')],
    [('Order matters → use...', ['permutations', 'combinations'], 0, ''),
     ('Why count a search space first?', ['To know if brute force is feasible', 'It is required by law'], 0, '')],
    ('Password space', [
        ('Possible passwords by length and alphabet', 'import math\nalphabets = {"digits": 10, "lowercase": 26, "mixed+digits": 62, "printable": 94}'),
        ('Years to try all 10-character passwords at 10¹⁰ guesses per second', 'for name, k in alphabets.items():\n    print(name, f"{k ** 10 / 1e10 / 3.15e7:.3g}")')]),
    ('Committee', '''
        From 6 engineers and 4 designers, choose 3 engineers and 2 designers. Print the number of ways.
    ''', 'from math import comb\nprint(comb(6, 3) * comb(4, 2))', 'Product rule of two combinations.'),
    ('Permutations vs combinations?', 'Permutations count ordered arrangements; combinations count unordered selections.'))

L('Graphs', 20, ['m250.graphs'], [
    ('Vertices and edges', '''
        A graph G = (V, E): road networks, circuits, social networks, dependencies, molecules.

        - Degree: edges at a vertex; Σ degrees = 2|E| (handshake lemma)
        - Path, cycle, connected component
        - Representation: adjacency list (sparse) or matrix

        **Breadth-first search** finds shortest paths by edge count; **depth-first search** explores and finds components and cycles.
    ''', 'BFS shortest hops', '''
        from collections import deque
        g = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"], "D": ["B", "C", "F"], "E": ["C", "F"], "F": ["D", "E"]}
        dist, q = {"A": 0}, deque(["A"])
        while q:
            u = q.popleft()
            for v in g[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        print(dist)
    '''),
    ('Euler paths', '''
        A walk using every edge exactly once (Euler path) exists iff the graph is connected and has 0 or 2 odd-degree vertices. This solved the Königsberg bridges problem and plans snow-plough and inspection routes.
    ''', 'Degrees and the handshake lemma', '''
        g = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"], "D": ["B", "C", "F"], "E": ["C", "F"], "F": ["D", "E"]}
        deg = {v: len(n) for v, n in g.items()}
        edges = sum(deg.values()) // 2
        print(deg, edges, [v for v, d in deg.items() if d % 2])
    ''')],
    [P('Edges in a graph whose degrees are 2, 2, 3, 3, 2, 2', 7, 'Σ deg/2.'),
     P('Edges in a complete graph on 6 vertices', 15, 'C(6, 2).'),
     P('BFS distance from A to F in the example', 3, 'A→B→D→F.'),
     P('Max odd-degree vertices for an Euler path', 2, '0 or 2.')],
    [('BFS finds...', ['shortest paths by number of edges', 'the heaviest path'], 0, ''),
     ('Σ of all degrees equals...', ['twice the number of edges', 'the number of vertices'], 0, '')],
    ('Connected components', [
        ('A network with two separate pieces', 'g = {1: [2], 2: [1, 3], 3: [2], 4: [5], 5: [4, 6], 6: [5], 7: []}\nseen, comps = set(), []'),
        ('DFS to find each component', 'for s in g:\n    if s in seen:\n        continue\n    stack, comp = [s], []\n    while stack:\n        u = stack.pop()\n        if u in seen:\n            continue\n        seen.add(u)\n        comp.append(u)\n        stack.extend(g[u])\n    comps.append(sorted(comp))\nprint(comps)')]),
    ('Degree sequence', '''
        A graph has edges (1,2), (1,3), (2,3), (3,4), (4,5). Print the degree of each vertex 1..5 as a list.
    ''', 'edges = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]\nprint([sum(v in e for e in edges) for v in range(1, 6)])', 'Count edge endpoints.'),
    ('Handshake lemma?', 'The sum of all vertex degrees equals twice the number of edges.'))

L('Trees', 18, ['m250.trees'], [
    ('Connected, no cycles', '''
        A **tree** with n vertices has n − 1 edges and exactly one path between any two vertices.

        Rooted trees: file systems, organisation charts, parse trees, decision trees. Binary search trees keep sorted data searchable in O(log n) when balanced.

        Traversals: pre-order (node first), in-order (left, node, right: sorted order in a BST), post-order (children first: evaluating expressions).
    ''', 'Expression tree evaluation (post-order)', '''
        tree = ("+", ("*", 3, 4), ("-", 10, ("/", 6, 2)))
        def ev(t):
            if not isinstance(t, tuple):
                return t
            op, a, b = t
            x, y = ev(a), ev(b)
            return {"+": x + y, "-": x - y, "*": x * y, "/": x / y}[op]
        print(ev(tree))
    '''),
    ('Binary search trees', '''
        Each node's left subtree holds smaller keys, right subtree larger. In-order traversal visits keys in sorted order. Height decides speed: balanced ~log₂ n, degenerate (sorted inserts) ~n.
    ''', 'Height depends on insertion order', '''
        import random
        def height(keys):
            root = None
            tree = {}
            for k in keys:
                if root is None:
                    root = k
                    tree[k] = [None, None]
                    continue
                n = root
                while True:
                    side = 0 if k < n else 1
                    if tree[n][side] is None:
                        tree[n][side] = k
                        tree[k] = [None, None]
                        break
                    n = tree[n][side]
            def h(n):
                return 0 if n is None else 1 + max(h(tree[n][0]), h(tree[n][1]))
            return h(root)
        random.seed(3)
        keys = list(range(200))
        shuffled = keys[:]
        random.shuffle(shuffled)
        print(height(shuffled), height(keys))  ## random order vs sorted order
    ''')],
    [P('Edges in a tree with 50 vertices', 49, 'n − 1.'),
     P('Value of the expression tree (3·4) + (10 − 6/2)', 19, '12 + 7.'),
     P('Minimum height of a binary tree with 1023 nodes', 10, 'log₂(1024).')],
    [('In-order traversal of a BST gives...', ['sorted order', 'insertion order'], 0, ''),
     ('Inserting sorted keys into a plain BST makes it...', ['a long chain (height n)', 'perfectly balanced'], 0, '')],
    ('File-size totals', [
        ('A folder tree with file sizes (KB)', 'tree = {"root": ["docs", "src", "a.txt"], "docs": ["b.pdf", "c.pdf"], "src": ["lib", "main.py"], "lib": ["x.py", "y.py"]}\nsize = {"a.txt": 4, "b.pdf": 820, "c.pdf": 310, "main.py": 12, "x.py": 7, "y.py": 9}'),
        ('Post-order totals for each folder', 'def total(n):\n    return size[n] if n in size else sum(total(c) for c in tree[n])\nprint({d: total(d) for d in tree})')]),
    ('Tree edges', '''
        A network connects 120 sensors as a tree. Print how many links it uses.
    ''', 'print(120 - 1)', 'n − 1.'),
    ('Properties of a tree?', 'Connected with no cycles; n vertices and n − 1 edges; one path between any two vertices.'))

M('m250-m05', {'m250.boolean': 'Boolean algebra and logic gates', 'm250.modular': 'modular arithmetic', 'm250.fsm': 'finite-state machines'})

L('Boolean algebra and gates', 18, ['m250.boolean'], [
    ('Logic as hardware', '''
        Gates implement logic: AND, OR, NOT, XOR, NAND. Every Boolean function can be built from NAND alone.

        Simplify with algebra (De Morgan, absorption: A + AB = A) or Karnaugh maps: fewer gates, cheaper and faster circuits.

        A **half adder**: sum = A XOR B, carry = A AND B. Chain full adders to add binary numbers: the heart of an ALU.
    ''', 'A ripple-carry adder from gates', '''
        def full_adder(a, b, c):
            s = a ^ b ^ c
            carry = (a & b) | (c & (a ^ b))
            return s, carry
        def add(x, y, bits=8):
            c, out = 0, 0
            for i in range(bits):
                s, c = full_adder((x >> i) & 1, (y >> i) & 1, c)
                out |= s << i
            return out, c
        print(add(100, 27), add(200, 100))  ## second overflows 8 bits
    '''),
    ('NAND is universal', '''
        NOT A = A NAND A; A AND B = NOT(A NAND B); A OR B = (NOT A) NAND (NOT B). Chip makers build whole processors from one well-optimised gate type.
    ''', 'Everything from NAND', '''
        nand = lambda a, b: 1 - (a & b)
        NOT = lambda a: nand(a, a)
        AND = lambda a, b: NOT(nand(a, b))
        OR = lambda a, b: nand(NOT(a), NOT(b))
        XOR = lambda a, b: AND(OR(a, b), nand(a, b))
        print([(a, b, AND(a, b), OR(a, b), XOR(a, b)) for a in (0, 1) for b in (0, 1)])
    ''')],
    [P('1 XOR 1', 0, 'Different → 1, same → 0.'),
     P('Carry of the half adder for A = 1, B = 1', 1, 'A AND B.'),
     P('Sum 100 + 27 in 8 bits', 127, 'No overflow.'),
     P('200 + 100 mod 256 (8-bit result)', 44, '300 − 256.')],
    [('Which gate alone can build every Boolean function?', ['NAND', 'XOR'], 0, ''),
     ('A + AB simplifies to...', ['A', 'AB'], 0, 'Absorption.')],
    ('Truth table to formula', [
        ('Majority function: true when at least two of three inputs are 1', 'from itertools import product\nmaj = lambda a, b, c: (a & b) | (b & c) | (a & c)\nrows = [(a, b, c, maj(a, b, c)) for a, b, c in product((0, 1), repeat=3)]'),
        ('Check it against counting ones', 'print(all(m == (a + b + c >= 2) for a, b, c, m in rows), rows)')]),
    ('Binary addition', '''
        Print the binary string of 0b1011 + 0b0110 using bin().
    ''', 'print(bin(0b1011 + 0b0110))', '11 + 6 = 17.'),
    ('Half adder outputs?', 'Sum = A XOR B, carry = A AND B.'))

L('Modular arithmetic', 18, ['m250.modular'], [
    ('Clock arithmetic', '''
        a ≡ b (mod n) when n divides a − b. Addition and multiplication work modulo n; reduce as you go to keep numbers small.

        Uses: hashing, checksums (ISBN, credit-card Luhn check), calendars, random-number generators, and cryptography (RSA works with exponents modulo huge numbers).

        **Fast modular exponentiation** computes aᵇ mod n in log b steps: pow(a, b, n).
    ''', 'Day of the week arithmetic', '''
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        today = 5  ## Saturday
        print(days[(today + 100) % 7], days[(today + 1000) % 7])
    '''),
    ('Inverses and the extended Euclidean algorithm', '''
        a has an inverse mod n iff gcd(a, n) = 1. The extended Euclidean algorithm finds it. RSA decryption needs exactly this inverse.
    ''', 'Modular inverse', '''
        def egcd(a, b):
            if b == 0:
                return a, 1, 0
            g, x, y = egcd(b, a % b)
            return g, y, x - (a // b) * y
        g, x, _ = egcd(17, 3120)
        print(g, x % 3120, (17 * (x % 3120)) % 3120, pow(17, -1, 3120))
    ''')],
    [P('17 mod 5', 2, '17 − 15.'),
     P('Day index 100 days after Saturday (Mon = 0)', 0, '(5 + 100) mod 7 = 0: Monday.'),
     P('3¹⁰⁰ mod 7', 'pow(3,100,7)', 'Powers of 3 cycle with period 6 mod 7.'),
     P('Inverse of 3 mod 7', 5, '3·5 = 15 ≡ 1.')],
    [('a has an inverse mod n when...', ['gcd(a, n) = 1', 'a < n'], 0, ''),
     ('pow(a, b, n) is fast because...', ['it squares repeatedly (log b steps)', 'it uses floating point'], 0, '')],
    ('Toy RSA', [
        ('Keys from small primes', 'p, q = 61, 53\nn, phi = p * q, (p - 1) * (q - 1)\ne = 17\nd = pow(e, -1, phi)'),
        ('Encrypt and decrypt a number', 'm = 1234\nc = pow(m, e, n)\nprint(n, d, c, pow(c, d, n))')]),
    ('Luhn check', '''
        Validate the number 79927398713 with the Luhn algorithm (double every second digit from the right, subtract 9 if > 9, total mod 10 == 0). Print True or False.
    ''', 'digits = [int(c) for c in "79927398713"][::-1]\ntotal = sum(d if i % 2 == 0 else (2 * d - 9 if 2 * d > 9 else 2 * d) for i, d in enumerate(digits))\nprint(total % 10 == 0)', 'Classic test number: valid.'),
    ('Modular inverse?', 'A number x with a·x ≡ 1 (mod n); it exists when gcd(a, n) = 1.'))

L('Finite-state machines', 20, ['m250.fsm'], [
    ('Systems with states', '''
        A finite-state machine has states, inputs, and a transition table (state, input) → next state. Some states are accepting.

        Traffic lights, vending machines, protocol handlers, game AI, text parsers (regular expressions compile to FSMs) and embedded controllers are all FSMs.

        Designing with an explicit table makes behaviour complete: every state handles every input.
    ''', 'A turnstile', '''
        table = {("locked", "coin"): "unlocked", ("locked", "push"): "locked", ("unlocked", "push"): "locked", ("unlocked", "coin"): "unlocked"}
        state = "locked"
        for event in ["push", "coin", "push", "push", "coin", "coin", "push"]:
            state = table[(state, event)]
            print(event, state)
    '''),
    ('Recognising patterns', '''
        An FSM can check whether a binary number is divisible by 3 by tracking the remainder: reading bit b moves r → (2r + b) mod 3. Three states, any length of input, constant memory.
    ''', 'Divisible-by-3 machine', '''
        def div3(bits):
            r = 0
            for b in bits:
                r = (2 * r + int(b)) % 3
            return r == 0
        print([(n, div3(bin(n)[2:])) for n in range(10)])
    ''')],
    [P('States needed to track remainders mod 5', 5, 'One per remainder.'),
     P('Remainder state after reading bits 1, 1, 0 (mod 3)', 0, '110₂ = 6.'),
     P('Transitions in a complete table with 4 states and 3 inputs', 12, '4·3.')],
    [('A complete FSM table defines a next state for...', ['every state and every input', 'only common inputs'], 0, ''),
     ('Regular expressions compile to...', ['finite-state machines', 'neural networks'], 0, '')],
    ('Token lexer', [
        ('States: start, in_number, in_word; emit tokens on transitions', 'def lex(text):\n    tokens, state, cur = [], "start", ""\n    for ch in text + " ":\n        kind = "digit" if ch.isdigit() else "alpha" if ch.isalpha() else "other"\n        if state == "in_number" and kind != "digit" or state == "in_word" and kind != "alpha":\n            tokens.append((state[3:], cur))\n            state, cur = "start", ""\n        if state == "start" and kind == "digit":\n            state = "in_number"\n        elif state == "start" and kind == "alpha":\n            state = "in_word"\n        if state != "start":\n            cur += ch\n    return tokens'),
        ('Lex a command', 'print(lex("move 12 steps then turn 90"))')]),
    ('Traffic light', '''
        A light cycles green → yellow → red → green on each tick. Starting at green, print the state after 10 ticks.
    ''', 'cycle = ["green", "yellow", "red"]\nprint(cycle[10 % 3])', 'Three-state cycle.'),
    ('Finite-state machine?', 'A system with finitely many states whose next state is set by a transition table from the current state and input.'))
