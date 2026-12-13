# MATH270 Statistics and Data Analysis.

M('m270-m01', {'m270.descriptive': 'descriptive statistics', 'm270.sampling': 'sampling and bias', 'm270.sampling-dist': 'sampling distributions and standard error'})

L('Descriptive statistics', 15, ['m270.descriptive'], [
    ('Summarising data', '''
        - Centre: **mean** (sensitive to outliers), **median** (robust)
        - Spread: **standard deviation**, **IQR** (Q3 − Q1, robust)
        - Shape: skew (long tail one side), outliers

        Income, house prices and response times are skewed: report the median. Sample standard deviation divides by n − 1 (Bessel's correction).
    ''', 'Mean vs median with an outlier', '''
        import statistics as st
        times = [120, 135, 128, 140, 131, 125, 2400]  ## ms, one stalled request
        print(round(st.mean(times), 1), st.median(times), round(st.stdev(times), 1))
    '''),
    ('Percentiles', '''
        The p-th percentile has p% of the data below it. Service-level targets use high percentiles (p95, p99) because averages hide the slow cases users actually notice.
    ''', 'Latency percentiles', '''
        import random
        random.seed(1)
        lat = sorted(random.lognormvariate(4.8, 0.5) for _ in range(10000))
        pct = lambda p: lat[int(p / 100 * (len(lat) - 1))]
        print(round(sum(lat) / len(lat), 1), round(pct(50), 1), round(pct(95), 1), round(pct(99), 1))
    ''')],
    [P('Median of 3, 9, 4, 7, 100', 7, 'Sort: 3, 4, 7, 9, 100.'),
     P('Mean of 3, 9, 4, 7, 100', 24.6, '123/5.'),
     P('IQR when Q1 = 12 and Q3 = 30', 18, 'Q3 − Q1.'),
     P('Sample variance of 2, 4, 6', 4, 'Σ(x − 4)²/(n − 1) = 8/2.')],
    [('For skewed data, the better centre is...', ['the median', 'the mean'], 0, ''),
     ('Why report p99 latency?', ['Averages hide the slow tail', 'It is always smaller'], 0, '')],
    ('Summary function', [
        ('Five-number summary', 'def summary(xs):\n    s = sorted(xs)\n    q = lambda p: s[round(p * (len(s) - 1))]\n    return s[0], q(0.25), q(0.5), q(0.75), s[-1]'),
        ('Summarise measured shaft diameters (mm)', 'd = [24.98, 25.01, 25.00, 24.99, 25.03, 25.02, 24.97, 25.00, 25.01, 25.12]\nprint(summary(d))')]),
    ('Outlier rule', '''
        Using Q1 = 24.99, Q3 = 25.01 (IQR rule: beyond 1.5·IQR), print the upper fence rounded to 2 decimals.
    ''', 'print(round(25.01 + 1.5 * (25.01 - 24.99), 2))', 'Q3 + 1.5·IQR.'),
    ('Mean vs median?', 'The mean is pulled by outliers; the median is robust and better for skewed data.'))

L('Sampling and bias', 18, ['m270.sampling'], [
    ('Who you measure decides what you learn', '''
        A **sample** stands in for a population. Random sampling makes it representative on average.

        Common biases:
        - **Selection**: who gets in (online polls, volunteers)
        - **Survivorship**: only seeing survivors (successful startups, returning planes)
        - **Non-response**: who answers differs from who doesn't
        - **Measurement**: leading questions, miscalibrated instruments

        A huge biased sample is worse than a small random one: more data doesn't fix bias.
    ''', 'Survivorship in funds', '''
        import random
        random.seed(2)
        funds = [random.gauss(0.0, 0.15) for _ in range(1000)]  ## true average return 0
        survivors = [r for r in funds if r > -0.1]  ## closed funds disappear from the database
        print(round(sum(funds) / len(funds), 4), round(sum(survivors) / len(survivors), 4))
    '''),
    ('Stratified sampling', '''
        Split the population into groups (strata) and sample each in proportion. It guarantees representation and usually reduces variance. Quality control samples from each production shift, not just the day shift.
    ''', 'Random vs stratified estimates', '''
        import random, statistics as st
        random.seed(3)
        shifts = {"day": [random.gauss(10, 1) for _ in range(600)], "night": [random.gauss(14, 1) for _ in range(400)]}
        everyone = shifts["day"] + shifts["night"]
        rand_est = [st.mean(random.sample(everyone, 20)) for _ in range(2000)]
        strat_est = [0.6 * st.mean(random.sample(shifts["day"], 12)) + 0.4 * st.mean(random.sample(shifts["night"], 8)) for _ in range(2000)]
        print(round(st.stdev(rand_est), 3), round(st.stdev(strat_est), 3))
    ''')],
    [P('Night share of a 20-item stratified sample (60/40 split)', 8, '0.4 × 20.'),
     P('True mean of the shift population (day 10 ×600, night 14 ×400)', 11.6, '(6000 + 5600)/1000.')],
    [('Does a larger biased sample fix the bias?', ['No', 'Yes'], 0, ''),
     ('Survivorship bias comes from...', ['seeing only the cases that lasted', 'random noise'], 0, '')],
    ('Polling simulation', [
        ('A population where 52% support a policy; supporters are twice as likely to answer', 'import random\nrandom.seed(4)\npop = [1] * 5200 + [0] * 4800'),
        ('Unbiased random sample vs voluntary responses', 'rand = random.sample(pop, 500)\nvol = [p for p in pop if random.random() < (0.2 if p else 0.1)]\nprint(round(sum(rand) / len(rand), 3), round(sum(vol) / len(vol), 3), len(vol))')]),
    ('Reweighting', '''
        A survey got 70% responses from group A (mean 8) and 30% from group B (mean 4), but the population is 50/50. Print the reweighted mean.
    ''', 'print(0.5 * 8 + 0.5 * 4)', 'Weight by population shares.'),
    ('Why random sampling?', 'It makes the sample representative on average, avoiding selection bias.'))

