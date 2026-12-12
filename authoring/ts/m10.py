# TypeScript Module 10: framework development.
MOD[0] = 'ts-m10'

CONCEPTS.update({
    'ts.emitter': 'typed event emitters',
    'ts.router': 'typed routers with path parameters',
    'ts.plugins': 'plugin systems',
    'ts.builder': 'fluent builders that track types',
})

# ---------------------------------------------------------------- 1
lesson(1, 'A typed event emitter', 15, ['ts.emitter'], [
    teach('Frameworks are built from typed pieces', '''
        Framework code is generic code that **app** code plugs into. The first building block: an event emitter whose events are declared in a type map:

        ```ts
        type Events = { lap: { secs: number }; pit: { tyre: string } };
        const bus = new Emitter<Events>();
        bus.on("lap", (e) => e.secs);     // e is { secs: number }
        bus.emit("pit", { secs: 1 });     // compile error
        ```
    '''),
    read('The core signature', [
        line('type Handler<T> = (data: T) => void;', ''),
        line('class Emitter<E> {', ''),
        line('  private handlers: { [K in keyof E]?: Handler<E[K]>[] } = {};', 'A mapped type: one handler list per event.'),
        line('  on<K extends keyof E>(name: K, h: Handler<E[K]>): void { (this.handlers[name] ??= []).push(h); }', ''),
        line('  emit<K extends keyof E>(name: K, data: E[K]): void { for (const h of this.handlers[name] ?? []) h(data); }', ''),
        line('}', ''),
        line('const bus = new Emitter<{ lap: number }>();', ''),
        line('bus.on("lap", (s) => console.log("lap", s));', ''),
        line('bus.emit("lap", 58);', '', ('What shows?', ['`lap 58`', 'Nothing'], 0, '')),
    ], output='lap 58'),
    teach('Unsubscribe', '''
        Return a function from `on` that removes the handler. That's how React effects clean up listeners: `useEffect(() => bus.on("lap", h), [])`.
    '''),
    read('??= ', [
        line('const lists: Record<string, number[] | undefined> = {};', ''),
        line('(lists.a ??= []).push(1);', '`??=` assigns only if currently null/undefined.'),
        line('(lists.a ??= []).push(2);', ''),
        line('console.log(lists.a);', '', ('What shows?', ['`[ 1, 2 ]`', '`[ 2 ]`'], 0, '')),
    ], output='[ 1, 2 ]'),
    quiz(
        ('What type maps event names to payloads?', ['A type like `{ lap: { secs: number } }`', 'An enum'], 0, ''),
        ('`E[K]` in `emit` is...', ['the payload type for event K', 'the handler list'], 0, ''),
    ),
    typealong('Race event bus', '''
        ```
        lap 58
        pit soft
        lap 57
        ```
    ''', ['ts.emitter', 'ts.mapped', 'ts.keyof', 'ts.generic-class'], [
        walk('Write `class Emitter<E>` with `on` (returning an unsubscribe function) and `emit`', '', '',
             'type Handler<T> = (data: T) => void;\nclass Emitter<E> {\n  private handlers: { [K in keyof E]?: Handler<E[K]>[] } = {};\n  on<K extends keyof E>(name: K, h: Handler<E[K]>): () => void {\n    const list = (this.handlers[name] ??= []);\n    list.push(h);\n    return () => {\n      list.splice(list.indexOf(h), 1);\n    };\n  }\n  emit<K extends keyof E>(name: K, data: E[K]): void {\n    for (const h of this.handlers[name] ?? []) h(data);\n  }\n}', '',
             [pattern('emitter', r'class\s+Emitter\s*<\s*E\s*>', 'Declare `Emitter<E>`.')]),
        walk('Create `Emitter<{ lap: { secs: number }; pit: { tyre: string } }>`, subscribe to both, and emit lap 58, pit soft, lap 57', '', '',
             'type RaceEvents = { lap: { secs: number }; pit: { tyre: string } };\nconst bus = new Emitter<RaceEvents>();\nbus.on("lap", (e) => console.log("lap", e.secs));\nbus.on("pit", (e) => console.log("pit", e.tyre));\nbus.emit("lap", { secs: 58 });\nbus.emit("pit", { tyre: "soft" });\nbus.emit("lap", { secs: 57 });', '',
             [out('bus', 'lap 58\npit soft\nlap 57')]),
    ]),
    assignment('Unsubscribe', '''
        Copy the walkthrough's `Emitter`. With events `{ ping: number }`, subscribe a handler that logs `` `ping ${n}` ``, emit 1, call the unsubscribe function, then emit 2.
    ''', ['Shows only `ping 1`'],
        'type Handler<T> = (data: T) => void;\nclass Emitter<E> {\n  private handlers: { [K in keyof E]?: Handler<E[K]>[] } = {};\n  on<K extends keyof E>(name: K, h: Handler<E[K]>): () => void {\n    const list = (this.handlers[name] ??= []);\n    list.push(h);\n    return () => {\n      list.splice(list.indexOf(h), 1);\n    };\n  }\n  emit<K extends keyof E>(name: K, data: E[K]): void {\n    for (const h of this.handlers[name] ?? []) h(data);\n  }\n}\nconst bus = new Emitter<{ ping: number }>();\nconst off = bus.on("ping", (n) => console.log(`ping ${n}`));\nbus.emit("ping", 1);\noff();\nbus.emit("ping", 2);',
        ['ts.emitter', 'ts.generic-class'], [out('Shows only `ping 1`', 'ping 1')], ['Call the function `on` returned.']),
], [('How does a typed emitter know payload types?', 'From an event map type indexed with `E[K]`.')])

