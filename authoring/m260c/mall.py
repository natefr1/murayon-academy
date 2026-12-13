# MATH260 Probability.

M('m260-m01', {'m260.sample-space': 'sample spaces and counting', 'm260.conditional': 'conditional probability and independence', 'm260.bayes': "Bayes' theorem"})

L('Sample spaces and counting', 18, ['m260.sample-space'], [
    ('Probability as counting', '''
        With equally likely outcomes, P(A) = (outcomes in A)/(total outcomes).

        Counting tools:
        - Multiplication rule: k₁ × k₂ × … choices
        - Permutations (order matters): n!/(n − k)!
        - Combinations (order doesn't): C(n, k) = n!/(k!(n − k)!)

        P(not A) = 1 − P(A). "At least one" problems are almost always easier through the complement.
    ''', 'Two dice', '''
        from itertools import product
        outcomes = list(product(range(1, 7), repeat=2))
        print(len(outcomes), sum(1 for a, b in outcomes if a + b == 7) / 36)
    '''),
    ('The birthday problem', '''
        P(some two of n people share a birthday) = 1 − (365 × 364 × … × (365 − n + 1))/365ⁿ.

        With 23 people it passes 50%. Intuition fails because there are C(23, 2) = 253 pairs.

        Same maths: hash collisions in computing.
    ''', 'Birthday probabilities', '''
        def p_share(n):
            p = 1.0
            for k in range(n):
                p *= (365 - k) / 365
            return 1 - p
        print([(n, round(p_share(n), 4)) for n in (10, 23, 50)])
    ''')],
    [P('P(sum of two dice is 7)', '1/6', '6 of 36.', tol=0.0001),
     P('C(10, 3)', 120, '10·9·8/6.'),
     P('P(at least one six in 4 rolls) (four decimals)', '1-(5/6)**4', 'Complement.', tol=0.0001),
     P('Ways to order 5 books', 120, '5!.')],
    [('"At least one" problems are easiest via...', ['the complement', 'listing all cases'], 0, ''),
     ('Combinations count...', ['selections where order does not matter', 'ordered arrangements'], 0, '')],
    ('Card simulator', [
        ('Deal 5-card hands at random', 'import random, itertools\nrandom.seed(1)\ndeck = [(r, s) for r in range(13) for s in range(4)]'),
        ('Estimate P(at least one pair) vs exact', 'from math import comb\nN = 50000\nhits = sum(1 for _ in range(N) if len({r for r, _ in random.sample(deck, 5)}) < 5)\nexact = 1 - comb(13, 5) * 4 ** 5 / comb(52, 5)\nprint(round(hits / N, 3), round(exact, 4))')]),
    ('Lottery odds', '''
        Print the number of ways to choose 6 numbers from 49, and the probability of matching all six in scientific format `.3e`.
    ''', 'from math import comb\nn = comb(49, 6)\nprint(n, f"{1 / n:.3e}")', 'C(49, 6).'),
    ('C(n, k)?', 'n!/(k!(n − k)!): the number of ways to choose k items from n when order does not matter.'))

L('Conditional probability', 20, ['m260.conditional'], [
    ('Updating on information', '''
        P(A | B) = P(A and B)/P(B): the probability of A among outcomes where B happened.

        **Independent** events: P(A and B) = P(A)P(B), equivalently P(A | B) = P(A). Coin flips are independent; drawing cards without replacement is not.

        Multiplication rule: P(A and B) = P(A)P(B | A).
    ''', 'Drawing without replacement', '''
        from fractions import Fraction as F
        p_two_aces = F(4, 52) * F(3, 51)
        print(p_two_aces, float(p_two_aces))
    '''),
    ('System reliability', '''
        Components in **series** all must work: P = p₁p₂…; in **parallel** (redundancy) the system fails only if all fail: P = 1 − (1 − p₁)(1 − p₂)…

        Assuming independence matters: two pumps sharing one power supply are not independent.
    ''', 'Redundancy pays', '''
        p = 0.95
        print(round(p ** 3, 4), round(1 - (1 - p) ** 2, 4), round((1 - (1 - p) ** 2) ** 3, 4))  ## 3 in series, a pair, 3 redundant pairs in series
    ''')],
    [P('P(two aces without replacement) (five decimals)', '4/52*3/51', '(4/52)(3/51).', tol=0.00001),
     P('Series reliability of three 0.95 parts (four decimals)', '0.95**3', 'Multiply.', tol=0.0001),
     P('Parallel reliability of two 0.95 parts', 0.9975, '1 − 0.05².'),
     P('P(A | B) if P(A and B) = 0.12 and P(B) = 0.3', 0.4, 'Divide.')],
    [('Independence means...', ['P(A | B) = P(A)', 'P(A and B) = 0'], 0, ''),
     ('Redundant parts in parallel...', ['raise reliability', 'lower reliability'], 0, '')],
    ('Reliability simulator', [
        ('Monte Carlo of a system: (A or B) and C', 'import random\nrandom.seed(2)\npA, pB, pC = 0.9, 0.85, 0.98\nN = 200000\nok = sum(1 for _ in range(N) if (random.random() < pA or random.random() < pB) and random.random() < pC)'),
        ('Simulated vs exact', 'print(round(ok / N, 4), round((1 - (1 - pA) * (1 - pB)) * pC, 4))')]),
    ('Table probability', '''
        Of 200 parts, 30 are from line A, and 6 of those are defective. Print P(defective | line A).
    ''', 'print(6 / 30)', 'Restrict to line A.'),
    ('Conditional probability?', 'P(A | B) = P(A and B)/P(B): probability of A once B is known.'))

