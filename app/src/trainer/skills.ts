// Generated practice for the Applied Reasoning trainer. Every answer is computed, never typed in,
// and every problem carries the efficient method so a miss teaches something.

export interface Problem { q: string; answer: number; tol: number; unit?: string; method: string }
export interface Skill { id: string; name: string; group: string; levels: number; make: (level: number) => Problem }

const ri = (a: number, b: number) => a + Math.floor(Math.random() * (b - a + 1));
const pick = <T,>(xs: T[]) => xs[ri(0, xs.length - 1)];
const r2 = (x: number) => Math.round(x * 100) / 100;
const fmt = (x: number) => x.toLocaleString('en-US', { maximumFractionDigits: 4 });
const rel = (x: number, pct: number) => Math.abs(x) * pct / 100;

export const SKILLS: Skill[] = [
    {
        id: 'add', name: 'Addition by place value', group: 'Arithmetic', levels: 4, make: lv => {
            const [lo, hi] = [[10, 99], [100, 999], [1000, 9999], [10, 999]][lv - 1];
            if (lv === 4) {
                const a = ri(lo, hi) / 10, b = ri(lo, hi) / 100;
                return { q: `${fmt(a)} + ${fmt(b)}`, answer: r2(a + b), tol: 0, method: 'Line up the decimal points: pad to the same number of decimal places, then add place by place.' };
            }
            const a = ri(lo, hi), b = ri(lo, hi);
            return { q: `${fmt(a)} + ${fmt(b)}`, answer: a + b, tol: 0, method: `Add the largest place first: ${fmt(a)} + ${fmt(b - (b % 10))} = ${fmt(a + b - (b % 10))}, then + ${b % 10} = ${fmt(a + b)}.` };
        },
    },
    {
        id: 'sub', name: 'Subtraction and compensation', group: 'Arithmetic', levels: 3, make: lv => {
            const a = ri([50, 300, 2000][lv - 1], [99, 999, 9999][lv - 1]);
            const round = [10, 100, 1000][lv - 1];
            const b = ri(1, Math.floor(a / round)) * round - ri(1, 3);
            return { q: `${fmt(a)} − ${fmt(b)}`, answer: a - b, tol: 0, method: `Compensate: ${fmt(b)} is ${fmt(Math.ceil(b / round) * round - b)} below ${fmt(Math.ceil(b / round) * round)}. ${fmt(a)} − ${fmt(Math.ceil(b / round) * round)} = ${fmt(a - Math.ceil(b / round) * round)}, then add ${fmt(Math.ceil(b / round) * round - b)} back.` };
        },
    },
    {
        id: 'mul', name: 'Multiplication by decomposition', group: 'Arithmetic', levels: 4, make: lv => {
            if (lv === 1) { const a = ri(3, 9), b = ri(12, 99); return { q: `${a} × ${b}`, answer: a * b, tol: 0, method: `Split ${b} = ${b - (b % 10)} + ${b % 10}: ${a}×${b - (b % 10)} = ${a * (b - (b % 10))}, ${a}×${b % 10} = ${a * (b % 10)}, total ${a * b}.` }; }
            if (lv === 2) { const m = ri(2, 9) * 10, d = ri(1, 4); return { q: `${m - d} × ${m + d}`, answer: (m - d) * (m + d), tol: 0, method: `Difference of squares: (${m}−${d})(${m}+${d}) = ${m}² − ${d}² = ${m * m} − ${d * d} = ${(m - d) * (m + d)}.` }; }
            const a = lv === 3 ? ri(12, 99) : ri(101, 999), b = ri(12, 99);
            return { q: `${a} × ${b}`, answer: a * b, tol: 0, method: `Split the smaller factor: ${a}×${b - (b % 10)} = ${fmt(a * (b - (b % 10)))}, ${a}×${b % 10} = ${fmt(a * (b % 10))}, sum ${fmt(a * b)}.` };
        },
    },
    {
        id: 'div', name: 'Mental division', group: 'Arithmetic', levels: 3, make: lv => {
            const d = lv === 1 ? ri(2, 9) : lv === 2 ? ri(11, 25) : pick([4, 8, 16, 25, 125]);
            const qn = lv === 3 ? ri(3, 400) : ri(12, 150);
            const n = d * qn;
            const method = lv === 3 ? `Dividing by ${d} is multiplying by ${fmt(1 / d)}${d === 25 || d === 125 ? ` (×${d === 25 ? 4 : 8}, then ÷${d === 25 ? 100 : 1000})` : ' (halve repeatedly)'}.` : `Chunk it: how many ${d}s in ${fmt(n)}? ${d}×${qn - (qn % 10)} = ${fmt(d * (qn - (qn % 10)))}, remainder ${fmt(d * (qn % 10))} is ${qn % 10} more.`;
            return { q: `${fmt(n)} ÷ ${d}`, answer: qn, tol: 0, method };
        },
    },
    {
        id: 'square', name: 'Squaring', group: 'Arithmetic', levels: 4, make: lv => {
            if (lv === 1) { const a = ri(11, 25); return { q: `${a}²`, answer: a * a, tol: 0, method: `(${a - (a % 10)} + ${a % 10})² = ${(a - (a % 10)) ** 2} + 2·${a - (a % 10)}·${a % 10} + ${(a % 10) ** 2} = ${a * a}.` }; }
            if (lv === 2) { const t = ri(1, 9); const a = t * 10 + 5; return { q: `${a}²`, answer: a * a, tol: 0, method: `Ends in 5: ${t}×${t + 1} = ${t * (t + 1)}, then append 25 → ${a * a}.` }; }
            if (lv === 3) { const a = ri(26, 99); const near = Math.round(a / 10) * 10, d = a - near; return { q: `${a}²`, answer: a * a, tol: 0, method: `Use (a−d)(a+d) + d²: ${a}² = ${a - d}×${a + d} + ${d * d} = ${(a - d) * (a + d)} + ${d * d} = ${a * a}.` }; }
            const a = ri(101, 112); return { q: `${a}²`, answer: a * a, tol: 0, method: `Near 100: (100+${a - 100})² = 10000 + ${2 * (a - 100)}00 + ${(a - 100) ** 2} = ${fmt(a * a)}.` };
        },
    },
    {
        id: 'sqrt', name: 'Square-root estimation', group: 'Estimation', levels: 3, make: lv => {
            const n = lv === 1 ? ri(2, 99) : lv === 2 ? ri(101, 999) : ri(1001, 9999);
            const s = Math.sqrt(n), lo = Math.floor(s);
            const est = lo + (n - lo * lo) / (2 * lo);
            return { q: `Estimate √${fmt(n)} to one decimal place`, answer: r2(s), tol: lv === 3 ? 0.3 : 0.15, method: `${lo}² = ${lo * lo}. Linear step: √n ≈ ${lo} + (n − ${lo * lo}) / (2·${lo}) = ${est.toFixed(2)}. True value ${s.toFixed(3)}.` };
        },
    },
    {
        id: 'pct', name: 'Percentages', group: 'Arithmetic', levels: 3, make: lv => {
            if (lv === 1) { const p = pick([10, 20, 25, 50, 5]), b = ri(4, 90) * 20; return { q: `${p}% of ${fmt(b)}`, answer: b * p / 100, tol: 0, method: `${p}% = 1/${100 / p}: ${fmt(b)} ÷ ${100 / p} = ${fmt(b * p / 100)}.` }; }
            if (lv === 2) { const p = ri(3, 39), b = ri(2, 60) * 20; const a = b * p / 100; return { q: `${p}% of ${fmt(b)}`, answer: a, tol: 0, method: `Build from 10% and 1%: 10% = ${fmt(b / 10)}, 1% = ${fmt(b / 100)}. ${p}% = ${Math.floor(p / 10)}×${fmt(b / 10)} + ${p % 10}×${fmt(b / 100)} = ${fmt(a)}. (Or swap: ${p}% of ${b} = ${b}% of ${p}.)` }; }
            const a = ri(20, 400), ch = pick([-40, -25, -20, -10, 10, 15, 20, 25, 50]); const b = a * (1 + ch / 100);
            return { q: `A value goes from ${fmt(a)} to ${fmt(b)}. Percentage change?`, answer: ch, tol: 0, unit: '%', method: `(new − old) / old = ${fmt(b - a)} / ${fmt(a)} = ${ch}%.` };
        },
    },
    {
        id: 'frac', name: 'Fractions ↔ decimals', group: 'Arithmetic', levels: 2, make: lv => {
            const d = lv === 1 ? pick([2, 4, 5, 8, 20, 25]) : pick([3, 6, 7, 9, 11, 12, 16, 40]);
            let n = ri(1, d - 1); while (gcd(n, d) !== 1) { n = ri(1, d - 1); }
            return { q: `${n}/${d} as a decimal (3 places)`, answer: Math.round(n / d * 1000) / 1000, tol: 0.0011, method: `${d === 3 || d === 6 || d === 9 || d === 12 ? 'Thirds and ninths repeat: 1/3 = 0.333…, 1/9 = 0.111….' : d === 7 ? '1/7 = 0.142857… (six repeating digits).' : d === 11 ? '1/11 = 0.0909…: n/11 repeats 9×n.' : `Scale the denominator to a power of ten: ×${10 ** Math.ceil(Math.log10(d)) / d}.`} ${n}/${d} = ${(n / d).toFixed(4)}.` };
        },
    },
    {
        id: 'sci', name: 'Scientific notation and magnitude', group: 'Estimation', levels: 2, make: lv => {
            const a = ri(11, 99) / 10, b = ri(11, 99) / 10, m = ri(2, 9), n = ri(lv === 1 ? 1 : -6, 9);
            const x = a * 10 ** m * (b * 10 ** n);
            return { q: `(${a} × 10^${m}) × (${b} × 10^${n}) — give the answer, e.g. 3.2e7`, answer: x, tol: rel(x, 3), method: `Multiply mantissas: ${a}×${b} = ${r2(a * b)}; add exponents: ${m}+${n} = ${m + n}. Result ≈ ${r2(a * b)} × 10^${m + n}${a * b >= 10 ? ` = ${r2(a * b / 10)} × 10^${m + n + 1}` : ''}.` };
        },
    },
    {
        id: 'pow2', name: 'Powers of two', group: 'Computing', levels: 2, make: lv => {
            const k = lv === 1 ? ri(1, 16) : ri(17, 40);
            return lv === 1
                ? { q: `2^${k}`, answer: 2 ** k, tol: 0, method: `Anchor at 2^10 = 1024. 2^${k} = ${fmt(2 ** k)}.` }
                : { q: `2^${k}, approximately (within 3%)`, answer: 2 ** k, tol: rel(2 ** k, 3), method: `2^10 ≈ 10^3. 2^${k} = 2^${k % 10} × (2^10)^${Math.floor(k / 10)} ≈ ${2 ** (k % 10)} × 10^${3 * Math.floor(k / 10)}; exact ${fmt(2 ** k)}.` };
        },
    },
    {
        id: 'base', name: 'Binary and hexadecimal', group: 'Computing', levels: 2, make: lv => {
            const n = lv === 1 ? ri(1, 31) : ri(32, 255);
            if (lv === 1 || Math.random() < 0.5) { return { q: `Binary ${n.toString(2)} in decimal`, answer: n, tol: 0, method: `Add place values: ${n.toString(2).split('').map((b, i, a) => b === '1' ? 2 ** (a.length - 1 - i) : 0).filter(Boolean).join(' + ')} = ${n}.` }; }
            return { q: `Hex 0x${n.toString(16).toUpperCase()} in decimal`, answer: n, tol: 0, method: `High digit × 16 + low digit: ${Math.floor(n / 16)}×16 + ${n % 16} = ${n}.` };
        },
    },
    {
        id: 'trace', name: 'Mental code tracing', group: 'Computing', levels: 3, make: lv => {
            if (lv === 1) {
                const a = ri(1, 5), b = a + ri(3, 6), k = ri(2, 5); let x = 0; for (let i = a; i < b; i++) { x += i * k; }
                return { q: `What does this print?\n\n\`\`\`python\nx = 0\nfor i in range(${a}, ${b}):\n    x += i * ${k}\nprint(x)\n\`\`\``, answer: x, tol: 0, method: `i takes ${a}..${b - 1}; their sum is ${(a + b - 1) * (b - a) / 2}, times ${k} = ${x}.` };
            }
            if (lv === 2) {
                const n = ri(5, 9); let a = 0, b = 1; for (let i = 0; i < n; i++) { [a, b] = [b, a + b]; }
                return { q: `What does this print?\n\n\`\`\`python\na, b = 0, 1\nfor _ in range(${n}):\n    a, b = b, a + b\nprint(a)\n\`\`\``, answer: a, tol: 0, method: `Fibonacci: after k steps a is F(k). F(${n}) = ${a}.` };
            }
            const n = ri(6, 30); const f = (m: number): number => (m <= 1 ? 0 : 1 + f(m % 2 === 0 ? m / 2 : m - 1));
            return { q: `What does f(${n}) return?\n\n\`\`\`python\ndef f(n):\n    if n <= 1:\n        return 0\n    return 1 + f(n // 2 if n % 2 == 0 else n - 1)\n\`\`\``, answer: f(n), tol: 0, method: `Trace the calls: halve when even, subtract 1 when odd, count the calls until 1. Result ${f(n)}.` };
        },
    },
    {
        id: 'units', name: 'Approximate unit conversions', group: 'Engineering', levels: 2, make: lv => {
            const c = pick([
                { from: 'mph', to: 'km/h', k: 1.609, tip: '×1.6 (= ×8/5)' }, { from: 'lb', to: 'kg', k: 0.4536, tip: 'halve, then subtract 10%' },
                { from: 'in', to: 'mm', k: 25.4, tip: '×25, plus a little' }, { from: 'psi', to: 'bar', k: 0.06895, tip: '÷14.5 (14.5 psi ≈ 1 bar)' },
                { from: 'lb·ft', to: 'N·m', k: 1.3558, tip: '×1.36 (a third more)' }, { from: 'hp', to: 'kW', k: 0.7457, tip: '×0.75 (three quarters)' },
            ]);
            const v = lv === 1 ? ri(1, 20) * 10 : ri(11, 999);
            return { q: `${fmt(v)} ${c.from} in ${c.to} (within 3%)`, answer: v * c.k, tol: rel(v * c.k, 3), method: `${c.tip}: ≈ ${fmt(r2(v * c.k))} ${c.to} (exact factor ${c.k}).` };
        },
    },
    {
        id: 'power', name: 'Torque, speed and power', group: 'Engineering', levels: 2, make: lv => {
            if (lv === 1) { const t = ri(10, 40) * 10, rpm = ri(10, 80) * 100; const hp = t * rpm / 5252; return { q: `${t} lb·ft at ${fmt(rpm)} rpm — horsepower? (within 5%)`, answer: hp, tol: rel(hp, 5), method: `hp = torque × rpm / 5252. ${t}×${fmt(rpm)} = ${fmt(t * rpm)}; ÷5252 ≈ ÷5000 then trim 5% → ≈ ${Math.round(hp)} hp.` }; }
            const t = ri(10, 60) * 10, rpm = ri(10, 90) * 100; const kw = t * rpm * 2 * Math.PI / 60 / 1000;
            return { q: `${t} N·m at ${fmt(rpm)} rpm — power in kW? (within 5%)`, answer: kw, tol: rel(kw, 5), method: `P = τ·ω, ω = rpm × 2π/60 ≈ rpm/9.55. P = ${t} × ${fmt(rpm)} / 9549 ≈ ${r2(kw)} kW. Double the torque, double the power.` };
        },
    },
    {
        id: 'growth', name: 'Compound growth', group: 'Estimation', levels: 2, make: lv => {
            const r = lv === 1 ? pick([2, 3, 4, 6, 8, 9, 12]) : ri(2, 15), n = lv === 1 ? 72 / r : ri(3, 12), p = ri(1, 20) * 1000;
            const v = p * (1 + r / 100) ** n;
            return lv === 1
                ? { q: `At ${r}% per year, roughly how many years to double?`, answer: Math.log(2) / Math.log(1 + r / 100), tol: 0.8, unit: 'years', method: `Rule of 72: 72 / ${r} = ${r2(72 / r)}. Exact ln2/ln(1+r) = ${r2(Math.log(2) / Math.log(1 + r / 100))}.` }
                : { q: `${fmt(p)} growing ${r}% per year for ${n} years ≈ ? (within 5%)`, answer: v, tol: rel(v, 5), method: `(1+r)^n ≈ e^(rn) = e^${r2(r * n / 100)} ≈ ${r2(Math.exp(r * n / 100))} (slightly high for large r). Exact factor ${r2((1 + r / 100) ** n)} → ${fmt(Math.round(v))}.` };
        },
    },
    {
        id: 'ev', name: 'Expected value', group: 'Estimation', levels: 2, make: lv => {
            const p = ri(1, 9) / 10, win = ri(2, 20) * 10, lose = ri(1, 10) * 10;
            const ev = p * win - (1 - p) * lose;
            return { q: `A bet wins $${win} with probability ${p}${lv === 2 ? '' : ''} and loses $${lose} otherwise. Expected value per bet?`, answer: r2(ev), tol: 0, unit: '$', method: `EV = p·win − (1−p)·loss = ${p}×${win} − ${r2(1 - p)}×${lose} = ${r2(ev)}.${ev < 0 ? ' Negative: repeated play loses on average.' : ''}` };
        },
    },
];

function gcd(a: number, b: number): number { return b ? gcd(b, a % b) : a; }

export const GROUPS = ['Arithmetic', 'Estimation', 'Computing', 'Engineering'];
