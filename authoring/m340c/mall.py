# MATH340 Financial and Quantitative Mathematics. Educational simulations only.

M('m340-m01', {'m340.compound': 'compound interest and continuous compounding', 'm340.pv': 'present value and annuities', 'm340.npv': 'NPV and IRR'})

L('Compound interest', 15, ['m340.compound'], [
    ('Money grows multiplicatively', '''
        A(t) = P(1 + r/n)^{nt}, compounding n times a year. Continuous: A = Pe^{rt}.

        **Effective annual rate** EAR = (1 + r/n)ⁿ − 1: 12% compounded monthly is 12.68% a year.

        **Rule of 72**: doubling time ≈ 72/(rate in %). At 8%, about 9 years.
    ''', 'Compounding frequency', '''
        import math
        P, r = 10_000, 0.08
        for n in (1, 12, 365):
            print(n, round(P * (1 + r / n) ** (n * 10), 2))
        print("continuous", round(P * math.exp(r * 10), 2))
    '''),
    ('Inflation', '''
        Real return ≈ nominal − inflation (exactly (1 + nominal)/(1 + inflation) − 1). A 5% return with 3% inflation grows purchasing power by about 1.94%.
    ''', 'Real vs nominal', '''
        nominal, inflation = 0.05, 0.03
        print(round((1 + nominal) / (1 + inflation) - 1, 5))
    ''')],
    [P('$1000 at 10% compounded yearly for 2 years', 1210, '1000·1.1².', unit='$'),
     P('EAR (%, two decimals) of 12% compounded monthly', '((1+0.01)**12-1)*100', '(1 + r/n)ⁿ − 1.', tol=0.005, unit='%'),
     P('Rule-of-72 doubling time at 6%', 12, '72/6.', unit='years'),
     P('Exact doubling time (years, two decimals) at 6% yearly', 'math.log(2)/math.log(1.06)', 'ln 2/ln 1.06.', tol=0.005, unit='years')],
    [('More frequent compounding gives...', ['slightly more', 'less'], 0, ''),
     ('Real return accounts for...', ['inflation', 'taxes only'], 0, '')],
    ('Savings projection', [
        ('Monthly deposits with monthly compounding', 'def balance(monthly, annual_rate, years):\n    b, i = 0.0, annual_rate / 12\n    for _ in range(years * 12):\n        b = b * (1 + i) + monthly\n    return b'),
        ('$500/month at 7% for 10, 20, 30 years', 'for y in (10, 20, 30):\n    print(y, round(balance(500, 0.07, y)), 500 * 12 * y)')]),
    ('Continuous growth', '''
        Print $5000 grown continuously at 4.5% for 12 years, rounded to 2 decimals.
    ''', 'import math\nprint(round(5000 * math.exp(0.045 * 12), 2))', 'Pe^{rt}.'),
    ('Rule of 72?', 'Doubling time in years ≈ 72 divided by the percentage rate.'))

L('Present value and annuities', 18, ['m340.pv'], [
    ('Money now vs later', '''
        A dollar today is worth more than a dollar later (it can earn interest). **Present value** PV = FV/(1 + r)ᵗ.

        Annuity (equal payments C for n periods): PV = C(1 − (1 + r)^{−n})/r.

        Loan payment: C = PV·r/(1 − (1 + r)^{−n}). Most of an early mortgage payment is interest.
    ''', 'Mortgage payment and the first months', '''
        P, rate, years = 300_000, 0.065, 30
        r, n = rate / 12, years * 12
        C = P * r / (1 - (1 + r) ** -n)
        bal = P
        for m in range(1, 4):
            interest = bal * r
            bal -= C - interest
            print(m, round(interest, 2), round(C - interest, 2), round(bal, 2))
        print(round(C, 2), round(C * n - P))  ## payment and total interest
    '''),
    ('Perpetuities', '''
        A payment C forever: PV = C/r. Growing at g: PV = C/(r − g) (needs r > g). The basis of simple stock valuation models.
    ''', 'Perpetuity values', '''
        C, r = 100, 0.05
        print(C / r, round(C / (r - 0.02), 2))
    ''')],
    [P('PV of $1000 in 3 years at 5% (two decimals)', '1000/1.05**3', 'FV/(1 + r)ᵗ.', tol=0.005, unit='$'),
     P('Perpetuity: $50/yr at 4%', 1250, 'C/r.', unit='$'),
     P('PV (two decimals) of $1000/yr for 10 years at 6%', '1000*(1-1.06**-10)/0.06', 'Annuity formula.', tol=0.005, unit='$'),
     P('Monthly payment (two decimals): $20,000 car loan, 6% APR, 60 months', '20000*0.005/(1-1.005**-60)', 'PV·r/(1 − (1 + r)^{−n}).', tol=0.005, unit='$')],
    [('Early mortgage payments are mostly...', ['interest', 'principal'], 0, ''),
     ('Present value falls when the discount rate...', ['rises', 'falls'], 0, '')],
    ('Amortisation schedule', [
        ('Yearly summary of a loan', 'def schedule(P, rate, years):\n    r, n = rate / 12, years * 12\n    C = P * r / (1 - (1 + r) ** -n)\n    bal, rows = P, []\n    for m in range(1, n + 1):\n        interest = bal * r\n        bal -= C - interest\n        if m % 12 == 0:\n            rows.append((m // 12, round(bal)))\n    return round(C, 2), rows'),
        ('Balance after each of 5 years on $30,000 at 7%', 'print(schedule(30000, 0.07, 5))')]),
    ('Lump sum vs payments', '''
        Choose between $100,000 now or $13,000/yr for 10 years at a 6% discount rate. Print the PV of the payments, rounded to 2 decimals.
    ''', 'print(round(13000 * (1 - 1.06 ** -10) / 0.06, 2))', 'Compare with 100,000.'),
    ('Present value?', 'PV = FV/(1 + r)ᵗ: the value today of money received later.'))

