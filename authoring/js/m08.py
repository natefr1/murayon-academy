# JavaScript Module 8: networking. A local Node server is provided so fetch runs offline.
MOD[0] = 'js-m08'

CONCEPTS.update({
    'js.fetch': 'fetch: GET requests',
    'js.fetch-json': 'JSON APIs with fetch',
    'js.fetch-post': 'POST requests and headers',
    'js.http-status': 'status codes and error handling',
    'js.stream': 'streaming responses',
})

SERVER = ('// --- provided: a tiny API server on your own machine ---\n'
          'const http = require("node:http");\n'
          'const LAPS = { ava: [58, 60], sam: [57, 59] };\n'
          'const server = http.createServer((req, res) => {\n'
          '  if (req.method === "POST") {\n'
          '    let body = "";\n'
          '    req.on("data", (c) => (body += c));\n'
          '    req.on("end", () => { res.writeHead(201, { "Content-Type": "application/json" }); res.end(JSON.stringify({ saved: JSON.parse(body) })); });\n'
          '    return;\n'
          '  }\n'
          '  const name = req.url.split("/").pop();\n'
          '  if (req.url === "/ping") { res.end("pong"); return; }\n'
          '  if (!(name in LAPS)) { res.writeHead(404); res.end("not found"); return; }\n'
          '  res.writeHead(200, { "Content-Type": "application/json" });\n'
          '  res.end(JSON.stringify(LAPS[name]));\n'
          '});\n'
          'server.listen(0);\n'
          'const base = () => `http://127.0.0.1:${server.address().port}`;\n'
          '// --- your code below (call server.close() when done) ---\n')

def ntype(title, goal, uses, steps):
    return {'type': 'type', 'title': title, 'goal': d(goal), 'file': 'main.js', 'start': SERVER, 'uses': uses, 'steps': steps}

def nassign(title, prompt, reqs, body, uses, checks, hints):
    a = assignment(title, prompt, reqs, SERVER + body, uses, checks, hints)
    a['start'] = SERVER
    return a

# ---------------------------------------------------------------- 1
lesson(1, 'fetch', 15, ['js.fetch'], [
    teach('Asking a server', '''
        `fetch(url)` sends an HTTP request and returns a promise of a **Response**. Read the body with `await res.text()` (or `.json()`):

        ```js
        const res = await fetch("https://api.example.com/ping");
        console.log(res.status, await res.text());
        ```

        `fetch` works in browsers and in Node 18+. In these lessons a small server runs on your own machine.
    '''),
    read('A GET request (shape)', [
        line('const res = await fetch(`${base()}/ping`);', '`base()` is the local server address from the provided code.'),
        line('console.log(res.status);', '200 means OK.'),
        line('console.log(await res.text());', 'The body as text.'),
    ], intro='Read along: the walkthrough runs this against the provided server.'),
    teach('Status and ok', '''
        `res.status` is the code (200, 404...). `res.ok` is true for 200–299.

        **fetch does not reject on 404 or 500**: it only rejects when the network fails. Always check `res.ok` yourself.
    '''),
    read('ok', [
        line('const fake = { status: 404, ok: false };', 'What a not-found response looks like.'),
        line('console.log(fake.ok ? "fine" : `HTTP ${fake.status}`);', '`cond ? a : b` picks a or b.', ('What shows?', ['`HTTP 404`', '`fine`'], 0, '')),
    ], output='HTTP 404'),
    quiz(
        ('Does fetch reject on a 404?', ['Yes', 'No: check res.ok'], 1, ''),
        ('How do you read the body as text?', ['`res.body`', '`await res.text()`'], 1, ''),
    ),
    ntype('Ping the server', '''
        ```
        200 pong
        404 false
        ```
    ''', ['js.fetch', 'js.async', 'js.template', 'js.log'], [
        walk('In `async function main()`, fetch `/ping` and log status and text', '', '',
             'async function main() {\n  const res = await fetch(`${base()}/ping`);\n  console.log(res.status, await res.text());', 'The function stays open for the next step.',
             [pattern('fetch ping', r'await\s+fetch\(\s*`\$\{base\(\)\}/ping`\s*\)', 'Fetch `${base()}/ping`.')]),
        walk('Fetch `/laps/zed`, log its status and `ok`; close the server; end `main` and call it', '', '',
             '  const missing = await fetch(`${base()}/laps/zed`);\n  console.log(missing.status, missing.ok);\n  server.close();\n}\nmain();', '',
             [out('both', '200 pong\n404 false')]),
    ]),
    nassign('Fetch a path', '''
        In `async function main()`, fetch `/ping`, log the text, close the server. Call `main()`.
    ''', ['Shows `pong`', 'Uses fetch'],
        'async function main() {\n  const res = await fetch(`${base()}/ping`);\n  console.log(await res.text());\n  server.close();\n}\nmain();',
        ['js.fetch', 'js.async', 'js.log'], [out('Shows `pong`', 'pong'), pattern('Uses fetch', r'fetch\(', 'Use `fetch`.')], ['Remember `server.close()`.']),
], [('Does fetch throw on HTTP errors?', 'No; check res.ok.')])

