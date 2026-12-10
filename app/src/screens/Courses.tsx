import type { Ctx } from '../App';
import { Bar, Pill } from '../components/ui';
import { courseStats } from './Home';

const TRACKS: [string, string][] = [
    ['foundations', 'Start here'], ['language', 'Languages'], ['cs', 'Computer science'], ['debugging', 'Debugging'], ['interview', 'Interviews']
];

export function CoursesScreen({ ctx }: { ctx: Ctx }) {
    return (
        <div>
            <h1>Courses</h1>
            {TRACKS.map(([t, label]) => {
                const cs = ctx.cat.courses.filter(c => c.track === t);
                if (!cs.length) { return null; }
                return (
                    <section key={t}>
                        <h2>{label}</h2>
                        <div className='grid'>
                            {cs.map(c => {
                                const s = courseStats(ctx, c);
                                return (
                                    <button key={c.id} className='card course-card' onClick={() => ctx.go({ to: 'course', id: c.id })}>
                                        <div className='course-short'>{c.short}</div>
                                        <div className='muted clamp'>{c.summary}</div>
                                        <div className='card-foot'>
                                            {s.ls.length ? <><Bar pct={s.pct} /><span className='num'>{s.done}/{s.ls.length}</span></> : <Pill>Lessons coming</Pill>}
                                        </div>
                                    </button>
                                );
                            })}
                        </div>
                    </section>
                );
            })}
        </div>
    );
}
