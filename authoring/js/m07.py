# JavaScript Module 7: asynchronous programming.
MOD[0] = 'js-m07'

CONCEPTS.update({
    'js.event-loop': 'the event loop and setTimeout',
    'js.promise': 'promises: then and catch',
    'js.async': 'async and await',
    'js.async-errors': 'errors in async code: try/catch',
    'js.promise-all': 'Promise.all and running things in parallel',
})

SLEEP = 'const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));'

# ---------------------------------------------------------------- 1
lesson(1, 'The event loop', 15, ['js.event-loop'], [
    teach('One thread, many waits', '''
        JavaScript runs on **one thread**. Instead of blocking while waiting (for a timer, a network reply, a file), it schedules a **callback** and carries on. The **event loop** runs waiting callbacks once the current code finishes.

        ```js
        setTimeout(() => console.log("later"), 0);
        console.log("now");
        ```

        Even with 0 ms, "later" prints second.
    '''),
    read('Order of execution', [
        line('console.log("1");', ''),
        line('setTimeout(() => console.log("3"), 0);', 'Queued for after the current code.'),
        line('console.log("2");', '', ('Order?', ['1 2 3', '1 3 2'], 0, '')),
    ], output='1\n2\n3'),
    teach('Never block the loop', '''
        A long calculation freezes everything: no clicks, no timers, no network handling until it finishes. Keep work short, or move heavy work to a **worker** (later).

        Timers with bigger delays run later: `setTimeout(f, 100)` after `setTimeout(g, 10)`.
    '''),
    read('Timer order', [
        line('setTimeout(() => console.log("slow"), 30);', ''),
        line('setTimeout(() => console.log("fast"), 10);', ''),
        line('console.log("start");', '', ('Order?', ['start fast slow', 'start slow fast'], 0, '')),
    ], output='start\nfast\nslow'),
    quiz(
        ('How many threads run your JavaScript?', ['One', 'One per function'], 0, ''),
        ('When does a setTimeout(…, 0) callback run?', ['Immediately', 'After the current code finishes'], 1, ''),
    ),
    typealong('Countdown timers', '''
        ```
        ready
        3
        2
        1
        go
        ```
    ''', ['js.event-loop', 'js.for', 'js.arrow', 'js.log'], [
        walk('Schedule logs of `3`, `2`, `1` at 10, 20, 30 ms and `go` at 40 ms using a loop and `setTimeout`', '', '`for (let i = 1; i <= 3; i++)` with delay `i * 10` and value `4 - i`.',
             'for (let i = 1; i <= 3; i++) {\n  setTimeout(() => console.log(4 - i), i * 10);\n}\nsetTimeout(() => console.log("go"), 40);', '',
             [out('countdown', '3\n2\n1\ngo')]),
        walk('After scheduling, log `ready` immediately', 'It prints first because the timers wait.', '', 'console.log("ready");', '', [out('all', 'ready\n3\n2\n1\ngo')]),
    ]),
    assignment('Delayed messages', '''
        Schedule `second` at 20 ms and `first` at 10 ms with `setTimeout`, then immediately log `scheduled`.
    ''', ['Shows `scheduled`, `first`, `second`'],
        'setTimeout(() => console.log("second"), 20);\nsetTimeout(() => console.log("first"), 10);\nconsole.log("scheduled");', ['js.event-loop', 'js.arrow', 'js.log'],
        [out('Shows `scheduled`, `first`, `second`', 'scheduled\nfirst\nsecond')], ['Shorter delays run first.']),
], [('What is the event loop?', 'It runs queued callbacks after the current code finishes.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Promises', 15, ['js.promise'], [
    teach('A value that arrives later', '''
        A **Promise** represents a result that isn't ready yet. It's **pending**, then **fulfilled** (with a value) or **rejected** (with an error).

        ```js
        fetchLaps().then((laps) => console.log(laps));
        ```

        `.then(f)` runs `f` with the value when it arrives.
    '''),
    read('Making and using a promise', [
        line(SLEEP, 'A promise that fulfils after `ms` milliseconds.'),
        line('sleep(10).then(() => console.log("done"));', ''),
        line('console.log("waiting");', '', ('Order?', ['waiting done', 'done waiting'], 0, '')),
    ], output='waiting\ndone'),
    teach('Chains and catch', '''
        `.then` returns a new promise, so you can chain steps. `.catch(f)` handles a rejection anywhere above it:

        ```js
        load()
          .then((data) => parse(data))
          .then((laps) => console.log(laps))
          .catch((err) => console.log("failed:", err.message));
        ```
    '''),
    read('Rejection', [
        line('Promise.reject(new Error("timeout"))', 'An already-failed promise.'),
        line('  .then(() => console.log("ok"))', 'Skipped.'),
        line('  .catch((e) => console.log("failed: " + e.message));', '', ('What shows?', ['`failed: timeout`', '`ok`'], 0, '')),
    ], output='failed: timeout'),
    quiz(
        ('Three promise states?', ['pending, fulfilled, rejected', 'start, middle, end'], 0, ''),
        ('What does `.catch` handle?', ['Fulfilled values', 'Rejections (errors)'], 1, ''),
    ),
    typealong('Fake download', '''
        ```
        downloading...
        got 3 laps
        best 57
        ```
    ''', ['js.promise', 'js.event-loop', 'js.arrow', 'js.reduce', 'js.const', 'js.template', 'js.log'], [
        walk('Define `download()` returning a promise that resolves to `[61, 57, 60]` after 20 ms', '`new Promise((resolve) => ...)`.', '',
             'function download() {\n  return new Promise((resolve) => setTimeout(() => resolve([61, 57, 60]), 20));\n}', '',
             [pattern('download', r'new\s+Promise\(\s*\(\s*resolve\s*\)\s*=>', 'Return a `new Promise`.')]),
        walk('Call `download()`, then log `` `got ${laps.length} laps` `` and return `laps`; then log `` `best ${Math.min(...laps)}` ``', '', '',
             'download()\n  .then((laps) => {\n    console.log(`got ${laps.length} laps`);\n    return laps;\n  })\n  .then((laps) => console.log(`best ${Math.min(...laps)}`));', '',
             [out('chain', 'got 3 laps\nbest 57')]),
        walk('After the chain, log `downloading...`', 'Runs before the data arrives.', '', 'console.log("downloading...");', '', [out('all', 'downloading...\ngot 3 laps\nbest 57')]),
    ]),
    assignment('Failed download', '''
        Define `download()` returning a promise that **rejects** with `new Error("offline")` after 10 ms (`new Promise((resolve, reject) => ...)`). Call it with `.then` logging `ok` and `.catch` logging `` `error: ${e.message}` ``.
    ''', ['Shows `error: offline`'],
        'function download() {\n  return new Promise((resolve, reject) => setTimeout(() => reject(new Error("offline")), 10));\n}\ndownload()\n  .then(() => console.log("ok"))\n  .catch((e) => console.log(`error: ${e.message}`));',
        ['js.promise', 'js.event-loop', 'js.arrow', 'js.template', 'js.log'],
        [out('Shows `error: offline`', 'error: offline')], ['Call `reject(...)` instead of `resolve`.']),
], [('What is a promise?', 'A placeholder for a value that arrives later (or an error).')])

# ---------------------------------------------------------------- 3
lesson(3, 'async and await', 15, ['js.async'], [
    teach('Promises that read like normal code', '''
        Inside an `async` function, `await` pauses **that function** until a promise settles, then gives its value:

        ```js
        async function main() {
          const laps = await download();
          console.log(laps);
        }
        main();
        ```

        Same promises, much easier to read than `.then` chains. The rest of the program keeps running while it waits.
    '''),
    read('await', [
        line(SLEEP, ''),
        line('async function main() {', ''),
        line('  console.log("start");', ''),
        line('  await sleep(10);', 'Pauses main only.'),
        line('  console.log("after 10ms");', ''),
        line('}', ''),
        line('main();', ''),
        line('console.log("main is waiting");', '', ('Order?', ['start, main is waiting, after 10ms', 'start, after 10ms, main is waiting'], 0, '')),
    ], output='start\nmain is waiting\nafter 10ms'),
    teach('async functions return promises', '''
        An `async` function always returns a promise. `return 5` inside it means the promise fulfils with 5.

        In modern Node files using `import`, you can even `await` at the top level. Here we wrap code in `async function main()`.
    '''),
    read('Returning from async', [
        line('async function double(n) {', ''),
        line('  return n * 2;', ''),
        line('}', ''),
        line('double(4).then((v) => console.log(v));', '', ('What shows?', ['`8`', '`Promise`'], 0, '')),
    ], output='8'),
    quiz(
        ('Where can you use `await`?', ['Anywhere', 'Inside async functions (or top-level modules)'], 1, ''),
        ('What does an async function return?', ['Its value directly', 'A promise'], 1, ''),
    ),
    typealong('Sensor readings', '''
        ```
        coolant 90
        oil 105
        ```
    ''', ['js.async', 'js.promise', 'js.object', 'js.function', 'js.const', 'js.template', 'js.log'], [
        walk('Define `sleep`, and `async function read(name)` that awaits `sleep(10)` and returns `{ coolant: 90, oil: 105 }[name]`', '', '',
             SLEEP + '\nasync function read(name) {\n  await sleep(10);\n  return { coolant: 90, oil: 105 }[name];\n}', '',
             [pattern('read', r'async\s+function\s+read\s*\(\s*name\s*\)[\s\S]*await\s+sleep', 'Define the async function.')]),
        walk('Define `async function main()` that awaits both reads and logs them; call `main()`', '', '',
             'async function main() {\n  const c = await read("coolant");\n  const o = await read("oil");\n  console.log(`coolant ${c}`);\n  console.log(`oil ${o}`);\n}\nmain();', '',
             [out('readings', 'coolant 90\noil 105')]),
    ]),
    assignment('Async greeting', '''
        Define `sleep`. Define `async function greet(name)` that awaits `sleep(10)` and returns `` `hi ${name}` ``. In `async function main()`, log `await greet("Ava")`. Call `main()`.
    ''', ['Shows `hi Ava`', 'Uses await'],
        SLEEP + '\nasync function greet(name) {\n  await sleep(10);\n  return `hi ${name}`;\n}\nasync function main() {\n  console.log(await greet("Ava"));\n}\nmain();',
        ['js.async', 'js.promise', 'js.function', 'js.const', 'js.template', 'js.log'],
        [out('Shows `hi Ava`', 'hi Ava'), pattern('Uses await', r'\bawait\b', 'Use `await`.')], ['Copy the sleep line from the lesson.']),
], [('What does await do?', 'Pauses the async function until the promise settles, then gives its value.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Async errors', 12, ['js.async-errors'], [
    teach('try/catch with await', '''
        With `await`, a rejected promise **throws** at that line. Catch it with ordinary `try`/`catch`:

        ```js
        try {
          const data = await download();
        } catch (err) {
          console.log("failed:", err.message);
        }
        ```

        `finally { }` runs either way: hide a spinner, close a connection.
    '''),
    read('Catching a rejection', [
        line('async function fail() { throw new Error("offline"); }', '`throw` inside async = rejected promise.'),
        line('async function main() {', ''),
        line('  try {', ''),
        line('    await fail();', ''),
        line('  } catch (e) {', ''),
        line('    console.log("caught " + e.message);', ''),
        line('  } finally {', ''),
        line('    console.log("done");', ''),
        line('  }', ''),
        line('}', ''),
        line('main();', '', ('What shows?', ['`caught offline` then `done`', 'A crash'], 0, '')),
    ], output='caught offline\ndone'),
    teach('Unhandled rejections', '''
        A rejected promise nobody catches is an **unhandled rejection**: Node prints an error and may exit. Always `await` inside a `try`, or add `.catch`, wherever failure is possible (network, files, parsing).
    '''),
    read('throw your own', [
        line('async function checkRpm(rpm) {', ''),
        line('  if (rpm < 0) throw new Error("rpm must be 0 or more");', 'A one-line if without braces.'),
        line('  return rpm;', ''),
        line('}', ''),
        line('checkRpm(-5).catch((e) => console.log(e.message));', '', ('What shows?', ['`rpm must be 0 or more`', '`-5`'], 0, '')),
    ], output='rpm must be 0 or more'),
    quiz(
        ('How do you catch errors from `await`?', ['`.then`', '`try`/`catch`'], 1, ''),
        ('When does `finally` run?', ['Only on errors', 'Always'], 1, ''),
    ),
    typealong('Safe loader', '''
        ```
        loaded 3 laps
        error: file missing
        spinner off
        ```
    ''', ['js.async-errors', 'js.async', 'js.promise', 'js.function', 'js.if', 'js.template', 'js.log'], [
        walk('Define `async function load(name)` that throws `new Error("file missing")` unless `name === "laps"`, else returns `[58, 61, 57]`', '', '',
             'async function load(name) {\n  if (name !== "laps") {\n    throw new Error("file missing");\n  }\n  return [58, 61, 57];\n}', '',
             [pattern('load', r'throw\s+new\s+Error\(\s*"file missing"\s*\)', 'Throw the error for other names.')]),
        walk('In `async function main()`: try loading `"laps"` (log count) then `"setup"`; catch logs `` `error: ${e.message}` ``; finally logs `spinner off`. Call it.', '', '',
             'async function main() {\n  try {\n    const laps = await load("laps");\n    console.log(`loaded ${laps.length} laps`);\n    await load("setup");\n  } catch (e) {\n    console.log(`error: ${e.message}`);\n  } finally {\n    console.log("spinner off");\n  }\n}\nmain();', '',
             [out('flow', 'loaded 3 laps\nerror: file missing\nspinner off')]),
    ]),
    assignment('Validate speed', '''
        Define `async function speed(v)` that throws `new Error("negative speed")` if `v < 0`, else returns `v`. In `main`, try `await speed(-1)`; catch logs the message; finally logs `checked`. Call `main()`.
    ''', ['Shows `negative speed` then `checked`'],
        'async function speed(v) {\n  if (v < 0) {\n    throw new Error("negative speed");\n  }\n  return v;\n}\nasync function main() {\n  try {\n    await speed(-1);\n  } catch (e) {\n    console.log(e.message);\n  } finally {\n    console.log("checked");\n  }\n}\nmain();',
        ['js.async-errors', 'js.async', 'js.promise', 'js.function', 'js.if', 'js.log'],
        [out('Shows `negative speed` then `checked`', 'negative speed\nchecked')], ['try / catch / finally inside main.']),
], [('What happens when an awaited promise rejects?', 'It throws at the await line.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Promise.all', 15, ['js.promise-all'], [
    teach('Waiting for many at once', '''
        `await a(); await b();` runs one **after** the other. To run them **together**, start them all and wait with `Promise.all`:

        ```js
        const [laps, weather] = await Promise.all([getLaps(), getWeather()]);
        ```

        Results come back in the same order. If any rejects, `Promise.all` rejects.
    '''),
    read('Parallel waits', [
        line(SLEEP, ''),
        line('async function job(n) { await sleep(100); return n * 10; }', ''),
        line('async function main() {', ''),
        line('  const t = Date.now();', '`Date.now()` is the time in ms.'),
        line('  const out = await Promise.all([job(1), job(2), job(3)]);', ''),
        line('  console.log(out, Date.now() - t < 250);', ''),
        line('}', ''),
        line('main();', '', ('Did three 100 ms jobs take under 250 ms?', ['Yes', 'No'], 0, 'They ran together.')),
    ], output='[ 10, 20, 30 ] true'),
    teach('allSettled', '''
        `Promise.allSettled` waits for all and tells you each outcome, without failing as a whole:

        ```js
        const results = await Promise.allSettled([...]);
        // [{ status: "fulfilled", value }, { status: "rejected", reason }]
        ```

        Use it when some failures are acceptable (e.g. pinging several servers).
    '''),
    read('Some fail', [
        line('async function main() {', ''),
        line('  const r = await Promise.allSettled([Promise.resolve(1), Promise.reject(new Error("x"))]);', ''),
        line('  console.log(r.map((x) => x.status));', ''),
        line('}', ''),
        line('main();', '', ('What shows?', ["`[ 'fulfilled', 'rejected' ]`", 'A crash'], 0, '')),
    ], output="[ 'fulfilled', 'rejected' ]"),
    quiz(
        ('What order are Promise.all results in?', ['Finish order', 'Input order'], 1, ''),
        ('If one promise rejects, Promise.all...', ['ignores it', 'rejects'], 1, ''),
    ),
    typealong('Ping every region', '''
        ```
        [ 'us 20ms', 'eu 90ms', 'jp 150ms' ]
        true
        ```
    ''', ['js.promise-all', 'js.async', 'js.map-filter', 'js.object', 'js.arrow', 'js.const', 'js.template', 'js.log'], [
        walk('Define `sleep` and `async function ping(r)` that waits 100 ms and returns `` `${r} ${ms}ms` `` with ms from `{ us: 20, eu: 90, jp: 150 }`', '', '',
             SLEEP + '\nasync function ping(r) {\n  await sleep(100);\n  const ms = { us: 20, eu: 90, jp: 150 }[r];\n  return `${r} ${ms}ms`;\n}', '',
             [pattern('ping', r'async\s+function\s+ping\s*\(\s*r\s*\)', 'Define `ping`.')]),
        walk('In `main`, time `Promise.all` over `["us", "eu", "jp"].map(ping)`; log results and whether it took under 250 ms; call it', '', '',
             'async function main() {\n  const t = Date.now();\n  const out = await Promise.all(["us", "eu", "jp"].map(ping));\n  console.log(out);\n  console.log(Date.now() - t < 250);\n}\nmain();', '',
             [out('pings', "[ 'us 20ms', 'eu 90ms', 'jp 150ms' ]\ntrue")]),
    ]),
    assignment('Parallel doubles', '''
        Define `sleep` and `async function double(n)` (wait 20 ms, return `n * 2`). In `main`, log `await Promise.all([1, 2, 3].map(double))`. Call it.
    ''', ['Shows `[ 2, 4, 6 ]`', 'Uses Promise.all'],
        SLEEP + '\nasync function double(n) {\n  await sleep(20);\n  return n * 2;\n}\nasync function main() {\n  console.log(await Promise.all([1, 2, 3].map(double)));\n}\nmain();',
        ['js.promise-all', 'js.async', 'js.map-filter', 'js.const', 'js.log'],
        [out('Shows `[ 2, 4, 6 ]`', '[ 2, 4, 6 ]'), pattern('Uses Promise.all', r'Promise\.all\(', 'Use `Promise.all`.')], ['`.map(double)` makes the promises.']),
], [('Sequential vs parallel awaits?', 'await one by one = sequential; Promise.all = parallel.')])