L('Sampling distributions', 18, ['m270.sampling-dist'], [
    ('Estimates vary', '''
        A sample mean is itself random: another sample gives another value. Its distribution (the **sampling distribution**) has standard deviation

        **standard error** SE = σ/√n

        and is approximately normal for moderate n (CLT). For a proportion: SE = √(p(1 − p)/n).

        Every estimate deserves its SE.
    ''', 'Seeing the sampling distribution', '''
        import random, statistics as st
        random.seed(5)
        pop = [random.expovariate(1 / 30) for _ in range(100000)]  ## skewed, mean 30
        means = [st.mean(random.sample(pop, 50)) for _ in range(3000)]
        print(round(st.mean(means), 2), round(st.stdev(means), 3), round(st.pstdev(pop) / 50 ** 0.5, 3))
    '''),
    ('The bootstrap', '''
        No formula for the SE of a median or a ratio? **Bootstrap**: resample your data with replacement many times, recompute the statistic each time, and use the spread of those values.
    ''', 'Bootstrap SE of a median', '''
        import random, statistics as st
        random.seed(6)
        data = [12, 15, 9, 22, 18, 14, 30, 11, 16, 13, 19, 25]
        boots = [st.median(random.choices(data, k=len(data))) for _ in range(5000)]
        print(st.median(data), round(st.stdev(boots), 3))
    ''')],
    [P('SE of a mean: σ = 30, n = 100', 3, 'σ/√n.'),
     P('SE (four decimals) of a proportion p = 0.4, n = 600', 'math.sqrt(0.24/600)', '√(p(1 − p)/n).', tol=0.0001),
     P('n to halve an SE that is 4 at n = 25', 100, '4× the sample.')],
    [('Standard error measures...', ['how much an estimate varies between samples', 'the spread of the data'], 0, ''),
     ('Bootstrap resamples...', ['the data with replacement', 'a new population'], 0, '')],
    ('Bootstrap a ratio', [
        ('Fuel used and distance for 10 trips', 'import random, statistics as st\nrandom.seed(7)\nfuel = [5.1, 4.8, 6.0, 5.5, 4.9, 5.7, 6.2, 5.0, 5.3, 5.9]\nkm = [70, 66, 85, 74, 69, 80, 88, 71, 72, 83]\nratio = lambda idx: sum(fuel[i] for i in idx) / sum(km[i] for i in idx) * 100'),
        ('Litres per 100 km and its bootstrap SE', 'est = ratio(range(10))\nboots = [ratio(random.choices(range(10), k=10)) for _ in range(5000)]\nprint(round(est, 3), round(st.stdev(boots), 3))')]),
    ('Proportion SE', '''
        In a sample of 400 parts, 36 are defective. Print the proportion and its SE, rounded to 4 decimals.
    ''', 'import math\np = 36 / 400\nprint(round(p, 4), round(math.sqrt(p * (1 - p) / 400), 4))', '√(p(1 − p)/n).'),
    ('Standard error?', 'The standard deviation of an estimate across samples; for a mean σ/√n.'))

M('m270-m02', {'m270.ci': 'confidence intervals', 'm270.hypothesis': 'hypothesis tests and p-values', 'm270.effect-size': 'effect size, power and multiple testing'})

L('Confidence intervals', 20, ['m270.ci'], [
    ('A range, not a point', '''
        95% CI for a mean: x̄ ± t* · s/√n (t* ≈ 1.96 for large n; larger for small n, from the t distribution).

        Interpretation: the **procedure** captures the true value in 95% of repeated samples. It is not "95% probability the true value is in this particular interval" (that's a Bayesian statement).

        Wider interval = more uncertainty. Width shrinks like 1/√n.
    ''', 'A CI for a mean', '''
        import statistics as st, math
        data = [9.8, 10.2, 10.1, 9.7, 10.4, 10.0, 9.9, 10.3, 10.1, 9.6, 10.2, 10.0]
        m, s, n = st.mean(data), st.stdev(data), len(data)
        t = 2.201  ## t* for 11 degrees of freedom, 95%
        print(round(m, 3), round(m - t * s / math.sqrt(n), 3), round(m + t * s / math.sqrt(n), 3))
    '''),
    ('Coverage by simulation', '''
        Check the meaning directly: draw many samples from a known population, build an interval from each, count how often they contain the truth.
    ''', 'Coverage check', '''
        import random, statistics as st, math
        random.seed(8)
        hits = 0
        for _ in range(4000):
            xs = [random.gauss(50, 10) for _ in range(40)]
            m, s = st.mean(xs), st.stdev(xs)
            hits += abs(m - 50) < 2.023 * s / math.sqrt(40)
        print(hits / 4000)
    ''')],
    [P('95% half-width (large n): s = 10, n = 100', 1.96, '1.96·10/10.'),
     P('Factor the CI width shrinks when n quadruples', 0.5, '1/√4.'),
     P('95% CI lower bound: mean 50, SE 2 (large n, two decimals)', 46.08, '50 − 1.96·2.', tol=0.005)],
    [('A 95% CI means...', ['the method captures the truth 95% of the time', 'the truth is 95% likely to be in this interval'], 0, ''),
     ('Small samples use t* that is...', ['larger than 1.96', 'smaller than 1.96'], 0, 'Extra uncertainty from estimating σ.')],
    ('CI for a proportion', [
        ('Wilson interval, better than the simple one for small samples', 'import math\ndef wilson(k, n, z=1.96):\n    p = k / n\n    d = 1 + z * z / n\n    c = (p + z * z / (2 * n)) / d\n    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d\n    return round(c - h, 4), round(c + h, 4)'),
        ('3 failures in 50 tests, and 0 in 30', 'print(wilson(3, 50), wilson(0, 30))')]),
    ('Margin of error', '''
        A poll of 1000 finds 52%. Print the 95% margin of error in percentage points (1.96·√(p(1 − p)/n)·100), rounded to 2 decimals.
    ''', 'import math\nprint(round(1.96 * math.sqrt(0.52 * 0.48 / 1000) * 100, 2))', 'Normal approximation.'),
    ('What does 95% confidence mean?', 'The interval-building procedure captures the true value in 95% of repeated samples.'))