L("Bayes' theorem", 22, ['m260.bayes'], [
    ('Reversing the condition', '''
        P(A | B) = P(B | A)P(A)/P(B), with P(B) = P(B | A)P(A) + P(B | not A)P(not A).

        Classic trap: a test 99% accurate for a disease affecting 1 in 1000 people. A positive result means only about **9%** chance of disease: false positives from the 999 healthy people outnumber true positives.

        Always start from the **base rate** (prior).
    ''', 'The rare-disease test', '''
        prior, sens, spec = 0.001, 0.99, 0.99
        p_pos = sens * prior + (1 - spec) * (1 - prior)
        print(round(sens * prior / p_pos, 4))
    '''),
    ('Updating repeatedly', '''
        Today's posterior is tomorrow's prior. A second independent positive test raises the probability sharply.

        Spam filters, fault diagnosis, sensor fusion and medical decisions all chain Bayes updates.
    ''', 'Two positive tests', '''
        def update(prior, sens=0.99, spec=0.99):
            return sens * prior / (sens * prior + (1 - spec) * (1 - prior))
        p = 0.001
        for k in range(3):
            p = update(p)
            print(k + 1, round(p, 4))
    ''')],
    [P('P(disease | positive) (four decimals): prior 0.001, sensitivity and specificity 0.99', '0.99*0.001/(0.99*0.001+0.01*0.999)', "Bayes' rule.", tol=0.0001),
     P('P(positive) (five decimals) in that test', '0.99*0.001+0.01*0.999', 'Total probability.', tol=0.00001),
     P('Posterior (four decimals) after two positives', '0.0902*0.99/(0.0902*0.99+0.01*0.9098)', 'Use 0.0902 as the new prior.', tol=0.001)],
    [('The most common Bayes mistake is ignoring...', ['the base rate', 'the sensitivity'], 0, ''),
     ('After an update, the posterior becomes...', ['the next prior', 'irrelevant'], 0, '')],
    ('Fault diagnosis', [
        ('Three possible causes of an alarm with priors and likelihoods', 'causes = {"sensor fault": (0.05, 0.9), "overheating": (0.02, 0.95), "nothing wrong": (0.93, 0.02)}  # (prior, P(alarm | cause))'),
        ('Posterior for each cause given the alarm', 'total = sum(p * l for p, l in causes.values())\nfor name, (p, l) in causes.items():\n    print(name, round(p * l / total, 4))')]),
    ('Quality inspection', '''
        2% of parts are bad. The inspector flags 95% of bad parts and 3% of good ones. Print P(bad | flagged), rounded to 4 decimals.
    ''', 'print(round(0.95 * 0.02 / (0.95 * 0.02 + 0.03 * 0.98), 4))', 'Prior 0.02.'),
    ("Bayes' theorem?", 'P(A | B) = P(B | A)P(A)/P(B): update the prior with the likelihood of the evidence.'))

M('m260-m02', {'m260.random-var': 'random variables and expectation', 'm260.variance': 'variance and standard deviation', 'm260.binom-poisson': 'binomial and Poisson distributions'})

L('Random variables and expectation', 18, ['m260.random-var'], [
    ('Numbers from chance', '''
        A random variable X assigns a number to each outcome. Its distribution lists values and probabilities.

        **Expected value** E[X] = Σ x P(x): the long-run average.

        Linearity: E[aX + bY] = aE[X] + bE[Y], always, even for dependent variables. Expected value guides decisions with repeated bets; for one-off large risks, variance matters too.
    ''', 'Expected value of a game', '''
        outcomes = [(-10, 0.5), (5, 0.3), (40, 0.2)]
        ev = sum(x * p for x, p in outcomes)
        print(ev)
    '''),
    ('Expected cost decisions', '''
        Warranty, insurance and maintenance decisions compare expected costs: replace a part for $200 now, or risk a 15% chance of a $2000 failure (expected $300)?
    ''', 'Repair vs replace', '''
        replace = 200
        risk = 0.15 * 2000
        print(replace, risk, "replace" if replace < risk else "wait")
    ''')],
    [P('E[X] for a fair die', 3.5, '(1 + … + 6)/6.'),
     P('E[2X + 3] if E[X] = 5', 13, 'Linearity.'),
     P('Expected value of −10 (p 0.5), 5 (p 0.3), 40 (p 0.2)', 4.5, '−5 + 1.5 + 8.'),
     P('Expected cost of a 15% chance of $2000', 300, '0.15 × 2000.', unit='$')],
    [('E[X + Y] = E[X] + E[Y] requires...', ['nothing (always true)', 'independence'], 0, ''),
     ('Expected value is...', ['the long-run average', 'the most likely value'], 0, '')],
    ('Simulated average', [
        ('Simulate the game many times', 'import random\nrandom.seed(4)\ndef play():\n    u = random.random()\n    return -10 if u < 0.5 else 5 if u < 0.8 else 40'),
        ('Average over increasing numbers of plays', 'for n in (100, 10000, 1000000):\n    print(n, round(sum(play() for _ in range(n)) / n, 3))')]),
    ('Raffle', '''
        1000 tickets at $2; prizes $500, $200 and five of $20. Print the expected net value of one ticket.
    ''', 'print((500 + 200 + 5 * 20) / 1000 - 2)', 'Expected winnings minus cost.'),
    ('Expected value?', 'E[X] = Σ x P(x): the long-run average value.'))

