import { useState } from 'react';
import type { Ctx } from '../App';
import { isComplete } from '../api';
import type { Competency } from '../types';
import { Pill } from '../components/ui';

const SUBJECTS = ['math', 'programming', 'cs', 'physics', 'engineering', 'reasoning'];
const LABEL: Record<string, string> = { math: 'Mathematics', programming: 'Programming', cs: 'Computer science', physics: 'Physics', engineering: 'Engineering', reasoning: 'Applied reasoning' };

type Status = 'demonstrated' | 'partial' | 'none' | 'unavailable';

/** A competency is demonstrated when every concept it maps to is taught by a lesson you completed or tested out of. */
export function competencyStatus(ctx: Ctx, c: Competency) {
    const sources: { concept: string; lessons: { id: string; title: string; done: boolean }[] }[] = c.concepts.map(k => ({
        concept: k,
        lessons: ctx.cat.lessons.filter(l => l.teaches.includes(k)).map(l => ({ id: l.id, title: l.title, done: isComplete(l.steps, ctx.prog[l.id]) })),
    }));
    const covered = sources.filter(s => s.lessons.some(l => l.done)).length;
    const status: Status = !c.concepts.length || sources.every(s => !s.lessons.length) ? 'unavailable'
        : covered === sources.length ? 'demonstrated' : covered ? 'partial' : 'none';
    return { status, covered, sources };
}

export function Knowledge({ ctx }: { ctx: Ctx }) {
    const comps = ctx.cat.competencies;
    const [sel, setSel] = useState<string>();
    const by = new Map(comps.map(c => [c.id, c]));
    const conceptName = (k: string) => Object.values(ctx.cat.concepts).find(m => m[k])?.[k] ?? k;
    const current = sel ? by.get(sel) : undefined;

    return (
        <div className='knowledge'>
            <div className='eyebrow'>Knowledge map</div>
            <h1>Universal competencies</h1>
            <p className='lead'>Ideas that many courses share. Each one is demonstrated by specific lessons; click a competency to see exactly which lessons count and what it builds on. Nothing here is estimated: a status comes only from lessons you finished or tested out of.</p>
            <div className='knowledge-grid'>
                <div>
                    {SUBJECTS.filter(s => comps.some(c => c.subject === s)).map(s => (
                        <section key={s}>
                            <h2>{LABEL[s]}</h2>
                            <div className='list'>
                                {comps.filter(c => c.subject === s).map(c => {
                                    const st = competencyStatus(ctx, c);
                                    return (
                                        <button key={c.id} className={`row ${sel === c.id ? 'sel' : ''}`} onClick={() => setSel(c.id)}>
                                            <span className='row-name'>{c.name}</span>
                                            <span className='muted small clamp'>{c.supports.slice(0, 4).join(' · ')}</span>
                                            {st.status === 'demonstrated' && <Pill kind='ok'>Demonstrated</Pill>}
                                            {st.status === 'partial' && <Pill kind='accent'>{st.covered} of {st.sources.length}</Pill>}
                                            {st.status === 'none' && <Pill>Not yet</Pill>}
                                            {st.status === 'unavailable' && <Pill>Lessons coming</Pill>}
                                        </button>
                                    );
                                })}
                            </div>
                        </section>
                    ))}
                </div>
                {current && (() => {
                    const st = competencyStatus(ctx, current);
                    const dependents = comps.filter(c => c.requires.includes(current.id));
                    return (
                        <aside className='card knowledge-detail'>
                            <h2>{current.name}</h2>
                            {current.supports.length > 0 && <p className='muted'>Supports: {current.supports.join(', ')}.</p>}
                            {current.requires.length > 0 && <><div className='eyebrow'>Builds on</div>
                                <ul>{current.requires.map(r => <li key={r}><button className='link' onClick={() => setSel(r)}>{by.get(r)?.name ?? r}</button></li>)}</ul></>}
                            {dependents.length > 0 && <><div className='eyebrow'>Needed for</div>
                                <ul>{dependents.map(d => <li key={d.id}><button className='link' onClick={() => setSel(d.id)}>{d.name}</button></li>)}</ul></>}
                            <div className='eyebrow'>Evidence</div>
                            {st.sources.map(s => (
                                <div key={s.concept} className='evidence'>
                                    <b>{conceptName(s.concept)}</b>
                                    {s.lessons.length ? <ul>{s.lessons.map(l => (
                                        <li key={l.id}><button className='link' onClick={() => ctx.go({ to: 'lesson', id: l.id })}>{l.done ? '✓ ' : ''}{l.title}</button></li>
                                    ))}</ul> : <div className='muted small'>No lesson teaches this yet.</div>}
                                </div>
                            ))}
                        </aside>
                    );
                })()}
            </div>
        </div>
    );
}
