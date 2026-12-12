# JavaScript Module 16: web security.
MOD[0] = 'js-m16'

CONCEPTS.update({
    'js.xss': 'XSS and escaping output',
    'js.csrf': 'CSRF and tokens',
    'js.injection': 'injection and path traversal',
    'js.cookies': 'secure cookies',
    'js.sec-headers': 'security headers and CSP',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Cross-site scripting (XSS)', 15, ['js.xss'], [
    teach('User text must never become code', '''
        **XSS** happens when user input is inserted into a page as HTML. A comment like `<img src=x onerror="steal()">` would then **run** in every visitor's browser.

        Defences:

        - Use `textContent`, never `innerHTML`, for user data.
        - When building HTML strings, **escape** `& < > " '`.
    '''),
    read('Escaping', [
        line('const escapeHtml = (s) => s.replace(/[&<>"\']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", \'"\': "&quot;", "\'": "&#39;" })[c]);', 'Each dangerous character becomes a harmless entity.'),
        line('console.log(escapeHtml(\'<img src=x onerror="steal()">\'));', '', ('Is the output safe to show as HTML?', ['Yes', 'No'], 0, 'No real tags remain.')),
    ], output='&lt;img src=x onerror=&quot;steal()&quot;&gt;'),
    teach('textContent vs innerHTML', '''
        `el.textContent = input` treats the input as text, always. `el.innerHTML = input` parses it as HTML, which is dangerous with user data.

        Frameworks like React escape by default; their escape hatch (`dangerouslySetInnerHTML`) is named to scare you.
    '''),
    read('Seeing the difference', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM("<p id=a></p><p id=b></p>").window.document;', ''),
        line('const evil = "<b>hi</b>";', ''),
        line('document.querySelector("#a").textContent = evil;', ''),
        line('document.querySelector("#b").innerHTML = evil;', ''),
        line('console.log(document.querySelectorAll("b").length);', 'Only innerHTML created a real element.', ('What shows?', ['`1`', '`2`'], 0, '')),
    ], output='1'),
    quiz(
        ('Safe way to show a user comment?', ['innerHTML', 'textContent'], 1, ''),
        ('What does escaping `<` give?', ['`&lt;`', '`<`'], 0, ''),
    ),
    typealong('Safe comments', '''
        ```
        <li>Nice lap!</li><li>&lt;script&gt;steal()&lt;/script&gt;</li>
        0
        ```
    ''', ['js.xss', 'js.dom-create', 'js.for-of', 'js.const', 'js.log'], [
        walk('Set up jsdom with `<ul id="c"></ul>`; for each comment in `["Nice lap!", "<script>steal()</script>"]` append an `li` using `textContent`', '', '',
             'const { JSDOM } = require("jsdom");\nconst document = new JSDOM(`<ul id="c"></ul>`).window.document;\nconst list = document.querySelector("#c");\nfor (const text of ["Nice lap!", "<script>steal()</script>"]) {\n  const li = document.createElement("li");\n  li.textContent = text;\n  list.append(li);\n}', '',
             [pattern('textContent', r'li\.textContent\s*=\s*text', 'Use textContent.'), runs()],
             [mistake(r'innerHTML', 'innerHTML would run the script. Use textContent.')]),
        walk('Log `list.innerHTML` and the number of `script` elements in the document', '', '', 'console.log(list.innerHTML);\nconsole.log(document.querySelectorAll("script").length);', '',
             [out('safe', '<li>Nice lap!</li><li>&lt;script&gt;steal()&lt;/script&gt;</li>\n0')]),
    ]),
    assignment('Escape helper', '''
        Write `escapeHtml(s)` replacing `& < > " '` with entities. Log `` `<p>${escapeHtml(name)}</p>` `` for `name = '<b onclick="x()">Ava</b>'`.
    ''', ['Shows the escaped paragraph'],
        'const escapeHtml = (s) => s.replace(/[&<>"\']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", \'"\': "&quot;", "\'": "&#39;" })[c]);\nconst name = \'<b onclick="x()">Ava</b>\';\nconsole.log(`<p>${escapeHtml(name)}</p>`);',
        ['js.xss', 'js.arrow', 'js.template', 'js.const', 'js.log'],
        [out('Shows the escaped paragraph', '<p>&lt;b onclick=&quot;x()&quot;&gt;Ava&lt;/b&gt;</p>')], ['Copy the escape function from the read-along.']),
], [('How do you prevent XSS?', 'Treat user data as text: textContent or escaping.')], ('jsdom',))

