# TypeScript Module 2: type structures.
MOD[0] = 'ts-m02'

CONCEPTS.update({
    'ts.interface': 'interfaces: object shapes',
    'ts.alias': 'type aliases',
    'ts.optional-prop': 'optional and readonly properties',
    'ts.union': 'union types',
    'ts.intersection': 'intersection types',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Interfaces', 15, ['ts.interface'], [
    teach('Describing object shapes', '''
        An **interface** names the shape of an object:

        ```ts
        interface Car {
          model: string;
          hp: number;
        }
        const mine: Car = { model: "RX-7", hp: 255 };
        ```

        Missing a property, adding an unknown one, or using the wrong type is a compile error.
    '''),
    read('Using an interface', [
        line('interface Lap {', ''),
        line('  driver: string;', ''),
        line('  secs: number;', ''),
        line('}', ''),
        line('const best: Lap = { driver: "Sam", secs: 57 };', ''),
        line('console.log(`${best.driver} ${best.secs}`);', '', ('What shows?', ['`Sam 57`', 'A type error'], 0, '')),
    ], output='Sam 57'),
    teach('Interfaces in functions', '''
        Functions take and return interface types, so every caller knows the contract:

        ```ts
        function label(lap: Lap): string {
          return `${lap.driver}: ${lap.secs}s`;
        }
        ```

        Interfaces can `extend` others: `interface RaceCar extends Car { cage: boolean }`.
    '''),
    read('extends', [
        line('interface Car { model: string; }', ''),
        line('interface RaceCar extends Car { cage: boolean; }', 'Has model AND cage.'),
        line('const gt: RaceCar = { model: "GT3", cage: true };', ''),
        line('console.log(gt.model, gt.cage);', '', ('What shows?', ['`GT3 true`', 'A type error'], 0, '')),
    ], output='GT3 true'),
    quiz(
        ('What does an interface describe?', ['A function body', 'An object\'s shape'], 1, ''),
        ('`interface B extends A` means...', ['B has A\'s properties plus its own', 'B replaces A'], 0, ''),
    ),
    typealong('Typed leaderboard', '''
        ```
        Sam: 57s
        Ava: 58s
        ```
    ''', ['ts.interface', 'ts.fn-types', 'ts.arrays'], [
        walk('Declare `interface Lap { driver: string; secs: number; }` and `laps: Lap[]` with Ava 58 and Sam 57', '', '',
             'interface Lap {\n  driver: string;\n  secs: number;\n}\nconst laps: Lap[] = [\n  { driver: "Ava", secs: 58 },\n  { driver: "Sam", secs: 57 },\n];', '',
             [pattern('interface', r'interface\s+Lap\s*\{[\s\S]*driver\s*:\s*string[\s\S]*secs\s*:\s*number', 'Declare the interface.')]),
        walk('Write `label(lap: Lap): string`; log labels sorted by secs', '', '',
             'function label(lap: Lap): string {\n  return `${lap.driver}: ${lap.secs}s`;\n}\nfor (const lap of [...laps].sort((a, b) => a.secs - b.secs)) console.log(label(lap));', '',
             [out('board', 'Sam: 57s\nAva: 58s')]),
    ]),
    assignment('Typed parts', '''
        Declare `interface Part { name: string; price: number; }` and a `Part[]` with turbo 900 and seat 300. Write `total(parts: Part[]): number` and log it.
    ''', ['Shows `1200`', 'Declares the interface'],
        'interface Part {\n  name: string;\n  price: number;\n}\nconst parts: Part[] = [\n  { name: "turbo", price: 900 },\n  { name: "seat", price: 300 },\n];\nfunction total(parts: Part[]): number {\n  return parts.reduce((sum, p) => sum + p.price, 0);\n}\nconsole.log(total(parts));',
        ['ts.interface', 'ts.fn-types', 'ts.arrays'], [out('Shows `1200`', '1200'), pattern('Declares the interface', r'interface\s+Part\s*\{', 'Declare `interface Part`.')], ['reduce over prices.']),
], [('What is an interface?', 'A named description of an object\'s shape.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Type aliases', 12, ['ts.alias'], [
    teach('Naming any type', '''
        `type` gives a name to **any** type, not just objects:

        ```ts
        type Seconds = number;
        type Point = [number, number];
        type Lap = { driver: string; secs: Seconds };
        ```

        For object shapes, `interface` and `type` are nearly interchangeable. Use `type` for unions, tuples and other combinations.
    '''),
    read('Aliases', [
        line('type Point = [number, number];', ''),
        line('const distance = (a: Point, b: Point): number => Math.hypot(a[0] - b[0], a[1] - b[1]);', '`Math.hypot` is √(x² + y²).'),
        line('console.log(distance([0, 0], [3, 4]));', '', ('What shows?', ['`5`', '`7`'], 0, '')),
    ], output='5'),
    teach('Function types', '''
        Aliases can describe functions:

        ```ts
        type Converter = (value: number) => number;
        const toKm: Converter = (m) => m * 1.6;
        ```

        The parameter `m` is inferred from `Converter`.
    '''),
    read('A function type', [
        line('type Rule = (secs: number) => boolean;', ''),
        line('const fast: Rule = (s) => s < 60;', ''),
        line('console.log([58, 61].filter(fast));', '', ('What shows?', ['`[ 58 ]`', '`[ 58, 61 ]`'], 0, '')),
    ], output='[ 58 ]'),
    quiz(
        ('Can `type` name a tuple?', ['Yes', 'No'], 0, ''),
        ('What does `type F = (n: number) => string` describe?', ['A function type', 'A variable'], 0, ''),
    ),
    typealong('Converters', '''
        ```
        16
        6.3
        ```
    ''', ['ts.alias', 'ts.fn-types'], [
        walk('Declare `type Converter = (value: number) => number;` and two converters `toKm` (×1.6) and `toMiles` (÷1.6, 1 decimal with `Math.round(x * 10) / 10`)', '', '',
             'type Converter = (value: number) => number;\nconst toKm: Converter = (m) => m * 1.6;\nconst toMiles: Converter = (k) => Math.round((k / 1.6) * 10) / 10;', '',
             [pattern('alias', r'type\s+Converter\s*=\s*\(\s*value\s*:\s*number\s*\)\s*=>\s*number', 'Declare the alias.')]),
        walk('Log `toKm(10)` and `toMiles(10)`', '', '', 'console.log(toKm(10));\nconsole.log(toMiles(10));', '', [out('both', '16\n6.3')]),
    ]),
    assignment('Point alias', '''
        Declare `type Point = [number, number];` and `midpoint(a: Point, b: Point): Point`. Log `midpoint([0, 0], [10, 4])`.
    ''', ['Shows `[ 5, 2 ]`'],
        'type Point = [number, number];\nfunction midpoint(a: Point, b: Point): Point {\n  return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];\n}\nconsole.log(midpoint([0, 0], [10, 4]));',
        ['ts.alias', 'ts.fn-types'], [out('Shows `[ 5, 2 ]`', '[ 5, 2 ]')], ['Average each coordinate.']),
], [('interface vs type?', 'Similar for objects; type also names unions, tuples and functions.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Optional and readonly properties', 12, ['ts.optional-prop'], [
    teach('Not every property is always there', '''
        `?` makes a property optional; `readonly` prevents changes after creation:

        ```ts
        interface Car {
          readonly vin: string;
          model: string;
          nickname?: string;
        }
        ```

        Reading an optional property gives `T | undefined`, so handle the missing case.
    '''),
    read('Optional property', [
        line('interface Car { model: string; nickname?: string; }', ''),
        line('const a: Car = { model: "RX-7", nickname: "FC" };', ''),
        line('const b: Car = { model: "S13" };', 'No nickname: fine.'),
        line('console.log(a.nickname ?? a.model, b.nickname ?? b.model);', '', ('What shows?', ['`FC S13`', '`FC undefined`'], 0, '')),
    ], output='FC S13'),
    teach('readonly', '''
        `car.vin = "X"` on a `readonly` property is a compile error. `readonly` arrays: `readonly number[]` (no push/pop).

        Use them for IDs, config and anything that must not change. It's documentation the compiler enforces.
    '''),
    read('Readonly array', [
        line('const LIMITS: readonly number[] = [6000, 7000, 9000];', ''),
        line('console.log(Math.max(...LIMITS));', 'Reading is fine; `LIMITS.push(1)` would not compile.', ('What shows?', ['`9000`', 'An error'], 0, '')),
    ], output='9000'),
    quiz(
        ('Type of an optional `nickname?: string` when read?', ['`string`', '`string | undefined`'], 1, ''),
        ('What does readonly prevent?', ['Reading', 'Reassigning after creation'], 1, ''),
    ),
    typealong('Driver profiles', '''
        ```
        #7 Ava (Rocket)
        #12 Sam
        ```
    ''', ['ts.optional-prop', 'ts.interface', 'ts.fn-types', 'ts.arrays'], [
        walk('Declare `interface Driver { readonly id: number; name: string; nick?: string; }` and two drivers', '', '',
             'interface Driver {\n  readonly id: number;\n  name: string;\n  nick?: string;\n}\nconst drivers: Driver[] = [\n  { id: 7, name: "Ava", nick: "Rocket" },\n  { id: 12, name: "Sam" },\n];', '',
             [pattern('interface', r'readonly\s+id\s*:\s*number[\s\S]*nick\?\s*:\s*string', 'Use readonly and ?.')]),
        walk('Write `card(d: Driver): string` adding `` ` (${d.nick})` `` only when nick exists; log both', '', '',
             'function card(d: Driver): string {\n  return `#${d.id} ${d.name}${d.nick ? ` (${d.nick})` : ""}`;\n}\nfor (const d of drivers) console.log(card(d));', '',
             [out('cards', '#7 Ava (Rocket)\n#12 Sam')]),
    ]),
    assignment('Optional unit', '''
        Declare `interface Reading { readonly sensor: string; value: number; unit?: string; }`. Write `show(r: Reading): string` returning `` `${r.sensor}: ${r.value}${r.unit ?? ""}` ``. Log it for coolant 90 °C (unit `"°C"`) and boost 1.2 (no unit).
    ''', ['Shows `coolant: 90°C` then `boost: 1.2`'],
        'interface Reading {\n  readonly sensor: string;\n  value: number;\n  unit?: string;\n}\nfunction show(r: Reading): string {\n  return `${r.sensor}: ${r.value}${r.unit ?? ""}`;\n}\nconsole.log(show({ sensor: "coolant", value: 90, unit: "°C" }));\nconsole.log(show({ sensor: "boost", value: 1.2 }));',
        ['ts.optional-prop', 'ts.interface', 'ts.fn-types'], [out('Shows `coolant: 90°C` then `boost: 1.2`', 'coolant: 90°C\nboost: 1.2')], ['`?? ""` for a missing unit.']),
], [('What does `?` on a property mean?', 'It may be missing (undefined).')])

# ---------------------------------------------------------------- 4
lesson(4, 'Union types', 15, ['ts.union'], [
    teach('One of several types', '''
        A **union** `A | B` means "an A or a B":

        ```ts
        type Id = number | string;
        type Weather = "dry" | "wet" | "snow";
        ```

        Unions of **literal** types are perfect for fixed options: the compiler rejects `"sunny"` because it isn't in the list.
    '''),
    read('Literal unions', [
        line('type Tyre = "soft" | "medium" | "hard";', ''),
        line('const grip = (t: Tyre): number => (t === "soft" ? 3 : t === "medium" ? 2 : 1);', ''),
        line('console.log(grip("soft"), grip("hard"));', '', ('What shows?', ['`3 1`', '`1 3`'], 0, '')),
    ], output='3 1'),
    teach('Checking which one you have', '''
        With `number | string`, you can only use what **both** support until you check:

        ```ts
        function show(id: number | string) {
          if (typeof id === "number") return `#${id.toFixed(0)}`;
          return id.toUpperCase();
        }
        ```

        Inside each branch TypeScript knows the exact type. That's **narrowing** (next module goes deeper).
    '''),
    read('Narrowing with typeof', [
        line('function show(id: number | string): string {', ''),
        line('  return typeof id === "number" ? `#${id}` : id.toUpperCase();', ''),
        line('}', ''),
        line('console.log(show(7), show("rx"));', '', ('What shows?', ['`#7 RX`', '`7 rx`'], 0, '')),
    ], output='#7 RX'),
    quiz(
        ('`"dry" | "wet"` accepts...', ['any string', 'only "dry" or "wet"'], 1, ''),
        ('How do you use a `number | string` safely?', ['Check with typeof first', 'Cast it'], 0, ''),
    ),
    typealong('Tyre strategy', '''
        ```
        soft: 15 laps
        hard: 40 laps
        ```
    ''', ['ts.union', 'ts.alias', 'ts.fn-types'], [
        walk('Declare `type Tyre = "soft" | "medium" | "hard";` and `life(t: Tyre): number` returning 15, 25 or 40', '', '',
             'type Tyre = "soft" | "medium" | "hard";\nfunction life(t: Tyre): number {\n  if (t === "soft") return 15;\n  if (t === "medium") return 25;\n  return 40;\n}', '',
             [pattern('union', r'type\s+Tyre\s*=\s*"soft"\s*\|\s*"medium"\s*\|\s*"hard"', 'Declare the union.')]),
        walk('Log `` `${t}: ${life(t)} laps` `` for `"soft"` and `"hard"`', '', '', 'const choices: Tyre[] = ["soft", "hard"];\nfor (const t of choices) console.log(`${t}: ${life(t)} laps`);', '',
             [out('strategy', 'soft: 15 laps\nhard: 40 laps')]),
    ]),
    assignment('Flexible ids', '''
        Write `label(id: number | string): string` returning `` `#${id}` `` for numbers and `id.toUpperCase()` for strings. Log `label(12)` and `label("mms")`.
    ''', ['Shows `#12` then `MMS`', 'Uses a union parameter'],
        'function label(id: number | string): string {\n  if (typeof id === "number") return `#${id}`;\n  return id.toUpperCase();\n}\nconsole.log(label(12));\nconsole.log(label("mms"));',
        ['ts.union', 'ts.fn-types'], [out('Shows `#12` then `MMS`', '#12\nMMS'), pattern('Uses a union parameter', r'id\s*:\s*number\s*\|\s*string', 'Type `id` as `number | string`.')], ['Check with typeof.']),
], [('What is a union type?', 'A value that may be one of several types.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Intersection types', 12, ['ts.intersection'], [
    teach('All of several types', '''
        An **intersection** `A & B` has **every** property of A **and** B:

        ```ts
        type Named = { name: string };
        type Timed = { secs: number };
        type Lap = Named & Timed;   // { name; secs }
        ```

        Useful for composing small reusable pieces.
    '''),
    read('Combining', [
        line('type Named = { name: string };', ''),
        line('type WithId = { id: number };', ''),
        line('const driver: Named & WithId = { name: "Ava", id: 7 };', 'Must have both.'),
        line('console.log(driver.name, driver.id);', '', ('What shows?', ['`Ava 7`', 'A type error'], 0, '')),
    ], output='Ava 7'),
    teach('Union vs intersection', '''
        - `A | B`: **either** shape (fewer guarantees).
        - `A & B`: **both** shapes at once (more guarantees).

        A common pattern: `type Saved<T> = T & { id: number; createdAt: string }` adds database fields to any shape (generics come in Module 4).
    '''),
    read('Adding fields', [
        line('type Part = { name: string; price: number };', ''),
        line('type SavedPart = Part & { id: number };', ''),
        line('const p: SavedPart = { id: 1, name: "turbo", price: 900 };', ''),
        line('console.log(Object.keys(p).length);', '', ('What shows?', ['`3`', '`2`'], 0, '')),
    ], output='3'),
    quiz(
        ('`A & B` has...', ['A\'s or B\'s properties', 'A\'s and B\'s properties'], 1, ''),
        ('Which gives more guarantees?', ['Union', 'Intersection'], 1, ''),
    ),
    typealong('Saved records', '''
        ```
        #1 Ava 58 (2026-12-12)
        ```
    ''', ['ts.intersection', 'ts.alias', 'ts.fn-types'], [
        walk('Declare `type Lap = { driver: string; secs: number };` and `type Saved = { id: number; createdAt: string };`; then `type SavedLap = Lap & Saved;`', '', '',
             'type Lap = { driver: string; secs: number };\ntype Saved = { id: number; createdAt: string };\ntype SavedLap = Lap & Saved;', '',
             [pattern('intersection', r'type\s+SavedLap\s*=\s*Lap\s*&\s*Saved', 'Combine with &.')]),
        walk('Write `save(lap: Lap, id: number): SavedLap` adding `createdAt: "2026-12-12"`; log a formatted saved lap', '', '',
             'function save(lap: Lap, id: number): SavedLap {\n  return { ...lap, id, createdAt: "2026-12-12" };\n}\nconst s = save({ driver: "Ava", secs: 58 }, 1);\nconsole.log(`#${s.id} ${s.driver} ${s.secs} (${s.createdAt})`);', '',
             [out('saved', '#1 Ava 58 (2026-12-12)')]),
    ]),
    assignment('Timestamped note', '''
        Declare `type Note = { text: string };`, `type Stamp = { at: string };`, and `type StampedNote = Note & Stamp;`. Create one with text `"oil change"` and at `"09:00"` and log `` `${n.at} ${n.text}` ``.
    ''', ['Shows `09:00 oil change`', 'Uses an intersection'],
        'type Note = { text: string };\ntype Stamp = { at: string };\ntype StampedNote = Note & Stamp;\nconst n: StampedNote = { text: "oil change", at: "09:00" };\nconsole.log(`${n.at} ${n.text}`);',
        ['ts.intersection', 'ts.alias'], [out('Shows `09:00 oil change`', '09:00 oil change'), pattern('Uses an intersection', r'Note\s*&\s*Stamp', 'Combine with &.')], ['Same idea as SavedLap.']),
], [('What is an intersection type?', 'A type with all properties of several types.')])
