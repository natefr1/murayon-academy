import { useEffect, useState } from 'react';
import type { StepProps } from '../screens/Lesson';
import { Code, Md } from '../components/ui';

type S = Extract<import('../types').Step, { type: 'read' }>;

/**
 * Read-along: the program appears one line at a time. Each line is explained (what and
 * why). Some lines first ask you to predict what happens.
 */
export function ReadStep({ lesson, step, done, onDone }: StepProps<S>) {
    const n = step.lines.length;
    const [cur, setCur] = useState(done ? n - 1 : 0);
    const [picked, setPicked] = useState<Record<number, number>>({});
    const line = step.lines[cur];
    const needsPick = !!line.predict && picked[cur] === undefined && !done;
    const atEnd = cur === n - 1 && !needsPick;

    useEffect(() => { if (atEnd && !done) { onDone(); } }, [atEnd]); // eslint-disable-line react-hooks/exhaustive-deps

    const code = step.lines.slice(0, cur + 1).map(l => l.code).join('\n');
    return (
        <div className='read'>
            <div className='read-code'>
                <div className='eyebrow'>Read-along · line {cur + 1} of {n}</div>
                <h1>{step.title}</h1>
                {step.intro && <Md src={step.intro} lang={lesson.lang} />}
                <Code code={code} lang={lesson.lang} numbers focus={cur} />
                {atEnd && step.output !== undefined && (
                    <div className='run-result'>
                        {step.stdin && <><div className='eyebrow'>If you type</div><pre>{step.stdin.trimEnd()}</pre></>}
                        <div className='eyebrow'>When you run it, it prints</div>
                        <pre>{step.output || '(nothing)'}</pre>
                    </div>
                )}
            </div>
            <aside className='read-explain'>
                <div className='eyebrow'>Line {cur + 1}</div>
                <Code code={line.code} lang={lesson.lang} />
                {line.predict && (
                    <div className='predict'>
                        <div className='predict-q'><Md src={line.predict.question} lang={lesson.lang} /></div>
                        <div className='options'>
                            {line.predict.options.map((o, i) => {
                                const p = picked[cur];
                                const state = p === undefined ? '' : i === line.predict!.answer ? 'right' : i === p ? 'wrong' : 'dim';
                                return <button key={i} className={`option ${state}`} disabled={p !== undefined} onClick={() => setPicked({ ...picked, [cur]: i })}><Md src={o} lang={lesson.lang} /></button>;
                            })}
                        </div>
                        {picked[cur] !== undefined && (
                            <div className={`why ${picked[cur] === line.predict.answer ? 'right' : 'wrong'}`}>
                                <b>{picked[cur] === line.predict.answer ? 'Yes.' : 'Not quite.'}</b> <Md src={line.predict.why} lang={lesson.lang} />
                            </div>
                        )}
                    </div>
                )}
                {!needsPick && <div className='explain'><Md src={line.explain} lang={lesson.lang} /></div>}
                <div className='read-nav'>
                    <button className='btn ghost' disabled={cur === 0} onClick={() => setCur(cur - 1)}>Previous line</button>
                    {cur < n - 1 && <button className='btn primary' disabled={needsPick} onClick={() => setCur(cur + 1)}>Next line</button>}
                </div>
            </aside>
        </div>
    );
}
