import { useEffect, useMemo, useRef, useState } from 'react';
import type { Ctx } from '../App';
import { api } from '../api';
import type { Lesson } from '../types';
import { Code, Md, Pill } from '../components/ui';
import { close, parseNum } from '../steps/Drill';
import { INSTRUCTION_LABEL, LEVEL_LABEL, moduleStatus } from '../mastery';

type Item =
    | { kind: 'mc'; module: string; q: string; code?: string; options: string[]; answer: number; lang: string }
    | { kind: 'num'; module: string; q: string; answer: number; tol: number; unit?: string; lang: string };

const PER_MODULE = 3;

function shuffle<T>(xs: T[]): T[] {
    const a = [...xs];
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
}

/** Up to three items per module, mixing kinds: a calculation, an output prediction and a concept question. */
function buildItems(lessons: Lesson[]): Map<string, Item[]> {
    const pools = new Map<string, { num: Item[]; predict: Item[]; quiz: Item[] }>();
    for (const l of lessons) {
        const p = pools.get(l.module) ?? { num: [], predict: [], quiz: [] };
        for (const s of l.steps) {
            if (s.type === 'drill') { s.problems.forEach(x => p.num.push({ kind: 'num', module: l.module, q: x.q, answer: x.answer, tol: x.tol, unit: x.unit, lang: l.lang })); }
            if (s.type === 'quiz') { s.questions.forEach(x => p.quiz.push({ kind: 'mc', module: l.module, q: x.q, code: x.code, options: x.options, answer: x.answer, lang: l.lang })); }
            if (s.type === 'read') {
                const code = s.lines.map(x => x.code).join('\n');
                s.lines.forEach((ln, i) => {
                    if (ln.predict) {
                        const upto = s.lines.slice(0, i + 1).map(x => x.code).join('\n');
                        p.predict.push({ kind: 'mc', module: l.module, q: ln.predict.question, code: upto || code, options: ln.predict.options, answer: ln.predict.answer, lang: l.lang });
                    }
                });
            }
        }
        pools.set(l.module, p);
    }
    const out = new Map<string, Item[]>();
    for (const [m, p] of pools) {
        const [num, pre, quiz] = [shuffle(p.num), shuffle(p.predict), shuffle(p.quiz)];
        const picked: Item[] = [];
        const order = [num, pre, quiz, num, pre, quiz];
        for (const src of order) { if (picked.length < PER_MODULE && src.length) { picked.push(src.shift()!); } }
        if (picked.length) { out.set(m, picked); }
    }
    return out;
}

