# CS Module 16: discrete mathematics.
MOD[0] = 'cs-m16'

CONCEPTS.update({
    'cs.logic': 'propositional logic and sets',
    'cs.induction': 'proof by induction',
    'cs.combinatorics': 'counting and probability',
})

lesson(1, 'Logic and sets', 15, ['cs.logic'], [
    teach('The maths of code', '''
        Every `if` is **propositional logic**: `and`, `or`, `not`, implication (p → q means "not p or q"). **De Morgan's laws**: `not (a and b) == (not a) or (not b)`.

        **Sets**: union ∪ (`|`), intersection ∩ (`&`), difference (`-`), subset ⊆ (`<=`). A truth table checks a logical claim for every input.
    '''),
    pread('Truth table for De Morgan', [
        line('from itertools import product', ''),
        line('print(all((not (a and b)) == ((not a) or (not b)) for a, b in product([False, True], repeat=2)))', '', ('Does the law hold for all inputs?', ['Yes', 'No'], 0, '')),
    ]),
    teach('Set operations', '''
        Python sets mirror the maths directly.
    '''),
    pread('Sets', [
        line('mazda, rotary = {"RX-7", "RX-8", "Miata"}, {"RX-7", "RX-8", "Cosmo"}', ''),
        line('print(sorted(mazda & rotary), sorted(mazda - rotary), {"RX-7"} <= mazda)', '', ('Mazdas without a rotary?', ["['Miata']", "['Cosmo']"], 0, '')),
    ]),
    quiz(
        ('p → q is equivalent to?', ['not p or q', 'p and q'], 0, ''),
        ('not (a or b) equals?', ['(not a) and (not b)', '(not a) or (not b)'], 0, ''),
    ),
    typealong('Truth table printer', '''
        ```
        ```
    ''', ['cs.logic'], pwalks('', [
        ('Header for implication', '', 'from itertools import product\nprint("p q p->q")', ''),
        ('One row per input combination', '', 'for p, q in product([False, True], repeat=2):\n    print(int(p), int(q), int((not p) or q))', ''),
    ])),
    passign('Symmetric difference', '''
        Print the sorted symmetric difference (`^`) of `{1, 2, 3}` and `{2, 3, 4}`.
    ''', 'Prints [1, 4]', 'print(sorted({1, 2, 3} ^ {2, 3, 4}))', ['cs.logic'], ['Items in exactly one set.']),
], [("State De Morgan's laws.", 'not(a and b) = not a or not b; not(a or b) = not a and not b.')])

lesson(2, 'Induction', 15, ['cs.induction'], [
    teach('Proving it for every n', '''
        **Mathematical induction** proves P(n) for all n ≥ 0:

        1. **Base case**: P(0) is true
        2. **Inductive step**: if P(k) is true, then P(k+1) is true

        It's the logic behind recursion and loop invariants. Example: 1 + 2 + … + n = n(n+1)/2.

        Code can't prove a statement for all n, but it can check many cases and catch false claims.
    '''),
    pread('Checking the formula', [
        line('print(all(sum(range(n + 1)) == n * (n + 1) // 2 for n in range(1000)))', '', ('Is this a proof?', ['No, evidence; induction is the proof', 'Yes'], 0, '')),
    ]),
    teach('Loop invariants', '''
        A loop invariant is induction in code: true before the loop, kept true by each iteration, so true at the end.
    '''),
    pread('An invariant', [
        line('xs, total = [4, 8, 15, 16, 23, 42], 0', ''),
        line('for i, x in enumerate(xs):', ''),
        line('    assert total == sum(xs[:i])', 'Invariant: total is the sum of the first i items.'),
        line('    total += x', ''),
        line('print(total)', ''),
    ]),
    quiz(
        ('Two parts of an induction proof?', ['Base case and inductive step', 'Hypothesis and test'], 0, ''),
        ('Does checking 1000 cases prove a formula?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Sum of odd numbers', '''
        ```
        ```
    ''', ['cs.induction'], pwalks('', [
        ('Conjecture: 1 + 3 + … + (2n−1) = n²; check small cases', '', 'for n in range(1, 6):\n    print(n, sum(2 * k - 1 for k in range(1, n + 1)), n * n)', 'The inductive step: n² + (2n + 1) = (n + 1)².'),
        ('Check many more', '', 'print(all(sum(range(1, 2 * n, 2)) == n * n for n in range(1, 2000)))', ''),
    ])),
    passign('Powers of two', '''
        Check that 1 + 2 + 4 + … + 2ⁿ⁻¹ = 2ⁿ − 1 for n from 1 to 30 and print the result.
    ''', 'Prints True', 'print(all(sum(2 ** k for k in range(n)) == 2 ** n - 1 for n in range(1, 31)))', ['cs.induction'], ['Compare both sides.']),
], [('What is a loop invariant?', 'A condition true before and after every iteration: induction in code.')])

lesson(3, 'Counting and probability', 15, ['cs.combinatorics'], [
    teach('How many ways?', '''
        - **product rule**: a choices then b choices = a·b
        - **permutations** of k from n: n! / (n−k)!
        - **combinations** of k from n: C(n, k) = n! / (k!(n−k)!)
        - **pigeonhole**: n+1 items in n boxes → some box has two

        **Probability** of an event = favourable outcomes ÷ total outcomes (equally likely). Expected value = Σ value × probability.
    '''),
    pread('math.comb and math.perm', [
        line('import math', ''),
        line('print(math.perm(10, 3), math.comb(10, 3))', 'Podium orders vs podium sets from 10 drivers.', ('Which is larger?', ['perm', 'comb'], 0, '')),
    ]),
    teach('Birthday paradox', '''
        With just 23 people, the chance two share a birthday is over 50%: the same maths explains hash collisions.
    '''),
    pread('Birthday probability', [
        line('p_unique = 1.0', ''),
        line('for i in range(23): p_unique *= (365 - i) / 365', ''),
        line('print(round(1 - p_unique, 3))', '', ('Above 0.5?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('C(n, k) counts?', ['Unordered selections', 'Ordered arrangements'], 0, ''),
        ('Pigeonhole principle?', ['More items than boxes means a box holds two', 'Every box gets one'], 0, ''),
    ),
    typealong('Dice simulation', '''
        ```
        ```
    ''', ['cs.combinatorics'], pwalks('', [
        ('Exact probability of a sum of 7 with two dice', '', 'from itertools import product\nrolls = list(product(range(1, 7), repeat=2))\nsevens = sum(1 for a, b in rolls if a + b == 7)\nprint(f"{sevens}/{len(rolls)} = {sevens / len(rolls):.3f}")', ''),
        ('Expected value of one die', '', 'print("expected:", sum(range(1, 7)) / 6)', ''),
    ])),
    passign('Handshakes', '''
        Print how many handshakes happen when 12 people each shake hands once (`math.comb(12, 2)`).
    ''', 'Prints 66', 'import math\nprint(math.comb(12, 2))', ['cs.combinatorics'], ['Choose 2 of 12.']),
], [('Permutations vs combinations?', 'Permutations count order; combinations do not.')])
