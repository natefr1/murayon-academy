import { useEffect, useState } from 'react';
import type { Ctx } from '../App';
import { api } from '../api';
import type { ExamItem, ExamResult, RunRes } from '../types';
import { Code, Md, Mark } from '../components/ui';
import { Editor } from '../components/Editor';
import { parseNum } from '../steps/Drill';

/** A certification exam: no hints, no solutions, no calculator for calculation sections. */
export function Exam({ ctx, certId }: { ctx: Ctx; certId: string }) {
    const c = ctx.cat.certifications.find(x => x.id === certId)!;
    const [items, setItems] = useState<ExamItem[]>();
    const [answers, setAnswers] = useState<Record<string, string>>({});
    const [at, setAt] = useState(0);
    const [started, setStarted] = useState<number>();
    const [now, setNow] = useState(Date.now());
    const [busy, setBusy] = useState(false);
    const [result, setResult] = useState<ExamResult>();
    const [err, setErr] = useState<string>();
    const [run, setRun] = useState<RunRes>();

    useEffect(() => { const t = setInterval(() => setNow(Date.now()), 1000); return () => clearInterval(t); }, []);
    const left = started ? c.minutes * 60 - Math.floor((now - started) / 1000) : c.minutes * 60;
    useEffect(() => { if (started && left <= 0 && !result && !busy) { submit(); } }, [left]); // eslint-disable-line react-hooks/exhaustive-deps

    const start = async () => {
        try {
            const its = await api.examStart(c.id);
            setItems(its);
            setAnswers(Object.fromEntries(its.filter(i => i.kind === 'assignment').map(i => [i.id, (i as Extract<ExamItem, { kind: 'assignment' }>).start])));
            setStarted(Date.now());
        } catch (e) { setErr(String(e)); }
    };
    async function submit() {
        if (!items) { return; }
        setBusy(true);
        try { setResult(await api.examSubmit(c.id, answers)); await ctx.refresh(); } catch (e) { setErr(String(e)); } finally { setBusy(false); }
    }
    const exit = () => ctx.go({ to: 'certs' });
    const fmt = (s: number) => `${Math.floor(Math.max(0, s) / 60)}:${String(Math.max(0, s) % 60).padStart(2, '0')}`;

    if (err) { return <div className='exam'><div className='note warn'>{err}</div><button className='btn ghost' onClick={exit}>Back</button></div>; }

    if (result) {
        return (
            <div className='exam'>
                <div className='exam-result'>
                    <div className={`finish-badge ${result.passed ? '' : 'fail'}`}>{result.passed ? '✓' : '✗'}</div>
                    <h1>{result.passed ? 'Passed' : 'Not passed'}</h1>
                    <p className='lead'>{c.title} · {result.score.toFixed(1)}%</p>
                    <div className='list'>
                        {result.sections.map(s => (
                            <div key={s.name} className='row'>
                                <span className='row-name'>{s.name}{s.critical ? ' (critical)' : ''}</span>
                                <span className='num'>{s.correct}/{s.total} · {s.total ? Math.round((s.correct * 100) / s.total) : 0}%</span>
                            </div>
                        ))}
                    </div>
                    {result.reasons.map(r => <div key={r} className='note warn'>{r}</div>)}
                    {result.passed && c.retentionDays > 0 && <div className='note'>This is provisional: pass again at least {c.retentionDays} days from now to confirm retention.</div>}
                    {result.passed && c.requiresDefense && <div className='note'>The capstone defense part of mastery can't be assessed in the app yet, so this stays provisional.</div>}
                    <button className='btn primary' onClick={exit}>Back to certifications</button>
                </div>
            </div>
        );
    }

    if (!items) {
        return (
            <div className='exam'>
                <div className='exam-intro'>
                    <Mark size={40} />
                    <div className='eyebrow'>Certification exam · {c.tier}</div>
                    <h1>{c.title}</h1>
                    <p className='lead'>{c.description}</p>
                    <ul>
                        {c.sections.map(s => <li key={s.name}><b>{s.name}</b>: {s.count} {s.kind === 'drill' ? 'calculations, no calculator' : s.kind === 'quiz' ? 'concept questions' : 'programs graded by the checker'}{s.critical ? ` (critical: at least ${c.criticalMin}%)` : ''}</li>)}
                    </ul>
                    <p>Pass mark {c.pass}% overall. Time: {c.minutes} minutes; the exam submits itself when time runs out. No hints, walkthroughs or solutions. You may run your programs, but not see the checks.</p>
                    <p className='muted small'>Do it honestly and alone: the result is only worth what it measures.</p>
                    <div className='walk-actions'>
                        <button className='btn ghost' onClick={exit}>Not now</button>
                        <button className='btn primary big' onClick={start}>Start the exam</button>
                    </div>
                </div>
            </div>
        );
    }

    const it = items[at];
    const set = (v: string) => setAnswers(prev => ({ ...prev, [it.id]: v }));
    const answered = (x: ExamItem) => (answers[x.id] ?? '').trim() !== '' && (x.kind !== 'assignment' || answers[x.id] !== x.start);
    const runCode = async () => {
        if (it.kind !== 'assignment') { return; }
        const step = Number(it.id.split('#')[1]);
        setRun(await api.run(it.lesson, step, answers[it.id] ?? ''));
    };

    return (
        <div className='exam'>
            <header className='exam-bar'>
                <span className='eyebrow'>{c.title}</span>
                <span className={`num ${left < 300 ? 'warn-text' : ''}`}>{fmt(left)}</span>
                <span className='muted small'>{items.filter(answered).length} of {items.length} answered</span>
                <button className='btn primary small' disabled={busy} onClick={() => { if (confirm('Submit the exam now? Unanswered items count as wrong.')) { submit(); } }}>{busy ? 'Grading…' : 'Submit'}</button>
            </header>
            <div className='exam-body'>
                <nav className='exam-nav'>
                    {items.map((x, k) => (
                        <button key={x.id} className={`chip ${k === at ? 'on' : ''} ${answered(x) ? 'ok' : ''}`} onClick={() => { setAt(k); setRun(undefined); }}>{k + 1}</button>
                    ))}
                </nav>
                <div className='exam-item'>
                    <div className='eyebrow'>{it.section} · {at + 1} of {items.length}</div>
                    {it.kind === 'drill' && (
                        <>
                            <div className='drill-q'><Md src={it.q} lang='python' /></div>
                            <div className='drill-row'>
                                <input className='drill-input' value={answers[it.id] ?? ''} inputMode='decimal' placeholder='Answer' onChange={e => set(e.target.value)} />
                                {it.unit && <span className='muted'>{it.unit}</span>}
                            </div>
                            {answers[it.id] && parseNum(answers[it.id]) === undefined && <div className='muted small'>Not a number yet.</div>}
                            {it.tol > 0 && <div className='muted small'>Within ±{Number(it.tol.toPrecision(4))} counts.</div>}
                        </>
                    )}
                    {it.kind === 'quiz' && (
                        <>
                            <div className='drill-q'><Md src={it.q} lang='python' /></div>
                            {it.code && <Code code={it.code} lang='python' />}
                            <div className='options'>
                                {it.options.map((o, k) => (
                                    <button key={k} className={`option ${answers[it.id] === String(k) ? 'picked' : ''}`} onClick={() => set(String(k))}><Md src={o} lang='python' /></button>
                                ))}
                            </div>
                        </>
                    )}
                    {it.kind === 'assignment' && (
                        <>
                            <h2>{it.title}</h2>
                            <Md src={it.prompt} lang={it.lang} />
                            <div className='reqs'><div className='eyebrow'>Your program must</div><ul>{it.requirements.map(r => <li key={r}><Md src={r} lang={it.lang} /></li>)}</ul></div>
                            <div className='challenge-editor'><Editor key={it.id} value={answers[it.id] ?? ''} lang={it.lang} onChange={set} /></div>
                            <button className='btn secondary small' onClick={runCode}>Run</button>
                            {run && <pre className='run-out'>{[run.stdout, run.stderr].filter(Boolean).join('\n') || '(no output)'}</pre>}
                        </>
                    )}
                    <div className='walk-actions'>
                        <button className='btn ghost' disabled={at === 0} onClick={() => { setAt(at - 1); setRun(undefined); }}>← Previous</button>
                        <button className='btn ghost' disabled={at === items.length - 1} onClick={() => { setAt(at + 1); setRun(undefined); }}>Next →</button>
                    </div>
                </div>
            </div>
        </div>
    );
}
