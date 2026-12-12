import { useEffect, useState } from 'react';
import type { Ctx, Route } from '../App';
import { api, isComplete } from '../api';
import type { Course, LessonMeta } from '../types';
import { Bar, Pill } from '../components/ui';
import { ordered } from './Home';
import { certStatus } from './Certifications';

const DAY = 24 * 3600 * 1000;
const WEEK = 7 * DAY;
// Share of study time spent on new lessons (maths + programming + debugging blocks of the daily template).
const LESSON_SHARE = 170 / 340;
const date = (t: number) => new Date(t).toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' });
const addMonths = (t: number, m: number) => { const d = new Date(t); d.setMonth(d.getMonth() + m); return d.getTime(); };

function remaining(ctx: Ctx, courses: Course[]) {
    const ls = courses.flatMap(c => ordered(ctx, c));
    const open = ls.filter(l => !isComplete(l.steps, ctx.prog[l.id]));
    return { total: ls.length, done: ls.length - open.length, minutes: open.reduce((a, l) => a + l.minutes, 0), totalMinutes: ls.reduce((a, l) => a + l.minutes, 0) };
}

function nextLesson(ctx: Ctx, courses: Course[]): LessonMeta | undefined {
    for (const c of courses) {
        const n = ordered(ctx, c).find(l => !isComplete(l.steps, ctx.prog[l.id]));
        if (n) { return n; }
    }
    return undefined;
}

export function Plan({ ctx }: { ctx: Ctx }) {
    const pw = ctx.cat.pathway;
    const [hours, setHours] = useState<number>(20);
    const [start, setStart] = useState<number>();
    useEffect(() => {
        api.pref('weeklyHours').then(v => { if (v) { setHours(Number(v)); } });
        api.pref('pathwayStart').then(v => { if (v) { setStart(Number(v)); } });
    }, []);
    if (!pw?.phases) { return <div className='muted'>The pathway definition is missing from this content version.</div>; }

    const byId = new Map(ctx.cat.courses.map(c => [c.id, c]));
    const phaseCourses = (ids: string[]) => ids.map(id => byId.get(id)).filter((c): c is Course => !!c);
    const now = Date.now();
    const t0 = start ?? now;
    const lessonHoursPerWeek = hours * LESSON_SHARE;

    // Forecast: phases in order, each finishing when its remaining lesson minutes are done.
    let cursor = now;
    const phases = pw.phases.map(ph => {
        const cs = phaseCourses(ph.courses);
        const r = remaining(ctx, cs);
        const weeks = lessonHoursPerWeek > 0 ? r.minutes / 60 / lessonHoursPerWeek : Infinity;
        cursor += weeks * WEEK;
        const target = addMonths(t0, ph.months[1]);
        return { ph, cs, r, forecast: cursor, target, behind: cursor > target + DAY };
    });
    const current = phases.find(p => p.r.done < p.r.total) ?? phases[phases.length - 1];
    const behindAny = phases.find(p => p.behind && p.r.done < p.r.total);
    const neededHours = (() => {
        if (!behindAny) { return undefined; }
        const upto = phases.slice(0, phases.indexOf(behindAny) + 1).reduce((a, p) => a + p.r.minutes, 0);
        const weeksLeft = (behindAny.target - now) / WEEK;
        return weeksLeft > 0 ? Math.ceil(upto / 60 / LESSON_SHARE / weeksLeft) : undefined;
    })();

    const saveHours = (v: number) => { setHours(v); api.pref('weeklyHours', String(v)); };
    const begin = () => { const t = Date.now(); setStart(t); api.pref('pathwayStart', String(t)); };

    return (
        <div className='plan'>
            <div className='eyebrow'>{pw.title}</div>
            <h1>Your plan</h1>
            <p className='lead'>{pw.note}</p>
            <div className='plan-settings card'>
                <label>Study hours per week
                    <input type='number' min={1} max={60} value={hours} onChange={e => saveHours(Math.max(1, Math.min(60, Number(e.target.value) || 1)))} />
                </label>
                <span className='muted small'>About half goes to new lessons; the rest is reasoning practice, review, projects and assessment.</span>
                {start ? <span className='small'>Started {date(start)}</span> : <button className='btn secondary small' onClick={begin}>Start the twelve months today</button>}
            </div>

            <Today ctx={ctx} hours={hours} focus={current.cs} />

            <h2>Readiness</h2>
            <Readiness ctx={ctx} />

            <h2>Phases</h2>
            {behindAny && (
                <div className='note warn'>
                    At {hours} h/week, phase {behindAny.ph.id} finishes after its target. {neededHours ? `About ${neededHours} h/week would meet it.` : 'Its target date has passed.'} The plan keeps the order of prerequisites; exam standards do not change to fit a schedule.
                </div>
            )}
            <div className='phases'>
                {phases.map(({ ph, cs, r, forecast, target, behind }) => (
                    <div key={ph.id} className={`card phase ${ph === current.ph ? 'current' : ''}`}>
                        <div className='phase-head'>
                            <span className='eyebrow'>Months {ph.months[0]}–{ph.months[1]}</span>
                            {ph === current.ph && <Pill kind='accent'>Current focus</Pill>}
                            {r.total > 0 && r.done === r.total && <Pill kind='ok'>Lessons done</Pill>}
                        </div>
                        <h3>{ph.title}</h3>
                        {cs.length > 0 && <div className='phase-cov'><Bar pct={r.total ? Math.round((r.done * 100) / r.total) : 0} /><span className='num small'>{r.done}/{r.total} lessons · {Math.round(r.minutes / 60)} h left</span></div>}
                        <div className='phase-courses'>
                            {cs.map(c => {
                                const cr = remaining(ctx, [c]);
                                return <button key={c.id} className='chip' onClick={() => ctx.go({ to: 'course', id: c.id })}>{c.short}{cr.total ? ` ${Math.round((cr.done * 100) / cr.total)}%` : ' (coming)'}</button>;
                            })}
                        </div>
                        {ph.planned.length > 0 && <div className='muted small'>Not in the app yet: {ph.planned.join(', ')}.</div>}
                        {r.total > 0 && r.done < r.total && (
                            <div className={`small ${behind ? 'warn-text' : ''}`}>Forecast {date(forecast)} · target {date(target)}{behind ? ' · behind' : ''}</div>
                        )}
                    </div>
                ))}
            </div>
            <p className='muted small'>Forecasts use the stated minutes of the lessons you haven't finished and your weekly hours. Courses that aren't written yet aren't counted, so later phases will grow as they arrive.</p>
        </div>
    );
}

