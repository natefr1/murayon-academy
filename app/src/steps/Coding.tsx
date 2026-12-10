import { useCallback, useEffect, useRef, useState } from 'react';
import { api } from '../api';
import type { Lesson, RunRes } from '../types';
import { Editor } from '../components/Editor';

/** Learner's file for a coding step: loaded from Documents/MURAYON Academy, saved as you type. */
export function useCode(lesson: Lesson, index: number, start: string) {
    const [code, setCode] = useState<string>();
    const timer = useRef<number | undefined>(undefined);
    useEffect(() => {
        api.loadCode(lesson.id, index).then(c => setCode(c ?? start));
    }, [lesson.id, index, start]);
    const update = useCallback((v: string) => {
        setCode(v);
        window.clearTimeout(timer.current);
        timer.current = window.setTimeout(() => api.saveCode(lesson.id, index, v), 400);
    }, [lesson.id, index]);
    return [code, update] as const;
}

/** Instructions on the left, the editor on the right, the program's output underneath. */
export function CodingLayout({ lesson, index, code, setCode, children }:
    { lesson: Lesson; index: number; code: string | undefined; setCode: (v: string) => void; children: React.ReactNode }) {
    const [out, setOut] = useState<RunRes>();
    const [running, setRunning] = useState(false);
    const run = async () => {
        if (code === undefined || running) { return; }
        setRunning(true);
        try { setOut(await api.run(lesson.id, index, code)); } finally { setRunning(false); }
    };
    return (
        <div className='coding-layout'>
            <aside className='coding-left'>{children}</aside>
            <section className='coding-right'>
                <div className='editor-bar'>
                    <span className='file'>{fileOf(lesson, index)}</span>
                    <button className='btn secondary small' onClick={run} disabled={running || code === undefined}>{running ? 'Running…' : '▶ Run'}</button>
                    <span className='muted small'>Ctrl+Enter</span>
                </div>
                {code === undefined ? <div className='editor' /> : <Editor value={code} lang={lesson.lang} onChange={setCode} onRun={run} />}
                <div className='output'>
                    <div className='output-head'>Output</div>
                    {!out ? <div className='muted small'>Run your program to see what it prints.</div> : <Output r={out} />}
                </div>
            </section>
        </div>
    );
}

function fileOf(lesson: Lesson, index: number): string {
    const s = lesson.steps[index];
    return s.type === 'type' || s.type === 'assignment' ? s.file : '';
}

function Output({ r }: { r: RunRes }) {
    if (r.phase === 'tools') { return <div className='out-err'>{r.stderr}</div>; }
    if (r.timedOut) { return <div className='out-err'>Your program ran for 10 seconds without finishing, so it was stopped.</div>; }
    return (
        <>
            {r.stdout && <pre className='out'>{r.stdout}</pre>}
            {r.stderr && <pre className='out-err'>{r.stderr}</pre>}
            {!r.stdout && !r.stderr && <div className='muted small'>Your program ran and printed nothing.</div>}
        </>
    );
}