L('Variance and standard deviation', 18, ['m260.variance'], [
    ('How spread out', '''
        Var(X) = E[(X − μ)²] = E[X²] − μ². Standard deviation σ = √Var, in the same units as X.

        - Var(aX + b) = a²Var(X)
        - For **independent** X, Y: Var(X + Y) = Var(X) + Var(Y)

        Averaging n independent measurements divides the standard deviation by √n: why repeated measurements help, slowly.
    ''', 'Variance of a die', '''
        xs = range(1, 7)
        mu = sum(xs) / 6
        var = sum((x - mu) ** 2 for x in xs) / 6
        print(mu, round(var, 4), round(var ** 0.5, 4))
    '''),
    ('Stacking tolerances', '''
        Five parts each 20 ± 0.1 mm (σ = 0.1) stacked: worst case ±0.5, but the statistical σ is 0.1√5 ≈ 0.224. Engineers use both: worst case for safety, statistics for cost.
    ''', 'Tolerance stack-up', '''
        import math, random
        random.seed(5)
        sims = [sum(random.gauss(20, 0.1) for _ in range(5)) for _ in range(100000)]
        m = sum(sims) / len(sims)
        print(round(math.sqrt(sum((s - m) ** 2 for s in sims) / len(sims)), 4), round(0.1 * math.sqrt(5), 4))
    ''')],
    [P('Variance (four decimals) of a fair die', '35/12', 'E[X²] − μ².', tol=0.0001),
     P('Var(3X) if Var(X) = 2', 18, 'a²Var.'),
     P('σ of an average of 25 measurements each with σ = 5', 1, 'σ/√n.'),
     P('σ (four decimals) of 5 stacked parts with σ = 0.1', '0.1*math.sqrt(5)', '√5 · 0.1.', tol=0.0001)],
    [('Var(X + Y) = Var X + Var Y requires...', ['independence (uncorrelated)', 'nothing'], 0, ''),
     ('Averaging n measurements reduces σ by...', ['√n', 'n'], 0, '')],
    ('Measurement averaging', [
        ('Noisy readings with σ = 2 around 50', 'import random, math\nrandom.seed(6)\nread = lambda: random.gauss(50, 2)'),
        ('Spread of averages of n readings', 'for n in (1, 4, 16, 64):\n    avgs = [sum(read() for _ in range(n)) / n for _ in range(4000)]\n    m = sum(avgs) / len(avgs)\n    print(n, round(math.sqrt(sum((a - m) ** 2 for a in avgs) / len(avgs)), 3), round(2 / math.sqrt(n), 3))')]),
    ('Portfolio of two', '''
        Two independent returns with σ = 20% each, held 50/50. Print the portfolio σ in % (√(0.25·400 + 0.25·400)), rounded to 4 decimals.
    ''', 'import math\nprint(round(math.sqrt(0.25 * 400 + 0.25 * 400), 4))', 'Var(aX + bY) with independence.'),
    ('Variance of a sum of independent variables?', 'The sum of their variances.'))

L('Binomial and Poisson', 20, ['m260.binom-poisson'], [
    ('Counting successes', '''
        **Binomial**: n independent trials, success probability p. P(X = k) = C(n, k)pᵏ(1 − p)ⁿ⁻ᵏ. Mean np, variance np(1 − p).

        **Poisson**: counts of rare events in a fixed time or space with rate λ. P(X = k) = e^{−λ}λᵏ/k!. Mean and variance both λ.

        Poisson approximates binomial when n is large and p small (λ = np): defects, arrivals, radioactive decays, server requests per second.
    ''', 'Defects in a batch', '''
        from math import comb, exp, factorial
        n, p = 500, 0.004
        lam = n * p
        for k in range(5):
            print(k, round(comb(n, k) * p ** k * (1 - p) ** (n - k), 4), round(exp(-lam) * lam ** k / factorial(k), 4))
    '''),
    ('Capacity planning', '''
        A help desk gets 4 calls per hour on average. P(more than 8 in an hour) = 1 − Σ_{k≤8} Poisson(4). Size staff for the tail, not the mean.
    ''', 'Tail probability', '''
        from math import exp, factorial
        lam = 4
        print(round(1 - sum(exp(-lam) * lam ** k / factorial(k) for k in range(9)), 5))
    ''')],
    [P('P(exactly 2 heads in 4 fair flips)', 0.375, 'C(4, 2)/16.'),
     P('Mean of Binomial(500, 0.004)', 2, 'np.'),
     P('P(0 events) (four decimals) for Poisson λ = 2', 'math.exp(-2)', 'e^{−λ}.', tol=0.0001),
     P('Variance of Poisson with λ = 7', 7, 'Equals the mean.')],
    [('Poisson fits...', ['counts of rare events at a rate', 'continuous measurements'], 0, ''),
     ('Binomial variance is...', ['np(1 − p)', 'np'], 0, '')],
    ('Queue simulator', [
        ('Simulate Poisson arrivals by exponential gaps', 'import random\nrandom.seed(8)\ndef arrivals_in_hour(rate=4):\n    t, n = random.expovariate(rate), 0\n    while t < 1:\n        n += 1\n        t += random.expovariate(rate)\n    return n'),
        ('Simulated P(more than 8 calls) vs exact', 'from math import exp, factorial\nN = 100000\nsim = sum(1 for _ in range(N) if arrivals_in_hour() > 8) / N\nexact = 1 - sum(exp(-4) * 4 ** k / factorial(k) for k in range(9))\nprint(round(sim, 4), round(exact, 4))')]),
    ('Quality sampling', '''
        A batch has 5% defects. You test 20 parts. Print P(at most 1 defective), rounded to 4 decimals.
    ''', 'from math import comb\nprint(round(sum(comb(20, k) * 0.05 ** k * 0.95 ** (20 - k) for k in range(2)), 4))', 'P(0) + P(1).'),
    ('Binomial vs Poisson?', 'Binomial counts successes in n trials; Poisson counts rare events at rate λ (the large-n, small-p limit).'))

