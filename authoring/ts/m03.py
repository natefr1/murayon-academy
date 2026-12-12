# TypeScript Module 3: type safety.
MOD[0] = 'ts-m03'

CONCEPTS.update({
    'ts.narrowing': 'narrowing with typeof, in and instanceof',
    'ts.guards': 'custom type guards',
    'ts.unknown': 'unknown vs any',
    'ts.never': 'never and exhaustive checks',
    'ts.null': 'null, undefined and non-null handling',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Narrowing', 15, ['ts.narrowing'], [
    teach('Checks refine types', '''
        Inside an `if`, TypeScript **narrows** a union to what the check proves:

        - `typeof x === "string"` for primitives.
        - `"prop" in obj` for object shapes.
        - `x instanceof Date` for classes.

        After the check, you can safely use that type's properties.
    '''),
    read('in narrowing', [
        line('type Car = { wheels: 4; hp: number };', ''),
        line('type Bike = { wheels: 2; cc: number };', ''),
        line('const spec = (v: Car | Bike): string => ("hp" in v ? `${v.hp} hp` : `${v.cc} cc`);', ''),
        line('console.log(spec({ wheels: 4, hp: 255 }), spec({ wheels: 2, cc: 600 }));', '', ('What shows?', ['`255 hp 600 cc`', 'A type error'], 0, '')),
    ], output='255 hp 600 cc'),
    teach('Early returns', '''
        Narrowing works with early returns too:

        ```ts
        function len(x: string | null): number {
          if (x === null) return 0;
          return x.length;   // x is string here
        }
        ```
    '''),
    read('instanceof', [
        line('function when(x: Date | string): string {', ''),
        line('  if (x instanceof Date) return x.toISOString().slice(0, 10);', '`slice(0, 10)` keeps the YYYY-MM-DD part.'),
        line('  return x;', ''),
        line('}', ''),
        line('console.log(when(new Date("2026-12-12T10:00:00Z")), when("today"));', '', ('What shows?', ['`2026-12-12 today`', 'A type error'], 0, '')),
    ], output='2026-12-12 today'),
    quiz(
        ('Which check narrows object shapes?', ['`typeof`', '`"prop" in obj`'], 1, ''),
        ('After `if (x === null) return;`, x is...', ['still possibly null', 'not null'], 1, ''),
    ),
    typealong('Mixed readings', '''
        ```
        90
        1.2 bar
        n/a
        ```
    ''', ['ts.narrowing', 'ts.union', 'ts.fn-types', 'ts.alias'], [
        walk('Declare `type Reading = number | { value: number; unit: string } | null;`', '', '', 'type Reading = number | { value: number; unit: string } | null;', '',
             [pattern('type', r'type\s+Reading\s*=', 'Declare the union.')]),
        walk('Write `show(r: Reading): string`: null → `"n/a"`, number → its string, object → `` `${r.value} ${r.unit}` ``; log three readings', '', '',
             'function show(r: Reading): string {\n  if (r === null) return "n/a";\n  if (typeof r === "number") return String(r);\n  return `${r.value} ${r.unit}`;\n}\nconsole.log(show(90));\nconsole.log(show({ value: 1.2, unit: "bar" }));\nconsole.log(show(null));', '',
             [out('readings', '90\n1.2 bar\nn/a')]),
    ]),
    assignment('Vehicle specs', '''
        Declare `type Car = { hp: number }` and `type Truck = { tons: number }`. Write `spec(v: Car | Truck): string` using `in` to return `` `${v.hp} hp` `` or `` `${v.tons} t` ``. Log both.
    ''', ['Shows `255 hp` then `3 t`'],
        'type Car = { hp: number };\ntype Truck = { tons: number };\nfunction spec(v: Car | Truck): string {\n  return "hp" in v ? `${v.hp} hp` : `${v.tons} t`;\n}\nconsole.log(spec({ hp: 255 }));\nconsole.log(spec({ tons: 3 }));',
        ['ts.narrowing', 'ts.union', 'ts.fn-types', 'ts.alias'], [out('Shows `255 hp` then `3 t`', '255 hp\n3 t')], ['`"hp" in v`']),
], [('What is narrowing?', 'TypeScript refining a union to a specific type after a check.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Custom type guards', 12, ['ts.guards'], [
    teach('Your own checks', '''
        A function returning `value is Type` is a **type guard**: when it returns true, TypeScript narrows:

        ```ts
        function isLap(x: unknown): x is Lap {
          return typeof x === "object" && x !== null && "secs" in x;
        }
        ```

        Use guards to check data from outside (JSON, APIs) before trusting it.
    '''),
    read('A guard in use', [
        line('type Lap = { driver: string; secs: number };', ''),
        line('const isLap = (x: Lap | string): x is Lap => typeof x !== "string";', ''),
        line('const items: (Lap | string)[] = [{ driver: "Ava", secs: 58 }, "DNF"];', ''),
        line('console.log(items.filter(isLap).map((l) => l.secs));', 'filter with a guard narrows the array type too.', ('What shows?', ['`[ 58 ]`', "`[ 58, 'DNF' ]`"], 0, '')),
    ], output='[ 58 ]'),
    teach('Guards must be honest', '''
        TypeScript trusts your guard completely. If `isLap` returns true for something that isn't a Lap, you get run-time bugs the compiler can't see. Check every property you rely on.
    '''),
    read('Checking properties', [
        line('function isPart(x: object): x is { name: string; price: number } {', ''),
        line('  return "name" in x && "price" in x && typeof (x as { price: unknown }).price === "number";', '`as` tells TS to treat x as that shape for this check.'),
        line('}', ''),
        line('console.log(isPart({ name: "turbo", price: 900 }), isPart({ name: "seat" }));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    quiz(
        ('What does `x is Lap` as a return type mean?', ['x becomes a Lap', 'If true, TypeScript narrows x to Lap'], 1, ''),
        ('Does TS verify your guard\'s logic?', ['Yes', 'No: it trusts you'], 1, ''),
    ),
    typealong('Filter valid laps', '''
        ```
        2 valid laps, best 57
        ```
    ''', ['ts.guards', 'ts.narrowing', 'ts.alias', 'ts.fn-types', 'ts.arrays'], [
        walk('Declare `type Lap = { driver: string; secs: number };` and guard `isLap(x: Lap | null | string): x is Lap` (true when x is an object with a number `secs`)', '', '',
             'type Lap = { driver: string; secs: number };\nfunction isLap(x: Lap | null | string): x is Lap {\n  return typeof x === "object" && x !== null && typeof x.secs === "number";\n}', '',
             [pattern('guard', r'x\s+is\s+Lap', 'Return `x is Lap`.')]),
        walk('Filter `[{ driver: "Ava", secs: 58 }, null, "DNF", { driver: "Sam", secs: 57 }]` with the guard; log count and best', '', '',
             'const raw: (Lap | null | string)[] = [{ driver: "Ava", secs: 58 }, null, "DNF", { driver: "Sam", secs: 57 }];\nconst laps = raw.filter(isLap);\nconsole.log(`${laps.length} valid laps, best ${Math.min(...laps.map((l) => l.secs))}`);', '',
             [out('valid', '2 valid laps, best 57')]),
    ]),
    assignment('Number guard', '''
        Write `isNum(x: number | string): x is number`. Filter `[58, "x", 61]` with it and log the sum.
    ''', ['Shows `119`', 'Uses a type guard'],
        'function isNum(x: number | string): x is number {\n  return typeof x === "number";\n}\nconst items: (number | string)[] = [58, "x", 61];\nconsole.log(items.filter(isNum).reduce((a, b) => a + b, 0));',
        ['ts.guards', 'ts.narrowing', 'ts.fn-types', 'ts.arrays'], [out('Shows `119`', '119'), pattern('Uses a type guard', r'x\s+is\s+number', 'Return `x is number`.')], ['filter(isNum) gives number[].']),
], [('What is a type guard?', 'A function returning `x is T` that narrows when true.')])

# ---------------------------------------------------------------- 3
lesson(3, 'unknown vs any', 12, ['ts.unknown'], [
    teach('Two "could be anything" types', '''
        - `any` **turns off** checking: anything goes, bugs included.
        - `unknown` is the safe version: you must **check** before using it.

        ```ts
        const data: unknown = JSON.parse(text);
        data.secs;               // error
        if (typeof data === "number") data.toFixed(1);   // fine
        ```

        Use `unknown` for anything from outside your code (JSON, user input, APIs).
    '''),
    read('unknown forces a check', [
        line('const raw: unknown = JSON.parse("58");', ''),
        line('if (typeof raw === "number") console.log(raw + 1);', 'Narrowed to number inside the if.', ('What shows?', ['`59`', 'A type error'], 0, '')),
    ], output='59'),
    teach('Avoid any', '''
        `any` spreads: values derived from it are `any` too, silently. Turn on `noImplicitAny` (part of `strict`) and treat every `any` as a bug to fix. The Academy flags `any` as a likely mistake.
    '''),
    read('Checking an object', [
        line('const data: unknown = JSON.parse(\'{"driver":"Ava","secs":58}\');', ''),
        line('if (typeof data === "object" && data !== null && "secs" in data) {', ''),
        line('  console.log("has secs:", (data as { secs: unknown }).secs);', ''),
        line('}', '', ('What shows?', ['`has secs: 58`', 'Nothing'], 0, '')),
    ], output='has secs: 58'),
    quiz(
        ('Which is safe?', ['`any`', '`unknown`'], 1, ''),
        ('Type for JSON.parse results?', ['`unknown`', '`any`'], 0, ''),
    ),
    typealong('Parse a lap safely', '''
        ```
        Ava 58
        invalid lap
        ```
    ''', ['ts.unknown', 'ts.guards', 'ts.narrowing', 'ts.alias', 'ts.fn-types'], [
        walk('Declare `type Lap = { driver: string; secs: number };` and `isLap(x: unknown): x is Lap` checking both property types', '', '',
             'type Lap = { driver: string; secs: number };\nfunction isLap(x: unknown): x is Lap {\n  if (typeof x !== "object" || x === null) return false;\n  const o = x as Record<string, unknown>;\n  return typeof o.driver === "string" && typeof o.secs === "number";\n}', '`Record<string, unknown>` = an object with unknown values.',
             [pattern('guard', r'x\s*:\s*unknown\s*\)\s*:\s*x\s+is\s+Lap', 'Take unknown, return `x is Lap`.')]),
        walk('Write `parseLap(text: string): string` that parses to `unknown` and returns `` `${lap.driver} ${lap.secs}` `` or `"invalid lap"`; log two inputs', '', '',
             'function parseLap(text: string): string {\n  const data: unknown = JSON.parse(text);\n  return isLap(data) ? `${data.driver} ${data.secs}` : "invalid lap";\n}\nconsole.log(parseLap(\'{"driver":"Ava","secs":58}\'));\nconsole.log(parseLap(\'{"driver":"Ava","secs":"fast"}\'));', '',
             [out('parsed', 'Ava 58\ninvalid lap')]),
    ]),
    assignment('Parse a price', '''
        Write `parsePrice(text: string): number | null` that parses JSON into `unknown` and returns it only if it's a number, else `null`. Log `parsePrice("24")` and `parsePrice('"free"')`.
    ''', ['Shows `24` then `null`', 'Uses unknown'],
        'function parsePrice(text: string): number | null {\n  const data: unknown = JSON.parse(text);\n  return typeof data === "number" ? data : null;\n}\nconsole.log(parsePrice("24"));\nconsole.log(parsePrice(\'"free"\'));',
        ['ts.unknown', 'ts.narrowing', 'ts.fn-types'], [out('Shows `24` then `null`', '24\nnull'), pattern('Uses unknown', r':\s*unknown', 'Type the parsed value as unknown.')], ['typeof check.']),
], [('any vs unknown?', 'any disables checks; unknown requires them.')])

# ---------------------------------------------------------------- 4
lesson(4, 'never and exhaustive checks', 15, ['ts.never'], [
    teach('Handling every case', '''
        `never` is the type with **no** values. If you've handled every member of a union, the leftover type is `never`. Assigning it to a `never` variable proves you covered everything:

        ```ts
        function assertNever(x: never): never {
          throw new Error(`Unhandled: ${x}`);
        }
        ```

        Add a new union member later and the compiler points to every switch that forgot it.
    '''),
    read('Exhaustive switch', [
        line('type Flag = "green" | "yellow" | "red";', ''),
        line('function action(f: Flag): string {', ''),
        line('  switch (f) {', ''),
        line('    case "green": return "race";', ''),
        line('    case "yellow": return "slow";', ''),
        line('    case "red": return "stop";', ''),
        line('    default: { const _exhaustive: never = f; return _exhaustive; }', 'Compiles only if every case is handled.'),
        line('  }', ''),
        line('}', ''),
        line('console.log(action("yellow"));', '', ('What shows?', ['`slow`', 'A type error'], 0, '')),
    ], output='slow'),
    teach('Why this matters', '''
        Real apps grow: a new order status, a new payment method. Exhaustive checks turn "forgot to handle it" from a production bug into a compile error. It's one of TypeScript's most valuable patterns.
    '''),
    read('Functions that never return', [
        line('function fail(msg: string): never {', 'Always throws, so it never returns.'),
        line('  throw new Error(msg);', ''),
        line('}', ''),
        line('try { fail("boom"); } catch (e) { console.log((e as Error).message); }', '', ('What shows?', ['`boom`', 'Nothing'], 0, '')),
    ], output='boom'),
    quiz(
        ('What values does `never` have?', ['None', 'null'], 0, ''),
        ('What happens if a switch misses a union case with the never check?', ['Run-time error only', 'Compile error'], 1, ''),
    ),
    typealong('Flag actions', '''
        ```
        green: race
        yellow: slow
        red: stop
        chequered: finish
        ```
    ''', ['ts.never', 'ts.union', 'ts.alias', 'ts.fn-types'], [
        walk('Declare `type Flag = "green" | "yellow" | "red" | "chequered";` and `assertNever(x: never): never`', '', '',
             'type Flag = "green" | "yellow" | "red" | "chequered";\nfunction assertNever(x: never): never {\n  throw new Error(`Unhandled: ${x}`);\n}', '',
             [pattern('never', r'function\s+assertNever\s*\(\s*x\s*:\s*never\s*\)\s*:\s*never', 'Write assertNever.')]),
        walk('Write `action(f: Flag): string` with a switch over all four and `default: return assertNever(f);`; log all four', '', '',
             'function action(f: Flag): string {\n  switch (f) {\n    case "green":\n      return "race";\n    case "yellow":\n      return "slow";\n    case "red":\n      return "stop";\n    case "chequered":\n      return "finish";\n    default:\n      return assertNever(f);\n  }\n}\nconst flags: Flag[] = ["green", "yellow", "red", "chequered"];\nfor (const f of flags) console.log(`${f}: ${action(f)}`);', '',
             [out('flags', 'green: race\nyellow: slow\nred: stop\nchequered: finish')]),
    ]),
    assignment('Order status', '''
        Declare `type Status = "pending" | "shipped" | "delivered";`, `assertNever`, and `label(s: Status): string` with an exhaustive switch (Waiting, On the way, Arrived). Log `label("shipped")`.
    ''', ['Shows `On the way`', 'Uses an exhaustive never check'],
        'type Status = "pending" | "shipped" | "delivered";\nfunction assertNever(x: never): never {\n  throw new Error(`Unhandled: ${x}`);\n}\nfunction label(s: Status): string {\n  switch (s) {\n    case "pending":\n      return "Waiting";\n    case "shipped":\n      return "On the way";\n    case "delivered":\n      return "Arrived";\n    default:\n      return assertNever(s);\n  }\n}\nconsole.log(label("shipped"));',
        ['ts.never', 'ts.union', 'ts.alias', 'ts.fn-types'], [out('Shows `On the way`', 'On the way'), pattern('Uses an exhaustive never check', r'assertNever\(\s*s\s*\)', 'End the switch with `assertNever(s)`.')], ['Same shape as action.']),
], [('What does an exhaustive never check give you?', 'A compile error when a union case is not handled.')])

# ---------------------------------------------------------------- 5
lesson(5, 'null and undefined', 12, ['ts.null'], [
    teach('The billion-dollar mistake, caught', '''
        With `strict`, `null` and `undefined` are separate types: a `string` can't be null unless you say `string | null`. That means "might be missing" is visible in the type, and the compiler forces you to handle it.

        Tools: `?.` (optional chaining), `??` (fallback), and checks like `if (x != null)`.
    '''),
    read('Optional chaining', [
        line('type Driver = { name: string; car?: { model: string } };', ''),
        line('const a: Driver = { name: "Ava", car: { model: "RX-7" } };', ''),
        line('const b: Driver = { name: "Sam" };', ''),
        line('console.log(a.car?.model ?? "none", b.car?.model ?? "none");', '', ('What shows?', ['`RX-7 none`', 'A crash'], 0, '')),
    ], output='RX-7 none'),
    teach('The ! operator (use sparingly)', '''
        `x!` tells TypeScript "trust me, this isn't null". If you're wrong, it crashes at run time. Prefer a real check; use `!` only when you truly know (e.g. an element you just created).
    '''),
    read('A real check instead of !', [
        line('const map = new Map<string, number>([["Ava", 58]]);', '`Map<string, number>` is a typed Map.'),
        line('const t = map.get("Sam");', 'Type: number | undefined.'),
        line('console.log(t !== undefined ? t + 1 : "no time");', '', ('What shows?', ['`no time`', '`NaN`'], 0, '')),
    ], output='no time'),
    quiz(
        ('What does `a?.b` do if a is undefined?', ['Throws', 'Gives undefined'], 1, ''),
        ('Is `x!` checked at run time?', ['Yes', 'No: it only silences the compiler'], 1, ''),
    ),
    typealong('Lookup with fallbacks', '''
        ```
        Ava best 58
        Lee has no laps
        ```
    ''', ['ts.null', 'ts.narrowing', 'ts.fn-types'], [
        walk('Create `const best = new Map<string, number>([["Ava", 58], ["Sam", 57]]);`', '', '', 'const best = new Map<string, number>([["Ava", 58], ["Sam", 57]]);', '',
             [probe('map', 'best.size', '2', 'Create the typed Map.')]),
        walk('Write `report(name: string): string` that returns `` `${name} best ${t}` `` if found, else `` `${name} has no laps` ``; log Ava and Lee', '', '',
             'function report(name: string): string {\n  const t = best.get(name);\n  if (t === undefined) return `${name} has no laps`;\n  return `${name} best ${t}`;\n}\nconsole.log(report("Ava"));\nconsole.log(report("Lee"));', '',
             [out('report', 'Ava best 58\nLee has no laps')]),
    ]),
    assignment('Nickname or name', '''
        Declare `type User = { name: string; profile?: { nick?: string } };`. Write `display(u: User): string` returning `u.profile?.nick ?? u.name`. Log it for `{ name: "Nathan", profile: { nick: "Nate" } }` and `{ name: "Sam" }`.
    ''', ['Shows `Nate` then `Sam`'],
        'type User = { name: string; profile?: { nick?: string } };\nfunction display(u: User): string {\n  return u.profile?.nick ?? u.name;\n}\nconsole.log(display({ name: "Nathan", profile: { nick: "Nate" } }));\nconsole.log(display({ name: "Sam" }));',
        ['ts.null', 'ts.fn-types'], [out('Shows `Nate` then `Sam`', 'Nate\nSam')], ['`?.` then `??`.']),
], [('How does strict TypeScript treat null?', 'As a separate type you must include and handle explicitly.')])
