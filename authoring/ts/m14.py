# TypeScript Module 14: production engineering.
MOD[0] = 'ts-m14'

CONCEPTS.update({
    'ts.config': 'validated configuration',
    'ts.logging': 'structured logging',
    'ts.retry': 'retries with backoff and timeouts',
    'ts.perf': 'performance: memoisation and measuring',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Validated configuration', 12, ['ts.config'], [
    teach('Fail at startup, not at 3 a.m.', '''
        Environment variables are strings (or missing). Parse them **once at startup** into a typed config object and crash immediately if anything is wrong:

        ```ts
        const config = loadConfig(process.env);   // throws listing every problem
        config.port;   // number, guaranteed
        ```

        Never read `process.env.X` scattered through the code.
    '''),
    read('Parsing env strings', [
        line('const env: Record<string, string | undefined> = { PORT: "8080" };', 'A stand-in for process.env.'),
        line('const port = Number(env.PORT ?? "3000");', ''),
        line('console.log(Number.isInteger(port) ? port : "bad port");', '', ('What shows?', ['`8080`', '`3000`'], 0, '')),
    ], output='8080'),
    teach('Freeze it', '''
        Return `Readonly<Config>` (or `Object.freeze`) so nothing changes config at run time. Secrets (API keys) come from env or a secret manager, never source code.
    '''),
    read('Collect all problems', [
        line('const problems: string[] = [];', ''),
        line('const env: Record<string, string | undefined> = { PORT: "abc" };', ''),
        line('if (!env.DATABASE_URL) problems.push("DATABASE_URL missing");', ''),
        line('if (Number.isNaN(Number(env.PORT))) problems.push("PORT must be a number");', ''),
        line('console.log(problems.length);', '', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    quiz(
        ('When should config be validated?', ['Once, at startup', 'Whenever a value is used'], 0, ''),
        ('Type of raw env values?', ['`string | undefined`', '`number`'], 0, ''),
    ),
    typealong('loadConfig', '''
        ```
        ok: port 8080, prod true
        config errors: DATABASE_URL missing; PORT must be a number
        ```
    ''', ['ts.config', 'ts.utility', 'ts.validator'], [
        walk('Declare `interface Config { port: number; databaseUrl: string; production: boolean; }` and `loadConfig(env: Record<string, string | undefined>): Readonly<Config>` throwing all problems', '', '',
             'interface Config {\n  port: number;\n  databaseUrl: string;\n  production: boolean;\n}\nfunction loadConfig(env: Record<string, string | undefined>): Readonly<Config> {\n  const problems: string[] = [];\n  const port = Number(env.PORT ?? "3000");\n  if (!env.DATABASE_URL) problems.push("DATABASE_URL missing");\n  if (!Number.isInteger(port)) problems.push("PORT must be a number");\n  if (problems.length) throw new Error(`config errors: ${problems.join("; ")}`);\n  return Object.freeze({ port, databaseUrl: env.DATABASE_URL as string, production: env.NODE_ENV === "production" });\n}', '',
             [pattern('config', r'Readonly\s*<\s*Config\s*>', 'Return Readonly<Config>.')]),
        walk('Load a good env and a bad one; log the result or the error message', '', '',
             'const envs: Record<string, string | undefined>[] = [\n  { PORT: "8080", DATABASE_URL: "postgres://db", NODE_ENV: "production" },\n  { PORT: "abc" },\n];\nfor (const env of envs) {\n  try {\n    const c = loadConfig(env);\n    console.log(`ok: port ${c.port}, prod ${c.production}`);\n  } catch (e) {\n    console.log(e instanceof Error ? e.message : e);\n  }\n}', '',
             [out('config', 'ok: port 8080, prod true\nconfig errors: DATABASE_URL missing; PORT must be a number')]),
    ]),
    assignment('API key config', '''
        Write `loadKeys(env: Record<string, string | undefined>): Readonly<{ apiKey: string; timeoutMs: number }>` requiring `API_KEY` (error `API_KEY missing`) and defaulting `TIMEOUT_MS` to 5000. Log `timeoutMs` for `{ API_KEY: "k" }`, then try `{}` and log the error message.
    ''', ['Shows `5000` then `API_KEY missing`'],
        'function loadKeys(env: Record<string, string | undefined>): Readonly<{ apiKey: string; timeoutMs: number }> {\n  if (!env.API_KEY) throw new Error("API_KEY missing");\n  return Object.freeze({ apiKey: env.API_KEY, timeoutMs: Number(env.TIMEOUT_MS ?? "5000") });\n}\nconsole.log(loadKeys({ API_KEY: "k" }).timeoutMs);\ntry {\n  loadKeys({});\n} catch (e) {\n  console.log(e instanceof Error ? e.message : e);\n}',
        ['ts.config', 'ts.utility'], [out('Shows `5000` then `API_KEY missing`', '5000\nAPI_KEY missing')], ['`??` for the default.']),
], [('Why validate config at startup?', 'So the app fails immediately with clear errors instead of later.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Structured logging', 12, ['ts.logging'], [
    teach('Logs machines can read', '''
        `console.log("user 7 bought turbo")` is hard to search. Production apps log **JSON** with fields:

        ```json
        {"level":"info","msg":"order placed","userId":7,"part":"turbo","ms":42}
        ```

        Tools (Datadog, Grafana Loki) filter by field: every error for user 7, slow requests over 500 ms. Libraries: `pino`, `winston`.
    '''),
    read('A JSON line', [
        line('type Level = "debug" | "info" | "warn" | "error";', ''),
        line('const log = (level: Level, msg: string, fields: Record<string, unknown> = {}) => console.log(JSON.stringify({ level, msg, ...fields }));', ''),
        line('log("info", "lap recorded", { driver: "Ava", secs: 58 });', '', ('What shows?', ['`{"level":"info","msg":"lap recorded","driver":"Ava","secs":58}`', '`lap recorded`'], 0, '')),
    ], output='{"level":"info","msg":"lap recorded","driver":"Ava","secs":58}'),
    teach('Levels and child loggers', '''
        Set a minimum level (debug in dev, info in production). A **child logger** carries context (request id, user id) into every line it writes, so one request's logs can be followed end to end. Never log secrets or passwords.
    '''),
    read('Level filtering', [
        line('const order = { debug: 0, info: 1, warn: 2, error: 3 } as const;', ''),
        line('const min: keyof typeof order = "warn";', ''),
        line('const shown = (["debug", "info", "warn", "error"] as const).filter((l) => order[l] >= order[min]);', ''),
        line('console.log(shown);', '', ('What shows?', ["`[ 'warn', 'error' ]`", "`[ 'error' ]`"], 0, '')),
    ], output="[ 'warn', 'error' ]"),
    quiz(
        ('Why JSON logs?', ['Tools can search and filter by field', 'They look nicer'], 0, ''),
        ('What does a child logger add?', ['Shared context fields on every line', 'Colours'], 0, ''),
    ),
    typealong('Logger with children', '''
        ```
        {"level":"info","msg":"request","reqId":"r1","path":"/laps"}
        {"level":"error","msg":"db timeout","reqId":"r1","ms":5000}
        ```
    ''', ['ts.logging', 'ts.enum-const', 'ts.keyof'], [
        walk('Write `class Logger` with constructor `(min: Level, context: Record<string, unknown> = {})`, a `log` method that filters by level, and `child(extra)`', '', '',
             'const LEVELS = { debug: 0, info: 1, warn: 2, error: 3 } as const;\ntype Level = keyof typeof LEVELS;\nclass Logger {\n  constructor(\n    private min: Level,\n    private context: Record<string, unknown> = {},\n  ) {}\n  log(level: Level, msg: string, fields: Record<string, unknown> = {}): void {\n    if (LEVELS[level] < LEVELS[this.min]) return;\n    console.log(JSON.stringify({ level, msg, ...this.context, ...fields }));\n  }\n  child(extra: Record<string, unknown>): Logger {\n    return new Logger(this.min, { ...this.context, ...extra });\n  }\n}', '',
             [pattern('logger', r'child\s*\(\s*extra', 'Write child().')]),
        walk('Make a root logger at `info`, a child with `reqId: "r1"`, and log a debug (hidden), an info and an error', '', '',
             'const root = new Logger("info");\nconst req = root.child({ reqId: "r1" });\nreq.log("debug", "parsing body");\nreq.log("info", "request", { path: "/laps" });\nreq.log("error", "db timeout", { ms: 5000 });', '',
             [out('logs', '{"level":"info","msg":"request","reqId":"r1","path":"/laps"}\n{"level":"error","msg":"db timeout","reqId":"r1","ms":5000}')]),
    ]),
    assignment('Warn logger', '''
        Write `logAt(min: "info" | "warn", level: "info" | "warn", msg: string): void` printing `JSON.stringify({ level, msg })` only when the level is at least `min`. Call it with min `warn` for an info `"ok"` and a warn `"slow"`.
    ''', ['Shows only `{"level":"warn","msg":"slow"}`'],
        'const rank = { info: 1, warn: 2 } as const;\nfunction logAt(min: "info" | "warn", level: "info" | "warn", msg: string): void {\n  if (rank[level] >= rank[min]) console.log(JSON.stringify({ level, msg }));\n}\nlogAt("warn", "info", "ok");\nlogAt("warn", "warn", "slow");',
        ['ts.logging', 'ts.enum-const'], [out('Shows only `{"level":"warn","msg":"slow"}`', '{"level":"warn","msg":"slow"}')], ['Compare ranks.']),
], [('What is structured logging?', 'Logging JSON objects with fields instead of free text.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Retries and timeouts', 15, ['ts.retry'], [
    teach('Networks fail', '''
        Calls to other services fail transiently. Production code:

        - **Times out** slow calls instead of waiting forever.
        - **Retries** with **exponential backoff** (100 ms, 200 ms, 400 ms…) plus jitter, so a recovering service isn't stampeded.
        - Gives up after N attempts and reports the last error.

        Only retry **safe** operations (reads, or writes with idempotency keys).
    '''),
    read('Backoff delays', [
        line('const delays = [0, 1, 2, 3].map((attempt) => 100 * 2 ** attempt);', ''),
        line('console.log(delays);', '', ('What shows?', ['`[ 100, 200, 400, 800 ]`', '`[ 100, 100, 100, 100 ]`'], 0, '')),
    ], output='[ 100, 200, 400, 800 ]'),
    teach('A generic retry', '''
        ```ts
        async function retry<T>(fn: () => Promise<T>, attempts: number, baseMs: number): Promise<T>
        ```

        Generic over `T`, so `retry(() => fetchLaps())` returns `Promise<Lap[]>`.
    '''),
    read('Timeout with Promise.race', [
        line('const timeout = <T>(p: Promise<T>, ms: number): Promise<T> => Promise.race([p, new Promise<T>((_, rej) => setTimeout(() => rej(new Error("timeout")), ms))]);', ''),
        line('const slow = new Promise<string>((r) => setTimeout(() => r("done"), 50));', ''),
        line('try { console.log(await timeout(slow, 10)); } catch (e) { console.log((e as Error).message); }', '', ('What shows?', ['`timeout`', '`done`'], 0, '')),
    ], output='timeout'),
    quiz(
        ('Exponential backoff after 100 ms goes...', ['200, 400, 800', '100, 100, 100'], 0, ''),
        ('Which operations are safe to retry?', ['Reads and idempotent writes', 'Any payment'], 0, ''),
    ),
    typealong('Flaky service', '''
        ```
        attempt 1 failed: 503
        attempt 2 failed: 503
        ok on attempt 3: 255 hp
        ```
    ''', ['ts.retry', 'ts.async-types', 'ts.generic-fn'], [
        walk('Write `retry<T>(fn: (attempt: number) => Promise<T>, attempts: number, baseMs: number): Promise<T>` with exponential backoff and a log per failure', '', '',
             'const sleep = (ms: number): Promise<void> => new Promise((r) => setTimeout(r, ms));\nasync function retry<T>(fn: (attempt: number) => Promise<T>, attempts: number, baseMs: number): Promise<T> {\n  let last: unknown;\n  for (let i = 1; i <= attempts; i++) {\n    try {\n      return await fn(i);\n    } catch (e) {\n      last = e;\n      console.log(`attempt ${i} failed: ${e instanceof Error ? e.message : e}`);\n      await sleep(baseMs * 2 ** (i - 1));\n    }\n  }\n  throw last;\n}', '',
             [pattern('retry', r'async\s+function\s+retry\s*<\s*T\s*>', 'Make retry generic.')]),
        walk('Call a fake service that fails with `503` twice then returns 255; log the success', '', '',
             'const hp = await retry(async (attempt) => {\n  if (attempt < 3) throw new Error("503");\n  return 255;\n}, 5, 1);\nconsole.log(`ok on attempt 3: ${hp} hp`);', 'A 1 ms base keeps the lesson fast.',
             [out('retry', 'attempt 1 failed: 503\nattempt 2 failed: 503\nok on attempt 3: 255 hp')]),
    ]),
    assignment('Give up', '''
        Copy `sleep` and `retry`. Call `retry` with 2 attempts and base 1 on a function that always throws `new Error("down")`, catch the final error, and log `` `gave up: ${message}` ``.
    ''', ['Shows two failure lines then `gave up: down`'],
        'const sleep = (ms: number): Promise<void> => new Promise((r) => setTimeout(r, ms));\nasync function retry<T>(fn: (attempt: number) => Promise<T>, attempts: number, baseMs: number): Promise<T> {\n  let last: unknown;\n  for (let i = 1; i <= attempts; i++) {\n    try {\n      return await fn(i);\n    } catch (e) {\n      last = e;\n      console.log(`attempt ${i} failed: ${e instanceof Error ? e.message : e}`);\n      await sleep(baseMs * 2 ** (i - 1));\n    }\n  }\n  throw last;\n}\ntry {\n  await retry(async () => {\n    throw new Error("down");\n  }, 2, 1);\n} catch (e) {\n  console.log(`gave up: ${e instanceof Error ? e.message : e}`);\n}',
        ['ts.retry', 'ts.async-types'], [out('Shows two failure lines then `gave up: down`', 'attempt 1 failed: down\nattempt 2 failed: down\ngave up: down')], ['Wrap the call in try/catch.']),
], [('What is exponential backoff?', 'Waiting longer (doubling) between each retry.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Performance', 12, ['ts.perf'], [
    teach('Measure, then optimise', '''
        Never guess where time goes. Measure with `performance.now()` (or a profiler), fix the hot spot, measure again.

        A common fix: **memoisation**, caching results of a pure function by its input:

        ```ts
        function memo<A extends string | number, R>(fn: (a: A) => R): (a: A) => R
        ```
    '''),
    read('Counting work', [
        line('let calls = 0;', ''),
        line('const fib = (n: number): number => { calls++; return n < 2 ? n : fib(n - 1) + fib(n - 2); };', ''),
        line('fib(20);', ''),
        line('console.log(calls);', 'Exponential: the same values recomputed again and again.', ('What shows?', ['`21891`', '`20`'], 0, '')),
    ], output='21891'),
    teach('Choose the right structure', '''
        - `array.includes` in a loop is O(n²); a `Set` makes lookups O(1).
        - Building strings in a loop: push to an array, then `join`.
        - Don't optimise code that runs once; optimise the loop that runs a million times.
    '''),
    read('Set lookups', [
        line('const banned = new Set(["spam", "scam"]);', ''),
        line('const words = ["race", "spam", "lap"];', ''),
        line('console.log(words.filter((w) => !banned.has(w)));', '', ('What shows?', ["`[ 'race', 'lap' ]`", "`[ 'spam' ]`"], 0, '')),
    ], output="[ 'race', 'lap' ]"),
    quiz(
        ('First step in optimising?', ['Measure', 'Rewrite in Rust'], 0, ''),
        ('When is memoisation safe?', ['For pure functions', 'For functions with side effects'], 0, ''),
    ),
    typealong('Memoised fib', '''
        ```
        6765
        calls 21
        ```
    ''', ['ts.perf', 'ts.generic-fn'], [
        walk('Write generic `memo<A extends string | number, R>(fn: (a: A) => R): (a: A) => R` using a Map', '', '',
             'function memo<A extends string | number, R>(fn: (a: A) => R): (a: A) => R {\n  const cache = new Map<A, R>();\n  return (a: A): R => {\n    const hit = cache.get(a);\n    if (hit !== undefined) return hit;\n    const r = fn(a);\n    cache.set(a, r);\n    return r;\n  };\n}', '',
             [pattern('memo', r'function\s+memo\s*<', 'Write the generic memo.')]),
        walk('Define a memoised `fib` counting calls; log `fib(20)` and the call count', '', '',
             'let calls = 0;\nconst fib: (n: number) => number = memo((n: number): number => {\n  calls++;\n  return n < 2 ? n : fib(n - 1) + fib(n - 2);\n});\nconsole.log(fib(20));\nconsole.log(`calls ${calls}`);', 'From 21,891 calls down to 21.',
             [out('memo', '6765\ncalls 21')]),
    ]),
    assignment('Memoised square', '''
        Copy `memo`. Wrap `(n: number) => { calls++; return n * n; }`, call it with 4, 4, 5, and log `` `${a + b + c} calls ${calls}` ``.
    ''', ['Shows `57 calls 2`'],
        'function memo<A extends string | number, R>(fn: (a: A) => R): (a: A) => R {\n  const cache = new Map<A, R>();\n  return (a: A): R => {\n    const hit = cache.get(a);\n    if (hit !== undefined) return hit;\n    const r = fn(a);\n    cache.set(a, r);\n    return r;\n  };\n}\nlet calls = 0;\nconst square = memo((n: number): number => {\n  calls++;\n  return n * n;\n});\nconst a = square(4);\nconst b = square(4);\nconst c = square(5);\nconsole.log(`${a + b + c} calls ${calls}`);',
        ['ts.perf', 'ts.generic-fn'], [out('Shows `57 calls 2`', '57 calls 2')], ['The second 4 is cached.']),
], [('What is memoisation?', 'Caching a pure function\'s results by input.')])