# ---------------------------------------------------------------- 2
lesson(2, 'CSRF', 12, ['js.csrf'], [
    teach('Forged requests', '''
        If your site trusts a login **cookie**, another site could secretly submit a form to yours, and the browser attaches the cookie. That's **Cross-Site Request Forgery**.

        Defences:

        - `SameSite=Lax` (or `Strict`) cookies: not sent on cross-site POSTs.
        - A secret **CSRF token** in each form that the attacker can't know.
    '''),
    read('Token check', [
        line('import { randomBytes, timingSafeEqual } from "node:crypto";', ''),
        line('const sessionToken = randomBytes(16).toString("hex");', 'Stored with the session, put in the form.'),
        line('const valid = (sent) => sent.length === sessionToken.length && timingSafeEqual(Buffer.from(sent), Buffer.from(sessionToken));', ''),
        line('console.log(valid(sessionToken), valid("x".repeat(32)));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    teach('Safe methods', '''
        Keep **GET requests read-only**. Anything that changes data uses POST/PUT/DELETE and checks the CSRF token (or relies on SameSite cookies plus checking the `Origin` header).
    '''),
    read('Origin check', [
        line('const allowed = new Set(["https://garage.murayon.com"]);', ''),
        line('const okOrigin = (o) => allowed.has(o);', ''),
        line('console.log(okOrigin("https://garage.murayon.com"), okOrigin("https://evil.example"));', '', ('What shows?', ['`true false`', '`false false`'], 0, '')),
    ], output='true false'),
    quiz(
        ('What does CSRF abuse?', ['Weak passwords', 'Cookies being sent automatically'], 1, ''),
        ('Should GET requests change data?', ['Yes', 'No'], 1, ''),
    ),
    typealong('Protected form handler', '''
        ```
        saved
        403 bad token
        403 bad origin
        ```
    ''', ['js.csrf', 'js.function', 'js.if', 'js.map-set', 'js.const', 'js.log'], [
        walk('Import `randomBytes`, `timingSafeEqual`; create `token`; write `checkToken(sent)` and an `allowed` Set with `https://garage.murayon.com`', '', '',
             'import { randomBytes, timingSafeEqual } from "node:crypto";\nconst token = randomBytes(16).toString("hex");\nconst checkToken = (sent) => typeof sent === "string" && sent.length === token.length && timingSafeEqual(Buffer.from(sent), Buffer.from(token));\nconst allowed = new Set(["https://garage.murayon.com"]);', '',
             [pattern('token', r'timingSafeEqual\(', 'Compare tokens safely.'), runs()]),
        walk('Write `handlePost({ origin, csrf })`: 403 `bad origin` if not allowed, 403 `bad token` if the token fails, else `saved`; log three calls', '', '',
             'function handlePost({ origin, csrf }) {\n  if (!allowed.has(origin)) return "403 bad origin";\n  if (!checkToken(csrf)) return "403 bad token";\n  return "saved";\n}\nconsole.log(handlePost({ origin: "https://garage.murayon.com", csrf: token }));\nconsole.log(handlePost({ origin: "https://garage.murayon.com", csrf: "guess" }));\nconsole.log(handlePost({ origin: "https://evil.example", csrf: token }));', '',
             [out('checks', 'saved\n403 bad token\n403 bad origin')]),
    ]),
    assignment('Token validator', '''
        Create a random hex `token`. Write `checkToken(sent)` (same length + `timingSafeEqual`). Log `checkToken(token)` and `checkToken("nope")`.
    ''', ['Shows `true` then `false`'],
        'import { randomBytes, timingSafeEqual } from "node:crypto";\nconst token = randomBytes(16).toString("hex");\nconst checkToken = (sent) => typeof sent === "string" && sent.length === token.length && timingSafeEqual(Buffer.from(sent), Buffer.from(token));\nconsole.log(checkToken(token));\nconsole.log(checkToken("nope"));',
        ['js.csrf', 'js.arrow', 'js.const', 'js.log'], [out('Shows `true` then `false`', 'true\nfalse')], ['Check the length first: timingSafeEqual needs equal lengths.']),
], [('Two CSRF defences?', 'SameSite cookies and per-session tokens (plus Origin checks).')])

# ---------------------------------------------------------------- 3
lesson(3, 'Injection and path traversal', 15, ['js.injection'], [
    teach('Data must stay data', '''
        **Injection** happens when input is glued into a command:

        - SQL: `"SELECT * FROM users WHERE name = '" + name + "'"` with `name = "' OR 1=1 --"` returns everyone.
        - Shell: `exec("convert " + file)` with `file = "a.png; rm -rf ~"`.

        Fix: **parameters**, never string building. `db.prepare("... WHERE name = ?").get(name)`.
    '''),
    read('Why gluing breaks', [
        line('const name = "\' OR 1=1 --";', ''),
        line('const sql = "SELECT * FROM users WHERE name = \'" + name + "\'";', ''),
        line('console.log(sql);', 'The input changed the query\'s meaning.', ('Does this query filter by name?', ['No: OR 1=1 matches every row', 'Yes'], 0, '')),
    ], output="SELECT * FROM users WHERE name = '' OR 1=1 --'"),
    teach('Path traversal', '''
        A download route like `/files?name=../../etc/passwd` can escape your folder. Resolve the path, then check it's still inside the allowed folder:

        ```js
        const full = path.resolve(base, name);
        if (!full.startsWith(base + path.sep)) throw new Error("forbidden");
        ```
    '''),
    read('Resolving', [
        line('import path from "node:path";', ''),
        line('const base = path.resolve("uploads");', ''),
        line('const safe = (n) => path.resolve(base, n).startsWith(base + path.sep);', ''),
        line('console.log(safe("lap.csv"), safe("../secrets.txt"));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    quiz(
        ('How do you stop SQL injection?', ['Escaping quotes by hand', 'Parameterised queries'], 1, ''),
        ('What does `../` in a file name try to do?', ['Go up out of the folder', 'Nothing'], 0, ''),
    ),
    typealong('Safe file server', '''
        ```
        ok uploads/laps.csv
        forbidden
        forbidden
        ```
    ''', ['js.injection', 'js.path', 'js.function', 'js.if', 'js.for-of', 'js.const', 'js.template', 'js.log'], [
        walk('Import `path`; set `base = path.resolve("uploads")`; write `safePath(name)` that throws `new Error("forbidden")` if the resolved path escapes `base`, else returns it', '', '',
             'import path from "node:path";\nconst base = path.resolve("uploads");\nfunction safePath(name) {\n  const full = path.resolve(base, name);\n  if (!full.startsWith(base + path.sep)) throw new Error("forbidden");\n  return full;\n}', '',
             [pattern('safePath', r'startsWith\(\s*base\s*\+\s*path\.sep\s*\)', 'Check the resolved path stays inside base.'), runs()]),
        walk('For `["laps.csv", "../secrets.txt", "/etc/passwd"]`, log `` `ok uploads/${name}` `` or the error message', '', '',
             'for (const name of ["laps.csv", "../secrets.txt", "/etc/passwd"]) {\n  try {\n    safePath(name);\n    console.log(`ok uploads/${name}`);\n  } catch (e) {\n    console.log(e.message);\n  }\n}', '',
             [out('checks', 'ok uploads/laps.csv\nforbidden\nforbidden')]),
    ]),
    assignment('Allow-list sort', '''
        Sorting by a user-chosen column is a classic injection spot. Write `orderBy(col)` returning `` `ORDER BY ${col}` `` only if `col` is in the Set `["secs", "driver"]`, else throwing `new Error("bad column")`. Log `orderBy("secs")`, then the error for `"secs; DROP TABLE laps"`.
    ''', ['Shows `ORDER BY secs` then `bad column`'],
        'const columns = new Set(["secs", "driver"]);\nfunction orderBy(col) {\n  if (!columns.has(col)) throw new Error("bad column");\n  return `ORDER BY ${col}`;\n}\nconsole.log(orderBy("secs"));\ntry {\n  orderBy("secs; DROP TABLE laps");\n} catch (e) {\n  console.log(e.message);\n}',
        ['js.injection', 'js.map-set', 'js.function', 'js.if', 'js.template', 'js.log'], [out('Shows `ORDER BY secs` then `bad column`', 'ORDER BY secs\nbad column')], ['Column names can\'t be parameters, so allow-list them.']),
], [('Rule against injection?', 'Never build commands from input; use parameters or allow-lists.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Secure cookies', 12, ['js.cookies'], [
    teach('Cookie flags', '''
        A session cookie should carry protective flags:

        ```
        Set-Cookie: session=abc; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=86400
        ```

        - `HttpOnly`: JavaScript can't read it (limits XSS damage).
        - `Secure`: only sent over HTTPS.
        - `SameSite=Lax`: not sent on cross-site POSTs (CSRF defence).
        - `Max-Age`: expires after N seconds.
    '''),
    read('Building a cookie header', [
        line('const cookie = (name, value, maxAge) => `${name}=${value}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=${maxAge}`;', ''),
        line('console.log(cookie("session", "abc", 3600));', '', ('Can page JavaScript read this cookie?', ['No (HttpOnly)', 'Yes'], 0, '')),
    ], output='session=abc; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=3600'),
    teach('Reading cookies on the server', '''
        Browsers send cookies in one `Cookie` header: `session=abc; theme=dark`. Split on `; ` and `=` to read them. Session ids must be long and random, never guessable (`randomBytes(32)`).
    '''),
    read('Parsing the Cookie header', [
        line('const parse = (h) => Object.fromEntries(h.split("; ").map((p) => p.split("=")));', '`Object.fromEntries` builds an object from pairs.'),
        line('console.log(parse("session=abc; theme=dark").theme);', '', ('What shows?', ['`dark`', '`abc`'], 0, '')),
    ], output='dark'),
    quiz(
        ('Which flag hides a cookie from JavaScript?', ['Secure', 'HttpOnly'], 1, ''),
        ('Which flag limits cookies to HTTPS?', ['Secure', 'SameSite'], 0, ''),
    ),
    typealong('Session cookie helpers', '''
        ```
        session=<64 hex chars>; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=86400
        true
        ava
        ```
    ''', ['js.cookies', 'js.auth', 'js.map-set', 'js.arrow', 'js.const', 'js.template', 'js.log'], [
        walk('Import `randomBytes`; make `id = randomBytes(32).toString("hex")`; build `header` with all four flags and `Max-Age=86400`', '', '',
             'import { randomBytes } from "node:crypto";\nconst id = randomBytes(32).toString("hex");\nconst header = `session=${id}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=86400`;', '',
             [probe('header', 'header.includes("HttpOnly") && header.includes("Secure") && header.includes("SameSite=Lax")', 'true', 'Include all the flags.')]),
        walk('Log the header with the id replaced by `<64 hex chars>`, then whether the id is 64 characters', '', '',
             'console.log(header.replace(id, "<64 hex chars>"));\nconsole.log(id.length === 64);', '', [out('header', 'session=<64 hex chars>; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=86400\ntrue')]),
        walk('Store `sessions = new Map([[id, "ava"]])`; parse a Cookie header `` `theme=dark; session=${id}` `` and log the user', '', '',
             'const sessions = new Map([[id, "ava"]]);\nconst cookies = Object.fromEntries(`theme=dark; session=${id}`.split("; ").map((p) => p.split("=")));\nconsole.log(sessions.get(cookies.session));', '',
             [out('all', 'session=<64 hex chars>; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=86400\ntrue\nava')]),
    ]),
    assignment('Logout cookie', '''
        Logging out sends the cookie again with `Max-Age=0`. Write `clearCookie(name)` returning `` `${name}=; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=0` `` and log it for `session`.
    ''', ['Shows the clearing cookie'],
        'const clearCookie = (name) => `${name}=; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=0`;\nconsole.log(clearCookie("session"));',
        ['js.cookies', 'js.arrow', 'js.template', 'js.log'], [out('Shows the clearing cookie', 'session=; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=0')], ['Max-Age=0 deletes it.']),
], [('Three key cookie flags?', 'HttpOnly, Secure, SameSite.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Security headers', 12, ['js.sec-headers'], [
    teach('Telling the browser to protect you', '''
        Response headers switch on browser defences:

        - `Content-Security-Policy`: which scripts/styles/images may load (blocks most XSS).
        - `Strict-Transport-Security`: always use HTTPS.
        - `X-Content-Type-Options: nosniff`: don't guess file types.
        - `Permissions-Policy`: deny camera, microphone, geolocation unless needed.
    '''),
    read('A CSP', [
        line('const csp = ["default-src \'self\'", "img-src \'self\' data:", "object-src \'none\'"].join("; ");', ''),
        line('console.log(csp);', 'Only load things from our own site; no plugins.', ('Can a script from another domain load?', ['No', 'Yes'], 0, '')),
    ], output="default-src 'self'; img-src 'self' data:; object-src 'none'"),
    teach('Set them everywhere', '''
        Add headers in one place (a helper or middleware like **helmet**) so every response gets them. Test with your browser's dev tools or a scanner.
    '''),
    read('A headers object', [
        line('const security = { "X-Content-Type-Options": "nosniff", "Strict-Transport-Security": "max-age=31536000; includeSubDomains" };', ''),
        line('console.log(Object.keys(security).length);', '', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    quiz(
        ('Which header limits where scripts can load from?', ['Content-Security-Policy', 'nosniff'], 0, ''),
        ('What does HSTS enforce?', ['HTTPS', 'Cookies'], 0, ''),
    ),
    typealong('Hardened server', '''
        ```
        default-src 'self'; object-src 'none'
        nosniff
        camera=(), microphone=()
        ```
    ''', ['js.sec-headers', 'js.http-server', 'js.fetch', 'js.object', 'js.const', 'js.log'], [
        walk('Import `http`; define `SECURITY` with CSP `"default-src \'self\'; object-src \'none\'"`, `X-Content-Type-Options: nosniff`, `Permissions-Policy: "camera=(), microphone=()"`', '', '',
             'import http from "node:http";\nconst SECURITY = {\n  "Content-Security-Policy": "default-src \'self\'; object-src \'none\'",\n  "X-Content-Type-Options": "nosniff",\n  "Permissions-Policy": "camera=(), microphone=()",\n};', '',
             [probe('headers', 'Object.keys(SECURITY).length', '3', 'Define the three headers.')]),
        walk('Serve `ok` with those headers on port 0; fetch and log the three header values; close', '', '',
             'const server = http.createServer((req, res) => {\n  res.writeHead(200, SECURITY);\n  res.end("ok");\n});\nserver.listen(0);\nawait new Promise((r) => server.once("listening", r));\nconst res = await fetch(`http://127.0.0.1:${server.address().port}/`);\nconsole.log(res.headers.get("content-security-policy"));\nconsole.log(res.headers.get("x-content-type-options"));\nconsole.log(res.headers.get("permissions-policy"));\nserver.close();', '',
             [out('headers', "default-src 'self'; object-src 'none'\nnosniff\ncamera=(), microphone=()")]),
    ]),
    assignment('CSP builder', '''
        Write `buildCsp(rules)` that turns `{ "default-src": ["'self'"], "img-src": ["'self'", "data:"] }` into `default-src 'self'; img-src 'self' data:`. Log it.
    ''', ["Shows `default-src 'self'; img-src 'self' data:`"],
        'const buildCsp = (rules) => Object.entries(rules).map(([k, v]) => `${k} ${v.join(" ")}`).join("; ");\nconsole.log(buildCsp({ "default-src": ["\'self\'"], "img-src": ["\'self\'", "data:"] }));',
        ['js.sec-headers', 'js.object-update', 'js.map-filter', 'js.arrow', 'js.template', 'js.log'], [out("Shows `default-src 'self'; img-src 'self' data:`", "default-src 'self'; img-src 'self' data:")], ['entries → map → join.']),
], [('What does a CSP do?', 'Restricts where the page may load scripts, styles and other resources from.')])
