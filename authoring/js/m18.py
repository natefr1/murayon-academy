# JavaScript Module 18: production web applications.
MOD[0] = 'js-m18'

CONCEPTS.update({
    'js.a11y': 'accessibility checks',
    'js.structured-log': 'structured logging',
    'js.monitoring': 'health checks and error monitoring',
    'js.deploy': 'builds and deployment',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Accessibility', 15, ['js.a11y'], [
    teach('Usable by everyone', '''
        Many people use screen readers, keyboards, or zoom. Basics that matter most:

        - Every `<img>` needs `alt` text.
        - Every form input needs a `<label>`.
        - Buttons must be real `<button>`s (keyboard-focusable), with visible text or `aria-label`.
        - Enough colour contrast.

        Automated checkers (axe, Lighthouse) find many issues; you can write simple ones yourself.
    '''),
    read('Finding images without alt', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<img src="a.png" alt="RX-7 at the track"><img src="b.png">`).window.document;', ''),
        line('const missing = [...document.querySelectorAll("img")].filter((i) => !i.hasAttribute("alt"));', ''),
        line('console.log(missing.length);', '', ('What shows?', ['`1`', '`2`'], 0, '')),
    ], output='1'),
    teach('Labels', '''
        Connect a label to its input with `for` and `id`:

        ```html
        <label for="secs">Lap time</label>
        <input id="secs">
        ```

        Screen readers announce "Lap time, edit text". Without it, users hear only "edit text".
    '''),
    read('Inputs without labels', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<label for="a">Name</label><input id="a"><input id="b">`).window.document;', ''),
        line('const unlabeled = [...document.querySelectorAll("input")].filter((i) => !document.querySelector(`label[for="${i.id}"]`));', ''),
        line('console.log(unlabeled.map((i) => i.id));', '', ('What shows?', ["`[ 'b' ]`", '`[]`'], 0, '')),
    ], output="[ 'b' ]"),
    quiz(
        ('What must every img have?', ['A title', 'Alt text'], 1, ''),
        ('Why real <button> elements?', ['Styling', 'They work with keyboards and screen readers'], 1, ''),
    ),
    typealong('Mini accessibility audit', '''
        ```
        img without alt: logo.png
        input without label: secs
        button without text: (icon)
        3 issues
        ```
    ''', ['js.a11y', 'js.dom-select', 'js.for-of', 'js.array-change', 'js.if', 'js.const', 'js.template', 'js.log'], [
        walk('Load the page `<img src="logo.png"><label for="d">Driver</label><input id="d"><input id="secs"><button aria-label="Save"></button><button></button>` in jsdom; make `issues = []`', '', '',
             'const { JSDOM } = require("jsdom");\nconst document = new JSDOM(`<img src="logo.png"><label for="d">Driver</label><input id="d"><input id="secs"><button aria-label="Save"></button><button></button>`).window.document;\nconst issues = [];', '',
             [probe('page', 'document.querySelectorAll("button").length', '2', 'Load the page.')]),
        walk('Collect: imgs without alt (`img without alt: <src>`), inputs without a label (`input without label: <id>`), buttons with no text and no aria-label (`button without text: (icon)`)', '', '',
             'for (const img of document.querySelectorAll("img")) {\n  if (!img.hasAttribute("alt")) issues.push(`img without alt: ${img.getAttribute("src")}`);\n}\nfor (const input of document.querySelectorAll("input")) {\n  if (!document.querySelector(`label[for="${input.id}"]`)) issues.push(`input without label: ${input.id}`);\n}\nfor (const b of document.querySelectorAll("button")) {\n  if (!b.textContent.trim() && !b.hasAttribute("aria-label")) issues.push("button without text: (icon)");\n}', '',
             [probe('issues', 'issues.length', '3', 'Collect the three kinds of issue.')]),
        walk('Log each issue, then the count', '', '', 'for (const i of issues) console.log(i);\nconsole.log(`${issues.length} issues`);', '',
             [out('audit', 'img without alt: logo.png\ninput without label: secs\nbutton without text: (icon)\n3 issues')]),
    ]),
    assignment('Alt text check', '''
        Load `<img src="a.png" alt=""><img src="b.png" alt="Track map"><img src="c.png">` in jsdom. Log the `src` of every image with **no** `alt` attribute (empty `alt=""` is allowed for decorative images).
    ''', ['Shows `c.png`'],
        'const { JSDOM } = require("jsdom");\nconst document = new JSDOM(`<img src="a.png" alt=""><img src="b.png" alt="Track map"><img src="c.png">`).window.document;\nfor (const img of document.querySelectorAll("img")) {\n  if (!img.hasAttribute("alt")) console.log(img.getAttribute("src"));\n}',
        ['js.a11y', 'js.dom-select', 'js.for-of', 'js.if', 'js.log'], [out('Shows `c.png`', 'c.png')], ['hasAttribute, not the value.']),
], [('Two most common accessibility fixes?', 'Alt text on images; labels on inputs.')], ('jsdom',))