L('Hypothesis tests', 20, ['m270.hypothesis'], [
    ('Could it be chance?', '''
        1. Null hypothesis H₀: no effect
        2. Test statistic, e.g. t = (x̄ − μ₀)/(s/√n)
        3. **p-value**: probability of a result at least this extreme **if H₀ were true**
        4. Small p (< α, often 0.05): evidence against H₀

        A p-value is **not** the probability H₀ is true, and "not significant" does not mean "no effect".
    ''', 'A one-sample t-test', '''
        import statistics as st, math
        data = [10.4, 10.6, 10.1, 10.8, 10.5, 10.3, 10.7, 10.2]  ## spec mean 10.0
        n, m, s = len(data), st.mean(data), st.stdev(data)
        t = (m - 10.0) / (s / math.sqrt(n))
        print(round(m, 4), round(t, 3))  ## far beyond ~2.36 (df 7)
    '''),
    ('Permutation tests', '''
        A test needing no distribution assumptions: shuffle the group labels many times and see how often the shuffled difference is as big as the real one. That fraction is the p-value.
    ''', 'Permutation test for two designs', '''
        import random
        random.seed(9)
        a = [31, 28, 35, 33, 30, 29, 34]
        b = [36, 38, 33, 40, 37, 35, 39]
        obs = sum(b) / 7 - sum(a) / 7
        pooled = a + b
        count = 0
        for _ in range(20000):
            random.shuffle(pooled)
            if sum(pooled[7:]) / 7 - sum(pooled[:7]) / 7 >= obs:
                count += 1
        print(round(obs, 3), count / 20000)
    ''')],
    [P('t (three decimals): mean 10.45, s = 0.2449, n = 8, μ₀ = 10', '(0.45)/(0.2449/math.sqrt(8))', '(x̄ − μ₀)/(s/√n).', tol=0.001),
     P('z-test statistic: x̄ = 52, μ₀ = 50, σ = 8, n = 64', 2, '2/(8/8).'),
     P('Two-sided p (four decimals) for z = 2', '1-math.erf(2/math.sqrt(2))', '2(1 − Φ(2)).', tol=0.0001)],
    [('A p-value is the probability of...', ['data this extreme if H₀ were true', 'H₀ being true'], 0, ''),
     ('"Not significant" means...', ['not enough evidence to reject H₀', 'no effect exists'], 0, '')],
    ('Two-sample t-test', [
        ("Welch's t for two groups", 'import statistics as st, math\na = [31, 28, 35, 33, 30, 29, 34]\nb = [36, 38, 33, 40, 37, 35, 39]\nse = math.sqrt(st.variance(a) / len(a) + st.variance(b) / len(b))'),
        ('t statistic', 'print(round((st.mean(b) - st.mean(a)) / se, 3))')]),
    ('Coin test', '''
        A coin gives 62 heads in 100 flips. Print the z statistic (p₀ = 0.5) and the two-sided p-value, rounded to 4 decimals.
    ''', 'import math\nz = (0.62 - 0.5) / math.sqrt(0.25 / 100)\nprint(round(z, 4), round(1 - math.erf(z / math.sqrt(2)), 4))', 'SE under H₀ is √(0.25/100).'),
    ('p-value?', 'The probability, assuming H₀ is true, of a result at least as extreme as the one observed.'))

L('Effect size, power and multiple testing', 18, ['m270.effect-size'], [
    ('Significant is not the same as important', '''
        With huge samples, trivial differences become "significant". Report the **effect size** (difference in means, or Cohen's d = difference/σ) and its CI.

        **Power**: probability of detecting a real effect. Small samples have low power: true effects get missed and the ones that pass are exaggerated.

        **Multiple testing**: run 20 tests on noise at α = 0.05 and expect one false positive. Correct (Bonferroni: α/m) or pre-register hypotheses.
    ''', 'Twenty tests on pure noise', '''
        import random, statistics as st, math
        random.seed(10)
        false_pos = 0
        for _ in range(20):
            a = [random.gauss(0, 1) for _ in range(30)]
            b = [random.gauss(0, 1) for _ in range(30)]
            t = (st.mean(a) - st.mean(b)) / math.sqrt(st.variance(a) / 30 + st.variance(b) / 30)
            false_pos += abs(t) > 2.0
        print(false_pos)
    '''),
    ('Planning sample size', '''
        For a two-group comparison with 80% power at α = 0.05: n per group ≈ 16/d². Detecting d = 0.2 (small) needs ~400 per group; d = 0.8 (large) ~25.
    ''', 'Power by simulation', '''
        import random, statistics as st, math
        random.seed(11)
        def power(d, n, trials=1000):
            hits = 0
            for _ in range(trials):
                a = [random.gauss(0, 1) for _ in range(n)]
                b = [random.gauss(d, 1) for _ in range(n)]
                t = (st.mean(b) - st.mean(a)) / math.sqrt(st.variance(a) / n + st.variance(b) / n)
                hits += t > 1.96 or t < -1.96
            return hits / trials
        print(power(0.5, 20), power(0.5, 64))
    ''')],
    [P("Cohen's d: means differ by 3, σ = 6", 0.5, '3/6.'),
     P('Bonferroni α for 10 tests at 0.05', 0.005, 'α/m.'),
     P('n per group for d = 0.5 at 80% power (16/d²)', 64, '16/0.25.'),
     P('Expected false positives in 40 null tests at α = 0.05', 2, '40 × 0.05.')],
    [('With a very large sample, a tiny effect can be...', ['statistically significant but unimportant', 'never significant'], 0, ''),
     ('Low-power studies tend to...', ['miss real effects and exaggerate the ones they find', 'be more reliable'], 0, '')],
    ('Bonferroni in practice', [
        ('p-values from 8 sensor comparisons', 'ps = [0.003, 0.04, 0.012, 0.2, 0.049, 0.0004, 0.6, 0.03]\nalpha = 0.05'),
        ('Which survive uncorrected vs Bonferroni?', 'print([i for i, p in enumerate(ps) if p < alpha], [i for i, p in enumerate(ps) if p < alpha / len(ps)])')]),
    ('Sample size', '''
        Print the per-group sample size for detecting d = 0.3 with the 16/d² rule, rounded up.
    ''', 'import math\nprint(math.ceil(16 / 0.3 ** 2))', '16/0.09.'),
    ('Why correct for multiple tests?', 'Each test at α = 0.05 has a 5% false-positive rate, so many tests produce false discoveries.'))

