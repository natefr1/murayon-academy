import { useCallback, useEffect, useState } from 'react';
import { api } from './api';
import type { Catalog, LessonProgress } from './types';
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

export type Route =
    | { to: 'home' } | { to: 'courses' } | { to: 'course'; id: string } | { to: 'lesson'; id: string } | { to: 'settings' }
    | { to: 'reasoning' } | { to: 'knowledge' } | { to: 'challenge'; course: string; module: string };

export interface Ctx {
    cat: Catalog;
    prog: Record<string, LessonProgress>;
    go: (r: Route) => void;
    refresh: () => Promise<void>;
}

export function App() {
    const [cat, setCat] = useState<Catalog>();
    const [prog, setProg] = useState<Record<string, LessonProgress>>({});
    const [route, setRoute] = useState<Route>({ to: 'home' });
    const [err, setErr] = useState<string>();

    const refresh = useCallback(async () => {
        const p = await api.progress();
        setProg(Object.fromEntries(p.map(x => [x.lesson, x])));
    }, []);

    useEffect(() => {
        api.catalog().then(setCat, e => setErr(String(e)));
        refresh().catch(e => setErr(String(e)));
    }, [refresh]);

    const go = useCallback((r: Route) => { setRoute(r); window.scrollTo(0, 0); }, []);

    if (err) { return <div className='fatal'>Could not start: {err}</div>; }
    if (!cat) { return <div className='splash'><Mark size={56} /></div>; }
    const ctx: Ctx = { cat, prog, go, refresh };

    if (route.to === 'lesson') {
        return <><LessonPlayer key={route.id} ctx={ctx} id={route.id} /><UpdatePopup /></>;
    }
    const nav = (to: Route['to'], label: string) => (
        <button className={`nav-link ${route.to === to || (to === 'courses' && (route.to === 'course' || route.to === 'challenge')) ? 'on' : ''}`} onClick={() => go({ to } as Route)}>{label}</button>
    );
    return (
        <div className='shell'>
            <header className='topbar'>
                <button className='brand' onClick={() => go({ to: 'home' })}>
                    <Mark /><span className='brand-name'>MURAYON</span><span className='brand-sub'>ACADEMY</span>
                </button>
                <nav>{nav('home', 'Home')}{nav('courses', 'Courses')}{nav('reasoning', 'Reasoning')}{nav('knowledge', 'Knowledge')}{nav('settings', 'Settings')}</nav>
            </header>
            <main className='page'>
                {cat.error && <div className='note warn'>Course content could not be loaded: {cat.error}</div>}
                {route.to === 'home' && <Home ctx={ctx} />}
                {route.to === 'courses' && <CoursesScreen ctx={ctx} />}
                {route.to === 'course' && <CourseScreen ctx={ctx} id={route.id} />}
                {route.to === 'settings' && <Settings ctx={ctx} />}
                {route.to === 'reasoning' && <Reasoning ctx={ctx} />}
                {route.to === 'knowledge' && <Knowledge ctx={ctx} />}
                {route.to === 'challenge' && <Challenge key={route.module} ctx={ctx} course={route.course} module={route.module} />}
            </main>
            <UpdatePopup />
        </div>
    );
}
