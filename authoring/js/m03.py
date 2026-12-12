# JavaScript Module 3: functions.
MOD[0] = 'js-m03'

CONCEPTS.update({
    'js.function': 'function declarations and calls',
    'js.return': 'parameters and return',
    'js.default': 'default parameters',
    'js.arrow': 'arrow functions',
    'js.scope': 'block scope',
    'js.closure': 'closures',
    'js.callback': 'higher-order functions and callbacks',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Your own function', 15, ['js.function'], [
    teach('Naming a block of code', '''
        A **function** is a named block you can run whenever you like:

        ```js
        function greet() {
          console.log("Hello");
        }
        greet();
        ```

        `function`, a name, `()`, then the body in braces. Defining doesn't run it; **calling** it with `greet()` does.
    '''),
    read('Define, then call twice', [
        line('function greet() {', 'Defines it.'),
        line('  console.log("Hello");', 'The body.'),
        line('}', ''),
        line('greet();', 'Runs the body.'),
        line('greet();', 'Runs it again.', ('How many Hellos?', ['1', '2'], 1, '')),
    ], output='Hello\nHello'),
    teach('Nothing happens until you call', '''
        A defined-but-never-called function does nothing. That's why a missing `()` is a classic bug: `greet` (no brackets) just *names* the function; `greet()` runs it.
    '''),
    read('Forgot the brackets', [
        line('function beep() {', ''),
        line('  console.log("beep");', ''),
        line('}', ''),
        line('beep;', 'Names it, does not call it.'),
        line('console.log("end");', '', ('What shows?', ['`beep` then `end`', 'Only `end`'], 1, '')),
    ], output='end'),
    quiz(
        ('How do you call `honk`?', ['`honk`', '`honk()`'], 1, ''),
        ('Does defining a function run it?', ['Yes', 'No'], 1, ''),
    ),
    typealong('Banner', '''
        ```
        MURAYON
        ready
        MURAYON
        ready
        ```
    ''', ['js.function', 'js.log', 'js.string'], [
        walk('Define `banner()` that logs `MURAYON` then `ready`', '', '', 'function banner() {\n  console.log("MURAYON");\n  console.log("ready");\n}', 'Defined; nothing runs yet.',
             [pattern('banner', r'function\s+banner\s*\(\s*\)\s*\{[\s\S]*console\.log\("ready"\);\s*\n\}', 'Define the function with both logs.')]),
        walk('Call it twice', '', '', 'banner();\nbanner();', '', [out('twice', 'MURAYON\nready\nMURAYON\nready')]),
    ]),
    assignment('Horn', '''
        Define `horn()` that logs `Beep` then `Beep!`. Call it three times.
    ''', ['Shows Beep / Beep! three times', 'Defines horn'],
        'function horn() {\n  console.log("Beep");\n  console.log("Beep!");\n}\nhorn();\nhorn();\nhorn();', ['js.function', 'js.log', 'js.string'],
        [out('Shows Beep / Beep! three times', 'Beep\nBeep!\nBeep\nBeep!\nBeep\nBeep!'), pattern('Defines horn', r'function\s+horn\s*\(', 'Define `function horn()`.')],
        ['Three calls after the definition.']),
], [('Define vs call?', '`function f() {}` defines; `f()` calls.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Parameters and return', 15, ['js.return'], [
    teach('Inputs and an answer', '''
        **Parameters** receive values from the call; `return` sends a value back:

        ```js
        function double(n) {
          return n * 2;
        }
        const x = double(5);   // 10
        ```

        The call is replaced by the returned value. `return` also ends the function.
    '''),
    read('Using the answer', [
        line('function area(w, h) {', 'Two parameters.'),
        line('  return w * h;', ''),
        line('}', ''),
        line('console.log(area(3, 4) + 1);', '', ('What shows?', ['`13`', '`12`'], 0, '')),
    ], output='13'),
    teach('No return = undefined', '''
        A function without `return` gives back `undefined`, JavaScript's "no value". Logging inside a function shows something but hands nothing back:

        ```js
        function show(n) { console.log(n); }
        const r = show(3);   // logs 3, r is undefined
        ```
    '''),
    read('undefined', [
        line('function noAnswer() {', ''),
        line('  const x = 1;', ''),
        line('}', ''),
        line('console.log(noAnswer());', '', ('What shows?', ['`1`', '`undefined`'], 1, '')),
    ], output='undefined'),
    quiz(
        ('What does `return` do?', ['Logs a value', 'Hands a value back and ends the function'], 1, ''),
        ('A function with no return gives...', ['`0`', '`undefined`'], 1, ''),
    ),
    typealong('Fuel needed', '''
        ```
        30
        45
        ```
    ''', ['js.return', 'js.function', 'js.const', 'js.log', 'js.math'], [
        walk('Define `fuelFor(laps)` returning `laps * 3`', '', '', 'function fuelFor(laps) {\n  return laps * 3;\n}', '',
             [probe('fuelFor', 'fuelFor(10)', '30', 'Return `laps * 3`.')], [mistake(r'console\.log\(\s*laps', 'Logging does not hand the value back. Use `return`.')]),
        walk('Store `fuelFor(10)` in `shortRace` and show it', '', '', 'const shortRace = fuelFor(10);\nconsole.log(shortRace);', '', [out('30', '30')]),
        walk('Show `fuelFor(15)` directly', '', '', 'console.log(fuelFor(15));', '', [out('both', '30\n45')]),
    ]),
    assignment('Area', '''
        Define `area(w, h)` returning `w * h`. Store `area(3, 4)` in `a` and show it, then show `area(5, 5)`.
    ''', ['Shows `12` then `25`', 'Returns the value'],
        'function area(w, h) {\n  return w * h;\n}\nconst a = area(3, 4);\nconsole.log(a);\nconsole.log(area(5, 5));', ['js.return', 'js.function', 'js.const', 'js.log', 'js.math'],
        [out('Shows `12` then `25`', '12\n25'), probe('Returns the value', 'area(2, 6)', '12', 'Use `return w * h;`.')],
        ['One return line.']),
], [('What is undefined?', 'JavaScript\'s "no value", e.g. from a function without return.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Default parameters', 12, ['js.default'], [
    teach('Fallback values', '''
        Give a parameter a default with `=`. It's used when the call leaves it out:

        ```js
        function greet(name, greeting = "Hello") {
          return `${greeting}, ${name}`;
        }
        greet("Ava");          // Hello, Ava
        greet("Ava", "Hey");   // Hey, Ava
        ```
    '''),
    read('Using and overriding', [
        line('function tax(price, rate = 8) {', ''),
        line('  return price * rate / 100;', ''),
        line('}', ''),
        line('console.log(tax(200));', 'rate is 8.'),
        line('console.log(tax(200, 10));', '', ('What shows?', ['`16`', '`20`'], 1, '')),
    ], output='16\n20'),
    teach('Missing arguments', '''
        If a parameter has **no** default and the call leaves it out, it is `undefined`, which often leads to `NaN` in maths. Defaults make functions safer to call.
    '''),
    read('Without a default', [
        line('function add(a, b) {', ''),
        line('  return a + b;', ''),
        line('}', ''),
        line('console.log(add(2));', 'b is undefined.', ('What shows?', ['`2`', '`NaN`'], 1, '')),
    ], output='NaN'),
    quiz(
        ('When is a default used?', ['Always', 'When the argument is left out'], 1, ''),
        ('`2 + undefined` is...', ['`2`', '`NaN`'], 1, ''),
    ),
    typealong('Shift light', '''
        ```
        Shift!
        Hold
        ```
    ''', ['js.default', 'js.return', 'js.function', 'js.if', 'js.compare', 'js.log', 'js.string'], [
        walk('Define `shift(rpm, redline = 7000)`: return `"Shift!"` if `rpm >= redline`, else `"Hold"`', '', '',
             'function shift(rpm, redline = 7000) {\n  if (rpm >= redline) {\n    return "Shift!";\n  }\n  return "Hold";\n}', '',
             [probe('shift', '[shift(7500), shift(7500, 9000)]', '["Shift!","Hold"]', 'Define `shift` with the default.')]),
        walk('Show `shift(7200)` and `shift(7200, 9000)`', '', '', 'console.log(shift(7200));\nconsole.log(shift(7200, 9000));', '', [out('both', 'Shift!\nHold')]),
    ]),
    assignment('Greeting', '''
        Define `greet(name, greeting = "Hello")` returning `` `${greeting}, ${name}` ``. Show `greet("Ava")` and `greet("Sam", "Yo")`.
    ''', ['Shows `Hello, Ava` then `Yo, Sam`'],
        'function greet(name, greeting = "Hello") {\n  return `${greeting}, ${name}`;\n}\nconsole.log(greet("Ava"));\nconsole.log(greet("Sam", "Yo"));',
        ['js.default', 'js.return', 'js.function', 'js.log', 'js.string'],
        [out('Shows `Hello, Ava` then `Yo, Sam`', 'Hello, Ava\nYo, Sam')], ['`greeting = "Hello"` in the parameter list.']),
], [('What is a default parameter?', 'A value used when the argument is missing.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Arrow functions', 12, ['js.arrow'], [
    teach('A shorter way to write functions', '''
        ```js
        const double = (n) => n * 2;
        ```

        `(params) => expression` returns the expression automatically. With a body in braces you need `return`:

        ```js
        const area = (w, h) => {
          return w * h;
        };
        ```

        Modern JavaScript uses arrows everywhere, especially for short callbacks.
    '''),
    read('Same thing, two styles', [
        line('function sq(n) { return n * n; }', ''),
        line('const sq2 = (n) => n * n;', 'Implicit return.'),
        line('console.log(sq(4) === sq2(4));', '', ('What shows?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    teach('Braces need return', '''
        `(n) => { n * 2 }` returns `undefined`: the braces make a body, and bodies need `return`.

        One parameter can drop the brackets: `n => n * 2`. No parameters: `() => 42`.
    '''),
    read('The braces trap', [
        line('const a = (n) => n * 2;', ''),
        line('const b = (n) => { n * 2; };', 'Body without return.'),
        line('console.log(a(3), b(3));', '`console.log` with commas shows values separated by spaces.', ('What shows?', ['`6 6`', '`6 undefined`'], 1, '')),
    ], output='6 undefined'),
    quiz(
        ('What does `const f = x => x + 1; f(4)` give?', ['`5`', '`undefined`'], 0, ''),
        ('`(n) => { n * 2 }` returns...', ['`n * 2`', '`undefined`'], 1, ''),
    ),
    typealong('Converters', '''
        ```
        16
        31.55
        ```
    ''', ['js.arrow', 'js.const', 'js.log', 'js.math'], [
        walk('Write arrow `toKm` returning `miles * 1.6`', '', '`const toKm = (miles) => ...;`', 'const toKm = (miles) => miles * 1.6;', '',
             [probe('toKm', 'toKm(10)', '16', 'Write the arrow function.')]),
        walk('Write arrow `toF` with a braces body returning `c * 1.8 + 32`, then show `toKm(10)` and `toF(-0.25)`', '', '',
             'const toF = (c) => {\n  return c * 1.8 + 32;\n};\nconsole.log(toKm(10));\nconsole.log(toF(-0.25));', '', [out('both', '16\n31.55')]),
    ]),
    assignment('Arrow area', '''
        Write an arrow function `area` that returns `w * h` (implicit return). Show `area(6, 7)`.
    ''', ['Shows `42`', 'Uses an arrow function'],
        'const area = (w, h) => w * h;\nconsole.log(area(6, 7));', ['js.arrow', 'js.const', 'js.log', 'js.math'],
        [out('Shows `42`', '42'), pattern('Uses an arrow function', r'=>', 'Use `=>`.')], ['`(w, h) => w * h`']),
], [('Arrow with braces needs?', 'An explicit `return`.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Scope', 12, ['js.scope'], [
    teach('Variables live in their block', '''
        `let` and `const` exist only inside the `{ }` block where they're made: a function, an `if`, a loop. This is **block scope**.

        ```js
        if (true) {
          const secret = 42;
        }
        console.log(secret);   // ReferenceError
        ```

        To get a value out of a function, `return` it.
    '''),
    read('Inside and outside', [
        line('const speed = 50;', 'Outer.'),
        line('function boost() {', ''),
        line('  const speed = 200;', 'A different, inner `speed`.'),
        line('  return speed;', ''),
        line('}', ''),
        line('console.log(boost(), speed);', '', ('What shows?', ['`200 50`', '`200 200`'], 0, '')),
    ], output='200 50'),
    teach('Inner can read outer', '''
        Code inside a block **can** read variables from outside it, but not the other way round. Keep functions clear: pass values in as parameters, send results out with `return`.
    '''),
    read('Reading an outer value', [
        line('const rate = 1.6;', ''),
        line('function km(m) {', ''),
        line('  return m * rate;', 'Reads the outer `rate`.'),
        line('}', ''),
        line('console.log(km(5));', '', ('What shows?', ['`8`', 'An error'], 0, '')),
    ], output='8'),
    quiz(
        ('Can code outside a block see a `const` made inside it?', ['Yes', 'No'], 1, ''),
        ('Can code inside a function read an outer variable?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Score keeper', '''
        ```
        100
        150
        ```
    ''', ['js.scope', 'js.return', 'js.function', 'js.const', 'js.log', 'js.math'], [
        walk('Store `100` in `score`; define `addBonus(points)` returning `points + 50`', '', '', 'const score = 100;\nfunction addBonus(points) {\n  return points + 50;\n}', '',
             [probe('addBonus', 'addBonus(1)', '51', 'Define both.')]),
        walk('Store `addBonus(score)` in `newScore`; show `score` then `newScore`', '', '', 'const newScore = addBonus(score);\nconsole.log(score);\nconsole.log(newScore);', '',
             [out('both', '100\n150')]),
    ]),
    assignment('Discount', '''
        Store `80` in `price`. Define `discount(amount)` returning `amount - 20`. Store `discount(price)` in `sale`; show `price` then `sale`.
    ''', ['Shows `80` then `60`'],
        'const price = 80;\nfunction discount(amount) {\n  return amount - 20;\n}\nconst sale = discount(price);\nconsole.log(price);\nconsole.log(sale);',
        ['js.scope', 'js.return', 'js.function', 'js.const', 'js.log', 'js.math'],
        [out('Shows `80` then `60`', '80\n60')], ['Return the new value.']),
], [('What is block scope?', 'let/const exist only inside their { } block.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Closures', 15, ['js.closure'], [
    teach('Functions that remember', '''
        A function made inside another function **remembers** the outer variables, even after the outer one finished. That's a **closure**:

        ```js
        function makeAdder(amount) {
          return (n) => n + amount;
        }
        const plus5 = makeAdder(5);
        plus5(10);   // 15
        ```
    '''),
    read('Two configured functions', [
        line('function multiplier(k) {', ''),
        line('  return (n) => n * k;', 'Remembers k.'),
        line('}', ''),
        line('const double = multiplier(2);', ''),
        line('const triple = multiplier(3);', ''),
        line('console.log(double(10) + triple(10));', '', ('What shows?', ['`50`', '`20`'], 0, '')),
    ], output='50'),
    teach('Private state', '''
        A closure can keep a variable that nothing else can touch:

        ```js
        function counter() {
          let count = 0;
          return () => ++count;
        }
        ```

        Each call to `counter()` makes a fresh, private `count`.
    '''),
    read('A private counter', [
        line('function counter() {', ''),
        line('  let count = 0;', ''),
        line('  return () => {', ''),
        line('    count++;', ''),
        line('    return count;', ''),
        line('  };', ''),
        line('}', ''),
        line('const a = counter();', ''),
        line('a(); a();', ''),
        line('console.log(a());', '', ('What shows?', ['`1`', '`3`'], 1, '')),
    ], output='3'),
    quiz(
        ('What does a closure remember?', ['Nothing', 'Variables from where it was created'], 1, ''),
        ('Do two counters from `counter()` share a count?', ['Yes', 'No'], 1, ''),
    ),
    typealong('Lap counter', '''
        ```
        1
        2
        1
        ```
    ''', ['js.closure', 'js.arrow', 'js.function', 'js.let', 'js.return', 'js.const', 'js.log'], [
        walk('Define `lapCounter()` with a private `let laps = 0`, returning an arrow that adds 1 and returns `laps`', '', '',
             'function lapCounter() {\n  let laps = 0;\n  return () => {\n    laps++;\n    return laps;\n  };\n}', '',
             [probe('counter', '(() => { const c = lapCounter(); c(); return c(); })()', '2', 'Define `lapCounter` as described.')]),
        walk('Make `ava` and `sam` counters; show `ava()`, `ava()`, then `sam()`', '', '', 'const ava = lapCounter();\nconst sam = lapCounter();\nconsole.log(ava());\nconsole.log(ava());\nconsole.log(sam());', '',
             [out('counts', '1\n2\n1')]),
    ]),
    assignment('Adder maker', '''
        Define `makeAdder(amount)` returning an arrow `(n) => n + amount`. Store `makeAdder(5)` in `plus5` and show `plus5(10)`.
    ''', ['Shows `15`', 'makeAdder returns a function'],
        'function makeAdder(amount) {\n  return (n) => n + amount;\n}\nconst plus5 = makeAdder(5);\nconsole.log(plus5(10));',
        ['js.closure', 'js.arrow', 'js.function', 'js.return', 'js.const', 'js.log'],
        [out('Shows `15`', '15'), probe('makeAdder returns a function', 'makeAdder(100)(1)', '101', 'Return the arrow function.')], ['Return an arrow.']),
], [('What is a closure?', 'A function that remembers variables from where it was created.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Higher-order functions', 15, ['js.callback'], [
    teach('Functions as values', '''
        Functions can be **passed** to other functions. A function that takes or returns a function is **higher-order**; the passed-in function is a **callback**:

        ```js
        function twice(f) {
          f();
          f();
        }
        twice(() => console.log("hi"));
        ```
    '''),
    read('Passing a callback', [
        line('function applyTo(n, f) {', ''),
        line('  return f(n);', 'Calls whatever function was passed.'),
        line('}', ''),
        line('console.log(applyTo(5, (x) => x * 10));', '', ('What shows?', ['`50`', '`5`'], 0, '')),
    ], output='50'),
    teach('Why this matters', '''
        Callbacks power almost everything in JavaScript: array methods (`map`, `filter`), event handlers (`onclick`), timers and async code.

        `setTimeout(callback, ms)` runs the callback later. Your code keeps going meanwhile.
    '''),
    read('A timer', [
        line('setTimeout(() => console.log("later"), 10);', 'Scheduled for 10 ms from now.'),
        line('console.log("now");', 'Runs immediately.', ('Which line appears first?', ['`now`', '`later`'], 0, '')),
    ], output='now\nlater'),
    quiz(
        ('What is a callback?', ['A phone feature', 'A function passed to another function'], 1, ''),
        ('Does `setTimeout` pause your program?', ['Yes', 'No: it schedules the callback and continues'], 1, ''),
    ),
    typealong('Repeat helper', '''
        ```
        Lap 1
        Lap 2
        Lap 3
        ```
    ''', ['js.callback', 'js.arrow', 'js.function', 'js.for', 'js.template', 'js.log'], [
        walk('Define `repeat(times, f)` that calls `f(i)` for `i` from 1 to `times`', '', '', 'function repeat(times, f) {\n  for (let i = 1; i <= times; i++) {\n    f(i);\n  }\n}', '',
             [pattern('repeat', r'function\s+repeat\s*\(\s*times\s*,\s*f\s*\)[\s\S]*f\(\s*i\s*\)', 'Define `repeat`.')]),
        walk('Call `repeat(3, ...)` with an arrow that logs `` `Lap ${n}` ``', '', '', 'repeat(3, (n) => console.log(`Lap ${n}`));', '', [out('laps', 'Lap 1\nLap 2\nLap 3')]),
    ]),
    assignment('Apply twice', '''
        Define `applyTwice(f, x)` returning `f(f(x))`. Show `applyTwice((n) => n * 3, 2)`.
    ''', ['Shows `18`', 'Takes a function'],
        'function applyTwice(f, x) {\n  return f(f(x));\n}\nconsole.log(applyTwice((n) => n * 3, 2));', ['js.callback', 'js.arrow', 'js.function', 'js.log'],
        [out('Shows `18`', '18'), probe('Takes a function', 'applyTwice((n) => n + 1, 0)', '2', 'Return `f(f(x))`.')], ['2 × 3 × 3.']),
], [('What is a higher-order function?', 'One that takes or returns a function.')])