L('NPV and IRR', 18, ['m340.npv'], [
    ('Evaluating projects', '''
        **Net present value**: NPV = Σ CFₜ/(1 + r)ᵗ, including the (negative) initial investment at t = 0. Positive NPV adds value at that discount rate.

        **Internal rate of return**: the r making NPV = 0. Found numerically (bisection or Newton).

        NPV is the more reliable rule: IRR can mislead when cash flows change sign more than once.
    ''', 'NPV at several rates', '''
        flows = [-50_000, 15_000, 18_000, 20_000, 12_000]
        npv = lambda r: sum(cf / (1 + r) ** t for t, cf in enumerate(flows))
        for r in (0.05, 0.10, 0.15):
            print(r, round(npv(r), 2))
    '''),
    ('Finding IRR', '''
        NPV(r) usually decreases as r rises. Bisection between a rate with positive NPV and one with negative NPV finds IRR to any precision.
    ''', 'IRR by bisection', '''
        flows = [-50_000, 15_000, 18_000, 20_000, 12_000]
        npv = lambda r: sum(cf / (1 + r) ** t for t, cf in enumerate(flows))
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if npv(mid) > 0 else (lo, mid)
        print(round(mid * 100, 3))
    ''')],
    [P('NPV of −100 now, +110 in one year at 10%', 0, '−100 + 100.', unit='$'),
     P('IRR (%) of −100 now, +120 in a year', 20, '120/100 − 1.', unit='%'),
     P('NPV (two decimals) of −1000, then 600, 600 at 8%', '-1000+600/1.08+600/1.08**2', 'Discount each.', tol=0.005, unit='$')],
    [('Accept a project when...', ['NPV > 0 at your required rate', 'IRR is any positive number'], 0, ''),
     ('IRR is the rate where...', ['NPV = 0', 'NPV is maximised'], 0, '')],
    ('Equipment decision', [
        ('Two machines: cheap with higher running costs, or expensive and efficient', 'cheap = [-20000] + [-6000] * 8\nefficient = [-35000] + [-3000] * 8\nnpv = lambda flows, r: sum(cf / (1 + r) ** t for t, cf in enumerate(flows))'),
        ('Lower cost (less negative NPV) at 5% and 12%', 'for r in (0.05, 0.12):\n    print(r, round(npv(cheap, r)), round(npv(efficient, r)))')]),
    ('Payback vs NPV', '''
        Flows: −10,000 then 3,000 per year for 5 years. Print the simple payback (years) and the NPV at 10%, rounded to 2 decimals.
    ''', 'print(round(10000 / 3000, 2), round(-10000 + sum(3000 / 1.1 ** t for t in range(1, 6)), 2))', 'Payback ignores time value; NPV doesn’t.'),
    ('NPV vs IRR?', 'NPV discounts all cash flows at your rate; IRR is the rate making NPV zero. NPV is the safer decision rule.'))

M('m340-m02', {'m340.returns': 'simple and log returns', 'm340.volatility': 'volatility and annualisation', 'm340.risk-adj': 'Sharpe ratio and drawdown'})

L('Returns', 15, ['m340.returns'], [
    ('Measuring gains', '''
        Simple return R = (P₁ − P₀)/P₀. **Log return** r = ln(P₁/P₀).

        Log returns add over time (r₁ + r₂ = total log return); simple returns compound: (1 + R₁)(1 + R₂) − 1.

        A −50% loss needs +100% to recover. Arithmetic average returns overstate growth; the geometric mean is what you actually earn.
    ''', 'Arithmetic vs geometric', '''
        import math
        R = [0.5, -0.5, 0.5, -0.5]
        arith = sum(R) / 4
        growth = 1.0
        for r in R:
            growth *= 1 + r
        geo = growth ** (1 / 4) - 1
        print(arith, round(geo, 4), round(growth, 4))
    '''),
    ('Log returns add', '''
        Over many periods, total log return = sum of log returns, so averages and variances behave nicely. That's why quantitative models work in log returns.
    ''', 'Adding log returns', '''
        import math
        prices = [100, 104, 99, 107, 110]
        logs = [math.log(b / a) for a, b in zip(prices, prices[1:])]
        print(round(sum(logs), 6), round(math.log(prices[-1] / prices[0]), 6))
    ''')],
    [P('Simple return from 80 to 92', 0.15, '12/80.'),
     P('Gain needed (%) to recover from −20%', 25, '1/0.8 − 1.', unit='%'),
     P('Log return (four decimals) from 100 to 110', 'math.log(1.1)', 'ln(110/100).', tol=0.0001),
     P('Geometric mean return (four decimals) of +10% then −10%', 'math.sqrt(1.1*0.9)-1', '√(1.1·0.9) − 1.', tol=0.0001)],
    [('Which returns add over time?', ['Log returns', 'Simple returns'], 0, ''),
     ('Your actual growth rate is the...', ['geometric mean', 'arithmetic mean'], 0, '')],
    ('Return series', [
        ('Prices to simple and log returns', 'import math\nprices = [50.0, 51.5, 50.2, 52.8, 53.1, 51.9, 54.0]\nsimple = [b / a - 1 for a, b in zip(prices, prices[1:])]\nlogr = [math.log(b / a) for a, b in zip(prices, prices[1:])]'),
        ('Total by compounding and by summing logs', 'g = 1.0\nfor r in simple:\n    g *= 1 + r\nprint(round(g - 1, 6), round(math.exp(sum(logr)) - 1, 6))')]),
    ('Recovery', '''
        Print the gain (%) needed to recover from a 35% loss, rounded to 2 decimals.
    ''', 'print(round((1 / 0.65 - 1) * 100, 2))', '1/(1 − loss) − 1.'),
    ('Simple vs log returns?', 'Simple returns compound multiplicatively; log returns add over time.'))

