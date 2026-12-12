import { useEffect, useMemo, useState } from 'react';
import type { Ctx } from '../App';
import { api, isComplete } from '../api';
import type { Lesson, Step } from '../types';
import { Mark } from '../components/ui';
import { TeachStep } from '../steps/Teach';
import { ReadStep } from '../steps/Read';
import { QuizStep } from '../steps/Quiz';
import { DrillStep } from '../steps/Drill';
import { TypeAlong } from '../steps/TypeAlong';
import { Assignment } from '../steps/Assignment';
import { ordered } from './Home';
import { moduleStatus } from '../mastery';

export const KIND_LABEL: Record<Step['type'], string> = {
    teach: 'Learn', read: 'Read-along', drill: 'Practice', quiz: 'Quiz', type: 'Walkthrough', assignment: 'Assignment'
};

export interface StepProps<S extends Step = Step> {
    lesson: Lesson;
    index: number;
    step: S;
    done: boolean;
    subsDone: number[];
    onDone: (tries?: number, assisted?: boolean) => void;
    onSub: (sub: number, tries: number, assisted: boolean) => void;
}

export function LessonPlayer({ ctx, id }: { ctx: Ctx; id: string }) {
    const [lesson, setLesson] = useState<Lesson>();
    const [err, setErr] = useState<string>();
    const [at, setAt] = useState(0);
    const [finished, setFinished] = useState(false);
    const p = ctx.prog[id];
    const done = useMemo(() => new Set(p?.done ?? []), [p]);

    useEffect(() => {
        api.lesson(id).then(l => {
            setLesson(l);
            // Resume where you were, or at the first unfinished step.
            const firstOpen = l.steps.findIndex((_, i) => !(p?.done ?? []).includes(i));
            setAt(Math.min(p?.pos ?? 0, firstOpen < 0 ? l.steps.length - 1 : firstOpen));
        }, e => setErr(String(e)));
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [id]);

    useEffect(() => { if (lesson) { api.setPos(id, at).then(ctx.refresh); } }, [at, lesson, id]); // eslint-disable-line react-hooks/exhaustive-deps

    const course = ctx.cat.courses.find(c => c.id === lesson?.course);
    if (err) { return <div className='fatal'>{err}</div>; }
    if (!lesson || !course) { return <div className='splash'><Mark size={48} /></div>; }

    const step = lesson.steps[at];
    const subsDone = (p?.subs ?? []).filter(s => s.startsWith(`${at}.`)).map(s => Number(s.split('.')[1]));
    const markDone = async (i: number, tries = 1, assisted = false) => {
        if (!done.has(i)) { await api.complete(id, i, null, tries, assisted); await ctx.refresh(); }
    };
    const onSub = async (sub: number, tries: number, assisted: boolean) => { await api.complete(id, at, sub, tries, assisted); await ctx.refresh(); };
    const last = at === lesson.steps.length - 1;
    const canNext = done.has(at);
    const coding = step.type === 'type' || step.type === 'assignment';
    // Condensed instruction: if the diagnostic showed this module is understood, explanations can be skipped.
    const condensed = moduleStatus(ctx, course, lesson.module).instruction === 'condensed';
    const explainSteps = lesson.steps.map((s, i) => ({ s, i })).filter(x => x.s.type === 'teach' || x.s.type === 'read');
    const firstPractice = lesson.steps.findIndex(s => s.type !== 'teach' && s.type !== 'read');
    const skipExplanations = async () => {
        for (const x of explainSteps) { if (!done.has(x.i)) { await api.complete(id, x.i, null, 1, false); } }
        await ctx.refresh();
        setAt(firstPractice);
    };
    const props: StepProps = { lesson, index: at, step, done: done.has(at), subsDone, onDone: (t, a) => markDone(at, t, a), onSub };

    if (finished) {
        const ls = ordered(ctx, course);
        const next = ls[ls.findIndex(l => l.id === id) + 1];
        const names = ctx.cat.concepts[lesson.course] ?? {};
        return (
            <div className='lesson-shell'>
                <LessonBar ctx={ctx} lesson={lesson} courseName={course.short} at={at} done={done} setAt={setAt} />
                <div className='finish'>
                    <div className='finish-badge'>✓</div>
                    <h1>Lesson complete</h1>
                    <p className='lead'>{lesson.title}</p>
                    <div className='finish-learned'>
                        <div className='eyebrow'>You can now use</div>
                        <ul>{lesson.teaches.map(t => <li key={t}>{names[t] ?? t}</li>)}</ul>
                    </div>
                    <div className='finish-actions'>
                        <button className='btn ghost' onClick={() => ctx.go({ to: 'course', id: course.id })}>Back to syllabus</button>
                        {next && <button className='btn primary big' onClick={() => ctx.go({ to: 'lesson', id: next.id })}>Next lesson: {next.title}</button>}
                    </div>
                </div>
            </div>
        );
    }

    return (
        <div className='lesson-shell'>
            <LessonBar ctx={ctx} lesson={lesson} courseName={course.short} at={at} done={done} setAt={setAt} />
            {coding && !!lesson.packages?.length && <PackagesNote packages={lesson.packages} lang={lesson.lang} />}
            {condensed && (step.type === 'teach' || step.type === 'read') && explainSteps.some(x => !done.has(x.i)) && (
                <div className='condensed-note'>
                    <span>Condensed instruction: your diagnostic showed you understand this module. Skim the explanations, or go straight to the practice, quiz, walkthrough and assignment.</span>
                    <button className='btn ghost small' onClick={skipExplanations}>Skip to practice</button>
                </div>
            )}
            <div className={`lesson-body ${coding ? 'coding' : 'reading'}`}>
                {step.type === 'teach' && <TeachStep key={at} {...(props as StepProps<typeof step>)} />}
                {step.type === 'read' && <ReadStep key={at} {...(props as StepProps<typeof step>)} />}
                {step.type === 'drill' && <DrillStep key={at} {...(props as StepProps<typeof step>)} />}
                {step.type === 'quiz' && <QuizStep key={at} {...(props as StepProps<typeof step>)} />}
                {step.type === 'type' && <TypeAlong key={at} {...(props as StepProps<typeof step>)} />}
                {step.type === 'assignment' && <Assignment key={at} {...(props as StepProps<typeof step>)} />}
            </div>
            <footer className='lesson-foot'>
                <button className='btn ghost' disabled={at === 0} onClick={() => setAt(at - 1)}>← Back</button>
                <span className='muted'>Step {at + 1} of {lesson.steps.length} · {KIND_LABEL[step.type]}</span>
                {last
                    ? <button className='btn primary' disabled={!canNext} onClick={() => setFinished(true)}>Finish lesson</button>
                    : <button className='btn primary' disabled={!canNext} title={canNext ? '' : 'Finish this step first'} onClick={() => setAt(at + 1)}>Next →</button>}
            </footer>
        </div>
    );
}

function LessonBar({ ctx, lesson, courseName, at, done, setAt }: { ctx: Ctx; lesson: Lesson; courseName: string; at: number; done: Set<number>; setAt: (n: number) => void }) {
    const complete = isComplete(lesson.steps.length, ctx.prog[lesson.id]);
    return (
        <header className='lesson-bar'>
            <button className='back' onClick={() => ctx.go({ to: 'course', id: lesson.course })}>← {courseName}</button>
            <div className='lesson-bar-title'>{lesson.title}</div>
            <div className='dots'>
                {lesson.steps.map((s, i) => {
                    const reachable = i <= at || done.has(i) || done.has(i - 1) || complete;
                    return (
                        <button key={i} className={`dot ${s.type} ${i === at ? 'here' : ''} ${done.has(i) ? 'done' : ''}`} disabled={!reachable}
                            title={`${i + 1}. ${KIND_LABEL[s.type]}`} onClick={() => setAt(i)} />
                    );
                })}
            </div>
        </header>
    );
}

// Lessons that use third-party libraries say so, with the one command to install them.
function PackagesNote({ packages, lang }: { packages: string[]; lang: string }) {
    const node = lang === 'javascript' || lang === 'typescript';
    const cmd = (node ? 'npm install -g ' : navigator.userAgent.includes('Windows') ? 'py -m pip install ' : 'python3 -m pip install ') + packages.join(' ');
    return (
        <div className='packages-note'>
            <span>This lesson uses <b>{packages.join(', ')}</b>. If a run says <code>No module named ...</code>, install once:</span>
            <code className='packages-cmd'>{cmd}</code>
            <button className='btn ghost small' onClick={() => navigator.clipboard?.writeText(cmd)}>Copy</button>
        </div>
    );
}
