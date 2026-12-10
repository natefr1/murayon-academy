// Usage: npm run bump -- 0.2.1   (sets the version everywhere it lives)
import fs from 'node:fs';
const v = process.argv[2];
if (!/^\d+\.\d+\.\d+(-[\w.]+)?$/.test(v ?? '')) { console.error('usage: npm run bump -- X.Y.Z'); process.exit(1); }
const json = (p, f) => { const j = JSON.parse(fs.readFileSync(p, 'utf8')); f(j); fs.writeFileSync(p, JSON.stringify(j, null, 2) + '\n'); };
json('package.json', j => { j.version = v; });
json('app/package.json', j => { j.version = v; });
json('app/src-tauri/tauri.conf.json', j => { j.version = v; });
const cargo = 'app/src-tauri/Cargo.toml';
fs.writeFileSync(cargo, fs.readFileSync(cargo, 'utf8').replace(/^version = ".*"$/m, `version = "${v}"`));
console.log('version', v);