L('Volatility', 18, ['m340.volatility'], [
    ('How much returns swing', '''
        **Volatility** σ = standard deviation of returns. Annualise by √time: σ_annual = σ_daily × √252 (trading days).

        Volatility drag: with returns of mean μ and volatility σ, long-run growth ≈ μ − σ²/2. High volatility erodes compounding even with the same average.
    ''', 'Annualising', '''
        import math
        daily = 0.012
        print(round(daily * math.sqrt(252), 4), round(daily * math.sqrt(21), 4))  ## per year, per month
    '''),
    ('Volatility drag', '''
        Two strategies with the same 10% average annual return: one with 10% volatility, one with 40%. The second compounds at only ~2%.
    ''', 'Drag in simulation', '''
        import random, math
        random.seed(1)
        for sigma in (0.1, 0.4):
            wealth = 1.0
            for _ in range(10000):
                wealth *= max(1 + random.gauss(0.10, sigma), 0.01)
            print(sigma, round(wealth ** (1 / 10000) - 1, 4), round(0.10 - sigma ** 2 / 2, 4))
    ''')],
    [P('Annual vol (four decimals) from 1.2% daily', '0.012*math.sqrt(252)', '× √252.', tol=0.0001),
     P('Approximate growth rate: μ = 10%, σ = 40%', 0.02, 'μ − σ²/2.'),
     P('Daily vol (four decimals) from 20% annual', '0.2/math.sqrt(252)', '÷ √252.', tol=0.0001)],
    [('Volatility scales with time as...', ['√t', 't'], 0, ''),
     ('Higher volatility with the same mean...', ['lowers long-run growth', 'raises it'], 0, '')],
    ('Realised volatility', [
        ('Simulated daily returns with 1% vol', 'import random, statistics as st, math\nrandom.seed(2)\nrets = [random.gauss(0.0004, 0.01) for _ in range(252)]'),
        ('Annualised volatility estimate', 'print(round(st.stdev(rets) * math.sqrt(252), 4))')]),
    ('Monthly vol', '''
        Annual volatility is 18%. Print the monthly volatility (÷ √12) rounded to 4 decimals.
    ''', 'import math\nprint(round(0.18 / math.sqrt(12), 4))', 'Scale by √time.'),
    ('Volatility drag?', 'Long-run growth ≈ μ − σ²/2, so higher volatility lowers compounded returns.'))

L('Sharpe ratio and drawdown', 18, ['m340.risk-adj'], [
    ('Return per unit of risk', '''
        **Sharpe ratio** = (return − risk-free rate)/volatility, annualised. Compares strategies with different risk levels.

        **Maximum drawdown**: the largest peak-to-trough fall in equity. It's what people actually feel and what ends strategies.

        Both are estimates with large uncertainty over short histories.
    ''', 'Max drawdown of an equity curve', '''
        equity = [100, 108, 112, 104, 96, 101, 115, 109, 99, 118]
        peak, mdd = equity[0], 0.0
        for v in equity:
            peak = max(peak, v)
            mdd = max(mdd, (peak - v) / peak)
        print(round(mdd, 4))
    '''),
    ('Sharpe from daily returns', '''
        Sharpe_annual = mean(daily excess)/std(daily) × √252.

        A Sharpe of 1 over one year can easily be luck; distinguishing skill needs many years of data or many independent bets.
    ''', 'Computing a Sharpe ratio', '''
        import random, statistics as st, math
        random.seed(3)
        rets = [random.gauss(0.0005, 0.01) for _ in range(252 * 3)]
        rf = 0.04 / 252
        ex = [r - rf for r in rets]
        print(round(st.mean(ex) / st.stdev(rets) * math.sqrt(252), 3))
    ''')],
    [P('Sharpe: return 12%, risk-free 4%, vol 16%', 0.5, '(12 − 4)/16.'),
     P('Max drawdown from a peak of 120 to 90', 0.25, '30/120.'),
     P('Max drawdown of the sample equity curve (four decimals)', '(112-96)/112', 'Peak 112, trough 96.', tol=0.0001)],
    [('Sharpe ratio measures...', ['excess return per unit of volatility', 'total return'], 0, ''),
     ('A high Sharpe over one year is...', ['weak evidence of skill', 'proof of skill'], 0, '')],
    ('Strategy report', [
        ('Equity curve from simulated returns', 'import random, statistics as st, math\nrandom.seed(4)\nrets = [random.gauss(0.0003, 0.012) for _ in range(756)]\neq = [1.0]\nfor r in rets:\n    eq.append(eq[-1] * (1 + r))'),
        ('CAGR, volatility, Sharpe (rf = 0), max drawdown', 'years = len(rets) / 252\ncagr = eq[-1] ** (1 / years) - 1\nvol = st.stdev(rets) * math.sqrt(252)\nsharpe = st.mean(rets) / st.stdev(rets) * math.sqrt(252)\npeak, mdd = eq[0], 0.0\nfor v in eq:\n    peak = max(peak, v)\n    mdd = max(mdd, 1 - v / peak)\nprint(round(cagr, 4), round(vol, 4), round(sharpe, 3), round(mdd, 4))')]),
    ('Sharpe from daily data', '''
        Daily mean excess return 0.0004 and daily volatility 0.008. Print the annualised Sharpe ratio rounded to 3 decimals.
    ''', 'import math\nprint(round(0.0004 / 0.008 * math.sqrt(252), 3))', 'Scale by √252.'),
    ('Maximum drawdown?', 'The largest percentage fall from a running peak to a later trough.'))

M('m340-m03', {'m340.ev': 'expected value and edge', 'm340.kelly': 'position sizing and the Kelly criterion', 'm340.portfolio': 'portfolio mathematics and diversification'})

