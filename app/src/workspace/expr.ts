// A small maths expression language shared by the calculator and the grapher:
// parse once, then evaluate numerically or render as LaTeX from the same tree.
//
//   2x^2 - 3x + 1      implicit multiplication, ^ is a power (right-associative)
//   sqrt(2) * sin(pi/4)
//   a = 9.81           assignment (calculator only)

export type Node =
    | { t: 'num'; v: number; src: string }
    | { t: 'var'; name: string }
    | { t: 'neg'; a: Node }
    | { t: 'bin'; op: '+' | '-' | '*' | '/' | '^'; a: Node; b: Node; implicit?: boolean }
    | { t: 'call'; fn: string; arg: Node };

export const FUNCS: Record<string, (x: number) => number> = {
    sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan,
    sinh: Math.sinh, cosh: Math.cosh, tanh: Math.tanh,
    sqrt: Math.sqrt, cbrt: Math.cbrt, abs: Math.abs, exp: Math.exp, ln: Math.log, log: Math.log10, log2: Math.log2,
    floor: Math.floor, ceil: Math.ceil, round: Math.round,
};
const TRIG = new Set(['sin', 'cos', 'tan']);
const ATRIG = new Set(['asin', 'acos', 'atan']);
export const CONSTS: Record<string, number> = { pi: Math.PI, e: Math.E, tau: 2 * Math.PI };

type Tok = { k: 'num'; v: number; s: string } | { k: 'id'; s: string } | { k: 'op'; s: string } | { k: '(' } | { k: ')' };

export class ParseError extends Error {}

