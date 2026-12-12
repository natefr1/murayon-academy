import { useEffect, useMemo, useRef, useState } from 'react';
import katex from 'katex';
import 'katex/dist/katex.min.css';
import { evaluate, fmt, freeVars, parse, toLatex, type Node } from '../workspace/expr';
import { add, dims, Frac, identity, latex, mul, parseMatrix, rref, transpose, type Mat } from '../workspace/frac';

function TeX({ src, display }: { src: string; display?: boolean }) {
    const html = useMemo(() => katex.renderToString(src, { throwOnError: false, displayMode: !!display }), [src, display]);
    return <span className='tex' dangerouslySetInnerHTML={{ __html: html }} />;
}

type Tab = 'calc' | 'graph' | 'matrix';

export function Workspace() {
    const [tab, setTab] = useState<Tab>('calc');
    return (
        <div className='workspace'>
            <div className='eyebrow'>Mathematics workspace</div>
            <h1>Workspace</h1>
            <div className='tabs'>
                {([['calc', 'Calculator'], ['graph', 'Graphing'], ['matrix', 'Matrices']] as [Tab, string][]).map(([t, l]) => (
                    <button key={t} className={`tab ${tab === t ? 'on' : ''}`} onClick={() => setTab(t)}>{l}</button>
                ))}
            </div>
            {tab === 'calc' && <Calculator />}
            {tab === 'graph' && <Graph />}
            {tab === 'matrix' && <Matrices />}
        </div>
    );
}

// ------------------------------------------------------------ calculator

