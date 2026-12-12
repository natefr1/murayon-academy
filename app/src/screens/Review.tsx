import { useEffect, useRef, useState } from 'react';
import type { Ctx } from '../App';
import { api } from '../api';
import type { ReviewItem, ReviewSummary } from '../types';
import { Md } from '../components/ui';
import { close, parseNum } from '../steps/Drill';

const GRADES = [['Again', 0], ['Hard', 1], ['Good', 2], ['Easy', 3]] as const;

/**
 * Spaced retrieval practice over every finished lesson: recall cards and no-calculator problems,
 * interleaved across courses. Intervals grow when you remember and reset when you don't.
 */
export function Review({ ctx }: { ctx: Ctx }) {
    const [sum, setSum] = useState<ReviewSummary>();
    const [i, setI] = useState(0);
    const [shown, setShown] = useState(false);
    const [val, setVal] = useState('');
    const [res, setRes] = useState<boolean>();
    const [count, setCount] = useState(0);
    const input = useRef<HTMLInputElement>(null);
    const load = () => api.review(30).then(s => { setSum(s); setI(0); setShown(false); setVal(''); setRes(undefined); });
    useEffect(() => { load(); }, []);
    useEffect(() => { input.current?.focus(); }, [i]);
    if (!sum) { return <div className='muted'>Loading review…</div>; }

    const pct = (a: number, b: number) => (b ? `${Math.round((a * 100) / b)}% (${a}/${b})` : '—');
    const name = (c: string) => ctx.cat.courses.find(x => x.id === c)?.short ?? c;
    const stats = (
        <div className='review-stats'>
            <div><div className='eyebrow'>Due now</div><div className='big-num'>{sum.dueCount}</div></div>
            <div><div className='eyebrow'>Due tomorrow</div><div className='big-num'>{sum.dueTomorrow}</div></div>
            <div title='Your last 30 reviews: anything but "Again" counts as remembered'><div className='eyebrow'>Current recall</div><div className='big-num small'>{pct(sum.recentOk, sum.recentTotal)}</div></div>
            <div title='Reviews where the previous gap was 7 days or more'><div className='eyebrow'>Long-term retention</div><div className='big-num small'>{pct(sum.retentionOk, sum.retentionTotal)}</div></div>
            <div><div className='eyebrow'>Items tracked</div><div className='big-num small'>{sum.total}</div></div>
        </div>
    );

    const it: ReviewItem | undefined = sum.due[i];
    const lang = ctx.cat.courses.find(c => c.id === it?.course)?.lang ?? 'python';
    if (!it) {
        return (
            <div className='review'>
                <div className='eyebrow'>Spaced review</div>
                <h1>{count ? `Done: ${count} reviewed` : sum.total ? 'Nothing due' : 'Nothing to review yet'}</h1>
                <p className='lead'>{sum.total
                    ? 'Items come back just before you are likely to forget them. Short daily reviews keep earlier material, especially foundational maths, from fading.'
                    : 'When you finish a lesson, its recall cards and practice problems join your review queue, starting the next day.'}</p>
                {stats}
                {count > 0 && sum.dueCount > 0 && <button className='btn primary' onClick={() => { setCount(0); load(); }}>Continue with the next {Math.min(30, sum.dueCount)}</button>}
                {sum.overdueLessons.length > 0 && <div className='note warn'>{sum.overdueLessons.length} lesson{sum.overdueLessons.length > 1 ? 's have' : ' has'} items overdue by more than 3 days. Their modules show "Retention review required" until you catch up.</div>}
            </div>
        );
    }

    const grade = async (g: number) => {
        await api.reviewGrade(it.item, g);
        setCount(count + 1);
        if (i + 1 >= sum.due.length) { await ctx.refresh(); await load(); return; }
        setI(i + 1); setShown(false); setVal(''); setRes(undefined);
    };
    const checkDrill = () => {
        if (it.kind !== 'drill') { return; }
        const x = parseNum(val);
        if (x === undefined) { return; }
        setRes(close(x, it.answer, it.tol));
    };

    return (
        <div className='review'>
            <div className='session-head'>
                <span className='eyebrow'>{name(it.course)} · {it.lessonTitle}</span>
                <span className='num'>{i + 1} / {sum.due.length}{sum.dueCount > sum.due.length ? ` (of ${sum.dueCount} due)` : ''}</span>
            </div>
            {it.kind === 'card' ? (
                <div className='review-card'>
                    <div className='drill-q'><Md src={it.front} lang={lang} /></div>
                    {!shown
                        ? <button className='btn primary' onClick={() => setShown(true)}>Show answer</button>
                        : <>
                            <div className='review-back'><Md src={it.back} lang={lang} /></div>
                            <div className='grade-row'>
                                <span className='muted small'>How well did you recall it?</span>
                                {GRADES.map(([label, g]) => <button key={label} className={`btn ${g === 2 ? 'primary' : 'ghost'}`} onClick={() => grade(g)}>{label}</button>)}
                            </div>
                        </>}
                </div>
            ) : (
                <div className='review-card'>
                    <div className='eyebrow'>No calculator</div>
                    <div className='drill-q'><Md src={it.q} lang='python' /></div>
                    <div className='drill-row'>
                        <input ref={input} className='drill-input' value={val} inputMode='decimal' disabled={res !== undefined} placeholder='Answer'
                            onChange={e => setVal(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') { res === undefined ? checkDrill() : grade(res ? 2 : 0); } }} />
                        {it.unit && <span className='muted'>{it.unit}</span>}
                        {res === undefined
                            ? <button className='btn primary' disabled={parseNum(val) === undefined} onClick={checkDrill}>Check</button>
                            : <button className='btn primary' onClick={() => grade(res ? 2 : 0)}>Next</button>}
                    </div>
                    {res !== undefined && (
                        <div className={`why ${res ? 'right' : 'wrong'}`}>
                            <b>{res ? 'Correct.' : `Answer: ${Number(it.answer.toPrecision(10))}${it.unit ? ' ' + it.unit : ''}.`}</b>
                            <Md src={it.method} lang='python' />
                        </div>
                    )}
                </div>
            )}
            {stats}
        </div>
    );
}
