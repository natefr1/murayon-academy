# TypeScript Module 1: static typing.
MOD[0] = 'ts-m01'

CONCEPTS.update({
    'ts.annotation': 'type annotations: let x: number',
    'ts.inference': 'type inference',
    'ts.fn-types': 'typing function parameters and returns',
    'ts.arrays': 'array and tuple types',
    'ts.compiler': 'the compiler and strict mode',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Type annotations', 15, ['ts.annotation'], [
    teach('JavaScript with types', '''
        TypeScript is JavaScript plus **types**. You say what kind of value a variable holds:

        ```ts
        let laps: number = 12;
        const driver: string = "Ava";
        let racing: boolean = true;
        ```

        The **compiler** checks your code before it runs. Put a string into `laps` and it refuses to build. Types are erased afterwards; the output is plain JavaScript.
    '''),
    read('Annotated variables', [
        line('let laps: number = 12;', '`: number` is the annotation.'),
        line('const driver: string = "Ava";', ''),
        line('console.log(`${driver}: ${laps * 2}`);', '', ('What shows?', ['`Ava: 24`', 'A type error'], 0, '')),
    ], output='Ava: 24'),
    teach('Errors before running', '''
        ```ts
        let laps: number = 12;
        laps = "twelve";   // Type 'string' is not assignable to type 'number'.
        ```

        In plain JavaScript that bug would only show up when something broke at run time. TypeScript catches it while you type. In this Academy, a type error stops the program and shows the compiler's message.
    '''),
    read('Types are erased', [
        line('const speed: number = 88;', ''),
        line('console.log(typeof speed);', 'At run time it is just JavaScript.', ('What shows?', ['`number`', '`: number`'], 0, '')),
    ], output='number'),
    quiz(
        ('What does `let x: string = "a";` declare?', ['A variable that must hold a string', 'A comment'], 0, ''),
        ('When does TypeScript catch type errors?', ['At run time', 'Before running, when compiling'], 1, ''),
    ),
    typealong('Typed car', '''
        ```
        RX-7 255 true
        ```
    ''', ['ts.annotation'], [
        walk('Declare `model: string` = `"RX-7"`, `hp: number` = `255`, `rotary: boolean` = `true` with `const`', '', '', 'const model: string = "RX-7";\nconst hp: number = 255;\nconst rotary: boolean = true;', '',
             [probe('typed', '[model, hp, rotary]', '["RX-7",255,true]', 'Declare all three with annotations.'),
              pattern('annotated', r'model\s*:\s*string[\s\S]*hp\s*:\s*number[\s\S]*rotary\s*:\s*boolean', 'Annotate each with its type.')]),
        walk('Log them separated by spaces', '', '', 'console.log(model, hp, rotary);', '', [out('logged', 'RX-7 255 true')]),
    ]),
    assignment('Typed driver', '''
        Declare `name: string` = `"Nathan"`, `number: number` = `7`, `pro: boolean` = `false`, then log them separated by spaces.
    ''', ['Shows `Nathan 7 false`', 'Each variable is annotated'],
        'const name: string = "Nathan";\nconst number: number = 7;\nconst pro: boolean = false;\nconsole.log(name, number, pro);', ['ts.annotation'],
        [out('Shows `Nathan 7 false`', 'Nathan 7 false'), pattern('Each variable is annotated', r'name\s*:\s*string[\s\S]*number\s*:\s*number[\s\S]*pro\s*:\s*boolean', 'Annotate all three.')],
        ['`name: type = value`.']),
], [('What does TypeScript add to JavaScript?', 'Static types checked before running.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Inference', 12, ['ts.inference'], [
    teach('You don\'t have to write every type', '''
        TypeScript **infers** types from values:

        ```ts
        let laps = 12;          // inferred: number
        const driver = "Ava";   // inferred: "Ava" (a literal type)
        ```

        Hover a variable in the editor to see its inferred type. Annotate when inference can't know (empty arrays, function parameters) or to document intent.
    '''),
    read('Inferred types still protect you', [
        line('let total = 0;', 'Inferred as number.'),
        line('total += 58;', ''),
        line('console.log(total);', 'Assigning a string later would be a compile error.', ('What shows?', ['`58`', '`"058"`'], 0, '')),
    ], output='58'),
    teach('const vs let', '''
        `const x = "RX-7"` gets the **literal type** `"RX-7"` (it can never change). `let x = "RX-7"` gets `string`.

        Literal types become powerful later (unions like `"rain" | "dry"`).
    '''),
    read('Inference from expressions', [
        line('const laps = [58, 61, 57];', 'Inferred: number[]'),
        line('const best = Math.min(...laps);', 'Inferred: number'),
        line('console.log(best + 1);', '', ('What shows?', ['`58`', '`57`'], 0, '')),
    ], output='58'),
    quiz(
        ('What type does `let n = 5` get?', ['`any`', '`number`'], 1, ''),
        ('When should you annotate?', ['Always', 'When inference cannot know, or to document intent'], 1, ''),
    ),
    typealong('Lap stats with inference', '''
        ```
        3 laps, total 176
        ```
    ''', ['ts.inference', 'ts.annotation'], [
        walk('Store `[58, 61, 57]` in `laps` (no annotation) and `let total = 0`', '', '', 'const laps = [58, 61, 57];\nlet total = 0;', '', [probe('setup', '[laps.length, total]', '[3,0]', 'Create both.')]),
        walk('Add each lap to `total` with `for...of`; log the count and total', '', '', 'for (const t of laps) total += t;\nconsole.log(`${laps.length} laps, total ${total}`);', '',
             [out('stats', '3 laps, total 176')]),
    ]),
    assignment('Inferred prices', '''
        Store `[24, 9, 30]` in `prices` (no annotation), sum them into `let sum = 0` with a loop, and log `` `sum ${sum}` ``.
    ''', ['Shows `sum 63`'],
        'const prices = [24, 9, 30];\nlet sum = 0;\nfor (const p of prices) sum += p;\nconsole.log(`sum ${sum}`);', ['ts.inference'],
        [out('Shows `sum 63`', 'sum 63')], ['No annotations needed here.']),
], [('What is type inference?', 'TypeScript working out a type from the value.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Typing functions', 15, ['ts.fn-types'], [
    teach('Parameters must be typed', '''
        Function parameters can't be inferred from nothing, so annotate them. The return type usually infers, but writing it documents the contract:

        ```ts
        function fuelFor(laps: number, perLap: number = 3): number {
          return laps * perLap;
        }
        ```

        Calling `fuelFor("ten")` is now a compile error.
    '''),
    read('A typed function', [
        line('function lapLabel(n: number, secs: number): string {', ''),
        line('  return `Lap ${n}: ${secs}s`;', ''),
        line('}', ''),
        line('console.log(lapLabel(3, 58));', '', ('What shows?', ['`Lap 3: 58s`', 'A type error'], 0, '')),
    ], output='Lap 3: 58s'),
    teach('Optional parameters and void', '''
        `name?: string` marks a parameter optional (it may be `undefined`). A function that returns nothing has return type `void`.

        ```ts
        function greet(name?: string): void {
          console.log(`Hello, ${name ?? "driver"}`);
        }
        ```

        Arrow functions: `const double = (n: number): number => n * 2;`
    '''),
    read('Optional and void', [
        line('function greet(name?: string): void {', ''),
        line('  console.log(`Hello, ${name ?? "driver"}`);', ''),
        line('}', ''),
        line('greet();', ''),
        line('greet("Ava");', '', ('First line shown?', ['`Hello, driver`', '`Hello, undefined`'], 0, '')),
    ], output='Hello, driver\nHello, Ava'),
    quiz(
        ('What does `?` after a parameter name mean?', ['It is optional', 'It is a boolean'], 0, ''),
        ('Return type of a function that returns nothing?', ['`null`', '`void`'], 1, ''),
    ),
    typealong('Typed helpers', '''
        ```
        30
        45
        Shift!
        ```
    ''', ['ts.fn-types', 'ts.annotation'], [
        walk('Write `fuelFor(laps: number, perLap: number = 3): number`', '', '', 'function fuelFor(laps: number, perLap: number = 3): number {\n  return laps * perLap;\n}', '',
             [pattern('typed', r'function\s+fuelFor\s*\(\s*laps\s*:\s*number\s*,\s*perLap\s*:\s*number\s*=\s*3\s*\)\s*:\s*number', 'Type the parameters and return.'),
              probe('fuelFor', 'fuelFor(10)', '30', 'Return laps * perLap.')]),
        walk('Write arrow `shift = (rpm: number, redline = 7000): string => ...` returning `"Shift!"` or `"Hold"`', '', '', 'const shift = (rpm: number, redline = 7000): string => (rpm >= redline ? "Shift!" : "Hold");', '',
             [probe('shift', 'shift(7200)', '"Shift!"', 'Write the arrow function.')]),
        walk('Log `fuelFor(10)`, `fuelFor(15)`, `shift(7200)`', '', '', 'console.log(fuelFor(10));\nconsole.log(fuelFor(15));\nconsole.log(shift(7200));', '',
             [out('all', '30\n45\nShift!')]),
    ]),
    assignment('Typed area', '''
        Write `area(w: number, h: number): number` returning `w * h`, and `describe(w: number, h: number, unit?: string): string` returning `` `${area(w, h)} ${unit ?? "m²"}` ``. Log `describe(3, 4)` and `describe(3, 4, "ft²")`.
    ''', ['Shows `12 m²` then `12 ft²`', 'Parameters are typed'],
        'function area(w: number, h: number): number {\n  return w * h;\n}\nfunction describe(w: number, h: number, unit?: string): string {\n  return `${area(w, h)} ${unit ?? "m²"}`;\n}\nconsole.log(describe(3, 4));\nconsole.log(describe(3, 4, "ft²"));',
        ['ts.fn-types', 'ts.annotation'], [out('Shows `12 m²` then `12 ft²`', '12 m²\n12 ft²'), pattern('Parameters are typed', r'unit\?\s*:\s*string', 'Make `unit` optional with `?`.')],
        ['`unit?: string` and `??` for the default.']),
], [('Which part of a function always needs annotations?', 'The parameters.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Arrays and tuples', 12, ['ts.arrays'], [
    teach('Array types', '''
        `number[]` is an array of numbers; `string[]` of strings. An empty array needs an annotation, or TypeScript can't know what goes in:

        ```ts
        const laps: number[] = [];
        laps.push(58);
        laps.push("fast");   // error
        ```

        `Array<number>` means the same as `number[]`.
    '''),
    read('Typed arrays', [
        line('const garage: string[] = [];', ''),
        line('garage.push("RX-7");', ''),
        line('garage.push("S13");', ''),
        line('console.log(garage.length, garage.join(", "));', '', ('What shows?', ['`2 RX-7, S13`', 'A type error'], 0, '')),
    ], output='2 RX-7, S13'),
    teach('Tuples: fixed positions', '''
        A **tuple** has a fixed length and a type per position:

        ```ts
        const lap: [string, number] = ["Ava", 58];
        const [driver, secs] = lap;
        ```

        Great for pairs like coordinates `[number, number]` or `[key, value]`. `readonly number[]` stops changes.
    '''),
    read('Tuple destructuring', [
        line('const point: [number, number] = [29.76, -95.37];', ''),
        line('const [lat, lon] = point;', ''),
        line('console.log(lat > 0, lon < 0);', '', ('What shows?', ['`true true`', '`false false`'], 0, '')),
    ], output='true true'),
    quiz(
        ('Type of `["a", "b"]`?', ['`string[]`', '`[string]`'], 0, ''),
        ('`[string, number]` is...', ['an array of either', 'a tuple: string then number'], 1, ''),
    ),
    typealong('Results table', '''
        ```
        Sam 57
        Ava 58
        ```
    ''', ['ts.arrays', 'ts.annotation', 'ts.fn-types'], [
        walk('Declare `results: [string, number][]` = `[["Ava", 58], ["Sam", 57]]`', 'An array of tuples.', '', 'const results: [string, number][] = [["Ava", 58], ["Sam", 57]];', '',
             [pattern('typed', r'results\s*:\s*\[\s*string\s*,\s*number\s*\]\s*\[\s*\]', 'Annotate as `[string, number][]`.')]),
        walk('Sort a copy by time and log each `name secs`', '', '', 'const sorted = [...results].sort((a, b) => a[1] - b[1]);\nfor (const [name, secs] of sorted) console.log(name, secs);', '',
             [out('sorted', 'Sam 57\nAva 58')]),
    ]),
    assignment('Parts tuples', '''
        Declare `parts: [string, number][]` = `[["turbo", 900], ["seat", 300]]`. Log the total price with `reduce`.
    ''', ['Shows `1200`', 'Uses the tuple array type'],
        'const parts: [string, number][] = [["turbo", 900], ["seat", 300]];\nconsole.log(parts.reduce((sum, [, price]) => sum + price, 0));', ['ts.arrays', 'ts.annotation'],
        [out('Shows `1200`', '1200'), pattern('Uses the tuple array type', r'parts\s*:\s*\[\s*string\s*,\s*number\s*\]\s*\[\s*\]', 'Annotate as `[string, number][]`.')],
        ['`[, price]` skips the first item.']),
], [('Array vs tuple type?', '`number[]`: any length. `[string, number]`: fixed positions.')])

# ---------------------------------------------------------------- 5
lesson(5, 'The compiler and strict mode', 12, ['ts.compiler'], [
    teach('tsc and tsconfig.json', '''
        `tsc` compiles `.ts` to `.js`. A project's settings live in **tsconfig.json**:

        ```json
        {
          "compilerOptions": {
            "strict": true,
            "target": "es2022",
            "module": "nodenext",
            "outDir": "dist"
          }
        }
        ```

        Always use `"strict": true`. It turns on the checks that catch real bugs (like possibly-undefined values).
    '''),
    read('Commands', [
        line('npx tsc --init', 'Creates a tsconfig.json.'),
        line('npx tsc', 'Type-checks and compiles the project.'),
        line('npx tsc --noEmit', 'Type-check only (common in CI).'),
    ], intro='Terminal commands: read along.'),
    teach('What strict catches', '''
        With `strict`, TypeScript forces you to handle `undefined`:

        ```ts
        const cars = ["RX-7"];
        const found = cars.find((c) => c === "S13");   // string | undefined
        found.length;   // error: 'found' is possibly 'undefined'
        ```

        Fix with a check: `if (found) { ... }` or `found?.length`.
    '''),
    read('Handling possibly-undefined', [
        line('const cars: string[] = ["RX-7"];', ''),
        line('const found = cars.find((c) => c === "S13");', 'Type: string | undefined.'),
        line('console.log(found?.length ?? "not found");', '`?.` stops at undefined; `??` gives a fallback.', ('What shows?', ['`not found`', 'A crash'], 0, '')),
    ], output='not found'),
    quiz(
        ('What does `--noEmit` do?', ['Deletes files', 'Type-checks without writing JS'], 1, ''),
        ('Should strict be on?', ['Yes', 'Only for big projects'], 0, ''),
    ),
    typealong('Safe lookup', '''
        ```
        255
        unknown car
        ```
    ''', ['ts.compiler', 'ts.fn-types', 'ts.arrays', 'ts.annotation'], [
        walk('Declare `cars: [string, number][]` with RX-7 255 and S13 205; write `hpOf(model: string): number | undefined` using `find`', '`number | undefined` says it may be missing.', '',
             'const cars: [string, number][] = [["RX-7", 255], ["S13", 205]];\nfunction hpOf(model: string): number | undefined {\n  return cars.find(([m]) => m === model)?.[1];\n}', '`?.[1]` reads index 1 only if find returned something.',
             [probe('hpOf', '[hpOf("S13"), hpOf("x") ?? null]', '[205,null]', 'Write hpOf.')]),
        walk('Log `hpOf("RX-7")` and `hpOf("Civic") ?? "unknown car"`', '', '', 'console.log(hpOf("RX-7"));\nconsole.log(hpOf("Civic") ?? "unknown car");', '',
             [out('both', '255\nunknown car')]),
    ]),
    assignment('Safe first lap', '''
        Write `firstLap(laps: number[]): number | undefined` returning `laps[0]`. Log `firstLap([58, 61])` and `firstLap([]) ?? "no laps"`.
    ''', ['Shows `58` then `no laps`'],
        'function firstLap(laps: number[]): number | undefined {\n  return laps[0];\n}\nconsole.log(firstLap([58, 61]));\nconsole.log(firstLap([]) ?? "no laps");',
        ['ts.compiler', 'ts.fn-types', 'ts.arrays'], [out('Shows `58` then `no laps`', '58\nno laps')], ['Return type includes `undefined`.']),
], [('What does strict mode force you to handle?', 'Values that may be undefined or null.')])
