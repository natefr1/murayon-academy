import { useEffect, useRef, useState } from 'react';
import type { Ctx } from '../App';
import { api } from '../api';
import type { SkillStats } from '../types';
import { Md, Pill } from '../components/ui';
import { GROUPS, SKILLS, type Problem, type Skill } from '../trainer/skills';
import { close, parseNum } from '../steps/Drill';

const DAY = 24 * 3600 * 1000;

/**
 * Picks the next skills for a session: weak accuracy and long gaps since practice weigh more,
 * new skills are mixed in, and the same skill never appears twice in a row (interleaving).
 */
function plan(stats: Map<string, SkillStats>, only: string | undefined, n: number): Skill[] {
    const pool = SKILLS.filter(s => !only || s.id === only);
    const weight = (s: Skill) => {
        const st = stats.get(s.id);
        if (!st) { return 1.5; }
        const acc = st.recentTotal ? st.recentCorrect / st.recentTotal : 0;
        const days = (Date.now() - st.lastAt) / DAY;
        return 0.2 + (1 - acc) * 2 + Math.min(days / 3, 2);
    };
    const out: Skill[] = [];
    for (let i = 0; i < n; i++) {
        const cands = pool.length > 1 ? pool.filter(s => s.id !== out[out.length - 1]?.id) : pool;
        const total = cands.reduce((a, s) => a + weight(s), 0);
        let r = Math.random() * total;
        out.push(cands.find(s => (r -= weight(s)) <= 0) ?? cands[0]);
    }
    return out;
}

export function Reasoning({ ctx: _ctx }: { ctx: Ctx }) {
    const [stats, setStats] = useState<SkillStats[]>([]);
    const [session, setSession] = useState<{ skills: Skill[]; only?: string }>();
    const load = () => api.skillStats().then(setStats);
    useEffect(() => { load(); }, []);
    const by = new Map(stats.map(s => [s.skill, s]));

    if (session) {
        return <Session skills={session.skills} levels={by} onEnd={() => { setSession(undefined); load(); }} />;
    }
    const total = stats.reduce((a, s) => a + s.recentTotal, 0);
    const right = stats.reduce((a, s) => a + s.recentCorrect, 0);
    return (
        <div className='reasoning'>
            <div className='eyebrow'>Applied Reasoning</div>
            <h1>Mental calculation and estimation</h1>
            <p className='lead'>Short daily sessions: arithmetic without a calculator, estimation with a reasonableness check, and tracing code in your head. Accuracy comes first; speed is tracked but never traded for it.</p>
            <div className='reasoning-start'>
                <button className='btn primary big' onClick={() => setSession({ skills: plan(by, undefined, 15) })}>Start a 15-problem session</button>
                <span className='muted'>{total ? `Recent accuracy ${Math.round((right * 100) / total)}% over ${total} answers` : 'No answers yet: your first session sets your starting levels.'}</span>
            </div>
            {GROUPS.map(g => (
                <section key={g}>
                    <h2>{g}</h2>
                    <div className='list'>
                        {SKILLS.filter(s => s.group === g).map(s => {
                            const st = by.get(s.id);
                            const acc = st && st.recentTotal ? Math.round((st.recentCorrect * 100) / st.recentTotal) : undefined;
                            return (
                                <div key={s.id} className='row skill-row'>
                                    <span className='row-name'>{s.name}</span>
                                    <Pill kind={st ? 'accent' : 'muted'}>Level {Math.min(st?.level ?? 1, s.levels)} of {s.levels}</Pill>
                                    <span className='num' title={st ? `From your last ${st.recentTotal} answers` : ''}>{acc === undefined ? '—' : `${acc}% (${st!.recentCorrect}/${st!.recentTotal})`}</span>
                                    <span className='num' title='Median time of recent correct answers'>{st?.medianMs ? `${(st.medianMs / 1000).toFixed(1)}s` : ''}</span>
                                    <span className='num' title='Accuracy on answers given a week or more after you first practised this skill'>{st?.retentionTotal ? `retained ${Math.round((st.retentionCorrect * 100) / st.retentionTotal)}%` : ''}</span>
                                    <button className='btn ghost small' onClick={() => setSession({ skills: plan(by, s.id, 10), only: s.id })}>Practise</button>
                                </div>
                            );
                        })}
                    </div>
                </section>
            ))}
            <p className='muted small'>Levels rise after 9 of your last 10 answers at a level are right, and drop after 4 misses, so the work stays at the edge of what you can do. These numbers measure these skills only; they are not an IQ score.</p>
        </div>
    );
}