# ---------------------------------------------------------------- 2
lesson(2, 'Structured logging', 12, ['js.structured-log'], [
    teach('Logs machines can search', '''
        In production, logs go to services that search and alert on them. Log **JSON objects** with a level, message and fields instead of free text:

        ```js
        log("info", "lap saved", { driver: "Ava", secs: 58 });
        // {"level":"info","msg":"lap saved","driver":"Ava","secs":58}
        ```

        Then "show all errors for driver Ava" is one query. Libraries: **pino**, **winston**.
    '''),
    read('A JSON logger', [
        line('const log = (level, msg, fields = {}) => console.log(JSON.stringify({ level, msg, ...fields }));', ''),
        line('log("warn", "slow lap", { secs: 64 });', '', ('Is the output valid JSON?', ['Yes', 'No'], 0, '')),
    ], output='{"level":"warn","msg":"slow lap","secs":64}'),
    teach('Levels and secrets', '''
        Filter by level (`debug` < `info` < `warn` < `error`), set from config. **Never log secrets**: passwords, tokens, full card numbers. Redact sensitive fields before logging.
    '''),
    read('Redaction', [
        line('const redact = (o) => ({ ...o, ...(o.password ? { password: "[redacted]" } : {}) });', ''),
        line('console.log(JSON.stringify(redact({ user: "ava", password: "rotary" })));', '', ('Is the password visible?', ['No', 'Yes'], 0, '')),
    ], output='{"user":"ava","password":"[redacted]"}'),
    quiz(
        ('Why JSON logs?', ['Prettier', 'Searchable and filterable by machines'], 1, ''),
        ('Should tokens appear in logs?', ['Yes', 'Never'], 1, ''),
    ),
    typealong('Logger with levels', '''
        ```
        {"level":"info","msg":"server started","port":8080}
        {"level":"error","msg":"db down","retry":true}
        ```
    ''', ['js.structured-log', 'js.object', 'js.function', 'js.if', 'js.default', 'js.const', 'js.log'], [
        walk('Write `createLogger(minLevel)` returning `log(level, msg, fields = {})` that only prints levels at or above `minLevel` (order: debug, info, warn, error) as JSON', '', '',
             'const LEVELS = ["debug", "info", "warn", "error"];\nfunction createLogger(minLevel) {\n  return (level, msg, fields = {}) => {\n    if (LEVELS.indexOf(level) < LEVELS.indexOf(minLevel)) return;\n    console.log(JSON.stringify({ level, msg, ...fields }));\n  };\n}', '',
             [pattern('logger', r'function\s+createLogger\s*\(\s*minLevel\s*\)', 'Write createLogger.')]),
        walk('Make an `info` logger; log debug `cache miss`, info `server started` (port 8080), error `db down` (retry true)', '', '',
             'const log = createLogger("info");\nlog("debug", "cache miss");\nlog("info", "server started", { port: 8080 });\nlog("error", "db down", { retry: true });', '',
             [out('logs', '{"level":"info","msg":"server started","port":8080}\n{"level":"error","msg":"db down","retry":true}')]),
    ]),
    assignment('Warn-level logger', '''
        With the same `createLogger`, make a `"warn"` logger and log info `boot`, warn `low fuel` (`{ litres: 5 }`), and error `crash`.
    ''', ['Shows the warn and error lines'],
        'const LEVELS = ["debug", "info", "warn", "error"];\nfunction createLogger(minLevel) {\n  return (level, msg, fields = {}) => {\n    if (LEVELS.indexOf(level) < LEVELS.indexOf(minLevel)) return;\n    console.log(JSON.stringify({ level, msg, ...fields }));\n  };\n}\nconst log = createLogger("warn");\nlog("info", "boot");\nlog("warn", "low fuel", { litres: 5 });\nlog("error", "crash");',
        ['js.structured-log', 'js.object', 'js.function', 'js.if', 'js.default', 'js.const', 'js.log'],
        [out('Shows the warn and error lines', '{"level":"warn","msg":"low fuel","litres":5}\n{"level":"error","msg":"crash"}')], ['info is below warn.']),
], [('What makes logs useful in production?', 'Structured JSON with levels, and no secrets.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Health checks and monitoring', 15, ['js.monitoring'], [
    teach('Know when it breaks', '''
        Production apps expose `GET /health` for load balancers and uptime monitors, and report errors to a service (Sentry, etc.).

        A good health check tests real dependencies (database, cache) quickly, and returns **503** when something's wrong, so traffic is routed away.
    '''),
    read('Health with dependencies', [
        line('const checks = { db: async () => true, cache: async () => { throw new Error("timeout"); } };', ''),
        line('const results = {};', ''),
        line('for (const [name, fn] of Object.entries(checks)) { try { await fn(); results[name] = "ok"; } catch (e) { results[name] = e.message; } }', ''),
        line('const healthy = Object.values(results).every((v) => v === "ok");', ''),
        line('console.log(healthy ? 200 : 503, results);', '', ('Status?', ['`503`', '`200`'], 0, '')),
    ], output="503 { db: 'ok', cache: 'timeout' }"),
    teach('Catching unexpected errors', '''
        Last-resort handlers record crashes you didn't anticipate:

        ```js
        process.on("unhandledRejection", (e) => report(e));
        window.addEventListener("error", (e) => report(e.error));
        ```

        Report with context (route, user id, version) so you can reproduce.
    '''),
    read('Error reporter', [
        line('const reported = [];', ''),
        line('const report = (e, ctx) => reported.push({ msg: e.message, ...ctx });', ''),
        line('try { JSON.parse("{"); } catch (e) { report(e, { route: "/import", version: "0.3.0" }); }', ''),
        line('console.log(reported[0].route, reported.length);', '', ('What shows?', ['`/import 1`', '`undefined 0`'], 0, '')),
    ], output='/import 1'),
    quiz(
        ('What should /health return when the DB is down?', ['200', '503'], 1, ''),
        ('What context should error reports include?', ['Nothing', 'Route, version, user id'], 1, ''),
    ),
    typealong('Health endpoint', '''
        ```
        200 {"status":"ok","checks":{"db":"ok","disk":"ok"}}
        503 {"status":"degraded","checks":{"db":"ok","disk":"disk full"}}
        ```
    ''', ['js.monitoring', 'js.http-server', 'js.fetch', 'js.async-errors', 'js.object-update', 'js.reduce', 'js.async', 'js.const', 'js.log'], [
        walk('Import `http`; `let diskFull = false`; `checks = { db: async () => {}, disk: async () => { if (diskFull) throw new Error("disk full"); } }`; write `async function health()` returning `{ status, checks }` with `ok`/`degraded`', '', '',
             'import http from "node:http";\nlet diskFull = false;\nconst checks = {\n  db: async () => {},\n  disk: async () => {\n    if (diskFull) throw new Error("disk full");\n  },\n};\nasync function health() {\n  const results = {};\n  for (const [name, fn] of Object.entries(checks)) {\n    try {\n      await fn();\n      results[name] = "ok";\n    } catch (e) {\n      results[name] = e.message;\n    }\n  }\n  const ok = Object.values(results).every((v) => v === "ok");\n  return { status: ok ? "ok" : "degraded", checks: results };\n}', '',
             [pattern('health', r'async\s+function\s+health\s*\(\s*\)', 'Write health.'), runs()]),
        walk('Serve `/health` (200 or 503 with the JSON) on port 0; fetch it, set `diskFull = true`, fetch again; log status and text each time; close', '', '',
             'const server = http.createServer(async (req, res) => {\n  const h = await health();\n  res.writeHead(h.status === "ok" ? 200 : 503, { "Content-Type": "application/json" });\n  res.end(JSON.stringify(h));\n});\nserver.listen(0);\nawait new Promise((r) => server.once("listening", r));\nconst url = `http://127.0.0.1:${server.address().port}/health`;\nfor (const full of [false, true]) {\n  diskFull = full;\n  const r = await fetch(url);\n  console.log(r.status, await r.text());\n}\nserver.close();', '',
             [out('health', '200 {"status":"ok","checks":{"db":"ok","disk":"ok"}}\n503 {"status":"degraded","checks":{"db":"ok","disk":"disk full"}}')]),
    ]),
    assignment('Health summary', '''
        Write `async function health(checks)` returning `{ status: "ok" | "degraded", checks: results }` as in the walkthrough. Log `JSON.stringify(await health({ api: async () => {}, queue: async () => { throw new Error("backlog"); } }))`.
    ''', ['Shows the degraded summary'],
        'async function health(checks) {\n  const results = {};\n  for (const [name, fn] of Object.entries(checks)) {\n    try {\n      await fn();\n      results[name] = "ok";\n    } catch (e) {\n      results[name] = e.message;\n    }\n  }\n  const ok = Object.values(results).every((v) => v === "ok");\n  return { status: ok ? "ok" : "degraded", checks: results };\n}\nconsole.log(JSON.stringify(await health({ api: async () => {}, queue: async () => { throw new Error("backlog"); } })));',
        ['js.monitoring', 'js.async-errors', 'js.object-update', 'js.async', 'js.log'],
        [out('Shows the degraded summary', '{"status":"degraded","checks":{"api":"ok","queue":"backlog"}}')], ['Same loop as the walkthrough.']),
], [('Purpose of /health?', 'Let load balancers and monitors know if the app and its dependencies work.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Build and deploy', 15, ['js.deploy'], [
    teach('From code to users', '''
        A typical web app pipeline:

        1. `npm ci`: install exact locked versions.
        2. `npm test`: run the tests.
        3. `npm run build`: bundle and minify (Vite → `dist/`).
        4. Deploy `dist/` to a static host (Vercel, Netlify, Cloudflare) or a container for a Node server.

        CI (GitHub Actions) runs this on every push, the same way this Academy is built.
    '''),
    read('A CI workflow (YAML)', [
        line('on: push', 'Run on every push.'),
        line('jobs: { test: { runs-on: ubuntu-latest, steps: [checkout, setup-node, "npm ci", "npm test", "npm run build"] } }', 'Simplified: real files list steps on separate lines.'),
    ], intro='Read along: CI configuration.'),
    teach('Environment-specific config', '''
        Builds read config from environment variables at build time (Vite exposes `import.meta.env.VITE_API_URL`). Keep **secrets on the server**: anything in a front-end bundle is public.

        Version every release and keep a changelog; roll back by redeploying the previous build.
    '''),
    read('Generating build metadata', [
        line('const build = { version: "0.3.0", commit: "abc1234", builtAt: "2026-12-12" };', ''),
        line('console.log(`v${build.version} (${build.commit})`);', 'Show this in the app footer and in error reports.', ('What shows?', ['`v0.3.0 (abc1234)`', '`0.3.0`'], 0, '')),
    ], output='v0.3.0 (abc1234)'),
    quiz(
        ('Why `npm ci` in CI instead of `npm install`?', ['Faster typing', 'Installs exactly the locked versions'], 1, ''),
        ('Are values in a front-end bundle secret?', ['Yes', 'No: anyone can read them'], 1, ''),
    ),
    typealong('Release checklist script', '''
        ```
        ✓ tests passed
        ✓ build size 142 KB (limit 200 KB)
        ✓ no secrets in bundle
        ready to deploy v1.4.0
        ```
    ''', ['js.deploy', 'js.function', 'js.if', 'js.for-of', 'js.object', 'js.const', 'js.template', 'js.log'], [
        walk('Store `release = { version: "1.4.0", testsPassed: true, bundleBytes: 145_000, bundleText: "const api = \\"https://api.murayon.com\\";" }`', '', '',
             'const release = { version: "1.4.0", testsPassed: true, bundleBytes: 145_000, bundleText: "const api = \\"https://api.murayon.com\\";" };', '',
             [probe('release', 'release.version', '"1.4.0"', 'Create the release object.')]),
        walk('Write `checks` as `[label, passed]` pairs: tests passed; build size in KB vs 200 KB limit; no `sk_live` or `PRIVATE_KEY` in the bundle text', '', '',
             'const kb = Math.round(release.bundleBytes / 1024);\nconst checks = [\n  ["tests passed", release.testsPassed],\n  [`build size ${kb} KB (limit 200 KB)`, kb <= 200],\n  ["no secrets in bundle", !/sk_live|PRIVATE_KEY/.test(release.bundleText)],\n];', '',
             [probe('checks', 'checks.every(([, ok]) => ok)', 'true', 'Build the checks.')]),
        walk('Log each check with ✓ or ✗; then `ready to deploy v...` if all passed, else `blocked`', '', '',
             'for (const [label, ok] of checks) console.log(`${ok ? "✓" : "✗"} ${label}`);\nconsole.log(checks.every(([, ok]) => ok) ? `ready to deploy v${release.version}` : "blocked");', '',
             [out('checklist', '✓ tests passed\n✓ build size 142 KB (limit 200 KB)\n✓ no secrets in bundle\nready to deploy v1.4.0')]),
    ]),
    assignment('Blocked release', '''
        Same checklist for `{ version: "1.5.0", testsPassed: false, bundleBytes: 300_000, bundleText: "ok" }`. Log each check and the final line.
    ''', ['Shows the failed checks and `blocked`'],
        'const release = { version: "1.5.0", testsPassed: false, bundleBytes: 300_000, bundleText: "ok" };\nconst kb = Math.round(release.bundleBytes / 1024);\nconst checks = [\n  ["tests passed", release.testsPassed],\n  [`build size ${kb} KB (limit 200 KB)`, kb <= 200],\n  ["no secrets in bundle", !/sk_live|PRIVATE_KEY/.test(release.bundleText)],\n];\nfor (const [label, ok] of checks) console.log(`${ok ? "✓" : "✗"} ${label}`);\nconsole.log(checks.every(([, ok]) => ok) ? `ready to deploy v${release.version}` : "blocked");',
        ['js.deploy', 'js.for-of', 'js.object', 'js.const', 'js.template', 'js.log'],
        [out('Shows the failed checks and `blocked`', '✗ tests passed\n✗ build size 293 KB (limit 200 KB)\n✓ no secrets in bundle\nblocked')], ['Same code, different data.']),
], [('Typical web deploy pipeline?', 'npm ci → test → build → deploy, run by CI on every push.')])