M('m270-m03', {'m270.regression': 'simple linear regression', 'm270.multiple-reg': 'multiple regression', 'm270.overfitting': 'validation and overfitting'})

L('Simple linear regression', 18, ['m270.regression'], [
    ('Fitting a line', '''
        y = a + bx by least squares: b = Σ(x − x̄)(y − ȳ)/Σ(x − x̄)², a = ȳ − bx̄.

        - R² = fraction of variance explained
        - Residual plots reveal curvature, funnels (changing spread), outliers
        - The slope has a standard error and CI too

        Regression describes association; it does not by itself prove causation.
    ''', 'Fit and R²', '''
        xs = [1, 2, 3, 4, 5, 6, 7, 8]
        ys = [2.3, 4.1, 6.4, 7.9, 10.2, 11.8, 14.1, 16.2]
        n = len(xs)
        mx, my = sum(xs) / n, sum(ys) / n
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        a = my - b * mx
        ss_res = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys))
        ss_tot = sum((y - my) ** 2 for y in ys)
        print(round(a, 4), round(b, 4), round(1 - ss_res / ss_tot, 5))
    '''),
    ("Anscombe's lesson", '''
        Four very different data sets can share the same mean, variance, correlation and regression line. Always **plot** (or at least inspect residuals) before trusting a fit.
    ''', 'Same line, different story', '''
        x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
        y1 = [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]
        y2 = [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]
        def fit(xs, ys):
            n = len(xs)
            mx, my = sum(xs) / n, sum(ys) / n
            b = sum((p - mx) * (q - my) for p, q in zip(xs, ys)) / sum((p - mx) ** 2 for p in xs)
            return round(my - b * mx, 2), round(b, 3)
        print(fit(x, y1), fit(x, y2))  ## y2 is a perfect curve, not a line
    ''')],
    [P('Slope through (0, 1), (2, 5), (4, 9)', 2, 'Exact line.'),
     P('Intercept of that line', 1, 'a = ȳ − bx̄ = 5 − 4.'),
     P('R² for a perfect linear fit', 1, 'No residual.')],
    [('Two data sets with the same regression line...', ['can look completely different', 'must look alike'], 0, 'Anscombe.'),
     ('Regression alone shows...', ['association', 'causation'], 0, '')],
    ('Slope uncertainty', [
        ('Fit and residual standard error', 'import math\nxs = [1, 2, 3, 4, 5, 6, 7, 8]\nys = [2.3, 4.1, 6.4, 7.9, 10.2, 11.8, 14.1, 16.2]\nn = len(xs)\nmx, my = sum(xs) / n, sum(ys) / n\nsxx = sum((x - mx) ** 2 for x in xs)\nb = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx\na = my - b * mx\ns = math.sqrt(sum((y - a - b * x) ** 2 for x, y in zip(xs, ys)) / (n - 2))'),
        ('95% CI for the slope (t* = 2.447 for 6 df)', 'se = s / math.sqrt(sxx)\nprint(round(b, 4), round(b - 2.447 * se, 4), round(b + 2.447 * se, 4))')]),
    ('Prediction', '''
        Using a = 0.2 and b = 1.98, print the predicted y at x = 10.
    ''', 'print(round(0.2 + 1.98 * 10, 2))', 'a + bx.'),
    ('Why plot before fitting?', 'Very different data can share the same summary statistics and line (Anscombe).'))

L('Multiple regression', 20, ['m270.multiple-reg'], [
    ('Several predictors', '''
        y = b₀ + b₁x₁ + b₂x₂ + … solved by least squares (the normal equations from MATH240).

        Each coefficient is the effect of its variable **holding the others fixed**. Leaving out a variable that affects both x and y biases the coefficient (omitted-variable bias).

        Categorical predictors enter as 0/1 dummy variables.
    ''', 'House price with two predictors', '''
        data = [(120, 3, 250), (150, 3, 300), (180, 4, 360), (100, 2, 200), (200, 4, 395), (130, 3, 265)]  ## m², rooms, k$
        X = [[1, s, r] for s, r, _ in data]
        y = [p for _, _, p in data]
        XtX = [[sum(X[k][i] * X[k][j] for k in range(6)) for j in range(3)] for i in range(3)]
        Xty = [sum(X[k][i] * y[k] for k in range(6)) for i in range(3)]
        M = [XtX[i] + [Xty[i]] for i in range(3)]
        for c in range(3):
            for r in range(3):
                if r != c:
                    f = M[r][c] / M[c][c]
                    M[r] = [M[r][k] - f * M[c][k] for k in range(4)]
        print([round(M[i][3] / M[i][i], 3) for i in range(3)])
    '''),
    ('Collinearity', '''
        When predictors are strongly correlated (floor area and number of rooms), coefficients become unstable: small data changes swing them wildly, even though predictions stay fine.

        Check correlations between predictors; consider dropping or combining them.
    ''', 'Omitted-variable bias', '''
        import random
        random.seed(12)
        rows = []
        for _ in range(2000):
            skill = random.gauss(0, 1)
            hours = 5 + 2 * skill + random.gauss(0, 1)  ## skilled people also practise more
            score = 50 + 3 * hours + 10 * skill + random.gauss(0, 3)
            rows.append((hours, score))
        mh = sum(h for h, _ in rows) / len(rows)
        ms = sum(s for _, s in rows) / len(rows)
        b = sum((h - mh) * (s - ms) for h, s in rows) / sum((h - mh) ** 2 for h, _ in rows)
        print(round(b, 2))  ## true effect of an hour is 3
    ''')],
    [P('Prediction: b = (10, 1.8, 5), area 150, rooms 3', 295, '10 + 270 + 15.'),
     P('Dummy coding: categories needed for 4 groups', 3, 'One baseline.'),
     P('True effect of an extra practice hour in the simulation', 3, 'The coefficient in the generating model.')],
    [('A multiple-regression coefficient is the effect...', ['holding the other predictors fixed', 'ignoring the others'], 0, ''),
     ('Strongly correlated predictors make coefficients...', ['unstable', 'more precise'], 0, '')],
    ('Fixing omitted-variable bias', [
        ('Regenerate the data with skill observed', 'import random\nrandom.seed(12)\nrows = []\nfor _ in range(2000):\n    skill = random.gauss(0, 1)\n    hours = 5 + 2 * skill + random.gauss(0, 1)\n    rows.append((1.0, hours, skill, 50 + 3 * hours + 10 * skill + random.gauss(0, 3)))'),
        ('Regress score on hours and skill together', 'X = [r[:3] for r in rows]\ny = [r[3] for r in rows]\nA = [[sum(x[i] * x[j] for x in X) for j in range(3)] for i in range(3)]\nb = [sum(x[i] * t for x, t in zip(X, y)) for i in range(3)]\nM = [A[i] + [b[i]] for i in range(3)]\nfor c in range(3):\n    for r in range(3):\n        if r != c:\n            f = M[r][c] / M[c][c]\n            M[r] = [M[r][k] - f * M[c][k] for k in range(4)]\nprint([round(M[i][3] / M[i][i], 2) for i in range(3)])')]),
    ('Dummy variable', '''
        A model: cost = 120 + 0.8·km + 35·(is_truck). Print the cost of a 200 km truck trip.
    ''', 'print(120 + 0.8 * 200 + 35 * 1)', 'Dummy = 1 for trucks.'),
    ('Omitted-variable bias?', 'Leaving out a variable that affects both a predictor and the outcome distorts that predictor’s coefficient.'))