function Session({ skills, levels, onEnd }: { skills: Skill[]; levels: Map<string, SkillStats>; onEnd: () => void }) {
    const [i, setI] = useState(0);
    const [lv] = useState(() => new Map(skills.map(s => [s.id, Math.min(levels.get(s.id)?.level ?? 1, s.levels)])));
    const [prob, setProb] = useState<Problem>(() => skills[0].make(lv.get(skills[0].id)!));
    const [val, setVal] = useState('');
    const [res, setRes] = useState<boolean>();
    const [score, setScore] = useState(0);
    const [t0, setT0] = useState(Date.now());
    const [ms, setMs] = useState(0);
    const input = useRef<HTMLInputElement>(null);
    useEffect(() => { input.current?.focus(); }, [i, res]);
    const s = skills[i];

    const check = () => {
        const x = parseNum(val);
        if (x === undefined) { return; }
        const ok = close(x, prob.answer, prob.tol);
        const took = Date.now() - t0;
        setMs(took); setRes(ok); if (ok) { setScore(score + 1); }
        api.logAttempt(s.id, lv.get(s.id)!, ok, took);
    };
    const next = () => {
        if (i + 1 >= skills.length) { setI(skills.length); return; }
        const ns = skills[i + 1];
        // Levels are fixed for a session and recomputed from the logged history afterwards.
        setProb(ns.make(lv.get(ns.id)!)); setI(i + 1); setVal(''); setRes(undefined); setT0(Date.now());
    };

    if (i >= skills.length) {
        return (
            <div className='reasoning'>
                <h1>Session complete</h1>
                <p className='lead'>{score} of {skills.length} correct.</p>
                <button className='btn primary' onClick={onEnd}>Back to Applied Reasoning</button>
            </div>
        );
    }
    const fmt = (x: number) => Number(x.toPrecision(6)).toLocaleString('en-US', { maximumFractionDigits: 4 });
    return (
        <div className='reasoning'>
            <div className='session-head'>
                <span className='eyebrow'>{s.name} · level {lv.get(s.id)}</span>
                <span className='num'>{i + 1} / {skills.length}</span>
                <button className='btn ghost small' onClick={onEnd}>End session</button>
            </div>
            <div className='drill-q big'><Md src={prob.q} lang='python' /></div>
            <div className='drill-row'>
                <input ref={input} className='drill-input' value={val} inputMode='decimal' disabled={res !== undefined} placeholder='Answer'
                    onChange={e => setVal(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') { res === undefined ? check() : next(); } }} />
                {prob.unit && <span className='muted'>{prob.unit}</span>}
                {res === undefined
                    ? <button className='btn primary' disabled={parseNum(val) === undefined} onClick={check}>Check</button>
                    : <button className='btn primary' onClick={next}>Next</button>}
            </div>
            {prob.tol > 0 && res === undefined && <div className='muted small'>Estimate: within ±{fmt(prob.tol)} counts.</div>}
            {res !== undefined && (
                <div className={`why ${res ? 'right' : 'wrong'}`}>
                    <b>{res ? `Correct · ${(ms / 1000).toFixed(1)}s` : `Answer ${fmt(prob.answer)}${prob.unit ? ' ' + prob.unit : ''}`}</b>
                    <Md src={prob.method} lang='python' />
                </div>
            )}
        </div>
    );
}
