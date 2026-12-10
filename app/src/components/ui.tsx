import { useEffect, useRef } from 'react';
import { marked } from 'marked';
import hljs from 'highlight.js/lib/core';
import python from 'highlight.js/lib/languages/python';
import javascript from 'highlight.js/lib/languages/javascript';
import typescript from 'highlight.js/lib/languages/typescript';
import cpp from 'highlight.js/lib/languages/cpp';
import c from 'highlight.js/lib/languages/c';
import java from 'highlight.js/lib/languages/java';
import rust from 'highlight.js/lib/languages/rust';
import swift from 'highlight.js/lib/languages/swift';
import lua from 'highlight.js/lib/languages/lua';
import bash from 'highlight.js/lib/languages/bash';
import sql from 'highlight.js/lib/languages/sql';
import xml from 'highlight.js/lib/languages/xml';
import css from 'highlight.js/lib/languages/css';

for (const [n, l] of Object.entries({ python, javascript, typescript, cpp, c, java, rust, swift, lua, bash, sql, xml, css })) {
    hljs.registerLanguage(n, l);
}

/** The Academy emblem: MURAYON mountain with the pencil summit. */
export const Mark = ({ size = 22 }: { size?: number }) => (
    <svg className='mark' width={size} height={size} viewBox='212 212 600 600' aria-hidden='true'>
        <path className='mark-body' d='M227 788 L383 430 L503 613 L580 443 L695 443 L797 788 Z' />
        <path className='mark-peak' d='M587 320 L603 327 L620 320 L637 327 L654 320 L671 327 L687 320 L687 408 L587 408 Z' />
        <path className='mark-cut' d='M620 327 L620 408 M654 327 L654 408' />
        <path className='mark-wood' d='M637 222 L587 320 L603 327 L620 320 L637 327 L654 320 L671 327 L687 320 Z' />
        <path className='mark-body' d='M637 222 L617 261 L657 261 Z' />
    </svg>
);

/** Markdown from course content; code blocks are highlighted. */
export const Md = ({ src, lang, className = '' }: { src?: string; lang?: string; className?: string }) => {
    const ref = useRef<HTMLDivElement>(null);
    useEffect(() => {
        ref.current?.querySelectorAll('pre code').forEach(el => {
            if (lang && !el.className) { el.classList.add(`language-${lang}`); }
            hljs.highlightElement(el as HTMLElement);
        });
    }, [src, lang]);
    if (!src) { return null; }
    return <div ref={ref} className={`md ${className}`} dangerouslySetInnerHTML={{ __html: marked.parse(src, { async: false }) as string }} />;
};

/** Highlighted code, optionally with line numbers and one highlighted line. */
export const Code = ({ code, lang, numbers, focus }: { code: string; lang: string; numbers?: boolean; focus?: number }) => {
    const lines = code.split('\n');
    const known = hljs.getLanguage(lang) ? lang : 'plaintext';
    return (
        <pre className={`code ${numbers ? 'numbered' : ''}`}>
            {lines.map((l, i) => (
                <div key={i} className={`code-line ${focus === i ? 'focus' : ''}`}>
                    {numbers && <span className='ln'>{i + 1}</span>}
                    <span dangerouslySetInnerHTML={{ __html: known === 'plaintext' ? escape(l) || ' ' : hljs.highlight(l, { language: known }).value || ' ' }} />
                </div>
            ))}
        </pre>
    );
};

const escape = (s: string) => s.replace(/[&<>]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[ch]!));

export const Bar = ({ pct }: { pct: number }) => (
    <div className='bar'><div className='bar-fill' style={{ width: `${Math.max(0, Math.min(100, pct))}%` }} /></div>
);

export const Ring = ({ pct, size = 38, label }: { pct: number; size?: number; label?: string }) => {
    const r = (size - 5) / 2, c = 2 * Math.PI * r;
    if (pct >= 100) { return <span className='ring done' style={{ width: size, height: size }}>✓</span>; }
    return (
        <svg className='ring' width={size} height={size}>
            <circle cx={size / 2} cy={size / 2} r={r} className='ring-track' />
            <circle cx={size / 2} cy={size / 2} r={r} className='ring-fill' strokeDasharray={`${(c * pct) / 100} ${c}`} transform={`rotate(-90 ${size / 2} ${size / 2})`} />
            <text x='50%' y='50%' dominantBaseline='central' textAnchor='middle'>{label ?? `${pct}%`}</text>
        </svg>
    );
};

export const Pill = ({ kind = 'muted', children }: { kind?: 'ok' | 'warn' | 'muted' | 'accent'; children: React.ReactNode }) => (
    <span className={`pill ${kind}`}>{children}</span>
);
