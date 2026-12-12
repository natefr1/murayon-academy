import { useState } from 'react';
import type { Ctx } from '../App';
import { isComplete } from '../api';
import { Bar, Pill, Ring } from '../components/ui';
import { courseStats } from './Home';
import { INSTRUCTION_LABEL, LEVEL_LABEL, moduleStatus } from '../mastery';

export function CourseScreen({ ctx, id }: { ctx: Ctx; id: string }) {
    const c = ctx.cat.courses.find(x => x.id === id);
    const s = c ? courseStats(ctx, c) : undefined;
    const meta = new Map(ctx.cat.lessons.map(l => [l.id, l]));
    const [open, setOpen] = useState<string | undefined>(() => c?.modules.find(m => m.lessons.includes(s?.next?.id ?? ''))?.id ?? c?.modules[0]?.id);
    if (!c || !s) { return <div className='muted'>Course not found.</div>; }

    return (
        <div className='course'>
            <button className='back' onClick={() => ctx.go({ to: 'courses' })}>← Courses</button>
            <div className='course-head'>
                <div>
                    <div className='eyebrow'>{c.code}</div>
                    <h1>{c.title}</h1>
                    <p className='lead'>{c.summary}</p>
                    {c.note && <div className='note'>{c.note}</div>}
                    <div className='continue-progress'><Bar pct={s.pct} /><span className='num'>{s.done} of {s.ls.length} lessons</span></div>
                    <div className='course-actions'>
                        {s.next && <button className='btn primary' onClick={() => ctx.go({ to: 'lesson', id: s.next!.id })}>{s.done ? 'Continue' : 'Start course'}</button>}
                        {s.ls.length > 0 && <button className='btn secondary' onClick={() => ctx.go({ to: 'diagnostic', course: c.id })}>{ctx.diag.some(d => d.course === c.id) ? 'Retake the diagnostic' : 'Take the diagnostic'}</button>}
                    </div>
                    {s.ls.length > 0 && !s.done && !ctx.diag.some(d => d.course === c.id) && (
                        <div className='note'>Start with the diagnostic: about three questions per module. Modules you already understand get condensed explanations, so you don't repeat what you know.</div>
                    )}
                </div>
            </div>

            <h2>Syllabus</h2>
            <div className='syllabus'>
                {c.modules.map((m, i) => {
                    const ls = m.lessons.map(l => meta.get(l)).filter(Boolean);
                    const done = ls.filter(l => isComplete(l!.steps, ctx.prog[l!.id])).length;
                    const pct = ls.length ? Math.round((done * 100) / ls.length) : 0;
                    const isOpen = open === m.id;
                    const st = ls.length ? moduleStatus(ctx, c, m.id) : undefined;
                    return (
                        <div key={m.id} className={`module ${isOpen ? 'open' : ''}`}>
                            <button className='module-head' onClick={() => setOpen(isOpen ? undefined : m.id)}>
                                {ls.length ? <Ring pct={pct} /> : <span className='ring-empty'>{i + 1}</span>}
                                <div className='module-text'>
                                    <div className='module-title'>{i + 1}. {m.title}</div>
                                    <div className='muted'>{m.summary}</div>
                                </div>
                                {!ls.length && <Pill>Coming in an update</Pill>}
                                {st && st.level !== 'not-assessed' && <span title={st.basis}><Pill kind={['advanced', 'mastered', 'competent'].includes(st.level) ? 'ok' : st.level === 'review' ? 'warn' : 'accent'}>{LEVEL_LABEL[st.level]}</Pill></span>}
                                <span className='chev'>{isOpen ? '▴' : '▾'}</span>
                            </button>
                            {isOpen && (
                                <div className='module-body'>
                                    {st && st.level !== 'not-assessed' && (
                                        <div className='module-status muted small'><b>{LEVEL_LABEL[st.level]}</b> · {INSTRUCTION_LABEL[st.instruction]}. {st.basis}</div>
                                    )}
                                    {ls.length > 0 && done < ls.length && (
                                        <div className='challenge-offer'>
                                            <span className='muted small'>Already know this? Solve the module's {ls.length} assignments on your own to test out.</span>
                                            <button className='btn ghost small' onClick={() => ctx.go({ to: 'challenge', course: c.id, module: m.id })}>Challenge this module</button>
                                        </div>
                                    )}
                                    {ls.length ? ls.map((l, j) => {
                                        const p = ctx.prog[l!.id];
                                        const complete = isComplete(l!.steps, p);
                                        return (
                                            <button key={l!.id} className={`lesson-row ${s.next?.id === l!.id ? 'current' : ''}`} onClick={() => ctx.go({ to: 'lesson', id: l!.id })}>
                                                <span className={`check ${complete ? 'done' : p ? 'part' : ''}`} title={p?.testedOut ? 'Tested out through the module challenge' : ''}>{complete ? '✓' : ''}</span>
                                                <span className='lesson-n'>Lesson {j + 1}</span>
                                                <span className='lesson-title'>{l!.title}</span>
                                                <span className='muted'>{l!.minutes} min</span>
                                            </button>
                                        );
                                    }) : <div className='muted pad'>These lessons are being written and checked. They arrive through an update.</div>}
                                </div>
                            )}
                        </div>
                    );
                })}
            </div>
            {c.capstone && <section><h2>Graduation project</h2><div className='card'>{c.capstone}</div></section>}
        </div>
    );
}