function Today({ ctx, hours, focus }: { ctx: Ctx; hours: number; focus: Course[] }) {
    const pw = ctx.cat.pathway;
    const daily = Math.round((hours * 60) / 6);
    const weekday = new Date().getDay();
    const kind = weekday === 0 ? 'recovery' : weekday === 6 ? 'project' : 'standard';
    const math = ctx.cat.courses.filter(c => c.major === 'math');
    const prog = focus.filter(c => c.major !== 'math');
    const mathNext = nextLesson(ctx, focus.filter(c => c.major === 'math')) ?? nextLesson(ctx, math);
    const progNext = nextLesson(ctx, prog) ?? nextLesson(ctx, ctx.cat.courses.filter(c => c.id === 'python' || c.id === 'foundations'));
    const debugNext = nextLesson(ctx, ctx.cat.courses.filter(c => c.id === 'debugging' || c.id === 'interview'));
    const noDiag = focus.find(c => ordered(ctx, c).length && !ctx.diag.some(d => d.course === c.id));
    const examReady = ctx.cat.certifications.find(c => {
        const ls = ctx.cat.lessons.filter(l => c.courses.includes(l.course));
        const done = ls.filter(l => isComplete(l.steps, ctx.prog[l.id])).length;
        return ls.length && done / ls.length >= 0.9 && certStatus(c, ctx.certs).kind !== 'passed';
    });
    const scale = (m: number) => Math.max(5, Math.round((m * daily) / 360 / 5) * 5);

    type Block = { label: string; minutes: number; what: string; route?: Route };
    const blocks: Block[] = [];
    for (const b of pw.day) {
        if (kind === 'recovery' && !['reasoning', 'review'].includes(b.kind)) { continue; }
        let m = scale(b.minutes);
        if (kind === 'project' && b.kind === 'project') { m = scale(b.minutes * 2); }
        if (kind === 'project' && (b.kind === 'math' || b.kind === 'programming')) { m = scale(b.minutes / 2); }
        const block: Block = { label: b.block, minutes: m, what: '' };
        if (b.kind === 'reasoning') { block.what = 'One Applied Reasoning session'; block.route = { to: 'reasoning' }; }
        if (b.kind === 'review') { block.what = ctx.review.dueCount ? `${ctx.review.dueCount} review items due` : 'Nothing due: retrieve from memory the key ideas of your last lesson'; block.route = ctx.review.dueCount ? { to: 'review' } : undefined; }
        if (b.kind === 'math') { block.what = mathNext ? `Next: ${mathNext.title}` : 'All available maths lessons done: revise with Practice steps'; block.route = mathNext && { to: 'lesson', id: mathNext.id }; }
        if (b.kind === 'programming') { block.what = progNext ? `Next: ${progNext.title}` : 'All available lessons done in this phase'; block.route = progNext && { to: 'lesson', id: progNext.id }; }
        if (b.kind === 'debugging') { block.what = debugNext ? `Next: ${debugNext.title}` : 'Debugging and interview courses done'; block.route = debugNext && { to: 'lesson', id: debugNext.id }; }
        if (b.kind === 'project') { block.what = focus.find(c => c.capstone)?.capstone ?? 'Work on your current course\'s graduation project'; }
        if (b.kind === 'assessment') {
            if (examReady && weekday === 5) { block.what = `Exam day: ${examReady.title}`; block.route = { to: 'exam', cert: examReady.id }; }
            else if (noDiag) { block.what = `Take the ${noDiag.short} diagnostic`; block.route = { to: 'diagnostic', course: noDiag.id }; }
            else { block.what = 'Reflect: which mistakes repeated today? Add them to your notes, or challenge a module you know.'; }
        }
        blocks.push(block);
    }
    const total = blocks.reduce((a, b) => a + b.minutes, 0);
    return (
        <section className='today card'>
            <div className='phase-head'>
                <h2>Today</h2>
                <Pill kind={kind === 'recovery' ? 'ok' : 'accent'}>{kind === 'recovery' ? 'Recovery day' : kind === 'project' ? 'Project day' : 'Study day'}</Pill>
                <span className='num small'>{Math.floor(total / 60)} h {total % 60} min{kind === 'standard' ? ` of ${daily} min` : ''}</span>
            </div>
            <div className='list'>
                {blocks.map(b => (
                    <button key={b.label} className='row today-row' disabled={!b.route} onClick={() => b.route && ctx.go(b.route)}>
                        <span className='num'>{b.minutes} min</span>
                        <span className='row-name'>{b.label}</span>
                        <span className='muted small clamp'>{b.what}</span>
                    </button>
                ))}
            </div>
            <p className='muted small'>Take breaks between blocks. Sleep matters more for retention than an extra hour of study; don't trade it away.</p>
        </section>
    );
}

