import { useEffect, useState } from 'react';
import type { Ctx } from '../App';
import { api } from '../api';
import type { CheckRes, Lesson, Step } from '../types';
import { Editor } from '../components/Editor';
import { Md } from '../components/ui';

type A = Extract<Step, { type: 'assignment' }>;

/**
 * Test out of a module by solving every one of its assignments without hints, walkthroughs or
 * solutions. The app grades all of them itself; only a full pass marks the module's lessons done.
 */
export function Challenge({ ctx, course, module }: { ctx: Ctx; course: string; module: string }) {
    const c = ctx.cat.courses.find(x => x.id === course);
    const m = c?.modules.find(x => x.id === module);
    const [lessons, setLessons] = useState<Lesson[]>();
    const [code, setCode] = useState<Record<string, string>>({});
    const [at, setAt] = useState(0);
    const [busy, setBusy] = useState(false);
    const [res, setRes] = useState<{ passed: boolean; results: [string, CheckRes][] }>();

    useEffect(() => {
        if (!m) { return; }
        Promise.all(m.lessons.map(id => api.lesson(id))).then(ls => {
            setLessons(ls);
            setCode(Object.fromEntries(ls.map(l => [l.id, (l.steps[l.steps.length - 1] as A).start ?? ''])));
        });
    }, [m]);
    if (!c || !m) { return <div className='muted'>Module not found.</div>; }
    if (!lessons) { return <div className='muted'>Loading…</div>; }

    const l = lessons[at];
    const a = l.steps[l.steps.length - 1] as A;
    const submit = async () => {
        setBusy(true);
        try {
            const r = await api.challenge(course, module, lessons.map(x => [x.id, code[x.id] ?? '']));
            setRes(r);
            if (r.passed) { await ctx.refresh(); }
        } finally { setBusy(false); }
    };
    const resFor = (id: string) => res?.results.find(r => r[0] === id)?.[1];

    return (
        <div className='challenge'>
            <button className='back' onClick={() => ctx.go({ to: 'course', id: course })}>← {c.short}</button>
            <div className='eyebrow'>Module challenge</div>
            <h1>{m.title}</h1>
            <p className='lead'>Solve all {lessons.length} assignments from this module on your own: no walkthroughs, hints or solutions. Pass every one and the module is marked as tested out. Fail any and nothing changes; the lessons are still there.</p>
            {res?.passed && <div className='note ok'><b>Passed.</b> All {lessons.length} lessons in this module are recorded as tested out. <button className='btn ghost' onClick={() => ctx.go({ to: 'course', id: course })}>Back to the syllabus</button></div>}
            {res && !res.passed && <div className='note warn'>{res.results.filter(r => r[1].ok).length} of {res.results.length} passed. Fix the marked ones and submit again, or study those lessons.</div>}
            <div className='challenge-tabs'>
                {lessons.map((x, i) => {
                    const r = resFor(x.id);
                    return <button key={x.id} className={`chip ${i === at ? 'on' : ''} ${r ? (r.ok ? 'ok' : 'bad') : ''}`} onClick={() => setAt(i)}>{i + 1}. {x.title}</button>;
                })}
            </div>
            <div className='challenge-task'>
                <h2>{a.title}</h2>
                <Md src={a.prompt} lang={l.lang} />
                <div className='reqs'>
                    <div className='eyebrow'>Your program must</div>
                    <ul>{a.requirements.map(q => {
                        const row = resFor(l.id)?.rows.find(r => r.name === q);
                        return <li key={q} className={row ? (row.ok ? 'req-ok' : 'req-bad') : ''}><span className='req-mark'>{row ? (row.ok ? '✓' : '✗') : '•'}</span><Md src={q} lang={l.lang} /></li>;
                    })}</ul>
                </div>
                {resFor(l.id) && !resFor(l.id)!.ok && <div className='feedback bad'><Md src={resFor(l.id)!.say ?? resFor(l.id)!.error ?? 'Not passing yet.'} lang={l.lang} /></div>}
                <div className='challenge-editor'>
                    <Editor key={l.id} value={code[l.id] ?? ''} lang={l.lang} onChange={v => setCode(prev => ({ ...prev, [l.id]: v }))} />
                </div>
            </div>
            <div className='walk-actions'>
                <button className='btn ghost' disabled={at === 0} onClick={() => setAt(at - 1)}>← Previous</button>
                <button className='btn ghost' disabled={at === lessons.length - 1} onClick={() => setAt(at + 1)}>Next →</button>
                <button className='btn primary' disabled={busy || !!res?.passed} onClick={submit}>{busy ? 'Grading all assignments…' : 'Submit challenge'}</button>
            </div>
        </div>
    );
}
