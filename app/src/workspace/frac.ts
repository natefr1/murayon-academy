// Exact rational arithmetic with BigInt, so matrix elimination shows exact steps (1/3, not 0.3333).

export class Frac {
    readonly n: bigint;
    readonly d: bigint;
    constructor(n: bigint, d: bigint = 1n) {
        if (d === 0n) { throw new Error('Division by zero'); }
        if (d < 0n) { n = -n; d = -d; }
        const g = gcd(n < 0n ? -n : n, d);
        this.n = g ? n / g : n;
        this.d = g ? d / g : d;
    }
    /** Parses "3", "-2.5", "1/3" or "1e-3" exactly. */
    static parse(s: string): Frac {
        const t = s.trim();
        const m = /^(-?\d+)\/(\d+)$/.exec(t);
        if (m) { return new Frac(BigInt(m[1]), BigInt(m[2])); }
        const e = /^(-?)(\d*)\.?(\d*)(?:[eE]([-+]?\d+))?$/.exec(t);
        if (!e || (e[2] === '' && e[3] === '')) { throw new Error(`"${s}" is not a number`); }
        const digits = BigInt((e[2] || '0') + e[3]);
        let num = e[1] ? -digits : digits;
        let den = 10n ** BigInt(e[3].length);
        const ex = Number(e[4] ?? 0);
        if (ex > 0) { num *= 10n ** BigInt(ex); } else if (ex < 0) { den *= 10n ** BigInt(-ex); }
        return new Frac(num, den);
    }
    static of(x: number | bigint) { return new Frac(BigInt(x)); }
    add(o: Frac) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
    sub(o: Frac) { return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
    mul(o: Frac) { return new Frac(this.n * o.n, this.d * o.d); }
    div(o: Frac) { return new Frac(this.n * o.d, this.d * o.n); }
    neg() { return new Frac(-this.n, this.d); }
    isZero() { return this.n === 0n; }
    toNumber() { return Number(this.n) / Number(this.d); }
    toString() { return this.d === 1n ? String(this.n) : `${this.n}/${this.d}`; }
    toLatex() { return this.d === 1n ? String(this.n) : `${this.n < 0n ? '-' : ''}\\frac{${this.n < 0n ? -this.n : this.n}}{${this.d}}`; }
}

function gcd(a: bigint, b: bigint): bigint {
    while (b) { [a, b] = [b, a % b]; }
    return a;
}

export type Mat = Frac[][];

export function parseMatrix(src: string): Mat {
    const rows = src.trim().split(/\n|;/).map(r => r.trim()).filter(Boolean).map(r => r.split(/[\s,]+/).filter(Boolean).map(Frac.parse));
    if (!rows.length) { throw new Error('Enter at least one row'); }
    if (rows.some(r => r.length !== rows[0].length)) { throw new Error('Every row needs the same number of entries'); }
    return rows;
}

export const dims = (m: Mat) => `${m.length}×${m[0].length}`;
export const latex = (m: Mat) => `\\begin{bmatrix}${m.map(r => r.map(x => x.toLatex()).join(' & ')).join(' \\\\ ')}\\end{bmatrix}`;

export function add(a: Mat, b: Mat, sign = 1): Mat {
    if (a.length !== b.length || a[0].length !== b[0].length) { throw new Error(`Sizes differ: ${dims(a)} and ${dims(b)}`); }
    return a.map((r, i) => r.map((x, j) => (sign > 0 ? x.add(b[i][j]) : x.sub(b[i][j]))));
}

export function mul(a: Mat, b: Mat): Mat {
    if (a[0].length !== b.length) { throw new Error(`Can't multiply ${dims(a)} by ${dims(b)}: columns of A must equal rows of B`); }
    return a.map(r => b[0].map((_, j) => r.reduce((s, x, k) => s.add(x.mul(b[k][j])), Frac.of(0))));
}

export const transpose = (a: Mat): Mat => a[0].map((_, j) => a.map(r => r[j]));

export interface Step { text: string; m: Mat }

/**
 * Gauss-Jordan elimination on an augmented matrix, recording each row operation.
 * Returns the reduced matrix, the pivot columns and the determinant of the left square block.
 */
export function rref(input: Mat, leftCols = input[0].length): { m: Mat; steps: Step[]; pivots: number[]; det: Frac } {
    const m = input.map(r => [...r]);
    const steps: Step[] = [];
    const pivots: number[] = [];
    let det = Frac.of(1);
    let row = 0;
    for (let col = 0; col < leftCols && row < m.length; col++) {
        const p = m.findIndex((r, i) => i >= row && !r[col].isZero());
        if (p < 0) { det = Frac.of(0); continue; }
        if (p !== row) { [m[p], m[row]] = [m[row], m[p]]; det = det.neg(); steps.push({ text: `Swap R${row + 1} and R${p + 1}`, m: m.map(r => [...r]) }); }
        const pv = m[row][col];
        if (!(pv.n === 1n && pv.d === 1n)) {
            det = det.mul(pv);
            m[row] = m[row].map(x => x.div(pv));
            steps.push({ text: `R${row + 1} ÷ ${pv.toString()}`, m: m.map(r => [...r]) });
        }
        for (let i = 0; i < m.length; i++) {
            if (i === row || m[i][col].isZero()) { continue; }
            const f = m[i][col];
            m[i] = m[i].map((x, j) => x.sub(f.mul(m[row][j])));
            steps.push({ text: `R${i + 1} − (${f.toString()})·R${row + 1}`, m: m.map(r => [...r]) });
        }
        pivots.push(col);
        row++;
    }
    if (pivots.length < Math.min(leftCols, m.length) || leftCols !== m.length) { det = Frac.of(0); }
    return { m, steps, pivots, det };
}

export function identity(n: number): Mat {
    return Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => Frac.of(i === j ? 1 : 0)));
}