function Readiness({ ctx }: { ctx: Ctx }) {
    const pct = (a: number, b: number) => (b ? Math.round((a * 100) / b) : 0);
    const of = (pred: (c: Course) => boolean) => remaining(ctx, ctx.cat.courses.filter(pred));
    const lang = of(c => c.major !== 'math' && c.track === 'language');
    const math = of(c => c.major === 'math');
    const eng = of(c => c.major === 'physics' || c.major === 'engineering' || c.major === 'mecheng' || c.major === 'chemeng');
    const career = of(c => ['interview', 'debugging', 'cs', 'python'].includes(c.id));
    const certs = ctx.cat.certifications;
    const held = certs.filter(c => certStatus(c, ctx.certs).kind === 'passed').length;
    const mastery = certs.filter(c => c.tier === 'mastery');
    const masteryHeld = mastery.filter(c => certStatus(c, ctx.certs).kind === 'passed').length;
    const rows: [string, number, string][] = [
        ['Language proficiency', pct(lang.done, lang.total), `${lang.done} of ${lang.total} lessons in the language courses`],
        ['Mathematical proficiency', pct(math.done, math.total), `${math.done} of ${math.total} maths lessons available so far (MATH100–130)`],
        ['Engineering proficiency', pct(eng.done, eng.total), eng.total ? `${eng.done} of ${eng.total} lessons` : 'No physics or engineering courses are available yet'],
        ['Career readiness', pct(career.done, career.total), `${career.done} of ${career.total} lessons across Python, Computer Science, Debugging and Interview`],
        ['Certification readiness', pct(held, certs.length), `${held} of ${certs.length} certifications held`],
        ['Comprehensive mastery', pct(masteryHeld, mastery.length), `${masteryHeld} of ${mastery.length} mastery certifications confirmed`],
    ];
    return (
        <div className='list readiness'>
            {rows.map(([name, p, basis]) => (
                <div key={name} className='row' title={basis}>
                    <span className='row-name'>{name}</span>
                    <Bar pct={p} />
                    <span className='num'>{p}%</span>
                    <span className='muted small clamp'>{basis}</span>
                </div>
            ))}
        </div>
    );
}
