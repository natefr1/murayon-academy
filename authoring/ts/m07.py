# TypeScript Module 7: runtime validation.
MOD[0] = 'ts-m07'

CONCEPTS.update({
    'ts.boundary': 'types vanish at run time: validating at boundaries',
    'ts.validator': 'hand-written validators',
    'ts.schema': 'schema-first validation (Zod style)',
    'ts.infer-schema': 'inferring types from schemas',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Types vanish at run time', 12, ['ts.boundary'], [
    teach('The compiler can\'t see the network', '''
        `JSON.parse(body) as Lap` **lies** if the body is wrong: TypeScript believes you, and the bug appears later, far from the cause.

        Rule: data crossing a **boundary** (HTTP body, file, localStorage, env vars, user input) starts as `unknown` and must be **validated** before it gets a real type.
    '''),
    read('The lie', [
        line('type Lap = { driver: string; secs: number };', ''),
        line('const lap = JSON.parse(\'{"driver":"Ava","secs":"fast"}\') as Lap;', '`as` does not check anything.'),
        line('console.log(lap.secs + 1);', 'Compiles, but secs is a string.', ('What shows?', ['`fast1`', '`59`'], 0, '')),
    ], output='fast1'),
    teach('Validate once, trust after', '''
        ```text
        outside world ──unknown──▶ [validate] ──Lap──▶ the rest of your app
        ```

        After the boundary, every function can trust its types. Inside the app you never re-check.
    '''),
    read('Checking instead', [
        line('const raw: unknown = JSON.parse(\'{"secs":"fast"}\');', ''),
        line('const ok = typeof raw === "object" && raw !== null && typeof (raw as { secs?: unknown }).secs === "number";', ''),
        line('console.log(ok ? "valid" : "rejected");', '', ('What shows?', ['`rejected`', '`valid`'], 0, '')),
    ], output='rejected'),
    quiz(
        ('Does `as Lap` check the data?', ['Yes', 'No'], 1, ''),
        ('Where should validation happen?', ['At every boundary where outside data enters', 'In every function'], 0, ''),
    ),
    typealong('Reject bad input', '''
        ```
        accepted Ava 58
        rejected
        ```
    ''', ['ts.boundary', 'ts.unknown', 'ts.guards'], [
        walk('Write `isLap(x: unknown): x is { driver: string; secs: number }` checking both fields', '', '',
             'function isLap(x: unknown): x is { driver: string; secs: number } {\n  if (typeof x !== "object" || x === null) return false;\n  const o = x as Record<string, unknown>;\n  return typeof o.driver === "string" && typeof o.secs === "number";\n}', '',
             [pattern('guard', r'x\s*:\s*unknown', 'Take unknown.')]),
        walk('Loop over two JSON bodies (one with secs `"fast"`), parse as unknown, and log `accepted …` or `rejected`', '', '',
             'for (const body of [\'{"driver":"Ava","secs":58}\', \'{"driver":"Ava","secs":"fast"}\']) {\n  const data: unknown = JSON.parse(body);\n  console.log(isLap(data) ? `accepted ${data.driver} ${data.secs}` : "rejected");\n}', '',
             [out('boundary', 'accepted Ava 58\nrejected')]),
    ]),
    assignment('Validate config', '''
        Write `isConfig(x: unknown): x is { laps: number; tyre: string }`. Parse `\'{"laps":10,"tyre":"soft"}\'` and `\'{"laps":"ten"}\'`; log `ok` or `bad` for each.
    ''', ['Shows `ok` then `bad`'],
        'function isConfig(x: unknown): x is { laps: number; tyre: string } {\n  if (typeof x !== "object" || x === null) return false;\n  const o = x as Record<string, unknown>;\n  return typeof o.laps === "number" && typeof o.tyre === "string";\n}\nfor (const body of [\'{"laps":10,"tyre":"soft"}\', \'{"laps":"ten"}\']) {\n  const data: unknown = JSON.parse(body);\n  console.log(isConfig(data) ? "ok" : "bad");\n}',
        ['ts.boundary', 'ts.unknown', 'ts.guards'], [out('Shows `ok` then `bad`', 'ok\nbad')], ['Same shape as isLap.']),
], [('Why validate at boundaries?', 'Types disappear at run time; outside data can be anything.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Validators with error messages', 15, ['ts.validator'], [
    teach('Say what\'s wrong', '''
        A `true/false` guard is fine internally, but APIs need **reasons**:

        ```ts
        type Check<T> = { ok: true; value: T } | { ok: false; errors: string[] };
        ```

        Collect every problem, not just the first, so the user can fix them all at once.
    '''),
    read('Collecting errors', [
        line('function checkAge(x: unknown): string[] {', ''),
        line('  const errs: string[] = [];', ''),
        line('  if (typeof x !== "number") errs.push("age must be a number");', ''),
        line('  else if (x < 18) errs.push("age must be 18+");', ''),
        line('  return errs;', ''),
        line('}', ''),
        line('console.log(checkAge(16), checkAge("x").length);', '', ('What shows?', ["`[ 'age must be 18+' ] 1`", '`[] 0`'], 0, '')),
    ], output="[ 'age must be 18+' ] 1"),
    teach('Small composable checks', '''
        Write tiny field validators (`str`, `num`, `min`) and combine them. That's exactly how libraries like Zod work internally, which the next lesson builds.
    '''),
    read('Field helpers', [
        line('const str = (v: unknown, name: string): string | null => typeof v === "string" && v !== "" ? null : `${name} required`;', ''),
        line('console.log(str("Ava", "name"), str("", "name"));', '', ('What shows?', ['`null name required`', '`Ava null`'], 0, '')),
    ], output='null name required'),
    quiz(
        ('Why collect all errors?', ['Users can fix everything in one go', 'It is faster'], 0, ''),
        ('Good return type for a validator?', ['`{ ok: true; value: T } | { ok: false; errors: string[] }`', '`boolean`'], 0, ''),
    ),
    typealong('Signup validator', '''
        ```
        ok: Nathan 19
        errors: name required, age must be 18+
        ```
    ''', ['ts.validator', 'ts.boundary', 'ts.generic-type', 'ts.discriminated'], [
        walk('Declare `type Check<T> = { ok: true; value: T } | { ok: false; errors: string[] };` and `type Signup = { name: string; age: number };`', '', '',
             'type Check<T> = { ok: true; value: T } | { ok: false; errors: string[] };\ntype Signup = { name: string; age: number };', '',
             [pattern('types', r'type\s+Check\s*<\s*T\s*>\s*=', 'Declare Check<T>.')]),
        walk('Write `checkSignup(x: unknown): Check<Signup>` collecting `name required` and `age must be 18+`', '', '',
             'function checkSignup(x: unknown): Check<Signup> {\n  const o = (typeof x === "object" && x !== null ? x : {}) as Record<string, unknown>;\n  const errors: string[] = [];\n  if (typeof o.name !== "string" || o.name === "") errors.push("name required");\n  if (typeof o.age !== "number" || o.age < 18) errors.push("age must be 18+");\n  if (errors.length > 0) return { ok: false, errors };\n  return { ok: true, value: { name: o.name as string, age: o.age as number } };\n}', '',
             [probe('check', 'checkSignup({ name: "", age: 3 }).ok', 'false', 'Return errors when invalid.')]),
        walk('Check `{ name: "Nathan", age: 19 }` and `{ age: 12 }`; log `ok: …` or `errors: …` (joined with `, `)', '', '',
             'for (const input of [{ name: "Nathan", age: 19 }, { age: 12 }]) {\n  const r = checkSignup(input);\n  console.log(r.ok ? `ok: ${r.value.name} ${r.value.age}` : `errors: ${r.errors.join(", ")}`);\n}', '',
             [out('signup', 'ok: Nathan 19\nerrors: name required, age must be 18+')]),
    ]),
    assignment('Part validator', '''
        Using the same `Check<T>` type, write `checkPart(x: unknown): Check<{ name: string; price: number }>` with errors `name required` and `price must be positive`. Log the result for `{ name: "turbo", price: 900 }` and `{ price: -1 }` in the same format.
    ''', ['Shows `ok: turbo 900` then `errors: name required, price must be positive`'],
        'type Check<T> = { ok: true; value: T } | { ok: false; errors: string[] };\nfunction checkPart(x: unknown): Check<{ name: string; price: number }> {\n  const o = (typeof x === "object" && x !== null ? x : {}) as Record<string, unknown>;\n  const errors: string[] = [];\n  if (typeof o.name !== "string" || o.name === "") errors.push("name required");\n  if (typeof o.price !== "number" || o.price <= 0) errors.push("price must be positive");\n  if (errors.length > 0) return { ok: false, errors };\n  return { ok: true, value: { name: o.name as string, price: o.price as number } };\n}\nfor (const input of [{ name: "turbo", price: 900 }, { price: -1 }]) {\n  const r = checkPart(input);\n  console.log(r.ok ? `ok: ${r.value.name} ${r.value.price}` : `errors: ${r.errors.join(", ")}`);\n}',
        ['ts.validator', 'ts.boundary', 'ts.generic-type'], [out('Shows `ok: turbo 900` then `errors: name required, price must be positive`', 'ok: turbo 900\nerrors: name required, price must be positive')], ['Copy the signup shape.']),
], [('What should a boundary validator return?', 'Either the typed value or a list of errors.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Schemas', 15, ['ts.schema'], [
    teach('Describe once, validate anywhere', '''
        Libraries like **Zod** let you write a schema object:

        ```ts
        import { z } from "zod";
        const Lap = z.object({ driver: z.string().min(1), secs: z.number().positive() });
        const result = Lap.safeParse(data);   // { success, data | error }
        ```

        Here you'll build a tiny version yourself so you see how it works. In real projects: `npm install zod`.
    '''),
    read('A mini schema', [
        line('type Schema<T> = { parse(x: unknown): T | null };', ''),
        line('const num: Schema<number> = { parse: (x) => (typeof x === "number" ? x : null) };', ''),
        line('console.log(num.parse(58), num.parse("58"));', '', ('What shows?', ['`58 null`', '`58 58`'], 0, '')),
    ], output='58 null'),
    teach('Composing schemas', '''
        An `object` schema takes a schema per field and runs them all:

        ```ts
        function object<S extends Record<string, Schema<unknown>>>(shape: S) { ... }
        ```

        That's what `z.object` does, plus nice error messages.
    '''),
    read('Strings with rules', [
        line('type Schema<T> = { parse(x: unknown): T | null };', ''),
        line('const nonEmpty: Schema<string> = { parse: (x) => (typeof x === "string" && x.length > 0 ? x : null) };', ''),
        line('console.log(nonEmpty.parse("Ava"), nonEmpty.parse(""));', '', ('What shows?', ['`Ava null`', '`Ava `'], 0, '')),
    ], output='Ava null'),
    quiz(
        ('What is a schema?', ['A value describing a shape that can validate data', 'A database'], 0, ''),
        ('Zod\'s non-throwing method?', ['`safeParse`', '`check`'], 0, ''),
    ),
    typealong('Mini Zod', '''
        ```
        { driver: 'Ava', secs: 58 }
        null
        ```
    ''', ['ts.schema', 'ts.generic-type', 'ts.boundary'], [
        walk('Declare `type Schema<T> = { parse(x: unknown): T | null };` and schemas `str` and `num`', '', '',
             'type Schema<T> = { parse(x: unknown): T | null };\nconst str: Schema<string> = { parse: (x) => (typeof x === "string" ? x : null) };\nconst num: Schema<number> = { parse: (x) => (typeof x === "number" ? x : null) };', '',
             [pattern('schema', r'type\s+Schema\s*<\s*T\s*>', 'Declare Schema<T>.')]),
        walk('Write `lapSchema: Schema<{ driver: string; secs: number }>` that runs both field schemas; log two parses', '', '',
             'const lapSchema: Schema<{ driver: string; secs: number }> = {\n  parse(x) {\n    if (typeof x !== "object" || x === null) return null;\n    const o = x as Record<string, unknown>;\n    const driver = str.parse(o.driver);\n    const secs = num.parse(o.secs);\n    return driver !== null && secs !== null ? { driver, secs } : null;\n  },\n};\nconsole.log(lapSchema.parse({ driver: "Ava", secs: 58 }));\nconsole.log(lapSchema.parse({ driver: "Ava" }));', '',
             [out('parse', "{ driver: 'Ava', secs: 58 }\nnull")]),
    ]),
    assignment('Positive schema', '''
        Using `type Schema<T> = { parse(x: unknown): T | null };`, write `positive: Schema<number>` that accepts numbers > 0. Log `positive.parse(5)`, `positive.parse(-1)` and `positive.parse("5")`.
    ''', ['Shows `5`, `null`, `null`'],
        'type Schema<T> = { parse(x: unknown): T | null };\nconst positive: Schema<number> = { parse: (x) => (typeof x === "number" && x > 0 ? x : null) };\nconsole.log(positive.parse(5));\nconsole.log(positive.parse(-1));\nconsole.log(positive.parse("5"));',
        ['ts.schema', 'ts.generic-type'], [out('Shows `5`, `null`, `null`', '5\nnull\nnull')], ['typeof and > 0.']),
], [('What does a schema library like Zod give you?', 'Runtime validation from one declarative description.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Types from schemas', 12, ['ts.infer-schema'], [
    teach('Don\'t write the type twice', '''
        With Zod you write the schema and **infer** the type:

        ```ts
        const Lap = z.object({ driver: z.string(), secs: z.number() });
        type Lap = z.infer<typeof Lap>;
        ```

        The schema is the single source of truth. Your mini version can do the same with a conditional type.
    '''),
    read('Inferring from a schema', [
        line('type Schema<T> = { parse(x: unknown): T | null };', ''),
        line('type Infer<S> = S extends Schema<infer T> ? T : never;', 'Pull T out of Schema<T>.'),
        line('const num: Schema<number> = { parse: (x) => (typeof x === "number" ? x : null) };', ''),
        line('const n: Infer<typeof num> = 58;', 'Infer<typeof num> is number.'),
        line('console.log(n);', '', ('What shows?', ['`58`', '`null`'], 0, '')),
    ], output='58'),
    teach('Generic object builder', '''
        ```ts
        function object<S extends Record<string, Schema<unknown>>>(shape: S): Schema<{ [K in keyof S]: Infer<S[K]> }>
        ```

        A mapped type over the shape: each key's type is inferred from its field schema. That's the trick behind `z.object`.
    '''),
    read('Real Zod (for reference)', [
        line('import { z } from "zod";', ''),
        line('const Lap = z.object({ driver: z.string(), secs: z.number().positive() });', ''),
        line('type Lap = z.infer<typeof Lap>;', ''),
        line('const r = Lap.safeParse(JSON.parse(body));', ''),
        line('if (!r.success) return res.status(400).json(r.error.flatten());', ''),
    ], intro='Reference code: read along.'),
    quiz(
        ('What does `z.infer<typeof X>` give?', ['The TypeScript type of the schema', 'The parsed value'], 0, ''),
        ('Why infer types from schemas?', ['One source of truth', 'Faster compile'], 0, ''),
    ),
    typealong('object() with inference', '''
        ```
        RX-7 255
        null
        ```
    ''', ['ts.infer-schema', 'ts.schema', 'ts.conditional', 'ts.mapped'], [
        walk('Declare `Schema<T>`, `Infer<S>`, and schemas `str`/`num`', '', '',
             'type Schema<T> = { parse(x: unknown): T | null };\ntype Infer<S> = S extends Schema<infer T> ? T : never;\nconst str: Schema<string> = { parse: (x) => (typeof x === "string" ? x : null) };\nconst num: Schema<number> = { parse: (x) => (typeof x === "number" ? x : null) };', '',
             [pattern('infer', r'type\s+Infer\s*<\s*S\s*>\s*=\s*S\s+extends\s+Schema\s*<\s*infer\s+T\s*>', 'Declare Infer<S>.')]),
        walk('Write generic `object(shape)` returning `Schema<{ [K in keyof S]: Infer<S[K]> }>`', '', '',
             'function object<S extends Record<string, Schema<unknown>>>(shape: S): Schema<{ [K in keyof S]: Infer<S[K]> }> {\n  return {\n    parse(x) {\n      if (typeof x !== "object" || x === null) return null;\n      const o = x as Record<string, unknown>;\n      const out: Record<string, unknown> = {};\n      for (const key of Object.keys(shape)) {\n        const v = shape[key].parse(o[key]);\n        if (v === null) return null;\n        out[key] = v;\n      }\n      return out as { [K in keyof S]: Infer<S[K]> };\n    },\n  };\n}', '',
             [pattern('object', r'function\s+object\s*<\s*S\s+extends', 'Write the generic builder.')]),
        walk('Build `const Car = object({ model: str, hp: num });` and `type Car = Infer<typeof Car>;`; parse a good and a bad car', '', '',
             'const Car = object({ model: str, hp: num });\ntype Car = Infer<typeof Car>;\nconst good: Car | null = Car.parse({ model: "RX-7", hp: 255 });\nconsole.log(good ? `${good.model} ${good.hp}` : "bad");\nconsole.log(Car.parse({ model: "RX-7", hp: "lots" }));', '',
             [out('car', 'RX-7 255\nnull')]),
    ]),
    assignment('Part schema', '''
        Reuse `Schema`, `Infer`, `str`, `num` and `object` from the walkthrough. Build `const Part = object({ name: str, price: num });` and `type Part = Infer<typeof Part>;`. Parse `{ name: "seat", price: 300 }` and log `` `${p.name} ${p.price}` ``.
    ''', ['Shows `seat 300`', 'Infers the type from the schema'],
        'type Schema<T> = { parse(x: unknown): T | null };\ntype Infer<S> = S extends Schema<infer T> ? T : never;\nconst str: Schema<string> = { parse: (x) => (typeof x === "string" ? x : null) };\nconst num: Schema<number> = { parse: (x) => (typeof x === "number" ? x : null) };\nfunction object<S extends Record<string, Schema<unknown>>>(shape: S): Schema<{ [K in keyof S]: Infer<S[K]> }> {\n  return {\n    parse(x) {\n      if (typeof x !== "object" || x === null) return null;\n      const o = x as Record<string, unknown>;\n      const out: Record<string, unknown> = {};\n      for (const key of Object.keys(shape)) {\n        const v = shape[key].parse(o[key]);\n        if (v === null) return null;\n        out[key] = v;\n      }\n      return out as { [K in keyof S]: Infer<S[K]> };\n    },\n  };\n}\nconst Part = object({ name: str, price: num });\ntype Part = Infer<typeof Part>;\nconst p: Part | null = Part.parse({ name: "seat", price: 300 });\nif (p) console.log(`${p.name} ${p.price}`);',
        ['ts.infer-schema', 'ts.schema'], [out('Shows `seat 300`', 'seat 300'), pattern('Infers the type from the schema', r'type\s+Part\s*=\s*Infer\s*<\s*typeof\s+Part\s*>', 'Infer the type.')], ['Same as Car.']),
], [('What does schema inference avoid?', 'Writing the type and the validator separately.')])
