# JavaScript Module 9: modules and npm.
MOD[0] = 'js-m09'

CONCEPTS.update({
    'js.esm': 'ES modules: export and import',
    'js.default-export': 'default exports and namespaces',
    'js.commonjs': 'CommonJS: require and module.exports',
    'js.npm': 'npm, package.json and dependencies',
    'js.dynamic-import': 'dynamic import()',
})

FS = 'import { writeFileSync } from "node:fs";'

# ---------------------------------------------------------------- 1
lesson(1, 'export and import', 15, ['js.esm'], [
    teach('Splitting code into files', '''
        A **module** is a file that **exports** what other files may use:

        ```js
        // units.js
        export function toKm(miles) { return miles * 1.6; }
        ```

        ```js
        // main.js
        import { toKm } from "./units.js";
        ```

        Note `./` and the `.js` extension. Here we create module files from code so the checker can run them.
    '''),
    read('Writing and importing a module', [
        line(FS, 'This file itself is a module (it uses `import`).'),
        line('writeFileSync("units.mjs", "export const toKm = (m) => m * 1.6;");', '`.mjs` always means "ES module".'),
        line('const { toKm } = await import("./units.mjs");', 'Load it (dynamic import, because we just created it).'),
        line('console.log(toKm(10));', '', ('What shows?', ['`16`', 'An error'], 0, '')),
    ], output='16'),
    teach('Named exports', '''
        A module can export many names; import just the ones you need, and rename with `as`:

        ```js
        import { toKm, toMiles as m } from "./units.js";
        ```

        Anything **not** exported stays private to its file.
    '''),
    read('Private helpers', [
        line(FS, ''),
        line('writeFileSync("tax.mjs", "const RATE = 0.08;\\nexport const withTax = (p) => p * (1 + RATE);");', 'RATE is not exported.'),
        line('const mod = await import("./tax.mjs");', ''),
        line('console.log(mod.withTax(100), mod.RATE);', '', ('What shows?', ['`108 undefined`', '`108 0.08`'], 0, '')),
    ], output='108 undefined'),
    quiz(
        ('What makes a function available to other files?', ['`public`', '`export`'], 1, ''),
        ('Can another file use a value that is not exported?', ['Yes', 'No'], 1, ''),
    ),
    typealong('Geometry module', '''
        ```
        12
        14
        ```
    ''', ['js.esm', 'js.const', 'js.arrow', 'js.log'], [
        walk('Import `writeFileSync`; write `geometry.mjs` exporting `area = (w, h) => w * h` and `perimeter = (w, h) => 2 * (w + h)`', '', '',
             FS + '\nwriteFileSync("geometry.mjs", "export const area = (w, h) => w * h;\\nexport const perimeter = (w, h) => 2 * (w + h);\\n");', '',
             [pattern('module written', r'writeFileSync\(\s*"geometry\.mjs"', 'Write geometry.mjs.')]),
        walk('Import both with `await import("./geometry.mjs")` and log `area(3, 4)` and `perimeter(3, 4)`', '', '',
             'const { area, perimeter } = await import("./geometry.mjs");\nconsole.log(area(3, 4));\nconsole.log(perimeter(3, 4));', '', [out('both', '12\n14')]),
    ]),
    assignment('Greeting module', '''
        Write `greet.mjs` exporting `hello = (name) => "Hello, " + name`. Import it and log `hello("Ava")`.
    ''', ['Shows `Hello, Ava`', 'Uses export'],
        FS + '\nwriteFileSync("greet.mjs", "export const hello = (name) => \\"Hello, \\" + name;\\n");\nconst { hello } = await import("./greet.mjs");\nconsole.log(hello("Ava"));',
        ['js.esm', 'js.const', 'js.arrow', 'js.log'], [out('Shows `Hello, Ava`', 'Hello, Ava'), pattern('Uses export', r'export\s+const', 'Export with `export const`.')],
        ['Escape quotes inside the module text: `\\"`.']),
], [('How do you share code between files?', 'export it from one module and import it in another.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Default exports', 12, ['js.default-export'], [
    teach('One main thing per file', '''
        A module can have one **default** export, imported without braces under any name:

        ```js
        // Car.js
        export default class Car { ... }

        // main.js
        import Car from "./Car.js";
        ```

        Many codebases prefer named exports for clarity; React components often use default.
    '''),
    read('Default import', [
        line(FS, ''),
        line('writeFileSync("car.mjs", "export default class Car { constructor(m) { this.model = m; } }");', ''),
        line('const { default: Car } = await import("./car.mjs");', 'With dynamic import, the default export is the `default` property.'),
        line('console.log(new Car("RX-7").model);', '', ('What shows?', ['`RX-7`', 'An error'], 0, '')),
    ], output='RX-7'),
    teach('Namespace imports', '''
        `import * as units from "./units.js"` loads every export into one object: `units.toKm(...)`. Handy for modules with many helpers.
    '''),
    read('Namespace', [
        line(FS, ''),
        line('writeFileSync("u.mjs", "export const a = 1; export const b = 2;");', ''),
        line('const u = await import("./u.mjs");', 'Same as `import * as u`.'),
        line('console.log(Object.keys(u).length);', '', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    quiz(
        ('How many default exports can a module have?', ['One', 'Many'], 0, ''),
        ('`import X from "./m.js"` imports...', ['the default export', 'everything'], 0, ''),
    ),
    typealong('Driver class module', '''
        ```
        Ava #7
        ```
    ''', ['js.default-export', 'js.esm', 'js.class', 'js.const', 'js.log'], [
        walk('Write `driver.mjs` with a default-exported class `Driver` (constructor stores `name`, `number`; `label()` returns `` `${this.name} #${this.number}` ``)', '', '',
             FS + '\nwriteFileSync("driver.mjs", "export default class Driver {\\n  constructor(name, number) { this.name = name; this.number = number; }\\n  label() { return `${this.name} #${this.number}`; }\\n}\\n");', '',
             [pattern('written', r'export default class Driver', 'Default-export the class.')]),
        walk('Import the default as `Driver` and log `new Driver("Ava", 7).label()`', '', '', 'const { default: Driver } = await import("./driver.mjs");\nconsole.log(new Driver("Ava", 7).label());', '',
             [out('label', 'Ava #7')]),
    ]),
    assignment('Default function', '''
        Write `double.mjs` with `export default (n) => n * 2;`. Import its default and log it applied to `21`.
    ''', ['Shows `42`', 'Uses export default'],
        FS + '\nwriteFileSync("double.mjs", "export default (n) => n * 2;\\n");\nconst { default: double } = await import("./double.mjs");\nconsole.log(double(21));',
        ['js.default-export', 'js.esm', 'js.const', 'js.log'], [out('Shows `42`', '42'), pattern('Uses export default', r'export default', 'Use `export default`.')], ['`{ default: double }`']),
], [('Default vs named export?', 'Default: one per file, no braces. Named: many, with braces.')])

# ---------------------------------------------------------------- 3
lesson(3, 'CommonJS', 12, ['js.commonjs'], [
    teach('The older Node system', '''
        Before ES modules, Node used **CommonJS**, and lots of existing code still does:

        ```js
        // units.js
        module.exports = { toKm };

        // main.js
        const { toKm } = require("./units.js");
        ```

        You'll meet both. New code should use `import`/`export`; know `require` to read older projects.
    '''),
    read('require', [
        line('const fs = require("node:fs");', 'Built-in modules start with `node:`.'),
        line('fs.writeFileSync("units.cjs", "module.exports = { toKm: (m) => m * 1.6 };");', '`.cjs` means CommonJS.'),
        line('const { toKm } = require("./units.cjs");', ''),
        line('console.log(toKm(5));', '', ('What shows?', ['`8`', 'An error'], 0, '')),
    ], output='8'),
    teach('How to tell them apart', '''
        | | ES modules | CommonJS |
        |---|---|---|
        | export | `export` | `module.exports =` |
        | import | `import` | `require()` |
        | files | `.mjs` or `"type": "module"` | `.cjs` or default |

        `package.json`'s `"type": "module"` makes `.js` files ES modules.
    '''),
    read('One file, one system', [
        line('const kind = (code) => (code.includes("require(") ? "CommonJS" : "ESM");', ''),
        line('console.log(kind(\'const x = require("x")\'), kind(\'import x from "x"\'));', '', ('What shows?', ['`CommonJS ESM`', '`ESM ESM`'], 0, '')),
    ], output='CommonJS ESM'),
    quiz(
        ('CommonJS exports with...', ['`export`', '`module.exports`'], 1, ''),
        ('Which should new code use?', ['ES modules', 'CommonJS'], 0, ''),
    ),
    typealong('CommonJS helper', '''
        ```
        Lap 3: 58s
        ```
    ''', ['js.commonjs', 'js.arrow', 'js.const', 'js.template', 'js.log'], [
        walk('`require` `node:fs`; write `fmt.cjs` exporting `{ lap: (n, s) => \\`Lap ${n}: ${s}s\\` }`', '', '',
             'const fs = require("node:fs");\nfs.writeFileSync("fmt.cjs", "module.exports = { lap: (n, s) => `Lap ${n}: ${s}s` };\\n");', '',
             [pattern('written', r'module\.exports', 'Export with `module.exports`.')]),
        walk('`require` it and log `lap(3, 58)`', '', '', 'const { lap } = require("./fmt.cjs");\nconsole.log(lap(3, 58));', '', [out('lap', 'Lap 3: 58s')]),
    ]),
    assignment('CommonJS adder', '''
        Write `add.cjs` exporting `{ add: (a, b) => a + b }` with `module.exports`. `require` it and log `add(2, 3)`.
    ''', ['Shows `5`', 'Uses require'],
        'const fs = require("node:fs");\nfs.writeFileSync("add.cjs", "module.exports = { add: (a, b) => a + b };\\n");\nconst { add } = require("./add.cjs");\nconsole.log(add(2, 3));',
        ['js.commonjs', 'js.arrow', 'js.const', 'js.log'], [out('Shows `5`', '5'), pattern('Uses require', r'require\(\s*"\./add\.cjs"\s*\)', 'require the module.')], ['Same steps as the walkthrough.']),
], [('require vs import?', 'require: CommonJS (older). import: ES modules (modern).')])

# ---------------------------------------------------------------- 4
lesson(4, 'npm and package.json', 15, ['js.npm'], [
    teach('Other people\'s code', '''
        **npm** installs packages from the npm registry. Each project has a **package.json** listing its name, scripts and dependencies:

        ```bash
        npm init -y
        npm install date-fns
        npm install --save-dev vitest
        npm run test
        ```

        Packages land in `node_modules/` (never commit it). `package-lock.json` pins exact versions (do commit it).
    '''),
    read('Commands', [
        line('npm install', 'Installs everything listed in package.json.'),
        line('npm install react', 'Adds a dependency.'),
        line('npm run dev', 'Runs the "dev" script.'),
    ], intro='Terminal commands: read along.'),
    teach('Semver ranges', '''
        In package.json, `"react": "^19.1.0"` means "19.1.0 or any later **19.x**". The `^` allows minor and patch updates but not a new major (which may break things).

        `~1.2.3` allows only patch updates.
    '''),
    read('Reading package.json', [
        line('const pkg = JSON.parse(\'{"name":"garage","scripts":{"dev":"vite"},"dependencies":{"react":"^19.1.0"}}\');', 'package.json is plain JSON.'),
        line('console.log(pkg.scripts.dev, Object.keys(pkg.dependencies));', '', ('What shows?', ["`vite [ 'react' ]`", '`dev react`'], 0, '')),
    ], output="vite [ 'react' ]"),
    quiz(
        ('Commit node_modules?', ['Yes', 'No'], 1, ''),
        ('`^19.1.0` allows...', ['Any version', '19.x versions from 19.1.0 up'], 1, ''),
    ),
    typealong('Inspect a package.json', '''
        We'll write a package.json, read it back, and list its scripts and dependencies:

        ```
        garage 1.0.0
        dev: vite
        test: vitest
        react ^19.1.0
        ```
    ''', ['js.npm', 'js.json', 'js.object-update', 'js.for-of', 'js.const', 'js.template', 'js.log'], [
        walk('Import `writeFileSync`/`readFileSync`; write `package.json` with name `garage`, version `1.0.0`, scripts `dev: "vite"`, `test: "vitest"`, dependencies `react: "^19.1.0"`', '', '',
             'import { writeFileSync, readFileSync } from "node:fs";\nwriteFileSync("package.json", JSON.stringify({ name: "garage", version: "1.0.0", scripts: { dev: "vite", test: "vitest" }, dependencies: { react: "^19.1.0" } }, null, 2));', '',
             [pattern('written', r'writeFileSync\(\s*"package\.json"', 'Write package.json.')]),
        walk('Read and parse it into `pkg`; log `name version`, each script as `name: cmd`, and each dependency as `name range`', '', '',
             'const pkg = JSON.parse(readFileSync("package.json", "utf8"));\nconsole.log(`${pkg.name} ${pkg.version}`);\nfor (const [n, cmd] of Object.entries(pkg.scripts)) {\n  console.log(`${n}: ${cmd}`);\n}\nfor (const [n, range] of Object.entries(pkg.dependencies)) {\n  console.log(`${n} ${range}`);\n}', '',
             [out('listing', 'garage 1.0.0\ndev: vite\ntest: vitest\nreact ^19.1.0')]),
    ]),
    assignment('Count dependencies', '''
        Write `package.json` with name `api` and dependencies `{ express: "^5.1.0", zod: "^3.25.0" }`. Read it back and log the name, then the number of dependencies.
    ''', ['Shows `api` then `2`'],
        'import { writeFileSync, readFileSync } from "node:fs";\nwriteFileSync("package.json", JSON.stringify({ name: "api", dependencies: { express: "^5.1.0", zod: "^3.25.0" } }));\nconst pkg = JSON.parse(readFileSync("package.json", "utf8"));\nconsole.log(pkg.name);\nconsole.log(Object.keys(pkg.dependencies).length);',
        ['js.npm', 'js.json', 'js.object-update', 'js.const', 'js.log'], [out('Shows `api` then `2`', 'api\n2')], ['Object.keys(...).length']),
], [('What is package.json?', 'The project manifest: name, scripts, dependencies.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Dynamic import', 12, ['js.dynamic-import'], [
    teach('Load code only when needed', '''
        `await import("./big.js")` loads a module **at run time** instead of at startup. Web apps use it to load heavy features (charts, editors) only when the user opens them, making the first load faster.

        It returns a promise of the module's exports.
    '''),
    read('Conditional loading', [
        line(FS, ''),
        line('writeFileSync("chart.mjs", "export const draw = () => \'chart drawn\';");', ''),
        line('const wantsChart = true;', ''),
        line('if (wantsChart) {', ''),
        line('  const { draw } = await import("./chart.mjs");', 'Loaded only in this branch.'),
        line('  console.log(draw());', ''),
        line('}', '', ('What shows?', ['`chart drawn`', 'Nothing'], 0, '')),
    ], output='chart drawn'),
    teach('Picking a module by name', '''
        Because the path is just a string, you can choose it at run time: plugins, language packs, themes.

        ```js
        const lang = await import(`./lang/${code}.js`);
        ```

        Validate the name first: never import paths built from untrusted input.
    '''),
    read('Choosing', [
        line(FS, ''),
        line('writeFileSync("en.mjs", "export default \'Hello\';");', ''),
        line('writeFileSync("ja.mjs", "export default \'こんにちは\';");', ''),
        line('const code = "ja";', ''),
        line('const { default: hi } = await import(`./${code}.mjs`);', ''),
        line('console.log(hi);', '', ('What shows?', ['`こんにちは`', '`Hello`'], 0, '')),
    ], output='こんにちは'),
    quiz(
        ('What does `import()` return?', ['The module directly', 'A promise of the module'], 1, ''),
        ('Why dynamic import in web apps?', ['To load heavy code only when needed', 'It is required'], 0, ''),
    ),
    typealong('Language pack', '''
        ```
        Hola, Ava
        ```
    ''', ['js.dynamic-import', 'js.esm', 'js.default-export', 'js.if', 'js.const', 'js.log'], [
        walk('Write `en.mjs` (default `(n) => "Hello, " + n`) and `es.mjs` (default `(n) => "Hola, " + n`)', '', '',
             FS + '\nwriteFileSync("en.mjs", "export default (n) => \\"Hello, \\" + n;\\n");\nwriteFileSync("es.mjs", "export default (n) => \\"Hola, \\" + n;\\n");', '',
             [pattern('packs', r'writeFileSync\(\s*"es\.mjs"', 'Write both files.')]),
        walk('Set `code = "es"`; only allow `"en"` or `"es"` (else use `"en"`); import `./${code}.mjs` and log its default applied to `"Ava"`', '', '',
             'let code = "es";\nif (code !== "en" && code !== "es") {\n  code = "en";\n}\nconst { default: greet } = await import(`./${code}.mjs`);\nconsole.log(greet("Ava"));', '',
             [out('hola', 'Hola, Ava')]),
    ]),
    assignment('Lazy feature', '''
        Write `report.mjs` exporting `make = () => "report ready"`. With `const wanted = true;`, import it dynamically only inside `if (wanted)` and log `make()`.
    ''', ['Shows `report ready`', 'Uses dynamic import'],
        FS + '\nwriteFileSync("report.mjs", "export const make = () => \\"report ready\\";\\n");\nconst wanted = true;\nif (wanted) {\n  const { make } = await import("./report.mjs");\n  console.log(make());\n}',
        ['js.dynamic-import', 'js.esm', 'js.if', 'js.const', 'js.log'], [out('Shows `report ready`', 'report ready'), pattern('Uses dynamic import', r'await\s+import\(', 'Use `await import(...)`.')],
        ['Import inside the if.']),
], [('Static vs dynamic import?', 'Static loads at startup; dynamic loads when the code runs.')])
