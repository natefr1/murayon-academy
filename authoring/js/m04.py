# JavaScript Module 4: objects.
MOD[0] = 'js-m04'

CONCEPTS.update({
    'js.object': 'object literals: { key: value }',
    'js.object-update': 'changing, adding and looping over properties',
    'js.method': 'methods and this',
    'js.destructure': 'destructuring and spread',
    'js.class': 'classes and constructors',
    'js.extends': 'inheritance with extends and super',
    'js.json': 'JSON.stringify and JSON.parse',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Objects', 15, ['js.object'], [
    teach('Named values together', '''
        An **object** groups related values under names (**properties**):

        ```js
        const car = { model: "RX-7", hp: 255 };
        console.log(car.model);
        ```

        Curly braces, `key: value` pairs, commas between. Read a property with a **dot**.
    '''),
    read('Reading properties', [
        line('const car = { model: "RX-7", hp: 255 };', ''),
        line('console.log(car.model);', ''),
        line('console.log(car.hp + 45);', '', ('What shows?', ['`300`', '`25545`'], 0, '')),
    ], output='RX-7\n300'),
    teach('Brackets for dynamic keys', '''
        `car["hp"]` also reads a property. Use brackets when the key is in a variable:

        ```js
        const key = "hp";
        console.log(car[key]);
        ```

        A missing property gives `undefined` (not an error).
    '''),
    read('Brackets and missing keys', [
        line('const specs = { hp: 255, kg: 1300 };', ''),
        line('const key = "kg";', ''),
        line('console.log(specs[key]);', ''),
        line('console.log(specs.color);', '', ('What shows?', ['An error', '`undefined`'], 1, '')),
    ], output='1300\nundefined'),
    quiz(
        ('How do you read `hp` from `car`?', ['`car(hp)`', '`car.hp`'], 1, ''),
        ('What does a missing property give?', ['`undefined`', 'An error'], 0, ''),
    ),
    typealong('Spec sheet', '''
        ```
        Supra
        320
        ```
    ''', ['js.object', 'js.const', 'js.log', 'js.string'], [
        walk('Store `{ model: "Supra", hp: 320 }` in `specs`', '', '', 'const specs = { model: "Supra", hp: 320 };', '',
             [probe('specs', 'specs', '{"model":"Supra","hp":320}', 'Create the object.')], [mistake(r'\{[^}]*\w\s*=', 'Inside an object use `:` between key and value.')]),
        walk('Show `specs.model` then `specs.hp`', '', '', 'console.log(specs.model);\nconsole.log(specs.hp);', '', [out('both', 'Supra\n320')]),
    ]),
    assignment('Profile', '''
        Store `{ name: "Nathan", city: "Houston" }` in `me`. Show `me.city` then `me["name"]`.
    ''', ['Shows `Houston` then `Nathan`'],
        'const me = { name: "Nathan", city: "Houston" };\nconsole.log(me.city);\nconsole.log(me["name"]);', ['js.object', 'js.const', 'js.log', 'js.string'],
        [out('Shows `Houston` then `Nathan`', 'Houston\nNathan')], ['Dot or brackets.']),
], [('Object syntax?', '`{ key: value, ... }`, read with `obj.key`.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Changing objects', 15, ['js.object-update'], [
    teach('Add and change properties', '''
        Assign to a property to change it, or to add a new one:

        ```js
        car.hp = 300;        // change
        car.color = "red";   // add
        ```

        This works even on a `const` object: `const` stops you replacing the whole object, not changing what's inside.
    '''),
    read('Updating', [
        line('const car = { model: "RX-7", hp: 255 };', ''),
        line('car.hp = 300;', ''),
        line('car.color = "red";', ''),
        line('console.log(car);', '', ('How many properties now?', ['2', '3'], 1, '')),
    ], output="{ model: 'RX-7', hp: 300, color: 'red' }"),
    teach('Looping over keys', '''
        `Object.keys(obj)` gives an array of keys; `for...of` loops over it:

        ```js
        for (const key of Object.keys(stock)) {
          console.log(key, stock[key]);
        }
        ```

        `Object.entries(obj)` gives `[key, value]` pairs.
    '''),
    read('Keys and entries', [
        line('const stock = { turbo: 2, seat: 5 };', ''),
        line('for (const [item, n] of Object.entries(stock)) {', 'Each entry unpacked into item and n.'),
        line('  console.log(`${item}: ${n}`);', ''),
        line('}', '', ('First line?', ['`turbo: 2`', '`seat: 5`'], 0, '')),
    ], output='turbo: 2\nseat: 5'),
    quiz(
        ('Can you change a property of a `const` object?', ['Yes', 'No'], 0, ''),
        ('What does `Object.keys({a: 1, b: 2})` give?', ['`["a", "b"]`', '`[1, 2]`'], 0, ''),
    ),
    typealong('Inventory', '''
        ```
        tires: 8
        oil: 6
        wipers: 2
        ```
    ''', ['js.object-update', 'js.object', 'js.const', 'js.template', 'js.log'], [
        walk('Store `{ tires: 4, oil: 6 }` in `stock`; change `tires` to 8; add `wipers: 2`', '', '', 'const stock = { tires: 4, oil: 6 };\nstock.tires = 8;\nstock.wipers = 2;', '',
             [probe('stock', 'stock', '{"tires":8,"oil":6,"wipers":2}', 'Update and add the properties.')]),
        walk('Loop over `Object.entries(stock)` and log `item: n`', '', '', 'for (const [item, n] of Object.entries(stock)) {\n  console.log(`${item}: ${n}`);\n}', '',
             [out('inventory', 'tires: 8\noil: 6\nwipers: 2')]),
    ]),
    assignment('Scores', '''
        Store `{ Ava: 10, Sam: 7 }` in `scores`; change `Sam` to 9; add `Lee: 4`. Log each as `name: score` using `Object.entries`.
    ''', ['Shows `Ava: 10`, `Sam: 9`, `Lee: 4`'],
        'const scores = { Ava: 10, Sam: 7 };\nscores.Sam = 9;\nscores.Lee = 4;\nfor (const [name, s] of Object.entries(scores)) {\n  console.log(`${name}: ${s}`);\n}',
        ['js.object-update', 'js.object', 'js.const', 'js.template', 'js.log'],
        [out('Shows `Ava: 10`, `Sam: 9`, `Lee: 4`', 'Ava: 10\nSam: 9\nLee: 4')], ['Same loop as the walkthrough.']),
], [('How do you loop over an object?', '`for (const [k, v] of Object.entries(obj))`')])

# ---------------------------------------------------------------- 3
lesson(3, 'Methods and this', 15, ['js.method'], [
    teach('Functions inside objects', '''
        A function stored on an object is a **method**. Inside it, `this` means "the object the method was called on":

        ```js
        const car = {
          model: "RX-7",
          describe() {
            return `This is a ${this.model}`;
          },
        };
        car.describe();
        ```
    '''),
    read('this', [
        line('const tank = {', ''),
        line('  litres: 40,', ''),
        line('  range(perLitre) {', 'A method with a parameter.'),
        line('    return this.litres * perLitre;', '`this` is `tank`.'),
        line('  },', ''),
        line('};', ''),
        line('console.log(tank.range(10));', '', ('What shows?', ['`400`', '`NaN`'], 0, '')),
    ], output='400'),
    teach('Methods that change state', '''
        Methods can update the object through `this`:

        ```js
        const counter = {
          count: 0,
          click() { this.count++; },
        };
        ```

        Note: arrow functions don't get their own `this`, so use the method shorthand `name() { }` on objects.
    '''),
    read('Clicking', [
        line('const counter = {', ''),
        line('  count: 0,', ''),
        line('  click() { this.count++; },', ''),
        line('};', ''),
        line('counter.click(); counter.click();', ''),
        line('console.log(counter.count);', '', ('What shows?', ['`2`', '`0`'], 0, '')),
    ], output='2'),
    quiz(
        ('Inside a method, what is `this`?', ['The global object', 'The object the method was called on'], 1, ''),
        ('Should object methods use arrow functions?', ['Yes', 'No: arrows have no own `this`'], 1, ''),
    ),
    typealong('Bank account', '''
        ```
        150
        ```
    ''', ['js.method', 'js.object', 'js.const', 'js.log', 'js.math'], [
        walk('Create `account` with `balance: 0` and methods `deposit(n)` and `withdraw(n)` updating `this.balance`', '', '',
             'const account = {\n  balance: 0,\n  deposit(n) { this.balance += n; },\n  withdraw(n) { this.balance -= n; },\n};', '',
             [pattern('account', r'deposit\s*\(\s*n\s*\)\s*\{\s*this\.balance\s*\+=\s*n;?\s*\}[\s\S]*withdraw', 'Define both methods with `this.balance`.')]),
        walk('Deposit 100 twice, withdraw 50, show the balance', '', '', 'account.deposit(100);\naccount.deposit(100);\naccount.withdraw(50);\nconsole.log(account.balance);', '',
             [out('150', '150')]),
    ]),
    assignment('Odometer', '''
        Create `odo` with `km: 0` and a method `drive(d)` adding `d` to `this.km`. Drive 120 then 30 and show `odo.km`.
    ''', ['Shows `150`'],
        'const odo = {\n  km: 0,\n  drive(d) { this.km += d; },\n};\nodo.drive(120);\nodo.drive(30);\nconsole.log(odo.km);', ['js.method', 'js.object', 'js.const', 'js.log', 'js.math'],
        [out('Shows `150`', '150')], ['`this.km += d;`']),
], [('What is a method?', 'A function stored on an object; `this` is that object.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Destructuring and spread', 12, ['js.destructure'], [
    teach('Pulling values out', '''
        **Destructuring** copies properties into variables in one line:

        ```js
        const car = { model: "RX-7", hp: 255 };
        const { model, hp } = car;
        ```

        The variable names match the property names.
    '''),
    read('Destructuring', [
        line('const lap = { driver: "Ava", secs: 58 };', ''),
        line('const { driver, secs } = lap;', ''),
        line('console.log(`${driver} ${secs + 1}`);', '', ('What shows?', ['`Ava 59`', '`undefined`'], 0, '')),
    ], output='Ava 59'),
    teach('Spread: copying with changes', '''
        `...obj` spreads an object's properties into a new one. Later keys win:

        ```js
        const tuned = { ...car, hp: 300 };
        ```

        `car` is unchanged; `tuned` is a copy with new hp. This "copy, don't mutate" style is everywhere in React.
    '''),
    read('Spread copy', [
        line('const car = { model: "RX-7", hp: 255 };', ''),
        line('const tuned = { ...car, hp: 300 };', ''),
        line('console.log(car.hp, tuned.hp, tuned.model);', '', ('What shows?', ['`255 300 RX-7`', '`300 300 RX-7`'], 0, '')),
    ], output='255 300 RX-7'),
    quiz(
        ('`const { a } = { a: 1, b: 2 }` makes a = ...', ['`1`', '`{ a: 1 }`'], 0, ''),
        ('Does `{ ...car, hp: 300 }` change `car`?', ['Yes', 'No'], 1, ''),
    ),
    typealong('Tune a car', '''
        ```
        Supra 320
        Supra 450
        ```
    ''', ['js.destructure', 'js.object', 'js.const', 'js.template', 'js.log'], [
        walk('Store `{ model: "Supra", hp: 320 }` in `stock`; make `tuned` as a spread copy with `hp: 450`', '', '', 'const stock = { model: "Supra", hp: 320 };\nconst tuned = { ...stock, hp: 450 };', '',
             [probe('tuned', 'tuned', '{"model":"Supra","hp":450}', 'Spread-copy with the new hp.')]),
        walk('Destructure `model` and `hp` from `stock`, log them; then log `tuned`\'s model and hp the same way', '', 'Rename while destructuring: `const { hp: newHp } = tuned;`',
             'const { model, hp } = stock;\nconsole.log(`${model} ${hp}`);\nconst { hp: newHp } = tuned;\nconsole.log(`${model} ${newHp}`);', '', [out('both', 'Supra 320\nSupra 450')]),
    ]),
    assignment('Update a profile', '''
        Store `{ name: "Ava", city: "Austin" }` in `user`. Make `moved` as a spread copy with `city: "Houston"`. Destructure `city` from `moved` and log it, then log `user.city`.
    ''', ['Shows `Houston` then `Austin`'],
        'const user = { name: "Ava", city: "Austin" };\nconst moved = { ...user, city: "Houston" };\nconst { city } = moved;\nconsole.log(city);\nconsole.log(user.city);',
        ['js.destructure', 'js.object', 'js.const', 'js.log'],
        [out('Shows `Houston` then `Austin`', 'Houston\nAustin')], ['The original stays unchanged.']),
], [('What does spread do?', 'Copies properties into a new object.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Classes', 15, ['js.class'], [
    teach('Blueprints for objects', '''
        A **class** builds many objects of the same shape:

        ```js
        class Car {
          constructor(model, hp) {
            this.model = model;
            this.hp = hp;
          }
          describe() {
            return `${this.model} (${this.hp} hp)`;
          }
        }
        const c = new Car("RX-7", 255);
        ```

        `new` runs the `constructor`, which sets up `this`.
    '''),
    read('Building objects', [
        line('class Driver {', ''),
        line('  constructor(name, number) {', ''),
        line('    this.name = name;', ''),
        line('    this.number = number;', ''),
        line('  }', ''),
        line('}', ''),
        line('const d = new Driver("Ava", 7);', ''),
        line('console.log(d.number);', '', ('What shows?', ['`7`', '`Ava`'], 0, '')),
    ], output='7'),
    teach('Methods on the class', '''
        Methods defined in the class body are shared by every object built from it. Each object still has its own data.

        Class names start with a capital letter. Forgetting `new` is an error: *Class constructor cannot be invoked without 'new'*.
    '''),
    read('Separate state', [
        line('class Counter {', ''),
        line('  constructor() { this.count = 0; }', ''),
        line('  click() { this.count++; }', ''),
        line('}', ''),
        line('const a = new Counter();', ''),
        line('const b = new Counter();', ''),
        line('a.click();', ''),
        line('console.log(a.count, b.count);', '', ('What shows?', ['`1 0`', '`1 1`'], 0, '')),
    ], output='1 0'),
    quiz(
        ('What does `new` do?', ['Copies a variable', 'Builds an object by running the constructor'], 1, ''),
        ('Where do you set up `this.x`?', ['In `constructor`', 'Outside the class'], 0, ''),
    ),
    typealong('Part class', '''
        ```
        turbo: $900
        ```
    ''', ['js.class', 'js.method', 'js.const', 'js.template', 'js.log'], [
        walk('Define `class Part` with a constructor storing `name` and `price`, and `label()` returning `` `${this.name}: $${this.price}` ``', '', '',
             'class Part {\n  constructor(name, price) {\n    this.name = name;\n    this.price = price;\n  }\n  label() {\n    return `${this.name}: $${this.price}`;\n  }\n}', '',
             [probe('Part', 'new Part("a", 1).label()', '"a: $1"', 'Define the class.')]),
        walk('Build `new Part("turbo", 900)` and log its `label()`', '', '', 'const t = new Part("turbo", 900);\nconsole.log(t.label());', '', [out('label', 'turbo: $900')]),
    ]),
    assignment('Rectangle', '''
        Define `class Rect` with a constructor storing `w` and `h`, and `area()` returning `w * h`. Show `new Rect(3, 5).area()`.
    ''', ['Shows `15`'],
        'class Rect {\n  constructor(w, h) {\n    this.w = w;\n    this.h = h;\n  }\n  area() {\n    return this.w * this.h;\n  }\n}\nconsole.log(new Rect(3, 5).area());',
        ['js.class', 'js.method', 'js.const', 'js.log'],
        [out('Shows `15`', '15')], ['`this.w * this.h`']),
], [('What runs when you call `new Car()`?', 'The class constructor.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Inheritance', 15, ['js.extends'], [
    teach('extends', '''
        A class can **extend** another, getting its methods:

        ```js
        class Vehicle {
          constructor(name) { this.name = name; }
          start() { return `${this.name} started`; }
        }
        class Truck extends Vehicle {
          tow() { return `${this.name} is towing`; }
        }
        ```
    '''),
    read('Inherited method', [
        line('class Vehicle {', ''),
        line('  constructor(name) { this.name = name; }', ''),
        line('  start() { return `${this.name} started`; }', ''),
        line('}', ''),
        line('class Truck extends Vehicle {}', 'Adds nothing.'),
        line('console.log(new Truck("F-150").start());', '', ('What shows?', ['`F-150 started`', 'An error'], 0, '')),
    ], output='F-150 started'),
    teach('super and overriding', '''
        A child's constructor must call `super(...)` (the parent's constructor) before using `this`. A child method with the same name **overrides** the parent's:

        ```js
        class EV extends Vehicle {
          constructor(name, kwh) {
            super(name);
            this.kwh = kwh;
          }
          start() { return `${this.name} hums`; }
        }
        ```
    '''),
    read('Overriding', [
        line('class Vehicle {', ''),
        line('  sound() { return "vroom"; }', ''),
        line('}', ''),
        line('class EV extends Vehicle {', ''),
        line('  sound() { return "hum"; }', ''),
        line('}', ''),
        line('console.log(new Vehicle().sound(), new EV().sound());', '', ('What shows?', ['`vroom hum`', '`vroom vroom`'], 0, '')),
    ], output='vroom hum'),
    quiz(
        ('What must a child constructor call first?', ['`this()`', '`super(...)`'], 1, ''),
        ('What is overriding?', ['Deleting a method', 'Redefining a parent method in the child'], 1, ''),
    ),
    typealong('Electric car', '''
        ```
        Taycan: 93 kWh
        hum
        ```
    ''', ['js.extends', 'js.class', 'js.method', 'js.const', 'js.template', 'js.log'], [
        walk('Define `class Car` with a constructor storing `name` and `sound()` returning `"vroom"`', '', '',
             'class Car {\n  constructor(name) {\n    this.name = name;\n  }\n  sound() {\n    return "vroom";\n  }\n}', '', [probe('Car', 'new Car("a").sound()', '"vroom"', 'Define Car.')]),
        walk('Define `class EV extends Car` with constructor `(name, kwh)` calling `super(name)` and storing `kwh`, and `sound()` returning `"hum"`', '', '',
             'class EV extends Car {\n  constructor(name, kwh) {\n    super(name);\n    this.kwh = kwh;\n  }\n  sound() {\n    return "hum";\n  }\n}', '',
             [probe('EV', '[new EV("x", 1).name, new EV("x", 1).sound()]', '["x","hum"]', 'Define EV with super.')]),
        walk('Build `new EV("Taycan", 93)`; log `name: kwh kWh` then its sound', '', '', 'const e = new EV("Taycan", 93);\nconsole.log(`${e.name}: ${e.kwh} kWh`);\nconsole.log(e.sound());', '',
             [out('both', 'Taycan: 93 kWh\nhum')]),
    ]),
    assignment('Animals', '''
        `class Animal` (constructor stores `name`; `eat()` returns `` `${this.name} eats` ``). `class Dog extends Animal` adds `bark()` returning `` `${this.name} barks` ``. Log `eat()` then `bark()` for `new Dog("Rex")`.
    ''', ['Shows `Rex eats` then `Rex barks`'],
        'class Animal {\n  constructor(name) {\n    this.name = name;\n  }\n  eat() {\n    return `${this.name} eats`;\n  }\n}\nclass Dog extends Animal {\n  bark() {\n    return `${this.name} barks`;\n  }\n}\nconst d = new Dog("Rex");\nconsole.log(d.eat());\nconsole.log(d.bark());',
        ['js.extends', 'js.class', 'js.method', 'js.const', 'js.log'],
        [out('Shows `Rex eats` then `Rex barks`', 'Rex eats\nRex barks')], ['`class Dog extends Animal`']),
], [('What does extends give?', 'The child inherits the parent\'s methods.')])

# ---------------------------------------------------------------- 7
lesson(7, 'JSON', 12, ['js.json'], [
    teach('Objects as text', '''
        **JSON** is how JavaScript objects travel over networks and into files:

        ```js
        const text = JSON.stringify({ model: "RX-7", hp: 255 });
        const back = JSON.parse(text);
        ```

        `stringify` → text; `parse` → object. JSON keys always use double quotes.
    '''),
    read('Round trip', [
        line('const car = { model: "RX-7", hp: 255 };', ''),
        line('const text = JSON.stringify(car);', ''),
        line('console.log(text);', ''),
        line('console.log(JSON.parse(text).hp + 1);', '', ('What shows?', ['`256`', 'An error'], 0, '')),
    ], output='{"model":"RX-7","hp":255}\n256'),
    teach('Pretty printing and bad JSON', '''
        `JSON.stringify(obj, null, 2)` indents with 2 spaces for humans.

        `JSON.parse` throws a `SyntaxError` on invalid text. Wrap it in `try { } catch (e) { }` when the text comes from outside.
    '''),
    read('Catching bad JSON', [
        line('try {', ''),
        line('  JSON.parse("{bad}");', ''),
        line('} catch (e) {', 'Runs if the try block throws.'),
        line('  console.log("invalid JSON");', ''),
        line('}', '', ('What shows?', ['`invalid JSON`', 'A crash'], 0, '')),
    ], output='invalid JSON'),
    quiz(
        ('Which turns an object into text?', ['`JSON.parse`', '`JSON.stringify`'], 1, ''),
        ('What does JSON.parse do on invalid text?', ['Returns null', 'Throws an error'], 1, ''),
    ),
    typealong('Save game', '''
        ```
        {"player":"Nathan","level":4}
        Level 4
        invalid save
        ```
    ''', ['js.json', 'js.object', 'js.const', 'js.template', 'js.log'], [
        walk('Store `{ player: "Nathan", level: 4 }` in `save`; store `JSON.stringify(save)` in `text` and log it', '', '', 'const save = { player: "Nathan", level: 4 };\nconst text = JSON.stringify(save);\nconsole.log(text);', '',
             [out('text', '{"player":"Nathan","level":4}')]),
        walk('Parse `text` into `loaded` and log `` `Level ${loaded.level}` ``', '', '', 'const loaded = JSON.parse(text);\nconsole.log(`Level ${loaded.level}`);', '',
             [out('level', '{"player":"Nathan","level":4}\nLevel 4')]),
        walk('Try to parse `"not json"`; in `catch`, log `invalid save`', '', '', 'try {\n  JSON.parse("not json");\n} catch (e) {\n  console.log("invalid save");\n}', '',
             [out('all', '{"player":"Nathan","level":4}\nLevel 4\ninvalid save')]),
    ]),
    assignment('Config', '''
        Stringify `{ units: "metric", laps: 10 }` into `text`, parse it back into `cfg`, and log `cfg.laps * 2`. Then try parsing `"{oops"` and log `bad config` in the catch.
    ''', ['Shows `20` then `bad config`'],
        'const text = JSON.stringify({ units: "metric", laps: 10 });\nconst cfg = JSON.parse(text);\nconsole.log(cfg.laps * 2);\ntry {\n  JSON.parse("{oops");\n} catch (e) {\n  console.log("bad config");\n}',
        ['js.json', 'js.object', 'js.const', 'js.log'],
        [out('Shows `20` then `bad config`', '20\nbad config')], ['Same steps as the walkthrough.']),
], [('stringify vs parse?', 'stringify: object → text. parse: text → object.')])
