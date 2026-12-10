import { useEffect, useState } from 'react';
import type { StepProps } from '../screens/Lesson';
import { api } from '../api';
import type { CheckRes } from '../types';
import { Md } from '../components/ui';
import { CodingLayout, useCode } from './Coding';

type S = Extract<import('../types').Step, { type: 'assignment' }>;

/** Same shape as the walkthrough; every requirement is listed and only those are checked. */
export function Assignment({ lesson, index, step, done, onDone }: StepProps<S>) {
    const [code, setCode] = useCode(lesson, index, step.start);
    const [res, setRes] = useState<CheckRes>();
    const [checking, setChecking] = useState(false);
    const [hints, setHints] = useState(0);
    const [tries, setTries] = useState(0);
    const [ok, setOk] = useState(done);

    useEffect(() => { setOk(done); }, [done]);

    const check = async () => {
        if (code === undefined) { return; }
        setChecking(true);
        try {
            await api.saveCode(lesson.id, index, code);
            const r = await api.check(lesson.id, index, null, code);
            setRes(r);
            setTries(tries + 1);
            if (r.ok) { setOk(true); onDone(tries + 1, hints > 0); }
        } catch (e) { setRes({ ok: false, rows: [], say: String(e), output: '', error: '', missing: [] }); }
        finally { setChecking(false); }
    };
    const status = (req: string) => res?.rows.find(r => r.name === req);

    return (
        <CodingLayout lesson={lesson} index={index} code={code} setCode={setCode}>
            <div className='eyebrow'>Assignment</div>
            <h2 className='coding-title'>{step.title}</h2>
            <Md src={step.prompt} lang={lesson.lang} className='coding-goal' />
            <div className='reqs'>
                <div className='eyebrow'>Your program must</div>
                <ul>
                    {step.requirements.map(r => {
                        const s = status(r);
                        return <li key={r} className={s ? (s.ok ? 'req-ok' : 'req-bad') : ''}><span className='req-mark'>{s ? (s.ok ? '✓' : '✗') : '•'}</span><Md src={r} lang={lesson.lang} /></li>;
                    })}
                </ul>
                <div className='muted small'>Nothing else is checked. Everything here was in this lesson.</div>
            </div>
            {res && !res.ok && <div className='feedback bad'><Md src={res.say ?? 'Not quite yet.'} lang={lesson.lang} /></div>}
            {step.hints.slice(0, hints).map((h, i) => <div key={i} className='walk-hint'><span className='eyebrow'>Hint {i + 1}</span><Md src={h} lang={lesson.lang} /></div>)}
            {ok ? <div className='feedback good'><b>✓ Assignment complete.</b> Every requirement passed. Click Finish lesson below.</div> : (
                <div className='walk-actions'>
                    <button className='btn primary' onClick={check} disabled={checking || code === undefined}>{checking ? 'Checking…' : 'Check my program'}</button>
                    {hints < step.hints.length && tries > 0 && <button className='btn ghost' onClick={() => setHints(hints + 1)}>Hint</button>}
                </div>
            )}
        </CodingLayout>
    );
}
