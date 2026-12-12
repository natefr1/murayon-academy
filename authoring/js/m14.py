# JavaScript Module 14: backend services.
MOD[0] = 'js-m14'

CONCEPTS.update({
    'js.rest': 'REST API design and routing',
    'js.body': 'reading JSON request bodies',
    'js.validation': 'validating input',
    'js.repo': 'a data layer (repository)',
    'js.auth': 'password hashing and tokens',
})

def server_wrap(handler_code, calls):
    return (handler_code + '\nconst server = http.createServer(handle);\nserver.listen(0);\nawait new Promise((r) => server.once("listening", r));\n'
            'const base = `http://127.0.0.1:${server.address().port}`;\n' + calls + '\nserver.close();')

# ---------------------------------------------------------------- 1
lesson(1, 'REST routes', 15, ['js.rest'], [
    teach('Resources and verbs', '''
        A **REST API** names resources with URLs and acts on them with HTTP methods:

        | Method + path | Meaning |
        |---|---|
        | `GET /laps` | list laps |
        | `GET /laps/7` | one lap |
        | `POST /laps` | create a lap |
        | `DELETE /laps/7` | delete it |

        Respond with JSON and the right status: 200, 201 created, 404 missing, 400 bad input.
    '''),
    read('A route table', [
        line('const routes = { "GET /laps": () => [58, 61], "GET /health": () => ({ ok: true }) };', 'Key = "METHOD path".'),
        line('const handle = (method, path) => routes[`${method} ${path}`]?.() ?? "404";', '`?.()` only calls if it exists.'),
        line('console.log(handle("GET", "/laps"), handle("POST", "/laps"));', '', ('What shows?', ['`[ 58, 61 ] 404`', '`[ 58, 61 ] [ 58, 61 ]`'], 0, '')),
    ], output='[ 58, 61 ] 404'),
    teach('A JSON helper', '''
        Every response repeats the same lines, so write a helper:

        ```js
        function send(res, status, data) {
          res.writeHead(status, { "Content-Type": "application/json" });
          res.end(JSON.stringify(data));
        }
        ```

        Then routes stay one line each.
    '''),
    read('Path parameters', [
        line('const m = "/laps/7".match(/^\\/laps\\/(\\d+)$/);', '`\\d+` = one or more digits.'),
        line('console.log(Number(m[1]));', '', ('What shows?', ['`7`', '`"7"`'], 0, '')),
    ], output='7'),
    quiz(
        ('Which method creates a resource?', ['GET', 'POST'], 1, ''),
        ('Status for "created"?', ['200', '201'], 1, ''),
    ),
    typealong('Laps API', '''
        ```
        200 [{"id":1,"secs":58},{"id":2,"secs":61}]
        200 {"id":2,"secs":61}
        404 {"error":"not found"}
        ```
    ''', ['js.rest', 'js.http-server', 'js.fetch', 'js.json', 'js.if', 'js.function', 'js.const', 'js.log'], [
        walk('Import `http`; store `laps = [{ id: 1, secs: 58 }, { id: 2, secs: 61 }]`; write `send(res, status, data)`', '', '',
             'import http from "node:http";\nconst laps = [{ id: 1, secs: 58 }, { id: 2, secs: 61 }];\nfunction send(res, status, data) {\n  res.writeHead(status, { "Content-Type": "application/json" });\n  res.end(JSON.stringify(data));\n}', '',
             [pattern('send', r'function\s+send\s*\(\s*res\s*,\s*status\s*,\s*data\s*\)', 'Write send.'), runs()]),
        walk('Write `handle(req, res)`: `GET /laps` → all; `GET /laps/:id` → that lap or 404 `{ error: "not found" }`; else 404', '', '',
             'function handle(req, res) {\n  const m = req.url.match(/^\\/laps\\/(\\d+)$/);\n  if (req.method === "GET" && req.url === "/laps") return send(res, 200, laps);\n  if (req.method === "GET" && m) {\n    const lap = laps.find((l) => l.id === Number(m[1]));\n    return lap ? send(res, 200, lap) : send(res, 404, { error: "not found" });\n  }\n  send(res, 404, { error: "not found" });\n}', '',
             [pattern('handle', r'function\s+handle\s*\(\s*req\s*,\s*res\s*\)', 'Write handle.'), runs()]),
        walk('Start the server on port 0; fetch `/laps`, `/laps/2`, `/laps/9` logging status and text; close', '', '',
             server_wrap('', 'for (const p of ["/laps", "/laps/2", "/laps/9"]) {\n  const r = await fetch(base + p);\n  console.log(r.status, await r.text());\n}'), '',
             [out('api', '200 [{"id":1,"secs":58},{"id":2,"secs":61}]\n200 {"id":2,"secs":61}\n404 {"error":"not found"}')]),
    ]),
    assignment('Parts API', '''
        Build the same structure for `parts = [{ id: 1, name: "turbo" }]`: `GET /parts` and `GET /parts/:id` (404 `{ error: "not found" }`). Fetch `/parts/1` and `/parts/5`, logging status and text.
    ''', ['Shows `200 {"id":1,"name":"turbo"}` then `404 {"error":"not found"}`'],
        'import http from "node:http";\nconst parts = [{ id: 1, name: "turbo" }];\nfunction send(res, status, data) {\n  res.writeHead(status, { "Content-Type": "application/json" });\n  res.end(JSON.stringify(data));\n}\nfunction handle(req, res) {\n  const m = req.url.match(/^\\/parts\\/(\\d+)$/);\n  if (req.method === "GET" && req.url === "/parts") return send(res, 200, parts);\n  if (req.method === "GET" && m) {\n    const part = parts.find((p) => p.id === Number(m[1]));\n    return part ? send(res, 200, part) : send(res, 404, { error: "not found" });\n  }\n  send(res, 404, { error: "not found" });\n}\n' + server_wrap('', 'for (const p of ["/parts/1", "/parts/5"]) {\n  const r = await fetch(base + p);\n  console.log(r.status, await r.text());\n}'),
        ['js.rest', 'js.http-server', 'js.fetch', 'js.json', 'js.if', 'js.function', 'js.const', 'js.log'],
        [out('Shows `200 {"id":1,"name":"turbo"}` then `404 {"error":"not found"}`', '200 {"id":1,"name":"turbo"}\n404 {"error":"not found"}')], ['Same shape as the laps API.']),
], [('REST in one line?', 'Resources as URLs, actions as HTTP methods.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Request bodies', 15, ['js.body'], [
    teach('Reading POSTed JSON', '''
        A request body arrives as a stream of chunks. Collect them, then parse:

        ```js
        async function readJSON(req) {
          let body = "";
          for await (const chunk of req) body += chunk;
          return JSON.parse(body);
        }
        ```

        Wrap the parse in `try`: clients send broken JSON more often than you'd think.
    '''),
    read('Collecting chunks', [
        line('async function* fakeReq() { yield \'{"secs":\'; yield "58}"; }', 'A body that arrives in two pieces.'),
        line('let body = "";', ''),
        line('for await (const c of fakeReq()) body += c;', ''),
        line('console.log(JSON.parse(body).secs);', '', ('What shows?', ['`58`', 'An error'], 0, '')),
    ], output='58'),
    teach('201 and Location', '''
        After creating something, reply **201** with the new object (and often its new id). Assign ids on the server, never trust a client-sent id.
    '''),
    read('Assigning ids', [
        line('const laps = [{ id: 1 }];', ''),
        line('const nextId = () => Math.max(0, ...laps.map((l) => l.id)) + 1;', ''),
        line('console.log(nextId());', '', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    quiz(
        ('How does a request body arrive?', ['All at once', 'In chunks'], 1, ''),
        ('Who should choose the new id?', ['The client', 'The server'], 1, ''),
    ),
    typealong('Create laps', '''
        ```
        201 {"id":2,"driver":"Sam","secs":57}
        400 {"error":"invalid JSON"}
        2
        ```
    ''', ['js.body', 'js.rest', 'js.http-server', 'js.fetch-post', 'js.async-errors', 'js.json', 'js.function', 'js.const', 'js.log'], [
        walk('Import `http`; `laps = [{ id: 1, driver: "Ava", secs: 58 }]`; `send` helper; `readJSON(req)` collecting chunks', '', '',
             'import http from "node:http";\nconst laps = [{ id: 1, driver: "Ava", secs: 58 }];\nfunction send(res, status, data) {\n  res.writeHead(status, { "Content-Type": "application/json" });\n  res.end(JSON.stringify(data));\n}\nasync function readJSON(req) {\n  let body = "";\n  for await (const chunk of req) body += chunk;\n  return JSON.parse(body);\n}', '',
             [pattern('readJSON', r'for\s+await\s*\(\s*const\s+chunk\s+of\s+req\s*\)', 'Collect the body.'), runs()]),
        walk('`handle`: on `POST /laps`, parse (400 `{ error: "invalid JSON" }` on failure), push `{ id: next, driver, secs }`, reply 201', '', '',
             'async function handle(req, res) {\n  if (req.method === "POST" && req.url === "/laps") {\n    let data;\n    try {\n      data = await readJSON(req);\n    } catch {\n      return send(res, 400, { error: "invalid JSON" });\n    }\n    const lap = { id: laps.length + 1, driver: data.driver, secs: data.secs };\n    laps.push(lap);\n    return send(res, 201, lap);\n  }\n  send(res, 404, { error: "not found" });\n}', '`catch` without `(e)` is fine when you ignore the error.',
             [pattern('handle', r'async\s+function\s+handle', 'Write handle.'), runs()]),
        walk('Start the server; POST a valid lap and a broken body (`"{oops"`), logging status and text; log `laps.length`; close', '', '',
             server_wrap('', 'const post = (body) => fetch(base + "/laps", { method: "POST", headers: { "Content-Type": "application/json" }, body });\nfor (const b of [JSON.stringify({ driver: "Sam", secs: 57 }), "{oops"]) {\n  const r = await post(b);\n  console.log(r.status, await r.text());\n}\nconsole.log(laps.length);'), '',
             [out('created', '201 {"id":2,"driver":"Sam","secs":57}\n400 {"error":"invalid JSON"}\n2')]),
    ]),
    assignment('Create notes', '''
        Same structure for `notes = []` and `POST /notes` with body `{ text }`: 400 on invalid JSON, else push `{ id, text }` and reply 201. POST `{"text":"buy oil"}` and log status and text.
    ''', ['Shows `201 {"id":1,"text":"buy oil"}`'],
        'import http from "node:http";\nconst notes = [];\nfunction send(res, status, data) {\n  res.writeHead(status, { "Content-Type": "application/json" });\n  res.end(JSON.stringify(data));\n}\nasync function readJSON(req) {\n  let body = "";\n  for await (const chunk of req) body += chunk;\n  return JSON.parse(body);\n}\nasync function handle(req, res) {\n  if (req.method === "POST" && req.url === "/notes") {\n    let data;\n    try {\n      data = await readJSON(req);\n    } catch {\n      return send(res, 400, { error: "invalid JSON" });\n    }\n    const note = { id: notes.length + 1, text: data.text };\n    notes.push(note);\n    return send(res, 201, note);\n  }\n  send(res, 404, { error: "not found" });\n}\n' + server_wrap('', 'const r = await fetch(base + "/notes", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ text: "buy oil" }) });\nconsole.log(r.status, await r.text());'),
        ['js.body', 'js.rest', 'js.http-server', 'js.fetch-post', 'js.async-errors', 'js.json', 'js.function', 'js.const', 'js.log'],
        [out('Shows `201 {"id":1,"text":"buy oil"}`', '201 {"id":1,"text":"buy oil"}')], ['Same as the laps version.']),
], [('How do you read a JSON body in Node?', 'Collect chunks with for await, then JSON.parse in a try.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Validation', 15, ['js.validation'], [
    teach('Never trust input', '''
        Anything from a client can be missing, the wrong type, or malicious. Validate **every** field before using it, and reply **400** with a clear message.

        ```js
        function validateLap(d) {
          const errors = [];
          if (typeof d.driver !== "string" || d.driver.length === 0) errors.push("driver required");
          if (!Number.isFinite(d.secs) || d.secs <= 0) errors.push("secs must be a positive number");
          return errors;
        }
        ```
    '''),
    read('Collecting errors', [
        line('const check = (d) => [typeof d.driver === "string" ? null : "driver required", d.secs > 0 ? null : "secs must be positive"].filter(Boolean);', '`filter(Boolean)` drops nulls.'),
        line('console.log(check({ driver: "Ava", secs: 58 }), check({ secs: -1 }));', '', ('What does the second check return?', ['Two errors', 'None'], 0, '')),
    ], output="[] [ 'driver required', 'secs must be positive' ]"),
    teach('Schema libraries', '''
        Real projects describe the expected shape once with a **schema** library like **zod**:

        ```js
        const Lap = z.object({ driver: z.string().min(1), secs: z.number().positive() });
        const lap = Lap.parse(data);   // throws with details if invalid
        ```

        Same idea as Pydantic in Python.
    '''),
    read('Number.isFinite', [
        line('console.log(Number.isFinite(58), Number.isFinite("58"), Number.isFinite(NaN));', '', ('What shows?', ['`true false false`', '`true true false`'], 0, '')),
    ], output='true false false'),
    quiz(
        ('Status for invalid input?', ['400', '500'], 0, ''),
        ('Is `Number.isFinite("58")` true?', ['Yes', 'No'], 1, ''),
    ),
    typealong('Validated lap', '''
        ```
        []
        [ 'driver required', 'secs must be a positive number' ]
        [ 'secs must be a positive number' ]
        ```
    ''', ['js.validation', 'js.function', 'js.array-change', 'js.if', 'js.logic', 'js.typeof', 'js.const', 'js.log'], [
        walk('Write `validateLap(d)` returning an array of error messages, as in the lesson', '', '',
             'function validateLap(d) {\n  const errors = [];\n  if (typeof d.driver !== "string" || d.driver.length === 0) errors.push("driver required");\n  if (!Number.isFinite(d.secs) || d.secs <= 0) errors.push("secs must be a positive number");\n  return errors;\n}', '',
             [probe('valid', 'validateLap({ driver: "a", secs: 1 })', '[]', 'Write validateLap.')]),
        walk('Log it for `{ driver: "Ava", secs: 58 }`, `{ secs: -1 }` and `{ driver: "Sam", secs: "57" }`', '', '',
             'console.log(validateLap({ driver: "Ava", secs: 58 }));\nconsole.log(validateLap({ secs: -1 }));\nconsole.log(validateLap({ driver: "Sam", secs: "57" }));', '',
             [out('checks', "[]\n[ 'driver required', 'secs must be a positive number' ]\n[ 'secs must be a positive number' ]")]),
    ]),
    assignment('Validate a part', '''
        Write `validatePart(d)`: `"name required"` if name isn't a non-empty string; `"price must be a positive number"` if price isn't a finite positive number. Log it for `{ name: "turbo", price: 900 }` and `{ name: "", price: 0 }`.
    ''', ["Shows `[]` then both errors"],
        'function validatePart(d) {\n  const errors = [];\n  if (typeof d.name !== "string" || d.name.length === 0) errors.push("name required");\n  if (!Number.isFinite(d.price) || d.price <= 0) errors.push("price must be a positive number");\n  return errors;\n}\nconsole.log(validatePart({ name: "turbo", price: 900 }));\nconsole.log(validatePart({ name: "", price: 0 }));',
        ['js.validation', 'js.function', 'js.array-change', 'js.if', 'js.logic', 'js.typeof', 'js.const', 'js.log'],
        [out("Shows `[]` then both errors", "[]\n[ 'name required', 'price must be a positive number' ]")], ['Same shape as validateLap.']),
], [('First rule of backend input?', 'Never trust it: validate every field.')])

# ---------------------------------------------------------------- 4
lesson(4, 'A data layer', 15, ['js.repo'], [
    teach('Keep storage behind functions', '''
        Routes shouldn't know *how* data is stored. A **repository** exposes `list`, `get`, `create`, `remove`; routes call those.

        Today it's an array; tomorrow it's PostgreSQL. Only the repository changes.

        ```js
        const lapsRepo = {
          list: () => [...rows],
          get: (id) => rows.find((r) => r.id === id) ?? null,
        };
        ```
    '''),
    read('Return copies', [
        line('const rows = [{ id: 1, secs: 58 }];', ''),
        line('const repo = { list: () => rows.map((r) => ({ ...r })) };', 'Copies, so callers cannot change storage by accident.'),
        line('repo.list()[0].secs = 0;', ''),
        line('console.log(rows[0].secs);', '', ('What shows?', ['`58`', '`0`'], 0, '')),
    ], output='58'),
    teach('Databases next', '''
        In production the repository runs SQL through a driver (`pg` for PostgreSQL, `better-sqlite3`, or Node 22's built-in `node:sqlite`). Always use **placeholders** for values: `db.prepare("SELECT * FROM laps WHERE id = ?").get(id)`.

        The SQL course covers queries in depth.
    '''),
    read('A factory for testing', [
        line('function createRepo(initial = []) {', 'Each call gets its own storage: perfect for tests.'),
        line('  const rows = [...initial];', ''),
        line('  return { count: () => rows.length, add: (r) => rows.push(r) };', ''),
        line('}', ''),
        line('const a = createRepo(); a.add({}); const b = createRepo();', ''),
        line('console.log(a.count(), b.count());', '', ('What shows?', ['`1 0`', '`1 1`'], 0, '')),
    ], output='1 0'),
    quiz(
        ('Why a repository layer?', ['Speed', 'Routes don\'t depend on how data is stored'], 1, ''),
        ('Why return copies from list()?', ['Callers can\'t mutate storage by accident', 'It is faster'], 0, ''),
    ),
    typealong('Laps repository', '''
        ```
        [ { id: 1, driver: 'Ava', secs: 58 } ]
        { id: 2, driver: 'Sam', secs: 57 }
        true
        null
        ```
    ''', ['js.repo', 'js.closure', 'js.object', 'js.destructure', 'js.map-filter', 'js.function', 'js.const', 'js.log'], [
        walk('Write `createLapsRepo(initial = [])` with private `rows` and methods `list`, `get(id)`, `create({ driver, secs })` (assigns next id), `remove(id)` (returns whether it removed)', '', '',
             'function createLapsRepo(initial = []) {\n  let rows = initial.map((r) => ({ ...r }));\n  return {\n    list: () => rows.map((r) => ({ ...r })),\n    get: (id) => rows.find((r) => r.id === id) ?? null,\n    create({ driver, secs }) {\n      const lap = { id: rows.length + 1, driver, secs };\n      rows.push(lap);\n      return { ...lap };\n    },\n    remove(id) {\n      const before = rows.length;\n      rows = rows.filter((r) => r.id !== id);\n      return rows.length < before;\n    },\n  };\n}', '',
             [probe('repo', 'createLapsRepo([{ id: 1 }]).list().length', '1', 'Write the repository.')]),
        walk('Make a repo with Ava 58; log `list()`, `create` Sam 57, `remove(1)`, then `get(1)`', '', '',
             'const repo = createLapsRepo([{ id: 1, driver: "Ava", secs: 58 }]);\nconsole.log(repo.list());\nconsole.log(repo.create({ driver: "Sam", secs: 57 }));\nconsole.log(repo.remove(1));\nconsole.log(repo.get(1));', '',
             [out('repo', "[ { id: 1, driver: 'Ava', secs: 58 } ]\n{ id: 2, driver: 'Sam', secs: 57 }\ntrue\nnull")]),
    ]),
    assignment('Notes repository', '''
        Write `createNotesRepo()` with private `rows`, `create(text)` returning `{ id, text }` and `list()` returning copies. Create `"buy oil"` and `"check tires"`, then log `list().map((n) => n.text)`.
    ''', ["Shows `[ 'buy oil', 'check tires' ]`"],
        'function createNotesRepo() {\n  const rows = [];\n  return {\n    create(text) {\n      const note = { id: rows.length + 1, text };\n      rows.push(note);\n      return { ...note };\n    },\n    list: () => rows.map((r) => ({ ...r })),\n  };\n}\nconst repo = createNotesRepo();\nrepo.create("buy oil");\nrepo.create("check tires");\nconsole.log(repo.list().map((n) => n.text));',
        ['js.repo', 'js.closure', 'js.object', 'js.map-filter', 'js.function', 'js.const', 'js.log'],
        [out("Shows `[ 'buy oil', 'check tires' ]`", "[ 'buy oil', 'check tires' ]")], ['Same pattern as the laps repo.']),
], [('What does a repository hide?', 'How and where data is stored.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Authentication', 18, ['js.auth'], [
    teach('Hash passwords, never store them', '''
        Store a slow, salted **hash** of each password. Node has `scrypt` built in:

        ```js
        import { scryptSync, randomBytes, timingSafeEqual } from "node:crypto";
        const salt = randomBytes(16);
        const hash = scryptSync("rotary", salt, 64);
        ```

        To log in, hash the attempt with the same salt and compare with `timingSafeEqual`.
    '''),
    read('Hash and verify', [
        line('import { scryptSync, randomBytes, timingSafeEqual } from "node:crypto";', ''),
        line('const salt = randomBytes(16);', ''),
        line('const stored = scryptSync("rotary", salt, 64);', ''),
        line('const ok = (pw) => timingSafeEqual(scryptSync(pw, salt, 64), stored);', ''),
        line('console.log(ok("rotary"), ok("piston"));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    teach('Tokens', '''
        After login, give the client a **random token** and remember which user it belongs to. The client sends it on every request: `Authorization: Bearer <token>`.

        ```js
        const token = randomBytes(24).toString("hex");
        sessions.set(token, "ava");
        ```

        Missing or unknown token → **401**.
    '''),
    read('Checking a header', [
        line('const sessions = new Map([["t-1", "ava"]]);', ''),
        line('const userFrom = (header) => sessions.get((header ?? "").replace("Bearer ", "")) ?? null;', ''),
        line('console.log(userFrom("Bearer t-1"), userFrom("Bearer nope"));', '', ('What shows?', ['`ava null`', '`ava ava`'], 0, '')),
    ], output='ava null'),
    quiz(
        ('Store passwords as...', ['plain text', 'salted slow hashes'], 1, ''),
        ('Status for a missing token?', ['401', '404'], 0, ''),
    ),
    typealong('Login and a protected route', '''
        ```
        login ok true
        login bad false
        200 secret setups
        401 unauthorized
        ```
    ''', ['js.auth', 'js.rest', 'js.http-server', 'js.fetch-post', 'js.body', 'js.map-set', 'js.function', 'js.if', 'js.const', 'js.template', 'js.log'], [
        walk('Import crypto helpers and `http`; store a salted scrypt hash for user `ava` with password `rotary`; a `sessions` Map; `send` and `readJSON` helpers', '', '',
             'import http from "node:http";\nimport { scryptSync, randomBytes, timingSafeEqual } from "node:crypto";\nconst salt = randomBytes(16);\nconst users = { ava: scryptSync("rotary", salt, 64) };\nconst sessions = new Map();\nfunction send(res, status, data) {\n  res.writeHead(status, { "Content-Type": "application/json" });\n  res.end(JSON.stringify(data));\n}\nasync function readJSON(req) {\n  let body = "";\n  for await (const chunk of req) body += chunk;\n  return JSON.parse(body);\n}', '',
             [pattern('setup', r'scryptSync\(\s*"rotary"', 'Hash the password.'), runs()]),
        walk('`handle`: `POST /login` checks the hash and returns `{ token }` (401 on failure); `GET /setups` needs a valid Bearer token (401 `{ error: "unauthorized" }`)', '', '',
             'async function handle(req, res) {\n  if (req.method === "POST" && req.url === "/login") {\n    const { user, password } = await readJSON(req);\n    const stored = users[user];\n    if (!stored || !timingSafeEqual(scryptSync(password, salt, 64), stored)) return send(res, 401, { error: "bad login" });\n    const token = randomBytes(24).toString("hex");\n    sessions.set(token, user);\n    return send(res, 200, { token });\n  }\n  if (req.method === "GET" && req.url === "/setups") {\n    const token = (req.headers.authorization ?? "").replace("Bearer ", "");\n    if (!sessions.has(token)) return send(res, 401, { error: "unauthorized" });\n    return send(res, 200, "secret setups");\n  }\n  send(res, 404, { error: "not found" });\n}', '',
             [pattern('handle', r'timingSafeEqual\([\s\S]*sessions\.has\(', 'Check the password and the token.'), runs()]),
        walk('Start the server; log in correctly and wrongly (log `login ok/bad` + whether a token came back); GET `/setups` with and without the token; close', '', '',
             server_wrap('', 'const login = (password) => fetch(base + "/login", { method: "POST", body: JSON.stringify({ user: "ava", password }) }).then((r) => r.json());\nconst good = await login("rotary");\nconsole.log(`login ok ${"token" in good}`);\nconst bad = await login("piston");\nconsole.log(`login bad ${"token" in bad}`);\nconst r1 = await fetch(base + "/setups", { headers: { Authorization: `Bearer ${good.token}` } });\nconsole.log(r1.status, await r1.json());\nconst r2 = await fetch(base + "/setups");\nconsole.log(r2.status, (await r2.json()).error);'), '',
             [out('auth', 'login ok true\nlogin bad false\n200 secret setups\n401 unauthorized')]),
    ]),
    assignment('Password check', '''
        Import scrypt helpers. Hash `"jdm4life"` with a random salt. Write `check(pw)` using `timingSafeEqual`. Log `check("jdm4life")` and `check("guess")`.
    ''', ['Shows `true` then `false`'],
        'import { scryptSync, randomBytes, timingSafeEqual } from "node:crypto";\nconst salt = randomBytes(16);\nconst stored = scryptSync("jdm4life", salt, 64);\nconst check = (pw) => timingSafeEqual(scryptSync(pw, salt, 64), stored);\nconsole.log(check("jdm4life"));\nconsole.log(check("guess"));',
        ['js.auth', 'js.arrow', 'js.const', 'js.log'], [out('Shows `true` then `false`', 'true\nfalse')], ['Same three steps as the read-along.']),
], [('How should a server check a password?', 'Hash the attempt with the stored salt; compare with timingSafeEqual.')])