# ---------------------------------------------------------------- 2
lesson(2, 'JSON APIs', 15, ['js.fetch-json'], [
    teach('Parsing JSON responses', '''
        Most APIs reply with JSON. `await res.json()` parses it:

        ```js
        const res = await fetch(url);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const laps = await res.json();
        ```

        Wrap it in a helper so every call checks `ok` the same way.
    '''),
    read('A helper', [
        line('async function getJSON(url) {', ''),
        line('  const res = await fetch(url);', ''),
        line('  if (!res.ok) throw new Error(`HTTP ${res.status}`);', 'Turn HTTP failures into real errors.'),
        line('  return res.json();', 'Returning a promise from async is fine.'),
        line('}', ''),
    ], intro='Read along: the walkthrough uses this helper.'),
    teach('One request per item, in parallel', '''
        Combine with `Promise.all` to fetch several resources at once:

        ```js
        const all = await Promise.all(names.map((n) => getJSON(`${base}/laps/${n}`)));
        ```
    '''),
    read('Parallel shape', [
        line('const names = ["ava", "sam"];', ''),
        line('const urls = names.map((n) => `/laps/${n}`);', ''),
        line('console.log(urls);', '', ('What shows?', ["`[ '/laps/ava', '/laps/sam' ]`", '`/laps/ava`'], 0, '')),
    ], output="[ '/laps/ava', '/laps/sam' ]"),
    quiz(
        ('What does `res.json()` return?', ['An object directly', 'A promise of the parsed data'], 1, ''),
        ('Why throw when `!res.ok`?', ['Style', 'So HTTP failures are handled like errors'], 1, ''),
    ),
    ntype('Best laps', '''
        ```
        ava 58
        sam 57
        error: HTTP 404
        ```
    ''', ['js.fetch-json', 'js.fetch', 'js.async-errors', 'js.promise-all', 'js.async', 'js.template', 'js.log'], [
        walk('Define `getJSON(url)` exactly as in the read-along', '', '',
             'async function getJSON(url) {\n  const res = await fetch(url);\n  if (!res.ok) throw new Error(`HTTP ${res.status}`);\n  return res.json();\n}', '',
             [pattern('getJSON', r'if\s*\(\s*!res\.ok\s*\)\s*throw', 'Check `res.ok`.')]),
        walk('In `main`: fetch ava and sam in parallel; log each name and min lap; then try `/laps/zed` and log the error; close the server; call main', '', '',
             'async function main() {\n  const names = ["ava", "sam"];\n  const all = await Promise.all(names.map((n) => getJSON(`${base()}/laps/${n}`)));\n  names.forEach((n, i) => console.log(`${n} ${Math.min(...all[i])}`));\n  try {\n    await getJSON(`${base()}/laps/zed`);\n  } catch (e) {\n    console.log(`error: ${e.message}`);\n  }\n  server.close();\n}\nmain();',
             '`forEach` runs a callback for each item, with its index.', [out('all', 'ava 58\nsam 57\nerror: HTTP 404')]),
    ]),
    nassign('Best of sam', '''
        Define `getJSON` as in the walkthrough. In `main`, fetch `/laps/sam`, log `sam` and its fastest lap (`Math.min(...laps)`), close the server, and call `main()`.
    ''', ['Shows `sam 57`'],
        'async function getJSON(url) {\n  const res = await fetch(url);\n  if (!res.ok) throw new Error(`HTTP ${res.status}`);\n  return res.json();\n}\nasync function main() {\n  const laps = await getJSON(`${base()}/laps/sam`);\n  console.log(`sam ${Math.min(...laps)}`);\n  server.close();\n}\nmain();',
        ['js.fetch-json', 'js.fetch', 'js.async', 'js.template', 'js.log'], [out('Shows `sam 57`', 'sam 57')], ['Same helper as the walkthrough.']),
], [('Standard fetch pattern?', 'fetch → check res.ok → await res.json().')])