M('m260-m03', {'m260.continuous': 'continuous distributions and densities', 'm260.normal': 'the normal distribution', 'm260.joint': 'joint distributions and covariance'})

L('Continuous distributions', 18, ['m260.continuous'], [
    ('Densities', '''
        For a continuous X, probabilities are areas under the **density** f: P(a < X < b) = ∫ₐᵇ f(x) dx. Any single point has probability 0.

        - Uniform on [a, b]: f = 1/(b − a), mean (a + b)/2
        - **Exponential** with rate λ: f = λe^{−λx}, mean 1/λ. Waiting times between Poisson events; lifetimes with no wear-out ("memoryless").
    ''', 'Exponential waiting times', '''
        import math, random
        random.seed(3)
        lam = 0.5
        waits = [random.expovariate(lam) for _ in range(100000)]
        print(round(sum(waits) / len(waits), 3), round(sum(1 for w in waits if w > 4) / len(waits), 4), round(math.exp(-lam * 4), 4))
    '''),
    ('The CDF', '''
        F(x) = P(X ≤ x). For the exponential, F(x) = 1 − e^{−λx}. Inverting the CDF turns uniform random numbers into any distribution (inverse transform sampling): x = −ln(1 − u)/λ.
    ''', 'Inverse transform sampling', '''
        import math, random
        random.seed(4)
        lam = 2.0
        xs = [-math.log(1 - random.random()) / lam for _ in range(100000)]
        print(round(sum(xs) / len(xs), 4), 1 / lam)
    ''')],
    [P('Mean of an exponential with λ = 0.5', 2, '1/λ.'),
     P('P(X > 4) (four decimals) for exponential λ = 0.5', 'math.exp(-2)', 'e^{−λx}.', tol=0.0001),
     P('Mean of uniform on [2, 10]', 6, '(a + b)/2.'),
     P('P(X < 3) for uniform on [0, 12]', 0.25, '3/12.')],
    [('For a continuous variable, P(X = exactly 2) is...', ['0', 'f(2)'], 0, ''),
     ('Exponential lifetimes are...', ['memoryless', 'always increasing in risk'], 0, '')],
    ('Component life test', [
        ('Simulate lifetimes with mean 1000 h', 'import random\nrandom.seed(5)\nlives = [random.expovariate(1 / 1000) for _ in range(100000)]'),
        ('Memorylessness: P(survive 500 more | survived 1000) vs P(survive 500)', 'old = [l for l in lives if l > 1000]\nprint(round(sum(1 for l in old if l > 1500) / len(old), 3), round(sum(1 for l in lives if l > 500) / len(lives), 3))')]),
    ('Median lifetime', '''
        For an exponential with mean 1000 h, print the median (ln 2 × mean), rounded to 2 decimals.
    ''', 'import math\nprint(round(math.log(2) * 1000, 2))', 'Solve 1 − e^{−λx} = ½.'),
    ('How do densities give probabilities?', 'As areas: P(a < X < b) = ∫ₐᵇ f(x) dx.'))

L('The normal distribution', 20, ['m260.normal'], [
    ('The bell curve', '''
        N(μ, σ²): symmetric, density (1/(σ√(2π)))e^{−(x−μ)²/(2σ²)}.

        **68–95–99.7 rule**: within 1, 2, 3 standard deviations.

        Standardise: z = (x − μ)/σ, then use the standard normal CDF Φ(z) = ½(1 + erf(z/√2)).

        Measurement errors and sums of many small effects are approximately normal (central limit theorem, next module).
    ''', 'Normal probabilities', '''
        import math
        Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
        print([round(Phi(k) - Phi(-k), 4) for k in (1, 2, 3)])
    '''),
    ('Process capability', '''
        Shafts machined with μ = 25.00 mm, σ = 0.02 mm, spec 25.00 ± 0.05: z = 2.5 on each side, so about 1.2% out of spec.

        Six Sigma means the spec limits are 6σ from the mean: a few defects per million.
    ''', 'Fraction out of spec', '''
        import math
        Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
        mu, sigma, lo, hi = 25.0, 0.02, 24.95, 25.05
        print(round((Phi((lo - mu) / sigma) + 1 - Phi((hi - mu) / sigma)) * 100, 3))
    ''')],
    [P('z-score of 85 when μ = 70, σ = 10', 1.5, '(x − μ)/σ.'),
     P('% within ±2σ (one decimal)', '100*math.erf(2/math.sqrt(2))', '≈ 95.4.', tol=0.05, unit='%'),
     P('P(Z < 0) for standard normal', 0.5, 'Symmetry.'),
     P('% out of spec (three decimals) at ±2.5σ', '100*(1-math.erf(2.5/math.sqrt(2)))', '2 × tail.', tol=0.0005, unit='%')],
    [('About what % lies within 1σ?', ['68%', '95%'], 0, ''),
     ('Standardising means...', ['z = (x − μ)/σ', 'dividing by μ'], 0, '')],
    ('Normal sampler', [
        ('Box-Muller: two uniforms to a normal', 'import math, random\nrandom.seed(6)\ndef normal():\n    u1, u2 = 1 - random.random(), random.random()\n    return math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)'),
        ('Check the 68–95–99.7 rule', 'zs = [normal() for _ in range(200000)]\nprint([round(sum(1 for z in zs if abs(z) < k) / len(zs), 4) for k in (1, 2, 3)])')]),
    ('Heights', '''
        Heights are N(175, 7²) cm. Print the fraction taller than 190 cm, rounded to 4 decimals.
    ''', 'import math\nz = (190 - 175) / 7\nprint(round(0.5 * (1 - math.erf(z / math.sqrt(2))), 4))', '1 − Φ(z).'),
    ('68–95–99.7 rule?', 'About 68%, 95%, 99.7% of a normal distribution lies within 1, 2, 3 standard deviations.'))