L('Validation and overfitting', 20, ['m270.overfitting'], [
    ('Fitting noise', '''
        A flexible model can fit training data perfectly and predict badly: it has memorised the noise.

        Guard against it:
        - **Hold-out** test data never used for fitting or choosing
        - **Cross-validation**: rotate which fold is held out
        - Prefer simpler models unless the complex one clearly predicts better
        - Regularisation: penalise large coefficients
    ''', 'Training vs test error by polynomial degree', '''
        import random
        random.seed(13)
        f = lambda x: 2 * x + 1
        train = [(x / 10, f(x / 10) + random.gauss(0, 0.3)) for x in range(0, 20, 2)]
        test = [(x / 10, f(x / 10) + random.gauss(0, 0.3)) for x in range(1, 20, 2)]
        def fit(pts, deg):
            X = [[x ** k for k in range(deg + 1)] for x, _ in pts]
            A = [[sum(r[i] * r[j] for r in X) for j in range(deg + 1)] for i in range(deg + 1)]
            b = [sum(r[i] * y for r, (_, y) in zip(X, pts)) for i in range(deg + 1)]
            M = [A[i] + [b[i]] for i in range(deg + 1)]
            n = deg + 1
            for c in range(n):
                p = max(range(c, n), key=lambda r: abs(M[r][c]))
                M[c], M[p] = M[p], M[c]
                for r in range(n):
                    if r != c:
                        q = M[r][c] / M[c][c]
                        M[r] = [M[r][k] - q * M[c][k] for k in range(n + 1)]
            return [M[i][n] / M[i][i] for i in range(n)]
        mse = lambda c, pts: sum((y - sum(ci * x ** k for k, ci in enumerate(c))) ** 2 for x, y in pts) / len(pts)
        for deg in (1, 3, 8):
            c = fit(train, deg)
            print(deg, round(mse(c, train), 4), round(mse(c, test), 4))
    '''),
    ('Leakage', '''
        If information from the test set sneaks into training (normalising with the full data's mean, choosing features after looking at all results), test scores become optimistic lies. In time series, always validate on **later** data than you trained on.
    ''', 'k-fold cross-validation', '''
        import random
        random.seed(14)
        data = [(x, 3 * x + random.gauss(0, 1)) for x in [random.uniform(0, 10) for _ in range(50)]]
        k, errs = 5, []
        for i in range(k):
            test = data[i::k]
            train = [d for j, d in enumerate(data) if j % k != i]
            mx = sum(x for x, _ in train) / len(train)
            my = sum(y for _, y in train) / len(train)
            b = sum((x - mx) * (y - my) for x, y in train) / sum((x - mx) ** 2 for x, _ in train)
            a = my - b * mx
            errs.append(sum((y - a - b * x) ** 2 for x, y in test) / len(test))
        print([round(e, 3) for e in errs], round(sum(errs) / k, 3))
    ''')],
    [P('Folds held out once each in 10-fold CV', 10, 'Each fold is a test set once.'),
     P('Training points per fold in 5-fold CV of 50 points', 40, '4/5 of the data.'),
     P('Noise variance the best possible test MSE approaches (σ = 0.3, four decimals)', 0.09, 'σ².', tol=0.0001)],
    [('Overfitting shows up as...', ['low training error, high test error', 'high training error'], 0, ''),
     ('For time series, validate on...', ['later data than training', 'random earlier points'], 0, '')],
    ('Ridge regularisation', [
        ('Fit a degree-6 polynomial with a penalty λ on the coefficients', 'import random\nrandom.seed(15)\npts = [(x / 10, 2 * (x / 10) + 1 + random.gauss(0, 0.3)) for x in range(0, 20, 2)]\ntest = [(x / 10, 2 * (x / 10) + 1 + random.gauss(0, 0.3)) for x in range(1, 20, 2)]\ndef ridge(lam, deg=6):\n    n = deg + 1\n    X = [[x ** k for k in range(n)] for x, _ in pts]\n    A = [[sum(r[i] * r[j] for r in X) + (lam if i == j and i > 0 else 0) for j in range(n)] for i in range(n)]\n    b = [sum(r[i] * y for r, (_, y) in zip(X, pts)) for i in range(n)]\n    M = [A[i] + [b[i]] for i in range(n)]\n    for c in range(n):\n        p = max(range(c, n), key=lambda r: abs(M[r][c]))\n        M[c], M[p] = M[p], M[c]\n        for r in range(n):\n            if r != c:\n                q = M[r][c] / M[c][c]\n                M[r] = [M[r][k] - q * M[c][k] for k in range(n + 1)]\n    return [M[i][n] / M[i][i] for i in range(n)]'),
        ('Test error for several penalties', 'mse = lambda c: sum((y - sum(ci * x ** k for k, ci in enumerate(c))) ** 2 for x, y in test) / len(test)\nfor lam in (0.0, 0.01, 0.1, 1.0):\n    print(lam, round(mse(ridge(lam)), 4))')]),
    ('Hold-out split', '''
        Split 200 rows 80/20 in time order. Print the index ranges for training and test as `0-159 160-199`.
    ''', 'n = 200\ncut = int(n * 0.8)\nprint(f"0-{cut - 1} {cut}-{n - 1}")', 'Later data for testing.'),
    ('How do you detect overfitting?', 'Compare error on held-out data: good training error with poor test error means overfitting.'))

