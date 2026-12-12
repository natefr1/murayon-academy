# TypeScript Module 8: React with TypeScript.
# Lessons run as plain .ts (no React install needed): the typing patterns are
# the same ones you use in .tsx files, shown alongside in read-alongs.
MOD[0] = 'ts-m08'

CONCEPTS.update({
    'ts.props': 'typing component props',
    'ts.state-types': 'typing state and useState',
    'ts.reducer': 'typed reducers with action unions',
    'ts.events': 'typing event handlers',
    'ts.hooks': 'typing custom hooks',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Typing props', 15, ['ts.props'], [
    teach('Components are typed functions', '''
        A React component is a function from **props** to UI. In a `.tsx` file:

        ```tsx
        interface LapRowProps {
          driver: string;
          secs: number;
          best?: boolean;
        }
        function LapRow({ driver, secs, best = false }: LapRowProps) {
          return <li className={best ? "best" : ""}>{driver}: {secs}s</li>;
        }
        ```

        Forget a required prop or pass the wrong type and the parent won't compile. In these lessons, components return strings so they run without React installed; the typing is identical.
    '''),
    read('A string component', [
        line('interface BadgeProps { label: string; tone?: "info" | "warn"; }', ''),
        line('function Badge({ label, tone = "info" }: BadgeProps): string {', ''),
        line('  return `[${tone}] ${label}`;', ''),
        line('}', ''),
        line('console.log(Badge({ label: "Pit open" }), Badge({ label: "Rain", tone: "warn" }));', '', ('What shows?', ['`[info] Pit open [warn] Rain`', 'A type error'], 0, '')),
    ], output='[info] Pit open [warn] Rain'),
    teach('children and callbacks', '''
        ```tsx
        interface CardProps {
          title: string;
          children: React.ReactNode;
          onClose?: () => void;
        }
        ```

        Callback props are function types. `React.ReactNode` is anything renderable.
    '''),
    read('Callback props', [
        line('interface ButtonProps { label: string; onPress: (label: string) => void; }', ''),
        line('function Button({ label, onPress }: ButtonProps): string { onPress(label); return `<${label}>`; }', ''),
        line('console.log(Button({ label: "Start", onPress: (l) => console.log("pressed", l) }));', '', ('What prints first?', ['`pressed Start`', '`<Start>`'], 0, '')),
    ], output='pressed Start\n<Start>'),
    quiz(
        ('How do you type props?', ['An interface for the props object', 'With `any`'], 0, ''),
        ('Optional prop syntax?', ['`best?: boolean`', '`best: optional`'], 0, ''),
    ),
    typealong('Lap list component', '''
        ```
        * Sam: 57s
          Ava: 58s
        ```
    ''', ['ts.props', 'ts.interface', 'ts.fn-types'], [
        walk('Declare `interface LapRowProps { driver: string; secs: number; best?: boolean; }` and `LapRow` returning `"* "` or `"  "` + text', '', '',
             'interface LapRowProps {\n  driver: string;\n  secs: number;\n  best?: boolean;\n}\nfunction LapRow({ driver, secs, best = false }: LapRowProps): string {\n  return `${best ? "*" : " "} ${driver}: ${secs}s`;\n}', '',
             [pattern('props', r'interface\s+LapRowProps', 'Declare the props interface.'), probe('row', 'LapRow({ driver: "A", secs: 1 })', '"  A: 1s"', 'Write LapRow.')]),
        walk('Write `LapList({ laps }: { laps: { driver: string; secs: number }[] }): string` sorting and marking the best; log it', '', '',
             'function LapList({ laps }: { laps: { driver: string; secs: number }[] }): string {\n  const sorted = [...laps].sort((a, b) => a.secs - b.secs);\n  return sorted.map((l, i) => LapRow({ ...l, best: i === 0 })).join("\\n");\n}\nconsole.log(LapList({ laps: [{ driver: "Ava", secs: 58 }, { driver: "Sam", secs: 57 }] }));', '',
             [out('list', '* Sam: 57s\n  Ava: 58s')]),
    ]),
    assignment('Price tag', '''
        Declare `interface PriceTagProps { name: string; price: number; sale?: number; }` and `PriceTag(props): string` returning `` `${name} $${price}` `` or, with a sale price, `` `${name} $${sale} (was $${price})` ``. Log one of each (turbo 900; seat 300 on sale 250).
    ''', ['Shows `turbo $900` then `seat $250 (was $300)`'],
        'interface PriceTagProps {\n  name: string;\n  price: number;\n  sale?: number;\n}\nfunction PriceTag({ name, price, sale }: PriceTagProps): string {\n  return sale === undefined ? `${name} $${price}` : `${name} $${sale} (was $${price})`;\n}\nconsole.log(PriceTag({ name: "turbo", price: 900 }));\nconsole.log(PriceTag({ name: "seat", price: 300, sale: 250 }));',
        ['ts.props', 'ts.interface', 'ts.optional-prop'], [out('Shows `turbo $900` then `seat $250 (was $300)`', 'turbo $900\nseat $250 (was $300)')], ['Check `sale === undefined`.']),
], [('How are React props typed?', 'With an interface describing the props object.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Typing state', 12, ['ts.state-types'], [
    teach('useState<T>', '''
        `useState` infers from the initial value. When it can't (empty array, null), give the type:

        ```tsx
        const [laps, setLaps] = useState<number[]>([]);
        const [user, setUser] = useState<User | null>(null);
        ```

        Then `setLaps("x")` won't compile, and `user` must be null-checked before use.
    '''),
    read('A typed state container', [
        line('function useState<T>(initial: T): [() => T, (next: T) => void] {', 'A tiny stand-in for React\'s hook.'),
        line('  let value = initial;', ''),
        line('  return [() => value, (next) => { value = next; }];', ''),
        line('}', ''),
        line('const [laps, setLaps] = useState<number[]>([]);', ''),
        line('setLaps([...laps(), 58]);', ''),
        line('console.log(laps());', '', ('What shows?', ['`[ 58 ]`', '`[]`'], 0, '')),
    ], output='[ 58 ]'),
    teach('Functional updates', '''
        `setCount((c) => c + 1)` receives the previous value typed as `T`. Prefer it when the new state depends on the old.
    '''),
    read('Nullable state', [
        line('type User = { name: string };', ''),
        line('let user: User | null = null;', ''),
        line('console.log(user?.name ?? "signed out");', ''),
        line('user = { name: "Nathan" };', ''),
        line('console.log(user?.name ?? "signed out");', '', ('Second line shown?', ['`Nathan`', '`signed out`'], 0, '')),
    ], output='signed out\nNathan'),
    quiz(
        ('When do you pass a type to useState?', ['When the initial value can\'t show it (e.g. [] or null)', 'Always'], 0, ''),
        ('`useState<User | null>(null)` means...', ['user may be null and must be checked', 'user is always a User'], 0, ''),
    ),
    typealong('Counter hook', '''
        ```
        0
        3
        ```
    ''', ['ts.state-types', 'ts.generic-fn'], [
        walk('Write `useState<T>(initial: T)` returning `[get, set]` where `set` accepts `T | ((prev: T) => T)`', '', '',
             'function useState<T>(initial: T): [() => T, (next: T | ((prev: T) => T)) => void] {\n  let value = initial;\n  const get = (): T => value;\n  const set = (next: T | ((prev: T) => T)): void => {\n    value = typeof next === "function" ? (next as (prev: T) => T)(value) : next;\n  };\n  return [get, set];\n}', '',
             [pattern('hook', r'function\s+useState\s*<\s*T\s*>', 'Write the generic hook.')]),
        walk('Create a number counter, log it, increment three times with functional updates, log again', '', '',
             'const [count, setCount] = useState(0);\nconsole.log(count());\nfor (let i = 0; i < 3; i++) setCount((c) => c + 1);\nconsole.log(count());', '',
             [out('count', '0\n3')]),
    ]),
    assignment('Cart state', '''
        Copy the walkthrough's `useState`. Create `useState<string[]>([])` for a cart, add `"turbo"` then `"seat"` with functional updates, and log the cart joined with `, `.
    ''', ['Shows `turbo, seat`'],
        'function useState<T>(initial: T): [() => T, (next: T | ((prev: T) => T)) => void] {\n  let value = initial;\n  const get = (): T => value;\n  const set = (next: T | ((prev: T) => T)): void => {\n    value = typeof next === "function" ? (next as (prev: T) => T)(value) : next;\n  };\n  return [get, set];\n}\nconst [cart, setCart] = useState<string[]>([]);\nsetCart((c) => [...c, "turbo"]);\nsetCart((c) => [...c, "seat"]);\nconsole.log(cart().join(", "));',
        ['ts.state-types', 'ts.generic-fn'], [out('Shows `turbo, seat`', 'turbo, seat')], ['`useState<string[]>([])`.']),
], [('Why annotate `useState<number[]>([])`?', 'An empty array alone can\'t tell TS the element type.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Typed reducers', 15, ['ts.reducer'], [
    teach('Actions as a discriminated union', '''
        `useReducer` shines with TypeScript:

        ```ts
        type Action =
          | { type: "add"; secs: number }
          | { type: "clear" };
        function reducer(state: State, action: Action): State { ... }
        ```

        `dispatch({ type: "add" })` without `secs` won't compile, and the switch narrows each action.
    '''),
    read('A reducer', [
        line('type State = { laps: number[] };', ''),
        line('type Action = { type: "add"; secs: number } | { type: "clear" };', ''),
        line('function reducer(s: State, a: Action): State {', ''),
        line('  switch (a.type) { case "add": return { laps: [...s.laps, a.secs] }; case "clear": return { laps: [] }; }', ''),
        line('}', ''),
        line('let s: State = { laps: [] };', ''),
        line('s = reducer(s, { type: "add", secs: 58 });', ''),
        line('s = reducer(s, { type: "add", secs: 61 });', ''),
        line('console.log(s.laps);', '', ('What shows?', ['`[ 58, 61 ]`', '`[]`'], 0, '')),
    ], output='[ 58, 61 ]'),
    teach('Reducers are pure', '''
        A reducer never mutates `state`; it returns a new object. That makes them trivial to test: input state + action → output state. No React needed.
    '''),
    read('Replaying actions', [
        line('const add = (n: number, a: { by: number }) => n + a.by;', ''),
        line('console.log([{ by: 2 }, { by: 3 }].reduce(add, 0));', 'Array.reduce is the same idea.', ('What shows?', ['`5`', '`6`'], 0, '')),
    ], output='5'),
    quiz(
        ('Why type actions as a union?', ['Each action\'s payload is checked and narrowed', 'Speed'], 0, ''),
        ('Should a reducer mutate state?', ['No: return new state', 'Yes'], 0, ''),
    ),
    typealong('Cart reducer', '''
        ```
        2 items, $1200
        1 items, $900
        0 items, $0
        ```
    ''', ['ts.reducer', 'ts.discriminated', 'ts.alias'], [
        walk('Declare `type Item = { name: string; price: number };`, `type State = { items: Item[] };` and `type Action = { type: "add"; item: Item } | { type: "remove"; name: string } | { type: "clear" };`', '', '',
             'type Item = { name: string; price: number };\ntype State = { items: Item[] };\ntype Action = { type: "add"; item: Item } | { type: "remove"; name: string } | { type: "clear" };', '',
             [pattern('action', r'type\s+Action\s*=[\s\S]*"add"[\s\S]*"remove"[\s\S]*"clear"', 'Declare the action union.')]),
        walk('Write `reducer(s: State, a: Action): State` handling all three', '', '',
             'function reducer(s: State, a: Action): State {\n  switch (a.type) {\n    case "add":\n      return { items: [...s.items, a.item] };\n    case "remove":\n      return { items: s.items.filter((i) => i.name !== a.name) };\n    case "clear":\n      return { items: [] };\n  }\n}', '',
             [probe('reducer', 'reducer({ items: [] }, { type: "add", item: { name: "x", price: 1 } }).items.length', '1', 'Handle add.')]),
        walk('Dispatch add turbo 900, add seat 300 (log), remove seat (log), clear (log) using a `summary` helper', '', '',
             'const summary = (s: State): string => `${s.items.length} items, $${s.items.reduce((t, i) => t + i.price, 0)}`;\nlet state: State = { items: [] };\nstate = reducer(state, { type: "add", item: { name: "turbo", price: 900 } });\nstate = reducer(state, { type: "add", item: { name: "seat", price: 300 } });\nconsole.log(summary(state));\nstate = reducer(state, { type: "remove", name: "seat" });\nconsole.log(summary(state));\nstate = reducer(state, { type: "clear" });\nconsole.log(summary(state));', '',
             [out('cart', '2 items, $1200\n1 items, $900\n0 items, $0')]),
    ]),
    assignment('Timer reducer', '''
        Declare `type State = { running: boolean; secs: number };` and `type Action = { type: "start" } | { type: "tick" } | { type: "reset" };` (tick adds 1 only while running). Start, tick twice, log `secs`; then reset and log `secs`.
    ''', ['Shows `2` then `0`'],
        'type State = { running: boolean; secs: number };\ntype Action = { type: "start" } | { type: "tick" } | { type: "reset" };\nfunction reducer(s: State, a: Action): State {\n  switch (a.type) {\n    case "start":\n      return { ...s, running: true };\n    case "tick":\n      return s.running ? { ...s, secs: s.secs + 1 } : s;\n    case "reset":\n      return { running: false, secs: 0 };\n  }\n}\nlet s: State = { running: false, secs: 0 };\nconst actions: Action[] = [{ type: "start" }, { type: "tick" }, { type: "tick" }];\nfor (const a of actions) s = reducer(s, a);\nconsole.log(s.secs);\ns = reducer(s, { type: "reset" });\nconsole.log(s.secs);',
        ['ts.reducer', 'ts.discriminated', 'ts.alias'], [out('Shows `2` then `0`', '2\n0')], ['Same shape as the cart reducer.']),
], [('What makes a reducer type-safe?', 'A discriminated union of actions and a switch on `type`.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Typing events', 12, ['ts.events'], [
    teach('Event handler types', '''
        In `.tsx`:

        ```tsx
        function onChange(e: React.ChangeEvent<HTMLInputElement>) {
          setName(e.target.value);
        }
        function onSubmit(e: React.FormEvent<HTMLFormElement>) {
          e.preventDefault();
        }
        ```

        Inline handlers infer automatically: `<input onChange={(e) => setName(e.target.value)} />`. You only write the type when the handler is declared separately.
    '''),
    read('Generic event shapes', [
        line('type ChangeEvent<T> = { target: T };', 'Simplified stand-in.'),
        line('type Input = { value: string };', ''),
        line('const onChange = (e: ChangeEvent<Input>): string => e.target.value.trim();', ''),
        line('console.log(onChange({ target: { value: "  Ava " } }));', '', ('What shows?', ['`Ava`', '`  Ava `'], 0, '')),
    ], output='Ava'),
    teach('Typed custom events', '''
        For your own components, type the callback with the data the parent needs, not the raw DOM event:

        ```ts
        onSelect: (car: Car) => void
        ```

        The parent never digs through `e.target`.
    '''),
    read('Event maps', [
        line('type Events = { lap: { secs: number }; pit: { tyre: string } };', ''),
        line('function emit<K extends keyof Events>(name: K, data: Events[K]): string { return `${String(name)} ${JSON.stringify(data)}`; }', ''),
        line('console.log(emit("pit", { tyre: "soft" }));', '`emit("pit", { secs: 1 })` would not compile.', ('What shows?', ['`pit {"tyre":"soft"}`', 'A type error'], 0, '')),
    ], output='pit {"tyre":"soft"}'),
    quiz(
        ('When must you write an event type?', ['When the handler is declared separately', 'Never'], 0, ''),
        ('Better callback prop?', ['`onSelect: (car: Car) => void`', '`onSelect: (e: any) => void`'], 0, ''),
    ),
    typealong('Form handlers', '''
        ```
        name=Nathan
        submitted Nathan
        ```
    ''', ['ts.events', 'ts.generic-type', 'ts.keyof'], [
        walk('Declare `type ChangeEvent<T> = { target: T };`, `type FormEvent = { preventDefault(): void };` and `let name = "";`', '', '',
             'type ChangeEvent<T> = { target: T };\ntype FormEvent = { preventDefault(): void };\nlet name = "";', '',
             [pattern('types', r'type\s+ChangeEvent\s*<\s*T\s*>', 'Declare the event types.')]),
        walk('Write `onChange(e: ChangeEvent<{ value: string }>): void` and `onSubmit(e: FormEvent): void`; fire both with fake events', '', '',
             'function onChange(e: ChangeEvent<{ value: string }>): void {\n  name = e.target.value;\n  console.log(`name=${name}`);\n}\nfunction onSubmit(e: FormEvent): void {\n  e.preventDefault();\n  console.log(`submitted ${name}`);\n}\nonChange({ target: { value: "Nathan" } });\nonSubmit({ preventDefault: () => {} });', '',
             [out('form', 'name=Nathan\nsubmitted Nathan')]),
    ]),
    assignment('Typed emitter', '''
        Declare `type Events = { shift: { gear: number }; brake: { pct: number } };` and `emit<K extends keyof Events>(name: K, data: Events[K]): string` returning `` `${String(name)}:${JSON.stringify(data)}` ``. Log `emit("shift", { gear: 3 })`.
    ''', ['Shows `shift:{"gear":3}`', 'Uses keyof'],
        'type Events = { shift: { gear: number }; brake: { pct: number } };\nfunction emit<K extends keyof Events>(name: K, data: Events[K]): string {\n  return `${String(name)}:${JSON.stringify(data)}`;\n}\nconsole.log(emit("shift", { gear: 3 }));',
        ['ts.events', 'ts.keyof'], [out('Shows `shift:{"gear":3}`', 'shift:{"gear":3}'), pattern('Uses keyof', r'K\s+extends\s+keyof\s+Events', 'Constrain K.')], ['`Events[K]` for the data.']),
], [('Type for a separately declared input change handler?', '`React.ChangeEvent<HTMLInputElement>`.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Custom hooks', 12, ['ts.hooks'], [
    teach('Hooks are typed functions too', '''
        A custom hook returns typed state and actions:

        ```ts
        function useLaps(): { laps: number[]; add(secs: number): void; best: number | null } { ... }
        ```

        Return an **object** (named fields) for several values, or `as const` for a tuple:

        ```ts
        return [value, setValue] as const;   // readonly [T, (v: T) => void]
        ```
    '''),
    read('as const tuple return', [
        line('function useToggle(initial = false) {', ''),
        line('  let on = initial;', ''),
        line('  const toggle = () => { on = !on; return on; };', ''),
        line('  return [() => on, toggle] as const;', 'Without `as const` the type would be an array of a union.'),
        line('}', ''),
        line('const [isOn, toggle] = useToggle();', ''),
        line('toggle();', ''),
        line('console.log(isOn());', '', ('What shows?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    teach('Generic hooks', '''
        `useFetch<T>(url)` returning `{ data: T | null; error: string | null; loading: boolean }` is the classic generic hook. Better still: return the discriminated `Load` union from Module 5.
    '''),
    read('Real hook (reference)', [
        line('function useLaps() {', ''),
        line('  const [laps, setLaps] = useState<number[]>([]);', ''),
        line('  const add = (secs: number) => setLaps((l) => [...l, secs]);', ''),
        line('  const best = laps.length ? Math.min(...laps) : null;', ''),
        line('  return { laps, add, best };', ''),
        line('}', ''),
    ], intro='Reference .tsx code: read along.'),
    quiz(
        ('Why `as const` on a tuple return?', ['Keeps each position\'s type', 'Freezes it'], 0, ''),
        ('Good return shape for many values?', ['An object with named fields', 'A long tuple'], 0, ''),
    ),
    typealong('useLaps', '''
        ```
        best 57 of 3
        none yet
        ```
    ''', ['ts.hooks', 'ts.state-types', 'ts.null'], [
        walk('Write `useLaps()` returning `{ laps: () => number[]; add(secs: number): void; best(): number | null }`', '', '',
             'function useLaps(): { laps: () => number[]; add(secs: number): void; best(): number | null } {\n  let laps: number[] = [];\n  return {\n    laps: () => laps,\n    add(secs: number) {\n      laps = [...laps, secs];\n    },\n    best: () => (laps.length ? Math.min(...laps) : null),\n  };\n}', '',
             [pattern('hook', r'function\s+useLaps\s*\(\s*\)\s*:', 'Annotate the return type.')]),
        walk('Use it: add 58, 57, 61 and log best; then a fresh one with no laps', '', '',
             'const a = useLaps();\nfor (const t of [58, 57, 61]) a.add(t);\nconsole.log(`best ${a.best()} of ${a.laps().length}`);\nconst b = useLaps();\nconsole.log(b.best() === null ? "none yet" : `best ${b.best()}`);', '',
             [out('laps', 'best 57 of 3\nnone yet')]),
    ]),
    assignment('useToggle', '''
        Write `useToggle(initial: boolean)` returning `[() => boolean, () => void] as const`. Start false, toggle three times, log the value.
    ''', ['Shows `true`', 'Returns a const tuple'],
        'function useToggle(initial: boolean) {\n  let on = initial;\n  const toggle = (): void => {\n    on = !on;\n  };\n  return [() => on, toggle] as const;\n}\nconst [isOn, toggle] = useToggle(false);\nfor (let i = 0; i < 3; i++) toggle();\nconsole.log(isOn());',
        ['ts.hooks', 'ts.enum-const'], [out('Shows `true`', 'true'), pattern('Returns a const tuple', r'as\s+const', 'Return with `as const`.')], ['Odd number of toggles.']),
], [('How should a custom hook return several values?', 'A typed object, or a tuple with `as const`.')])