export function Diagnostic({ ctx, course }: { ctx: Ctx; course: string }) {
    const c = ctx.cat.courses.find(x => x.id === course)!;
    const [lessons, setLessons] = useState<Lesson[]>();
    const [mi, setMi] = useState(0);
    const [ii, setIi] = useState(0);
    const [score, setScore] = useState<Record<string, [number, number]>>({});
    const [val, setVal] = useState('');
    const [stopOffer, setStopOffer] = useState(false);
    const [done, setDone] = useState(false);
    const input = useRef<HTMLInputElement>(null);

    useEffect(() => {
        const ids = c.modules.flatMap(m => m.lessons).filter(id => ctx.cat.lessons.some(l => l.id === id));
        Promise.all(ids.map(id => api.lesson(id))).then(setLessons);
    }, [c, ctx.cat.lessons]);
    const items = useMemo(() => (lessons ? buildItems(lessons) : new Map<string, Item[]>()), [lessons]);
    const modules = c.modules.filter(m => items.has(m.id));
    useEffect(() => { input.current?.focus(); }, [mi, ii]);

    if (!lessons) { return <div className='muted'>Preparing the diagnostic…</div>; }
    if (!modules.length) { return <div className='muted'>This course has no lessons to diagnose yet.</div>; }

    const finish = async (final: Record<string, [number, number]>) => {
        const rows = Object.entries(final).map(([m, [ok, total]]) => [m, ok, total] as [string, number, number]);
        if (rows.length) { await api.saveDiagnostic(course, rows); await ctx.refresh(); }
        setDone(true);
    };

    if (done) {
        return (
            <div className='diagnostic'>
                <button className='back' onClick={() => ctx.go({ to: 'course', id: course })}>← {c.short}</button>
                <div className='eyebrow'>Diagnostic results</div>
                <h1>{c.title}</h1>
                <p className='lead'>Each module now has a recommended level of instruction. A high score only condenses the explanations: you still do the practice, and only a module challenge or an exam can test you out.</p>
                <div className='list'>
                    {c.modules.map(m => {
                        const sc = score[m.id];
                        const st = moduleStatus(ctx, c, m.id);
                        return (
                            <div key={m.id} className='row diag-row'>
                                <span className='row-name'>{m.title}</span>
                                <span className='num'>{sc ? `${sc[0]}/${sc[1]}` : 'not tested'}</span>
                                <Pill kind={st.level === 'understood' ? 'ok' : st.level === 'developing' ? 'accent' : undefined}>{LEVEL_LABEL[st.level]}</Pill>
                                <span className='muted small'>{INSTRUCTION_LABEL[st.instruction]}{st.challengeSuggested ? ' · try the module challenge' : ''}</span>
                            </div>
                        );
                    })}
                </div>
                <button className='btn primary' onClick={() => ctx.go({ to: 'course', id: course })}>Back to the syllabus</button>
            </div>
        );
    }

    const m = modules[mi];
    const list = items.get(m.id)!;
    const it = list[ii];
    const record = (ok: boolean) => {
        const prev = score[m.id] ?? [0, 0];
        const next = { ...score, [m.id]: [prev[0] + (ok ? 1 : 0), prev[1] + 1] as [number, number] };
        setScore(next);
        setVal('');
        if (ii + 1 < list.length) { setIi(ii + 1); return; }
        // Module finished. Adaptive stop: two consecutive modules with nothing right suggests the rest is new too.
        const zero = (id?: string) => !!id && next[id]?.[0] === 0;
        if (mi + 1 >= modules.length) { finish(next); return; }
        if (zero(m.id) && zero(modules[mi - 1]?.id)) { setStopOffer(true); }
        setMi(mi + 1); setIi(0);
    };

    return (
        <div className='diagnostic'>
            <div className='session-head'>
                <span className='eyebrow'>Diagnostic · {c.short} · module {mi + 1} of {modules.length}: {m.title}</span>
                <button className='btn ghost small' onClick={() => finish(score)}>Stop and see results</button>
            </div>
            {stopOffer && (
                <div className='note warn'>
                    The last two modules were new to you, so the rest of this course probably is too. You can stop now (untested modules start with full instruction) or carry on.
                    <div className='walk-actions'>
                        <button className='btn primary small' onClick={() => finish(score)}>Stop here</button>
                        <button className='btn ghost small' onClick={() => setStopOffer(false)}>Carry on</button>
                    </div>
                </div>
            )}
            <p className='muted small'>Answer without notes or a calculator. If you don't know, say so: guessing makes the plan worse.</p>
            <div className='drill-q'><Md src={it.q} lang={it.lang} /></div>
            {it.kind === 'mc' && it.code && <div className='diag-code'><Code code={it.code} lang={it.lang} /></div>}
            {it.kind === 'mc' ? (
                <div className='options'>
                    {it.options.map((o, k) => <button key={k} className='option' onClick={() => record(k === it.answer)}><Md src={o} lang={it.lang} /></button>)}
                </div>
            ) : (
                <div className='drill-row'>
                    <input ref={input} className='drill-input' value={val} inputMode='decimal' placeholder='Answer' onChange={e => setVal(e.target.value)}
                        onKeyDown={e => { if (e.key === 'Enter' && parseNum(val) !== undefined) { record(close(parseNum(val)!, it.answer, it.tol)); } }} />
                    {it.unit && <span className='muted'>{it.unit}</span>}
                    <button className='btn primary' disabled={parseNum(val) === undefined} onClick={() => record(close(parseNum(val)!, it.answer, it.tol))}>Submit</button>
                </div>
            )}
            <button className='btn ghost small' onClick={() => record(false)}>I don't know</button>
        </div>
    );
}