L('Expected value and edge', 15, ['m340.ev'], [
    ('Is a bet worth taking?', '''
        Expected value per trade = p·(average win) − (1 − p)·(average loss).

        A 40% win rate is fine if winners are 2× losers: EV = 0.4·2 − 0.6·1 = +0.2 risk units per trade.

        Costs (commissions, spread, slippage) come off every trade and often turn a small edge negative.
    ''', 'Win rate vs payoff', '''
        for p, win, loss in [(0.4, 2.0, 1.0), (0.6, 0.8, 1.0), (0.55, 1.0, 1.0)]:
            ev = p * win - (1 - p) * loss
            print(p, win, round(ev, 3), round(ev - 0.1, 3))  ## after 0.1R costs
    '''),
    ('Break-even win rate', '''
        With reward-to-risk ratio b, break-even p = 1/(1 + b). b = 2 needs 33.3%; b = 0.5 needs 66.7%.
    ''', 'Break-even table', '''
        for b in (0.5, 1, 2, 3):
            print(b, round(1 / (1 + b), 4))
    ''')],
    [P('EV per trade: p = 0.4, win 2R, loss 1R', 0.2, '0.8 − 0.6.'),
     P('Break-even win rate (four decimals) for 2:1 reward-to-risk', '1/3', '1/(1 + b).', tol=0.0001),
     P('EV after 0.1R costs: p = 0.55, 1:1', 0, '0.1 − 0.1.')],
    [('A low win rate can still be profitable if...', ['winners are much larger than losers', 'trades are frequent'], 0, ''),
     ('Costs matter most for...', ['small edges with many trades', 'large rare trades'], 0, '')],
    ('Edge simulation', [
        ('Simulate 1000 trades with p = 0.4, 2R wins, 1R losses, 0.05R costs', 'import random\nrandom.seed(5)\ntrades = [(2.0 if random.random() < 0.4 else -1.0) - 0.05 for _ in range(1000)]'),
        ('Average R per trade vs theory', 'print(round(sum(trades) / 1000, 3), round(0.4 * 2 - 0.6 - 0.05, 3))')]),
    ('Required win rate', '''
        A setup risks $100 to make $250. Print the break-even win rate rounded to 4 decimals.
    ''', 'print(round(1 / (1 + 2.5), 4))', 'b = 2.5.'),
    ('Expected value of a trade?', 'p·(average win) − (1 − p)·(average loss), minus costs.'))

L('Position sizing and Kelly', 20, ['m340.kelly'], [
    ('How much to risk', '''
        The **Kelly fraction** maximises long-run growth: f* = p − (1 − p)/b (for win b per unit risked).

        p = 0.55, b = 1: f* = 10% of capital per bet.

        Full Kelly is very volatile and assumes your p and b are exact; mis-estimating them makes it dangerous. Practitioners use fractions (½ Kelly or less) or fixed small risk per trade (e.g. 0.5–1%).
    ''', 'Growth vs bet size', '''
        import math
        p, b = 0.55, 1.0
        for f in (0.02, 0.05, 0.10, 0.20, 0.30):
            g = p * math.log(1 + b * f) + (1 - p) * math.log(1 - f)
            print(f, round(g * 1000, 3))  ## growth per 1000 bets (log units)
    '''),
    ('Over-betting destroys wealth', '''
        Betting twice Kelly gives roughly zero growth; beyond that, a positive edge still loses money in the long run. Volatility drag again.
    ''', 'Simulated paths at different fractions', '''
        import random
        random.seed(6)
        for f in (0.05, 0.10, 0.25, 0.4):
            w = 1.0
            for _ in range(2000):
                w *= (1 + f) if random.random() < 0.55 else (1 - f)
            print(f, f"{w:.3g}")
    ''')],
    [P('Kelly fraction: p = 0.55, b = 1', 0.1, 'p − (1 − p)/b.'),
     P('Kelly fraction: p = 0.4, b = 2', 0.1, '0.4 − 0.6/2.'),
     P('Half-Kelly for p = 0.6, b = 1', 0.1, '½·0.2.'),
     P('Kelly fraction: p = 0.5, b = 1 (no edge)', 0, '0.5 − 0.5.')],
    [('Betting more than Kelly...', ['lowers long-run growth and raises risk', 'raises growth'], 0, ''),
     ('Why use fractional Kelly?', ['Edge estimates are uncertain', 'It grows faster'], 0, '')],
    ('Fixed-fractional risk', [
        ('Risk 1% of equity per trade with a stop: size = risk / stop distance', 'def size(equity, risk_pct, entry, stop):\n    return equity * risk_pct / abs(entry - stop)'),
        ('Shares for $50,000 equity, entry 120, stop 115.50', 'print(round(size(50000, 0.01, 120, 115.5), 2))')]),
    ('Kelly', '''
        A strategy wins 45% of the time with 1.8:1 reward-to-risk. Print the Kelly fraction rounded to 4 decimals.
    ''', 'p, b = 0.45, 1.8\nprint(round(p - (1 - p) / b, 4))', 'f* = p − (1 − p)/b.'),
    ('Kelly criterion?', 'f* = p − (1 − p)/b maximises long-run growth; practical use takes a fraction of it.'))

