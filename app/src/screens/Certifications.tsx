import type { Ctx } from '../App';
import { isComplete } from '../api';
import type { CertAttempt, Certification } from '../types';
import { Bar, Pill } from '../components/ui';

const DAY = 24 * 3600 * 1000;
const TIERS = ['foundation', 'intermediate', 'professional', 'advanced', 'mastery'] as const;
const SUBJECT: Record<string, string> = { math: 'Mathematics', programming: 'Programming', cs: 'Computer science' };
const date = (t: number) => new Date(t).toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' });

export function certStatus(c: Certification, attempts: CertAttempt[]) {
    const mine = attempts.filter(a => a.cert === c.id);
    const passes = mine.filter(a => a.passed);
    if (!passes.length) {
        if (!mine.length) { return { kind: 'none' as const, text: 'Not attempted' }; }
        const best = Math.max(...mine.map(a => a.score));
        return { kind: 'failed' as const, text: `Not passed yet · best ${best.toFixed(1)}% over ${mine.length} attempt${mine.length > 1 ? 's' : ''}` };
    }
    const first = passes[0];
    const parts = [`Exam passed ${date(first.at)} with ${first.score.toFixed(1)}%`];
    let kind: 'passed' | 'provisional' = 'passed';
    if (c.retentionDays > 0) {
        const confirmed = passes.some(p => p.at - first.at >= c.retentionDays * DAY);
        if (!confirmed) { kind = 'provisional'; parts.push(`retention re-test from ${date(first.at + c.retentionDays * DAY)}`); }
        else { parts.push('retention confirmed'); }
    }
    if (c.requiresDefense) { kind = 'provisional'; parts.push('capstone defense pending (not yet assessable in the app)'); }
    return { kind, text: parts.join(' · ') };
}

export function Certifications({ ctx }: { ctx: Ctx }) {
    const certs = ctx.cat.certifications;
    const coverage = (c: Certification) => {
        const ls = ctx.cat.lessons.filter(l => c.courses.includes(l.course));
        const done = ls.filter(l => isComplete(l.steps, ctx.prog[l.id])).length;
        return { done, total: ls.length, pct: ls.length ? Math.round((done * 100) / ls.length) : 0 };
    };
    const subjects = [...new Set(certs.map(c => c.subject))];

    return (
        <div className='certs'>
            <div className='eyebrow'>Examinations</div>
            <h1>Certifications</h1>
            <p className='lead'>Each exam is drawn fresh from the course material and graded by the app: calculations without a calculator, concept questions, and programs checked like your assignments. Higher tiers need higher scores, every critical section has its own minimum, and mastery adds a retention re-test.</p>
            <div className='note'>These are academy-issued certifications that record what you demonstrated here. They are not accredited qualifications and not third-party professional certifications.</div>
            {subjects.map(sub => (
                <section key={sub}>
                    <h2>{SUBJECT[sub] ?? sub}</h2>
                    <div className='cert-grid'>
                        {certs.filter(c => c.subject === sub).sort((a, b) => TIERS.indexOf(a.tier) - TIERS.indexOf(b.tier)).map(c => {
                            const st = certStatus(c, ctx.certs);
                            const cov = coverage(c);
                            return (
                                <div key={c.id} className={`card cert ${st.kind}`}>
                                    <div className='cert-top'>
                                        <Pill kind={c.tier === 'mastery' ? 'warn' : 'accent'}>{c.tier}</Pill>
                                        {st.kind === 'passed' && <Pill kind='ok'>Certified</Pill>}
                                        {st.kind === 'provisional' && <Pill kind='accent'>Provisional</Pill>}
                                    </div>
                                    <h3>{c.title}</h3>
                                    <p className='muted small'>{c.description}</p>
                                    <ul className='cert-sections'>
                                        {c.sections.map(s => <li key={s.name}>{s.name}: {s.count} {s.kind === 'drill' ? 'problems' : s.kind === 'quiz' ? 'questions' : 'programs'}{s.critical ? ' (critical)' : ''}</li>)}
                                    </ul>
                                    <div className='muted small'>Pass: {c.pass}% overall and {c.criticalMin}% in each critical section · about {c.minutes} min</div>
                                    <div className='cert-cov'><Bar pct={cov.pct} /><span className='num small'>{cov.done}/{cov.total} lessons</span></div>
                                    <div className='small'>{st.text}</div>
                                    <button className='btn primary small' onClick={() => ctx.go({ to: 'exam', cert: c.id })}>{st.kind === 'none' ? 'Take the exam' : 'New attempt'}</button>
                                </div>
                            );
                        })}
                    </div>
                </section>
            ))}
        </div>
    );
}