L('Joint distributions and covariance', 18, ['m260.joint'], [
    ('Variables together', '''
        **Covariance** Cov(X, Y) = E[(X − μ_X)(Y − μ_Y)]: positive when they move together.

        **Correlation** ρ = Cov/(σ_Xσ_Y) ∈ [−1, 1]: strength of the **linear** relationship. ρ = 0 doesn't mean independent (Y = X² has ρ = 0 with symmetric X).

        Var(X + Y) = Var X + Var Y + 2Cov(X, Y): diversification works when correlation is low.
    ''', 'Correlation of two series', '''
        import math
        xs = [1, 2, 3, 4, 5, 6]
        ys = [2.1, 3.9, 6.2, 7.8, 10.1, 12.2]
        mx, my = sum(xs) / 6, sum(ys) / 6
        cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / 6
        sx = math.sqrt(sum((x - mx) ** 2 for x in xs) / 6)
        sy = math.sqrt(sum((y - my) ** 2 for y in ys) / 6)
        print(round(cov, 4), round(cov / (sx * sy), 5))
    '''),
    ('Zero correlation, not independent', '''
        X uniform on [−1, 1], Y = X². Y is completely determined by X, yet Cov(X, Y) = E[X³] = 0. Correlation measures only straight-line dependence.
    ''', 'A perfect but nonlinear dependence', '''
        import random
        random.seed(7)
        xs = [random.uniform(-1, 1) for _ in range(100000)]
        ys = [x * x for x in xs]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        print(round(sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / len(xs), 4))
    ''')],
    [P('Var(X + Y): Var X = 4, Var Y = 9, Cov = 3', 19, '4 + 9 + 2·3.'),
     P('Correlation if Cov = 6, σ_X = 2, σ_Y = 5', 0.6, '6/10.'),
     P('Var(X − Y): Var X = 4, Var Y = 9, Cov = 3', 7, '4 + 9 − 6.')],
    [('ρ = 0 means...', ['no linear relationship', 'independent'], 0, ''),
     ('Diversification helps most when correlation is...', ['low or negative', 'close to 1'], 0, '')],
    ('Correlated noise', [
        ('Make Y = 0.8X + 0.6Z with independent standard normals X, Z', 'import random, math\nrandom.seed(8)\npairs = []\nfor _ in range(100000):\n    x, z = random.gauss(0, 1), random.gauss(0, 1)\n    pairs.append((x, 0.8 * x + 0.6 * z))'),
        ('Measured correlation (theory 0.8)', 'n = len(pairs)\nmx = sum(p[0] for p in pairs) / n\nmy = sum(p[1] for p in pairs) / n\ncov = sum((a - mx) * (b - my) for a, b in pairs) / n\nsx = math.sqrt(sum((a - mx) ** 2 for a, _ in pairs) / n)\nsy = math.sqrt(sum((b - my) ** 2 for _, b in pairs) / n)\nprint(round(cov / (sx * sy), 3))')]),
    ('Portfolio variance', '''
        Two assets with σ = 0.2 and 0.3 and correlation −0.5, weights 0.5 each. Print the portfolio σ rounded to 4 decimals.
    ''', 'import math\nv = 0.25 * 0.04 + 0.25 * 0.09 + 2 * 0.25 * (-0.5) * 0.2 * 0.3\nprint(round(math.sqrt(v), 4))', 'w₁²σ₁² + w₂²σ₂² + 2w₁w₂ρσ₁σ₂.'),
    ('Correlation?', 'ρ = Cov(X, Y)/(σ_Xσ_Y): the strength of the linear relationship, between −1 and 1.'))

M('m260-m04', {'m260.lln': 'the law of large numbers', 'm260.clt': 'the central limit theorem', 'm260.monte-carlo': 'Monte Carlo simulation'})