L('Portfolio mathematics', 20, ['m340.portfolio'], [
    ('Combining assets', '''
        Portfolio return: weighted average. Portfolio variance: σ² = Σᵢ Σⱼ wᵢwⱼσᵢσⱼρᵢⱼ.

        With low correlations, portfolio volatility is less than the weighted average of volatilities: **diversification**. n uncorrelated assets with equal volatility σ: portfolio σ/√n.

        Correlations tend to rise in crises, exactly when diversification is needed.
    ''', 'Diversification by correlation', '''
        import math
        s1, s2, w = 0.20, 0.20, 0.5
        for rho in (1.0, 0.5, 0.0, -0.5):
            print(rho, round(math.sqrt(w * w * s1 * s1 + w * w * s2 * s2 + 2 * w * w * rho * s1 * s2), 4))
    '''),
    ('Risk of ruin', '''
        Even with positive expectancy, a run of losses can wipe out an account if risk per trade is too large. Ten 10% losses in a row leave 35%; ten 1% losses leave 90%.

        Simulate before trusting a sizing rule.
    ''', 'Probability of a deep drawdown', '''
        import random
        random.seed(7)
        def hits_floor(risk, trades=500, floor=0.5):
            w = 1.0
            for _ in range(trades):
                w *= (1 + 1.5 * risk) if random.random() < 0.45 else (1 - risk)
                if w < floor:
                    return True
            return False
        for risk in (0.01, 0.03, 0.08):
            print(risk, sum(hits_floor(risk) for _ in range(2000)) / 2000)
    ''')],
    [P('Portfolio vol (four decimals): two 20% assets, ρ = 0, 50/50', '0.2/math.sqrt(2)', 'σ/√2.', tol=0.0001),
     P('Portfolio vol: two 20% assets, ρ = 1, 50/50', 0.2, 'No diversification.'),
     P('Equity left (four decimals) after ten 10% losses', '0.9**10', '0.9¹⁰.', tol=0.0001),
     P('Vol of 25 equal uncorrelated 30% assets', 0.06, '0.3/5.')],
    [('Diversification works best when correlations are...', ['low', 'high'], 0, ''),
     ('In crises, correlations tend to...', ['rise', 'fall'], 0, '')],
    ('Minimum-variance mix', [
        ('Two assets: σ = 0.15 and 0.25, ρ = 0.2', 'import math\ns1, s2, rho = 0.15, 0.25, 0.2\nvol = lambda w: math.sqrt(w * w * s1 * s1 + (1 - w) ** 2 * s2 * s2 + 2 * w * (1 - w) * rho * s1 * s2)'),
        ('Weight in asset 1 that minimises volatility', 'best = min((vol(w / 1000), w / 1000) for w in range(1001))\nexact = (s2 * s2 - rho * s1 * s2) / (s1 * s1 + s2 * s2 - 2 * rho * s1 * s2)\nprint(round(best[1], 3), round(exact, 3), round(best[0], 4))')]),
    ('Three assets', '''
        Equal weights in three uncorrelated assets with vols 10%, 20%, 30%. Print the portfolio vol rounded to 4 decimals.
    ''', 'import math\nprint(round(math.sqrt(sum((v / 3) ** 2 for v in (0.1, 0.2, 0.3))), 4))', 'No cross terms when ρ = 0.'),
    ('Why diversify?', 'Combining imperfectly correlated assets lowers portfolio volatility below the weighted average.'))

M('m340-m04', {'m340.payoffs': 'option payoffs', 'm340.binomial': 'binomial option pricing', 'm340.black-scholes': 'the Black-Scholes formula and Greeks'})

L('Option payoffs', 15, ['m340.payoffs'], [
    ('Rights, not obligations', '''
        - **Call**: right to buy at strike K. Payoff at expiry max(S − K, 0)
        - **Put**: right to sell at K. Payoff max(K − S, 0)

        Profit = payoff − premium paid. A long option's loss is limited to the premium; a short option's loss can be large.

        Combinations build shapes: a covered call, a protective put, spreads.
    ''', 'Payoff table', '''
        K, prem_c, prem_p = 100, 4.0, 3.5
        for S in (80, 95, 100, 105, 120):
            print(S, max(S - K, 0) - prem_c, max(K - S, 0) - prem_p)
    '''),
    ('Put-call parity', '''
        For European options: C − P = S − Ke^{−rT}. A call minus a put is the same as owning the stock with a loan of the strike's present value. Violations would be arbitrage.
    ''', 'Parity check', '''
        import math
        S, K, r, T = 100.0, 100.0, 0.05, 1.0
        C = 10.45
        P = C - S + K * math.exp(-r * T)
        print(round(P, 2))
    ''')],
    [P('Call payoff: S = 112, K = 100', 12, 'S − K.'),
     P('Put payoff: S = 112, K = 100', 0, 'Worthless.'),
     P('Call break-even price: K = 100, premium 4', 104, 'K + premium.'),
     P('Put price (two decimals) from parity: C = 10.45, S = K = 100, r = 5%, T = 1', '10.45-100+100*math.exp(-0.05)', 'C − S + Ke^{−rT}.', tol=0.005)],
    [('Maximum loss on a bought call is...', ['the premium', 'unlimited'], 0, ''),
     ('Put-call parity links...', ['call, put, stock and bond prices', 'only calls'], 0, '')],
    ('Spread payoff', [
        ('A bull call spread: buy the 100 call, sell the 110 call', 'payoff = lambda S: max(S - 100, 0) - max(S - 110, 0)\nnet_premium = 4.0 - 1.5'),
        ('Profit at several prices', 'for S in (90, 100, 104, 110, 130):\n    print(S, payoff(S) - net_premium)')]),
    ('Protective put', '''
        Own a stock bought at 50 and a 45-strike put costing 1.2. Print the profit at a price of 30 (stock P/L + put payoff − premium).
    ''', 'S = 30\nprint(round((S - 50) + max(45 - S, 0) - 1.2, 2))', 'Loss is capped near the strike.'),
    ('Call and put payoffs?', 'Call max(S − K, 0); put max(K − S, 0).'))

