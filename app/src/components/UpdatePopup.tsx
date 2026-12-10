import { useEffect, useState } from 'react';
import { check, type Update } from '@tauri-apps/plugin-updater';
import { relaunch } from '@tauri-apps/plugin-process';

const SKIP = 'academy.update.skip';
let manual: ((u: Update) => void) | undefined;

/** Settings → Check for updates. Returns a status line; shows the popup when one exists. */
export async function checkNow(): Promise<string> {
    try {
        const u = await check();
        if (!u) { return 'You have the latest version.'; }
        manual?.(u);
        return `Version ${u.version} is available.`;
    } catch (e) {
        return `Could not check for updates: ${e}`;
    }
}

/** On launch, if a newer version exists: Update now / Skip this version / Later. */
export function UpdatePopup() {
    const [u, setU] = useState<Update>();
    const [pct, setPct] = useState<number>();
    const [err, setErr] = useState<string>();

    useEffect(() => {
        manual = setU;
        check().then(x => { if (x && localStorage.getItem(SKIP) !== x.version) { setU(x); } }, () => undefined);
        return () => { manual = undefined; };
    }, []);

    if (!u) { return null; }
    const install = async () => {
        let total = 0, got = 0;
        setPct(0);
        try {
            await u.downloadAndInstall(ev => {
                if (ev.event === 'Started') { total = ev.data.contentLength ?? 0; }
                if (ev.event === 'Progress') { got += ev.data.chunkLength; setPct(total ? Math.round((got * 100) / total) : undefined); }
            });
            await relaunch();
        } catch (e) { setErr(String(e)); setPct(undefined); }
    };
    const notes = (u.body ?? '').split('\n').map(l => l.replace(/^[-*•]\s*/, '').trim()).filter(Boolean).slice(0, 10);

    return (
        <div className='modal-veil'>
            <div className='modal' role='dialog' aria-modal='true'>
                <div className='eyebrow'>Update available</div>
                <h2>MURAYON Academy {u.version}</h2>
                <div className='muted'>You have {u.currentVersion}.</div>
                {notes.length > 0 && <ul className='notes'>{notes.map((n, i) => <li key={i}>{n}</li>)}</ul>}
                {pct !== undefined && <div className='progress'><div style={{ width: `${pct}%` }} /></div>}
                {err && <div className='feedback bad'>Update failed: {err}</div>}
                <div className='modal-btns'>
                    <button className='btn ghost' disabled={pct !== undefined} onClick={() => setU(undefined)}>Later</button>
                    <button className='btn secondary' disabled={pct !== undefined} onClick={() => { localStorage.setItem(SKIP, u.version); setU(undefined); }}>Skip this version</button>
                    <button className='btn primary' disabled={pct !== undefined} onClick={install}>{pct !== undefined ? `Updating… ${pct}%` : 'Update now'}</button>
                </div>
            </div>
        </div>
    );
}