L('The law of large numbers', 15, ['m260.lln'], [
    ('Averages settle', '''
        The average of n independent samples converges to the expected value as n grows. The error shrinks like σ/√n.

        It is why casinos and insurers can plan: individual outcomes are random, totals are predictable.

        It does **not** mean outcomes "even out" in the short run: after ten heads, the next flip is still 50/50 (the gambler's fallacy).
    ''', 'Running average of die rolls', '''
        import random
        random.seed(9)
        total = 0
        for n in range(1, 100001):
            total += random.randint(1, 6)
            if n in (10, 100, 1000, 10000, 100000):
                print(n, round(total / n, 4))
    '''),
    ("The gambler's fallacy", '''
        Streaks don't create pressure to reverse. The law works by **swamping** early deviations with many later samples, not by correcting them.
    ''', 'After a streak', '''
        import random
        random.seed(10)
        after, count, streak = 0, 0, 0
        for _ in range(500000):
            h = random.random() < 0.5
            if streak >= 5:
                count += 1
                after += h
            streak = streak + 1 if h else 0
        print(round(after / count, 4))  ## still about 0.5
    ''')],
    [P('Std. error of the mean (four decimals) of 100 die rolls (σ ≈ 1.7078)', '1.7078/10', 'σ/√n.', tol=0.0001),
     P('Factor more samples to halve the error', 4, '√4 = 2.'),
     P('P(heads) after 10 heads in a row with a fair coin', 0.5, 'Independent.')],
    [('The law of large numbers says...', ['averages converge to the expected value', 'streaks reverse'], 0, ''),
     ('Error of an average shrinks like...', ['1/√n', '1/n'], 0, '')],
    ('Insurance pool', [
        ('Claims: 2% chance of $10,000 per policy', 'import random, math\nrandom.seed(11)\nclaim = lambda: 10000 if random.random() < 0.02 else 0'),
        ('Average cost per policy for pools of different sizes', 'for n in (100, 10000, 1000000):\n    print(n, round(sum(claim() for _ in range(n)) / n, 2))')]),
    ('Samples needed', '''
        A measurement has σ = 4. Print how many samples make the standard error 0.1 (n = (σ/0.1)²).
    ''', 'print(round((4 / 0.1) ** 2))', 'Solve σ/√n = 0.1.'),
    ("Gambler's fallacy?", 'Believing past outcomes change future independent ones; averages settle by swamping, not by correcting.'))

L('The central limit theorem', 20, ['m260.clt'], [
    ('Sums become normal', '''
        The sum (or average) of many independent variables with finite variance is approximately **normal**, whatever their own distribution.

        Mean of n samples ~ N(μ, σ²/n).

        This is why normal distributions are everywhere, and why confidence intervals (MATH270) work.
    ''', 'Averages of uniform numbers', '''
        import random, math
        random.seed(12)
        avgs = [sum(random.random() for _ in range(12)) - 6 for _ in range(100000)]  ## variance 1
        print([round(sum(1 for a in avgs if abs(a) < k) / len(avgs), 4) for k in (1, 2, 3)])
    '''),
    ('Normal approximations', '''
        Binomial(n, p) ≈ N(np, np(1 − p)) when np and n(1 − p) are both ≳ 10.

        The CLT fails for heavy-tailed distributions (infinite variance): sums of Cauchy variables never settle. Financial returns are heavier-tailed than normal, so normal-based risk estimates understate crashes.
    ''', 'Binomial vs normal', '''
        import math
        from math import comb
        n, p = 100, 0.5
        exact = sum(comb(n, k) * p ** n for k in range(61))
        Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
        approx = Phi((60.5 - 50) / 5)  ## continuity correction
        print(round(exact, 5), round(approx, 5))
    ''')],
    [P('σ of the mean of 36 samples with σ = 12', 2, 'σ/√n.'),
     P('Normal mean for Binomial(100, 0.5)', 50, 'np.'),
     P('Normal σ for Binomial(100, 0.5)', 5, '√(np(1 − p)).'),
     P('z (two decimals) for 60.5 in that approximation', 2.1, '(60.5 − 50)/5.', tol=0.005)],
    [('The CLT needs...', ['independent samples with finite variance', 'normal inputs'], 0, ''),
     ('Heavy-tailed returns make normal-based risk...', ['underestimate extremes', 'overestimate them'], 0, '')],
    ('CLT in action', [
        ('Averages of a very skewed distribution (exponential)', 'import random, math\nrandom.seed(13)\ndef skew(xs):\n    m = sum(xs) / len(xs)\n    v = sum((x - m) ** 2 for x in xs) / len(xs)\n    return sum((x - m) ** 3 for x in xs) / len(xs) / v ** 1.5'),
        ('Skewness falls as the averaging size grows (normal = 0)', 'for n in (1, 5, 30, 100):\n    avgs = [sum(random.expovariate(1) for _ in range(n)) / n for _ in range(5000)]\n    print(n, round(skew(avgs), 1))')]),
    ('Sum of rolls', '''
        Using the CLT, print the approximate probability that the sum of 100 dice exceeds 380 (mean 350, σ = √(100·35/12)), rounded to 4 decimals.
    ''', 'import math\nmu, s = 350, math.sqrt(100 * 35 / 12)\nz = (380.5 - mu) / s\nprint(round(0.5 * (1 - math.erf(z / math.sqrt(2))), 4))', 'Continuity correction at 380.5.'),
    ('Central limit theorem?', 'Sums/averages of many independent finite-variance variables are approximately normal.'))

