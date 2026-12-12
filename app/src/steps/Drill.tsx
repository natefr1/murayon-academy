import { useEffect, useRef, useState } from 'react';
import type { StepProps } from '../screens/Lesson';
import { Md } from '../components/ui';

type S = Extract<import('../types').Step, { type: 'drill' }>;

/** Reads a typed number: "40.8", "1,200", "-3/4", "2.5e6". Returns undefined when it isn't one. */
export function parseNum(raw: string): number | undefined {
    const s = raw.trim().replace(/,/g, '').replace(/\s+/g, '');
    if (!s) { return undefined; }
    const frac = s.match(/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/);
    if (frac) { const d = Number(frac[2]); return d === 0 ? undefined : Number(frac[1]) / d; }
    if (!/^-?(\d+\.?\d*|\.\d+)(e-?\d+)?$/i.test(s)) { return undefined; }
    return Number(s);
}

export function close(x: number, answer: number, tol: number): boolean {
    return Math.abs(x - answer) <= tol + 1e-9 * Math.max(1, Math.abs(answer));
}

/**
 * No-calculator practice. One problem at a time; accuracy first, time is shown but never scored here.
 * Two misses reveal the answer and the efficient method, and the step is marked as assisted.
 */
export function DrillStep({ lesson, step, done, onDone }: StepProps<S>) {
    const n = step.problems.length;
    const [i, setI] = useState(done ? n : 0);
    const [val, setVal] = useState('');
    const [misses, setMisses] = useState(0);
    const [state, setState] = useState<'ask' | 'right' | 'wrong' | 'shown'>('ask');
    const [tries, setTries] = useState(0);
    const [assisted, setAssisted] = useState(false);
    const [t0, setT0] = useState(() => Date.now());
    const [secs, setSecs] = useState(0);
    const input = useRef<HTMLInputElement>(null);
    const p = step.problems[Math.min(i, n - 1)];

    useEffect(() => { input.current?.focus(); }, [i, state]);
    useEffect(() => { if (i >= n && !done) { onDone(tries, assisted); } }, [i]); // eslint-disable-line react-hooks/exhaustive-deps

    const submit = () => {
        const x = parseNum(val);
        if (x === undefined) { return; }
        setTries(tries + 1);
        if (close(x, p.answer, p.tol)) { setSecs(Math.round((Date.now() - t0) / 1000)); setState('right'); return; }
        const m = misses + 1;
        setMisses(m);
        if (m >= 2) { setAssisted(true); setState('shown'); } else { setState('wrong'); }
    };
    const next = () => { setI(i + 1); setVal(''); setMisses(0); setState('ask'); setT0(Date.now()); };

    if (i >= n) {
        return (
            <article className='reading-col'>
                <div className='eyebrow'>Practice · {step.title}</div>
                <div className='note ok'>All {n} problems done{assisted ? ' (some with the answer shown, so they come back in review)' : ''}.</div>
                <button className='btn ghost' onClick={() => { setI(0); setState('ask'); setVal(''); }}>Practise again</button>
            </article>
        );
    }
    const fmt = (x: number) => (Number.isInteger(x) ? String(x) : String(Number(x.toPrecision(10))));
    return (
        <article className='reading-col'>
            <div className='eyebrow'>Practice · {step.title} · problem {i + 1} of {n} · no calculator</div>
            {i === 0 && step.intro && <Md src={step.intro} lang={lesson.lang} />}
            <div className='drill-q'><Md src={p.q} lang={lesson.lang} /></div>
            <div className='drill-row'>
                <input ref={input} className='drill-input' value={val} inputMode='decimal' disabled={state === 'right' || state === 'shown'}
                    placeholder='Your answer' onChange={e => { setVal(e.target.value); if (state === 'wrong') { setState('ask'); } }}
                    onKeyDown={e => { if (e.key === 'Enter') { state === 'right' || state === 'shown' ? next() : submit(); } }} />
                {p.unit && <span className='muted'>{p.unit}</span>}
                {state === 'ask' || state === 'wrong'
                    ? <button className='btn primary' disabled={parseNum(val) === undefined} onClick={submit}>Check</button>
                    : <button className='btn primary' onClick={next}>{i === n - 1 ? 'Finish' : 'Next problem'}</button>}
            </div>
            {p.tol > 0 && state === 'ask' && <div className='muted small'>An estimate within ±{fmt(p.tol)} counts.</div>}
            {state === 'wrong' && <div className='why wrong'><b>Not yet.</b> Check each step of your working and try once more.</div>}
            {(state === 'right' || state === 'shown') && (
                <div className={`why ${state === 'right' ? 'right' : 'wrong'}`}>
                    <b>{state === 'right' ? `Correct (${secs}s).` : `Answer: ${fmt(p.answer)}${p.unit ? ' ' + p.unit : ''}.`}</b>
                    <Md src={p.method} lang={lesson.lang} />
                </div>
            )}
        </article>
    );
}
