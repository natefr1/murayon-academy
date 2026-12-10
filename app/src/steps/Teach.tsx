import { useEffect } from 'react';
import type { StepProps } from '../screens/Lesson';
import { Code, Md } from '../components/ui';

type S = Extract<import('../types').Step, { type: 'teach' }>;

/** One small idea. Reading it is the whole step. */
export function TeachStep({ lesson, step, done, onDone }: StepProps<S>) {
    useEffect(() => { if (!done) { onDone(); } }, []); // eslint-disable-line react-hooks/exhaustive-deps
    return (
        <article className='reading-col'>
            <div className='eyebrow'>Learn</div>
            <h1>{step.title}</h1>
            <Md src={step.body} lang={lesson.lang} className='teach-body' />
            {step.code && <Code code={step.code} lang={lesson.lang} />}
        </article>
    );
}