function tokenize(src: string): Tok[] {
    const out: Tok[] = [];
    let i = 0;
    while (i < src.length) {
        const ch = src[i];
        if (/\s/.test(ch)) { i++; continue; }
        const num = /^(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?/.exec(src.slice(i));
        if (num) { out.push({ k: 'num', v: Number(num[0]), s: num[0] }); i += num[0].length; continue; }
        const id = /^[A-Za-z_][A-Za-z_0-9]*/.exec(src.slice(i));
        if (id) { out.push({ k: 'id', s: id[0] }); i += id[0].length; continue; }
        if ('+-*/^'.includes(ch)) { out.push({ k: 'op', s: ch === '*' && src[i + 1] === '*' ? '^' : ch }); i += ch === '*' && src[i + 1] === '*' ? 2 : 1; continue; }
        if (ch === '×' || ch === '·') { out.push({ k: 'op', s: '*' }); i++; continue; }
        if (ch === '÷') { out.push({ k: 'op', s: '/' }); i++; continue; }
        if (ch === '−') { out.push({ k: 'op', s: '-' }); i++; continue; }
        if (ch === '(' || ch === '[') { out.push({ k: '(' }); i++; continue; }
        if (ch === ')' || ch === ']') { out.push({ k: ')' }); i++; continue; }
        throw new ParseError(`Unexpected character "${ch}"`);
    }
    // Implicit multiplication: 2x, 2(x+1), (a)(b), x y, 3sin(x)
    const res: Tok[] = [];
    for (let j = 0; j < out.length; j++) {
        const a = res[res.length - 1], b = out[j];
        const endsValue = a && (a.k === 'num' || a.k === ')' || (a.k === 'id' && !(a.s in FUNCS)));
        const startsValue = b.k === 'num' || b.k === 'id' || b.k === '(';
        if (endsValue && startsValue) {
            if (a.k === 'num' && b.k === 'num') { throw new ParseError('Two numbers in a row'); }
            res.push({ k: 'op', s: '*i' });
        }
        res.push(b);
    }
    return res;
}

const PREC: Record<string, number> = { '+': 1, '-': 1, '*': 2, '*i': 2, '/': 2, '^': 4 };

export function parse(src: string): Node {
    const toks = tokenize(src);
    let p = 0;
    const peek = () => toks[p];
    const expr = (min: number): Node => {
        let left = unary();
        for (;;) {
            const t = peek();
            if (!t || t.k !== 'op') { break; }
            const prec = PREC[t.s];
            if (prec < min) { break; }
            p++;
            const right = expr(t.s === '^' ? prec : prec + 1);
            const op = (t.s === '*i' ? '*' : t.s) as '+' | '-' | '*' | '/' | '^';
            left = { t: 'bin', op, a: left, b: right, implicit: t.s === '*i' };
        }
        return left;
    };
    const unary = (): Node => {
        const t = peek();
        if (t?.k === 'op' && (t.s === '-' || t.s === '+')) {
            p++;
            const a = expr(3);
            return t.s === '-' ? { t: 'neg', a } : a;
        }
        return primary();
    };
    const primary = (): Node => {
        const t = toks[p++];
        if (!t) { throw new ParseError('The expression ends too early'); }
        if (t.k === 'num') { return { t: 'num', v: t.v, src: t.s }; }
        if (t.k === 'id') {
            if (t.s in FUNCS) {
                if (peek()?.k !== '(') { throw new ParseError(`${t.s} needs parentheses: ${t.s}(x)`); }
                p++;
                const arg = expr(0);
                if (toks[p++]?.k !== ')') { throw new ParseError('Missing )'); }
                return { t: 'call', fn: t.s, arg };
            }
            return { t: 'var', name: t.s };
        }
        if (t.k === '(') {
            const e = expr(0);
            if (toks[p++]?.k !== ')') { throw new ParseError('Missing )'); }
            return e;
        }
        if (t.k === 'op') { throw new ParseError(`Unexpected "${t.s === '*i' ? '*' : t.s}"`); }
        throw new ParseError('Unexpected )');
    };
    if (!toks.length) { throw new ParseError('Empty expression'); }
    const n = expr(0);
    if (p < toks.length) { throw new ParseError('Unexpected text after the expression'); }
    return n;
}

export function freeVars(n: Node, out = new Set<string>()): Set<string> {
    if (n.t === 'var' && !(n.name in CONSTS)) { out.add(n.name); }
    if (n.t === 'neg') { freeVars(n.a, out); }
    if (n.t === 'bin') { freeVars(n.a, out); freeVars(n.b, out); }
    if (n.t === 'call') { freeVars(n.arg, out); }
    return out;
}

export function evaluate(n: Node, env: Record<string, number>, degrees = false): number {
    switch (n.t) {
        case 'num': return n.v;
        case 'var':
            if (n.name in env) { return env[n.name]; }
            if (n.name in CONSTS) { return CONSTS[n.name]; }
            throw new ParseError(`"${n.name}" has no value`);
        case 'neg': return -evaluate(n.a, env, degrees);
        case 'call': {
            let x = evaluate(n.arg, env, degrees);
            if (degrees && TRIG.has(n.fn)) { x = (x * Math.PI) / 180; }
            const r = FUNCS[n.fn](x);
            return degrees && ATRIG.has(n.fn) ? (r * 180) / Math.PI : r;
        }
        case 'bin': {
            const a = evaluate(n.a, env, degrees), b = evaluate(n.b, env, degrees);
            switch (n.op) {
                case '+': return a + b;
                case '-': return a - b;
                case '*': return a * b;
                case '/': return a / b;
                case '^': return a ** b;
            }
        }
    }
}

const GREEK = new Set(['alpha', 'beta', 'gamma', 'delta', 'theta', 'lambda', 'mu', 'sigma', 'omega', 'phi', 'rho', 'tau', 'pi', 'epsilon', 'eta', 'kappa', 'nu', 'psi', 'xi', 'zeta']);
const prec = (n: Node) => (n.t === 'bin' ? PREC[n.op] : n.t === 'neg' ? 3 : 9);

export function toLatex(n: Node): string {
    const wrap = (x: Node, need: number) => (prec(x) < need ? `\\left(${toLatex(x)}\\right)` : toLatex(x));
    switch (n.t) {
        case 'num': return n.src.includes('e') || n.src.includes('E') ? (() => { const [m, ex] = n.src.toLowerCase().split('e'); return `${m}\\times 10^{${Number(ex)}}`; })() : n.src;
        case 'var': return GREEK.has(n.name) ? `\\${n.name}` : n.name === 'e' ? 'e' : n.name.length > 1 ? `\\mathrm{${n.name}}` : n.name;
        case 'neg': return `-${wrap(n.a, 3)}`;
        case 'call': {
            const a = toLatex(n.arg);
            if (n.fn === 'sqrt') { return `\\sqrt{${a}}`; }
            if (n.fn === 'cbrt') { return `\\sqrt[3]{${a}}`; }
            if (n.fn === 'abs') { return `\\left|${a}\\right|`; }
            if (n.fn === 'exp') { return `e^{${a}}`; }
            if (n.fn === 'log') { return `\\log_{10}\\left(${a}\\right)`; }
            if (n.fn === 'log2') { return `\\log_{2}\\left(${a}\\right)`; }
            if (['floor', 'ceil'].includes(n.fn)) { return n.fn === 'floor' ? `\\lfloor ${a}\\rfloor` : `\\lceil ${a}\\rceil`; }
            const named = ['sin', 'cos', 'tan', 'sinh', 'cosh', 'tanh', 'ln'].includes(n.fn) ? `\\${n.fn}` : `\\operatorname{${n.fn}}`;
            return `${named}\\left(${a}\\right)`;
        }
        case 'bin':
            switch (n.op) {
                case '/': return `\\frac{${toLatex(n.a)}}{${toLatex(n.b)}}`;
                case '^': return `{${wrap(n.a, 5)}}^{${toLatex(n.b)}}`;
                case '*': {
                    const implicitOk = n.implicit && n.a.t === 'num' && n.b.t !== 'num';
                    return `${wrap(n.a, 2)}${implicitOk ? '' : ' \\cdot '}${wrap(n.b, 2)}`;
                }
                case '+': return `${wrap(n.a, 1)} + ${wrap(n.b, 1)}`;
                case '-': return `${wrap(n.a, 1)} - ${wrap(n.b, 2)}`;
            }
    }
}

/** Formats a result: integers plainly, otherwise up to 10 significant digits. */
export function fmt(x: number): string {
    if (!Number.isFinite(x)) { return Number.isNaN(x) ? 'undefined' : x > 0 ? '∞' : '−∞'; }
    if (Number.isInteger(x) && Math.abs(x) < 1e15) { return String(x); }
    const s = Number(x.toPrecision(10));
    return Math.abs(s) >= 1e9 || (Math.abs(s) < 1e-6 && s !== 0) ? s.toExponential(6) : String(s);
}
