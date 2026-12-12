# TypeScript Module 11: package architecture.
MOD[0] = 'ts-m11'

CONCEPTS.update({
    'ts.modules': 'ES modules, exports and public APIs',
    'ts.declarations': 'declaration files (.d.ts)',
    'ts.package-json': 'package.json exports and publishing',
    'ts.semver': 'semantic versioning',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Modules and public APIs', 12, ['ts.modules'], [
    teach('Export only what you promise', '''
        Each file is a module. `export` makes a name public; everything else is private:

        ```ts
        // laps.ts
        export interface Lap { driver: string; secs: number }
        export function best(laps: Lap[]): Lap | undefined { ... }
        function helper() { ... }   // private
        ```

        ```ts
        // main.ts
        import { best, type Lap } from "./laps.js";
        ```

        With `nodenext`, relative imports need the `.js` extension (it's the compiled file's name). `import type` imports only a type (erased at build).
    '''),
    read('An index file (reference)', [
        line('// src/index.ts: the package\'s public surface', ''),
        line('export { best, average } from "./laps.js";', ''),
        line('export type { Lap, Driver } from "./types.js";', ''),
        line('// anything not re-exported here is internal', ''),
    ], intro='Read along.'),
    teach('Small surfaces', '''
        Every export is a promise you must keep across versions. Export the minimum; keep helpers private so you can change them freely.
    '''),
    read('A module-like object', [
        line('const laps = (() => {', 'An IIFE hides helpers the way a module does.'),
        line('  const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0);', 'Private.'),
        line('  return { average: (xs: number[]) => sum(xs) / xs.length };', 'Public.'),
        line('})();', ''),
        line('console.log(laps.average([57, 59]), "sum" in laps);', '', ('What shows?', ['`58 false`', '`58 true`'], 0, '')),
    ], output='58 false'),
    quiz(
        ('What does `import type` do?', ['Imports only a type, erased at build', 'Imports at run time'], 0, ''),
        ('Why keep the public API small?', ['Every export is a promise to keep', 'Faster builds'], 0, ''),
    ),
    typealong('A sealed API', '''
        ```
        [ 'average', 'best' ]
        57 58
        ```
    ''', ['ts.modules', 'ts.fn-types', 'ts.arrays'], [
        walk('Create `const lapKit` with an IIFE: private `sum`, public `average(xs: number[]): number` and `best(xs: number[]): number`', '', '',
             'const lapKit = (() => {\n  const sum = (xs: number[]): number => xs.reduce((a, b) => a + b, 0);\n  return {\n    average: (xs: number[]): number => sum(xs) / xs.length,\n    best: (xs: number[]): number => Math.min(...xs),\n  } as const;\n})();', '',
             [pattern('iife', r'const\s+lapKit\s*=\s*\(\s*\(\s*\)\s*=>', 'Use an IIFE.')]),
        walk('Log the public keys and `best`/`average` of `[57, 59]`', '', '',
             'console.log(Object.keys(lapKit).sort());\nconsole.log(lapKit.best([57, 59]), lapKit.average([57, 59]));', '',
             [out('api', "[ 'average', 'best' ]\n57 58")]),
    ]),
    assignment('Price kit', '''
        Create `priceKit` with an IIFE: private `tax = 0.0825`, public `withTax(p: number): number` returning `Math.round(p * (1 + tax))`. Log `priceKit.withTax(100)` and `"tax" in priceKit`.
    ''', ['Shows `108` then `false`'],
        'const priceKit = (() => {\n  const tax = 0.0825;\n  return { withTax: (p: number): number => Math.round(p * (1 + tax)) };\n})();\nconsole.log(priceKit.withTax(100));\nconsole.log("tax" in priceKit);',
        ['ts.modules', 'ts.fn-types'], [out('Shows `108` then `false`', '108\nfalse')], ['Same shape as lapKit.']),
], [('What is a package\'s public API?', 'Exactly what its entry file exports.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Declaration files', 12, ['ts.declarations'], [
    teach('.d.ts: types without code', '''
        When you publish, `tsc --declaration` writes `.d.ts` files: types only, no bodies. Users get full types while running your compiled `.js`.

        ```ts
        // laps.d.ts
        export interface Lap { driver: string; secs: number }
        export declare function best(laps: Lap[]): Lap | undefined;
        ```

        For untyped JS libraries, write a `.d.ts` yourself or install `@types/<name>`.
    '''),
    read('declare', [
        line('declare const BUILD_ID: string;', 'Says "this exists at run time; trust me". No value is created.'),
        line('const id: string = typeof BUILD_ID === "undefined" ? "dev" : BUILD_ID;', 'Guard, since nothing defines it here.'),
        line('console.log(id);', '', ('What shows?', ['`dev`', 'A crash'], 0, '')),
    ], output='dev'),
    teach('Ambient globals', '''
        `declare global { interface Window { app: App } }` adds to existing global types. Use it for things injected by a bundler or a script tag. Keep it rare: globals hide dependencies.
    '''),
    read('A declared function', [
        line('declare function legacyFormat(n: number): string;', 'Typed, but no implementation here.'),
        line('const fmt = typeof legacyFormat === "function" ? legacyFormat : (n: number) => `${n}s`;', ''),
        line('console.log(fmt(58));', '', ('What shows?', ['`58s`', 'A crash'], 0, '')),
    ], output='58s'),
    quiz(
        ('What is in a .d.ts file?', ['Types only', 'Compiled JS'], 0, ''),
        ('Where do types for untyped npm libraries come from?', ['`@types/<name>` or your own .d.ts', 'Nowhere'], 0, ''),
    ),
    typealong('Feature flags global', '''
        ```
        dark mode: off
        beta: on
        ```
    ''', ['ts.declarations', 'ts.null'], [
        walk('Declare `declare const FLAGS: Record<string, boolean> | undefined;` and a safe `flags` fallback `{ beta: true }`', '', '',
             'declare const FLAGS: Record<string, boolean> | undefined;\nconst flags: Record<string, boolean> = typeof FLAGS === "undefined" ? { beta: true } : FLAGS;', '',
             [pattern('declare', r'declare\s+const\s+FLAGS', 'Use `declare const`.')]),
        walk('Write `isOn(name: string): boolean` and log `dark` and `beta`', '', '',
             'const isOn = (name: string): boolean => flags[name] ?? false;\nconsole.log(`dark mode: ${isOn("dark") ? "on" : "off"}`);\nconsole.log(`beta: ${isOn("beta") ? "on" : "off"}`);', '',
             [out('flags', 'dark mode: off\nbeta: on')]),
    ]),
    assignment('Declared version', '''
        Write `declare const APP_VERSION: string | undefined;` and log `` `v${typeof APP_VERSION === "undefined" ? "0.0.0" : APP_VERSION}` ``.
    ''', ['Shows `v0.0.0`', 'Uses declare'],
        'declare const APP_VERSION: string | undefined;\nconsole.log(`v${typeof APP_VERSION === "undefined" ? "0.0.0" : APP_VERSION}`);',
        ['ts.declarations'], [out('Shows `v0.0.0`', 'v0.0.0'), pattern('Uses declare', r'declare\s+const\s+APP_VERSION', 'Declare it.')], ['typeof guard.']),
], [('What does `declare` do?', 'Describes something that exists at run time without creating it.')])

# ---------------------------------------------------------------- 3
lesson(3, 'package.json and publishing', 12, ['ts.package-json'], [
    teach('The exports map', '''
        Modern packages describe their entry points with `exports`:

        ```json
        {
          "name": "@murayon/laps",
          "version": "1.2.0",
          "type": "module",
          "exports": {
            ".": { "types": "./dist/index.d.ts", "import": "./dist/index.js" }
          },
          "files": ["dist"]
        }
        ```

        Only paths listed in `exports` can be imported. `files` controls what's uploaded.
    '''),
    read('Build and publish', [
        line('npx tsc -p tsconfig.build.json', 'Emits dist/*.js and dist/*.d.ts.'),
        line('npm pack --dry-run', 'Shows exactly which files would ship.'),
        line('npm publish --access public', ''),
    ], intro='Terminal commands: read along.'),
    teach('Check before shipping', '''
        A small script can validate the manifest: name, semver version, `types` present, `files` set. Catching mistakes in CI beats a broken release.
    '''),
    read('Typing the manifest', [
        line('interface Manifest { name: string; version: string; exports?: Record<string, { types?: string; import?: string }> }', ''),
        line('const m: Manifest = { name: "@murayon/laps", version: "1.2.0", exports: { ".": { types: "./dist/index.d.ts" } } };', ''),
        line('console.log(m.exports?.["."]?.types ?? "missing types");', '', ('What shows?', ['`./dist/index.d.ts`', '`missing types`'], 0, '')),
    ], output='./dist/index.d.ts'),
    quiz(
        ('What does `exports` control?', ['Which paths users can import', 'npm login'], 0, ''),
        ('How do you preview the shipped files?', ['`npm pack --dry-run`', '`npm ls`'], 0, ''),
    ),
    typealong('Manifest checker', '''
        ```
        @murayon/laps: ok
        broken: missing types, missing files
        ```
    ''', ['ts.package-json', 'ts.interface', 'ts.optional-prop'], [
        walk('Declare `interface Manifest { name: string; version: string; files?: string[]; exports?: Record<string, { types?: string; import?: string }>; }`', '', '',
             'interface Manifest {\n  name: string;\n  version: string;\n  files?: string[];\n  exports?: Record<string, { types?: string; import?: string }>;\n}', '',
             [pattern('manifest', r'interface\s+Manifest', 'Declare the interface.')]),
        walk('Write `check(m: Manifest): string[]` returning problems; log `name: ok` or the problems for two manifests', '', '',
             'function check(m: Manifest): string[] {\n  const problems: string[] = [];\n  if (!m.exports?.["."]?.types) problems.push("missing types");\n  if (!m.files?.length) problems.push("missing files");\n  return problems;\n}\nconst manifests: Manifest[] = [\n  { name: "@murayon/laps", version: "1.2.0", files: ["dist"], exports: { ".": { types: "./dist/index.d.ts", import: "./dist/index.js" } } },\n  { name: "broken", version: "0.1.0" },\n];\nfor (const m of manifests) {\n  const p = check(m);\n  console.log(`${m.name}: ${p.length ? p.join(", ") : "ok"}`);\n}', '',
             [out('check', '@murayon/laps: ok\nbroken: missing types, missing files')]),
    ]),
    assignment('Scoped name check', '''
        Using a `Manifest` with just `{ name: string; version: string }`, write `scoped(m): boolean` returning true when the name starts with `"@murayon/"`. Log it for `@murayon/ui` and `ui`.
    ''', ['Shows `true` then `false`'],
        'interface Manifest {\n  name: string;\n  version: string;\n}\nconst scoped = (m: Manifest): boolean => m.name.startsWith("@murayon/");\nconsole.log(scoped({ name: "@murayon/ui", version: "1.0.0" }));\nconsole.log(scoped({ name: "ui", version: "1.0.0" }));',
        ['ts.package-json', 'ts.interface'], [out('Shows `true` then `false`', 'true\nfalse')], ['`startsWith`.']),
], [('What does the `exports` field do?', 'Declares which entry points can be imported, and their types.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Semantic versioning', 12, ['ts.semver'], [
    teach('MAJOR.MINOR.PATCH', '''
        - **PATCH** (1.2.**3**): bug fixes, nothing else changes.
        - **MINOR** (1.**3**.0): new features, old code still works.
        - **MAJOR** (**2**.0.0): breaking changes.

        In TypeScript, **changing a public type can be breaking** (making a field required, narrowing a parameter). `^1.2.0` in package.json accepts any 1.x ≥ 1.2.0.
    '''),
    read('Comparing versions', [
        line('const parse = (v: string): [number, number, number] => v.split(".").map(Number) as [number, number, number];', ''),
        line('const [a, b] = [parse("1.10.0"), parse("1.9.3")];', ''),
        line('console.log(a[1] > b[1]);', 'Compare numbers, not strings ("10" < "9" as strings).', ('What shows?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    teach('Type changes that break', '''
        Breaking: removing an export, adding a required field to an input type, narrowing a parameter type, widening a return type.

        Safe (minor): adding an optional field, adding a new export, widening a parameter type.
    '''),
    read('Caret ranges', [
        line('const satisfiesCaret = (v: number[], min: number[]) => v[0] === min[0] && (v[1] > min[1] || (v[1] === min[1] && v[2] >= min[2]));', ''),
        line('console.log(satisfiesCaret([1, 4, 0], [1, 2, 0]), satisfiesCaret([2, 0, 0], [1, 2, 0]));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    quiz(
        ('Adding a required field to an input type is...', ['major (breaking)', 'patch'], 0, ''),
        ('`^1.2.0` accepts `2.0.0`?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Version compare', '''
        ```
        1.10.0 > 1.9.3
        bump: minor
        ```
    ''', ['ts.semver', 'ts.arrays', 'ts.union'], [
        walk('Declare `type Version = [number, number, number];`, `parse(v: string): Version` and `compare(a: Version, b: Version): number`', '', '',
             'type Version = [number, number, number];\nconst parse = (v: string): Version => v.split(".").map(Number) as Version;\nfunction compare(a: Version, b: Version): number {\n  for (let i = 0; i < 3; i++) if (a[i] !== b[i]) return a[i] - b[i];\n  return 0;\n}', '',
             [probe('compare', 'compare(parse("1.10.0"), parse("1.9.3")) > 0', 'true', 'Compare part by part.')]),
        walk('Write `bump(from: string, to: string): "major" | "minor" | "patch" | "none"`; log a comparison and `bump("1.2.0", "1.3.0")`', '', '',
             'function bump(from: string, to: string): "major" | "minor" | "patch" | "none" {\n  const [a, b] = [parse(from), parse(to)];\n  if (a[0] !== b[0]) return "major";\n  if (a[1] !== b[1]) return "minor";\n  if (a[2] !== b[2]) return "patch";\n  return "none";\n}\nconsole.log(`1.10.0 ${compare(parse("1.10.0"), parse("1.9.3")) > 0 ? ">" : "<="} 1.9.3`);\nconsole.log(`bump: ${bump("1.2.0", "1.3.0")}`);', '',
             [out('semver', '1.10.0 > 1.9.3\nbump: minor')]),
    ]),
    assignment('Next version', '''
        Write `next(v: string, kind: "major" | "minor" | "patch"): string` (major resets minor and patch; minor resets patch). Log `next("1.4.2", "minor")` and `next("1.4.2", "major")`.
    ''', ['Shows `1.5.0` then `2.0.0`'],
        'function next(v: string, kind: "major" | "minor" | "patch"): string {\n  const [ma, mi, pa] = v.split(".").map(Number);\n  if (kind === "major") return `${ma + 1}.0.0`;\n  if (kind === "minor") return `${ma}.${mi + 1}.0`;\n  return `${ma}.${mi}.${pa + 1}`;\n}\nconsole.log(next("1.4.2", "minor"));\nconsole.log(next("1.4.2", "major"));',
        ['ts.semver', 'ts.union'], [out('Shows `1.5.0` then `2.0.0`', '1.5.0\n2.0.0')], ['Split and rebuild.']),
], [('What does a MAJOR bump signal?', 'A breaking change.')])