# ---------------------------------------------------------------- 3
lesson(3, 'Sending data', 15, ['js.fetch-post'], [
    teach('POST with a JSON body', '''
        ```js
        const res = await fetch(url, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ driver: "Ava", secs: 58 }),
        });
        ```

        The second argument sets the method, **headers** and **body**. 201 means "created".
    '''),
    read('Request options', [
        line('const options = { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ secs: 58 }) };', ''),
        line('console.log(options.method, options.body);', '', ('What shows?', ['`POST {"secs":58}`', '`GET`'], 0, '')),
    ], output='POST {"secs":58}'),
    teach('Auth headers', '''
        APIs often need a token in a header:

        ```js
        headers: { Authorization: `Bearer ${token}` }
        ```

        Never put tokens in URLs (they end up in logs) or in front-end code you ship publicly.
    '''),
    read('Building headers', [
        line('const token = "t-123";', ''),
        line('const headers = { Authorization: `Bearer ${token}` };', ''),
        line('console.log(headers.Authorization);', '', ('What shows?', ['`Bearer t-123`', '`t-123`'], 0, '')),
    ], output='Bearer t-123'),
    quiz(
        ('Where does the JSON go in a fetch POST?', ['`body: JSON.stringify(...)`', 'In the URL'], 0, ''),
        ('Status 201 means...', ['Created', 'Not found'], 0, ''),
    ),
    ntype('Post a lap', '''
        ```
        201
        { saved: { driver: 'Ava', secs: 58 } }
        ```
    ''', ['js.fetch-post', 'js.fetch-json', 'js.fetch', 'js.async', 'js.json', 'js.log'], [
        walk('In `main`, POST `{ driver: "Ava", secs: 58 }` to `/laps` as JSON; log status and parsed body; close the server; call main', '', '',
             'async function main() {\n  const res = await fetch(`${base()}/laps`, {\n    method: "POST",\n    headers: { "Content-Type": "application/json" },\n    body: JSON.stringify({ driver: "Ava", secs: 58 }),\n  });\n  console.log(res.status);\n  console.log(await res.json());\n  server.close();\n}\nmain();', '',
             [out('posted', "201\n{ saved: { driver: 'Ava', secs: 58 } }")]),
    ]),
    nassign('Post a part', '''
        POST `{ part: "turbo", price: 900 }` to `/parts` as JSON; log the parsed body's `saved.part`; close the server.
    ''', ['Shows `turbo`'],
        'async function main() {\n  const res = await fetch(`${base()}/parts`, {\n    method: "POST",\n    headers: { "Content-Type": "application/json" },\n    body: JSON.stringify({ part: "turbo", price: 900 }),\n  });\n  const data = await res.json();\n  console.log(data.saved.part);\n  server.close();\n}\nmain();',
        ['js.fetch-post', 'js.fetch-json', 'js.fetch', 'js.async', 'js.json', 'js.log'], [out('Shows `turbo`', 'turbo')], ['Same options as the walkthrough.']),
], [('Three fetch options for POST?', 'method, headers, body.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Timeouts and retries', 15, ['js.http-status'], [
    teach('Networks fail', '''
        Real networks are slow or down. Two defences:

        - **Timeouts**: `fetch(url, { signal: AbortSignal.timeout(2000) })` gives up after 2 s.
        - **Retries**: try again a few times, waiting longer each time (**backoff**).

        Only retry things safe to repeat (GETs); retrying a payment could charge twice.
    '''),
    read('A retry helper (logic only)', [
        line('async function withRetry(fn, tries = 3) {', ''),
        line('  for (let i = 1; i <= tries; i++) {', ''),
        line('    try { return await fn(); }', 'Success returns immediately.'),
        line('    catch (e) { if (i === tries) throw e; }', 'Re-throw after the last try.'),
        line('  }', ''),
        line('}', ''),
        line('let n = 0;', ''),
        line('withRetry(async () => { n++; if (n < 3) throw new Error("flaky"); return "ok on try " + n; }).then(console.log);', '', ('What shows?', ['`ok on try 3`', '`flaky`'], 0, '')),
    ], output='ok on try 3'),
    teach('Status code meaning', '''
        - **4xx**: the request was wrong (400 bad input, 401 not logged in, 404 missing). Don't retry; fix the request.
        - **5xx**: the server failed. Often worth a retry.
        - **429**: too many requests. Wait, then retry.
    '''),
    read('Should we retry?', [
        line('const shouldRetry = (s) => s >= 500 || s === 429;', ''),
        line('console.log([404, 503, 429].map(shouldRetry));', '', ('What shows?', ['`[ false, true, true ]`', '`[ true, true, true ]`'], 0, '')),
    ], output='[ false, true, true ]'),
    quiz(
        ('Retry a 404?', ['Yes', 'No'], 1, ''),
        ('What does AbortSignal.timeout do?', ['Delays the request', 'Cancels it after a time limit'], 1, ''),
    ),
    ntype('Resilient fetch', '''
        ```
        attempt 1 failed
        attempt 2 failed
        pong
        ```
    ''', ['js.http-status', 'js.fetch', 'js.async-errors', 'js.async', 'js.for', 'js.template', 'js.log'], [
        walk('Define `withRetry(fn, tries = 3)` that logs `` `attempt ${i} failed` `` on each failure before retrying', '', '',
             'async function withRetry(fn, tries = 3) {\n  for (let i = 1; i <= tries; i++) {\n    try {\n      return await fn(i);\n    } catch (e) {\n      console.log(`attempt ${i} failed`);\n      if (i === tries) throw e;\n    }\n  }\n}', '',
             [pattern('retry', r'async\s+function\s+withRetry[\s\S]*attempt \$\{i\} failed', 'Define withRetry.')]),
        walk('In `main`, call `withRetry` with a function that throws on attempts 1–2 and otherwise fetches `/ping` text (with a 2 s timeout); log it; close; call main', '', '',
             'async function main() {\n  const text = await withRetry(async (i) => {\n    if (i < 3) throw new Error("flaky");\n    const res = await fetch(`${base()}/ping`, { signal: AbortSignal.timeout(2000) });\n    return res.text();\n  });\n  console.log(text);\n  server.close();\n}\nmain();', '',
             [out('retried', 'attempt 1 failed\nattempt 2 failed\npong')]),
    ]),
    nassign('One retry', '''
        Define `withRetry` exactly as in the walkthrough. In `main`, call it with a function that throws on attempt 1 and otherwise returns the `/ping` text; log the result; close the server.
    ''', ['Shows `attempt 1 failed` then `pong`'],
        'async function withRetry(fn, tries = 3) {\n  for (let i = 1; i <= tries; i++) {\n    try {\n      return await fn(i);\n    } catch (e) {\n      console.log(`attempt ${i} failed`);\n      if (i === tries) throw e;\n    }\n  }\n}\nasync function main() {\n  const text = await withRetry(async (i) => {\n    if (i < 2) throw new Error("flaky");\n    const res = await fetch(`${base()}/ping`);\n    return res.text();\n  });\n  console.log(text);\n  server.close();\n}\nmain();',
        ['js.http-status', 'js.fetch', 'js.async-errors', 'js.async', 'js.for', 'js.template', 'js.log'], [out('Shows `attempt 1 failed` then `pong`', 'attempt 1 failed\npong')], ['Throw only when `i < 2`.']),
], [('Which errors are worth retrying?', '5xx and 429, not 4xx.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Streaming and WebSockets', 15, ['js.stream'], [
    teach('Data that arrives in pieces', '''
        Large or live responses arrive in **chunks**. A response body is a stream you can read as it comes:

        ```js
        for await (const chunk of res.body) { ... }
        ```

        `for await` loops over things that produce values asynchronously. AI chat apps stream tokens this way.
    '''),
    read('An async generator', [
        line(SLEEP if False else 'const sleep = (ms) => new Promise((r) => setTimeout(r, ms));', ''),
        line('async function* ticks() {', '`async function*` yields values over time.'),
        line('  for (let i = 1; i <= 3; i++) { await sleep(5); yield i; }', ''),
        line('}', ''),
        line('(async () => { for await (const t of ticks()) console.log("tick " + t); })();', 'An async arrow called immediately.', ('How many lines?', ['3', '1'], 0, '')),
    ], output='tick 1\ntick 2\ntick 3'),
    teach('WebSockets', '''
        A **WebSocket** keeps a two-way connection open for live data: chat, telemetry, multiplayer:

        ```js
        const ws = new WebSocket("wss://example.com/live");
        ws.onmessage = (e) => console.log(e.data);
        ws.send("hello");
        ```

        Browsers and Node 22+ have `WebSocket` built in. The server side uses a library like `ws`.
    '''),
    read('Client shape', [
        line('const ws = new WebSocket("wss://telemetry.example/live");', 'Opens the connection.'),
        line('ws.onopen = () => ws.send(JSON.stringify({ subscribe: "rpm" }));', ''),
        line('ws.onmessage = (e) => console.log(JSON.parse(e.data).rpm);', 'Runs for every message.'),
    ], intro='Read along: this needs a live server.'),
    quiz(
        ('What does `for await` loop over?', ['Arrays only', 'Values that arrive asynchronously'], 1, ''),
        ('WebSockets are for...', ['One-off downloads', 'Live two-way messages'], 1, ''),
    ),
    ntype('Stream a response', '''
        We'll read the `/laps/ava` response body as a stream, counting chunks and joining the text:

        ```
        [58,60]
        true
        ```
    ''', ['js.stream', 'js.fetch', 'js.async', 'js.let', 'js.log'], [
        walk('In `main`, fetch `/laps/ava`; loop `for await` over `res.body` adding `new TextDecoder().decode(chunk)` to `text` and counting chunks', '`TextDecoder` turns bytes into text.', '',
             'async function main() {\n  const res = await fetch(`${base()}/laps/ava`);\n  let text = "";\n  let chunks = 0;\n  for await (const chunk of res.body) {\n    text += new TextDecoder().decode(chunk);\n    chunks++;\n  }', '',
             [pattern('stream', r'for\s+await\s*\(\s*const\s+chunk\s+of\s+res\.body\s*\)', 'Loop `for await (const chunk of res.body)`.')]),
        walk('Log `text` and whether `chunks >= 1`; close; end main; call it', '', '', '  console.log(text);\n  console.log(chunks >= 1);\n  server.close();\n}\nmain();', '',
             [out('streamed', '[58,60]\ntrue')]),
    ]),
    nassign('Stream sam', '''
        Same as the walkthrough, for `/laps/sam`: stream the body into `text` and log it; close the server.
    ''', ['Shows `[57,59]`', 'Uses for await'],
        'async function main() {\n  const res = await fetch(`${base()}/laps/sam`);\n  let text = "";\n  for await (const chunk of res.body) {\n    text += new TextDecoder().decode(chunk);\n  }\n  console.log(text);\n  server.close();\n}\nmain();',
        ['js.stream', 'js.fetch', 'js.async', 'js.let', 'js.log'], [out('Shows `[57,59]`', '[57,59]'), pattern('Uses for await', r'for\s+await', 'Use `for await`.')], ['Decode each chunk.']),
], [('How do you read a response as it arrives?', '`for await (const chunk of res.body)`')])
