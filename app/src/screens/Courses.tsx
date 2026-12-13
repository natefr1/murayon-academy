import { useState } from 'react';
import type { Ctx } from '../App';
import { Bar, Pill } from '../components/ui';
import { courseStats } from './Home';

// Majors: the big areas the Academy teaches. Software comes first; the rest arrive in later updates.
const MAJORS: [string, string, string][] = [
    ['software', 'Software engineering', 'Every MK1 language, computer science, debugging and interviews.'],
    ['math', 'Mathematics', 'From arithmetic reconstruction and mental mathematics up through calculus, linear algebra, probability and numerical methods. Practice is done without a calculator; labs are Python.'],
    ['physics', 'Physics', 'Mechanics, electricity and magnetism, thermodynamics, fluids, waves and optics, every model simulated in Python.'],
    ['chemistry', 'Chemistry', 'Atoms, bonding, reactions, stoichiometry and lab thinking.'],
    ['chemical', 'Chemical engineering', 'Mass and energy balances, transport, reactors and process design.'],
    ['mechanical', 'Mechanical engineering', 'Statics, dynamics, materials, machine design and CAD thinking.'],
];

const TRACKS: [string, string][] = [
    ['foundations', 'Start here'], ['math', 'Mathematics sequence'], ['physics', 'Physics sequence'], ['language', 'Languages'], ['cs', 'Computer science'], ['debugging', 'Debugging'], ['interview', 'Interviews']
];

export function CoursesScreen({ ctx }: { ctx: Ctx }) {
    const [major, setMajor] = useState('software');
    const inMajor = ctx.cat.courses.filter(c => (c.major ?? 'software') === major);
    const info = MAJORS.find(m => m[0] === major)!;
    const tracks = [...TRACKS, ...[...new Set(inMajor.map(c => c.track))].filter(t => !TRACKS.some(x => x[0] === t)).map(t => [t, t] as [string, string])];
    return (
        <div>
            <h1>Courses</h1>
            <div className='majors'>
                {MAJORS.map(([id, label]) => (
                    <button key={id} className={'major' + (id === major ? ' on' : '')} onClick={() => setMajor(id)}>{label}</button>
                ))}
            </div>
            <p className='muted'>{info[2]}</p>
            {!inMajor.length && <div className='card'><Pill>Coming in a later update</Pill><p className='muted'>This major unlocks after the MK1 coding courses are finished. It will teach the same way: one small idea at a time, worked through with you, then practice on exactly that.</p></div>}
            {tracks.map(([t, label]) => {
                const cs = inMajor.filter(c => c.track === t);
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
