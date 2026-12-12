# JavaScript Module 1: essentials. Exec'd by v2_javascript.py (v2lib helpers in scope).
MOD[0] = 'js-m01'

CONCEPTS.update({
    'js.log': 'console.log() to show output',
    'js.string': 'strings: text in quotes',
    'js.comment': '// and /* */ comments',
    'js.const': 'const: naming a value',
    'js.let': 'let: a variable that can change',
    'js.number': 'numbers',
    'js.math': '+ - * / % with numbers',
    'js.concat': 'joining strings with +',
    'js.template': 'template literals: `Lap ${n}`',
    'js.typeof': 'typeof: checking a value\'s type',
    'js.convert': 'Number() and String() conversions',
})

SEMI = [mistake(r'\bconst\s+\w+\s*$', 'A `const` needs a value: `const name = value;`.')]

# ---------------------------------------------------------------- 1
lesson(1, 'Your first line of JavaScript', 15, ['js.log', 'js.string'], [
    teach('Programs are instructions', '''
        JavaScript runs in every web browser and, with **Node.js**, on computers and servers. Like any program, it runs instructions **top to bottom**.

        To show something, use `console.log`:

        ```js
        console.log("Hello");
        ```

        The parts: `console.log`, round brackets, the thing to show, and a **semicolon** `;` that ends the statement.
    '''),
    read('Two logs, top to bottom', [
        line('console.log("Hello");', 'Runs first: shows **Hello**.'),
        line('console.log("I am learning JavaScript");', 'Runs second, on the next line.',
             ('What does the screen show?', ['Both texts on one line', '`Hello` then `I am learning JavaScript` on the next line'], 1, 'Each `console.log` prints on its own line.')),
    ], output='Hello\nI am learning JavaScript'),
    teach('Text goes in quotes', '''
        Text is called a **string**. Put it in quotes: double `"Hi"`, single `'Hi'`, or backticks `` `Hi` `` (more on those later). The quotes must match.

        ```js
        console.log("Garage");   // works
        console.log('Garage');   // works
        console.log("Garage');   // broken
        ```

        Quotes are not shown; only the text inside them.
    '''),
    read('Both kinds of quotes', [
        line('console.log("MURAYON");', 'Double quotes.'),
        line("console.log('Academy');", 'Single quotes, matching at both ends.',
             ('What does this show?', ["`'Academy'`", '`Academy`'], 1, 'Quotes only mark where text starts and ends.')),
    ], output='MURAYON\nAcademy'),
    quiz(
        ('What does `console.log("Hi");` show?', ['`"Hi"`', '`Hi`', 'Nothing'], 1, 'Only the text inside the quotes.'),
        ('Which line is correct?', ['`console.log("Ready\');`', '`console.log(Ready);`', '`console.log("Ready");`'], 2, 'Matching quotes around the text.'),
        ('What ends a JavaScript statement?', ['A colon `:`', 'A semicolon `;`'], 1, ''),
    ),
    typealong('Welcome message', '''
        We'll write a program that shows two lines:

        ```
        Welcome to MURAYON Academy
        Let us begin
        ```
    ''', ['js.log', 'js.string'], [
        walk('Show the first line: **Welcome to MURAYON Academy**', 'Lines appear in the order we log them.', 'Which call shows something? What goes around text? What ends the line?',
             'console.log("Welcome to MURAYON Academy");', '`console.log` shows the text; quotes mark it as a string; `;` ends the statement.',
             [out('first line', 'Welcome to MURAYON Academy')]),
        walk('Under it, show **Let us begin**', 'A second log appears on the next line.', 'One more `console.log` line.',
             'console.log("Let us begin");', 'Runs after the first, so it appears underneath.', [out('both lines', 'Welcome to MURAYON Academy\nLet us begin')]),
    ]),
    assignment('Your two-line program', '''
        Write a program that shows exactly:

        ```
        JavaScript is fun
        I wrote this program
        ```
    ''', ['Shows `JavaScript is fun` then `I wrote this program`'],
        'console.log("JavaScript is fun");\nconsole.log("I wrote this program");', ['js.log', 'js.string'],
        [out('Shows `JavaScript is fun` then `I wrote this program`', 'JavaScript is fun\nI wrote this program')],
        ['One `console.log` per line.', 'Matching quotes around each text.']),
], [('How do you show output in JavaScript?', '`console.log(...)`')])