M('m270-m04', {'m270.bayesian': 'Bayesian estimation', 'm270.experiments': 'experimental design', 'm270.causation': 'correlation and causation'})

L('Bayesian estimation', 20, ['m270.bayesian'], [
    ('Beliefs as distributions', '''
        Start with a **prior** over the unknown, multiply by the **likelihood** of the data, normalise: the **posterior**.

        Beta-binomial: prior Beta(a, b) for a success rate, observe k successes in n trials → posterior Beta(a + k, b + n − k). Posterior mean (a + k)/(a + b + n).

        Bayesian intervals do mean "95% probability the value is in here" (given the model and prior).
    ''', 'Updating a defect rate', '''
        a, b = 1, 1  ## uniform prior
        for k, n in [(2, 50), (1, 50), (4, 100)]:
            a, b = a + k, b + n - k
            print(a, b, round(a / (a + b), 4))
    '''),
    ('Grid approximation', '''
        For any model, evaluate prior × likelihood on a grid of parameter values and normalise. Simple, transparent, and fine in one or two dimensions.
    ''', 'Posterior on a grid', '''
        import math
        grid = [i / 1000 for i in range(1, 1000)]
        k, n = 7, 120
        post = [p ** k * (1 - p) ** (n - k) for p in grid]
        z = sum(post)
        post = [v / z for v in post]
        mean = sum(p * w for p, w in zip(grid, post))
        cdf, lo, hi = 0.0, None, None
        for p, w in zip(grid, post):
            cdf += w
            if lo is None and cdf >= 0.025:
                lo = p
            if hi is None and cdf >= 0.975:
                hi = p
        print(round(mean, 4), lo, hi)
    ''')],
    [P('Posterior mean with Beta(1, 1) prior, 3 successes in 10 (four decimals)', '4/12', '(1 + 3)/(2 + 10).', tol=0.0001),
     P('Posterior a after Beta(2, 8) prior and 5 successes in 20', 7, 'a + k.'),
     P('Posterior b in the same update', 23, 'b + n − k.')],
    [('Posterior ∝', ['prior × likelihood', 'prior + likelihood'], 0, ''),
     ('With lots of data, the prior matters...', ['less', 'more'], 0, '')],
    ('A/B test the Bayesian way', [
        ('Posteriors for two conversion rates (uniform priors)', 'import random\nrandom.seed(16)\nA = (1 + 48, 1 + 952)\nB = (1 + 63, 1 + 937)'),
        ('Probability B beats A by sampling the posteriors', 'N = 100000\nwins = sum(1 for _ in range(N) if random.betavariate(*B) > random.betavariate(*A))\nprint(round(wins / N, 3))')]),
    ('Posterior mean', '''
        Prior Beta(2, 2); observe 9 successes out of 12. Print the posterior mean rounded to 4 decimals.
    ''', 'print(round((2 + 9) / (4 + 12), 4))', '(a + k)/(a + b + n).'),
    ('Bayesian updating?', 'Posterior ∝ prior × likelihood; the posterior becomes the next prior.'))

L('Experimental design', 18, ['m270.experiments'], [
    ('Making comparisons fair', '''
        - **Control group**: what happens without the change
        - **Randomisation**: assign treatments randomly so hidden factors balance out
        - **Blinding**: measurers (and subjects) don't know who got what
        - **Replication**: enough units to see the effect through noise
        - **Blocking**: compare within similar groups (same machine, same day)

        A/B tests online are randomised controlled experiments.
    ''', 'Randomisation balances a hidden factor', '''
        import random
        random.seed(17)
        units = [random.random() < 0.3 for _ in range(1000)]  ## hidden factor (e.g. older machines)
        random.shuffle(units)
        a, b = units[:500], units[500:]
        print(round(sum(a) / 500, 3), round(sum(b) / 500, 3))
    '''),
    ('Factorial designs', '''
        Test several factors at once: a 2×2×2 design (8 runs) reveals each factor's effect **and** their interactions, far more efficiently than changing one factor at a time.
    ''', 'A 2×2 design', '''
        runs = {(-1, -1): 52, (1, -1): 60, (-1, 1): 55, (1, 1): 71}  ## temperature, pressure → yield
        A = sum(v * a for (a, b), v in runs.items()) / 2
        B = sum(v * b for (a, b), v in runs.items()) / 2
        AB = sum(v * a * b for (a, b), v in runs.items()) / 2
        print(A, B, AB)
    ''')],
    [P('Runs in a full 2³ factorial', 8, '2·2·2.'),
     P('Main effect of A: high runs average 65.5, low runs 53.5', 12, 'Difference of averages.'),
     P('Runs in a 2⁴ factorial', 16, '2⁴.')],
    [('Randomisation protects against...', ['hidden confounders', 'measurement noise'], 0, ''),
     ('Factorial designs reveal...', ['interactions between factors', 'only one factor'], 0, '')],
    ('Paired design', [
        ('Tyre wear: each car gets one tyre of each brand (blocking by car)', 'import statistics as st, math\nbrand_a = [4.1, 3.6, 5.2, 4.8, 3.9, 4.4]\nbrand_b = [4.4, 3.9, 5.6, 5.0, 4.3, 4.6]\nd = [b - a for a, b in zip(brand_a, brand_b)]'),
        ('Paired t vs ignoring the pairing', 't_paired = st.mean(d) / (st.stdev(d) / math.sqrt(6))\nt_unpaired = (st.mean(brand_b) - st.mean(brand_a)) / math.sqrt(st.variance(brand_a) / 6 + st.variance(brand_b) / 6)\nprint(round(t_paired, 3), round(t_unpaired, 3))')]),
    ('Interaction', '''
        Yields: (low, low) 40, (high, low) 50, (low, high) 45, (high, high) 75. Print the AB interaction effect ((75 − 45) − (50 − 40))/2.
    ''', 'print(((75 - 45) - (50 - 40)) / 2)', 'How much A’s effect changes with B.'),
    ('Why randomise?', 'So unknown factors are balanced between groups and differences can be attributed to the treatment.'))