# ---------------------------------------------------------------- 2
lesson(2, 'A typed router', 15, ['ts.router'], [
    teach('Params from the path string', '''
        Modern routers (Hono, tRPC-style) infer parameters from the route text:

        ```ts
        app.get("/cars/:id/parts/:part", (params) => params.id + params.part);
        ```

        The trick is a recursive template-literal type:

        ```ts
        type Params<P> = P extends `${string}:${infer Name}/${infer Rest}`
          ? { [K in Name | keyof Params<Rest>]: string }
          : P extends `${string}:${infer Name}` ? { [K in Name]: string } : {};
        ```
    '''),
    read('Inferring one param', [
        line('type Param<P> = P extends `${string}:${infer Name}` ? Name : never;', ''),
        line('type X = Param<"/cars/:id">;', '"id"'),
        line('const key: X = "id";', '`"model"` would not compile.'),
        line('console.log(key);', '', ('What shows?', ['`id`', '`:id`'], 0, '')),
    ], output='id'),
    teach('Matching at run time', '''
        The types give the editor autocomplete; at run time you still split the path and pair `:name` segments with values. Types and runtime must agree, which tests confirm.
    '''),
    read('Runtime matching', [
        line('function match(pattern: string, path: string): Record<string, string> | null {', ''),
        line('  const a = pattern.split("/"), b = path.split("/");', ''),
        line('  if (a.length !== b.length) return null;', ''),
        line('  const out: Record<string, string> = {};', ''),
        line('  for (let i = 0; i < a.length; i++) { if (a[i].startsWith(":")) out[a[i].slice(1)] = b[i]; else if (a[i] !== b[i]) return null; }', ''),
        line('  return out;', ''),
        line('}', ''),
        line('console.log(match("/cars/:id", "/cars/7"), match("/cars/:id", "/parts/7"));', '', ('What shows?', ["`{ id: '7' } null`", "`null { id: '7' }`"], 0, '')),
    ], output="{ id: '7' } null"),
    quiz(
        ('How are params inferred from "/cars/:id"?', ['Template literal types with infer', 'At run time only'], 0, ''),
        ('Do types replace runtime matching?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Mini router', '''
        ```
        car 7
        part 7/turbo
        404
        ```
    ''', ['ts.router', 'ts.template-literal', 'ts.conditional', 'ts.mapped'], [
        walk('Declare the recursive `Params<P>` type', '', '',
             'type Params<P extends string> = P extends `${string}:${infer Name}/${infer Rest}`\n  ? { [K in Name | keyof Params<Rest>]: string }\n  : P extends `${string}:${infer Name}`\n    ? { [K in Name]: string }\n    : Record<string, never>;', '',
             [pattern('params', r'type\s+Params\s*<\s*P\s+extends\s+string\s*>', 'Declare Params<P>.')]),
        walk('Write `class Router` with `get<P extends string>(pattern: P, h: (p: Params<P>) => string)` and `handle(path: string): string` (404 if none match)', '', '',
             'type Route = { pattern: string; h: (p: Record<string, string>) => string };\nclass Router {\n  private routes: Route[] = [];\n  get<P extends string>(pattern: P, h: (p: Params<P>) => string): void {\n    this.routes.push({ pattern, h: h as (p: Record<string, string>) => string });\n  }\n  handle(path: string): string {\n    for (const r of this.routes) {\n      const a = r.pattern.split("/");\n      const b = path.split("/");\n      if (a.length !== b.length) continue;\n      const params: Record<string, string> = {};\n      let ok = true;\n      for (let i = 0; i < a.length; i++) {\n        if (a[i].startsWith(":")) params[a[i].slice(1)] = b[i];\n        else if (a[i] !== b[i]) ok = false;\n      }\n      if (ok) return r.h(params);\n    }\n    return "404";\n  }\n}', '',
             [pattern('router', r'get\s*<\s*P\s+extends\s+string\s*>', 'Make get generic over the pattern.')]),
        walk('Register `/cars/:id` and `/cars/:id/parts/:part` and handle three paths', '', '',
             'const app = new Router();\napp.get("/cars/:id", (p) => `car ${p.id}`);\napp.get("/cars/:id/parts/:part", (p) => `part ${p.id}/${p.part}`);\nfor (const path of ["/cars/7", "/cars/7/parts/turbo", "/nope"]) console.log(app.handle(path));', '`p.id` and `p.part` autocomplete; `p.colour` would not compile.',
             [out('router', 'car 7\npart 7/turbo\n404')]),
    ]),
    assignment('Param name type', '''
        Declare `type Param<P> = P extends `${string}:${infer Name}` ? Name : never;`. Write `paramName<P extends string>(pattern: P): Param<P>` returning `pattern.slice(pattern.indexOf(":") + 1) as Param<P>`. Log `paramName("/drivers/:name")`.
    ''', ['Shows `name`', 'Uses infer in a template literal'],
        'type Param<P> = P extends `${string}:${infer Name}` ? Name : never;\nfunction paramName<P extends string>(pattern: P): Param<P> {\n  return pattern.slice(pattern.indexOf(":") + 1) as Param<P>;\n}\nconsole.log(paramName("/drivers/:name"));',
        ['ts.router', 'ts.template-literal', 'ts.conditional'], [out('Shows `name`', 'name'), pattern('Uses infer in a template literal', r'infer\s+Name', 'Use `infer Name`.')], ['Runtime slice, type via infer.']),
], [('How do typed routers know param names?', 'They parse the route string with template literal types.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Plugins', 12, ['ts.plugins'], [
    teach('Letting others extend you', '''
        A plugin system defines a small **interface** that outside code implements:

        ```ts
        interface Plugin {
          name: string;
          setup(app: App): void;
        }
        app.use(loggerPlugin).use(authPlugin);
        ```

        Vite, ESLint, Fastify and Tailwind all work this way.
    '''),
    read('Hooks a plugin can register', [
        line('type Hooks = { beforeLap: ((secs: number) => number)[] };', ''),
        line('const hooks: Hooks = { beforeLap: [] };', ''),
        line('hooks.beforeLap.push((s) => s - 1);', 'A plugin adjusting values.'),
        line('console.log(hooks.beforeLap.reduce((s, h) => h(s), 58));', '', ('What shows?', ['`57`', '`58`'], 0, '')),
    ], output='57'),
    teach('Chaining', '''
        `use(p): this` returns the app so calls chain. Return type `this` keeps subclasses typed correctly.
    '''),
    read('Return this', [
        line('class App { names: string[] = []; use(n: string): this { this.names.push(n); return this; } }', ''),
        line('console.log(new App().use("log").use("auth").names);', '', ('What shows?', ["`[ 'log', 'auth' ]`", "`[ 'auth' ]`"], 0, '')),
    ], output="[ 'log', 'auth' ]"),
    quiz(
        ('What does a plugin implement?', ['A small interface the framework defines', 'The whole framework'], 0, ''),
        ('Why return `this` from use()?', ['To chain calls', 'To copy the app'], 0, ''),
    ),
    typealong('Formatter plugins', '''
        ```
        plugins: trim, upper
        AVA
        ```
    ''', ['ts.plugins', 'ts.interface'], [
        walk('Declare `interface Plugin { name: string; setup(app: App): void; }` and `class App` with `transforms`, `use(p: Plugin): this` and `format(s: string): string`', '', '',
             'interface Plugin {\n  name: string;\n  setup(app: App): void;\n}\nclass App {\n  names: string[] = [];\n  transforms: ((s: string) => string)[] = [];\n  use(p: Plugin): this {\n    this.names.push(p.name);\n    p.setup(this);\n    return this;\n  }\n  format(s: string): string {\n    return this.transforms.reduce((v, t) => t(v), s);\n  }\n}', '',
             [pattern('plugin', r'interface\s+Plugin\s*\{[\s\S]*setup\s*\(\s*app\s*:\s*App\s*\)\s*:\s*void', 'Declare the plugin interface.')]),
        walk('Write `trim` and `upper` plugins, install both, log names and format `"  ava "`', '', '',
             'const trim: Plugin = { name: "trim", setup: (app) => void app.transforms.push((s) => s.trim()) };\nconst upper: Plugin = { name: "upper", setup: (app) => void app.transforms.push((s) => s.toUpperCase()) };\nconst app = new App().use(trim).use(upper);\nconsole.log(`plugins: ${app.names.join(", ")}`);\nconsole.log(app.format("  ava "));', '',
             [out('plugins', 'plugins: trim, upper\nAVA')]),
    ]),
    assignment('Exclaim plugin', '''
        Copy `Plugin` and `App` from the walkthrough. Write an `exclaim` plugin that adds `"!"` to the end. Install it and log `app.format("go")`.
    ''', ['Shows `go!`'],
        'interface Plugin {\n  name: string;\n  setup(app: App): void;\n}\nclass App {\n  names: string[] = [];\n  transforms: ((s: string) => string)[] = [];\n  use(p: Plugin): this {\n    this.names.push(p.name);\n    p.setup(this);\n    return this;\n  }\n  format(s: string): string {\n    return this.transforms.reduce((v, t) => t(v), s);\n  }\n}\nconst exclaim: Plugin = { name: "exclaim", setup: (app) => void app.transforms.push((s) => s + "!") };\nconst app = new App().use(exclaim);\nconsole.log(app.format("go"));',
        ['ts.plugins', 'ts.interface'], [out('Shows `go!`', 'go!')], ['Same as trim.']),
], [('What is a plugin interface?', 'A small contract outside code implements to extend a framework.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Type-tracking builders', 15, ['ts.builder'], [
    teach('Builders that remember', '''
        A fluent builder can **grow its type** with each call:

        ```ts
        const schema = builder().field("model", "string").field("hp", "number").build();
        // type: { model: string; hp: number }
        ```

        Each method returns a builder with a bigger type parameter. This is how Zod, Drizzle and query builders give perfect types.
    '''),
    read('Growing a type', [
        line('class B<T> {', ''),
        line('  constructor(private data: T) {}', ''),
        line('  with<K extends string, V>(k: K, v: V): B<T & { [P in K]: V }> {', 'Return a builder whose type includes the new key.'),
        line('    return new B({ ...this.data, [k]: v } as T & { [P in K]: V });', ''),
        line('  }', ''),
        line('  build(): T { return this.data; }', ''),
        line('}', ''),
        line('const car = new B({}).with("model", "RX-7").with("hp", 255).build();', 'car: { model: string } & { hp: number }'),
        line('console.log(car.model, car.hp + 1);', '', ('What shows?', ['`RX-7 256`', 'A type error'], 0, '')),
    ], output='RX-7 256'),
    teach('Why it matters', '''
        Users of your library get autocomplete and errors for things they built themselves, without writing a single type. That's the bar for modern TypeScript libraries.
    '''),
    read('Prettify', [
        line('type Prettify<T> = { [K in keyof T]: T[K] } & {};', 'Flattens `A & B` into one object type in editor tooltips.'),
        line('type Car = Prettify<{ model: string } & { hp: number }>;', ''),
        line('const c: Car = { model: "S13", hp: 205 };', ''),
        line('console.log(Object.keys(c).length);', '', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    quiz(
        ('How does a builder grow its type?', ['Each method returns a builder with an extended type parameter', 'At run time'], 0, ''),
        ('What does `Prettify` do?', ['Flattens intersections for readable tooltips', 'Formats code'], 0, ''),
    ),
    typealong('Query builder', '''
        ```
        SELECT model, hp FROM cars WHERE hp > 200
        ```
    ''', ['ts.builder', 'ts.generic-class', 'ts.template-literal'], [
        walk('Write `class Query<Cols extends string = never>` with private `cols`, `table`, `cond` and methods `select<C extends string>(...c: C[]): Query<Cols | C>`', '', '',
             'class Query<Cols extends string = never> {\n  constructor(\n    private cols: string[] = [],\n    private table = "",\n    private cond = "",\n  ) {}\n  select<C extends string>(...c: C[]): Query<Cols | C> {\n    return new Query<Cols | C>([...this.cols, ...c], this.table, this.cond);\n  }\n  from(table: string): Query<Cols> {\n    return new Query<Cols>(this.cols, table, this.cond);\n  }\n  where(col: Cols, op: ">" | "<" | "=", value: number): Query<Cols> {\n    return new Query<Cols>(this.cols, this.table, `${col} ${op} ${value}`);\n  }\n  sql(): string {\n    return `SELECT ${this.cols.join(", ")} FROM ${this.table}${this.cond ? " WHERE " + this.cond : ""}`;\n  }\n}', '`where` only accepts columns you selected.',
             [pattern('builder', r'select\s*<\s*C\s+extends\s+string\s*>', 'Make select generic.')]),
        walk('Build and log the query', '', '',
             'console.log(new Query().select("model", "hp").from("cars").where("hp", ">", 200).sql());', '`.where("price", ...)` would not compile.',
             [out('sql', 'SELECT model, hp FROM cars WHERE hp > 200')]),
    ]),
    assignment('Object builder', '''
        Copy class `B<T>` from the read-along. Build `{ driver: "Ava", secs: 58 }` with `new B({}).with("driver", "Ava").with("secs", 58).build()` and log `` `${o.driver} ${o.secs}` ``.
    ''', ['Shows `Ava 58`', 'Uses a type-growing builder'],
        'class B<T> {\n  constructor(private data: T) {}\n  with<K extends string, V>(k: K, v: V): B<T & { [P in K]: V }> {\n    return new B({ ...this.data, [k]: v } as T & { [P in K]: V });\n  }\n  build(): T {\n    return this.data;\n  }\n}\nconst o = new B({}).with("driver", "Ava").with("secs", 58).build();\nconsole.log(`${o.driver} ${o.secs}`);',
        ['ts.builder', 'ts.generic-class', 'ts.mapped'], [out('Shows `Ava 58`', 'Ava 58'), pattern('Uses a type-growing builder', r'B\s*<\s*T\s*&', 'Return an extended builder type.')], ['Copy B exactly.']),
], [('How do libraries like Zod give perfect types?', 'Builders that extend their type parameter on each call.')])