# ---------------------------------------------------------------- 2
lesson(2, 'Comments', 12, ['js.comment'], [
    teach('Notes JavaScript ignores', '''
        `//` starts a comment that runs to the end of the line. JavaScript skips it.

        ```js
        // Greet the user
        console.log("Hello");
        ```

        Comments explain *why* code exists, for you and for whoever reads it next.
    '''),
    read('A comment line', [
        line('// Show the app name', 'Skipped completely.'),
        line('console.log("MURAYON");', 'Runs normally.', ('What does the program show?', ['The comment and MURAYON', 'Only `MURAYON`'], 1, '')),
    ], output='MURAYON'),
    teach('Block comments', '''
        `/* ... */` comments can span several lines:

        ```js
        /*
          Lap timer
          Author: Nathan
        */
        ```

        A `//` comment can also follow code on the same line: `console.log("Hi"); // greet`.
    '''),
    read('Both kinds', [
        line('/* Session report', 'A block comment starts...'),
        line('   version 1 */', '...and ends here.'),
        line('console.log("Start"); // first message', 'Code runs; the comment after `//` is ignored.', ('What does the program show?', ['`Start`', '`Start // first message`'], 0, '')),
    ], output='Start'),
    quiz(
        ('Which starts a one-line comment?', ['`#`', '`//`'], 1, 'JavaScript uses `//` (Python uses `#`).'),
        ('How do you write a comment over several lines?', ['`/* ... */`', '`<!-- -->`'], 0, ''),
    ),
    typealong('Commented program', '''
        We'll write a comment and then a log:

        ```
        MURAYON Academy
        ```
    ''', ['js.comment', 'js.log', 'js.string'], [
        walk('Write a one-line comment that says **Show the app name**', 'Explains the next line.', 'Two slashes, then the note.', '// Show the app name', 'JavaScript skips it.',
             [pattern('has a comment', r'(?m)^\s*//\s*\S', 'Start a line with `//` and write your note.')]),
        walk('Under it, show **MURAYON Academy**', '', '`console.log` with the text in quotes.', 'console.log("MURAYON Academy");', '',
             [out('shows it', 'MURAYON Academy')]),
    ]),
    assignment('Comment and log', '''
        Write a program that starts with a `//` comment (any note) and shows exactly `Learning comments`.
    ''', ['Has a // comment', 'Shows `Learning comments`'],
        '// This program shows a message\nconsole.log("Learning comments");', ['js.comment', 'js.log', 'js.string'],
        [pattern('Has a // comment', r'(?m)^\s*//\s*\S', 'Add a line starting with `//`.'), out('Shows `Learning comments`', 'Learning comments')],
        ['`//` then your note.']),
], [('What does // do?', 'Starts a comment to the end of the line.')])

# ---------------------------------------------------------------- 3
lesson(3, 'const: naming a value', 15, ['js.const'], [
    teach('A name for a value', '''
        A **variable** gives a value a name. In JavaScript, `const` creates one that **won't be reassigned**:

        ```js
        const car = "RX-7";
        console.log(car);
        ```

        Read `=` as **"store"**. No quotes around `car` in the log, so JavaScript looks up the variable.
    '''),
    read('Store, then show', [
        line('const city = "Houston";', 'Stores the text under the name `city`. Nothing is shown yet.'),
        line('console.log(city);', 'No quotes: look up the variable.', ('What does this show?', ['`city`', '`Houston`'], 1, '')),
    ], output='Houston'),
    teach('Quotes or no quotes?', '''
        - `console.log("city")` shows the **word** city.
        - `console.log(city)` shows the **value stored** in `city`.

        Names use **camelCase** by convention: `lapTime`, `driverName`. They can't contain spaces or start with a number.
    '''),
    read('The difference quotes make', [
        line('const driverName = "Ava";', 'camelCase name.'),
        line('console.log("driverName");', '', ('What does this show?', ['`driverName`', '`Ava`'], 0, 'In quotes: the exact text.')),
        line('console.log(driverName);', '', ('And this?', ['`driverName`', '`Ava`'], 1, 'No quotes: the stored value.')),
    ], output='driverName\nAva'),
    quiz(
        ('What does `const pet = "Milo"; console.log(pet);` show?', ['`pet`', '`Milo`'], 1, ''),
        ('Which name follows the camelCase convention?', ['`lap_time`', '`lapTime`', '`LapTime`'], 1, ''),
    ),
    typealong('Favourite car', '''
        We'll store a car name and show it:

        ```
        RX-7
        ```
    ''', ['js.const', 'js.log', 'js.string'], [
        walk('Store `"RX-7"` in a `const` called `car`', '', '`const`, name, `=`, text in quotes, `;`.', 'const car = "RX-7";', '',
             [probe('car holds RX-7', 'car', '"RX-7"', 'Write `const car = "RX-7";`.')],
             [mistake(r'const\s+car\s*=\s*RX', 'RX-7 is text, so it needs quotes.')] + SEMI),
        walk('Show what `car` holds', '', 'No quotes around the name.', 'console.log(car);', '',
             [out('shows RX-7', 'RX-7')], [mistake(r'console\.log\(\s*["\']car', 'With quotes it shows the word car. Remove the quotes.')]),
    ]),
    assignment('Store a city', '''
        Store `"Houston"` in a `const` called `city`, then show it.
    ''', ['Stores `Houston` in `city`', 'Shows `Houston`'],
        'const city = "Houston";\nconsole.log(city);', ['js.const', 'js.log', 'js.string'],
        [probe('Stores `Houston` in `city`', 'city', '"Houston"', 'Write `const city = "Houston";`.'), out('Shows `Houston`', 'Houston')],
        ['`const city = ...;` then log it without quotes.']),
], [('What does const create?', 'A named value that is not reassigned.')])

