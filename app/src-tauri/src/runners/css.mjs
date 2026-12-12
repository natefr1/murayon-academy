// MURAYON Academy CSS runner: parses a .css file and prints every rule as
// `selector { prop: value }` with its specificity, so the cascade can be checked.
// With a /* @test <selector> */ comment it also prints the winning value of each property.
import { readFileSync } from 'node:fs';
const raw = readFileSync(process.argv[2] || 'style.css', 'utf8');
const tests = [...raw.matchAll(/\/\*\s*@test\s+(.+?)\s*\*\//g)].map(m => m[1]);
const src = raw.replace(/\/\*[\s\S]*?\*\//g, '');
const errors = [];
function spec(sel) {
  let s = sel.replace(/::?[a-z-]+\([^)]*\)/gi, m => (m.startsWith('::') ? ' ' : ':x')).replace(/::[a-z-]+/gi, ' el');
  const ids = (s.match(/#[\w-]+/g) || []).length;
  const cls = (s.match(/\.[\w-]+|\[[^\]]+\]|:[\w-]+/g) || []).length;
  const els = (s.replace(/#[\w-]+|\.[\w-]+|\[[^\]]+\]|:[\w-]+/g, ' ').match(/(^|[\s>+~])[a-zA-Z][\w-]*/g) || []).length;
  return [ids, cls, els];
}
const rules = []; let order = 0; const layerOrder = [];
function layerRank(name) { if (name == null) return Infinity; let i = layerOrder.indexOf(name); if (i < 0) { layerOrder.push(name); i = layerOrder.length - 1; } return i; }
function parse(block, media, layer) {
  let i = 0;
  while (i < block.length) {
    const open = block.indexOf('{', i);
    const semi = block.indexOf(';', i);
    if (semi >= 0 && (open < 0 || semi < open) && block.slice(i, semi).trim().startsWith('@')) {
      const stmt = block.slice(i, semi).trim();
      if (stmt.startsWith('@layer')) for (const n of stmt.replace(/^@layer\s*/, '').split(',')) layerRank(n.trim());
      rules.push({ sel: stmt + ';', decls: [], at: true, order: order++ });
      i = semi + 1; continue;
    }
    if (open < 0) { if (block.slice(i).trim()) errors.push(`stray text: "${block.slice(i).trim().slice(0, 30)}"`); break; }
    const head = block.slice(i, open).trim();
    let depth = 1, j = open + 1;
    while (j < block.length && depth) { if (block[j] === '{') depth++; else if (block[j] === '}') depth--; j++; }
    if (depth) { errors.push(`"${head}" is missing a closing }`); break; }
    const body = block.slice(open + 1, j - 1);
    if (/^@(media|container|supports)\b/.test(head)) parse(body, head, layer);
    else if (head.startsWith('@layer')) { const name = head.replace(/^@layer\s*/, ''); layerRank(name); parse(body, media, name); }
    else if (head.startsWith('@')) rules.push({ sel: head, decls: [], at: true, order: order++ });
    else {
      const decls = [];
      for (const d of body.split(';')) {
        if (!d.trim()) continue;
        const c = d.indexOf(':');
        if (c < 0) { errors.push(`in "${head}": "${d.trim()}" needs a colon`); continue; }
        const prop = d.slice(0, c).trim().toLowerCase(); let val = d.slice(c + 1).trim().replace(/\s+/g, ' ');
        if (/[{}]/.test(val) || /\n\s*[a-z-]+\s*:/.test(d.slice(c + 1))) { errors.push(`in "${head}": missing ; after "${prop}"`); val = d.slice(c + 1).trim().split('\n')[0].trim(); }
        const imp = /!important$/i.test(val);
        decls.push({ prop, val: val.replace(/\s*!important$/i, ''), imp });
      }
      for (const sel of head.split(',').map(s => s.trim())) rules.push({ sel, decls, media, layer, spec: spec(sel), order: order++ });
    }
    i = j;
  }
}
parse(src, null, null);
for (const r of rules) {
  if (r.at) { console.log(r.sel); continue; }
  console.log(`${r.layer != null ? `@layer ${r.layer} ` : ''}${r.media ? `${r.media} ` : ''}${r.sel} (${r.spec.join(',')}) { ${r.decls.map(d => `${d.prop}: ${d.val}${d.imp ? ' !important' : ''}`).join('; ')} }`);
}
// Tiny matcher: supports type, .class, #id and descendant/child combinators on a path like "nav.top > a#home.active".
function parsePath(p) { return p.split(/\s+/).filter(x => x !== '>').map(seg => ({ tag: (seg.match(/^[a-z][\w-]*/i) || [''])[0].toLowerCase(), id: (seg.match(/#([\w-]+)/) || [])[1], cls: [...seg.matchAll(/\.([\w-]+)/g)].map(m => m[1]) })); }
function simpleMatch(part, el) {
  const tag = (part.match(/^[a-z][\w-]*/i) || [''])[0].toLowerCase();
  if (tag && tag !== '*' && tag !== el.tag) return false;
  const id = (part.match(/#([\w-]+)/) || [])[1]; if (id && id !== el.id) return false;
  for (const m of part.matchAll(/\.([\w-]+)/g)) if (!el.cls.includes(m[1])) return false;
  if (part.includes(':') || part.includes('[')) return part === ':root' && el.tag === 'html';
  return true;
}
function matches(sel, path) {
  const toks = sel.split(/\s*(>)\s*|\s+/).filter(Boolean);
  let pi = path.length - 1; let ti = toks.length - 1;
  if (!simpleMatch(toks[ti], path[pi])) return false;
  ti--; pi--;
  while (ti >= 0) {
    if (toks[ti] === '>') { ti--; if (pi < 0 || !simpleMatch(toks[ti], path[pi])) return false; ti--; pi--; continue; }
    while (pi >= 0 && !simpleMatch(toks[ti], path[pi])) pi--;
    if (pi < 0) return false;
    ti--; pi--;
  }
  return true;
}
function greater(a, b) { for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] > b[i]; return false; }
for (const t of tests) {
  const path = parsePath(t); const win = {};
  for (const r of rules) {
    if (r.at || r.media) continue;
    if (!matches(r.sel, path)) continue;
    for (const d of r.decls) {
      const key = [d.imp ? 1 : 0, layerRank(r.layer), ...r.spec, r.order];
      const cur = win[d.prop];
      if (!cur || greater(key, cur.key)) win[d.prop] = { val: d.val, key };
    }
  }
  const vars = {};
  for (const r of rules) if (r.sel === ':root' && !r.media) for (const d of r.decls) if (d.prop.startsWith('--')) vars[d.prop] = d.val;
  for (const p of Object.keys(win)) if (p.startsWith('--')) vars[p] = win[p].val;
  const resolve = v => { for (let k = 0; k < 5 && /var\(/.test(v); k++) v = v.replace(/var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*))?\)/g, (m, n, fb) => vars[n] ?? (fb ?? m).trim()); return v; };
  console.log(`\n${t} ->`);
  for (const p of Object.keys(win).sort()) if (!p.startsWith('--')) console.log(`  ${p}: ${resolve(win[p].val)}`);
}
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
