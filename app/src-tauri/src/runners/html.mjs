// MURAYON Academy HTML runner: reads an .html file (plus any CSS it links) and prints the page as
// an outline, one line per meaningful element, e.g. `h1: Welcome` or `a: Docs -> /docs`.
// Structural mistakes (unclosed or mismatched tags) are reported as errors.
import { readFileSync } from 'node:fs';
const src = readFileSync(process.argv[2] || 'index.html', 'utf8');
const VOID = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr']);
const OPTIONAL = new Set(['li', 'p', 'td', 'th', 'tr', 'option', 'dt', 'dd']);
const TEXT = new Set(['title', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'li', 'button', 'label', 'th', 'td', 'figcaption', 'caption', 'option', 'legend', 'summary', 'dt', 'dd', 'blockquote', 'pre']);
const attrs = s => { const o = {}; for (const m of s.matchAll(/([a-zA-Z_:][-\w:.]*)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g)) o[m[1].toLowerCase()] = m[2] ?? m[3] ?? m[4] ?? ''; return o; };
const decode = s => s.replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&copy;/g, '©').replace(/&amp;/g, '&');
const out = []; const errors = []; const warnings = []; const stack = [];
let line = 1;
const re = /<!--[\s\S]*?-->|<!doctype[^>]*>|<\/?([a-zA-Z][\w-]*)([^>]*)>|[^<]+/gi;
let m;
const top = () => stack[stack.length - 1];
function text(t) { for (let i = stack.length - 1; i >= 0; i--) if (stack[i].collect) { stack[i].text += t; } }
function close(el) {
  if (el.linkTo !== undefined) text(` (-> ${el.linkTo})`);
  if (el.collect) { const t = decode(el.text.replace(/\s+/g, ' ').trim()); out[el.slot] = `${'  '.repeat(el.depth)}${el.tag}: ${t}${el.suffix}`; }
}
while ((m = re.exec(src))) {
  const tok = m[0];
  if (tok.startsWith('<!--') || /^<!doctype/i.test(tok)) { line += (tok.match(/\n/g) || []).length; continue; }
  if (!m[1]) { line += (tok.match(/\n/g) || []).length; if (stack.some(e => e.tag === 'script' || e.tag === 'style')) continue; text(tok); continue; }
  const tag = m[1].toLowerCase(); const isEnd = tok[1] === '/'; const a = attrs(m[2] || '');
  line += (tok.match(/\n/g) || []).length;
  if (isEnd) {
    while (top() && top().tag !== tag && OPTIONAL.has(top().tag)) close(stack.pop());
    if (!top() || top().tag !== tag) { errors.push(`line ${line}: </${tag}> does not match ${top() ? `<${top().tag}>` : 'any open tag'}`); continue; }
    close(stack.pop());
    continue;
  }
  if (OPTIONAL.has(tag) && top() && top().tag === tag) close(stack.pop());
  const depth = stack.filter(e => ['ul', 'ol', 'nav', 'section', 'article', 'header', 'footer', 'main', 'form', 'table', 'aside', 'fieldset', 'figure', 'details'].includes(e.tag)).length;
  const pad = '  '.repeat(depth);
  if (tag === 'img') { out.push(`${pad}img: ${a.alt === undefined ? '(missing alt!)' : a.alt}`); continue; }
  if (tag === 'input') { out.push(`${pad}input: ${a.type || 'text'}${a.name ? ' ' + a.name : ''}${'required' in a ? ' (required)' : ''}`); continue; }
  if (tag === 'link' && a.rel === 'stylesheet') { out.push(`${pad}stylesheet: ${a.href}`); continue; }
  if (tag === 'meta' && a.name) { out.push(`${pad}meta: ${a.name} = ${a.content}`); continue; }
  if (VOID.has(tag) || tok.endsWith('/>')) continue;
  const el = { tag, depth, text: '', collect: false, suffix: '' };
  if (tag === 'a' && stack.some(e => e.collect)) el.linkTo = a.href ?? '(no href)';
  if (TEXT.has(tag) || tag === 'a' && !stack.some(e => e.collect)) { el.collect = true; el.slot = out.length; out.push(''); if (tag === 'a') el.suffix = ` -> ${a.href ?? '(no href)'}`; }
  else if (['ul', 'ol', 'nav', 'section', 'article', 'header', 'footer', 'main', 'form', 'table', 'aside', 'fieldset', 'figure', 'details'].includes(tag)) out.push(`${pad}${tag}${a.id ? '#' + a.id : ''}${a.class ? '.' + a.class.trim().split(/\s+/).join('.') : ''}${tag === 'form' && a.action ? ' -> ' + a.action : ''}`);
  stack.push(el);
}
while (stack.length) { const e = stack.pop(); if (OPTIONAL.has(e.tag) || ['html', 'head', 'body'].includes(e.tag)) close(e); else { warnings.push(`warning: <${e.tag}> is never closed`); close(e); } }
console.log(out.filter(Boolean).join('\n'));
if (warnings.length) console.error(warnings.join('\n'));
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
