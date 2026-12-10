import { useEffect, useState } from 'react';
import type { StepProps } from '../screens/Lesson';
import { Code, Md } from '../components/ui';

type S = Extract<import('../types').Step, { type: 'quiz' }>;

/** Questions on exactly this lesson's ideas. A wrong answer explains why; you try again. */
export function QuizStep({ lesson, step, done, onDone }: StepProps<S>) {
    const n = step.questions.length;
    const [qi, setQi] = useState(done ? n - 1 : 0);
    const [pick, setPick] = useState<number>();
    const [misses, setMisses] = useState(0);
    const q = step.questions[qi];
    const right = pick === q.answer;
    const allDone = qi === n - 1 && right;

    useEffect(() => { if (allDone && !done) { onDone(misses + 1, false); } }, [allDone]); // eslint-disable-line react-hooks/exhaustive-deps

    return (
        <article className='reading-col'>
            <div className='eyebrow'>Quiz · question {qi + 1} of {n}</div>
            <div className='quiz-q'><Md src={q.q} lang={lesson.lang} /></div>
            {q.code && <Code code={q.code} lang={lesson.lang} />}
            <div className='options'>
                {q.options.map((o, i) => {
                    const state = pick === undefined ? '' : i === pick ? (right ? 'right' : 'wrong') : right && i === q.answer ? 'right' : 'dim';
                    return <button key={i} className={`option ${state}`} disabled={pick !== undefined} onClick={() => { setPick(i); if (i !== q.answer) { setMisses(misses + 1); } }}><Md src={o} lang={lesson.lang} /></button>;
                })}
            </div>
            {pick !== undefined && (
                <div className={`why ${right ? 'right' : 'wrong'}`}>
                    <b>{right ? 'Correct.' : 'Not quite.'}</b> <Md src={q.why} lang={lesson.lang} />
                    {!right && <button className='btn secondary' onClick={() => setPick(undefined)}>Try again</button>}
                    {right && qi < n - 1 && <button className='btn primary' onClick={() => { setQi(qi + 1); setPick(undefined); }}>Next question</button>}
                </div>
            )}
            {allDone && <div className='note ok'>Quiz done. Next you'll build a program together, step by step.</div>}
        </article>
    );
}
