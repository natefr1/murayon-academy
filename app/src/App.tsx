import { useCallback, useEffect, useState } from 'react';
import { api } from './api';
import type { Catalog, CertAttempt, DiagResult, LessonProgress, ReviewSummary } from './types';
import { Mark } from './components/ui';
import { UpdatePopup } from './components/UpdatePopup';
import { Home } from './screens/Home';
import { CourseScreen } from './screens/Course';
import { CoursesScreen } from './screens/Courses';
import { LessonPlayer } from './screens/Lesson';
import { Settings } from './screens/Settings';
import { Reasoning } from './screens/Reasoning';
import { Knowledge } from './screens/Knowledge';
import { Challenge } from './screens/Challenge';
import { Diagnostic } from './screens/Diagnostic';
import { Review } from './screens/Review';
import { Certifications } from './screens/Certifications';
import { Exam } from './screens/Exam';
import { Plan } from './screens/Plan';
import { Workspace } from './screens/Workspace';

export type Route =
    | { to: 'home' } | { to: 'courses' } | { to: 'course'; id: string } | { to: 'lesson'; id: string } | { to: 'settings' }
    | { to: 'reasoning' } | { to: 'knowledge' } | { to: 'challenge'; course: string; module: string }
    | { to: 'diagnostic'; course: string } | { to: 'review' } | { to: 'certs' } | { to: 'exam'; cert: string } | { to: 'plan' } | { to: 'workspace' };

export interface Ctx {
    cat: Catalog;
    prog: Record<string, LessonProgress>;
    diag: DiagResult[];
    certs: CertAttempt[];
    /** Counts only (no items): due, totals and overdue lessons. */
    review: ReviewSummary;
    go: (r: Route) => void;
    refresh: () => Promise<void>;
}

export function App() {
    const [cat, setCat] = useState<Catalog>();
    const [prog, setProg] = useState<Record<string, LessonProgress>>({});
    const [diag, setDiag] = useState<DiagResult[]>([]);
    const [certs, setCerts] = useState<CertAttempt[]>([]);
    const [review, setReview] = useState<ReviewSummary>({ due: [], dueCount: 0, total: 0, dueTomorrow: 0, recentOk: 0, recentTotal: 0, retentionOk: 0, retentionTotal: 0, overdueLessons: [] });
    const [route, setRoute] = useState<Route>({ to: 'home' });
    const [err, setErr] = useState<string>();

    const refresh = useCallback(async () => {
        const [p, d, c, r] = await Promise.all([api.progress(), api.diagnostics(), api.certAttempts(), api.review(0)]);
        setProg(Object.fromEntries(p.map(x => [x.lesson, x])));
        setDiag(d); setCerts(c); setReview(r);
    }, []);

    useEffect(() => {
        api.catalog().then(setCat, e => setErr(String(e)));
        refresh().catch(e => setErr(String(e)));
    }, [refresh]);

    const go = useCallback((r: Route) => { setRoute(r); window.scrollTo(0, 0); }, []);

    if (err) { return <div className='fatal'>Could not start: {err}</div>; }
    if (!cat) { return <div className='splash'><Mark size={56} /></div>; }
    const ctx: Ctx = { cat, prog, diag, certs, review, go, refresh };

    if (route.to === 'lesson') {
        return <><LessonPlayer key={route.id} ctx={ctx} id={route.id} /><UpdatePopup /></>;
    }
    if (route.to === 'exam') {
        return <Exam key={route.cert} ctx={ctx} certId={route.cert} />;
    }
    const nav = (to: Route['to'], label: string) => (
        <button className={`nav-link ${route.to === to || (to === 'courses' && (route.to === 'course' || route.to === 'challenge' || route.to === 'diagnostic')) ? 'on' : ''}`} onClick={() => go({ to } as Route)}>{label}</button>
    );
    return (
        <div className='shell'>
            <header className='topbar'>
                <button className='brand' onClick={() => go({ to: 'home' })}>
                    <Mark /><span className='brand-name'>MURAYON</span><span className='brand-sub'>ACADEMY</span>
                </button>
                <nav>
                    {nav('home', 'Home')}{nav('plan', 'Plan')}{nav('courses', 'Courses')}
                    <button className={`nav-link ${route.to === 'review' ? 'on' : ''}`} onClick={() => go({ to: 'review' })}>Review{review.dueCount > 0 && <span className='nav-count'>{review.dueCount}</span>}</button>
                    {nav('reasoning', 'Reasoning')}{nav('workspace', 'Workspace')}{nav('certs', 'Exams')}{nav('knowledge', 'Knowledge')}
                    <button className={`nav-link icon ${route.to === 'settings' ? 'on' : ''}`} title='Settings' aria-label='Settings' onClick={() => go({ to: 'settings' })}>⚙</button>
                </nav>
            </header>
            <main className='page'>
                {cat.error && <div className='note warn'>Course content could not be loaded: {cat.error}</div>}
                {route.to === 'home' && <Home ctx={ctx} />}
                {route.to === 'courses' && <CoursesScreen ctx={ctx} />}
                {route.to === 'course' && <CourseScreen ctx={ctx} id={route.id} />}
                {route.to === 'settings' && <Settings ctx={ctx} />}
                {route.to === 'reasoning' && <Reasoning ctx={ctx} />}
                {route.to === 'knowledge' && <Knowledge ctx={ctx} />}
                {route.to === 'diagnostic' && <Diagnostic key={route.course} ctx={ctx} course={route.course} />}
                {route.to === 'review' && <Review ctx={ctx} />}
                {route.to === 'certs' && <Certifications ctx={ctx} />}
                {route.to === 'plan' && <Plan ctx={ctx} />}
                {route.to === 'workspace' && <Workspace />}
                {route.to === 'challenge' && <Challenge key={route.module} ctx={ctx} course={route.course} module={route.module} />}
            </main>
            <UpdatePopup />
        </div>
    );
}
