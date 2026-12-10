import { useEffect, useRef, useState } from 'react';
import type * as Monaco from 'monaco-editor/esm/vs/editor/editor.api';

/** Monaco is loaded only when a coding screen opens; the rest of the app stays light. */
let loading: Promise<typeof Monaco> | undefined;
function loadMonaco(): Promise<typeof Monaco> {
    loading ??= import('./monaco').then(m => m.monaco);
    return loading;
}

export const MONACO_LANG: Record<string, string> = {
    python: 'python', javascript: 'javascript', typescript: 'typescript', c: 'cpp', cpp: 'cpp', java: 'java', rust: 'rust',
    swift: 'swift', lua: 'lua', bash: 'shell', sql: 'sql', html: 'html', css: 'css', svl: 'plaintext'
};

export function Editor({ value, lang, onChange, onRun }: { value: string; lang: string; onChange: (v: string) => void; onRun?: () => void }) {
    const host = useRef<HTMLDivElement>(null);
    const ed = useRef<Monaco.editor.IStandaloneCodeEditor | undefined>(undefined);
    const [ready, setReady] = useState(false);
    const cb = useRef({ onChange, onRun });
    cb.current = { onChange, onRun };

    useEffect(() => {
        let disposed = false;
        loadMonaco().then(monaco => {
            if (disposed || !host.current) { return; }
            const dark = !window.matchMedia('(prefers-color-scheme: light)').matches;
            ed.current = monaco.editor.create(host.current, {
                value, language: MONACO_LANG[lang] ?? 'plaintext', theme: dark ? 'murayon-dark' : 'murayon-light',
                fontFamily: "'JetBrains Mono', 'Cascadia Code', Consolas, monospace", fontSize: 15, lineHeight: 24,
                minimap: { enabled: false }, automaticLayout: true, scrollBeyondLastLine: false, tabSize: 4,
                renderLineHighlight: 'line', padding: { top: 14 }, wordWrap: 'on', quickSuggestions: false,
                suggestOnTriggerCharacters: false, parameterHints: { enabled: false }, overviewRulerLanes: 0
            });
            ed.current.onDidChangeModelContent(() => cb.current.onChange(ed.current!.getValue()));
            ed.current.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => cb.current.onRun?.());
            ed.current.focus();
            setReady(true);
        });
        return () => { disposed = true; ed.current?.dispose(); };
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [lang]);

    // Outside changes (reset, loaded file) replace the text without breaking undo history.
    useEffect(() => {
        const e = ed.current;
        if (e && e.getValue() !== value) {
            e.executeEdits('academy', [{ range: e.getModel()!.getFullModelRange(), text: value }]);
        }
    }, [value]);

    return <div className='editor' ref={host}>{!ready && <div className='editor-loading'>Opening editor…</div>}</div>;
}
