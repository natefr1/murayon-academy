# TypeScript Module 4: generics.
MOD[0] = 'ts-m04'

CONCEPTS.update({
    'ts.generic-fn': 'generic functions',
    'ts.generic-type': 'generic interfaces and types',
    'ts.constraints': 'generic constraints with extends',
    'ts.keyof': 'keyof and indexed access types',
    'ts.generic-class': 'generic classes',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Generic functions', 15, ['ts.generic-fn'], [
    teach('One function, many types', '''
        Without generics, a "first item" helper loses the type:

        ```ts
        function first(items: unknown[]): unknown { return items[0]; }
        ```

        A **type parameter** `<T>` keeps it:

        ```ts
        function first<T>(items: T[]): T | undefined {
          return items[0];
        }
        first([58, 61]);       // number | undefined
        first(["RX-7"]);       // string | undefined
        ```

        TypeScript infers `T` from the argument.
    '''),
    read('Generic in action', [
        line('function last<T>(items: T[]): T | undefined {', ''),
        line('  return items[items.length - 1];', ''),
        line('}', ''),
        line('const lap = last([58, 61, 57]);', 'lap: number | undefined'),
        line('console.log((lap ?? 0) + 1);', '', ('What shows?', ['`58`', '`62`'], 0, '')),
    ], output='58'),
    teach('Several type parameters', '''
        ```ts
        function pair<A, B>(a: A, b: B): [A, B] {
          return [a, b];
        }
        pair("Ava", 58);   // [string, number]
        ```

        You can pass the type explicitly too: `first<number>([])`.
    '''),
    read('Two parameters', [
        line('function pair<A, B>(a: A, b: B): [A, B] { return [a, b]; }', ''),
        line('const [name, secs] = pair("Ava", 58);', ''),
        line('console.log(name.toUpperCase(), secs.toFixed(1));', 'Both keep their real types.', ('What shows?', ['`AVA 58.0`', 'A type error'], 0, '')),
    ], output='AVA 58.0'),
    quiz(
        ('What does `<T>` declare?', ['A type parameter', 'A tag'], 0, ''),
        ('How does TS usually pick T?', ['Inference from the arguments', 'It defaults to any'], 0, ''),
    ),
    typealong('Generic helpers', '''
        ```
        RX-7
        [ 61, 58 ]
        ```
    ''', ['ts.generic-fn', 'ts.arrays'], [
        walk('Write `first<T>(items: T[]): T | undefined`', '', '', 'function first<T>(items: T[]): T | undefined {\n  return items[0];\n}', '',
             [pattern('generic', r'function\s+first\s*<\s*T\s*>\s*\(\s*items\s*:\s*T\[\]\s*\)\s*:\s*T\s*\|\s*undefined', 'Declare `<T>` and use it.'),
              probe('first', 'first([3, 4])', '3', 'Return items[0].')]),
        walk('Write `reversed<T>(items: T[]): T[]` returning a reversed copy', '', '', 'function reversed<T>(items: T[]): T[] {\n  return [...items].reverse();\n}', '',
             [probe('reversed', 'reversed([1, 2])', '[2,1]', 'Copy, then reverse.')]),
        walk('Log `first(["RX-7", "S13"])` and `reversed([58, 61])`', '', '', 'console.log(first(["RX-7", "S13"]));\nconsole.log(reversed([58, 61]));', '',
             [out('both', 'RX-7\n[ 61, 58 ]')]),
    ]),
    assignment('Generic repeat', '''
        Write `repeat<T>(value: T, times: number): T[]` using `Array(times).fill(value)`. Log `repeat("lap", 3)` and `repeat(0, 2)`.
    ''', ["Shows `[ 'lap', 'lap', 'lap' ]` then `[ 0, 0 ]`", 'Uses a type parameter'],
        'function repeat<T>(value: T, times: number): T[] {\n  return Array(times).fill(value);\n}\nconsole.log(repeat("lap", 3));\nconsole.log(repeat(0, 2));',
        ['ts.generic-fn'], [out("Shows `[ 'lap', 'lap', 'lap' ]` then `[ 0, 0 ]`", "[ 'lap', 'lap', 'lap' ]\n[ 0, 0 ]"), pattern('Uses a type parameter', r'repeat\s*<\s*T\s*>', 'Declare `<T>`.')],
        ['Return type `T[]`.']),
], [('Why use generics?', 'To write one function that keeps precise types for many inputs.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Generic types', 12, ['ts.generic-type'], [
    teach('Types with parameters', '''
        Interfaces and aliases take type parameters too:

        ```ts
        interface Box<T> { value: T; }
        type Result<T> = { ok: true; data: T } | { ok: false; error: string };
        ```

        You've already used built-in generics: `Array<T>`, `Map<K, V>`, `Promise<T>`, `Record<K, V>`.
    '''),
    read('A Result type', [
        line('type Result<T> = { ok: true; data: T } | { ok: false; error: string };', ''),
        line('const good: Result<number> = { ok: true, data: 58 };', ''),
        line('const bad: Result<number> = { ok: false, error: "no laps" };', ''),
        line('for (const r of [good, bad]) console.log(r.ok ? r.data : r.error);', 'Checking `ok` narrows the union.', ('Second line shown?', ['`no laps`', '`undefined`'], 0, '')),
    ], output='58\nno laps'),
    teach('Built-in utility generics', '''
        - `Record<string, number>`: object with string keys and number values.
        - `Partial<T>`: every property optional.
        - `Readonly<T>`: every property readonly.
        - `Pick<T, "a" | "b">` / `Omit<T, "c">`: choose properties.

        More in Module 5.
    '''),
    read('Record', [
        line('const best: Record<string, number> = { Ava: 58, Sam: 57 };', ''),
        line('best["Lee"] = 60;', ''),
        line('console.log(Object.keys(best).length);', '', ('What shows?', ['`3`', '`2`'], 0, '')),
    ], output='3'),
    quiz(
        ('What is `Promise<string>`?', ['A generic type: a promise of a string', 'A string'], 0, ''),
        ('`Record<string, number>` describes...', ['an array', 'an object with string keys and number values'], 1, ''),
    ),
    typealong('Safe division', '''
        ```
        58
        error: no laps
        ```
    ''', ['ts.generic-type', 'ts.narrowing', 'ts.fn-types'], [
        walk('Declare `type Result<T> = { ok: true; data: T } | { ok: false; error: string };`', '', '', 'type Result<T> = { ok: true; data: T } | { ok: false; error: string };', '',
             [pattern('type', r'type\s+Result\s*<\s*T\s*>\s*=', 'Declare the generic type.')]),
        walk('Write `average(laps: number[]): Result<number>` (error `"no laps"` if empty); log both cases', '', '',
             'function average(laps: number[]): Result<number> {\n  if (laps.length === 0) return { ok: false, error: "no laps" };\n  return { ok: true, data: laps.reduce((a, b) => a + b, 0) / laps.length };\n}\nfor (const r of [average([57, 59]), average([])]) {\n  console.log(r.ok ? r.data : `error: ${r.error}`);\n}', '',
             [out('results', '58\nerror: no laps')]),
    ]),
    assignment('Generic box', '''
        Declare `interface Box<T> { label: string; value: T; }`. Create `Box<number>` (label "hp", value 255) and `Box<string>` (label "model", value "RX-7"). Log `` `${b.label}=${b.value}` `` for each.
    ''', ['Shows `hp=255` then `model=RX-7`', 'Declares a generic interface'],
        'interface Box<T> {\n  label: string;\n  value: T;\n}\nconst a: Box<number> = { label: "hp", value: 255 };\nconst b: Box<string> = { label: "model", value: "RX-7" };\nconsole.log(`${a.label}=${a.value}`);\nconsole.log(`${b.label}=${b.value}`);',
        ['ts.generic-type', 'ts.interface'], [out('Shows `hp=255` then `model=RX-7`', 'hp=255\nmodel=RX-7'), pattern('Declares a generic interface', r'interface\s+Box\s*<\s*T\s*>', 'Declare `Box<T>`.')], ['`Box<number>`, `Box<string>`.']),
], [('Name three built-in generic types.', 'Array<T>, Map<K, V>, Promise<T> (also Record, Partial...).')])

# ---------------------------------------------------------------- 3
lesson(3, 'Constraints', 12, ['ts.constraints'], [
    teach('Limiting what T can be', '''
        Sometimes T must have something. `extends` adds a **constraint**:

        ```ts
        function longest<T extends { length: number }>(a: T, b: T): T {
          return a.length >= b.length ? a : b;
        }
        ```

        Strings and arrays both have `length`, so both work; a number would be rejected.
    '''),
    read('Constraint on a property', [
        line('function fastest<T extends { secs: number }>(items: T[]): T {', ''),
        line('  return items.reduce((a, b) => (b.secs < a.secs ? b : a));', ''),
        line('}', ''),
        line('const f = fastest([{ name: "Ava", secs: 58 }, { name: "Sam", secs: 57 }]);', 'f keeps its full type, including name.'),
        line('console.log(f.name);', '', ('What shows?', ['`Sam`', 'A type error'], 0, '')),
    ], output='Sam'),
    teach('Why not just use the interface?', '''
        `fastest(items: { secs: number }[])` would work but return `{ secs: number }`, losing `name`. With `T extends ...`, you require `secs` **and** keep every other property.
    '''),
    read('Strings and arrays', [
        line('const longest = <T extends { length: number }>(a: T, b: T): T => (a.length >= b.length ? a : b);', ''),
        line('console.log(longest("RX-7", "Supra"), longest([1, 2], [3]));', '', ('What shows?', ['`Supra [ 1, 2 ]`', '`RX-7 [ 3 ]`'], 0, '')),
    ], output='Supra [ 1, 2 ]'),
    quiz(
        ('`T extends { id: number }` means...', ['T must have a number id', 'T is a class'], 0, ''),
        ('Advantage over a plain interface parameter?', ['Keeps the caller\'s full type', 'Faster'], 0, ''),
    ),
    typealong('Cheapest item', '''
        ```
        seat 300
        ```
    ''', ['ts.constraints', 'ts.generic-fn'], [
        walk('Write `cheapest<T extends { price: number }>(items: T[]): T` using reduce', '', '',
             'function cheapest<T extends { price: number }>(items: T[]): T {\n  return items.reduce((a, b) => (b.price < a.price ? b : a));\n}', '',
             [pattern('constraint', r'T\s+extends\s*\{\s*price\s*:\s*number\s*\}', 'Constrain T.')]),
        walk('Call it on turbo 900 and seat 300 (each with a `name`); log `name price`', '', '',
             'const c = cheapest([{ name: "turbo", price: 900 }, { name: "seat", price: 300 }]);\nconsole.log(c.name, c.price);', '',
             [out('cheap', 'seat 300')]),
    ]),
    assignment('Newest record', '''
        Write `newest<T extends { year: number }>(items: T[]): T` returning the item with the largest `year`. Call it on `[{ model: "FC", year: 1989 }, { model: "FD", year: 1993 }]` and log `.model`.
    ''', ['Shows `FD`', 'Uses a constraint'],
        'function newest<T extends { year: number }>(items: T[]): T {\n  return items.reduce((a, b) => (b.year > a.year ? b : a));\n}\nconsole.log(newest([{ model: "FC", year: 1989 }, { model: "FD", year: 1993 }]).model);',
        ['ts.constraints', 'ts.generic-fn'], [out('Shows `FD`', 'FD'), pattern('Uses a constraint', r'T\s+extends\s*\{\s*year\s*:\s*number\s*\}', 'Constrain T.')], ['Same shape as cheapest.']),
], [('What does `T extends X` do in a generic?', 'Requires T to have X\'s shape while keeping T\'s full type.')])

# ---------------------------------------------------------------- 4
lesson(4, 'keyof and indexed access', 15, ['ts.keyof'], [
    teach('Types from keys', '''
        `keyof T` is the union of T's property names:

        ```ts
        type Car = { model: string; hp: number };
        type CarKey = keyof Car;     // "model" | "hp"
        type Hp = Car["hp"];         // number (indexed access)
        ```

        Together they let you write a type-safe "get property" function.
    '''),
    read('A safe getter', [
        line('function get<T, K extends keyof T>(obj: T, key: K): T[K] {', '`T[K]` is the type of that property.'),
        line('  return obj[key];', ''),
        line('}', ''),
        line('const car = { model: "RX-7", hp: 255 };', ''),
        line('console.log(get(car, "hp") + 1);', 'Returns number; `get(car, "colour")` would not compile.', ('What shows?', ['`256`', '`2551`'], 0, '')),
    ], output='256'),
    teach('Plucking a column', '''
        ```ts
        function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
          return items.map((i) => i[key]);
        }
        ```

        `pluck(laps, "secs")` is `number[]`; a typo in the key is a compile error.
    '''),
    read('typeof for values', [
        line('const defaults = { laps: 10, tyre: "soft" };', ''),
        line('type Settings = typeof defaults;', '`typeof` in a type position reads a value\'s type.'),
        line('const mine: Settings = { laps: 20, tyre: "hard" };', ''),
        line('console.log(Object.keys(mine).join(","));', '', ('What shows?', ['`laps,tyre`', '`20,hard`'], 0, '')),
    ], output='laps,tyre'),
    quiz(
        ('`keyof { a: 1; b: 2 }` is...', ['`"a" | "b"`', '`1 | 2`'], 0, ''),
        ('`Car["hp"]` is called...', ['an indexed access type', 'a tuple'], 0, ''),
    ),
    typealong('Pluck and sum', '''
        ```
        [ 'Ava', 'Sam' ]
        115
        ```
    ''', ['ts.keyof', 'ts.generic-fn', 'ts.constraints'], [
        walk('Write `pluck<T, K extends keyof T>(items: T[], key: K): T[K][]`', '', '',
             'function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {\n  return items.map((i) => i[key]);\n}', '',
             [pattern('keyof', r'K\s+extends\s+keyof\s+T', 'Constrain K to keyof T.')]),
        walk('Pluck `driver` and `secs` from Ava 58 / Sam 57; log the names and the summed times', '', '',
             'const laps = [{ driver: "Ava", secs: 58 }, { driver: "Sam", secs: 57 }];\nconsole.log(pluck(laps, "driver"));\nconsole.log(pluck(laps, "secs").reduce((a, b) => a + b, 0));', '',
             [out('pluck', "[ 'Ava', 'Sam' ]\n115")]),
    ]),
    assignment('Safe setter', '''
        Write `set<T, K extends keyof T>(obj: T, key: K, value: T[K]): T` returning `{ ...obj, [key]: value }`. Use it to change `{ model: "RX-7", hp: 255 }` to hp 300 and log `.hp`.
    ''', ['Shows `300`', 'Uses keyof'],
        'function set<T, K extends keyof T>(obj: T, key: K, value: T[K]): T {\n  return { ...obj, [key]: value };\n}\nconsole.log(set({ model: "RX-7", hp: 255 }, "hp", 300).hp);',
        ['ts.keyof', 'ts.generic-fn', 'ts.constraints'], [out('Shows `300`', '300'), pattern('Uses keyof', r'K\s+extends\s+keyof\s+T', 'Constrain K.')], ['`value: T[K]`.']),
], [('What does `keyof T` give?', 'A union of T\'s property names.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Generic classes', 12, ['ts.generic-class'], [
    teach('Classes with type parameters', '''
        ```ts
        class Stack<T> {
          private items: T[] = [];
          push(item: T): void { this.items.push(item); }
          pop(): T | undefined { return this.items.pop(); }
        }
        const s = new Stack<number>();
        ```

        `private` (TS) hides a member from outside code at compile time.
    '''),
    read('A typed queue', [
        line('class Queue<T> {', ''),
        line('  private items: T[] = [];', ''),
        line('  add(item: T): void { this.items.push(item); }', ''),
        line('  next(): T | undefined { return this.items.shift(); }', ''),
        line('}', ''),
        line('const q = new Queue<string>();', ''),
        line('q.add("Ava"); q.add("Sam");', ''),
        line('console.log(q.next(), q.next(), q.next());', '', ('What shows?', ['`Ava Sam undefined`', '`Sam Ava undefined`'], 0, '')),
    ], output='Ava Sam undefined'),
    teach('Typed caches', '''
        A generic class wrapping a `Map<K, V>` gives reusable, typed infrastructure: caches, repositories, event buses. You'll build these in later modules.
    '''),
    read('Parameter properties', [
        line('class Pair<A, B> {', ''),
        line('  constructor(public first: A, public second: B) {}', '`public` in the constructor declares and assigns the field.'),
        line('}', ''),
        line('const p = new Pair("Ava", 58);', ''),
        line('console.log(p.first, p.second);', '', ('What shows?', ['`Ava 58`', '`undefined undefined`'], 0, '')),
    ], output='Ava 58'),
    quiz(
        ('What does `private` do in TS?', ['Hides the member from outside code at compile time', 'Encrypts it'], 0, ''),
        ('`new Stack<number>()` creates...', ['a stack of numbers', 'a number'], 0, ''),
    ),
    typealong('Typed stack', '''
        ```
        3
        S13
        RX-7
        ```
    ''', ['ts.generic-class', 'ts.generic-fn'], [
        walk('Write `class Stack<T>` with private `items: T[]`, `push`, `pop` and a `size` getter', '', '',
             'class Stack<T> {\n  private items: T[] = [];\n  push(item: T): void {\n    this.items.push(item);\n  }\n  pop(): T | undefined {\n    return this.items.pop();\n  }\n  get size(): number {\n    return this.items.length;\n  }\n}', '',
             [pattern('class', r'class\s+Stack\s*<\s*T\s*>', 'Declare `Stack<T>`.'), probe('stack', '(() => { const s = new Stack<number>(); s.push(1); return s.size; })()', '1', 'Implement push and size.')]),
        walk('Push RX-7, S13, FD then pop FD; log the size before popping and pop twice more', '', '',
             'const garage = new Stack<string>();\ngarage.push("RX-7");\ngarage.push("S13");\ngarage.push("FD");\nconsole.log(garage.size);\ngarage.pop();\nconsole.log(garage.pop());\nconsole.log(garage.pop());', '',
             [out('stack', '3\nS13\nRX-7')]),
    ]),
    assignment('Typed cache', '''
        Write `class Cache<V>` with a private `Map<string, V>`, `set(key: string, value: V): void`, and `get(key: string): V | undefined`. Store `"hp"` → 255, then log `get("hp")` and `get("torque") ?? "miss"`.
    ''', ['Shows `255` then `miss`', 'Declares a generic class'],
        'class Cache<V> {\n  private data = new Map<string, V>();\n  set(key: string, value: V): void {\n    this.data.set(key, value);\n  }\n  get(key: string): V | undefined {\n    return this.data.get(key);\n  }\n}\nconst c = new Cache<number>();\nc.set("hp", 255);\nconsole.log(c.get("hp"));\nconsole.log(c.get("torque") ?? "miss");',
        ['ts.generic-class'], [out('Shows `255` then `miss`', '255\nmiss'), pattern('Declares a generic class', r'class\s+Cache\s*<\s*V\s*>', 'Declare `Cache<V>`.')], ['Wrap a Map.']),
], [('Example of a generic class?', 'Stack<T>, Queue<T>, Cache<V>.')])