L('Binomial option pricing', 20, ['m340.binomial'], [
    ('Pricing by no-arbitrage', '''
        Each step the stock goes up by u or down by d. The option can be copied with stock and cash, so its price is fixed by **risk-neutral** probability

        q = (e^{rΔt} − d)/(u − d).

        Price = discounted expected payoff under q, worked backward through the tree. With u = e^{σ√Δt}, d = 1/u, many steps converge to Black-Scholes.
    ''', 'One-step tree', '''
        import math
        S, K, u, d, r = 100.0, 100.0, 1.2, 0.8, 0.05
        q = (math.exp(r) - d) / (u - d)
        price = math.exp(-r) * (q * max(S * u - K, 0) + (1 - q) * max(S * d - K, 0))
        print(round(q, 4), round(price, 4))
    '''),
    ('Many steps', '''
        Build the terminal prices, compute payoffs, then step back: V = e^{−rΔt}(qV_up + (1 − q)V_down). American options also compare with early exercise at each node.
    ''', 'Convergence with steps', '''
        import math
        def binom(S, K, r, sigma, T, n):
            dt = T / n
            u = math.exp(sigma * math.sqrt(dt))
            d = 1 / u
            q = (math.exp(r * dt) - d) / (u - d)
            vals = [max(S * u ** j * d ** (n - j) - K, 0) for j in range(n + 1)]
            for _ in range(n):
                vals = [math.exp(-r * dt) * (q * vals[j + 1] + (1 - q) * vals[j]) for j in range(len(vals) - 1)]
            return vals[0]
        for n in (1, 10, 100, 1000):
            print(n, round(binom(100, 100, 0.05, 0.2, 1, n), 4))
    ''')],
    [P('Risk-neutral q (four decimals): u = 1.2, d = 0.8, r = 5% for one year', '(math.exp(0.05)-0.8)/0.4', '(e^r − d)/(u − d).', tol=0.0001),
     P('Call payoff in the up state: S = 100, u = 1.2, K = 100', 20, '120 − 100.'),
     P('u (four decimals) for σ = 20%, Δt = 1/12', 'math.exp(0.2*math.sqrt(1/12))', 'e^{σ√Δt}.', tol=0.0001)],
    [('Risk-neutral pricing works because...', ['the option can be replicated', 'investors are risk-neutral'], 0, ''),
     ('As steps increase, the binomial price approaches...', ['Black-Scholes', 'zero'], 0, '')],
    ('American put', [
        ('Binomial tree with early exercise', 'import math\ndef american_put(S, K, r, sigma, T, n):\n    dt = T / n\n    u = math.exp(sigma * math.sqrt(dt))\n    d = 1 / u\n    q = (math.exp(r * dt) - d) / (u - d)\n    vals = [max(K - S * u ** j * d ** (n - j), 0) for j in range(n + 1)]\n    for step in range(n - 1, -1, -1):\n        vals = [max(math.exp(-r * dt) * (q * vals[j + 1] + (1 - q) * vals[j]), K - S * u ** j * d ** (step - j)) for j in range(step + 1)]\n    return vals[0]'),
        ('American put price (S = K = 100, r = 5%, σ = 20%, T = 1)', 'print(round(american_put(100, 100, 0.05, 0.2, 1, 500), 4))')]),
    ('One-step put', '''
        S = 50, K = 50, u = 1.1, d = 0.9, r = 0 (one step). Print the put price.
    ''', 'q = (1 - 0.9) / (1.1 - 0.9)\nprint(round(q * max(50 - 55, 0) + (1 - q) * max(50 - 45, 0), 4))', 'q = 0.5 with r = 0.'),
    ('Binomial pricing?', 'Price = discounted expected payoff under risk-neutral q = (e^{rΔt} − d)/(u − d), worked backward.'))

L('Black-Scholes and the Greeks', 22, ['m340.black-scholes'], [
    ('The formula', '''
        European call: C = SN(d₁) − Ke^{−rT}N(d₂),

        d₁ = (ln(S/K) + (r + σ²/2)T)/(σ√T), d₂ = d₁ − σ√T, N = standard normal CDF.

        Assumptions: constant volatility and rates, lognormal prices, no jumps, continuous hedging. Real markets violate them (volatility smiles), so treat it as a language for prices, not truth.
    ''', 'Black-Scholes price', '''
        import math
        N = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
        def bs_call(S, K, r, sigma, T):
            d1 = (math.log(S / K) + (r + sigma ** 2 / 2) * T) / (sigma * math.sqrt(T))
            d2 = d1 - sigma * math.sqrt(T)
            return S * N(d1) - K * math.exp(-r * T) * N(d2)
        print(round(bs_call(100, 100, 0.05, 0.2, 1), 4))
    '''),
    ('The Greeks', '''
        Sensitivities of the price:

        - **Delta** ∂C/∂S = N(d₁): shares needed to hedge
        - **Gamma** ∂²C/∂S²: how fast delta changes
        - **Vega** ∂C/∂σ: exposure to volatility
        - **Theta** ∂C/∂t: time decay

        Computed analytically or by finite differences (MATH310).
    ''', 'Greeks by finite differences', '''
        import math
        N = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
        def C(S, sigma=0.2, T=1.0, K=100.0, r=0.05):
            d1 = (math.log(S / K) + (r + sigma ** 2 / 2) * T) / (sigma * math.sqrt(T))
            return S * N(d1) - K * math.exp(-r * T) * N(d1 - sigma * math.sqrt(T))
        h = 0.01
        delta = (C(100 + h) - C(100 - h)) / (2 * h)
        gamma = (C(100 + h) - 2 * C(100) + C(100 - h)) / h ** 2
        vega = (C(100, 0.2 + 1e-4) - C(100, 0.2 - 1e-4)) / 2e-4 / 100
        print(round(delta, 4), round(gamma, 4), round(vega, 4))
    ''')],
    [P('d₁ (four decimals): S = K = 100, r = 5%, σ = 20%, T = 1', '(0.05+0.02)/0.2', '(0 + 0.07)/0.2.', tol=0.0001),
     P('Delta (four decimals) of that call', '0.5*(1+math.erf(0.35/math.sqrt(2)))', 'N(d₁).', tol=0.0001),
     P('d₂ (four decimals) of that call', 0.15, 'd₁ − σ√T.', tol=0.0001)],
    [('Delta tells you...', ['how many shares hedge the option', 'its time decay'], 0, ''),
     ('Black-Scholes assumes volatility is...', ['constant', 'random'], 0, '')],
    ('Implied volatility', [
        ('Black-Scholes call price function', 'import math\nN = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))\ndef bs(S, K, r, s, T):\n    d1 = (math.log(S / K) + (r + s * s / 2) * T) / (s * math.sqrt(T))\n    return S * N(d1) - K * math.exp(-r * T) * N(d1 - s * math.sqrt(T))'),
        ('Find the σ that matches a market price of 12.00 by bisection', 'lo, hi = 0.01, 2.0\nfor _ in range(60):\n    mid = (lo + hi) / 2\n    lo, hi = (mid, hi) if bs(100, 100, 0.05, mid, 1) < 12.0 else (lo, mid)\nprint(round(mid, 4))')]),
    ('Put price', '''
        Using put-call parity with the Black-Scholes call (S = K = 100, r = 0.05, σ = 0.2, T = 1, call ≈ 10.4506), print the put price rounded to 4 decimals.
    ''', 'import math\nprint(round(10.4506 - 100 + 100 * math.exp(-0.05), 4))', 'P = C − S + Ke^{−rT}.'),
    ('What are the Greeks?', 'Sensitivities of an option price: delta (price), gamma (delta’s change), vega (volatility), theta (time).'))

