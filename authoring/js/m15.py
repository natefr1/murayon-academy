# JavaScript Module 15: testing.
MOD[0] = 'js-m15'

CONCEPTS.update({
    'js.assert': 'node:assert',
    'js.test-runner': 'test functions and a runner',
    'js.test-async': 'testing async code',
    'js.fake': 'fakes and dependency injection',
    'js.component-test': 'testing UI components',
})

RUNNER = ('async function runTests(tests) {\n'
          '  let passed = 0;\n'
          '  const failed = [];\n'
          '  for (const [name, fn] of Object.entries(tests)) {\n'
          '    try {\n'
          '      await fn();\n'
          '      passed++;\n'
          '    } catch (e) {\n'
          '      failed.push(name);\n'
          '    }\n'
          '  }\n'
          '  console.log(`${passed} passed, failed: ${failed.join(", ") || "none"}`);\n'
          '}')

# ---------------------------------------------------------------- 1
lesson(1, 'Assertions', 12, ['js.assert'], [
    teach('Checking results in code', '''
        `node:assert` throws an **AssertionError** when a check fails:

        ```js
        import assert from "node:assert/strict";
        assert.equal(fuelFor(10), 30);
        assert.deepEqual(split("a,b"), ["a", "b"]);
        ```

        `equal` compares with `===`; `deepEqual` compares objects and arrays by content.
    '''),
    read('Passing and failing', [
        line('import assert from "node:assert/strict";', ''),
        line('assert.equal(2 + 2, 4);', 'Passes silently.'),
        line('try { assert.equal(2 + 2, 5); } catch (e) { console.log(e.name); }', '', ('What shows?', ['`AssertionError`', 'Nothing'], 0, '')),
    ], output='AssertionError'),
    teach('Objects need deepEqual', '''
        `[1, 2] === [1, 2]` is **false**: two different arrays. Use `deepEqual` for content:

        ```js
        assert.deepEqual([1, 2], [1, 2]);   // passes
        ```

        `assert.throws(() => f(), /message/)` checks that a function throws.
    '''),
    read('deepEqual and throws', [
        line('import assert from "node:assert/strict";', ''),
        line('assert.deepEqual({ hp: 255 }, { hp: 255 });', ''),
        line('assert.throws(() => JSON.parse("{bad"), SyntaxError);', ''),
        line('console.log("all assertions passed");', '', ('What shows?', ['`all assertions passed`', 'An AssertionError'], 0, '')),
    ], output='all assertions passed'),
    quiz(
        ('Compare two arrays by content with...', ['`assert.equal`', '`assert.deepEqual`'], 1, ''),
        ('What error does a failed assert throw?', ['TypeError', 'AssertionError'], 1, ''),
    ),
    typealong('Test the fuel function', '''
        ```
        fuel tests passed
        ```
    ''', ['js.assert', 'js.function', 'js.return', 'js.log'], [
        walk('Import `assert` from `node:assert/strict`; define `fuelFor(laps)` returning `laps * 3`', '', '', 'import assert from "node:assert/strict";\nfunction fuelFor(laps) {\n  return laps * 3;\n}', '',
             [pattern('setup', r'import\s+assert\s+from\s+"node:assert/strict"', 'Import assert.'), runs()]),
        walk('Assert `fuelFor(10)` equals 30 and `fuelFor(0)` equals 0; assert `[1, 2].map(fuelFor)` deep-equals `[3, 6]`; log `fuel tests passed`', '', '',
             'assert.equal(fuelFor(10), 30);\nassert.equal(fuelFor(0), 0);\nassert.deepEqual([1, 2].map(fuelFor), [3, 6]);\nconsole.log("fuel tests passed");', '', [out('passed', 'fuel tests passed')]),
    ]),
    assignment('Test split', '''
        Import assert. Define `parseRow(s)` returning `s.split(",")`. Assert `parseRow("Ava,58")` deep-equals `["Ava", "58"]`, then log `parse tests passed`.
    ''', ['Shows `parse tests passed`', 'Uses deepEqual'],
        'import assert from "node:assert/strict";\nfunction parseRow(s) {\n  return s.split(",");\n}\nassert.deepEqual(parseRow("Ava,58"), ["Ava", "58"]);\nconsole.log("parse tests passed");',
        ['js.assert', 'js.function', 'js.return', 'js.log'], [out('Shows `parse tests passed`', 'parse tests passed'), pattern('Uses deepEqual', r'assert\.deepEqual\(', 'Use `assert.deepEqual`.')], ['deepEqual for arrays.']),
], [('equal vs deepEqual?', 'equal uses ===; deepEqual compares contents.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Test functions and a runner', 15, ['js.test-runner'], [
    teach('Named tests', '''
        Put each check in its own named test so failures say exactly what broke. Node has a built-in runner:

        ```js
        import { test } from "node:test";
        test("fuel for zero laps", () => assert.equal(fuelFor(0), 0));
        ```

        Run with `node --test`. Here we'll write a tiny runner to see what such tools do.
    '''),
    read('What a runner does', [
        line('const tests = { ok: () => {}, bad: () => { throw new Error("x"); } };', ''),
        line('const failed = Object.entries(tests).filter(([, fn]) => { try { fn(); return false; } catch { return true; } }).map(([n]) => n);', ''),
        line('console.log(failed);', '', ('What shows?', ["`[ 'bad' ]`", '`[]`'], 0, '')),
    ], output="[ 'bad' ]"),
    teach('Arrange, act, assert', '''
        Good tests follow three steps:

        1. **Arrange**: set up inputs.
        2. **Act**: call the code.
        3. **Assert**: check the result.

        Test **edge cases** (zero, empty, negative, huge) as well as the normal case.
    '''),
    read('Edge cases', [
        line('const avg = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;', ''),
        line('console.log(avg([58, 60]), avg([]));', 'The empty case reveals a bug.', ('What does avg([]) give?', ['`NaN`', '`0`'], 0, '')),
    ], output='59 NaN'),
    quiz(
        ('Why name tests?', ['Required', 'Failures tell you exactly what broke'], 1, ''),
        ('Three steps of a test?', ['Arrange, act, assert', 'Write, run, ship'], 0, ''),
    ),
    typealong('Mini test runner', '''
        ```
        2 passed, failed: hold below redline
        ```
    ''', ['js.test-runner', 'js.assert', 'js.async-errors', 'js.object-update', 'js.function', 'js.template', 'js.log'], [
        walk('Import assert; define `shift(rpm)` returning `"Shift!"` at 7000+ else `"Hold"`; paste the `runTests` helper from the lesson', '', 'The helper loops over named tests, counting passes.',
             'import assert from "node:assert/strict";\nconst shift = (rpm) => (rpm >= 7000 ? "Shift!" : "Hold");\n' + RUNNER, '',
             [pattern('runner', r'async\s+function\s+runTests', 'Write runTests.'), runs()]),
        walk('Run three tests: `"shift at redline"` (7000 → Shift!), `"hold low"` (3000 → Hold), and `"hold below redline"` (wrong on purpose: 6999 → Shift!)', '', '',
             'await runTests({\n  "shift at redline": () => assert.equal(shift(7000), "Shift!"),\n  "hold low": () => assert.equal(shift(3000), "Hold"),\n  "hold below redline": () => assert.equal(shift(6999), "Shift!"),\n});', '',
             [out('report', '2 passed, failed: hold below redline')]),
    ]),
    assignment('Test an average', '''
        Define `avg(xs)` returning `0` for an empty array, else the mean. With the same `runTests`, run `"two laps"` (avg([58, 60]) is 59) and `"empty"` (avg([]) is 0).
    ''', ['Shows `2 passed, failed: none`'],
        'import assert from "node:assert/strict";\nconst avg = (xs) => (xs.length === 0 ? 0 : xs.reduce((a, b) => a + b, 0) / xs.length);\n' + RUNNER + '\nawait runTests({\n  "two laps": () => assert.equal(avg([58, 60]), 59),\n  "empty": () => assert.equal(avg([]), 0),\n});',
        ['js.test-runner', 'js.assert', 'js.async-errors', 'js.object-update', 'js.function', 'js.template', 'js.log'], [out('Shows `2 passed, failed: none`', '2 passed, failed: none')], ['Handle the empty case first.']),
], [('What does a test runner do?', 'Runs every named test, records passes and failures, reports.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Testing async code', 12, ['js.test-async'], [
    teach('await in tests', '''
        Async tests just `await` the code under test:

        ```js
        test("loads laps", async () => {
          const laps = await loadLaps();
          assert.equal(laps.length, 3);
        });
        ```

        Forgetting `await` is a classic bug: the test finishes before the check runs and passes by accident.
    '''),
    read('Rejections', [
        line('import assert from "node:assert/strict";', ''),
        line('const fail = async () => { throw new Error("offline"); };', ''),
        line('await assert.rejects(fail(), /offline/);', '`rejects` checks a promise rejects with a matching message.'),
        line('console.log("rejection checked");', '', ('What shows?', ['`rejection checked`', 'An error'], 0, '')),
    ], output='rejection checked'),
    teach('Fake time, not real waits', '''
        Tests that `sleep` for real are slow. Make delays configurable (pass `ms` in) and use `0` in tests, or use fake timers from your test framework.
    '''),
    read('Configurable delay', [
        line('const sleep = (ms) => new Promise((r) => setTimeout(r, ms));', ''),
        line('async function retry(fn, delay = 1000) { try { return await fn(); } catch { await sleep(delay); return fn(); } }', ''),
        line('let n = 0;', ''),
        line('console.log(await retry(async () => { n++; if (n === 1) throw new Error(); return "ok"; }, 0));', 'delay 0 in the test.', ('What shows?', ['`ok`', 'An error'], 0, '')),
    ], output='ok'),
    quiz(
        ('What happens if you forget await in an async test?', ['It fails', 'It may pass without checking anything'], 1, ''),
        ('Which assert checks a promise rejects?', ['`assert.throws`', '`assert.rejects`'], 1, ''),
    ),
    typealong('Async loader tests', '''
        ```
        2 passed, failed: none
        ```
    ''', ['js.test-async', 'js.test-runner', 'js.assert', 'js.async', 'js.async-errors', 'js.function', 'js.log'], [
        walk('Import assert; write `async function load(name)` throwing `new Error("missing")` unless `name === "laps"`, else returning `[58, 61]`; paste `runTests`', '', '',
             'import assert from "node:assert/strict";\nasync function load(name) {\n  if (name !== "laps") throw new Error("missing");\n  return [58, 61];\n}\n' + RUNNER, '',
             [pattern('setup', r'async\s+function\s+load', 'Write load.'), runs()]),
        walk('Run `"loads laps"` (awaits and checks length 2) and `"missing file rejects"` (`assert.rejects` with `/missing/`)', '', '',
             'await runTests({\n  "loads laps": async () => assert.equal((await load("laps")).length, 2),\n  "missing file rejects": () => assert.rejects(load("setup"), /missing/),\n});', '',
             [out('report', '2 passed, failed: none')]),
    ]),
    assignment('Test an async validator', '''
        Write `async function speed(v)` that throws `new Error("negative")` when `v < 0`, else returns `v`. Run tests `"positive"` (speed(5) is 5) and `"negative rejects"` with `runTests`.
    ''', ['Shows `2 passed, failed: none`'],
        'import assert from "node:assert/strict";\nasync function speed(v) {\n  if (v < 0) throw new Error("negative");\n  return v;\n}\n' + RUNNER + '\nawait runTests({\n  "positive": async () => assert.equal(await speed(5), 5),\n  "negative rejects": () => assert.rejects(speed(-1), /negative/),\n});',
        ['js.test-async', 'js.test-runner', 'js.assert', 'js.async', 'js.async-errors', 'js.function', 'js.log'], [out('Shows `2 passed, failed: none`', '2 passed, failed: none')], ['Same shape as the loader tests.']),
], [('How do you test async code?', 'await it inside the test; use assert.rejects for failures.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Fakes and dependency injection', 15, ['js.fake'], [
    teach('Pass dependencies in', '''
        Code that calls the network or the clock directly is hard to test. Pass those things **in** as parameters, and tests hand in **fakes**:

        ```js
        async function bestLap(api) {
          const laps = await api.getLaps();
          return Math.min(...laps);
        }
        // test:
        await bestLap({ getLaps: async () => [61, 57] });
        ```

        This is **dependency injection**.
    '''),
    read('A fake API', [
        line('async function bestLap(api) { return Math.min(...(await api.getLaps())); }', ''),
        line('const fake = { getLaps: async () => [61, 57, 60] };', 'No network needed.'),
        line('console.log(await bestLap(fake));', '', ('What shows?', ['`57`', '`61`'], 0, '')),
    ], output='57'),
    teach('Recording calls', '''
        A fake can record how it was called, to check the code used it correctly:

        ```js
        const sent = [];
        const mailer = { send: (msg) => sent.push(msg) };
        alert(mailer, 120);
        assert.deepEqual(sent, ["overheat"]);
        ```
    '''),
    read('A spy', [
        line('const sent = [];', ''),
        line('const mailer = { send: (m) => sent.push(m) };', ''),
        line('const alert = (m, temp) => { if (temp > 110) m.send("overheat"); };', ''),
        line('alert(mailer, 120); alert(mailer, 90);', ''),
        line('console.log(sent);', '', ('What shows?', ["`[ 'overheat' ]`", "`[ 'overheat', 'overheat' ]`"], 0, '')),
    ], output="[ 'overheat' ]"),
    quiz(
        ('Why inject dependencies?', ['Speed', 'Tests can pass fakes instead of real services'], 1, ''),
        ('What does a spy fake record?', ['Nothing', 'How it was called'], 1, ''),
    ),
    typealong('Test a price total', '''
        ```
        2 passed, failed: none
        ```
    ''', ['js.fake', 'js.test-runner', 'js.test-async', 'js.assert', 'js.async', 'js.for-of', 'js.function', 'js.log'], [
        walk('Import assert; write `async function total(prices, items)` summing `await prices.get(item)` for each item; paste `runTests`', '', '',
             'import assert from "node:assert/strict";\nasync function total(prices, items) {\n  let sum = 0;\n  for (const item of items) sum += await prices.get(item);\n  return sum;\n}\n' + RUNNER, '',
             [pattern('total', r'async\s+function\s+total\s*\(\s*prices\s*,\s*items\s*\)', 'Write total.'), runs()]),
        walk('Test `"sums items"` with a fake whose `get` returns 24, and `"asks once per item"` with a fake that records calls', '', '',
             'await runTests({\n  "sums items": async () => assert.equal(await total({ get: async () => 24 }, ["oil", "oil"]), 48),\n  "asks once per item": async () => {\n    const asked = [];\n    await total({ get: async (i) => { asked.push(i); return 1; } }, ["oil", "filter"]);\n    assert.deepEqual(asked, ["oil", "filter"]);\n  },\n});', '',
             [out('report', '2 passed, failed: none')]),
    ]),
    assignment('Fake sensor', '''
        Write `status(sensor)` returning `"hot"` if `sensor.read() > 100` else `"ok"`. Using `runTests`, test `"hot"` (fake read 120) and `"ok"` (fake read 80).
    ''', ['Shows `2 passed, failed: none`'],
        'import assert from "node:assert/strict";\nconst status = (sensor) => (sensor.read() > 100 ? "hot" : "ok");\n' + RUNNER + '\nawait runTests({\n  "hot": () => assert.equal(status({ read: () => 120 }), "hot"),\n  "ok": () => assert.equal(status({ read: () => 80 }), "ok"),\n});',
        ['js.fake', 'js.test-runner', 'js.assert', 'js.function', 'js.log'], [out('Shows `2 passed, failed: none`', '2 passed, failed: none')], ['Fakes are just objects with the same methods.']),
], [('What is dependency injection?', 'Passing services in as parameters so tests can substitute fakes.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Testing components', 15, ['js.component-test'], [
    teach('Test what users see', '''
        UI tests render a component into a (simulated) page, interact like a user, and check the visible result:

        ```js
        render(Counter());
        screen.getByRole("button").click();
        expect(screen.getByText("Laps: 1")).toBeTruthy();
        ```

        Tools: **Testing Library**, **Vitest** or **Jest**, with **jsdom**. Same idea here with jsdom and assert.
    '''),
    read('Rendering and querying', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<div id="app"></div>`).window.document;', ''),
        line('const Badge = (text) => { const s = document.createElement("span"); s.textContent = text; return s; };', ''),
        line('document.querySelector("#app").append(Badge("PB"));', ''),
        line('console.log(document.querySelector("#app span").textContent === "PB");', '', ('What shows?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    teach('End-to-end tests', '''
        **End-to-end** (E2E) tests drive a real browser through the real app: **Playwright** opens the page, clicks, types, and checks. They're slower, so keep a few for the most important flows (sign-up, checkout) and many fast unit tests.
    '''),
    read('Test pyramid', [
        line('const pyramid = { unit: "many, fast", component: "some", e2e: "few, slow" };', ''),
        line('console.log(pyramid.e2e);', '', ('What shows?', ['`few, slow`', '`many, fast`'], 0, '')),
    ], output='few, slow'),
    quiz(
        ('What should UI tests check?', ['Internal variables', 'What the user sees and does'], 1, ''),
        ('E2E tests should be...', ['the majority', 'a few for key flows'], 1, ''),
    ),
typealong('Counter component test', '''
        ```
        2 passed, failed: none
        ```
    ''', ['js.component-test', 'js.test-runner', 'js.assert', 'js.dom-create', 'js.events', 'js.function', 'js.log'], [
        walk('Set up jsdom and assert (with `require`); write `Counter()` returning a `div` with a `p` `Laps: 0` and a `button` that increments the number on click; paste `runTests`', '', '',
             'const assert = require("node:assert/strict");\nconst { JSDOM } = require("jsdom");\nconst document = new JSDOM(`<div id="app"></div>`).window.document;\nfunction Counter() {\n  let laps = 0;\n  const div = document.createElement("div");\n  const p = document.createElement("p");\n  p.textContent = "Laps: 0";\n  const b = document.createElement("button");\n  b.addEventListener("click", () => {\n    laps++;\n    p.textContent = `Laps: ${laps}`;\n  });\n  div.append(p, b);\n  return div;\n}\n' + RUNNER, '',
             [pattern('Counter', r'function\s+Counter\s*\(\s*\)', 'Write Counter.'), runs()]),
        walk('Test `"starts at zero"` and `"click adds one"` by rendering a fresh Counter each time', '', '',
             '(async () => {\n  await runTests({\n    "starts at zero": () => {\n      const el = Counter();\n      assert.equal(el.querySelector("p").textContent, "Laps: 0");\n    },\n    "click adds one": () => {\n      const el = Counter();\n      el.querySelector("button").click();\n      assert.equal(el.querySelector("p").textContent, "Laps: 1");\n    },\n  });\n})();', 'Wrapped in an async arrow because this file uses `require` (not top-level await).',
             [out('report', '2 passed, failed: none')]),
    ]),
    assignment('Toggle component test', '''
        Write `Toggle()` returning a `button` with text `OFF` that switches between `OFF`/`ON` on click. With `runTests`, test `"starts off"` and `"click turns on"`.
    ''', ['Shows `2 passed, failed: none`'],
        'const assert = require("node:assert/strict");\nconst { JSDOM } = require("jsdom");\nconst document = new JSDOM("").window.document;\nfunction Toggle() {\n  const b = document.createElement("button");\n  b.textContent = "OFF";\n  b.addEventListener("click", () => {\n    b.textContent = b.textContent === "OFF" ? "ON" : "OFF";\n  });\n  return b;\n}\n' + RUNNER + '\n(async () => {\n  await runTests({\n    "starts off": () => assert.equal(Toggle().textContent, "OFF"),\n    "click turns on": () => {\n      const b = Toggle();\n      b.click();\n      assert.equal(b.textContent, "ON");\n    },\n  });\n})();',
        ['js.component-test', 'js.test-runner', 'js.assert', 'js.dom-create', 'js.events', 'js.function', 'js.log'], [out('Shows `2 passed, failed: none`', '2 passed, failed: none')], ['Same shape as the Counter test.']),
], [('What do component tests check?', 'Visible output after rendering and user actions.')], ('jsdom',))
