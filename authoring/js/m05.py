# JavaScript Module 5: collections.
MOD[0] = 'js-m05'

CONCEPTS.update({
    'js.array': 'arrays: [a, b, c]',
    'js.array-change': 'push, pop, length and index',
    'js.for-of': 'for...of loops',
    'js.map-filter': 'map and filter',
    'js.reduce': 'reduce, find, some, every',
    'js.sort': 'sorting arrays',
    'js.map-set': 'Map and Set',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Arrays', 15, ['js.array'], [
    teach('Lists of values', '''
        An **array** holds values in order:

        ```js
        const cars = ["RX-7", "Supra", "GT-R"];
        console.log(cars[0]);   // RX-7
        ```

        Positions (**indexes**) start at 0. `cars.length` is how many items there are; `cars[cars.length - 1]` is the last.
    '''),
    read('Indexes', [
        line('const cars = ["RX-7", "Supra", "GT-R"];', ''),
        line('console.log(cars[1]);', ''),
        line('console.log(cars.length);', ''),
        line('console.log(cars[cars.length - 1]);', '', ('What shows last?', ['`GT-R`', '`undefined`'], 0, '')),
    ], output='Supra\n3\nGT-R'),
    teach('.at() and out of range', '''
        `cars.at(-1)` also gets the last item (negative counts from the end).

        Reading an index that doesn't exist gives `undefined`, not an error, so bugs can hide. Check `length` when it matters.
    '''),
    read('at and missing', [
        line('const laps = [58, 61, 57];', ''),
        line('console.log(laps.at(-1));', ''),
        line('console.log(laps[9]);', '', ('What shows?', ['`undefined`', 'An error'], 0, '')),
    ], output='57\nundefined'),
    quiz(
        ('First index?', ['0', '1'], 0, ''),
        ('`[4, 5, 6].length` is...', ['`2`', '`3`'], 1, ''),
    ),
    typealong('Podium', '''
        ```
        Ava
        Jonathan
        3
        ```
    ''', ['js.array', 'js.const', 'js.log', 'js.string'], [
        walk('Store `["Ava", "Matthew", "Jonathan"]` in `finish`', '', '', 'const finish = ["Ava", "Matthew", "Jonathan"];', '',
             [probe('finish', 'finish', '["Ava","Matthew","Jonathan"]', 'Create the array.')]),
        walk('Log the first item, the last item (`.at(-1)`), and the length', '', '', 'console.log(finish[0]);\nconsole.log(finish.at(-1));\nconsole.log(finish.length);', '',
             [out('all', 'Ava\nJonathan\n3')]),
    ]),
    assignment('Medals', '''
        Store `["Gold", "Silver", "Bronze"]` in `medals`. Log index 1, then the last item, then the length.
    ''', ['Shows `Silver`, `Bronze`, `3`'],
        'const medals = ["Gold", "Silver", "Bronze"];\nconsole.log(medals[1]);\nconsole.log(medals.at(-1));\nconsole.log(medals.length);', ['js.array', 'js.const', 'js.log', 'js.string'],
        [out('Shows `Silver`, `Bronze`, `3`', 'Silver\nBronze\n3')], ['Index 1 is the second item.']),
], [('How do you get the last item?', '`arr.at(-1)` or `arr[arr.length - 1]`.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Changing arrays', 12, ['js.array-change'], [
    teach('push and pop', '''
        - `arr.push(x)` adds to the end.
        - `arr.pop()` removes and returns the last item.
        - `arr[i] = x` replaces an item.

        These work on `const` arrays too: `const` stops replacing the array, not changing its contents.
    '''),
    read('push and replace', [
        line('const build = [];', ''),
        line('build.push("turbo");', ''),
        line('build.push("coilovers");', ''),
        line('build[0] = "big turbo";', ''),
        line('console.log(build);', '', ('What shows?', ["`[ 'big turbo', 'coilovers' ]`", "`[ 'turbo' ]`"], 0, '')),
    ], output="[ 'big turbo', 'coilovers' ]"),
    teach('includes and indexOf', '''
        `arr.includes(x)` → true/false. `arr.indexOf(x)` → the index, or `-1` if absent.

        `arr.join(", ")` joins items into one string.
    '''),
    read('Searching', [
        line('const garage = ["RX-7", "S13"];', ''),
        line('console.log(garage.includes("S13"), garage.indexOf("AE86"));', '', ('What shows?', ['`true -1`', '`true 1`'], 0, '')),
        line('console.log(garage.join(" | "));', ''),
    ], output='true -1\nRX-7 | S13'),
    quiz(
        ('What does `pop()` return?', ['Nothing', 'The removed last item'], 1, ''),
        ('`indexOf` of a missing item?', ['`-1`', '`undefined`'], 0, ''),
    ),
    typealong('Parts list', '''
        ```
        oil, air filter, wipers
        true
        ```
    ''', ['js.array-change', 'js.array', 'js.const', 'js.log', 'js.string'], [
        walk('Create empty `items`; push `"oil"`, `"filter"`, `"wipers"`; replace index 1 with `"air filter"`', '', '',
             'const items = [];\nitems.push("oil");\nitems.push("filter");\nitems.push("wipers");\nitems[1] = "air filter";', '',
             [probe('items', 'items', '["oil","air filter","wipers"]', 'Push and replace as described.')]),
        walk('Log `items.join(", ")` and whether it includes `"oil"`', '', '', 'console.log(items.join(", "));\nconsole.log(items.includes("oil"));', '',
             [out('both', 'oil, air filter, wipers\ntrue')]),
    ]),
    assignment('Guest list', '''
        Create empty `guests`, push `"Ava"` and `"Sam"`, then `pop()` once. Log `guests.join(", ")`, then `guests.includes("Sam")`.
    ''', ['Shows `Ava` then `false`'],
        'const guests = [];\nguests.push("Ava");\nguests.push("Sam");\nguests.pop();\nconsole.log(guests.join(", "));\nconsole.log(guests.includes("Sam"));',
        ['js.array-change', 'js.array', 'js.const', 'js.log', 'js.string'],
        [out('Shows `Ava` then `false`', 'Ava\nfalse')], ['pop removes the last item.']),
], [('push vs pop?', 'push adds to the end; pop removes from the end.')])

# ---------------------------------------------------------------- 3
lesson(3, 'for...of', 12, ['js.for-of'], [
    teach('Looping over items', '''
        ```js
        for (const car of cars) {
          console.log(car);
        }
        ```

        `for...of` gives each **item** in turn, with no index bookkeeping. (Don't confuse with `for...in`, which gives keys/indexes as strings.)
    '''),
    read('Items', [
        line('const cars = ["RX-7", "Supra"];', ''),
        line('for (const car of cars) {', ''),
        line('  console.log(car);', ''),
        line('}', '', ('What shows?', ['The two names', '`0` and `1`'], 0, '')),
    ], output='RX-7\nSupra'),
    teach('Totals and index', '''
        Sum with a `let total = 0` outside the loop. Need the index too? Use `entries()`:

        ```js
        for (const [i, t] of laps.entries()) { ... }
        ```
    '''),
    read('Sum', [
        line('const times = [60, 58, 62];', ''),
        line('let total = 0;', ''),
        line('for (const t of times) {', ''),
        line('  total += t;', ''),
        line('}', ''),
        line('console.log(total);', '', ('What shows?', ['`180`', '`62`'], 0, '')),
    ], output='180'),
    quiz(
        ('`for (const x of [5, 6])` gives x = ...', ['5 then 6', '0 then 1'], 0, ''),
        ('Why is `total` a `let`?', ['Style', 'It changes each round'], 1, ''),
    ),
    typealong('Total spend', '''
        ```
        250
        900
        120
        1270
        ```
    ''', ['js.for-of', 'js.array', 'js.let', 'js.const', 'js.log', 'js.math'], [
        walk('Store `[250, 900, 120]` in `prices`; `let total = 0;`', '', '', 'const prices = [250, 900, 120];\nlet total = 0;', '', [probe('total', 'total', '0', 'Set up both.')]),
        walk('Loop over `prices`: log each and add it to `total`', '', '', 'for (const price of prices) {\n  console.log(price);\n  total += price;\n}', '', [out('each', '250\n900\n120')]),
        walk('After the loop, log `total`', '', '', 'console.log(total);', '', [out('all', '250\n900\n120\n1270')]),
    ]),
    assignment('Points', '''
        Store `[10, 25, 5]` in `points`. With `for...of`, log each and sum them; then log the total.
    ''', ['Shows 10, 25, 5, 40'],
        'const points = [10, 25, 5];\nlet total = 0;\nfor (const p of points) {\n  console.log(p);\n  total += p;\n}\nconsole.log(total);',
        ['js.for-of', 'js.array', 'js.let', 'js.const', 'js.log', 'js.math'],
        [out('Shows 10, 25, 5, 40', '10\n25\n5\n40')], ['Same shape as the walkthrough.']),
], [('for...of vs for...in?', 'of: items. in: keys.')])

# ---------------------------------------------------------------- 4
lesson(4, 'map and filter', 15, ['js.map-filter'], [
    teach('Transform every item', '''
        `arr.map(f)` makes a **new** array with `f` applied to each item:

        ```js
        const doubled = [1, 2, 3].map((n) => n * 2);   // [2, 4, 6]
        ```

        The original is unchanged.
    '''),
    read('map', [
        line('const hp = [255, 320, 200];', ''),
        line('const tuned = hp.map((h) => h + 50);', ''),
        line('console.log(tuned);', '', ('What shows?', ['`[ 305, 370, 250 ]`', '`[ 255, 320, 200 ]`'], 0, '')),
    ], output='[ 305, 370, 250 ]'),
    teach('Keep some items', '''
        `arr.filter(f)` keeps items where `f` returns true:

        ```js
        const fast = speeds.filter((s) => s > 70);
        ```

        Chain them: `arr.filter(...).map(...)`.
    '''),
    read('filter then map', [
        line('const speeds = [45, 80, 120, 60];', ''),
        line('console.log(speeds.filter((s) => s > 70).map((s) => s / 10));', '', ('What shows?', ['`[ 8, 12 ]`', '`[ 80, 120 ]`'], 0, '')),
    ], output='[ 8, 12 ]'),
    quiz(
        ('What does `map` return?', ['The original array', 'A new array'], 1, ''),
        ('`[1, 5, 9].filter(x => x > 3)` is...', ['`[ 5, 9 ]`', '`[ 1 ]`'], 0, ''),
    ),
    typealong('Tuning numbers', '''
        ```
        [ 305, 370, 250 ]
        [ 305, 370 ]
        ```
    ''', ['js.map-filter', 'js.arrow', 'js.array', 'js.const', 'js.log'], [
        walk('Store `[255, 320, 200]` in `hp`; make `tuned` with `map` adding 50; log it', '', '', 'const hp = [255, 320, 200];\nconst tuned = hp.map((h) => h + 50);\nconsole.log(tuned);', '',
             [out('tuned', '[ 305, 370, 250 ]')]),
        walk('Make `big` with `filter` keeping values over 300; log it', '', '', 'const big = tuned.filter((t) => t > 300);\nconsole.log(big);', '',
             [out('both', '[ 305, 370, 250 ]\n[ 305, 370 ]')]),
    ]),
    assignment('Squares and big ones', '''
        Store `[1, 2, 3, 4]` in `nums`. Make `squares` with `map` (`n * n`) and log it; make `big` with `filter` (over 5) and log it.
    ''', ['Shows `[ 1, 4, 9, 16 ]` then `[ 9, 16 ]`', 'Uses map and filter'],
        'const nums = [1, 2, 3, 4];\nconst squares = nums.map((n) => n * n);\nconsole.log(squares);\nconst big = squares.filter((s) => s > 5);\nconsole.log(big);',
        ['js.map-filter', 'js.arrow', 'js.array', 'js.const', 'js.log'],
        [out('Shows `[ 1, 4, 9, 16 ]` then `[ 9, 16 ]`', '[ 1, 4, 9, 16 ]\n[ 9, 16 ]'), pattern('Uses map and filter', r'\.map\([\s\S]*\.filter\(', 'Use `.map` then `.filter`.')],
        ['Same shape as the walkthrough.']),
], [('map vs filter?', 'map transforms every item; filter keeps some.')])

# ---------------------------------------------------------------- 5
lesson(5, 'reduce, find, some, every', 15, ['js.reduce'], [
    teach('Boil an array down', '''
        `reduce` combines all items into one value:

        ```js
        const total = [60, 58, 62].reduce((sum, t) => sum + t, 0);
        ```

        The callback gets the running result and the next item; `0` is the starting value.
    '''),
    read('reduce', [
        line('const laps = [60, 58, 62];', ''),
        line('console.log(laps.reduce((sum, t) => sum + t, 0));', ''),
        line('console.log(laps.reduce((best, t) => Math.min(best, t), Infinity));', '`Infinity` is larger than any number.', ('What shows?', ['`58`', '`180`'], 0, '')),
    ], output='180\n58'),
    teach('Questions about arrays', '''
        - `find(f)`: first item where f is true (or `undefined`).
        - `some(f)`: true if **any** item passes.
        - `every(f)`: true if **all** pass.
    '''),
    read('find, some, every', [
        line('const temps = [85, 92, 112];', ''),
        line('console.log(temps.find((t) => t > 90));', ''),
        line('console.log(temps.some((t) => t > 110), temps.every((t) => t > 90));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='92\ntrue false'),
    quiz(
        ('What does `reduce`\'s second argument set?', ['The starting value', 'The array length'], 0, ''),
        ('`[1, 2].every(x => x > 0)`?', ['`true`', '`false`'], 0, ''),
    ),
    typealong('Session stats', '''
        ```
        239
        57
        true
        ```
    ''', ['js.reduce', 'js.arrow', 'js.array', 'js.const', 'js.log'], [
        walk('Store `[61, 57, 60, 61]` in `laps`; log the total with `reduce`', '', '', 'const laps = [61, 57, 60, 61];\nconsole.log(laps.reduce((sum, t) => sum + t, 0));', '', [out('total', '239')]),
        walk('Log the fastest lap with `reduce` and `Math.min`', '', '', 'console.log(laps.reduce((best, t) => Math.min(best, t), Infinity));', '', [out('best', '239\n57')]),
        walk('Log whether `some` lap was under 58', '', '', 'console.log(laps.some((t) => t < 58));', '', [out('all', '239\n57\ntrue')]),
    ]),
    assignment('Temps', '''
        Store `[70, 85, 99]` in `temps`. Log the sum (reduce), then whether `every` temp is under 100.
    ''', ['Shows `254` then `true`'],
        'const temps = [70, 85, 99];\nconsole.log(temps.reduce((sum, t) => sum + t, 0));\nconsole.log(temps.every((t) => t < 100));',
        ['js.reduce', 'js.arrow', 'js.array', 'js.const', 'js.log'],
        [out('Shows `254` then `true`', '254\ntrue')], ['reduce with 0 to start.']),
], [('What does reduce do?', 'Combines all items into one value.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Sorting', 12, ['js.sort'], [
    teach('sort needs a compare function', '''
        `arr.sort()` sorts **as text** by default, so `[10, 9, 1]` becomes `[1, 10, 9]`. For numbers, pass a compare function:

        ```js
        nums.sort((a, b) => a - b);   // ascending
        nums.sort((a, b) => b - a);   // descending
        ```

        `sort` changes the array in place. `toSorted` returns a sorted copy.
    '''),
    read('The text-sort trap', [
        line('const n = [10, 9, 1];', ''),
        line('console.log([...n].sort());', '`[...n]` copies the array first.'),
        line('console.log(n.toSorted((a, b) => a - b));', '', ('What shows?', ['`[ 1, 9, 10 ]`', '`[ 1, 10, 9 ]`'], 0, '')),
    ], output='[ 1, 10, 9 ]\n[ 1, 9, 10 ]'),
    teach('Sorting objects', '''
        Compare a property:

        ```js
        results.toSorted((a, b) => a.secs - b.secs);
        ```

        For text, use `a.name.localeCompare(b.name)`.
    '''),
    read('By property', [
        line('const r = [{ d: "Ava", s: 61 }, { d: "Sam", s: 58 }];', ''),
        line('console.log(r.toSorted((a, b) => a.s - b.s)[0].d);', '', ('What shows?', ['`Sam`', '`Ava`'], 0, '')),
    ], output='Sam'),
    quiz(
        ('Default `sort()` compares as...', ['numbers', 'text'], 1, ''),
        ('Which sorts numbers descending?', ['`(a, b) => a - b`', '`(a, b) => b - a`'], 1, ''),
    ),
    typealong('Leaderboard', '''
        ```
        Sam 58
        Ava 61
        Lee 63
        ```
    ''', ['js.sort', 'js.for-of', 'js.object', 'js.arrow', 'js.array', 'js.const', 'js.template', 'js.log'], [
        walk('Store `[{ name: "Ava", secs: 61 }, { name: "Lee", secs: 63 }, { name: "Sam", secs: 58 }]` in `results`', '', '',
             'const results = [{ name: "Ava", secs: 61 }, { name: "Lee", secs: 63 }, { name: "Sam", secs: 58 }];', '', [probe('results', 'results.length', '3', 'Create the array.')]),
        walk('Make `ranked` with `toSorted` by `secs`; log each as `name secs`', '', '', 'const ranked = results.toSorted((a, b) => a.secs - b.secs);\nfor (const r of ranked) {\n  console.log(`${r.name} ${r.secs}`);\n}', '',
             [out('ranked', 'Sam 58\nAva 61\nLee 63')]),
    ]),
    assignment('Cheapest first', '''
        Store `[{ part: "turbo", price: 900 }, { part: "seat", price: 300 }, { part: "wheels", price: 700 }]` in `parts`. Sort a copy by price and log each `part price`.
    ''', ['Shows `seat 300`, `wheels 700`, `turbo 900`'],
        'const parts = [{ part: "turbo", price: 900 }, { part: "seat", price: 300 }, { part: "wheels", price: 700 }];\nconst sorted = parts.toSorted((a, b) => a.price - b.price);\nfor (const p of sorted) {\n  console.log(`${p.part} ${p.price}`);\n}',
        ['js.sort', 'js.for-of', 'js.object', 'js.arrow', 'js.array', 'js.const', 'js.template', 'js.log'],
        [out('Shows `seat 300`, `wheels 700`, `turbo 900`', 'seat 300\nwheels 700\nturbo 900')], ['`(a, b) => a.price - b.price`']),
], [('How do you sort numbers correctly?', 'Pass `(a, b) => a - b`.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Map and Set', 15, ['js.map-set'], [
    teach('Set: unique values', '''
        A `Set` stores each value once:

        ```js
        const tags = new Set(["jdm", "rotary", "jdm"]);
        tags.size;          // 2
        tags.has("jdm");    // true
        ```

        `[...new Set(arr)]` is the classic way to remove duplicates from an array.
    '''),
    read('Deduplicate', [
        line('const log = ["Ava", "Sam", "Ava", "Lee"];', ''),
        line('const unique = new Set(log);', ''),
        line('console.log(unique.size, [...unique]);', '', ('What size?', ['`3`', '`4`'], 0, '')),
    ], output="3 [ 'Ava', 'Sam', 'Lee' ]"),
    teach('Map: key → value, any key type', '''
        A `Map` is like an object made for lookups: keys can be any type, it keeps insertion order, and `size` is built in.

        ```js
        const stock = new Map();
        stock.set("turbo", 2);
        stock.get("turbo");   // 2
        ```
    '''),
    read('Counting with a Map', [
        line('const counts = new Map();', ''),
        line('for (const w of ["rx7", "s13", "rx7"]) {', ''),
        line('  counts.set(w, (counts.get(w) ?? 0) + 1);', '`??` uses the right side when the left is undefined/null.'),
        line('}', ''),
        line('console.log(counts.get("rx7"), counts.size);', '', ('What shows?', ['`2 2`', '`1 3`'], 0, '')),
    ], output='2 2'),
    quiz(
        ('`new Set([1, 1, 2]).size`?', ['`2`', '`3`'], 0, ''),
        ('How do you read a Map value?', ['`m.key`', '`m.get(key)`'], 1, ''),
    ),
    typealong('Visit counter', '''
        ```
        3
        Ava 2
        Sam 1
        Lee 1
        ```
    ''', ['js.map-set', 'js.for-of', 'js.array', 'js.const', 'js.template', 'js.log'], [
        walk('Store `["Ava", "Sam", "Ava", "Lee"]` in `visits`; log the number of unique visitors with a Set', '', '', 'const visits = ["Ava", "Sam", "Ava", "Lee"];\nconsole.log(new Set(visits).size);', '',
             [out('unique', '3')]),
        walk('Count visits per person in a Map `counts` with `get`/`set` and `??`', '', '', 'const counts = new Map();\nfor (const v of visits) {\n  counts.set(v, (counts.get(v) ?? 0) + 1);\n}', '',
             [probe('counts', '[...counts]', '[["Ava",2],["Sam",1],["Lee",1]]', 'Fill the Map.')]),
        walk('Log each `name count` with `for (const [name, n] of counts)`', '', '', 'for (const [name, n] of counts) {\n  console.log(`${name} ${n}`);\n}', '',
             [out('all', '3\nAva 2\nSam 1\nLee 1')]),
    ]),
    assignment('Word counts', '''
        Store `["turbo", "seat", "turbo"]` in `words`. Log the unique count with a Set, then count each word with a Map and log `word count` lines.
    ''', ['Shows `2`, `turbo 2`, `seat 1`'],
        'const words = ["turbo", "seat", "turbo"];\nconsole.log(new Set(words).size);\nconst counts = new Map();\nfor (const w of words) {\n  counts.set(w, (counts.get(w) ?? 0) + 1);\n}\nfor (const [word, n] of counts) {\n  console.log(`${word} ${n}`);\n}',
        ['js.map-set', 'js.for-of', 'js.array', 'js.const', 'js.template', 'js.log'],
        [out('Shows `2`, `turbo 2`, `seat 1`', '2\nturbo 2\nseat 1')], ['Same shape as the visit counter.']),
], [('When use a Set?', 'When you need unique values or fast membership checks.')])
