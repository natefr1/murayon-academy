import { useEffect, useState } from 'react';
import type { Ctx } from '../App';
import { api } from '../api';
import type { Toolchain } from '../types';
import { Pill } from '../components/ui';
import { checkNow } from '../components/UpdatePopup';
import { getVersion } from '@tauri-apps/api/app';
import { openPath } from '@tauri-apps/plugin-opener';

export function Settings({ ctx }: { ctx: Ctx }) {
    const [tools, setTools] = useState<Toolchain[]>();
    const [busy, setBusy] = useState(false);
    const [paths, setPaths] = useState<{ work: string; data: string }>();
    const [version, setVersion] = useState('');
    const [upd, setUpd] = useState<string>();

    useEffect(() => {
        api.toolchains().then(setTools);
        api.paths().then(setPaths);
        getVersion().then(setVersion);
    }, []);

    return (
        <div className='settings'>
            <h1>Settings</h1>
            <section>
                <div className='section-head'>
                    <h2>Toolchains</h2>
                    <button className='btn secondary small' disabled={busy} onClick={async () => { setBusy(true); setTools(await api.toolchains(true)); setBusy(false); }}>{busy ? 'Checking…' : 'Re-check'}</button>
                </div>
                <p className='muted'>Your code runs on the compilers installed on this PC. Run an install command in a terminal, then Re-check.</p>
                {!tools ? <div className='muted'>Checking what's installed…</div> : (
                    <div className='tools'>
                        {tools.map(t => (
                            <div key={t.id} className={`tool ${t.found ? 'ok' : ''}`}>
                                <div className='tool-head'><b>{t.name}</b>{t.found ? <Pill kind='ok'>Ready</Pill> : <Pill kind='warn'>Not installed</Pill>}</div>
                                {t.found ? <div className='muted small'>{t.version}</div> : (
                                    <div className='install'><code>{t.install}</code><button className='btn ghost small' onClick={() => navigator.clipboard.writeText(t.install)}>Copy</button></div>
                                )}
                                {t.note && <div className='muted small'>{t.note}</div>}
                            </div>
                        ))}
                    </div>
                )}
            </section>
            <section>
                <h2>Your files</h2>
                {paths && <>
                    <div className='kv'><span>Your code</span><code>{paths.work}</code><button className='btn ghost small' onClick={() => openPath(paths.work).catch(() => undefined)}>Open</button></div>
                    <div className='kv'><span>Progress</span><code>{paths.data}</code></div>
                </>}
            </section>
            <section>
                <h2>Updates</h2>
                <div className='kv'><span>Version</span><code>{version}</code><span className='muted small'>Content {ctx.cat.version}</span></div>
                <button className='btn secondary small' onClick={async () => setUpd(await checkNow())}>Check for updates</button>
                {upd && <div className='muted small'>{upd}</div>}
            </section>
        </div>
    );
}
