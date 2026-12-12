# TypeScript Module 13: advanced architecture.
MOD[0] = 'ts-m13'

CONCEPTS.update({
    'ts.state-machine': 'typed state machines',
    'ts.result-pipeline': 'Result pipelines instead of exceptions',
    'ts.event-sourcing': 'event sourcing',
    'ts.ports': 'ports and adapters (hexagonal architecture)',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Typed state machines', 15, ['ts.state-machine'], [
    teach('Only legal moves', '''
        Many features are state machines: an order, a race session, a checkout. Encode the **allowed transitions** in types:

        ```ts
        type State = "idle" | "racing" | "pitting" | "finished";
        const transitions = {
          idle: ["racing"],
          racing: ["pitting", "finished"],
          pitting: ["racing"],
          finished: [],
        } as const satisfies Record<State, readonly State[]>;
        ```

        `satisfies` checks the object matches a type **without** widening it, so the literal arrays stay precise.
    '''),
    read('satisfies', [
        line('type Tyre = "soft" | "hard";', ''),
        line('const grip = { soft: 3, hard: 1 } satisfies Record<Tyre, number>;', 'A missing tyre would not compile.'),
        line('console.log(grip.soft - grip.hard);', '', ('What shows?', ['`2`', '`4`'], 0, '')),
    ], output='2'),
    teach('Events drive transitions', '''
        Combine a discriminated **state** (with data per state) and an **event** union. The transition function returns the next state or rejects the event. XState is a full library for this pattern.
    '''),
    read('Checking a move', [
        line('type S = "idle" | "racing" | "done";', ''),
        line('const allowed: Record<S, S[]> = { idle: ["racing"], racing: ["done"], done: [] };', ''),
        line('const can = (from: S, to: S) => allowed[from].includes(to);', ''),
        line('console.log(can("idle", "racing"), can("idle", "done"));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    quiz(
        ('What does `satisfies` do?', ['Checks a value matches a type without widening it', 'Casts it'], 0, ''),
        ('Why model features as state machines?', ['Illegal transitions become impossible or rejected', 'Less code always'], 0, ''),
    ),
    typealong('Race session machine', '''
        ```
        idle -> racing
        racing -> pitting
        pitting -> finished rejected
        pitting -> racing
        racing -> finished
        ```
    ''', ['ts.state-machine', 'ts.enum-const', 'ts.union'], [
        walk('Declare `type State = "idle" | "racing" | "pitting" | "finished";` and the `transitions` table with `satisfies Record<State, readonly State[]>`', '', '',
             'type State = "idle" | "racing" | "pitting" | "finished";\nconst transitions = {\n  idle: ["racing"],\n  racing: ["pitting", "finished"],\n  pitting: ["racing"],\n  finished: [],\n} as const satisfies Record<State, readonly State[]>;', '',
             [pattern('satisfies', r'satisfies\s+Record\s*<\s*State', 'Use `satisfies`.')]),
        walk('Write `move(from: State, to: State): State` that logs and returns `to` if allowed, else logs `rejected` and stays; run a sequence', '', '',
             'function move(from: State, to: State): State {\n  if ((transitions[from] as readonly State[]).includes(to)) {\n    console.log(`${from} -> ${to}`);\n    return to;\n  }\n  console.log(`${from} -> ${to} rejected`);\n  return from;\n}\nlet s: State = "idle";\nconst plan: State[] = ["racing", "pitting", "finished", "racing", "finished"];\nfor (const next of plan) s = move(s, next);', '',
             [out('machine', 'idle -> racing\nracing -> pitting\npitting -> finished rejected\npitting -> racing\nracing -> finished')]),
    ]),
    assignment('Door machine', '''
        Declare `type Door = "open" | "closed" | "locked";` with transitions open→closed, closed→open/locked, locked→closed (use `satisfies`). Starting closed, try `locked`, `open`, `closed` in that order and log the final state.
    ''', ['Shows `closed`', 'Uses satisfies'],
        'type Door = "open" | "closed" | "locked";\nconst transitions = {\n  open: ["closed"],\n  closed: ["open", "locked"],\n  locked: ["closed"],\n} as const satisfies Record<Door, readonly Door[]>;\nlet d: Door = "closed";\nconst tries: Door[] = ["locked", "open", "closed"];\nfor (const t of tries) if ((transitions[d] as readonly Door[]).includes(t)) d = t;\nconsole.log(d);',
        ['ts.state-machine', 'ts.enum-const'], [out('Shows `closed`', 'closed'), pattern('Uses satisfies', r'satisfies\s+Record', 'Use `satisfies`.')], ['locked → open is rejected; then locked → closed.']),
], [('What does a typed state machine prevent?', 'Moving between states that aren\'t allowed.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Result pipelines', 12, ['ts.result-pipeline'], [
    teach('Errors as values', '''
        Exceptions are invisible in types: nothing says `parse()` may throw. A `Result` makes failure part of the signature:

        ```ts
        type Result<T, E = string> = { ok: true; value: T } | { ok: false; error: E };
        ```

        Then chain steps with a helper that stops at the first error.
    '''),
    read('andThen', [
        line('type Result<T> = { ok: true; value: T } | { ok: false; error: string };', ''),
        line('const andThen = <A, B>(r: Result<A>, f: (a: A) => Result<B>): Result<B> => (r.ok ? f(r.value) : r);', ''),
        line('const half = (n: number): Result<number> => (n % 2 === 0 ? { ok: true, value: n / 2 } : { ok: false, error: `${n} is odd` });', ''),
        line('const r = andThen(andThen({ ok: true, value: 12 }, half), half);', ''),
        line('console.log(r.ok ? r.value : r.error);', '', ('What shows?', ['`3`', '`6 is odd`'], 0, '')),
    ], output='3'),
    teach('When to use which', '''
        - **Result**: expected failures callers should handle (validation, not found).
        - **Exceptions**: real bugs and truly exceptional situations.

        Libraries like `neverthrow` provide a polished `Result` type.
    '''),
    read('Stopping early', [
        line('type Result<T> = { ok: true; value: T } | { ok: false; error: string };', ''),
        line('const andThen = <A, B>(r: Result<A>, f: (a: A) => Result<B>): Result<B> => (r.ok ? f(r.value) : r);', ''),
        line('const half = (n: number): Result<number> => (n % 2 === 0 ? { ok: true, value: n / 2 } : { ok: false, error: `${n} is odd` });', ''),
        line('const r = andThen(andThen({ ok: true, value: 6 }, half), half);', '6 → 3 → fails'),
        line('console.log(r.ok ? r.value : r.error);', '', ('What shows?', ['`3 is odd`', '`1.5`'], 0, '')),
    ], output='3 is odd'),
    quiz(
        ('Advantage of Result over throw?', ['Failure is visible in the type', 'Faster'], 0, ''),
        ('`andThen` on a failed result...', ['passes the failure through', 'runs the function anyway'], 0, ''),
    ),
    typealong('Order pipeline', '''
        ```
        charged $974 for turbo
        error: out of stock: wing
        error: unknown part: cape
        ```
    ''', ['ts.result-pipeline', 'ts.generic-fn', 'ts.discriminated'], [
        walk('Declare `Result<T>`, `ok`, `err` and `andThen`', '', '',
             'type Result<T> = { ok: true; value: T } | { ok: false; error: string };\nconst ok = <T>(value: T): Result<T> => ({ ok: true, value });\nconst err = <T>(error: string): Result<T> => ({ ok: false, error });\nconst andThen = <A, B>(r: Result<A>, f: (a: A) => Result<B>): Result<B> => (r.ok ? f(r.value) : r);', '',
             [pattern('andThen', r'const\s+andThen\s*=', 'Write andThen.')]),
        walk('Write steps `find`, `inStock`, `charge` (8.25% tax, rounded) and run three orders', '', '',
             'const catalog: Record<string, { price: number; stock: number }> = { turbo: { price: 900, stock: 2 }, wing: { price: 400, stock: 0 } };\nconst find = (name: string): Result<{ name: string; price: number; stock: number }> =>\n  catalog[name] ? ok({ name, ...catalog[name] }) : err(`unknown part: ${name}`);\nconst inStock = (p: { name: string; price: number; stock: number }) => (p.stock > 0 ? ok(p) : err<typeof p>(`out of stock: ${p.name}`));\nconst charge = (p: { name: string; price: number }): Result<string> => ok(`charged $${Math.round(p.price * 1.0825)} for ${p.name}`);\nfor (const name of ["turbo", "wing", "cape"]) {\n  const r = andThen(andThen(find(name), inStock), charge);\n  console.log(r.ok ? r.value : `error: ${r.error}`);\n}', '',
             [out('pipeline', 'charged $974 for turbo\nerror: out of stock: wing\nerror: unknown part: cape')]),
    ]),
    assignment('Parse pipeline', '''
        With the same `Result`, `ok`, `err` and `andThen`, write `toNumber(s: string): Result<number>` (error `not a number`) and `positive(n: number): Result<number>` (error `not positive`). Run `"42"`, `"x"` and `"-3"` through both and log the value or `error: …`.
    ''', ['Shows `42`, `error: not a number`, `error: not positive`'],
        'type Result<T> = { ok: true; value: T } | { ok: false; error: string };\nconst ok = <T>(value: T): Result<T> => ({ ok: true, value });\nconst err = <T>(error: string): Result<T> => ({ ok: false, error });\nconst andThen = <A, B>(r: Result<A>, f: (a: A) => Result<B>): Result<B> => (r.ok ? f(r.value) : r);\nconst toNumber = (s: string): Result<number> => (Number.isNaN(Number(s)) ? err("not a number") : ok(Number(s)));\nconst positive = (n: number): Result<number> => (n > 0 ? ok(n) : err("not positive"));\nfor (const s of ["42", "x", "-3"]) {\n  const r = andThen(toNumber(s), positive);\n  console.log(r.ok ? r.value : `error: ${r.error}`);\n}',
        ['ts.result-pipeline', 'ts.generic-fn'], [out('Shows `42`, `error: not a number`, `error: not positive`', '42\nerror: not a number\nerror: not positive')], ['`Number.isNaN(Number(s))`.']),
], [('When should you return a Result instead of throwing?', 'For expected failures callers must handle.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Event sourcing', 15, ['ts.event-sourcing'], [
    teach('Store what happened, not just the result', '''
        Instead of overwriting a balance, store every **event** and compute state by replaying them:

        ```ts
        type Event = { type: "deposited"; amount: number } | { type: "withdrew"; amount: number };
        const balance = events.reduce(apply, 0);
        ```

        You get a full audit log for free, can rebuild any past state, and can add new views later. Trading systems and banks love this.
    '''),
    read('Replay', [
        line('type Ev = { type: "add"; n: number } | { type: "sub"; n: number };', ''),
        line('const apply = (s: number, e: Ev) => (e.type === "add" ? s + e.n : s - e.n);', ''),
        line('const log: Ev[] = [{ type: "add", n: 100 }, { type: "sub", n: 30 }, { type: "add", n: 5 }];', ''),
        line('console.log(log.reduce(apply, 0), log.slice(0, 2).reduce(apply, 0));', 'Full state, and state after two events.', ('What shows?', ['`75 70`', '`75 75`'], 0, '')),
    ], output='75 70'),
    teach('Commands vs events', '''
        A **command** is a request ("withdraw 50") that may be rejected. An **event** is a fact ("withdrew 50") that already happened and is never changed. Validate commands against current state; only then append events.
    '''),
    read('Projections', [
        line('type Ev = { type: "lap"; driver: string; secs: number };', ''),
        line('const log: Ev[] = [{ type: "lap", driver: "Ava", secs: 58 }, { type: "lap", driver: "Ava", secs: 57 }];', ''),
        line('const best = log.reduce<Record<string, number>>((m, e) => ({ ...m, [e.driver]: Math.min(m[e.driver] ?? Infinity, e.secs) }), {});', 'A projection: a view built from events.'),
        line('console.log(best);', '', ('What shows?', ['`{ Ava: 57 }`', '`{ Ava: 58 }`'], 0, '')),
    ], output='{ Ava: 57 }'),
    quiz(
        ('What is stored in event sourcing?', ['Every event that happened', 'Only the latest state'], 0, ''),
        ('Command vs event?', ['A command may be rejected; an event is a fact', 'Same'], 0, ''),
    ),
    typealong('Trading account', '''
        ```
        rejected: insufficient funds
        balance 1450
        events 3
        ```
    ''', ['ts.event-sourcing', 'ts.discriminated', 'ts.reducer'], [
        walk('Declare `type Event = { type: "deposited"; amount: number } | { type: "withdrew"; amount: number };` and `apply(balance: number, e: Event): number`', '', '',
             'type Event = { type: "deposited"; amount: number } | { type: "withdrew"; amount: number };\nfunction apply(balance: number, e: Event): number {\n  return e.type === "deposited" ? balance + e.amount : balance - e.amount;\n}', '',
             [pattern('event', r'type\s+Event\s*=', 'Declare the events.')]),
        walk('Write `class Account` with private `events: Event[]`, `balance` getter (replay), `deposit`, and `withdraw` that rejects overdrafts', '', '',
             'class Account {\n  private events: Event[] = [];\n  get balance(): number {\n    return this.events.reduce(apply, 0);\n  }\n  get count(): number {\n    return this.events.length;\n  }\n  deposit(amount: number): void {\n    this.events.push({ type: "deposited", amount });\n  }\n  withdraw(amount: number): string | null {\n    if (amount > this.balance) return "insufficient funds";\n    this.events.push({ type: "withdrew", amount });\n    return null;\n  }\n}', '',
             [pattern('account', r'class\s+Account', 'Write the class.')]),
        walk('Deposit 1000, deposit 500, withdraw 2000 (log rejection), withdraw 50; log balance and event count', '', '',
             'const acct = new Account();\nacct.deposit(1000);\nacct.deposit(500);\nconst e1 = acct.withdraw(2000);\nif (e1) console.log(`rejected: ${e1}`);\nacct.withdraw(50);\nconsole.log(`balance ${acct.balance}`);\nconsole.log(`events ${acct.count}`);', '',
             [out('account', 'rejected: insufficient funds\nbalance 1450\nevents 3')]),
    ]),
    assignment('Inventory events', '''
        Declare `type Ev = { type: "received"; qty: number } | { type: "sold"; qty: number };`. Replay `[received 10, sold 3, received 5, sold 4]` with `reduce` to log the stock, and the stock after only the first two events.
    ''', ['Shows `8` then `7`'],
        'type Ev = { type: "received"; qty: number } | { type: "sold"; qty: number };\nconst apply = (s: number, e: Ev): number => (e.type === "received" ? s + e.qty : s - e.qty);\nconst log: Ev[] = [\n  { type: "received", qty: 10 },\n  { type: "sold", qty: 3 },\n  { type: "received", qty: 5 },\n  { type: "sold", qty: 4 },\n];\nconsole.log(log.reduce(apply, 0));\nconsole.log(log.slice(0, 2).reduce(apply, 0));',
        ['ts.event-sourcing', 'ts.discriminated'], [out('Shows `8` then `7`', '8\n7')], ['`slice(0, 2)` for the past state.']),
], [('What is event sourcing?', 'Storing every event and computing state by replaying them.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Ports and adapters', 12, ['ts.ports'], [
    teach('The core knows nothing outside', '''
        **Hexagonal architecture**: business logic sits in the middle and talks to the world only through **ports** (interfaces). **Adapters** implement them:

        ```text
          HTTP adapter ─┐                     ┌─ Postgres adapter
          CLI adapter  ─┼─▶ [ core + ports ] ◀┼─ Stripe adapter
          Test adapter ─┘                     └─ Memory adapter
        ```

        Swap Stripe for PayPal by writing a new adapter; the core never changes.
    '''),
    read('A port and two adapters', [
        line('interface PaymentPort { charge(cents: number): string; }', ''),
        line('const stripe: PaymentPort = { charge: (c) => `stripe:${c}` };', ''),
        line('const fake: PaymentPort = { charge: (c) => `fake:${c}` };', ''),
        line('const checkout = (p: PaymentPort, cents: number) => p.charge(cents);', 'The core only sees the port.'),
        line('console.log(checkout(stripe, 900), checkout(fake, 900));', '', ('What shows?', ['`stripe:900 fake:900`', '`900 900`'], 0, '')),
    ], output='stripe:900 fake:900'),
    teach('Dependencies point inward', '''
        Adapters import the core's port types; the core never imports an adapter. That rule keeps business logic testable and framework-free for years.
    '''),
    read('Folder layout (reference)', [
        line('src/core/       // entities, use cases, ports (no imports from outside)', ''),
        line('src/adapters/   // http/, db/, payments/ implementing core ports', ''),
        line('src/main.ts     // composition root wiring adapters into the core', ''),
    ], intro='Read along.'),
    quiz(
        ('What is a port?', ['An interface the core needs', 'A network socket'], 0, ''),
        ('Which way do imports point?', ['Adapters → core', 'Core → adapters'], 0, ''),
    ),
    typealong('Checkout with ports', '''
        ```
        order 1: charged 974 via fake-pay, emailed ava@x.com
        ```
    ''', ['ts.ports', 'ts.di', 'ts.interface'], [
        walk('Declare ports `interface Payments { charge(cents: number): string; }` and `interface Notifier { notify(to: string, msg: string): string; }`', '', '',
             'interface Payments {\n  charge(cents: number): string;\n}\ninterface Notifier {\n  notify(to: string, msg: string): string;\n}', '',
             [pattern('ports', r'interface\s+Payments[\s\S]*interface\s+Notifier', 'Declare both ports.')]),
        walk('Write the core `class Checkout` (constructor takes both ports) with `place(id: number, email: string, price: number): string`', '', '',
             'class Checkout {\n  constructor(\n    private pay: Payments,\n    private notifier: Notifier,\n  ) {}\n  place(id: number, email: string, price: number): string {\n    const total = Math.round(price * 1.0825);\n    const receipt = this.pay.charge(total);\n    const sent = this.notifier.notify(email, `order ${id}`);\n    return `order ${id}: ${receipt}, ${sent}`;\n  }\n}', '',
             [pattern('core', r'class\s+Checkout', 'Write the core.')]),
        walk('Write fake adapters and place order 1 for ava@x.com at 900', '', '',
             'const fakePay: Payments = { charge: (c) => `charged ${c} via fake-pay` };\nconst fakeMail: Notifier = { notify: (to) => `emailed ${to}` };\nconsole.log(new Checkout(fakePay, fakeMail).place(1, "ava@x.com", 900));', '',
             [out('checkout', 'order 1: charged 974 via fake-pay, emailed ava@x.com')]),
    ]),
    assignment('Storage port', '''
        Declare `interface Storage { save(key: string, value: string): void; load(key: string): string | undefined; }`. Write a `memoryStorage` adapter (using a Map) and a core function `rememberDriver(s: Storage, name: string): string` that saves under `"driver"` and returns `` `saved ${s.load("driver")}` ``. Log it for `"Ava"`.
    ''', ['Shows `saved Ava`'],
        'interface Storage {\n  save(key: string, value: string): void;\n  load(key: string): string | undefined;\n}\nconst memoryStorage: Storage = (() => {\n  const m = new Map<string, string>();\n  return { save: (k, v) => void m.set(k, v), load: (k) => m.get(k) };\n})();\nfunction rememberDriver(s: Storage, name: string): string {\n  s.save("driver", name);\n  return `saved ${s.load("driver")}`;\n}\nconsole.log(rememberDriver(memoryStorage, "Ava"));',
        ['ts.ports', 'ts.interface'], [out('Shows `saved Ava`', 'saved Ava')], ['An IIFE around a Map.']),
], [('What is hexagonal architecture?', 'A core that talks to the world only through ports implemented by adapters.')])