# ---------------------------------------------------------------- 4
lesson(4, 'let: values that change', 12, ['js.let'], [
    teach('When a value must change', '''
        Use `let` for a variable you'll **reassign** later:

        ```js
        let status = "Loading";
        status = "Ready";
        ```

        Reassigning a `const` is an error (*TypeError: Assignment to constant variable*). Good habit: use `const` by default, `let` only when the value really changes.
    '''),
    read('Before and after', [
        line('let gear = "first";', ''),
        line('console.log(gear);', 'Shows **first**.'),
        line('gear = "second";', 'No `let` this time: we change the existing variable.'),
        line('console.log(gear);', '', ('What does this show?', ['`first`', '`second`'], 1, '')),
    ], output='first\nsecond'),
    teach('Order matters', '''
        A `console.log` shows the value **at that moment**. Change the variable before logging and you see the new value; after, the old one.

        Write `let` only once, when you **create** the variable. Writing `let gear` twice is an error.
    '''),
    read('Changed before logging', [
        line('let level = "Beginner";', ''),
        line('level = "Intermediate";', ''),
        line('console.log(level);', '', ('What does this show?', ['`Beginner`', '`Intermediate`'], 1, '')),
    ], output='Intermediate'),
    quiz(
        ('Which keyword allows reassigning?', ['`const`', '`let`'], 1, ''),
        ('What happens if you reassign a `const`?', ['It works', 'TypeError'], 1, ''),
    ),
    typealong('Status update', '''
        We'll show a status, change it, and show it again:

        ```
        Loading
        Ready
        ```
    ''', ['js.let', 'js.log', 'js.string'], [
        walk('Create `status` with `let`, holding `"Loading"`', 'It will change, so `let`.', '', 'let status = "Loading";', '',
             [probe('status', 'status', '"Loading"', 'Write `let status = "Loading";`.')], [mistake(r'const\s+status', 'It will change later, so use `let`.')]),
        walk('Show `status`', '', '', 'console.log(status);', '', [out('Loading', 'Loading')]),
        walk('Change `status` to `"Ready"`', 'No `let`: the variable already exists.', '', 'status = "Ready";', '',
             [probe('Ready', 'status', '"Ready"', 'Write `status = "Ready";`.')], [mistake(r'let\s+status\s*=\s*"Ready"', 'Only write `let` when creating. Here just `status = "Ready";`.')]),
        walk('Show `status` again', '', '', 'console.log(status);', '', [out('both', 'Loading\nReady')]),
    ]),
    assignment('Score update', '''
        Create `score` with `let` holding `"Zero"` and show it. Change it to `"Ten"` and show it again.
    ''', ['Shows `Zero` then `Ten`', 'Ends with `score` holding `Ten`'],
        'let score = "Zero";\nconsole.log(score);\nscore = "Ten";\nconsole.log(score);', ['js.let', 'js.log', 'js.string'],
        [out('Shows `Zero` then `Ten`', 'Zero\nTen'), probe('Ends with `score` holding `Ten`', 'score', '"Ten"', 'Reassign with `score = "Ten";`.')],
        ['`let` only on the first line.']),
], [('const or let?', 'const by default; let only if you will reassign.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Numbers and maths', 15, ['js.number', 'js.math'], [
    teach('Numbers have no quotes', '''
        Numbers are written without quotes: `12`, `58.4`. JavaScript has one number type for whole numbers and decimals.

        ```js
        const laps = 12;
        console.log(laps * 2);   // 24
        ```

        `"12"` in quotes is a string, not a number.
    '''),
    read('Maths with variables', [
        line('const laps = 12;', ''),
        line('console.log(laps + 3);', 'Works out 12 + 3 first.'),
        line('console.log(laps * 2);', '`*` multiplies.', ('What does this show?', ['`24`', '`122`'], 0, '')),
    ], output='15\n24'),
    teach('Division and remainder', '''
        `/` divides and can give decimals: `7 / 2` is `3.5`.

        `%` gives the **remainder**: `7 % 2` is `1`. It's how you check even/odd or wrap around (lap 13 of a 12-lap cycle).

        `Math.round`, `Math.floor` (down) and `Math.ceil` (up) round numbers.
    '''),
    read('/, % and Math', [
        line('console.log(7 / 2);', ''),
        line('console.log(7 % 2);', 'The remainder.'),
        line('console.log(Math.floor(7 / 2));', 'Rounds down.', ('What does this show?', ['`3`', '`4`'], 0, '')),
    ], output='3.5\n1\n3'),
    quiz(
        ('What is `10 % 3`?', ['`3`', '`1`', '`3.33`'], 1, '10 = 3×3 + 1.'),
        ('What is `Math.ceil(4.1)`?', ['`4`', '`5`'], 1, ''),
    ),
    typealong('Fuel calculator', '''
        We'll work out the fuel for 10 laps and the litres left over from a 64-litre tank in 3-litre laps:

        ```
        30
        1
        ```
    ''', ['js.number', 'js.math', 'js.const', 'js.log'], [
        walk('Store `3` in a `const` called `perLap`', '', 'No quotes for numbers.', 'const perLap = 3;', '', [probe('perLap', 'perLap', '3', 'Write `const perLap = 3;`.')],
             [mistake(r'perLap\s*=\s*["\']', 'With quotes it is text. Numbers have no quotes.')]),
        walk('Show the fuel for `10` laps', '', 'Multiply.', 'console.log(perLap * 10);', '', [out('30', '30')]),
        walk('Show what is left over from `64` litres after whole laps', 'The remainder operator.', '`%`', 'console.log(64 % perLap);', '', [out('both', '30\n1')]),
    ]),
    assignment('Tickets', '''
        Store `4` in a `const` called `tickets`. Show the cost at `5` each, then show whether the number of tickets is even using `% 2` (show the remainder).
    ''', ['Shows `20` then `0`'],
        'const tickets = 4;\nconsole.log(tickets * 5);\nconsole.log(tickets % 2);', ['js.number', 'js.math', 'js.const', 'js.log'],
        [out('Shows `20` then `0`', '20\n0')],
        ['A remainder of 0 means even.']),
], [('What does % give?', 'The remainder after division.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Joining strings', 12, ['js.concat'], [
    teach('+ joins text', '''
        With strings, `+` **joins**:

        ```js
        console.log("Good" + "night");   // Goodnight
        ```

        Nothing is added between the pieces. Put spaces inside the quotes if you want them.
    '''),
    read('Joining with a variable', [
        line('const name = "Ava";', ''),
        line('console.log("Hello, " + name);', 'The space is inside the first string.', ('What does this show?', ['`Hello,Ava`', '`Hello, Ava`'], 1, '')),
    ], output='Hello, Ava'),
    teach('Text + number', '''
        Unlike Python, JavaScript **does** join a string and a number: it turns the number into text automatically.

        ```js
        console.log("Lap " + 3);    // Lap 3
        console.log("1" + 2);       // 12  (careful!)
        ```

        That automatic conversion causes classic bugs: `"1" + 2` is `"12"`, not 3.
    '''),
    read('A surprise', [
        line('console.log("Lap " + 3);', 'Number joined as text.'),
        line('console.log("5" + 5);', '', ('What does this show?', ['`10`', '`55`'], 1, 'A string on one side makes `+` join.')),
    ], output='Lap 3\n55'),
    quiz(
        ('What is `"Race" + "day"`?', ['`Race day`', '`Raceday`'], 1, ''),
        ('What is `"2" + 2`?', ['`4`', '`"22"`'], 1, ''),
    ),
    typealong('Greeting a racer', '''
        ```
        Good luck, Matthew
        Car 7
        ```
    ''', ['js.concat', 'js.const', 'js.log', 'js.string', 'js.number'], [
        walk('Store `"Matthew"` in `racer`', '', '', 'const racer = "Matthew";', '', [probe('racer', 'racer', '"Matthew"', 'Write `const racer = "Matthew";`.')]),
        walk('Show `Good luck, ` joined with `racer`', '', 'Space inside the quotes.', 'console.log("Good luck, " + racer);', '', [out('greeting', 'Good luck, Matthew')],
             [mistake(r'"Good luck,"\s*\+', 'Put the space after the comma inside the quotes.')]),
        walk('Show `Car ` joined with the number `7`', '', '', 'console.log("Car " + 7);', '', [out('both', 'Good luck, Matthew\nCar 7')]),
    ]),
    assignment('Where you live', '''
        Store `"Houston"` in `city` and show `I live in Houston` by joining text with `city`. Then show `Zip ` joined with the number `77001`.
    ''', ['Shows `I live in Houston` then `Zip 77001`'],
        'const city = "Houston";\nconsole.log("I live in " + city);\nconsole.log("Zip " + 77001);', ['js.concat', 'js.const', 'js.log', 'js.string', 'js.number'],
        [out('Shows `I live in Houston` then `Zip 77001`', 'I live in Houston\nZip 77001'), pattern('Shows `I live in Houston` then `Zip 77001`', r'\+\s*city', 'Join with `+ city`.')],
        ['Spaces go inside the quotes.']),
], [('What is "1" + 2 in JavaScript?', '"12": the number is joined as text.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Template literals', 12, ['js.template'], [
    teach('Text with slots', '''
        Backtick strings are **template literals**. Put values straight in with `${ }`:

        ```js
        const lap = 3;
        console.log(`Lap ${lap}`);
        ```

        Much cleaner than lots of `+`. The backtick key is usually top-left, under Esc.
    '''),
    read('Before and after', [
        line('const name = "Ava";', ''),
        line('const laps = 12;', ''),
        line('console.log(name + " ran " + laps + " laps");', 'The + way.'),
        line('console.log(`${name} ran ${laps} laps`);', 'The template way.', ('Same output?', ['Yes', 'No'], 0, '')),
    ], output='Ava ran 12 laps\nAva ran 12 laps'),
    teach('Expressions inside', '''
        Anything inside `${ }` is worked out first: `` `${laps * 2}` ``.

        `.toFixed(2)` shows a number with 2 decimal places: `` `${58.456.toFixed(2)}` `` gives `58.46`.
    '''),
    read('Maths and decimals', [
        line('const price = 19.5;', ''),
        line('console.log(`Two cost ${price * 2}`);', ''),
        line('console.log(`$${price.toFixed(2)}`);', 'The first `$` is just a dollar sign.', ('What does this show?', ['`$19.50`', '`$19.5`'], 0, '')),
    ], output='Two cost 39\n$19.50'),
    quiz(
        ('Which quotes make a template literal?', ['`"..."`', "`'...'`", 'Backticks'], 2, ''),
        ('What does `${2 + 3}` put into the text?', ['`2 + 3`', '`5`'], 1, ''),
    ),
    typealong('Lap summary', '''
        ```
        Ava: lap 3 in 58.46s
        ```
    ''', ['js.template', 'js.const', 'js.log', 'js.string', 'js.number'], [
        walk('Store `"Ava"` in `driver`, `3` in `lap`, `58.4567` in `secs`', '', 'Three `const` lines.', 'const driver = "Ava";\nconst lap = 3;\nconst secs = 58.4567;', '',
             [probe('vars', '[driver, lap, secs]', '["Ava",3,58.4567]', 'Create the three constants.')]),
        walk('Show the summary with one template literal, `secs` to 2 decimals', '', '`${secs.toFixed(2)}`', 'console.log(`${driver}: lap ${lap} in ${secs.toFixed(2)}s`);', '',
             [out('summary', 'Ava: lap 3 in 58.46s')], [mistake(r'console\.log\(\s*"[^"]*\$\{', 'Use backticks, not double quotes, for `${}` to work.')]),
    ]),
    assignment('Receipt line', '''
        Store `"oil"` in `item` and `24.5` in `price`. With one template literal, show `oil costs $24.50`.
    ''', ['Shows `oil costs $24.50`', 'Uses a template literal'],
        'const item = "oil";\nconst price = 24.5;\nconsole.log(`${item} costs $${price.toFixed(2)}`);', ['js.template', 'js.const', 'js.log', 'js.string', 'js.number'],
        [out('Shows `oil costs $24.50`', 'oil costs $24.50'), pattern('Uses a template literal', r'`[^`]*\$\{', 'Use a backtick string with `${}`.')],
        ['`$${...}` shows a dollar sign then the value.']),
], [('How do you put a value inside text?', 'A template literal: `Lap ${n}`.')])

# ---------------------------------------------------------------- 8
lesson(8, 'Types and conversion', 15, ['js.typeof', 'js.convert'], [
    teach('What kind of value?', '''
        `typeof` tells you a value's type as text:

        ```js
        typeof "RX-7"   // "string"
        typeof 255      // "number"
        typeof true     // "boolean"
        ```

        When something behaves strangely (like `"5" + 5`), checking the type is the first debugging step.
    '''),
    read('Checking types', [
        line('console.log(typeof "58");', 'Quotes: a string.'),
        line('console.log(typeof 58);', ''),
        line('console.log(typeof (58 > 50));', 'A comparison gives a boolean.', ('What does this show?', ['`boolean`', '`number`'], 0, '')),
    ], output='string\nnumber\nboolean'),
    teach('Converting', '''
        `Number(text)` turns text into a number; `String(value)` turns anything into text.

        ```js
        Number("58") + 2    // 60
        Number("fast")      // NaN
        ```

        **NaN** means "Not a Number": the conversion failed. Check with `Number.isNaN(x)`.
    '''),
    read('Fixing "5" + 5', [
        line('const typed = "5";', 'Values from forms and files arrive as text.'),
        line('console.log(typed + 5);', 'Joins.'),
        line('console.log(Number(typed) + 5);', 'Adds.'),
        line('console.log(Number.isNaN(Number("fast")));', '', ('What does this show?', ['`true`', '`false`'], 0, '"fast" is not a number.')),
    ], output='55\n10\ntrue'),
    quiz(
        ('What is `typeof 3.5`?', ['`"decimal"`', '`"number"`'], 1, 'JavaScript has one number type.'),
        ('What does `Number("abc")` give?', ['`0`', '`NaN`'], 1, ''),
    ),
    typealong('Adding typed values', '''
        Values from a form arrive as text. We'll convert and add them, and catch a bad one:

        ```
        string
        119
        true
        ```
    ''', ['js.typeof', 'js.convert', 'js.const', 'js.log', 'js.math'], [
        walk('Store `"58"` in `lap1` and `"61"` in `lap2`; show `typeof lap1`', 'They are strings, as from a form.', '', 'const lap1 = "58";\nconst lap2 = "61";\nconsole.log(typeof lap1);', '',
             [out('string', 'string')]),
        walk('Show their numeric sum', 'Convert first, or `+` would join them.', '`Number(...)` on each.', 'console.log(Number(lap1) + Number(lap2));', '',
             [out('sum', 'string\n119')], [mistake(r'console\.log\(\s*lap1\s*\+\s*lap2\s*\)', 'That joins them into "5861". Convert each with `Number()` first.')]),
        walk('Show whether `Number("DNF")` is NaN', '', '`Number.isNaN(...)`', 'console.log(Number.isNaN(Number("DNF")));', '', [out('all', 'string\n119\ntrue')]),
    ]),
    assignment('Price total', '''
        Store `"24"` in `a` and `"9"` in `b` (text). Show `typeof b`, then their numeric sum, then whether `Number("free")` is NaN.
    ''', ['Shows `string`, `33`, `true`'],
        'const a = "24";\nconst b = "9";\nconsole.log(typeof b);\nconsole.log(Number(a) + Number(b));\nconsole.log(Number.isNaN(Number("free")));',
        ['js.typeof', 'js.convert', 'js.const', 'js.log', 'js.math'],
        [out('Shows `string`, `33`, `true`', 'string\n33\ntrue')],
        ['Convert with `Number()` before adding.']),
], [('What is NaN?', '"Not a Number": a failed numeric conversion.')])
