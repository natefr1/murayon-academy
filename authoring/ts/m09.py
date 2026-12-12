# TypeScript Module 9: backend architecture.
MOD[0] = 'ts-m09'

CONCEPTS.update({
    'ts.layers': 'layered architecture: handler, service, repository',
    'ts.repository': 'repository interfaces',
    'ts.di': 'dependency injection',
    'ts.errors': 'typed error classes',
    'ts.middleware': 'typed middleware pipelines',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Layers', 15, ['ts.layers'], [
    teach('Who does what', '''
        A maintainable backend separates concerns:

        ```text
        HTTP handler  →  parse/validate input, shape the response
        Service       →  business rules ("price must be positive")
        Repository    →  storage (SQL, files, memory)
        ```

        Each layer talks to the next through **types**, so you can swap one (Postgres for memory in tests) without touching the others.
    '''),
    read('Three tiny layers', [
        line('const store: number[] = [];', 'Repository: storage.'),
        line('const service = { addLap(secs: number): number { if (secs <= 0) throw new Error("bad lap"); store.push(secs); return store.length; } };', 'Service: rules.'),
        line('const handler = (body: { secs: number }): string => `lap #${service.addLap(body.secs)}`;', 'Handler: HTTP shape.'),
        line('console.log(handler({ secs: 58 }), handler({ secs: 61 }));', '', ('What shows?', ['`lap #1 lap #2`', '`lap #1 lap #1`'], 0, '')),
    ], output='lap #1 lap #2'),
    teach('Rules live in the service', '''
        The handler doesn't know about storage; the repository doesn't know about business rules. When a rule changes, you edit one place.
    '''),
    read('Folder layout (reference)', [
        line('src/routes/laps.ts        // handlers', ''),
        line('src/services/lapService.ts // rules', ''),
        line('src/repos/lapRepo.ts       // storage', ''),
        line('src/types.ts               // shared contracts', ''),
    ], intro='A typical layout: read along.'),
    quiz(
        ('Where does "price must be positive" belong?', ['Service', 'Repository'], 0, ''),
        ('What does the repository know?', ['How to store and load', 'HTTP status codes'], 0, ''),
    ),
    typealong('Parts backend', '''
        ```
        201 #1 turbo
        400 price must be positive
        ```
    ''', ['ts.layers', 'ts.interface', 'ts.api-types'], [
        walk('Write the repository: `interface Part { id: number; name: string; price: number; }` and `const repo` with `insert(p: Omit<Part, "id">): Part`', '', '',
             'interface Part {\n  id: number;\n  name: string;\n  price: number;\n}\nconst rows: Part[] = [];\nconst repo = {\n  insert(p: Omit<Part, "id">): Part {\n    const row = { id: rows.length + 1, ...p };\n    rows.push(row);\n    return row;\n  },\n};', '',
             [probe('repo', 'repo.insert({ name: "x", price: 1 }).id', '1', 'Write insert.')]),
        walk('Write the service `create(name: string, price: number): Part` throwing on price ≤ 0', '', '',
             'const service = {\n  create(name: string, price: number): Part {\n    if (price <= 0) throw new Error("price must be positive");\n    return repo.insert({ name, price });\n  },\n};', '',
             [pattern('service', r'const\s+service\s*=', 'Write the service.')]),
        walk('Write `handle(body: { name: string; price: number }): string` returning `201 #id name` or `400 message`; call it twice', '', '',
             'rows.length = 0;\nfunction handle(body: { name: string; price: number }): string {\n  try {\n    const p = service.create(body.name, body.price);\n    return `201 #${p.id} ${p.name}`;\n  } catch (e) {\n    return `400 ${e instanceof Error ? e.message : "error"}`;\n  }\n}\nconsole.log(handle({ name: "turbo", price: 900 }));\nconsole.log(handle({ name: "free", price: 0 }));', '`rows.length = 0` clears the probe\'s test row.',
             [out('layers', '201 #1 turbo\n400 price must be positive')]),
    ]),
    assignment('Laps backend', '''
        Build the same three layers for laps: a repository storing `{ id, driver, secs }`, a service rejecting `secs <= 0` with `"secs must be positive"`, and a handler returning `201 #id driver` or `400 message`. Log the handler for Ava 58 and Sam -1.
    ''', ['Shows `201 #1 Ava` then `400 secs must be positive`'],
        'interface Lap {\n  id: number;\n  driver: string;\n  secs: number;\n}\nconst rows: Lap[] = [];\nconst repo = {\n  insert(l: Omit<Lap, "id">): Lap {\n    const row = { id: rows.length + 1, ...l };\n    rows.push(row);\n    return row;\n  },\n};\nconst service = {\n  create(driver: string, secs: number): Lap {\n    if (secs <= 0) throw new Error("secs must be positive");\n    return repo.insert({ driver, secs });\n  },\n};\nfunction handle(body: { driver: string; secs: number }): string {\n  try {\n    const l = service.create(body.driver, body.secs);\n    return `201 #${l.id} ${l.driver}`;\n  } catch (e) {\n    return `400 ${e instanceof Error ? e.message : "error"}`;\n  }\n}\nconsole.log(handle({ driver: "Ava", secs: 58 }));\nconsole.log(handle({ driver: "Sam", secs: -1 }));',
        ['ts.layers', 'ts.interface', 'ts.utility'], [out('Shows `201 #1 Ava` then `400 secs must be positive`', '201 #1 Ava\n400 secs must be positive')], ['Mirror the parts backend.']),
], [('Name the three backend layers.', 'Handler, service, repository.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Repository interfaces', 12, ['ts.repository'], [
    teach('Program to an interface', '''
        The service shouldn't care **how** data is stored:

        ```ts
        interface LapRepo {
          add(lap: NewLap): Promise<Lap>;
          byDriver(driver: string): Promise<Lap[]>;
        }
        ```

        `PostgresLapRepo` and `MemoryLapRepo` both `implements LapRepo`. Tests use memory; production uses Postgres.
    '''),
    read('implements', [
        line('interface Store { get(k: string): number | undefined; set(k: string, v: number): void; }', ''),
        line('class MemoryStore implements Store {', 'The compiler checks every method is present and typed right.'),
        line('  private m = new Map<string, number>();', ''),
        line('  get(k: string) { return this.m.get(k); }', ''),
        line('  set(k: string, v: number) { this.m.set(k, v); }', ''),
        line('}', ''),
        line('const s: Store = new MemoryStore();', ''),
        line('s.set("hp", 255);', ''),
        line('console.log(s.get("hp"));', '', ('What shows?', ['`255`', '`undefined`'], 0, '')),
    ], output='255'),
    teach('Async by default', '''
        Real storage is async, so repository methods return `Promise`. Make the memory version async too: then swapping implementations never changes calling code.
    '''),
    read('Generic repository', [
        line('interface Repo<T extends { id: number }> { save(item: T): void; find(id: number): T | undefined; }', ''),
        line('const cars: Repo<{ id: number; model: string }> = (() => { const m = new Map<number, { id: number; model: string }>(); return { save: (i) => void m.set(i.id, i), find: (id) => m.get(id) }; })();', ''),
        line('cars.save({ id: 1, model: "RX-7" });', ''),
        line('console.log(cars.find(1)?.model);', '', ('What shows?', ['`RX-7`', '`undefined`'], 0, '')),
    ], output='RX-7'),
    quiz(
        ('What does `implements` check?', ['The class matches the interface', 'Nothing at compile time'], 0, ''),
        ('Why keep memory repos async too?', ['Swapping implementations doesn\'t change callers', 'Speed'], 0, ''),
    ),
    typealong('Lap repository', '''
        ```
        Ava: 58, 57
        Sam: none
        ```
    ''', ['ts.repository', 'ts.async-types', 'ts.interface'], [
        walk('Declare `interface Lap { driver: string; secs: number; }` and `interface LapRepo { add(l: Lap): Promise<void>; byDriver(d: string): Promise<Lap[]>; }`', '', '',
             'interface Lap {\n  driver: string;\n  secs: number;\n}\ninterface LapRepo {\n  add(l: Lap): Promise<void>;\n  byDriver(d: string): Promise<Lap[]>;\n}', '',
             [pattern('repo', r'interface\s+LapRepo\s*\{', 'Declare the interface.')]),
        walk('Write `class MemoryLapRepo implements LapRepo`', '', '',
             'class MemoryLapRepo implements LapRepo {\n  private laps: Lap[] = [];\n  async add(l: Lap): Promise<void> {\n    this.laps.push(l);\n  }\n  async byDriver(d: string): Promise<Lap[]> {\n    return this.laps.filter((l) => l.driver === d);\n  }\n}', '',
             [pattern('class', r'class\s+MemoryLapRepo\s+implements\s+LapRepo', 'Implement the interface.')]),
        walk('Write `report(repo: LapRepo, d: string): Promise<string>`; add two Ava laps and log Ava and Sam', '', '',
             'async function report(repo: LapRepo, d: string): Promise<string> {\n  const laps = await repo.byDriver(d);\n  return `${d}: ${laps.length ? laps.map((l) => l.secs).join(", ") : "none"}`;\n}\nconst repo: LapRepo = new MemoryLapRepo();\nawait repo.add({ driver: "Ava", secs: 58 });\nawait repo.add({ driver: "Ava", secs: 57 });\nconsole.log(await report(repo, "Ava"));\nconsole.log(await report(repo, "Sam"));', '',
             [out('report', 'Ava: 58, 57\nSam: none')]),
    ]),
    assignment('Car repository', '''
        Declare `interface CarRepo { save(model: string): Promise<number>; count(): Promise<number>; }` and `class MemoryCarRepo implements CarRepo` (save returns the new count). Save RX-7 and S13 then log `count()`.
    ''', ['Shows `2`', 'Implements the interface'],
        'interface CarRepo {\n  save(model: string): Promise<number>;\n  count(): Promise<number>;\n}\nclass MemoryCarRepo implements CarRepo {\n  private cars: string[] = [];\n  async save(model: string): Promise<number> {\n    this.cars.push(model);\n    return this.cars.length;\n  }\n  async count(): Promise<number> {\n    return this.cars.length;\n  }\n}\nconst repo: CarRepo = new MemoryCarRepo();\nawait repo.save("RX-7");\nawait repo.save("S13");\nconsole.log(await repo.count());',
        ['ts.repository', 'ts.async-types'], [out('Shows `2`', '2'), pattern('Implements the interface', r'implements\s+CarRepo', 'Use `implements`.')], ['Same as MemoryLapRepo.']),
], [('Why put a repository behind an interface?', 'So storage can be swapped (memory in tests, a DB in production).')])

# ---------------------------------------------------------------- 3
lesson(3, 'Dependency injection', 12, ['ts.di'], [
    teach('Pass dependencies in', '''
        Instead of a service creating its own database, **pass it in**:

        ```ts
        class LapService {
          constructor(private repo: LapRepo, private clock: () => Date) {}
        }
        new LapService(new PostgresLapRepo(pool), () => new Date());
        new LapService(new MemoryLapRepo(), () => fixedDate);   // in tests
        ```

        No framework needed: constructors and interfaces are enough. `private repo` in the constructor declares and stores the field.
    '''),
    read('Injecting a clock', [
        line('class Greeter {', ''),
        line('  constructor(private hour: () => number) {}', ''),
        line('  greet(): string { return this.hour() < 12 ? "Morning" : "Afternoon"; }', ''),
        line('}', ''),
        line('console.log(new Greeter(() => 9).greet(), new Greeter(() => 15).greet());', 'Tests control time.', ('What shows?', ['`Morning Afternoon`', '`Afternoon Morning`'], 0, '')),
    ], output='Morning Afternoon'),
    teach('Composition root', '''
        Wire everything in **one place** (often `main.ts`): create the pool, repos, services, then the server. Everything else just receives what it needs.
    '''),
    read('Wiring', [
        line('const repo = new PostgresLapRepo(pool);', ''),
        line('const service = new LapService(repo, () => new Date());', ''),
        line('const app = createServer({ laps: service });', ''),
    ], intro='A composition root: read along.'),
    quiz(
        ('What is dependency injection?', ['Passing dependencies in rather than creating them inside', 'A library'], 0, ''),
        ('Biggest benefit?', ['Easy testing with fakes', 'Smaller code'], 0, ''),
    ),
    typealong('Service with injected deps', '''
        ```
        Ava 58 at 10:00
        rejected: too slow
        ```
    ''', ['ts.di', 'ts.repository', 'ts.async-types'], [
        walk('Declare `interface LapRepo { add(s: string): Promise<void>; }` and `class LapService` with injected `repo`, `clock: () => string` and `limit: number`', '', '',
             'interface LapRepo {\n  add(s: string): Promise<void>;\n}\nclass LapService {\n  constructor(\n    private repo: LapRepo,\n    private clock: () => string,\n    private limit: number,\n  ) {}\n  async record(driver: string, secs: number): Promise<string> {\n    if (secs > this.limit) return "rejected: too slow";\n    const line = `${driver} ${secs} at ${this.clock()}`;\n    await this.repo.add(line);\n    return line;\n  }\n}', '',
             [pattern('ctor', r'constructor\s*\(\s*private\s+repo\s*:\s*LapRepo', 'Inject via the constructor.')]),
        walk('Wire it with a fake repo and a fixed clock `"10:00"`, limit 90; record Ava 58 and Sam 120', '', '',
             'const saved: string[] = [];\nconst fakeRepo: LapRepo = { add: async (s) => void saved.push(s) };\nconst service = new LapService(fakeRepo, () => "10:00", 90);\nconsole.log(await service.record("Ava", 58));\nconsole.log(await service.record("Sam", 120));', '',
             [out('di', 'Ava 58 at 10:00\nrejected: too slow')]),
    ]),
    assignment('Injected pricing', '''
        Write `class Pricing { constructor(private taxRate: number, private round: (n: number) => number) {} total(price: number): number { ... } }` returning `round(price * (1 + taxRate))`. Create it with 0.0825 and `Math.round`, and log `total(900)`.
    ''', ['Shows `974`', 'Injects dependencies through the constructor'],
        'class Pricing {\n  constructor(\n    private taxRate: number,\n    private round: (n: number) => number,\n  ) {}\n  total(price: number): number {\n    return this.round(price * (1 + this.taxRate));\n  }\n}\nconsole.log(new Pricing(0.0825, Math.round).total(900));',
        ['ts.di'], [out('Shows `974`', '974'), pattern('Injects dependencies through the constructor', r'constructor\s*\(\s*private', 'Use constructor parameter properties.')], ['900 × 1.0825 = 974.25.']),
], [('What is a composition root?', 'The one place where all dependencies are created and wired.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Typed errors', 12, ['ts.errors'], [
    teach('Error classes with meaning', '''
        ```ts
        class NotFoundError extends Error {
          readonly status = 404;
          constructor(what: string) { super(`${what} not found`); this.name = "NotFoundError"; }
        }
        ```

        The service throws meaningful errors; one place (the handler or an error middleware) maps them to HTTP responses with `instanceof`.
    '''),
    read('Mapping errors', [
        line('class NotFound extends Error { readonly status = 404; }', ''),
        line('class Invalid extends Error { readonly status = 400; }', ''),
        line('const toStatus = (e: unknown): number => (e instanceof NotFound || e instanceof Invalid ? e.status : 500);', ''),
        line('console.log(toStatus(new NotFound("x")), toStatus(new Error("boom")));', '', ('What shows?', ['`404 500`', '`500 500`'], 0, '')),
    ], output='404 500'),
    teach('A shared base class', '''
        ```ts
        abstract class AppError extends Error {
          abstract readonly status: number;
        }
        ```

        One `instanceof AppError` check handles them all; anything else is a real bug → 500, logged.
    '''),
    read('Abstract base', [
        line('abstract class AppError extends Error { abstract readonly status: number; }', ''),
        line('class Conflict extends AppError { readonly status = 409; }', ''),
        line('const e: unknown = new Conflict("taken");', ''),
        line('console.log(e instanceof AppError ? `${e.status} ${e.message}` : 500);', '', ('What shows?', ['`409 taken`', '`500`'], 0, '')),
    ], output='409 taken'),
    quiz(
        ('Where are errors mapped to HTTP status?', ['One place: handler/error middleware', 'In every repository'], 0, ''),
        ('Unknown errors should become...', ['500 and be logged', '200'], 0, ''),
    ),
    typealong('Error mapping', '''
        ```
        404 car 9 not found
        400 hp must be positive
        500 internal error
        ```
    ''', ['ts.errors', 'ts.unknown'], [
        walk('Declare `abstract class AppError extends Error { abstract readonly status: number; }` and subclasses `NotFound` (404) and `Invalid` (400)', '', '',
             'abstract class AppError extends Error {\n  abstract readonly status: number;\n}\nclass NotFound extends AppError {\n  readonly status = 404;\n}\nclass Invalid extends AppError {\n  readonly status = 400;\n}', '',
             [pattern('errors', r'abstract\s+class\s+AppError\s+extends\s+Error', 'Declare the base class.')]),
        walk('Write `respond(fn: () => string): string` mapping AppError to `status message` and anything else to `500 internal error`; try three failing calls', '', '',
             'function respond(fn: () => string): string {\n  try {\n    return `200 ${fn()}`;\n  } catch (e) {\n    if (e instanceof AppError) return `${e.status} ${e.message}`;\n    return "500 internal error";\n  }\n}\nconsole.log(respond(() => { throw new NotFound("car 9 not found"); }));\nconsole.log(respond(() => { throw new Invalid("hp must be positive"); }));\nconsole.log(respond(() => { throw new TypeError("oops"); }));', '',
             [out('mapping', '404 car 9 not found\n400 hp must be positive\n500 internal error')]),
    ]),
    assignment('Conflict error', '''
        Declare `AppError` as above and `class Conflict extends AppError { readonly status = 409; }`. Write `register(name: string, taken: string[]): string` throwing `new Conflict(`${name} taken`)` if present, else returning `ok`. Wrap two calls (Ava, with taken `["Ava"]`; Sam) in try/catch and log `ok` or `status message`.
    ''', ['Shows `409 Ava taken` then `ok`'],
        'abstract class AppError extends Error {\n  abstract readonly status: number;\n}\nclass Conflict extends AppError {\n  readonly status = 409;\n}\nfunction register(name: string, taken: string[]): string {\n  if (taken.includes(name)) throw new Conflict(`${name} taken`);\n  return "ok";\n}\nfor (const n of ["Ava", "Sam"]) {\n  try {\n    console.log(register(n, ["Ava"]));\n  } catch (e) {\n    if (e instanceof AppError) console.log(`${e.status} ${e.message}`);\n  }\n}',
        ['ts.errors'], [out('Shows `409 Ava taken` then `ok`', '409 Ava taken\nok')], ['Same base class.']),
], [('Why typed error classes?', 'Services throw meaning; one place maps them to responses.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Middleware', 15, ['ts.middleware'], [
    teach('A pipeline of functions', '''
        Express, Koa and Hono all use **middleware**: functions that run before the handler and can stop the request or add data.

        ```ts
        type Middleware = (ctx: Ctx, next: () => Promise<void>) => Promise<void>;
        ```

        Typical ones: logging, auth, rate limiting, error handling.
    '''),
    read('Compose', [
        line('type Ctx = { log: string[] };', ''),
        line('type Mw = (ctx: Ctx, next: () => Promise<void>) => Promise<void>;', ''),
        line('const run = async (mws: Mw[], ctx: Ctx, i = 0): Promise<void> => { if (i < mws.length) await mws[i](ctx, () => run(mws, ctx, i + 1)); };', ''),
        line('const ctx: Ctx = { log: [] };', ''),
        line('await run([async (c, n) => { c.log.push("a"); await n(); c.log.push("a2"); }, async (c) => { c.log.push("b"); }], ctx);', ''),
        line('console.log(ctx.log.join(" "));', 'Code after `next()` runs on the way back out.', ('What shows?', ['`a b a2`', '`a a2 b`'], 0, '')),
    ], output='a b a2'),
    teach('Typing context additions', '''
        Auth middleware adds `ctx.user`. Type it as optional on the base context, or (in frameworks like Hono) through generics so later handlers know `user` exists.
    '''),
    read('Stopping early', [
        line('type Ctx = { token?: string; status: number };', ''),
        line('const auth = async (c: Ctx, next: () => Promise<void>) => { if (!c.token) { c.status = 401; return; } await next(); };', 'Not calling next() stops the chain.'),
        line('const c: Ctx = { status: 200 };', ''),
        line('await auth(c, async () => {});', ''),
        line('console.log(c.status);', '', ('What shows?', ['`401`', '`200`'], 0, '')),
    ], output='401'),
    quiz(
        ('How does middleware stop a request?', ['By not calling next()', 'By throwing always'], 0, ''),
        ('Code after `await next()` runs...', ['after later middleware finishes', 'never'], 0, ''),
    ),
    typealong('Auth pipeline', '''
        ```
        200 hello Ava (log: GET /me)
        401 (log: GET /me)
        ```
    ''', ['ts.middleware', 'ts.async-types', 'ts.alias'], [
        walk('Declare `type Ctx = { path: string; token?: string; user?: string; status: number; body: string; log: string[] };`, `type Mw = ...` and `run`', '', '',
             'type Ctx = { path: string; token?: string; user?: string; status: number; body: string; log: string[] };\ntype Mw = (ctx: Ctx, next: () => Promise<void>) => Promise<void>;\nasync function run(mws: Mw[], ctx: Ctx, i = 0): Promise<void> {\n  if (i < mws.length) await mws[i](ctx, () => run(mws, ctx, i + 1));\n}', '',
             [pattern('types', r'type\s+Mw\s*=', 'Declare the middleware type.')]),
        walk('Write `logger`, `auth` (token `"t-ava"` → user Ava, else 401) and `handler`', '', '',
             'const logger: Mw = async (c, next) => {\n  c.log.push(`GET ${c.path}`);\n  await next();\n};\nconst auth: Mw = async (c, next) => {\n  if (c.token !== "t-ava") {\n    c.status = 401;\n    return;\n  }\n  c.user = "Ava";\n  await next();\n};\nconst handler: Mw = async (c) => {\n  c.status = 200;\n  c.body = `hello ${c.user}`;\n};', '',
             [pattern('mws', r'const\s+auth\s*:\s*Mw', 'Type each as Mw.')]),
        walk('Run the pipeline with and without the token; log status, body and log', '', '',
             'for (const token of ["t-ava", undefined]) {\n  const ctx: Ctx = { path: "/me", token, status: 0, body: "", log: [] };\n  await run([logger, auth, handler], ctx);\n  console.log(`${ctx.status}${ctx.body ? " " + ctx.body : ""} (log: ${ctx.log.join(", ")})`);\n}', '',
             [out('pipeline', '200 hello Ava (log: GET /me)\n401 (log: GET /me)')]),
    ]),
    assignment('Timing middleware', '''
        Reuse the walkthrough's `Ctx`-style pattern with `type Ctx = { steps: string[] };` and `type Mw`. Write `timer` that pushes `"start"`, awaits next, then pushes `"end"`, and `work` that pushes `"work"`. Run `[timer, work]` and log the steps joined with `>`.
    ''', ['Shows `start>work>end`'],
        'type Ctx = { steps: string[] };\ntype Mw = (ctx: Ctx, next: () => Promise<void>) => Promise<void>;\nasync function run(mws: Mw[], ctx: Ctx, i = 0): Promise<void> {\n  if (i < mws.length) await mws[i](ctx, () => run(mws, ctx, i + 1));\n}\nconst timer: Mw = async (c, next) => {\n  c.steps.push("start");\n  await next();\n  c.steps.push("end");\n};\nconst work: Mw = async (c) => {\n  c.steps.push("work");\n};\nconst ctx: Ctx = { steps: [] };\nawait run([timer, work], ctx);\nconsole.log(ctx.steps.join(">"));',
        ['ts.middleware', 'ts.async-types'], [out('Shows `start>work>end`', 'start>work>end')], ['Push after `await next()`.']),
], [('What is middleware?', 'Functions in a pipeline that run before the handler and may stop or enrich the request.')])