M('m340-m05', {'m340.gbm': 'random walks and geometric Brownian motion', 'm340.mc-pricing': 'Monte Carlo pricing and risk', 'm340.backtest': 'backtesting and overfitting'})

L('Geometric Brownian motion', 18, ['m340.gbm'], [
    ('A standard price model', '''
        dS = μS dt + σS dW. Exact simulation step:

        S_{t+Δt} = S_t exp((μ − σ²/2)Δt + σ√Δt Z), Z ~ N(0, 1).

        Log prices follow a random walk with drift; prices stay positive. Note the −σ²/2: volatility drag again.

        Real prices have fat tails, volatility clustering and jumps that GBM lacks: it's a baseline, not reality.
    ''', 'Simulating paths', '''
        import random, math
        random.seed(8)
        mu, sigma, dt = 0.07, 0.2, 1 / 252
        ends = []
        for _ in range(5000):
            S = 100.0
            for _ in range(252):
                S *= math.exp((mu - sigma ** 2 / 2) * dt + sigma * math.sqrt(dt) * random.gauss(0, 1))
            ends.append(S)
        ends.sort()
        print(round(sum(ends) / len(ends), 2), round(ends[2500], 2), round(100 * math.exp(mu), 2))  ## mean, median, theory mean
    '''),
    ('Mean vs median', '''
        Under GBM, the mean grows at μ but the median grows at μ − σ²/2. Most paths end below the average because a few paths do extremely well.
    ''', 'Theoretical median', '''
        import math
        print(round(100 * math.exp(0.07 - 0.02), 2))
    ''')],
    [P('Expected price (two decimals) after 1 year: S₀ = 100, μ = 7%', '100*math.exp(0.07)', 'S₀e^{μT}.', tol=0.005),
     P('Median price (two decimals): S₀ = 100, μ = 7%, σ = 20%, T = 1', '100*math.exp(0.05)', 'S₀e^{(μ − σ²/2)T}.', tol=0.005),
     P('Log-price drift: μ = 10%, σ = 30%', 0.055, 'μ − σ²/2.')],
    [('Under GBM, most paths end...', ['below the mean', 'above the mean'], 0, 'The mean is pulled up by a few big winners.'),
     ('GBM lacks...', ['fat tails and jumps', 'positive prices'], 0, '')],
    ('Fan of outcomes', [
        ('Percentiles of 3-year outcomes for $10,000', 'import random, math\nrandom.seed(9)\nends = []\nfor _ in range(4000):\n    z = random.gauss(0, 1)\n    ends.append(10000 * math.exp((0.07 - 0.02) * 3 + 0.2 * math.sqrt(3) * z))\nends.sort()'),
        ('5th, 50th and 95th percentiles', 'print([round(ends[int(p * 4000)]) for p in (0.05, 0.5, 0.95)])')]),
    ('One step', '''
        With S = 100, μ = 0.08, σ = 0.25, Δt = 1/252 and Z = 1.0, print the next price rounded to 4 decimals.
    ''', 'import math\ndt = 1 / 252\nprint(round(100 * math.exp((0.08 - 0.25 ** 2 / 2) * dt + 0.25 * math.sqrt(dt) * 1.0), 4))', 'Exact GBM step.'),
    ('GBM step?', 'S ← S·exp((μ − σ²/2)Δt + σ√Δt Z).'))