L('Correlation and causation', 18, ['m270.causation'], [
    ('Why correlation can mislead', '''
        X and Y can be correlated because:

        - X causes Y
        - Y causes X (reverse causation)
        - Z causes both (**confounding**): ice-cream sales and drownings both rise with summer heat
        - Selection: only certain cases are observed
        - Chance, especially when many variables are searched

        Randomised experiments break confounding. Without them, reason carefully: timing, dose-response, mechanism, controlling for known confounders.
    ''', 'A confounder at work', '''
        import random, statistics as st
        random.seed(18)
        heat = [random.uniform(10, 35) for _ in range(365)]
        ice = [2 * h + random.gauss(0, 5) for h in heat]
        swims = [0.5 * h + random.gauss(0, 3) for h in heat]
        print(round(st.correlation(ice, swims), 3))
    '''),
    ("Simpson's paradox", '''
        A trend in every subgroup can reverse when the groups are combined, because the groups differ in size and baseline. Always ask which comparison answers your question.
    ''', 'Two treatments, two severity groups', '''
        data = {"mild": {"A": (81, 87), "B": (234, 270)}, "severe": {"A": (192, 263), "B": (55, 80)}}
        for g, d in data.items():
            print(g, {t: round(s / n, 3) for t, (s, n) in d.items()})
        tot = {t: (sum(data[g][t][0] for g in data), sum(data[g][t][1] for g in data)) for t in "AB"}
        print("all", {t: round(s / n, 3) for t, (s, n) in tot.items()})
    ''')],
    [P('Success rate of A in the mild group (three decimals)', '81/87', '81/87.', tol=0.0005),
     P('Overall success rate of B (three decimals)', '289/350', '(234 + 55)/350.', tol=0.0005),
     P('Overall success rate of A (three decimals)', '273/350', '(81 + 192)/350.', tol=0.0005)],
    [('A confounder is...', ['a variable that influences both X and Y', 'a measurement error'], 0, ''),
     ("In Simpson's paradox, A wins in every group but...", ['loses overall', 'wins by more overall'], 0, '')],
    ('Adjusting for a confounder', [
        ('Regenerate the ice-cream data and regress swims on ice cream and heat', 'import random\nrandom.seed(18)\nrows = []\nfor _ in range(365):\n    h = random.uniform(10, 35)\n    rows.append((1.0, 2 * h + random.gauss(0, 5), h, 0.5 * h + random.gauss(0, 3)))'),
        ('Ice-cream coefficient once heat is included (≈ 0)', 'X = [r[:3] for r in rows]\ny = [r[3] for r in rows]\nA = [[sum(x[i] * x[j] for x in X) for j in range(3)] for i in range(3)]\nb = [sum(x[i] * t for x, t in zip(X, y)) for i in range(3)]\nM = [A[i] + [b[i]] for i in range(3)]\nfor c in range(3):\n    for r in range(3):\n        if r != c:\n            f = M[r][c] / M[c][c]\n            M[r] = [M[r][k] - f * M[c][k] for k in range(4)]\nprint([round(M[i][3] / M[i][i], 3) for i in range(3)])')]),
    ('Simpson check', '''
        Print True if treatment A has a higher success rate than B in both groups of the data above but a lower one overall.
    ''', 'mild = 81 / 87 > 234 / 270\nsevere = 192 / 263 > 55 / 80\noverall = 273 / 350 < 289 / 350\nprint(mild and severe and overall)', 'Compare each rate.'),
    ('Why is correlation not causation?', 'Confounders, reverse causation, selection and chance can all produce correlation without a causal link.'))

M('m270-m05', {'m270.time-series': 'time series', 'm270.visualisation': 'honest visualisation', 'm270.misleading': 'how statistics mislead'})

L('Time series', 20, ['m270.time-series'], [
    ('Data in time order', '''
        Time series have **trend**, **seasonality** (repeating cycles) and **noise**, and neighbouring points are correlated (autocorrelation), so ordinary independence assumptions fail.

        Tools: moving averages (smoothing), differencing (removing trend), seasonal averages, exponential smoothing: s_t = αy_t + (1 − α)s_{t−1}.
    ''', 'Moving average and exponential smoothing', '''
        import random, math
        random.seed(19)
        y = [20 + 0.3 * t + 5 * math.sin(2 * math.pi * t / 12) + random.gauss(0, 2) for t in range(48)]
        ma = [sum(y[t - 11:t + 1]) / 12 for t in range(11, 48)]  ## 12-month average removes seasonality
        s, a = y[0], 0.3
        for v in y:
            s = a * v + (1 - a) * s
        print(round(ma[0], 2), round(ma[-1], 2), round(s, 2))
    '''),
    ('Autocorrelation', '''
        Correlation of a series with itself shifted by k steps. Strong lag-12 autocorrelation in monthly data means yearly seasonality. Residuals of a good model should have no autocorrelation left.
    ''', 'Finding the seasonal period', '''
        import random, math
        random.seed(20)
        y = [5 * math.sin(2 * math.pi * t / 12) + random.gauss(0, 1) for t in range(120)]
        m = sum(y) / len(y)
        var = sum((v - m) ** 2 for v in y)
        acf = lambda k: sum((y[t] - m) * (y[t - k] - m) for t in range(k, len(y))) / var
        print(max(range(2, 20), key=acf), round(acf(12), 3), round(acf(6), 3))
    ''')],
    [P('Exponential smoothing: α = 0.3, previous 10, new value 20', 13, '0.3·20 + 0.7·10.'),
     P('Window length to remove monthly-data yearly seasonality', 12, 'One full cycle.'),
     P('Differenced series of 3, 5, 9, 15: last difference', 6, '15 − 9.')],
    [('Time-series data usually violate...', ['independence', 'having a mean'], 0, 'Neighbours are correlated.'),
     ('A strong lag-7 autocorrelation in daily data suggests...', ['weekly seasonality', 'no pattern'], 0, '')],
    ('Forecast with trend and season', [
        ('Synthetic monthly sales', 'import random, math\nrandom.seed(21)\ny = [100 + 2 * t + 15 * math.sin(2 * math.pi * t / 12) + random.gauss(0, 4) for t in range(60)]'),
        ('Seasonal-naive with trend: last year’s same month + 12 months of trend', 'trend = (sum(y[-12:]) - sum(y[-24:-12])) / 12 / 12\nforecast = [y[-12 + m] + 12 * trend for m in range(3)]\nactual = [100 + 2 * t + 15 * math.sin(2 * math.pi * t / 12) for t in range(60, 63)]\nprint([round(f, 1) for f in forecast], [round(a, 1) for a in actual])')]),
    ('Moving average', '''
        Print the 3-point moving averages of [10, 12, 14, 13, 17, 20] as a list rounded to 2 decimals.
    ''', 'y = [10, 12, 14, 13, 17, 20]\nprint([round(sum(y[i:i + 3]) / 3, 2) for i in range(len(y) - 2)])', 'Average each window of three.'),
    ('Parts of a time series?', 'Trend, seasonality and noise, with autocorrelation between neighbouring points.'))

