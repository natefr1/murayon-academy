// MURAYON Academy SQL runner: runs each statement of a .sql file on an in-memory SQLite database
// and prints query results as `col | col` tables. Needs Node 22.13 or newer (node:sqlite).
import { readFileSync } from 'node:fs';
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); }
catch { console.error('This lesson needs Node.js 22.13 or newer (it uses the built-in SQLite). Update Node in Settings → Toolchains.'); process.exit(1); }

function split(src) {
  const out = []; let cur = ''; let q = null;
  for (let i = 0; i < src.length; i++) {
    const c = src[i];
    if (q) { cur += c; if (c === q) { if (src[i + 1] === q) { cur += src[++i]; } else q = null; } continue; }
    if (c === '-' && src[i + 1] === '-') { while (i < src.length && src[i] !== '\n') i++; cur += '\n'; continue; }
    if (c === '/' && src[i + 1] === '*') { const e = src.indexOf('*/', i + 2); i = e < 0 ? src.length : e + 1; cur += ' '; continue; }
    if (c === "'" || c === '"') { q = c; cur += c; continue; }
    if (c === ';') {
      if (/^\s*create\s+(temp\s+|temporary\s+)?trigger\b/i.test(cur) && !/\bend\s*$/i.test(cur.trim())) { cur += c; continue; }
      if (cur.trim()) out.push(cur.trim()); cur = ''; continue;
    }
    cur += c;
  }
  if (cur.trim()) out.push(cur.trim());
  return out;
}
const fmt = v => v === null ? 'NULL' : typeof v === 'number' && !Number.isInteger(v) ? String(Math.round(v * 1e6) / 1e6) : typeof v === 'bigint' ? v.toString() : String(v);
const isQuery = s => /\breturning\b/i.test(s) || /^(select|pragma|values|explain)\b/i.test(s) || (/^with\b/i.test(s) && !/\b(insert|update|delete)\b/i.test(s));

const db = new DatabaseSync(':memory:');
db.exec('PRAGMA foreign_keys = ON');
const file = process.argv[2] || 'main.sql';
let first = true;
for (const stmt of split(readFileSync(file, 'utf8'))) {
  try {
    const st = db.prepare(stmt);
    if (isQuery(stmt)) {
      let rows = st.all();
      if (/^explain\s+query\s+plan\b/i.test(stmt)) rows = rows.map(r => ({ plan: r.detail }));
      if (!first) console.log('');
      first = false;
      if (!rows.length) { console.log('(no rows)'); continue; }
      console.log(Object.keys(rows[0]).join(' | '));
      for (const r of rows) console.log(Object.values(r).map(fmt).join(' | '));
    } else st.run();
  } catch (e) {
    console.error(`Error in: ${stmt.split('\n')[0].slice(0, 60)}\n${e.message}`);
    process.exit(1);
  }
}
