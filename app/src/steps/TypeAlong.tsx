import { useEffect, useState } from 'react';
import type { StepProps } from '../screens/Lesson';
import { api } from '../api';
import type { CheckRes } from '../types';
import { Code, Md } from '../components/ui';
import { CodingLayout, useCode } from './Coding';

type S = Extract<import('../types').Step, { type: 'type' }>;

/**
 * Walkthrough: we build the program together. Each step says what we're doing and why,
 * then you work out and write the line. The app explains what's off; "Show me" only
 * appears after two tries.
 */
export function TypeAlong({ lesson, index, step, done, subsDone, onDone, onSub }: StepProps<S>) {
    const [code, setCode] = useCode(lesson, index, step.start);
    const firstOpen = step.steps.findIndex((_, i) => !subsDone.includes(i));
    const [cur, setCur] = useState(firstOpen < 0 ? step.steps.length : firstOpen);
    const [tries, setTries] = useState(0);
    const [hint, setHint] = useState(false);
    const [shown, setShown] = useState(false);
    const [res, setRes] = useState<CheckRes>();
    const [checking, setChecking] = useState(false);
    const [passed, setPassed] = useState(false);
    const all = cur >= step.steps.length;

    useEffect(() => { if (all && !done) { onDone(1, false); } }, [all]); // eslint-disable-line react-hooks/exhaustive-deps

    const check = async () => {
        if (code === undefined) { return; }
        setChecking(true);
        try {
            await api.saveCode(lesson.id, index, code);
            const r = await api.check(lesson.id, index, cur, code);
            setRes(r);
            if (r.ok) { setPassed(true); onSub(cur, tries + 1, shown); } else { setTries(tries + 1); }
        } catch (e) { setRes({ ok: false, rows: [], say: String(e), output: '', error: '', missing: [] }); }
        finally { setChecking(false); }
    };
    const next = () => { setCur(cur + 1); setTries(0); setHint(false); setShown(false); setRes(undefined); setPassed(false); };
    const ts = step.steps[cur];

    return (
        <CodingLayout lesson={lesson} index={index} code={code} setCode={setCode}>
            <div className='eyebrow'>Walkthrough</div>
            <h2 className='coding-title'>{step.title}</h2>
            <Md src={step.goal} lang={lesson.lang} className='coding-goal' />
            <ol className='walk'>
                {step.steps.map((s, i) => (
                    <li key={i} className={i < cur ? 'walk-done' : i === cur ? 'walk-now' : 'walk-later'}>
                        {i < cur ? <><span className='tick'>✓</span><Md src={s.goal} lang={lesson.lang} /></> : i === cur ? null : <Md src={s.goal} lang={lesson.lang} />}
                    </li>
                ))}
            </ol>
            {all ? (
                <div className='note ok'>That's the whole program, written by you. The assignment next asks for exactly this kind of program.</div>
            ) : (
                <div className='walk-card'>
                    <div className='walk-step'>Step {cur + 1} of {step.steps.length}</div>
                    <div className='walk-goal'><Md src={ts.goal} lang={lesson.lang} /></div>
                    <div className='walk-why'><span className='eyebrow'>Why</span><Md src={ts.why} lang={lesson.lang} /></div>
                    {hint && <div className='walk-hint'><span className='eyebrow'>Think about</span><Md src={ts.hint} lang={lesson.lang} /></div>}
                    {shown && (
                        <div className='walk-show'>
                            <span className='eyebrow'>Here's the line — type it yourself, then check</span>
                            <Code code={ts.line} lang={lesson.lang} />
                            <Md src={ts.explain} lang={lesson.lang} />
                        </div>
                    )}
                    {res && !res.ok && <div className='feedback bad'><Md src={res.say ?? 'Not quite yet.'} lang={lesson.lang} /></div>}
                    {passed ? (
                        <div className='feedback good'>
                            <b>✓ That's it.</b>
                            <Md src={ts.explain} lang={lesson.lang} />
                            <button className='btn primary' onClick={next}>{cur === step.steps.length - 1 ? 'Finish walkthrough' : 'Next step'}</button>
                        </div>
                    ) : (
                        <div className='walk-actions'>
                            <button className='btn primary' onClick={check} disabled={checking || code === undefined}>{checking ? 'Checking…' : 'Check my line'}</button>
                            {!hint && <button className='btn ghost' onClick={() => setHint(true)}>Hint</button>}
                            {tries >= 2 && !shown && <button className='btn ghost' onClick={() => setShown(true)}>Show me</button>}
                        </div>
                    )}
                </div>
            )}
        </CodingLayout>
    );
}
