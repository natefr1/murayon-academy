# TypeScript Module 5: advanced types.
MOD[0] = 'ts-m05'

CONCEPTS.update({
    'ts.utility': 'utility types: Partial, Pick, Omit, Readonly',
    'ts.discriminated': 'discriminated unions',
    'ts.mapped': 'mapped types',
    'ts.conditional': 'conditional types and infer',
    'ts.template-literal': 'template literal types',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Utility types', 12, ['ts.utility'], [
    teach('Transforming existing types', '''
        Instead of writing near-duplicate types, derive them:

        ```ts
        type Car = { id: number; model: string; hp: number };
        type CarUpdate = Partial<Omit<Car, "id">>;   // { model?; hp? }
        type CarCard = Pick<Car, "model" | "hp">;
        type FrozenCar = Readonly<Car>;
        ```

        Change `Car` once and all of them follow.
    '''),
    read('Partial for updates', [
        line('type Car = { id: number; model: string; hp: number };', ''),
        line('const update = (car: Car, changes: Partial<Omit<Car, "id">>): Car => ({ ...car, ...changes });', ''),
        line('const tuned = update({ id: 1, model: "RX-7", hp: 255 }, { hp: 320 });', ''),
        line('console.log(tuned.model, tuned.hp);', '', ('What shows?', ['`RX-7 320`', '`undefined 320`'], 0, '')),
    ], output='RX-7 320'),
    teach('More helpers', '''
        - `Required<T>`: removes `?`.
        - `ReturnType<typeof fn>`: the type a function returns.
        - `Parameters<typeof fn>`: a tuple of its parameter types.
        - `NonNullable<T>`: removes null and undefined.
    '''),
    read('ReturnType', [
        line('function makeLap(driver: string, secs: number) { return { driver, secs, at: 0 }; }', ''),
        line('type Lap = ReturnType<typeof makeLap>;', 'Derived from the function; no separate declaration.'),
        line('const l: Lap = makeLap("Ava", 58);', ''),
        line('console.log(Object.keys(l).length);', '', ('What shows?', ['`3`', '`2`'], 0, '')),
    ], output='3'),
    quiz(
        ('`Partial<T>` makes...', ['every property optional', 'every property readonly'], 0, ''),
        ('`Omit<Car, "id">` is...', ['Car without id', 'only id'], 0, ''),
    ),
    typealong('Create and update', '''
        ```
        #1 RX-7 255
        #1 RX-7 320
        ```
    ''', ['ts.utility', 'ts.alias', 'ts.fn-types'], [
        walk('Declare `type Car = { id: number; model: string; hp: number };`, `type NewCar = Omit<Car, "id">;` and `type CarPatch = Partial<NewCar>;`', '', '',
             'type Car = { id: number; model: string; hp: number };\ntype NewCar = Omit<Car, "id">;\ntype CarPatch = Partial<NewCar>;', '',
             [pattern('utilities', r'Omit\s*<\s*Car\s*,\s*"id"\s*>[\s\S]*Partial\s*<\s*NewCar\s*>', 'Use Omit and Partial.')]),
        walk('Write `create(c: NewCar): Car` (id 1) and `patch(car: Car, p: CarPatch): Car`; log before and after patching hp 320', '', '',
             'const create = (c: NewCar): Car => ({ id: 1, ...c });\nconst patch = (car: Car, p: CarPatch): Car => ({ ...car, ...p });\nconst show = (c: Car): string => `#${c.id} ${c.model} ${c.hp}`;\nconst car = create({ model: "RX-7", hp: 255 });\nconsole.log(show(car));\nconsole.log(show(patch(car, { hp: 320 })));', '',
             [out('both', '#1 RX-7 255\n#1 RX-7 320')]),
    ]),
    assignment('Public profile', '''
        Declare `type User = { id: number; name: string; email: string; password: string };` and `type PublicUser = Omit<User, "password" | "email">;`. Write `toPublic(u: User): PublicUser` returning `{ id: u.id, name: u.name }` and log `Object.keys(...)` of the result.
    ''', ["Shows `[ 'id', 'name' ]`", 'Uses Omit'],
        'type User = { id: number; name: string; email: string; password: string };\ntype PublicUser = Omit<User, "password" | "email">;\nfunction toPublic(u: User): PublicUser {\n  return { id: u.id, name: u.name };\n}\nconsole.log(Object.keys(toPublic({ id: 1, name: "Nathan", email: "n@x.com", password: "secret" })));',
        ['ts.utility', 'ts.alias', 'ts.fn-types'], [out("Shows `[ 'id', 'name' ]`", "[ 'id', 'name' ]"), pattern('Uses Omit', r'Omit\s*<\s*User', 'Use Omit.')], ['Never leak password.']),
], [('Why use utility types?', 'Derive related types from one source so they stay in sync.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Discriminated unions', 15, ['ts.discriminated'], [
    teach('A tag that tells you which', '''
        Give every member of a union a common literal property (a **discriminant**):

        ```ts
        type Shape =
          | { kind: "circle"; r: number }
          | { kind: "rect"; w: number; h: number };
        ```

        A `switch (s.kind)` narrows each case perfectly. Combined with the `never` check from Module 3 this is the backbone of safe app state.
    '''),
    read('Switching on kind', [
        line('type Shape = { kind: "circle"; r: number } | { kind: "rect"; w: number; h: number };', ''),
        line('function area(s: Shape): number {', ''),
        line('  switch (s.kind) {', ''),
        line('    case "circle": return Math.round(Math.PI * s.r ** 2);', 's is the circle here.'),
        line('    case "rect": return s.w * s.h;', ''),
        line('  }', ''),
        line('}', ''),
        line('console.log(area({ kind: "circle", r: 2 }), area({ kind: "rect", w: 3, h: 4 }));', '', ('What shows?', ['`13 12`', '`12 13`'], 0, '')),
    ], output='13 12'),
    teach('Modelling state', '''
        ```ts
        type Load =
          | { status: "idle" }
          | { status: "loading" }
          | { status: "done"; laps: number[] }
          | { status: "error"; message: string };
        ```

        Impossible states (loading AND error) can't be represented. That removes a whole class of bugs.
    '''),
    read('State', [
        line('type Load = { status: "loading" } | { status: "done"; laps: number[] } | { status: "error"; message: string };', ''),
        line('const view = (l: Load): string => l.status === "done" ? `${l.laps.length} laps` : l.status === "error" ? l.message : "…";', ''),
        line('console.log(view({ status: "done", laps: [58, 61] }));', '', ('What shows?', ['`2 laps`', '`…`'], 0, '')),
    ], output='2 laps'),
    quiz(
        ('What is a discriminant?', ['A shared literal property that identifies the variant', 'A class'], 0, ''),
        ('Main benefit for state?', ['Impossible states can\'t be represented', 'Smaller files'], 0, ''),
    ),
    typealong('Payment events', '''
        ```
        paid $24
        refunded $9
        failed: card declined
        ```
    ''', ['ts.discriminated', 'ts.never', 'ts.alias', 'ts.fn-types'], [
        walk('Declare `type Event = { type: "paid"; amount: number } | { type: "refunded"; amount: number } | { type: "failed"; reason: string };`', '', '',
             'type Event =\n  | { type: "paid"; amount: number }\n  | { type: "refunded"; amount: number }\n  | { type: "failed"; reason: string };', '',
             [pattern('union', r'type\s+Event\s*=[\s\S]*"paid"[\s\S]*"refunded"[\s\S]*"failed"', 'Declare all three variants.')]),
        walk('Write `describe(e: Event): string` with an exhaustive switch (`const _x: never = e` in default); log three events', '', '',
             'function describe(e: Event): string {\n  switch (e.type) {\n    case "paid":\n      return `paid $${e.amount}`;\n    case "refunded":\n      return `refunded $${e.amount}`;\n    case "failed":\n      return `failed: ${e.reason}`;\n    default: {\n      const _x: never = e;\n      return _x;\n    }\n  }\n}\nconst events: Event[] = [\n  { type: "paid", amount: 24 },\n  { type: "refunded", amount: 9 },\n  { type: "failed", reason: "card declined" },\n];\nfor (const e of events) console.log(describe(e));', '',
             [out('events', 'paid $24\nrefunded $9\nfailed: card declined')]),
    ]),
    assignment('Sensor messages', '''
        Declare `type Msg = { kind: "temp"; c: number } | { kind: "boost"; bar: number };`. Write `show(m: Msg): string` with a switch returning `` `${m.c}°C` `` or `` `${m.bar} bar` ``. Log both.
    ''', ['Shows `90°C` then `1.2 bar`'],
        'type Msg = { kind: "temp"; c: number } | { kind: "boost"; bar: number };\nfunction show(m: Msg): string {\n  switch (m.kind) {\n    case "temp":\n      return `${m.c}°C`;\n    case "boost":\n      return `${m.bar} bar`;\n  }\n}\nconsole.log(show({ kind: "temp", c: 90 }));\nconsole.log(show({ kind: "boost", bar: 1.2 }));',
        ['ts.discriminated', 'ts.alias', 'ts.fn-types'], [out('Shows `90°C` then `1.2 bar`', '90°C\n1.2 bar')], ['switch on `m.kind`.']),
], [('What makes a union "discriminated"?', 'Every member shares a literal tag property.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Mapped types', 12, ['ts.mapped'], [
    teach('Looping over keys in a type', '''
        A **mapped type** builds a new type by visiting each key:

        ```ts
        type Flags<T> = { [K in keyof T]: boolean };
        type Car = { model: string; hp: number };
        type CarFlags = Flags<Car>;   // { model: boolean; hp: boolean }
        ```

        `Partial`, `Readonly` and `Record` are all mapped types under the hood.
    '''),
    read('A form-errors type', [
        line('type Errors<T> = { [K in keyof T]?: string };', ''),
        line('type Signup = { name: string; age: number };', ''),
        line('const errors: Errors<Signup> = { age: "must be 18+" };', ''),
        line('console.log(errors.age ?? "ok", errors.name ?? "ok");', '', ('What shows?', ['`must be 18+ ok`', '`ok ok`'], 0, '')),
    ], output='must be 18+ ok'),
    teach('Modifiers', '''
        - `readonly [K in keyof T]: T[K]` adds readonly.
        - `-readonly` and `-?` remove them.
        - `as` renames keys: `[K in keyof T as \\`get${Capitalize<string & K>}\\`]` (next lesson's template literals).
    '''),
    read('Your own Readonly', [
        line('type Frozen<T> = { readonly [K in keyof T]: T[K] };', ''),
        line('const cfg: Frozen<{ laps: number }> = { laps: 10 };', '`cfg.laps = 5` would not compile.'),
        line('console.log(cfg.laps);', '', ('What shows?', ['`10`', 'An error'], 0, '')),
    ], output='10'),
    quiz(
        ('`[K in keyof T]` does what?', ['Visits each key of T', 'Checks a key exists at run time'], 0, ''),
        ('Is `Partial<T>` a mapped type?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Validation errors', '''
        ```
        name: required
        age: ok
        ```
    ''', ['ts.mapped', 'ts.keyof', 'ts.alias'], [
        walk('Declare `type Errors<T> = { [K in keyof T]?: string };` and `type Signup = { name: string; age: number };`', '', '',
             'type Errors<T> = { [K in keyof T]?: string };\ntype Signup = { name: string; age: number };', '',
             [pattern('mapped', r'\[\s*K\s+in\s+keyof\s+T\s*\]\s*\?\s*:\s*string', 'Write the mapped type.')]),
        walk('Write `validate(s: Signup): Errors<Signup>` (name required if empty, age must be ≥ 18); print each field', '', '',
             'function validate(s: Signup): Errors<Signup> {\n  const e: Errors<Signup> = {};\n  if (s.name === "") e.name = "required";\n  if (s.age < 18) e.age = "must be 18+";\n  return e;\n}\nconst errs = validate({ name: "", age: 19 });\nconst fields: (keyof Signup)[] = ["name", "age"];\nfor (const f of fields) console.log(`${f}: ${errs[f] ?? "ok"}`);', '',
             [out('errors', 'name: required\nage: ok')]),
    ]),
    assignment('Boolean flags', '''
        Declare `type Flags<T> = { [K in keyof T]: boolean };` and `type Parts = { turbo: string; seat: string };`. Create `const installed: Flags<Parts> = { turbo: true, seat: false };` and log how many are true.
    ''', ['Shows `1`', 'Uses a mapped type'],
        'type Flags<T> = { [K in keyof T]: boolean };\ntype Parts = { turbo: string; seat: string };\nconst installed: Flags<Parts> = { turbo: true, seat: false };\nconsole.log(Object.values(installed).filter(Boolean).length);',
        ['ts.mapped', 'ts.keyof', 'ts.alias'], [out('Shows `1`', '1'), pattern('Uses a mapped type', r'\[\s*K\s+in\s+keyof\s+T\s*\]', 'Write a mapped type.')], ['`Object.values(...).filter(Boolean)`.']),
], [('What is a mapped type?', 'A type built by transforming each key of another type.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Conditional types', 15, ['ts.conditional'], [
    teach('Types with if/else', '''
        ```ts
        type IsString<T> = T extends string ? "yes" : "no";
        type A = IsString<"rx">;   // "yes"
        ```

        `infer` pulls a type out of another:

        ```ts
        type ElementOf<T> = T extends (infer E)[] ? E : never;
        type L = ElementOf<number[]>;   // number
        ```

        Library authors use these heavily; app code needs them occasionally.
    '''),
    read('Unwrapping a promise type', [
        line('type Unwrap<T> = T extends Promise<infer V> ? V : T;', 'Built in as `Awaited<T>`.'),
        line('type X = Unwrap<Promise<number>>;', 'number'),
        line('const x: X = 58;', ''),
        line('console.log(typeof x);', '', ('What shows?', ['`number`', '`object`'], 0, '')),
    ], output='number'),
    teach('Distribution over unions', '''
        Conditional types apply to each member of a union separately:

        ```ts
        type NoNull<T> = T extends null | undefined ? never : T;
        type S = NoNull<string | null>;   // string
        ```

        That's how `NonNullable` and `Exclude<T, U>` work.
    '''),
    read('Exclude', [
        line('type Tyre = "soft" | "medium" | "hard" | "wet";', ''),
        line('type Dry = Exclude<Tyre, "wet">;', '"soft" | "medium" | "hard"'),
        line('const t: Dry = "hard";', '`"wet"` would not compile.'),
        line('console.log(t);', '', ('What shows?', ['`hard`', '`wet`'], 0, '')),
    ], output='hard'),
    quiz(
        ('What does `infer` do?', ['Captures a type inside a conditional', 'Runs code'], 0, ''),
        ('`Exclude<"a" | "b", "a">` is...', ['`"b"`', '`"a"`'], 0, ''),
    ),
    typealong('Element types', '''
        ```
        117
        RX-7, S13
        ```
    ''', ['ts.conditional', 'ts.generic-fn', 'ts.alias'], [
        walk('Declare `type ElementOf<T> = T extends (infer E)[] ? E : never;`', '', '', 'type ElementOf<T> = T extends (infer E)[] ? E : never;', '',
             [pattern('infer', r'infer\s+E', 'Use `infer E`.')]),
        walk('Declare `laps = [58, 59]` and `type Lap = ElementOf<typeof laps>;` then sum with a `Lap` accumulator', '', '',
             'const laps = [58, 59];\ntype Lap = ElementOf<typeof laps>;\nlet total: Lap = 0;\nfor (const l of laps) total += l;\nconsole.log(total);', '',
             [out('sum', '117', )]),
        walk('Declare `cars = ["RX-7", "S13"]`, `type Car = ElementOf<typeof cars>;`, and log them joined', '', '',
             'const cars = ["RX-7", "S13"];\ntype Car = ElementOf<typeof cars>;\nconst list: Car[] = cars;\nconsole.log(list.join(", "));', '',
             [out('cars', '117\nRX-7, S13')]),
    ]),
    assignment('Dry tyres only', '''
        Declare `type Tyre = "soft" | "hard" | "wet";` and `type Dry = Exclude<Tyre, "wet">;`. Write `pick(t: Dry): string` returning `` `fit ${t}` `` and log `pick("soft")`.
    ''', ['Shows `fit soft`', 'Uses Exclude'],
        'type Tyre = "soft" | "hard" | "wet";\ntype Dry = Exclude<Tyre, "wet">;\nfunction pick(t: Dry): string {\n  return `fit ${t}`;\n}\nconsole.log(pick("soft"));',
        ['ts.conditional', 'ts.union', 'ts.fn-types'], [out('Shows `fit soft`', 'fit soft'), pattern('Uses Exclude', r'Exclude\s*<\s*Tyre', 'Use Exclude.')], ['`Exclude<Tyre, "wet">`.']),
], [('Give an example of a conditional type.', '`T extends string ? "yes" : "no"`.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Template literal types', 12, ['ts.template-literal'], [
    teach('String patterns as types', '''
        Template literal **types** build string unions:

        ```ts
        type Side = "front" | "rear";
        type Corner = `${Side}-${"left" | "right"}`;
        // "front-left" | "front-right" | "rear-left" | "rear-right"
        ```

        Great for event names, CSS units, route paths and API keys.
    '''),
    read('Event names', [
        line('type Entity = "lap" | "car";', ''),
        line('type EventName = `${Entity}:${"created" | "deleted"}`;', ''),
        line('const e: EventName = "lap:created";', '`"lap:updated"` would not compile.'),
        line('console.log(e.split(":")[1]);', '', ('What shows?', ['`created`', '`lap`'], 0, '')),
    ], output='created'),
    teach('Intrinsic string helpers', '''
        `Uppercase<T>`, `Lowercase<T>`, `Capitalize<T>`, `Uncapitalize<T>` transform string literal types. With mapped `as` clauses you can generate getter names:

        ```ts
        type Getters<T> = { [K in keyof T as `get${Capitalize<string & K>}`]: () => T[K] };
        ```
    '''),
    read('Units', [
        line('type Px = `${number}px`;', 'Any number followed by px.'),
        line('const w: Px = "320px";', '`"320"` would not compile.'),
        line('console.log(parseInt(w) * 2);', '', ('What shows?', ['`640`', '`NaN`'], 0, '')),
    ], output='640'),
    quiz(
        ('`` `${"a" | "b"}-x` `` is...', ['`"a-x" | "b-x"`', '`string`'], 0, ''),
        ('What does `Capitalize<"hp">` give?', ['`"Hp"`', '`"HP"`'], 0, ''),
    ),
    typealong('Tyre corners', '''
        ```
        front-left: 28 psi
        rear-right: 30 psi
        ```
    ''', ['ts.template-literal', 'ts.union', 'ts.alias'], [
        walk('Declare `type Corner = `${"front" | "rear"}-${"left" | "right"}`;`', '', '', 'type Corner = `${"front" | "rear"}-${"left" | "right"}`;', '',
             [pattern('template', r'type\s+Corner\s*=\s*`\$\{', 'Use a template literal type.')]),
        walk('Create `pressures: Record<Corner, number>` (front 28, rear 30) and log two corners', '', '',
             'const pressures: Record<Corner, number> = {\n  "front-left": 28,\n  "front-right": 28,\n  "rear-left": 30,\n  "rear-right": 30,\n};\nconst show: Corner[] = ["front-left", "rear-right"];\nfor (const c of show) console.log(`${c}: ${pressures[c]} psi`);', '',
             [out('corners', 'front-left: 28 psi\nrear-right: 30 psi')]),
    ]),
    assignment('Route paths', '''
        Declare `type Route = `/${"cars" | "parts"}/${number}`;`. Write `go(r: Route): string` returning `` `GET ${r}` `` and log `go("/cars/7")`.
    ''', ['Shows `GET /cars/7`', 'Uses a template literal type'],
        'type Route = `/${"cars" | "parts"}/${number}`;\nfunction go(r: Route): string {\n  return `GET ${r}`;\n}\nconsole.log(go("/cars/7"));',
        ['ts.template-literal', 'ts.fn-types'], [out('Shows `GET /cars/7`', 'GET /cars/7'), pattern('Uses a template literal type', r'type\s+Route\s*=\s*`', 'Declare the route type.')], ['`${number}` matches digits.']),
], [('Use for template literal types?', 'Typed event names, routes, units: string patterns.')])
