#!/usr/bin/env node
// Sets the Academy version: node scripts/bump.mjs 0.2.0
// The Electron app's version is what OTA updates compare against, so bump before each release.
import fs from 'node:fs';
const v = process.argv[2];
if (!/^\d+\.\d+\.\d+(-[0-9A-Za-z.]+)?$/.test(v ?? '')) { console.error('usage: bump.mjs <semver>'); process.exit(1); }
for (const f of ['package.json', 'packages/murayon-academy/package.json', 'applications/academy/package.json']) {
    const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    j.version = v;
    fs.writeFileSync(f, JSON.stringify(j, null, 2) + '\n');
    console.log(`${f} -> ${v}`);
}
console.log('Now run npm install to refresh package-lock.json.');
