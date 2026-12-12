# TypeScript Module 12: testing.
MOD[0] = 'ts-m12'

CONCEPTS.update({
    'ts.unit-tests': 'unit tests and a test runner',
    'ts.asserts': 'assertion functions (asserts x is T)',
    'ts.fakes': 'fakes and mocks through interfaces',
    'ts.type-tests': 'testing types themselves',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Unit tests', 15, ['ts.unit-tests'], [
    teach('Proving code works', '''
        Real projects use **Vitest** (`npm i -D vitest`):

        ```ts
        import { test, expect } from "vitest";
        test("best lap", () => {
          expect(best([58, 57])).toBe(57);
        });
        ```

        `npx vitest` runs every `*.test.ts`. Here you'll build a tiny runner so you see exactly what a framework does.
    '''),
    read('A mini runner', [
        line('const results: string[] = [];', ''),
        line('function test(name: string, fn: () => void): void {', ''),
        line('  try { fn(); results.push(`✓ ${name}`); } catch (e) { results.push(`✗ ${name}: ${(e as Error).message}`); }', ''),
        line('}', ''),
        line('test("adds", () => { if (1 + 1 !== 2) throw new Error("bad maths"); });', ''),
        line('console.log(results.join("\\n"));', '', ('What shows?', ['`✓ adds`', '`✗ adds`'], 0, '')),
    ], output='✓ adds'),
    teach('Arrange, act, assert', '''
        1. **Arrange**: set up inputs.
        2. **Act**: call the code.
        3. **Assert**: check the result.

        One behaviour per test, named so a failure tells you what broke.
    '''),
    read('Table-driven tests', [
        line('const cases: [number, string][] = [[3, "Fizz"], [5, "Buzz"], [15, "FizzBuzz"], [7, "7"]];', ''),
        line('const fizz = (n: number) => (n % 15 === 0 ? "FizzBuzz" : n % 3 === 0 ? "Fizz" : n % 5 === 0 ? "Buzz" : String(n));', ''),
        line('console.log(cases.every(([n, want]) => fizz(n) === want));', '', ('What shows?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    quiz(
        ('What does a test runner do?', ['Runs each test and reports pass/fail', 'Compiles TypeScript'], 0, ''),
        ('AAA stands for...', ['Arrange, act, assert', 'Assert all always'], 0, ''),
    ),
    typealong('Testing best()', '''
        ```
        ✓ finds the fastest lap
        ✓ empty list gives undefined
        ✗ ignores negatives: expected 57, got -1
        2/3 passed
        ```
    ''', ['ts.unit-tests', 'ts.generic-fn'], [
        walk('Write `expectEqual<T>(got: T, want: T): void` throwing `` `expected ${want}, got ${got}` `` and a `test` runner that collects results', '', '',
             'function expectEqual<T>(got: T, want: T): void {\n  if (got !== want) throw new Error(`expected ${want}, got ${got}`);\n}\nconst results: boolean[] = [];\nfunction test(name: string, fn: () => void): void {\n  try {\n    fn();\n    console.log(`✓ ${name}`);\n    results.push(true);\n  } catch (e) {\n    console.log(`✗ ${name}: ${e instanceof Error ? e.message : e}`);\n    results.push(false);\n  }\n}', '',
             [pattern('runner', r'function\s+test\s*\(\s*name\s*:\s*string\s*,\s*fn\s*:\s*\(\s*\)\s*=>\s*void\s*\)', 'Write the runner.')]),
        walk('Write `best(xs: number[]): number | undefined` (it has a bug: doesn\'t skip negatives) and three tests; log the summary', '', '',
             'const best = (xs: number[]): number | undefined => (xs.length ? Math.min(...xs) : undefined);\ntest("finds the fastest lap", () => expectEqual(best([58, 57, 61]), 57));\ntest("empty list gives undefined", () => expectEqual(best([]), undefined));\ntest("ignores negatives", () => expectEqual(best([58, -1, 57]), 57));\nconsole.log(`${results.filter(Boolean).length}/${results.length} passed`);', 'A failing test is useful: it found a real bug.',
             [out('tests', '✓ finds the fastest lap\n✓ empty list gives undefined\n✗ ignores negatives: expected 57, got -1\n2/3 passed')]),
    ]),
    assignment('Fix and retest', '''
        Copy `expectEqual` and `test`. Write a fixed `best` that filters out negative numbers first, run the same three tests, and log the summary.
    ''', ['All three pass and it shows `3/3 passed`'],
        'function expectEqual<T>(got: T, want: T): void {\n  if (got !== want) throw new Error(`expected ${want}, got ${got}`);\n}\nconst results: boolean[] = [];\nfunction test(name: string, fn: () => void): void {\n  try {\n    fn();\n    console.log(`✓ ${name}`);\n    results.push(true);\n  } catch (e) {\n    console.log(`✗ ${name}: ${e instanceof Error ? e.message : e}`);\n    results.push(false);\n  }\n}\nconst best = (xs: number[]): number | undefined => {\n  const ok = xs.filter((x) => x >= 0);\n  return ok.length ? Math.min(...ok) : undefined;\n};\ntest("finds the fastest lap", () => expectEqual(best([58, 57, 61]), 57));\ntest("empty list gives undefined", () => expectEqual(best([]), undefined));\ntest("ignores negatives", () => expectEqual(best([58, -1, 57]), 57));\nconsole.log(`${results.filter(Boolean).length}/${results.length} passed`);',
        ['ts.unit-tests', 'ts.generic-fn'], [out('All three pass and it shows `3/3 passed`', '✓ finds the fastest lap\n✓ empty list gives undefined\n✓ ignores negatives\n3/3 passed')], ['Filter `x >= 0` first.']),
], [('What is a unit test?', 'A small check that one piece of code behaves as expected.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Assertion functions', 12, ['ts.asserts'], [
    teach('asserts x is T', '''
        A function that **throws** unless a condition holds can tell the compiler what it proved:

        ```ts
        function assertDefined<T>(x: T | undefined, msg: string): asserts x is T {
          if (x === undefined) throw new Error(msg);
        }
        const lap = laps.find(...);
        assertDefined(lap, "no lap");
        lap.secs;   // lap is narrowed after the call
        ```

        Great in tests and at the start of functions.
    '''),
    read('Narrowing by assertion', [
        line('function assertNumber(x: unknown): asserts x is number {', ''),
        line('  if (typeof x !== "number") throw new Error("not a number");', ''),
        line('}', ''),
        line('const v: unknown = 58;', ''),
        line('assertNumber(v);', ''),
        line('console.log(v.toFixed(1));', 'v is number from here on.', ('What shows?', ['`58.0`', 'A type error'], 0, '')),
    ], output='58.0'),
    teach('asserts condition', '''
        `function assert(cond: unknown, msg: string): asserts cond` narrows whatever expression you pass: `assert(user !== null, "no user")`.

        Note: assertion functions must be declared with an explicit type annotation (`function` declarations are fine).
    '''),
    read('Plain assert', [
        line('function assert(cond: unknown, msg: string): asserts cond { if (!cond) throw new Error(msg); }', ''),
        line('const name: string | null = Math.random() < 2 ? "Ava" : null;', ''),
        line('assert(name !== null, "missing");', ''),
        line('console.log(name.length);', '', ('What shows?', ['`3`', 'A type error'], 0, '')),
    ], output='3'),
    quiz(
        ('What does `asserts x is T` tell the compiler?', ['After the call, x is T', 'x might be T'], 0, ''),
        ('How does an assertion function fail?', ['It throws', 'It returns false'], 0, ''),
    ),
    typealong('Assert in tests', '''
        ```
        Sam 57
        caught: no lap for Lee
        ```
    ''', ['ts.asserts', 'ts.null', 'ts.generic-fn'], [
        walk('Write `assertDefined<T>(x: T | undefined, msg: string): asserts x is T`', '', '',
             'function assertDefined<T>(x: T | undefined, msg: string): asserts x is T {\n  if (x === undefined) throw new Error(msg);\n}', '',
             [pattern('asserts', r'asserts\s+x\s+is\s+T', 'Use `asserts x is T`.')]),
        walk('Write `lapOf(name: string): string` using find + assertDefined; log Sam and catch Lee', '', '',
             'const laps = [{ driver: "Ava", secs: 58 }, { driver: "Sam", secs: 57 }];\nfunction lapOf(name: string): string {\n  const lap = laps.find((l) => l.driver === name);\n  assertDefined(lap, `no lap for ${name}`);\n  return `${lap.driver} ${lap.secs}`;\n}\nconsole.log(lapOf("Sam"));\ntry {\n  lapOf("Lee");\n} catch (e) {\n  console.log(`caught: ${e instanceof Error ? e.message : e}`);\n}', '',
             [out('asserts', 'Sam 57\ncaught: no lap for Lee')]),
    ]),
    assignment('Assert positive', '''
        Write `assertPositive(n: number, label: string): void` that throws `` `${label} must be positive` `` when n ≤ 0, and an `assertNumber(x: unknown): asserts x is number`. Parse `"900"` with `JSON.parse` into `unknown`, assert it's a number, assert it's positive with label `price`, then log it ×2.
    ''', ['Shows `1800`', 'Uses an assertion signature'],
        'function assertNumber(x: unknown): asserts x is number {\n  if (typeof x !== "number") throw new Error("not a number");\n}\nfunction assertPositive(n: number, label: string): void {\n  if (n <= 0) throw new Error(`${label} must be positive`);\n}\nconst raw: unknown = JSON.parse("900");\nassertNumber(raw);\nassertPositive(raw, "price");\nconsole.log(raw * 2);',
        ['ts.asserts', 'ts.unknown'], [out('Shows `1800`', '1800'), pattern('Uses an assertion signature', r'asserts\s+x\s+is\s+number', 'Write `asserts x is number`.')], ['assertNumber first.']),
], [('What is an assertion function?', 'A function that throws unless a condition holds, narrowing types after it returns.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Fakes and mocks', 12, ['ts.fakes'], [
    teach('Test without the real world', '''
        Because services depend on **interfaces** (Module 9), tests pass in fakes:

        ```ts
        const fakeRepo: LapRepo = { add: async () => {}, byDriver: async () => [lap] };
        const service = new LapService(fakeRepo);
        ```

        - A **fake** is a working lightweight implementation (in-memory repo).
        - A **mock/spy** records calls so you can assert on them.
    '''),
    read('A spy', [
        line('function spy<A extends unknown[], R>(impl: (...a: A) => R) {', ''),
        line('  const calls: A[] = [];', ''),
        line('  const fn = (...a: A): R => { calls.push(a); return impl(...a); };', ''),
        line('  return Object.assign(fn, { calls });', ''),
        line('}', ''),
        line('const send = spy((to: string, msg: string) => true);', ''),
        line('send("ava@x.com", "hi");', ''),
        line('console.log(send.calls);', '', ('What shows?', ["`[ [ 'ava@x.com', 'hi' ] ]`", '`[]`'], 0, '')),
    ], output="[ [ 'ava@x.com', 'hi' ] ]"),
    teach('Type-safe fakes', '''
        Annotate a fake with the interface (`const fake: Mailer = ...`). If the interface changes, the fake stops compiling, so tests can't silently drift from reality.
    '''),
    read('Fixed clock fake', [
        line('interface Clock { now(): number }', ''),
        line('const fixed: Clock = { now: () => 1_000 };', ''),
        line('const age = (c: Clock, created: number) => c.now() - created;', ''),
        line('console.log(age(fixed, 400));', '', ('What shows?', ['`600`', '`1400`'], 0, '')),
    ], output='600'),
    quiz(
        ('Fake vs spy?', ['A fake works lightly; a spy records calls', 'Same thing'], 0, ''),
        ('Why annotate fakes with the interface?', ['They break when the interface changes', 'Speed'], 0, ''),
    ),
    typealong('Testing a signup service', '''
        ```
        ✓ welcome email sent to nathan@x.com
        ✓ no email for invalid address
        ```
    ''', ['ts.fakes', 'ts.di', 'ts.unit-tests', 'ts.interface'], [
        walk('Declare `interface Mailer { send(to: string, subject: string): void; }` and `class Signup` with an injected mailer: `register(email)` sends `"Welcome"` if the email contains `@`', '', '',
             'interface Mailer {\n  send(to: string, subject: string): void;\n}\nclass Signup {\n  constructor(private mailer: Mailer) {}\n  register(email: string): boolean {\n    if (!email.includes("@")) return false;\n    this.mailer.send(email, "Welcome");\n    return true;\n  }\n}', '',
             [pattern('mailer', r'interface\s+Mailer', 'Declare the interface.')]),
        walk('Write a spy mailer recording `[to, subject]` pairs, and two checks that log ✓ or ✗', '', '',
             'function spyMailer(): Mailer & { sent: [string, string][] } {\n  const sent: [string, string][] = [];\n  return { sent, send: (to, subject) => void sent.push([to, subject]) };\n}\nconst m1 = spyMailer();\nnew Signup(m1).register("nathan@x.com");\nconsole.log(`${m1.sent.length === 1 && m1.sent[0][0] === "nathan@x.com" ? "✓" : "✗"} welcome email sent to nathan@x.com`);\nconst m2 = spyMailer();\nnew Signup(m2).register("nope");\nconsole.log(`${m2.sent.length === 0 ? "✓" : "✗"} no email for invalid address`);', '',
             [out('spy', '✓ welcome email sent to nathan@x.com\n✓ no email for invalid address')]),
    ]),
    assignment('Fake clock test', '''
        Declare `interface Clock { now(): number }` and `isExpired(c: Clock, expiresAt: number): boolean`. Using fake clocks at 100 and 300, log `isExpired` for expiresAt 200 with each.
    ''', ['Shows `false` then `true`'],
        'interface Clock {\n  now(): number;\n}\nconst isExpired = (c: Clock, expiresAt: number): boolean => c.now() > expiresAt;\nconst early: Clock = { now: () => 100 };\nconst late: Clock = { now: () => 300 };\nconsole.log(isExpired(early, 200));\nconsole.log(isExpired(late, 200));',
        ['ts.fakes', 'ts.interface'], [out('Shows `false` then `true`', 'false\ntrue')], ['Two object literals typed as Clock.']),
], [('How do interfaces help testing?', 'Tests can pass fakes that satisfy the same interface.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Testing types', 12, ['ts.type-tests'], [
    teach('Types are code too', '''
        Library types (routers, builders) can regress. Test them at **compile time**:

        ```ts
        type Equal<A, B> = (<T>() => T extends A ? 1 : 2) extends (<T>() => T extends B ? 1 : 2) ? true : false;
        type Expect<T extends true> = T;
        type _t1 = Expect<Equal<Params<"/cars/:id">, { id: string }>>;
        ```

        If the type changes, the file stops compiling. Vitest has `expectTypeOf` for the same job.
    '''),
    read('A passing type test', [
        line('type Equal<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;', ''),
        line('type Expect<T extends true> = T;', ''),
        line('type _check = Expect<Equal<ReturnType<() => number>, number>>;', 'Compiles, so the test passes.'),
        line('console.log("types ok");', '', ('What shows?', ['`types ok`', 'A compile error'], 0, '')),
    ], output='types ok'),
    teach('@ts-expect-error', '''
        To test that something **doesn't** compile:

        ```ts
        // @ts-expect-error: price must be a number
        createPart({ name: "x", price: "free" });
        ```

        If the line ever starts compiling, the directive itself becomes an error.
    '''),
    read('Expecting an error', [
        line('const hp = (n: number): number => n;', ''),
        line('// @ts-expect-error: strings are rejected', ''),
        line('const bad = hp("255");', 'The directive makes this line\'s error expected.'),
        line('console.log(typeof bad);', 'It still runs as JavaScript.', ('What shows?', ['`string`', '`number`'], 0, '')),
    ], output='string'),
    quiz(
        ('What does `@ts-expect-error` do?', ['Requires the next line to have a type error', 'Hides all errors'], 0, ''),
        ('How do type tests fail?', ['The file stops compiling', 'At run time'], 0, ''),
    ),
    typealong('Type-test a utility', '''
        ```
        type tests passed
        ```
    ''', ['ts.type-tests', 'ts.conditional', 'ts.utility'], [
        walk('Declare `Equal`, `Expect`, and `type ElementOf<T> = T extends (infer E)[] ? E : never;`', '', '',
             'type Equal<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;\ntype Expect<T extends true> = T;\ntype ElementOf<T> = T extends (infer E)[] ? E : never;', '',
             [pattern('equal', r'type\s+Equal\s*<\s*A\s*,\s*B\s*>', 'Declare Equal.')]),
        walk('Write three type tests and an `@ts-expect-error` line, then log a message', '', '',
             'type _t1 = Expect<Equal<ElementOf<number[]>, number>>;\ntype _t2 = Expect<Equal<ElementOf<string[]>, string>>;\ntype _t3 = Expect<Equal<ElementOf<boolean>, never>>;\n// @ts-expect-error: number is not string\nconst _bad: ElementOf<number[]> = "x";\nconsole.log("type tests passed");', '',
             [out('types', 'type tests passed'), pattern('expect-error', r'@ts-expect-error', 'Add an expected error.')]),
    ]),
    assignment('Test Partial', '''
        Declare `Equal` and `Expect`. Write `type _p = Expect<Equal<Partial<{ a: number }>, { a?: number }>>;` and log `"partial ok"`.
    ''', ['Shows `partial ok`', 'Uses Expect<Equal<…>>'],
        'type Equal<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;\ntype Expect<T extends true> = T;\ntype _p = Expect<Equal<Partial<{ a: number }>, { a?: number }>>;\nconsole.log("partial ok");',
        ['ts.type-tests', 'ts.utility'], [out('Shows `partial ok`', 'partial ok'), pattern('Uses Expect<Equal<…>>', r'Expect\s*<\s*Equal\s*<', 'Write a type test.')], ['Copy Equal exactly.']),
], [('How do you test that code does NOT compile?', 'With `// @ts-expect-error` on the line.')])