L('Monte Carlo pricing and risk', 20, ['m340.mc-pricing'], [
    ('Pricing by simulation', '''
        Price = e^{−rT} × average payoff over risk-neutral paths (drift r instead of μ). Works for any payoff: Asian (average price), barrier, baskets.

        Report the standard error: price ± 1.96·sd/√N.

        **Value at Risk** (VaR): the loss not exceeded with, say, 95% confidence. **Expected shortfall**: the average loss beyond VaR (more informative about the tail).
    ''', 'Monte Carlo call price vs Black-Scholes', '''
        import random, math, statistics as st
        random.seed(10)
        S, K, r, sigma, T, N = 100, 100, 0.05, 0.2, 1.0, 100_000
        pay = [max(S * math.exp((r - sigma ** 2 / 2) * T + sigma * math.sqrt(T) * random.gauss(0, 1)) - K, 0) for _ in range(N)]
        price = math.exp(-r * T) * st.mean(pay)
        se = math.exp(-r * T) * st.stdev(pay) / math.sqrt(N)
        print(round(price, 3), round(se, 3))  ## Black-Scholes: 10.4506
    '''),
    ('VaR and expected shortfall', '''
        Simulate one-day P&L; sort; the 5th percentile loss is the 95% VaR. Average everything worse for expected shortfall.

        VaR says nothing about how bad the bad days are; always look at the tail.
    ''', 'One-day risk of a $1M position', '''
        import random
        random.seed(11)
        pnl = sorted(1_000_000 * random.gauss(0.0003, 0.015) for _ in range(100_000))
        var95 = -pnl[5000]
        es95 = -sum(pnl[:5000]) / 5000
        print(round(var95), round(es95))
    ''')],
    [P('95% half-width: sd 14.7, N = 100,000 (four decimals)', '1.96*14.7/math.sqrt(100000)', '1.96·sd/√N.', tol=0.0001),
     P('Normal 95% one-day VaR (z = 1.645) of $1M at 1.5% vol, zero mean', 24675, '1.645·0.015·10⁶.', unit='$'),
     P('Runs needed to cut the standard error by 4×', 16, '4².')],
    [('Risk-neutral simulation uses drift...', ['r', 'μ'], 0, ''),
     ('Expected shortfall tells you...', ['the average loss beyond VaR', 'the best case'], 0, '')],
    ('Asian option', [
        ('Price an average-price call by simulation (no closed form)', 'import random, math, statistics as st\nrandom.seed(12)\nS0, K, r, sigma, T, steps, N = 100, 100, 0.05, 0.2, 1.0, 50, 20000\ndt = T / steps\npays = []\nfor _ in range(N):\n    S, total = S0, 0.0\n    for _ in range(steps):\n        S *= math.exp((r - sigma ** 2 / 2) * dt + sigma * math.sqrt(dt) * random.gauss(0, 1))\n        total += S\n    pays.append(max(total / steps - K, 0))'),
        ('Price and standard error', 'disc = math.exp(-r * T)\nprint(round(disc * st.mean(pays), 3), round(disc * st.stdev(pays) / math.sqrt(N), 3))')]),
    ('Parametric VaR', '''
        A $250,000 position has daily volatility 2%. Print its 99% one-day VaR using z = 2.326, rounded to the nearest dollar.
    ''', 'print(round(2.326 * 0.02 * 250000))', 'z·σ·value.'),
    ('Value at Risk?', 'A loss level that should be exceeded only with a small probability (e.g. 5%) over a horizon.'))

L('Backtesting and overfitting', 22, ['m340.backtest'], [
    ('Testing a rule on history honestly', '''
        A backtest applies a rule to past data. Common ways it lies:

        - **Look-ahead bias**: using information not available at the time (today's close to trade today)
        - **Survivorship bias**: only testing assets that still exist
        - **Ignoring costs**: commissions, spread, slippage, borrowing
        - **Overfitting**: tuning many parameters until history looks great

        Protect yourself: hold out data, test out-of-sample and walk-forward, count how many variants you tried, and keep the rule simple.
    ''', 'Costs turn a strategy around', '''
        import random
        random.seed(13)
        gross = [random.gauss(0.0004, 0.01) for _ in range(1000)]  ## per trade
        for cost in (0.0, 0.0003, 0.0006):
            net = [g - cost for g in gross]
            print(cost, round(sum(net) * 100, 2))  ## total % over 1000 trades
    '''),
    ('Overfitting by search', '''
        Test enough random rules on noise and the best one will look brilliant in-sample. Its out-of-sample performance is just noise. This is multiple testing (MATH270) with money attached.
    ''', 'The best of 200 random strategies', '''
        import random, statistics as st, math
        random.seed(14)
        market = [random.gauss(0, 0.01) for _ in range(1000)]
        insample, outsample = market[:500], market[500:]
        best = None
        for k in range(200):
            rng = random.Random(k)
            signal = [rng.choice((-1, 1)) for _ in range(1000)]
            ins = [s * r for s, r in zip(signal[:500], insample)]
            sharpe = st.mean(ins) / st.stdev(ins) * math.sqrt(252)
            if best is None or sharpe > best[0]:
                outs = [s * r for s, r in zip(signal[500:], outsample)]
                best = (sharpe, st.mean(outs) / st.stdev(outs) * math.sqrt(252))
        print(round(best[0], 2), round(best[1], 2))
    ''')],
    [P('Expected false "significant" strategies among 200 at α = 0.05', 10, '200 × 0.05.'),
     P('Net edge per trade: gross 0.04%, costs 0.03% (in %)', 0.01, '0.04 − 0.03.', unit='%'),
     P('Data points held out in a 70/30 split of 1000 days', 300, '30%.')],
    [('Using the same day’s close to decide a trade at that close is...', ['look-ahead bias', 'fine'], 0, ''),
     ('The best of many strategies tested on noise...', ['looks great in-sample and fails out-of-sample', 'is reliable'], 0, '')],
    ('Walk-forward test', [
        ('A moving-average rule on a simulated random-walk market', 'import random\nrandom.seed(15)\nrets = [random.gauss(0.0002, 0.01) for _ in range(1500)]\nprices = [100.0]\nfor r in rets:\n    prices.append(prices[-1] * (1 + r))\ndef run(window, start, end, cost=0.0005):\n    total, pos = 0.0, 0\n    for t in range(max(start, window), end):\n        ma = sum(prices[t - window:t]) / window\n        new = 1 if prices[t] > ma else 0\n        total += pos * rets[t] - cost * abs(new - pos)\n        pos = new\n    return total'),
        ('Pick the best window on each training block, then test it on the next block', 'results = []\nfor start in range(0, 1200, 300):\n    best = max((10, 20, 50, 100), key=lambda w: run(w, start, start + 300))\n    results.append((best, round(run(best, start + 300, start + 600) * 100, 2)))\nprint(results)')]),
    ('Cost drag', '''
        A strategy trades 250 times a year with 0.05% round-trip cost per trade. Print the yearly cost drag in percent.
    ''', 'print(round(250 * 0.05, 2))', 'Trades × cost.'),
    ('Main ways backtests lie?', 'Look-ahead bias, survivorship bias, ignored costs and overfitting through many trials.'))
