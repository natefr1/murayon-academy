import type { Ctx } from '../App';
import { isComplete } from '../api';
import type { Course, LessonMeta } from '../types';
import { Bar } from '../components/ui';

/** Lessons of a course in syllabus order (authored only). */
export function ordered(ctx: Ctx, c: Course): LessonMeta[] {
    const byId = new Map(ctx.cat.lessons.map(l => [l.id, l]));
    return c.modules.flatMap(m => m.lessons).map(id => byId.get(id)).filter((l): l is LessonMeta => !!l);
}

export function courseStats(ctx: Ctx, c: Course) {
    const ls = ordered(ctx, c);
    const done = ls.filter(l => isComplete(l.steps, ctx.prog[l.id])).length;
    const next = ls.find(l => !isComplete(l.steps, ctx.prog[l.id]));
    return { ls, done, next, pct: ls.length ? Math.round((done * 100) / ls.length) : 0 };
}

export function Home({ ctx }: { ctx: Ctx }) {
    const { cat, prog, go } = ctx;
    // The course you were last in, otherwise the first course with lessons.
    const lastLesson = Object.values(prog).sort((a, b) => b.seen - a.seen)[0];
    const lastCourse = cat.courses.find(c => c.id === cat.lessons.find(l => l.id === lastLesson?.lesson)?.course)
        ?? cat.courses.find(c => ordered(ctx, c).length > 0);
    const started = cat.courses.filter(c => c.id !== lastCourse?.id && courseStats(ctx, c).done > 0);

    return (
        <div className='home'>
            <div className='home-strip'>
                <button className='chip' onClick={() => go({ to: 'plan' })}>Today's plan →</button>
                <button className='chip' onClick={() => go({ to: 'review' })}>{ctx.review.dueCount ? `${ctx.review.dueCount} review items due` : 'Review: nothing due'}</button>
                <button className='chip' onClick={() => go({ to: 'reasoning' })}>Reasoning session</button>
            </div>
            {lastCourse && <Continue ctx={ctx} c={lastCourse} />}
            {started.length > 0 && (
                <section>
                    <h2>Also in progress</h2>
                    <div className='list'>
                        {started.map(c => {
                            const s = courseStats(ctx, c);
                            return <button key={c.id} className='row' onClick={() => go({ to: 'course', id: c.id })}><span className='row-name'>{c.short}</span><Bar pct={s.pct} /><span className='num'>{s.pct}%</span></button>;
                        })}
                    </div>
                </section>
            )}
            <section>
                <h2>Explore</h2>
                <p className='muted'>{cat.courses.length} courses. Each lesson teaches one small idea, walks through it with you, then asks you to use exactly that.</p>
                <button className='btn secondary' onClick={() => go({ to: 'courses' })}>Browse all courses</button>
            </section>
        </div>
    );
}

function Continue({ ctx, c }: { ctx: Ctx; c: Course }) {
    const s = courseStats(ctx, c);
    const mod = c.modules.find(m => m.lessons.includes(s.next?.id ?? ''));
    return (
        <section className='continue'>
            <div className='eyebrow'>Continue learning</div>
            <h1>{c.title}</h1>
            <div className='continue-progress'><Bar pct={s.pct} /><span className='num'>{s.done} of {s.ls.length} lessons</span></div>
            {s.next ? (
                <div className='continue-next'>
                    <div>
                        <div className='muted'>{mod?.title}</div>
                        <div className='next-title'>{s.next.title}</div>
                        <div className='muted'>{s.next.minutes} min · {s.next.steps} steps</div>
                    </div>
                    <button className='btn primary big' onClick={() => ctx.go({ to: 'lesson', id: s.next!.id })}>
                        {ctx.prog[s.next.id] ? 'Resume lesson' : 'Start lesson'}
                    </button>
                </div>
            ) : <div className='muted'>You've finished every lesson available in this course. New lessons arrive in updates.</div>}
            <button className='btn ghost' onClick={() => ctx.go({ to: 'course', id: c.id })}>View syllabus</button>
        </section>
    );
}