L('Monte Carlo simulation', 22, ['m260.monte-carlo'], [
    ('Answering questions by sampling', '''
        When a probability or expected value is too complicated to compute exactly, simulate the system many times and count.

        1. Model each uncertain input with a distribution
        2. Run the system with random draws, N times
        3. Report the estimate **with its uncertainty**: ± 1.96 × (sample σ)/√N for 95%

        Always check the simulator on a case with a known answer.
    ''', 'Project completion risk', '''
        import random
        random.seed(14)
        def project():
            design = random.triangular(8, 20, 10)
            build = random.triangular(15, 40, 20)
            test = random.triangular(4, 12, 6)
            return design + build + test
        runs = sorted(project() for _ in range(100000))
        print(round(sum(runs) / len(runs), 2), round(runs[int(0.9 * len(runs))], 2), round(sum(1 for r in runs if r > 45) / len(runs), 4))
    '''),
    ('Variance reduction', '''
        Monte Carlo error ~1/√N: 100× the work for 10× accuracy. Tricks reduce variance: antithetic pairs (use u and 1 − u), stratification, control variates.

        Use a fixed seed so results are reproducible.
    ''', 'Antithetic sampling', '''
        import random, math
        random.seed(15)
        f = lambda u: math.exp(u)  ## ∫₀¹ eᵘ du = e − 1
        N = 10000
        plain = [f(random.random()) for _ in range(N)]
        anti = []
        for _ in range(N // 2):
            u = random.random()
            anti.append((f(u) + f(1 - u)) / 2)
        sd = lambda xs: math.sqrt(sum((x - sum(xs) / len(xs)) ** 2 for x in xs) / len(xs))
        print(round(sd(plain) / math.sqrt(N), 5), round(sd(anti) / math.sqrt(N // 2), 5))
    ''')],
    [P('95% half-width: σ = 2, N = 10,000 (four decimals)', '1.96*2/100', '1.96σ/√N.', tol=0.0001),
     P('Factor of more runs for 10× better accuracy', 100, '√100 = 10.'),
     P('π estimate from 7854 of 10,000 points inside a quarter circle (four decimals)', '4*7854/10000', '4 × fraction.', tol=0.0001)],
    [('Monte Carlo results should be reported...', ['with an uncertainty', 'as exact values'], 0, ''),
     ('A fixed random seed makes results...', ['reproducible', 'more accurate'], 0, '')],
    ('Stress test with uncertainty', [
        ('A beam fails if load exceeds strength; both uncertain', 'import random, math\nrandom.seed(16)\nN = 200000\nfails = sum(1 for _ in range(N) if random.gauss(50, 8) > random.gauss(80, 6))\np = fails / N'),
        ('Failure probability with a 95% interval vs exact (margin ~ N(30, 10²))', 'half = 1.96 * math.sqrt(p * (1 - p) / N)\nexact = 0.5 * (1 - math.erf(3 / math.sqrt(2)))\nprint(round(p, 5), round(half, 5), round(exact, 5))')]),
    ('Estimate π', '''
        With random.seed(1), throw 1,000,000 points in the unit square and print 4 × (fraction inside the quarter circle), rounded to 3 decimals.
    ''', 'import random\nrandom.seed(1)\nN = 1000000\nprint(round(4 * sum(1 for _ in range(N) if random.random() ** 2 + random.random() ** 2 < 1) / N, 3))', 'Area ratio π/4.'),
    ('Monte Carlo method?', 'Estimate a quantity by simulating random scenarios many times; error shrinks like 1/√N.'))

M('m260-m05', {'m260.markov': 'Markov chains', 'm260.stationary': 'stationary distributions and absorption', 'm260.random-walk': 'random walks'})

L('Markov chains', 18, ['m260.markov'], [
    ('Memoryless transitions', '''
        A **Markov chain** moves between states; the next state depends only on the current one, with transition probabilities Pᵢⱼ (rows sum to 1 in this course's convention).

        Distribution after n steps: πₙ = π₀Pⁿ.

        Models: machine up/down states, customer loyalty, weather, board games, text generation, queue lengths.
    ''', 'Machine states', '''
        P = [[0.9, 0.1], [0.6, 0.4]]  ## up→up, up→down; down→up, down→down
        pi = [1.0, 0.0]
        for n in range(1, 6):
            pi = [pi[0] * P[0][0] + pi[1] * P[1][0], pi[0] * P[0][1] + pi[1] * P[1][1]]
            print(n, [round(v, 4) for v in pi])
    '''),
    ('Simulating a chain', '''
        Simulate by drawing the next state from the current row's probabilities. Long runs reproduce the matrix calculation, and simulations handle complications (time-varying rates, costs per state) easily.
    ''', 'Simulated time up', '''
        import random
        random.seed(17)
        P = {"up": [("up", 0.9), ("down", 0.1)], "down": [("up", 0.6), ("down", 0.4)]}
        s, up = "up", 0
        N = 200000
        for _ in range(N):
            u, acc = random.random(), 0.0
            for nxt, p in P[s]:
                acc += p
                if u < acc:
                    s = nxt
                    break
            up += s == "up"
        print(round(up / N, 4))
    ''')],
    [P('P(up after 1 step | up now)', 0.9, 'Row entry.'),
     P('P(up after 2 steps | up now)', 0.87, '0.9·0.9 + 0.1·0.6.'),
     P('Rows of a transition matrix sum to...', 1, 'Probabilities of the next state.')],
    [('The Markov property says the future depends on...', ['only the current state', 'the full history'], 0, ''),
     ('After n steps the distribution is...', ['π₀Pⁿ', 'π₀ + nP'], 0, '')],
    ('Text chain', [
        ('Word transitions from a tiny corpus', 'import random\nrandom.seed(3)\nwords = "the motor turns the shaft and the shaft turns the gear and the gear turns the wheel".split()\nnext_words = {}\nfor a, b in zip(words, words[1:]):\n    next_words.setdefault(a, []).append(b)'),
        ('Generate 8 words starting from "the"', 'w, out = "the", ["the"]\nfor _ in range(7):\n    w = random.choice(next_words.get(w, words))\n    out.append(w)\nprint(" ".join(out))')]),
    ('Two-step probability', '''
        With P = [[0.7, 0.3], [0.2, 0.8]], print P(state 1 after 2 steps | state 0 now).
    ''', 'print(round(0.7 * 0.3 + 0.3 * 0.8, 10))', 'Sum over the middle state.'),
    ('Markov chain?', 'A process where the next state depends only on the current state, via a transition matrix.'))