L('Honest visualisation', 15, ['m270.visualisation'], [
    ('Charts that tell the truth', '''
        - Bar charts start at **zero** (bar length encodes value)
        - Line charts may zoom in, but label the axis clearly
        - Use the same scale when comparing panels
        - Show uncertainty: error bars, intervals, individual points
        - Area and 3D effects distort perception
        - Prefer position and length over angle and colour for precise comparison

        The goal is that a reader's first impression matches the numbers.
    ''', 'How a truncated axis exaggerates', '''
        a, b = 96.0, 98.0
        print(round(b / a, 3))  ## real ratio
        base = 95.0
        print(round((b - base) / (a - base), 3))  ## apparent ratio with the axis starting at 95
    '''),
    ('Text charts', '''
        Even without plotting libraries you can sanity-check data with a quick text bar chart: proportional bars make outliers and ordering obvious.
    ''', 'A text bar chart', '''
        sales = {"north": 42, "south": 17, "east": 29, "west": 35}
        top = max(sales.values())
        for k, v in sorted(sales.items(), key=lambda kv: -kv[1]):
            print(f"{k:6} {'#' * round(v / top * 30)} {v}")
    ''')],
    [P('Apparent ratio of 98 vs 96 with the axis starting at 95', 1.5, '3/2.'),
     P('Real ratio of 98 vs 96 (three decimals)', '98/96', 'Divide.', tol=0.0005)],
    [('Bar charts should start at...', ['zero', 'the smallest value'], 0, ''),
     ('Most precise visual encoding?', ['Position along a common scale', 'Colour hue'], 0, '')],
    ('Sparkline', [
        ('Map values to eight block heights', 'blocks = " ▁▂▃▄▅▆▇"\nspark = lambda xs: "".join(blocks[min(7, int((x - min(xs)) / (max(xs) - min(xs) + 1e-12) * 8))] for x in xs)'),
        ('Daily temperatures', 'print(spark([12, 14, 13, 17, 21, 24, 23, 19, 16, 15]))')]),
    ('Percentage change', '''
        A value rises from 96 to 98. Print the percentage increase rounded to 3 decimals.
    ''', 'print(round((98 - 96) / 96 * 100, 3))', '(new − old)/old.'),
    ('Rule for bar chart axes?', 'Start bars at zero, because their length encodes the value.'))

L('How statistics mislead', 18, ['m270.misleading'], [
    ('A sceptic’s checklist', '''
        - **Base rates** ignored (a "3× risk" of something with 1-in-a-million odds)
        - **Relative vs absolute** risk: 50% reduction from 2% to 1% is 1 percentage point
        - **Cherry-picked** time windows or subgroups
        - **p-hacking**: trying analyses until one is significant
        - **Regression to the mean**: extreme results tend to be followed by more ordinary ones, so "improvement after intervention" may be automatic
        - Averages hiding distributions, survivorship, small samples

        Ask: compared to what? How many were tested? What's the uncertainty?
    ''', 'Relative vs absolute risk', '''
        before, after = 0.02, 0.01
        print(f"relative reduction {(before - after) / before:.0%}", f"absolute {before - after:.1%}", f"number needed to treat {1 / (before - after):.0f}")
    '''),
    ('Regression to the mean', '''
        Pick the worst 10% of performers this month and they'll look better next month even with no intervention: part of their bad score was bad luck.
    ''', 'Improvement from nothing', '''
        import random
        random.seed(22)
        skill = [random.gauss(50, 5) for _ in range(5000)]
        m1 = [s + random.gauss(0, 10) for s in skill]
        m2 = [s + random.gauss(0, 10) for s in skill]
        worst = sorted(range(5000), key=lambda i: m1[i])[:500]
        print(round(sum(m1[i] for i in worst) / 500, 2), round(sum(m2[i] for i in worst) / 500, 2))
    ''')],
    [P('Absolute risk reduction (percentage points) from 4% to 3%', 1, '4 − 3.'),
     P('Relative risk reduction (%) from 4% to 3%', 25, '1/4.'),
     P('Number needed to treat for a 4% → 3% change', 100, '1/0.01.')],
    [('A "50% risk reduction" headline should prompt you to ask...', ['the absolute risks', 'nothing'], 0, ''),
     ('Extreme scores followed by ordinary ones may be...', ['regression to the mean', 'proof the intervention worked'], 0, '')],
    ('p-hacking simulator', [
        ('Test 20 random "factors" against pure noise outcomes', 'import random, statistics as st, math\nrandom.seed(23)\ny = [random.gauss(0, 1) for _ in range(60)]\nfactors = [[random.gauss(0, 1) for _ in range(60)] for _ in range(20)]'),
        ('Correlations that look "significant" (|r| > 0.254, p < 0.05 at n = 60)', 'hits = [i for i, f in enumerate(factors) if abs(st.correlation(f, y)) > 0.254]\nprint(hits)')]),
    ('Risk ratio', '''
        A risk rises from 1 in 1,000,000 to 3 in 1,000,000. Print the relative risk and the absolute increase per million.
    ''', 'print(3 / 1, 3 - 1)', 'Ratio and difference.'),
    ('Three questions for any statistic?', 'Compared to what? How many things were tested? What is the uncertainty?'))
