# JavaScript Module 17: performance.
MOD[0] = 'js-m17'

CONCEPTS.update({
    'js.perf-measure': 'measuring with performance.now',
    'js.debounce': 'debounce and throttle',
    'js.memo': 'memoization',
    'js.leaks': 'memory leaks and cleanup',
    'js.lazy': 'loading less: lazy loading and bundles',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Measuring', 12, ['js.perf-measure'], [
    teach('Measure first', '''
        `performance.now()` gives a high-precision time in milliseconds:

        ```js
        const t0 = performance.now();
        work();
        console.log(performance.now() - t0, "ms");
        ```

        In browsers, the **Performance** tab of DevTools records exactly where time goes. Guessing is usually wrong; measure.
    '''),
    read('Comparing two approaches', [
        line('const t0 = performance.now();', ''),
        line('let s = ""; for (let i = 0; i < 20000; i++) s += i;', ''),
        line('const t1 = performance.now();', ''),
        line('const s2 = Array.from({ length: 20000 }, (_, i) => i).join("");', ''),
        line('const t2 = performance.now();', ''),
        line('console.log(s === s2, t1 - t0 >= 0 && t2 - t1 >= 0);', 'Which wins varies by engine; we only check both ran.', ('Same result?', ['Yes', 'No'], 0, '')),
    ], output='true true'),
    teach('Big-O still matters', '''
        `arr.includes(x)` is O(n): it scans. `set.has(x)` is O(1). Inside a loop, that's the difference between instant and frozen. Pick the right data structure first.
    '''),
    read('Set vs array lookups', [
        line('const items = Array.from({ length: 50000 }, (_, i) => i);', ''),
        line('const set = new Set(items);', ''),
        line('let t = performance.now(); for (let i = 0; i < 2000; i++) items.includes(49999); const tArr = performance.now() - t;', ''),
        line('t = performance.now(); for (let i = 0; i < 2000; i++) set.has(49999); const tSet = performance.now() - t;', ''),
        line('console.log(tSet < tArr);', '', ('What shows?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    quiz(
        ('Which is O(1) membership?', ['`array.includes`', '`set.has`'], 1, ''),
        ('First step in optimising?', ['Rewrite everything', 'Measure'], 1, ''),
    ),
    typealong('Benchmark helper', '''
        ```
        same result true
        both measured true
        ```
    ''', ['js.perf-measure', 'js.function', 'js.reduce', 'js.for', 'js.const', 'js.template', 'js.log'], [
        walk('Write `bench(fn)` returning `{ result, ms }` using `performance.now()`', '', '',
             'function bench(fn) {\n  const t0 = performance.now();\n  const result = fn();\n  return { result, ms: performance.now() - t0 };\n}', '',
             [probe('bench', 'bench(() => 5).result', '5', 'Write bench.')]),
        walk('Bench a `for` loop sum and a `reduce` sum of 0..99999; log whether results match and both times are non-negative', '', '',
             'const nums = Array.from({ length: 100000 }, (_, i) => i);\nconst a = bench(() => { let s = 0; for (let i = 0; i < nums.length; i++) s += nums[i]; return s; });\nconst b = bench(() => nums.reduce((x, y) => x + y, 0));\nconsole.log(`same result ${a.result === b.result}`);\nconsole.log(`both measured ${a.ms >= 0 && b.ms >= 0}`);', '',
             [out('bench', 'same result true\nboth measured true')]),
    ]),
    assignment('Time a sort', '''
        With the same `bench`, time sorting a copy of `[5, 3, 9, 1]` numerically. Log the sorted result, then whether `ms >= 0`.
    ''', ['Shows `[ 1, 3, 5, 9 ]` then `true`'],
        'function bench(fn) {\n  const t0 = performance.now();\n  const result = fn();\n  return { result, ms: performance.now() - t0 };\n}\nconst r = bench(() => [5, 3, 9, 1].toSorted((a, b) => a - b));\nconsole.log(r.result);\nconsole.log(r.ms >= 0);',
        ['js.perf-measure', 'js.function', 'js.const', 'js.log'], [out('Shows `[ 1, 3, 5, 9 ]` then `true`', '[ 1, 3, 5, 9 ]\ntrue')], ['Reuse bench.']),
], [('What gives high-precision timings?', 'performance.now().')])

# ---------------------------------------------------------------- 2
lesson(2, 'Debounce and throttle', 15, ['js.debounce'], [
    teach('Too many events', '''
        Typing, scrolling and resizing fire **dozens** of events per second. Running a search on every keystroke wastes work.

        - **Debounce**: wait until events stop for N ms, then run once (search-as-you-type).
        - **Throttle**: run at most once every N ms (scroll handlers).
    '''),
    read('Debounce', [
        line('function debounce(fn, ms) {', ''),
        line('  let timer;', ''),
        line('  return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), ms); };', 'Each call cancels the previous timer.'),
        line('}', ''),
        line('const search = debounce((q) => console.log("search " + q), 20);', ''),
        line('search("r"); search("rx"); search("rx7");', 'Three fast calls.'),
        line('', '', ('How many searches run?', ['1', '3'], 0, 'Only the last, after typing stops.')),
    ], output='search rx7'),
    teach('Throttle', '''
        ```js
        function throttle(fn, ms) {
          let last = 0;
          return (...args) => {
            const now = Date.now();
            if (now - last >= ms) { last = now; fn(...args); }
          };
        }
        ```

        Calls in between are dropped.
    '''),
    read('Throttle drops calls', [
        line('function throttle(fn, ms) { let last = -Infinity; return (...a) => { const now = Date.now(); if (now - last >= ms) { last = now; fn(...a); } }; }', ''),
        line('let runs = 0;', ''),
        line('const onScroll = throttle(() => runs++, 1000);', ''),
        line('for (let i = 0; i < 50; i++) onScroll();', '50 calls within one second.'),
        line('console.log(runs);', '', ('What shows?', ['`1`', '`50`'], 0, '')),
    ], output='1'),
    quiz(
        ('Search-as-you-type should use...', ['throttle', 'debounce'], 1, ''),
        ('Throttle guarantees...', ['at most one run per interval', 'exactly one run total'], 0, ''),
    ),
    typealong('Search box', '''
        ```
        searching "rx7"
        searching "s13"
        2 searches
        ```
    ''', ['js.debounce', 'js.closure', 'js.event-loop', 'js.function', 'js.let', 'js.template', 'js.log'], [
        walk('Write `debounce(fn, ms)` as in the read-along; `let count = 0`; make `search = debounce((q) => { count++; console.log(...) }, 20)`', '', '',
             'function debounce(fn, ms) {\n  let timer;\n  return (...args) => {\n    clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), ms);\n  };\n}\nlet count = 0;\nconst search = debounce((q) => {\n  count++;\n  console.log(`searching "${q}"`);\n}, 20);', '',
             [pattern('debounce', r'clearTimeout\(\s*timer\s*\)', 'Cancel the previous timer.')]),
        walk('Type `r`, `rx`, `rx7` quickly; after 50 ms type `s`, `s13`; after another 50 ms log the count', '', '',
             'search("r");\nsearch("rx");\nsearch("rx7");\nsetTimeout(() => {\n  search("s");\n  search("s13");\n}, 50);\nsetTimeout(() => console.log(`${count} searches`), 120);', '',
             [out('debounced', 'searching "rx7"\nsearching "s13"\n2 searches')]),
    ]),
    assignment('Save after typing stops', '''
        Using `debounce` (30 ms), make `save` that logs `` `saved: ${text}` ``. Call it with `"d"`, `"dr"`, `"draft"` immediately one after another.
    ''', ['Shows `saved: draft`'],
        'function debounce(fn, ms) {\n  let timer;\n  return (...args) => {\n    clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), ms);\n  };\n}\nconst save = debounce((text) => console.log(`saved: ${text}`), 30);\nsave("d");\nsave("dr");\nsave("draft");',
        ['js.debounce', 'js.closure', 'js.function', 'js.template', 'js.log'], [out('Shows `saved: draft`', 'saved: draft')], ['Only the last call survives.']),
], [('Debounce vs throttle?', 'Debounce waits for quiet; throttle limits the rate.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Memoization', 12, ['js.memo'], [
    teach('Cache pure results', '''
        If a function always returns the same output for the same input (a **pure** function), remember its answers:

        ```js
        function memo(fn) {
          const cache = new Map();
          return (n) => {
            if (!cache.has(n)) cache.set(n, fn(n));
            return cache.get(n);
          };
        }
        ```

        React's `useMemo` and `memo` apply the same idea to rendering.
    '''),
    read('Counting real work', [
        line('let calls = 0;', ''),
        line('const slowSquare = (n) => { calls++; return n * n; };', ''),
        line('const cache = new Map();', ''),
        line('const fast = (n) => { if (!cache.has(n)) cache.set(n, slowSquare(n)); return cache.get(n); };', ''),
        line('fast(9); fast(9); fast(9);', ''),
        line('console.log(calls);', '', ('What shows?', ['`1`', '`3`'], 0, '')),
    ], output='1'),
    teach('Only for pure functions', '''
        Don't memoize anything that depends on time, randomness, or changing data: you'd serve stale answers. And caches grow: bound them, or clear them when data changes.
    '''),
    read('Fibonacci with a cache', [
        line('const memoFib = (() => { const c = new Map(); const f = (n) => n < 2 ? n : (c.get(n) ?? (c.set(n, f(n - 1) + f(n - 2)), c.get(n))); return f; })();', 'A compact memoized fib (the comma runs both parts).'),
        line('console.log(memoFib(50));', 'Instant; the plain recursive version would take minutes.', ('What shows?', ['`12586269025`', 'It hangs'], 0, '')),
    ], output='12586269025'),
    quiz(
        ('Which functions are safe to memoize?', ['Pure ones', 'Any'], 0, ''),
        ('What does the cache store?', ['Inputs only', 'Input → result pairs'], 1, ''),
    ),
    typealong('Memoized gear ratio', '''
        ```
        3.0
        1 real calculation
        ```
    ''', ['js.memo', 'js.closure', 'js.map-set', 'js.function', 'js.let', 'js.template', 'js.log'], [
        walk('Write `memo(fn)` keyed by `JSON.stringify(args)` so it works with several arguments', '', '',
             'function memo(fn) {\n  const cache = new Map();\n  return (...args) => {\n    const key = JSON.stringify(args);\n    if (!cache.has(key)) cache.set(key, fn(...args));\n    return cache.get(key);\n  };\n}', '',
             [probe('memo', 'memo((a, b) => a + b)(2, 3)', '5', 'Write memo.')]),
        walk('Count calls of `ratio(rpm, kmh) => (rpm / kmh / 10).toFixed(1)`; call the memoized version 4 times with `6000, 200`; log the result and the count', '', '',
             'let real = 0;\nconst ratio = memo((rpm, kmh) => {\n  real++;\n  return (rpm / kmh / 10).toFixed(1);\n});\nfor (let i = 0; i < 3; i++) ratio(6000, 200);\nconsole.log(ratio(6000, 200));\nconsole.log(`${real} real calculation`);', '',
             [out('memo', '3.0\n1 real calculation')]),
    ]),
    assignment('Cached squares', '''
        Using the same `memo`, wrap `sq(n) => { calls++; return n * n; }`. Call it with 9, 9, 9, 4 and log `calls`.
    ''', ['Shows `2`'],
        'function memo(fn) {\n  const cache = new Map();\n  return (...args) => {\n    const key = JSON.stringify(args);\n    if (!cache.has(key)) cache.set(key, fn(...args));\n    return cache.get(key);\n  };\n}\nlet calls = 0;\nconst sq = memo((n) => {\n  calls++;\n  return n * n;\n});\nsq(9);\nsq(9);\nsq(9);\nsq(4);\nconsole.log(calls);',
        ['js.memo', 'js.closure', 'js.map-set', 'js.function', 'js.let', 'js.log'], [out('Shows `2`', '2')], ['Two distinct inputs.']),
], [('What is memoization?', 'Caching results of a pure function by its inputs.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Memory leaks', 15, ['js.leaks'], [
    teach('Things that never get freed', '''
        JavaScript frees memory nobody references. Leaks happen when something keeps a reference forever:

        - Event listeners never removed.
        - Timers (`setInterval`) never cleared.
        - Caches/arrays that only grow.

        Single-page apps run for hours, so small leaks add up.
    '''),
    read('Removing listeners', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const window = new JSDOM("").window;', ''),
        line('let hits = 0;', ''),
        line('const onResize = () => hits++;', 'Keep a reference so you can remove it.'),
        line('window.addEventListener("resize", onResize);', ''),
        line('window.dispatchEvent(new window.Event("resize"));', ''),
        line('window.removeEventListener("resize", onResize);', 'Cleanup.'),
        line('window.dispatchEvent(new window.Event("resize"));', ''),
        line('console.log(hits);', '', ('What shows?', ['`1`', '`2`'], 0, '')),
    ], output='1'),
    teach('AbortController and WeakMap', '''
        `AbortController` removes many listeners at once:

        ```js
        const ac = new AbortController();
        el.addEventListener("click", f, { signal: ac.signal });
        ac.abort();   // all listeners with that signal are removed
        ```

        `WeakMap` keys don't keep objects alive: perfect for per-element data.
    '''),
    read('Clearing intervals', [
        line('let ticks = 0;', ''),
        line('const id = setInterval(() => { ticks++; if (ticks === 3) { clearInterval(id); console.log("stopped at", ticks); } }, 5);', 'Without clearInterval this would run forever.'),
    ], output='stopped at 3'),
    quiz(
        ('Common leak in SPAs?', ['Listeners never removed', 'Using const'], 0, ''),
        ('What does `ac.abort()` do for listeners?', ['Nothing', 'Removes all listeners using that signal'], 1, ''),
    ),
    typealong('Mount and unmount', '''
        A widget adds listeners on mount and must remove them on unmount:

        ```
        clicks 1
        clicks 1
        ```
    ''', ['js.leaks', 'js.events', 'js.function', 'js.let', 'js.template', 'js.log'], [
        walk('Set up jsdom with a button; write `mount(button)` that creates an `AbortController` (in jsdom, `new window.AbortController()`), adds a click listener counting `clicks` with its signal, and returns an `unmount` function calling `abort()`', '', '',
             'const { JSDOM } = require("jsdom");\nconst window = new JSDOM(`<button>go</button>`).window;\nconst document = window.document;\nconst button = document.querySelector("button");\nlet clicks = 0;\nfunction mount(btn) {\n  const ac = new window.AbortController();\n  btn.addEventListener("click", () => clicks++, { signal: ac.signal });\n  return () => ac.abort();\n}', '',
             [pattern('mount', r'AbortController\(\s*\)[\s\S]*signal:\s*ac\.signal', 'Use an AbortController signal.')]),
        walk('Mount, click, log; unmount, click, log', '', '', 'const unmount = mount(button);\nbutton.click();\nconsole.log(`clicks ${clicks}`);\nunmount();\nbutton.click();\nconsole.log(`clicks ${clicks}`);', '',
             [out('cleanup', 'clicks 1\nclicks 1')]),
    ]),
    assignment('Polling with cleanup', '''
        Start a `setInterval` every 5 ms that increments `polls`; when `polls` reaches 4, clear it and log `` `polled ${polls} times` ``.
    ''', ['Shows `polled 4 times`'],
        'let polls = 0;\nconst id = setInterval(() => {\n  polls++;\n  if (polls === 4) {\n    clearInterval(id);\n    console.log(`polled ${polls} times`);\n  }\n}, 5);',
        ['js.leaks', 'js.event-loop', 'js.let', 'js.if', 'js.template', 'js.log'], [out('Shows `polled 4 times`', 'polled 4 times')], ['clearInterval with the saved id.']),
], [('How do you avoid listener leaks?', 'Remove them on unmount (removeEventListener or AbortController).')], ('jsdom',))

# ---------------------------------------------------------------- 5
lesson(5, 'Loading less', 12, ['js.lazy'], [
    teach('The fastest code is code not sent', '''
        Web performance is mostly about **what you ship**:

        - **Bundlers** (Vite, esbuild) combine and minify files.
        - **Code splitting** with `import()` loads features only when used.
        - **Tree shaking** drops unused exports.
        - **Lazy images**: `<img loading="lazy">` waits until they're near the screen.

        Check your bundle size; a few hundred KB of JS is a lot on phones.
    '''),
    read('Measuring payload', [
        line('const files = { "app.js": 180_000, "chart.js": 420_000, "styles.css": 30_000 };', 'Sizes in bytes.'),
        line('const kb = (b) => Math.round(b / 1024);', ''),
        line('console.log(kb(files["app.js"] + files["styles.css"]), kb(files["chart.js"]));', 'Ship the first two up front; load the chart lazily.', ('Initial KB if chart is lazy?', ['`205`', '`615`'], 0, '')),
    ], output='205 410'),
    teach('Prioritise what users see first', '''
        Load what's needed for the first screen; defer the rest. Measure with Lighthouse: **LCP** (largest content paint) under 2.5 s, **INP** (interaction delay) under 200 ms.
    '''),
    read('Deferring work', [
        line('const queue = [];', ''),
        line('const later = (f) => queue.push(f);', 'Collect non-urgent work.'),
        line('later(() => console.log("analytics")); console.log("render page");', ''),
        line('setTimeout(() => queue.forEach((f) => f()), 0);', 'Run it after the important work.', ('Order?', ['render page, analytics', 'analytics, render page'], 0, '')),
    ], output='render page\nanalytics'),
    quiz(
        ('What does code splitting do?', ['Deletes code', 'Loads parts only when needed'], 1, ''),
        ('`loading="lazy"` on images...', ['Loads them immediately', 'Waits until they are near the viewport'], 1, ''),
    ),
    typealong('Lazy feature', '''
        ```
        page ready
        loading charts...
        chart drawn
        ```
    ''', ['js.lazy', 'js.dynamic-import', 'js.esm', 'js.async', 'js.const', 'js.log'], [
        walk('Write `chart.mjs` exporting `draw = () => "chart drawn"`', '', '', 'import { writeFileSync } from "node:fs";\nwriteFileSync("chart.mjs", "export const draw = () => \\"chart drawn\\";\\n");', '',
             [pattern('written', r'writeFileSync\(\s*"chart\.mjs"', 'Write the module.'), runs()]),
        walk('Log `page ready`; then define `async function openCharts()` that logs `loading charts...`, dynamically imports `./chart.mjs`, and logs `draw()`; call it', '', '',
             'console.log("page ready");\nasync function openCharts() {\n  console.log("loading charts...");\n  const { draw } = await import("./chart.mjs");\n  console.log(draw());\n}\nawait openCharts();', '',
             [out('lazy', 'page ready\nloading charts...\nchart drawn')]),
    ]),
    assignment('Bundle budget', '''
        With `files = { "app.js": 150_000, "editor.js": 600_000 }` and a budget of 200 KB, log `` `initial ${kb} KB, within budget ${ok}` `` where only `app.js` loads initially (`kb = Math.round(bytes / 1024)`).
    ''', ['Shows `initial 146 KB, within budget true`'],
        'const files = { "app.js": 150_000, "editor.js": 600_000 };\nconst kb = Math.round(files["app.js"] / 1024);\nconst ok = kb <= 200;\nconsole.log(`initial ${kb} KB, within budget ${ok}`);',
        ['js.lazy', 'js.object', 'js.const', 'js.template', 'js.log'], [out('Shows `initial 146 KB, within budget true`', 'initial 146 KB, within budget true')], ['Divide by 1024 and round.']),
], [('Biggest web performance lever?', 'Ship less JavaScript up front.')])