L('Stationary distributions and absorption', 20, ['m260.stationary'], [
    ('The long run', '''
        A **stationary distribution** π satisfies π = πP: the chain's long-run share of time in each state.

        For the machine: π_up·0.1 = π_down·0.6 → π = (6/7, 1/7): up 85.7% of the time (availability).

        **Absorbing** states can't be left (finished, failed). Questions: probability of ending in each, expected steps until absorption.
    ''', 'Solving π = πP for two states', '''
        from fractions import Fraction as F
        a, b = F(1, 10), F(6, 10)  ## up→down, down→up
        print(b / (a + b), a / (a + b))
    '''),
    ("Gambler's ruin", '''
        Start with $k, bet $1 at a time with win probability p, stop at $0 or $N.

        Fair game (p = ½): P(reach N) = k/N. Slightly unfair games ruin you with near certainty over long play: the house edge compounds.
    ''', 'Ruin probabilities', '''
        def p_win(k, N, p):
            if p == 0.5:
                return k / N
            r = (1 - p) / p
            return (1 - r ** k) / (1 - r ** N)
        for p in (0.5, 0.49, 0.47):
            print(p, round(p_win(50, 100, p), 4))
    ''')],
    [P('Long-run up fraction (four decimals): up→down 0.1, down→up 0.6', '6/7', '0.6/(0.1 + 0.6).', tol=0.0001),
     P('Fair-game P(reach $100 from $25)', 0.25, 'k/N.'),
     P('Stationary share of state 0 for P = [[0.7, 0.3], [0.2, 0.8]]', 0.4, '0.2/(0.3 + 0.2).')],
    [('A stationary distribution satisfies...', ['π = πP', 'πP = 0'], 0, ''),
     ('A slightly unfair game played long enough...', ['ruins the player almost surely', 'evens out'], 0, '')],
    ('Expected steps to finish', [
        ('A 4-stage process; each step advances with probability 0.7, else repeats', 'import random\nrandom.seed(18)\ndef steps():\n    s, n = 0, 0\n    while s < 4:\n        n += 1\n        if random.random() < 0.7:\n            s += 1\n    return n'),
        ('Simulated mean vs exact 4/0.7', 'N = 100000\nprint(round(sum(steps() for _ in range(N)) / N, 3), round(4 / 0.7, 3))')]),
    ('Availability', '''
        A server fails with probability 0.02 per hour and is repaired with probability 0.5 per hour. Print its long-run availability rounded to 5 decimals.
    ''', 'print(round(0.5 / (0.02 + 0.5), 5))', 'Two-state stationary distribution.'),
    ('Stationary distribution?', 'A distribution π with π = πP: the long-run fraction of time spent in each state.'))

L('Random walks', 18, ['m260.random-walk'], [
    ('Steps of ±1', '''
        A simple random walk adds independent ±1 steps. After n steps: mean 0, standard deviation √n. Distance from the start grows like √n, not n.

        Random walks model diffusion, stock prices (in log form), polymer shapes and search algorithms. In 1D and 2D a walk returns to the start with probability 1; in 3D it may wander off forever.
    ''', 'Spread grows like √n', '''
        import random, math
        random.seed(19)
        for n in (100, 400, 1600):
            ends = [sum(random.choice((-1, 1)) for _ in range(n)) for _ in range(2000)]
            print(n, round(math.sqrt(sum(e * e for e in ends) / len(ends)), 2), round(math.sqrt(n), 2))
    '''),
    ('From walks to Brownian motion', '''
        Shrink the steps and speed them up: the walk becomes **Brownian motion**, the basis of diffusion (PHY210), and with drift and volatility, the geometric Brownian motion used in option pricing (MATH340).
    ''', 'A biased walk drifts', '''
        import random
        random.seed(20)
        p, n = 0.52, 10000
        x = sum(1 if random.random() < p else -1 for _ in range(n))
        print(x, round(n * (2 * p - 1)))  ## drift n(2p − 1)
    ''')],
    [P('Standard deviation of a 400-step ±1 walk', 20, '√400.'),
     P('Expected position after 10,000 steps with p = 0.52 (up)', 400, 'n(2p − 1).'),
     P('Steps needed for typical distance 50', 2500, '√n = 50.')],
    [('Typical distance after n random steps grows like...', ['√n', 'n'], 0, ''),
     ('A 3D random walk...', ['may never return', 'always returns'], 0, '')],
    ('First-passage time', [
        ('Steps until a walk first reaches +10 (capped at 100,000)', 'import random\nrandom.seed(21)\ndef first_passage(target=10, cap=100000):\n    x, n = 0, 0\n    while x < target and n < cap:\n        x += random.choice((-1, 1))\n        n += 1\n    return n'),
        ('Median over 2000 walks (the mean is infinite!)', 'times = sorted(first_passage() for _ in range(2000))\nprint(times[1000])')]),
    ('Return probability', '''
        Simulate 5000 walks of 1000 steps (random.seed(2)) and print the fraction that revisit 0 at least once after starting there, rounded to 2 decimals.
    ''', 'import random\nrandom.seed(2)\nhits = 0\nfor _ in range(5000):\n    x = 0\n    for _ in range(1000):\n        x += random.choice((-1, 1))\n        if x == 0:\n            hits += 1\n            break\nprint(round(hits / 5000, 2))', 'In 1D it approaches 1 with more steps.'),
    ('Random walk spread?', 'After n steps the typical distance is √n; with bias it drifts by n(2p − 1).'))