function Calculator() {
    const [src, setSrc] = useState('g = 9.81\nt = 3\nh = 1/2 g t^2\nsqrt(2 h / g)\n47 * 53\nsin(30)');
    const [deg, setDeg] = useState(true);
    const rows = useMemo(() => {
        const env: Record<string, number> = {};
        return src.split('\n').map(line => {
            const text = line.replace(/#.*/, '').trim();
            if (!text) { return { line, empty: true as const }; }
            try {
                const m = /^([A-Za-z_]\w*)\s*=(?!=)\s*(.+)$/.exec(text);
                const node = parse(m ? m[2] : text);
                const v = evaluate(node, { ...env, ans: env.ans ?? NaN }, deg);
                if (m) { env[m[1]] = v; }
                env.ans = v;
                const name = m ? (m[1].length > 1 ? `\\mathrm{${m[1]}}` : m[1]) + ' = ' : '';
                return { line, tex: `${name}${toLatex(node)}`, value: fmt(v) };
            } catch (e) { return { line, error: (e as Error).message }; }
        });
    }, [src, deg]);

    return (
        <div className='calc'>
            <div className='calc-input'>
                <textarea value={src} spellCheck={false} onChange={e => setSrc(e.target.value)} rows={Math.max(8, src.split('\n').length + 1)} />
                <div className='muted small'>
                    One expression per line. <code>name = …</code> stores a value; <code>ans</code> is the previous result. Implicit multiplication works (<code>2x</code>, <code>3(x+1)</code>); <code>^</code> is a power.
                    Functions: sin cos tan asin acos atan sqrt cbrt abs exp ln log log2 floor ceil round; constants pi, e.
                </div>
                <label className='toggle'><input type='checkbox' checked={deg} onChange={e => setDeg(e.target.checked)} /> Angles in degrees</label>
            </div>
            <div className='calc-out'>
                {rows.map((r, i) => (
                    <div key={i} className='calc-row'>
                        {'empty' in r ? <span>&nbsp;</span> : 'error' in r && r.error ? <span className='warn-text small'>{r.error}</span> : (
                            <><TeX src={r.tex!} /><span className='calc-val'>= {r.value}</span></>
                        )}
                    </div>
                ))}
            </div>
        </div>
    );
}

// ------------------------------------------------------------ grapher

const COLORS = ['#e0a040', '#4aa3df', '#7bc67b'];

/** Roots of f on [a, b] by scanning for sign changes, then bisection. */
function roots(f: (x: number) => number, a: number, b: number, n = 800): number[] {
    const out: number[] = [];
    let x0 = a, y0 = f(a);
    for (let i = 1; i <= n; i++) {
        const x1 = a + ((b - a) * i) / n, y1 = f(x1);
        if (Number.isFinite(y0) && Number.isFinite(y1)) {
            if (y0 === 0) { out.push(x0); }
            else if (y0 * y1 < 0 && Math.abs(y1 - y0) < 1e6) {
                let lo = x0, hi = x1;
                for (let k = 0; k < 60; k++) { const m = (lo + hi) / 2; (f(lo) * f(m) <= 0) ? (hi = m) : (lo = m); }
                out.push((lo + hi) / 2);
            }
        }
        x0 = x1; y0 = y1;
    }
    return out.filter((r, i, all) => i === 0 || Math.abs(r - all[i - 1]) > (b - a) / n);
}

function Graph() {
    const [fs, setFs] = useState(['a x^2 + b x + c', '2x + 1', '']);
    const [x0, setX0] = useState(-5);
    const [x1, setX1] = useState(5);
    const [params, setParams] = useState<Record<string, number>>({ a: 1, b: -2, c: -3 });
    const [hover, setHover] = useState<{ x: number; ys: (number | undefined)[] }>();
    const canvas = useRef<HTMLCanvasElement>(null);

    const parsed = fs.map(s => { if (!s.trim()) { return undefined; } try { return { node: parse(s) as Node }; } catch (e) { return { error: (e as Error).message }; } });
    const names = [...new Set(parsed.flatMap(p => (p && 'node' in p ? [...freeVars(p.node!)] : [])))].filter(v => v !== 'x').sort();
    const fn = (i: number) => {
        const p = parsed[i];
        if (!p || !('node' in p)) { return undefined; }
        return (x: number) => { try { return evaluate(p.node!, { ...params, x }); } catch { return NaN; } };
    };
    const fns = [0, 1, 2].map(fn);

    // y range from the visible curves (robust to spikes: 2nd-98th percentile)
    const yr = useMemo(() => {
        const ys: number[] = [];
        fns.forEach(f => { if (f) { for (let i = 0; i <= 200; i++) { const y = f(x0 + ((x1 - x0) * i) / 200); if (Number.isFinite(y)) { ys.push(y); } } } });
        if (!ys.length) { return [-5, 5]; }
        ys.sort((a, b) => a - b);
        let lo = ys[Math.floor(ys.length * 0.02)], hi = ys[Math.floor(ys.length * 0.98)];
        if (hi - lo < 1e-9) { lo -= 1; hi += 1; }
        const pad = (hi - lo) * 0.1;
        return [Math.min(lo - pad, 0), Math.max(hi + pad, 0)];
    }, [fs, params, x0, x1]); // eslint-disable-line react-hooks/exhaustive-deps

    useEffect(() => {
        const cv = canvas.current;
        if (!cv) { return; }
        const W = cv.clientWidth, H = cv.clientHeight, dpr = window.devicePixelRatio || 1;
        cv.width = W * dpr; cv.height = H * dpr;
        const g = cv.getContext('2d')!;
        g.scale(dpr, dpr);
        const [y0, y1] = yr;
        const X = (x: number) => ((x - x0) / (x1 - x0)) * W;
        const Y = (y: number) => H - ((y - y0) / (y1 - y0)) * H;
        const css = getComputedStyle(cv);
        g.clearRect(0, 0, W, H);
        // grid at "nice" steps
        const step = (span: number) => { const p = 10 ** Math.floor(Math.log10(span / 8)); return [1, 2, 5, 10].map(k => k * p).find(s => span / s <= 10)!; };
        g.strokeStyle = css.getPropertyValue('--line') || '#333'; g.lineWidth = 1; g.font = '11px sans-serif'; g.fillStyle = css.getPropertyValue('--t2') || '#888';
        const sx = step(x1 - x0), sy = step(y1 - y0);
        for (let x = Math.ceil(x0 / sx) * sx; x <= x1; x += sx) { g.beginPath(); g.moveTo(X(x), 0); g.lineTo(X(x), H); g.stroke(); g.fillText(fmt(Number(x.toPrecision(6))), X(x) + 2, Math.min(H - 4, Math.max(12, Y(0) + 12))); }
        for (let y = Math.ceil(y0 / sy) * sy; y <= y1; y += sy) { g.beginPath(); g.moveTo(0, Y(y)); g.lineTo(W, Y(y)); g.stroke(); g.fillText(fmt(Number(y.toPrecision(6))), Math.min(W - 30, Math.max(2, X(0) + 4)), Y(y) - 2); }
        g.strokeStyle = css.getPropertyValue('--t2') || '#aaa'; g.lineWidth = 1.5;
        g.beginPath(); g.moveTo(0, Y(0)); g.lineTo(W, Y(0)); g.moveTo(X(0), 0); g.lineTo(X(0), H); g.stroke();
        fns.forEach((f, i) => {
            if (!f) { return; }
            g.strokeStyle = COLORS[i]; g.lineWidth = 2; g.beginPath();
            let pen = false, prev = NaN;
            for (let px = 0; px <= W; px++) {
                const y = f(x0 + ((x1 - x0) * px) / W);
                const ok = Number.isFinite(y) && Math.abs(Y(y)) < 1e5 && !(Number.isFinite(prev) && Math.abs(Y(y) - Y(prev)) > H);
                if (ok) { pen ? g.lineTo(px, Y(y)) : g.moveTo(px, Y(y)); }
                pen = ok; prev = y;
            }
            g.stroke();
            g.fillStyle = COLORS[i];
            roots(f, x0, x1).forEach(r => { g.beginPath(); g.arc(X(r), Y(0), 4, 0, 7); g.fill(); });
        });
        if (hover) { g.strokeStyle = '#888'; g.setLineDash([4, 4]); g.beginPath(); g.moveTo(X(hover.x), 0); g.lineTo(X(hover.x), H); g.stroke(); g.setLineDash([]); }
    }, [fs, params, x0, x1, yr, hover]); // eslint-disable-line react-hooks/exhaustive-deps

    const intersections = fns[0] && fns[1] ? roots(x => fns[0]!(x) - fns[1]!(x), x0, x1) : [];
    return (
        <div className='graph'>
            <div className='graph-side'>
                {fs.map((s, i) => {
                    const p = parsed[i];
                    return (
                        <div key={i} className='fn-row'>
                            <span className='swatch' style={{ background: COLORS[i] }} />
                            <span className='muted'>y =</span>
                            <input value={s} placeholder={`f${i + 1}(x)`} onChange={e => setFs(fs.map((v, k) => (k === i ? e.target.value : v)))} />
                            {p && 'node' in p && <div className='fn-tex'><TeX src={`y = ${toLatex(p.node!)}`} /></div>}
                            {p && 'error' in p && <div className='warn-text small'>{p.error}</div>}
                            {fns[i] && <div className='muted small'>Roots in view: {roots(fns[i]!, x0, x1).map(r => fmt(Number(r.toPrecision(8)))).join(', ') || 'none'}</div>}
                        </div>
                    );
                })}
                {intersections.length > 0 && <div className='small'>Curves 1 and 2 meet at x = {intersections.map(r => fmt(Number(r.toPrecision(8)))).join(', ')}</div>}
                <div className='range-row'>
                    <label>x from <input type='number' value={x0} onChange={e => setX0(Number(e.target.value))} /></label>
                    <label>to <input type='number' value={x1} onChange={e => setX1(Number(e.target.value))} /></label>
                </div>
                {names.map(n => (
                    <label key={n} className='slider'>
                        <span>{n} = {fmt(params[n] ?? 1)}</span>
                        <input type='range' min={-10} max={10} step={0.1} value={params[n] ?? 1} onChange={e => setParams({ ...params, [n]: Number(e.target.value) })} />
                    </label>
                ))}
            </div>
            <div className='graph-main'>
                <canvas ref={canvas} className='graph-canvas'
                    onMouseMove={e => { const r = e.currentTarget.getBoundingClientRect(); const x = x0 + ((e.clientX - r.left) / r.width) * (x1 - x0); setHover({ x, ys: fns.map(f => f?.(x)) }); }}
                    onMouseLeave={() => setHover(undefined)} />
                <div className='muted small graph-read'>
                    {hover ? <>x = {fmt(Number(hover.x.toPrecision(6)))}{hover.ys.map((y, i) => (y === undefined ? null : <span key={i} style={{ color: COLORS[i] }}> · y{i + 1} = {fmt(Number(y.toPrecision(6)))}</span>))}</> : 'Move over the graph to read values. Dots mark roots.'}
                </div>
            </div>
        </div>
    );
}

// ------------------------------------------------------------ matrices

function Matrices() {
    const [a, setA] = useState('2 1 -1\n-3 -1 2\n-2 1 2');
    const [b, setB] = useState('8\n-11\n-3');
    const [out, setOut] = useState<{ title: string; tex?: string; steps?: { text: string; tex: string }[]; note?: string; error?: string }>();

    const run = (op: string) => {
        try {
            const A = parseMatrix(a);
            const B = () => parseMatrix(b);
            const sq = () => { if (A.length !== A[0].length) { throw new Error(`A must be square (it is ${dims(A)})`); } };
            if (op === 'add') { setOut({ title: 'A + B', tex: latex(add(A, B())) }); }
            if (op === 'sub') { setOut({ title: 'A − B', tex: latex(add(A, B(), -1)) }); }
            if (op === 'mul') { setOut({ title: 'A · B', tex: latex(mul(A, B())) }); }
            if (op === 'tr') { setOut({ title: 'Aᵀ', tex: latex(transpose(A)) }); }
            if (op === 'det') { sq(); const r = rref(A); setOut({ title: 'det A', tex: `\\det A = ${r.det.toLatex()}`, note: 'The product of the pivots, with a sign change for each row swap.' }); }
            if (op === 'rank') { const r = rref(A); setOut({ title: 'rank A', tex: `\\operatorname{rank} A = ${r.pivots.length}`, steps: r.steps.map(s => ({ text: s.text, tex: latex(s.m) })) }); }
            if (op === 'inv') {
                sq();
                const n = A.length;
                const r = rref(A.map((row, i) => [...row, ...identity(n)[i]]), n);
                if (r.det.isZero()) { setOut({ title: 'A⁻¹', note: 'A is singular (determinant 0): it has no inverse.', steps: r.steps.map(s => ({ text: s.text, tex: latex(s.m) })) }); return; }
                setOut({ title: 'A⁻¹', tex: latex(r.m.map(row => row.slice(n))), steps: r.steps.map(s => ({ text: s.text, tex: latex(s.m) })), note: 'Row-reduce [A | I] until the left block is I; the right block is A⁻¹.' });
            }
            if (op === 'solve') {
                const Bm = B();
                if (Bm.length !== A.length || Bm[0].length !== 1) { throw new Error(`b must be a column with ${A.length} rows`); }
                const n = A[0].length;
                const r = rref(A.map((row, i) => [...row, Bm[i][0]]), n);
                const inconsistent = r.m.some(row => row.slice(0, n).every(x => x.isZero()) && !row[n].isZero());
                let note: string, tex: string | undefined;
                if (inconsistent) { note = 'No solution: a row reads 0 = (non-zero).'; }
                else if (r.pivots.length < n) { note = `Infinitely many solutions: ${n - r.pivots.length} free variable(s).`; }
                else { tex = `x = ${latex(r.m.slice(0, n).map(row => [row[n]]))}`; note = 'Unique solution, read from the last column.'; }
                setOut({ title: 'Solve A x = b', tex, note, steps: r.steps.map(s => ({ text: s.text, tex: latex(s.m) })) });
            }
            if (op === 'eig') {
                sq();
                if (A.length !== 2) { throw new Error('Eigenvalues are available for 2×2 matrices in this version.'); }
                const [[p, q], [r, s]] = A.map(row => row.map(x => x.toNumber()));
                const tr = p + s, det = p * s - q * r, disc = tr * tr - 4 * det;
                const tex = disc >= 0
                    ? `\\lambda = ${fmt((tr + Math.sqrt(disc)) / 2)},\\; ${fmt((tr - Math.sqrt(disc)) / 2)}`
                    : `\\lambda = ${fmt(tr / 2)} \\pm ${fmt(Math.sqrt(-disc) / 2)}\\,i`;
                setOut({ title: 'Eigenvalues', tex, note: `From λ² − (trace)λ + det = 0 with trace ${fmt(tr)} and det ${fmt(det)}.` });
            }
        } catch (e) { setOut({ title: 'Error', error: (e as Error).message }); }
    };

    let preview: { A?: Mat; B?: Mat } = {};
    try { preview = { A: parseMatrix(a) }; } catch { /* shown on use */ }
    try { preview.B = parseMatrix(b); } catch { /* shown on use */ }
    return (
        <div className='matrix'>
            <div className='matrix-inputs'>
                <label>A <span className='muted small'>(rows on lines, entries separated by spaces; fractions like 1/3 are exact)</span>
                    <textarea value={a} rows={5} spellCheck={false} onChange={e => setA(e.target.value)} />
                    {preview.A && <TeX src={`A = ${latex(preview.A)}`} display />}
                </label>
                <label>B or b
                    <textarea value={b} rows={5} spellCheck={false} onChange={e => setB(e.target.value)} />
                    {preview.B && <TeX src={`B = ${latex(preview.B)}`} display />}
                </label>
            </div>
            <div className='matrix-ops'>
                {[['solve', 'Solve Ax = b'], ['det', 'det A'], ['inv', 'A⁻¹'], ['rank', 'rank A'], ['tr', 'Aᵀ'], ['add', 'A + B'], ['sub', 'A − B'], ['mul', 'A · B'], ['eig', 'Eigenvalues (2×2)']].map(([op, l]) => (
                    <button key={op} className='btn secondary small' onClick={() => run(op)}>{l}</button>
                ))}
            </div>
            {out && (
                <div className='card matrix-out'>
                    <h3>{out.title}</h3>
                    {out.error && <div className='warn-text'>{out.error}</div>}
                    {out.tex && <TeX src={out.tex} display />}
                    {out.note && <p className='muted small'>{out.note}</p>}
                    {out.steps && out.steps.length > 0 && (
                        <details>
                            <summary>Elimination steps ({out.steps.length})</summary>
                            {out.steps.map((s, i) => <div key={i} className='elim-step'><span className='small'>{i + 1}. {s.text}</span><TeX src={s.tex} display /></div>)}
                        </details>
                    )}
                </div>
            )}
            <p className='muted small'>Arithmetic here is exact (fractions, not decimals), so elimination steps show the real numbers. <Frac0 /></p>
        </div>
    );
}

// A tiny live demonstration that the arithmetic is exact.
function Frac0() {
    const third = Frac.parse('1/3');
    return <span>For example 1/3 + 1/3 + 1/3 = {third.add(third).add(third).toString()}.</span>;
}
