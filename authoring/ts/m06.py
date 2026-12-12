# TypeScript Module 6: application contracts.
MOD[0] = 'ts-m06'

CONCEPTS.update({
    'ts.api-types': 'typing API requests and responses',
    'ts.async-types': 'Promise and async function types',
    'ts.enum-const': 'as const objects instead of enums',
    'ts.branded': 'branded types for ids and units',
    'ts.overloads': 'function overloads',
})

# ---------------------------------------------------------------- 1
lesson(1, 'API contracts', 15, ['ts.api-types'], [
    teach('One source of truth', '''
        Apps talk across boundaries: browser ↔ server, service ↔ service. Write the **contract** as types both sides import:

        ```ts
        export interface CreateLapRequest { driver: string; secs: number; }
        export interface LapResponse { id: number; driver: string; secs: number; }
        export type ApiError = { error: string; code: number };
        ```

        When the server changes a field, the client stops compiling until it's updated.
    '''),
    read('A typed handler', [
        line('interface CreateLap { driver: string; secs: number; }', ''),
        line('interface LapOut { id: number; driver: string; secs: number; }', ''),
        line('let nextId = 1;', ''),
        line('const handle = (req: CreateLap): LapOut => ({ id: nextId++, ...req });', ''),
        line('console.log(handle({ driver: "Ava", secs: 58 }).id, handle({ driver: "Sam", secs: 57 }).id);', '', ('What shows?', ['`1 2`', '`1 1`'], 0, '')),
    ], output='1 2'),
    teach('Responses are unions', '''
        A request can succeed or fail, so the response type is a discriminated union:

        ```ts
        type ApiResult<T> = { ok: true; data: T } | { ok: false; error: string; code: number };
        ```

        Callers must check `ok` before touching `data`.
    '''),
    read('Checking the result', [
        line('type ApiResult<T> = { ok: true; data: T } | { ok: false; error: string; code: number };', ''),
        line('const get = (): ApiResult<number[]> => ({ ok: false, error: "not found", code: 404 });', 'A stand-in for a request.'),
        line('const r = get();', ''),
        line('console.log(r.ok ? r.data.length : `${r.code} ${r.error}`);', '', ('What shows?', ['`404 not found`', '`0`'], 0, '')),
    ], output='404 not found'),
    quiz(
        ('Why share contract types between client and server?', ['Changes break the build instead of production', 'Smaller bundles'], 0, ''),
        ('Typical response type?', ['A discriminated union of success and error', '`any`'], 0, ''),
    ),
    typealong('Parts API', '''
        ```
        201 turbo
        400 price must be positive
        ```
    ''', ['ts.api-types', 'ts.discriminated', 'ts.generic-type', 'ts.interface'], [
        walk('Declare `interface NewPart { name: string; price: number; }`, `interface Part extends NewPart { id: number; }` and `type ApiResult<T> = { ok: true; status: 201; data: T } | { ok: false; status: 400; error: string };`', '', '',
             'interface NewPart {\n  name: string;\n  price: number;\n}\ninterface Part extends NewPart {\n  id: number;\n}\ntype ApiResult<T> = { ok: true; status: 201; data: T } | { ok: false; status: 400; error: string };', '',
             [pattern('contract', r'interface\s+Part\s+extends\s+NewPart[\s\S]*type\s+ApiResult\s*<\s*T\s*>', 'Declare the contract.')]),
        walk('Write `createPart(body: NewPart): ApiResult<Part>` rejecting price ≤ 0; log status and name or error for two calls', '', '',
             'let nextId = 1;\nfunction createPart(body: NewPart): ApiResult<Part> {\n  if (body.price <= 0) return { ok: false, status: 400, error: "price must be positive" };\n  return { ok: true, status: 201, data: { id: nextId++, ...body } };\n}\nfor (const r of [createPart({ name: "turbo", price: 900 }), createPart({ name: "free", price: 0 })]) {\n  console.log(r.status, r.ok ? r.data.name : r.error);\n}', '',
             [out('api', '201 turbo\n400 price must be positive')]),
    ]),
    assignment('Login contract', '''
        Declare `interface LoginRequest { email: string; password: string; }` and `type LoginResult = { ok: true; token: string } | { ok: false; error: string };`. Write `login(req: LoginRequest): LoginResult` that succeeds (token `"t-1"`) only when the password is `"letmein"`. Log both outcomes (`token` or `error: bad credentials`).
    ''', ['Shows `t-1` then `error: bad credentials`'],
        'interface LoginRequest {\n  email: string;\n  password: string;\n}\ntype LoginResult = { ok: true; token: string } | { ok: false; error: string };\nfunction login(req: LoginRequest): LoginResult {\n  if (req.password !== "letmein") return { ok: false, error: "bad credentials" };\n  return { ok: true, token: "t-1" };\n}\nfor (const r of [login({ email: "n@x.com", password: "letmein" }), login({ email: "n@x.com", password: "nope" })]) {\n  console.log(r.ok ? r.token : `error: ${r.error}`);\n}',
        ['ts.api-types', 'ts.discriminated', 'ts.interface'], [out('Shows `t-1` then `error: bad credentials`', 't-1\nerror: bad credentials')], ['Same shape as createPart.']),
], [('What is an API contract in TypeScript?', 'Shared request/response types both sides compile against.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Async types', 12, ['ts.async-types'], [
    teach('Promise<T>', '''
        An `async` function always returns `Promise<T>`:

        ```ts
        async function loadLaps(): Promise<number[]> {
          return [58, 61];
        }
        const laps = await loadLaps();   // number[]
        ```

        `Promise.all` keeps each element's type: `const [a, b] = await Promise.all([loadLaps(), loadName()]);`
    '''),
    read('Awaiting typed results', [
        line('const wait = (ms: number): Promise<void> => new Promise((r) => setTimeout(r, ms));', ''),
        line('async function fetchHp(model: string): Promise<number> {', ''),
        line('  await wait(5);', ''),
        line('  return model === "RX-7" ? 255 : 200;', ''),
        line('}', ''),
        line('console.log(await fetchHp("RX-7"));', 'Top-level await works in modules.', ('What shows?', ['`255`', '`Promise { 255 }`'], 0, '')),
    ], output='255'),
    teach('Typing errors', '''
        In a `catch`, the error is `unknown` under strict (anything can be thrown). Narrow it:

        ```ts
        try { ... } catch (e) {
          const msg = e instanceof Error ? e.message : String(e);
        }
        ```
    '''),
    read('Promise.all', [
        line('const a = Promise.resolve(58);', ''),
        line('const b = Promise.resolve("Ava");', ''),
        line('const [secs, name] = await Promise.all([a, b]);', 'secs: number, name: string'),
        line('console.log(`${name} ${secs}`);', '', ('What shows?', ['`Ava 58`', '`58 Ava`'], 0, '')),
    ], output='Ava 58'),
    quiz(
        ('Return type of `async function f() { return 1; }`?', ['`number`', '`Promise<number>`'], 1, ''),
        ('Type of `e` in `catch (e)` under strict?', ['`Error`', '`unknown`'], 1, ''),
    ),
    typealong('Load a garage', '''
        ```
        RX-7 255
        S13 205
        failed: no car Civic
        ```
    ''', ['ts.async-types', 'ts.unknown', 'ts.interface'], [
        walk('Declare `interface Car { model: string; hp: number; }` and `async function load(model: string): Promise<Car>` that throws `new Error(`no car ${model}`)` for unknown models', '', '',
             'interface Car {\n  model: string;\n  hp: number;\n}\nconst db: Record<string, number> = { "RX-7": 255, S13: 205 };\nasync function load(model: string): Promise<Car> {\n  const hp = db[model];\n  if (hp === undefined) throw new Error(`no car ${model}`);\n  return { model, hp };\n}', '',
             [pattern('async', r'async\s+function\s+load\s*\(\s*model\s*:\s*string\s*\)\s*:\s*Promise\s*<\s*Car\s*>', 'Type the return as `Promise<Car>`.')]),
        walk('Load RX-7 and S13 with `Promise.all` and log them; then try Civic and log `` `failed: ${msg}` ``', '', '',
             'const cars = await Promise.all([load("RX-7"), load("S13")]);\nfor (const c of cars) console.log(c.model, c.hp);\ntry {\n  await load("Civic");\n} catch (e) {\n  const msg = e instanceof Error ? e.message : String(e);\n  console.log(`failed: ${msg}`);\n}', '',
             [out('garage', 'RX-7 255\nS13 205\nfailed: no car Civic')]),
    ]),
    assignment('Async total', '''
        Write `async function price(part: string): Promise<number>` returning 900 for `"turbo"` and 300 otherwise. Await both `price("turbo")` and `price("seat")` with `Promise.all` and log the sum.
    ''', ['Shows `1200`', 'Types the promise'],
        'async function price(part: string): Promise<number> {\n  return part === "turbo" ? 900 : 300;\n}\nconst [a, b] = await Promise.all([price("turbo"), price("seat")]);\nconsole.log(a + b);',
        ['ts.async-types'], [out('Shows `1200`', '1200'), pattern('Types the promise', r'Promise\s*<\s*number\s*>', 'Return `Promise<number>`.')], ['Destructure Promise.all.']),
], [('What does an async function return?', 'A Promise of its return value.')])

# ---------------------------------------------------------------- 3
lesson(3, 'as const and enums', 12, ['ts.enum-const'], [
    teach('Fixed sets of values', '''
        TypeScript has `enum`, but most modern code prefers an **`as const` object** plus a derived union: it's plain JavaScript, works with erasable-syntax tooling, and tree-shakes:

        ```ts
        const Status = { Pending: "pending", Shipped: "shipped" } as const;
        type Status = (typeof Status)[keyof typeof Status];   // "pending" | "shipped"
        ```
    '''),
    read('as const', [
        line('const TYRES = ["soft", "medium", "hard"] as const;', 'A readonly tuple of literals.'),
        line('type Tyre = (typeof TYRES)[number];', '"soft" | "medium" | "hard"'),
        line('const t: Tyre = TYRES[2];', ''),
        line('console.log(t, TYRES.length);', '', ('What shows?', ['`hard 3`', '`medium 3`'], 0, '')),
    ], output='hard 3'),
    teach('One list, both worlds', '''
        The array exists at run time (for dropdowns, validation) **and** produces the type. You never keep two lists in sync by hand.

        ```ts
        const isTyre = (x: string): x is Tyre => (TYRES as readonly string[]).includes(x);
        ```
    '''),
    read('Validating with the list', [
        line('const FLAGS = ["green", "yellow", "red"] as const;', ''),
        line('type Flag = (typeof FLAGS)[number];', ''),
        line('const isFlag = (x: string): x is Flag => (FLAGS as readonly string[]).includes(x);', ''),
        line('console.log(isFlag("red"), isFlag("blue"));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    quiz(
        ('What does `as const` do to `["a", "b"]`?', ['Makes it a readonly tuple of literal types', 'Freezes it at run time'], 0, ''),
        ('`(typeof ARR)[number]` gives...', ['the union of the element types', 'the length'], 0, ''),
    ),
    typealong('Order statuses', '''
        ```
        pending, shipped, delivered
        shipped is valid
        lost is invalid
        ```
    ''', ['ts.enum-const', 'ts.guards'], [
        walk('Declare `const STATUSES = ["pending", "shipped", "delivered"] as const;` and `type Status = (typeof STATUSES)[number];`', '', '',
             'const STATUSES = ["pending", "shipped", "delivered"] as const;\ntype Status = (typeof STATUSES)[number];', '',
             [pattern('as const', r'as\s+const[\s\S]*\(\s*typeof\s+STATUSES\s*\)\s*\[\s*number\s*\]', 'Use as const and derive the type.')]),
        walk('Write `isStatus(x: string): x is Status`; log the list joined, then check "shipped" and "lost"', '', '',
             'function isStatus(x: string): x is Status {\n  return (STATUSES as readonly string[]).includes(x);\n}\nconsole.log(STATUSES.join(", "));\nfor (const s of ["shipped", "lost"]) console.log(`${s} is ${isStatus(s) ? "valid" : "invalid"}`);', '',
             [out('statuses', 'pending, shipped, delivered\nshipped is valid\nlost is invalid')]),
    ]),
    assignment('Gear list', '''
        Declare `const GEARS = ["P", "R", "N", "D"] as const;` and `type Gear = (typeof GEARS)[number];`. Write `next(g: Gear): Gear` returning the following gear (wrapping D back to P) using `GEARS.indexOf`. Log `next("N")` and `next("D")`.
    ''', ['Shows `D` then `P`', 'Uses as const'],
        'const GEARS = ["P", "R", "N", "D"] as const;\ntype Gear = (typeof GEARS)[number];\nfunction next(g: Gear): Gear {\n  return GEARS[(GEARS.indexOf(g) + 1) % GEARS.length];\n}\nconsole.log(next("N"));\nconsole.log(next("D"));',
        ['ts.enum-const'], [out('Shows `D` then `P`', 'D\nP'), pattern('Uses as const', r'as\s+const', 'Use `as const`.')], ['`% GEARS.length` wraps.']),
], [('Why prefer as const objects over enum?', 'Plain JS at run time and the type derives from the same list.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Branded types', 12, ['ts.branded'], [
    teach('Numbers that must not mix', '''
        `userId` and `orderId` are both `number`, so swapping them compiles. **Brand** them:

        ```ts
        type UserId = number & { readonly __brand: "UserId" };
        type OrderId = number & { readonly __brand: "OrderId" };
        const asUserId = (n: number) => n as UserId;
        ```

        Now passing an `OrderId` where a `UserId` is expected is a compile error. At run time they're still plain numbers.
    '''),
    read('Units', [
        line('type Km = number & { readonly __unit: "km" };', ''),
        line('type Miles = number & { readonly __unit: "mi" };', ''),
        line('const km = (n: number) => n as Km;', ''),
        line('const toMiles = (d: Km): Miles => (Math.round((d / 1.609) * 10) / 10) as Miles;', 'Passing a Miles value here would not compile.'),
        line('console.log(toMiles(km(100)));', '', ('What shows?', ['`62.2`', '`160.9`'], 0, '')),
    ], output='62.2'),
    teach('Validate at the edge', '''
        Make the brand constructor the only way in, and check there:

        ```ts
        function email(s: string): Email {
          if (!s.includes("@")) throw new Error("bad email");
          return s as Email;
        }
        ```

        Every `Email` in your program has then passed validation.
    '''),
    read('A validated brand', [
        line('type Email = string & { readonly __brand: "Email" };', ''),
        line('const email = (s: string): Email | null => (s.includes("@") ? (s as Email) : null);', ''),
        line('console.log(email("n@x.com"), email("nope"));', '', ('What shows?', ['`n@x.com null`', '`n@x.com nope`'], 0, '')),
    ], output='n@x.com null'),
    quiz(
        ('What does a brand add at run time?', ['Nothing: it is compile-time only', 'A hidden property'], 0, ''),
        ('Main use?', ['Stopping mix-ups between same-shaped values', 'Speed'], 0, ''),
    ),
    typealong('Ids that can\'t swap', '''
        ```
        user 7 placed order 1001
        ```
    ''', ['ts.branded', 'ts.intersection', 'ts.fn-types'], [
        walk('Declare `UserId` and `OrderId` brands and constructors `userId(n: number): UserId` and `orderId(n: number): OrderId`', '', '',
             'type UserId = number & { readonly __brand: "UserId" };\ntype OrderId = number & { readonly __brand: "OrderId" };\nconst userId = (n: number): UserId => n as UserId;\nconst orderId = (n: number): OrderId => n as OrderId;', '',
             [pattern('brands', r'type\s+UserId\s*=\s*number\s*&[\s\S]*type\s+OrderId\s*=\s*number\s*&', 'Declare both brands.')]),
        walk('Write `place(user: UserId, order: OrderId): string` and log it for user 7, order 1001', '', '',
             'function place(user: UserId, order: OrderId): string {\n  return `user ${user} placed order ${order}`;\n}\nconsole.log(place(userId(7), orderId(1001)));', '`place(orderId(1001), userId(7))` would not compile.',
             [out('placed', 'user 7 placed order 1001')]),
    ]),
    assignment('Positive price', '''
        Declare `type Price = number & { readonly __brand: "Price" };` and `price(n: number): Price | null` (null if n ≤ 0). Write `total(items: Price[]): number`. Build prices from `[900, -5, 300]`, keep the non-null ones, and log the total.
    ''', ['Shows `1200`', 'Declares a brand'],
        'type Price = number & { readonly __brand: "Price" };\nfunction price(n: number): Price | null {\n  return n > 0 ? (n as Price) : null;\n}\nfunction total(items: Price[]): number {\n  return items.reduce((a, b) => a + b, 0);\n}\nconst prices = [900, -5, 300].map(price).filter((p): p is Price => p !== null);\nconsole.log(total(prices));',
        ['ts.branded', 'ts.guards', 'ts.fn-types'], [out('Shows `1200`', '1200'), pattern('Declares a brand', r'type\s+Price\s*=\s*number\s*&', 'Declare the brand.')], ['Filter with an inline guard `(p): p is Price => p !== null`.']),
], [('What is a branded type?', 'A primitive intersected with a tag so look-alike values cannot be mixed.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Overloads', 10, ['ts.overloads'], [
    teach('Different inputs, different outputs', '''
        **Overloads** list several call signatures for one implementation:

        ```ts
        function parse(x: string): number;
        function parse(x: string[]): number[];
        function parse(x: string | string[]): number | number[] {
          return Array.isArray(x) ? x.map(Number) : Number(x);
        }
        ```

        Callers get the precise return type for what they pass. Often a union or generic is simpler; use overloads when the output type depends on the input.
    '''),
    read('Overloaded call sites', [
        line('function fmt(x: number): string;', ''),
        line('function fmt(x: number[]): string[];', ''),
        line('function fmt(x: number | number[]): string | string[] {', 'The implementation signature is hidden from callers.'),
        line('  return Array.isArray(x) ? x.map((n) => `${n}s`) : `${x}s`;', ''),
        line('}', ''),
        line('console.log(fmt(58), fmt([57, 61]));', '', ('What shows?', ["`58s [ '57s', '61s' ]`", '`58 [ 57, 61 ]`'], 0, '')),
    ], output="58s [ '57s', '61s' ]"),
    teach('Rules', '''
        - Overload signatures come first, then one implementation.
        - The implementation must handle every overload.
        - Order matters: TypeScript picks the first matching overload, so put specific ones first.
    '''),
    read('Generic alternative', [
        line('const wrap = <T>(x: T): T[] => [x];', 'A generic is often enough.'),
        line('console.log(wrap(58), wrap("Ava"));', '', ('What shows?', ["`[ 58 ] [ 'Ava' ]`", '`58 Ava`'], 0, '')),
    ], output="[ 58 ] [ 'Ava' ]"),
    quiz(
        ('Can callers see the implementation signature?', ['Yes', 'No: only the overloads'], 1, ''),
        ('When are overloads worth it?', ['When the return type depends on the input type', 'Always'], 0, ''),
    ),
    typealong('Convert units', '''
        ```
        160.9
        [ 1.6, 3.2 ]
        ```
    ''', ['ts.overloads', 'ts.fn-types'], [
        walk('Write overloads `toKm(mi: number): number;` and `toKm(mi: number[]): number[];` plus an implementation (1 decimal)', '', '',
             'function toKm(mi: number): number;\nfunction toKm(mi: number[]): number[];\nfunction toKm(mi: number | number[]): number | number[] {\n  const one = (m: number): number => Math.round(m * 1.609 * 10) / 10;\n  return Array.isArray(mi) ? mi.map(one) : one(mi);\n}', '',
             [pattern('overloads', r'function\s+toKm\s*\(\s*mi\s*:\s*number\s*\)\s*:\s*number\s*;[\s\S]*function\s+toKm\s*\(\s*mi\s*:\s*number\[\]\s*\)\s*:\s*number\[\]\s*;', 'Write both overload signatures.')]),
        walk('Log `toKm(100)` and `toKm([1, 2])`', '', '', 'console.log(toKm(100));\nconsole.log(toKm([1, 2]));', '', [out('km', '160.9\n[ 1.6, 3.2 ]')]),
    ]),
    assignment('Overloaded double', '''
        Write overloads `double(x: number): number;` and `double(x: string): string;` with one implementation (numbers ×2, strings repeated twice). Log `double(21)` and `double("go")`.
    ''', ['Shows `42` then `gogo`', 'Uses overloads'],
        'function double(x: number): number;\nfunction double(x: string): string;\nfunction double(x: number | string): number | string {\n  return typeof x === "number" ? x * 2 : x.repeat(2);\n}\nconsole.log(double(21));\nconsole.log(double("go"));',
        ['ts.overloads', 'ts.narrowing'], [out('Shows `42` then `gogo`', '42\ngogo'), pattern('Uses overloads', r'function\s+double\s*\(\s*x\s*:\s*number\s*\)\s*:\s*number\s*;', 'Write the overload signatures.')], ['typeof inside the implementation.']),
], [('What are overloads?', 'Several call signatures for one implementation.')])
