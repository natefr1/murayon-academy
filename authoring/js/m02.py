# JavaScript Module 2: control flow.
MOD[0] = 'js-m02'

CONCEPTS.update({
    'js.bool': 'true and false',
    'js.compare': 'comparing with === !== < > <= >=',
    'js.input': 'reading what the user typed (Node)',
    'js.if': 'if: run code only when something is true',
    'js.else': 'else and else if',
    'js.logic': '&& || !: combining checks',
    'js.while': 'while loops and n++',
    'js.for': 'for loops',
})

READ = 'const n = Number(require("fs").readFileSync(0, "utf8"));'
BRACE = [mistake(r'\bif\s*[^(\s]', '`if` needs its check in round brackets: `if (x > 1) {`.'),
         mistake(r'\bif\s*\([^)]*[^=!<>]=[^=][^)]*\)', 'Inside a check, compare with `===`. A single `=` stores a value.'),
         mistake(r'\bTrue\b|\bFalse\b', 'In JavaScript, `true` and `false` are lowercase.')]

def jwalk(*a, **k):
    w = walk(*a, **k)
    w['mistakes'] = BRACE + w['mistakes']
    return w

# ---------------------------------------------------------------- 1
lesson(1, 'true and false', 12, ['js.bool'], [
    teach('Yes-or-no values', '''
        JavaScript's two **boolean** values are `true` and `false`, all lowercase, no quotes.

        ```js
        const engineOn = true;
        console.log(engineOn);
        ```

        Booleans answer questions like *is the engine on?* and drive every decision a program makes.
    '''),
    read('Printing booleans', [
        line('console.log(true);', ''),
        line('const lightsOn = false;', ''),
        line('console.log(lightsOn);', '', ('What does this show?', ['`lightsOn`', '`false`'], 1, '')),
    ], output='true\nfalse'),
    teach('Not text', '''
        `"true"` in quotes is a **string**, not a boolean. Check with `typeof`:

        ```js
        typeof true     // "boolean"
        typeof "true"   // "string"
        ```
    '''),
    read('Types', [
        line('console.log(typeof false);', '', ('What does this show?', ['`boolean`', '`string`'], 0, '')),
        line('console.log(typeof "false");', ''),
    ], output='boolean\nstring'),
    quiz(
        ('Which is a boolean?', ['`"true"`', '`true`', '`True`'], 1, ''),
        ('What does `typeof true` give?', ['`"boolean"`', '`"bool"`'], 0, ''),
    ),
    typealong('Engine status', '''
        ```
        true
        ```
    ''', ['js.bool', 'js.const', 'js.log'], [
        jwalk('Store `true` in a `const` called `engineOn`', '', 'Lowercase, no quotes.', 'const engineOn = true;', '',
              [probe('engineOn', 'engineOn', 'true', 'Write `const engineOn = true;`.')], [mistake(r'engineOn\s*=\s*["\']', 'No quotes: booleans are not text.')]),
        jwalk('Show it', '', '', 'console.log(engineOn);', '', [out('true', 'true')]),
    ]),
    assignment('Door status', '''
        Store `false` in a `const` called `doorOpen` and show it.
    ''', ['Stores `false` in `doorOpen`', 'Shows `false`'],
        'const doorOpen = false;\nconsole.log(doorOpen);', ['js.bool', 'js.const', 'js.log'],
        [probe('Stores `false` in `doorOpen`', 'doorOpen', 'false', 'Write `const doorOpen = false;`.'), out('Shows `false`', 'false')],
        ['Lowercase `false`, no quotes.']),
], [('JavaScript booleans?', '`true` and `false`, lowercase.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Comparisons and reading input', 18, ['js.compare', 'js.input'], [
    teach('Comparisons give booleans', '''
        `>`, `<`, `>=`, `<=` compare numbers. For equality use **three** equals signs:

        - `===` "is exactly equal to"
        - `!==` "is not equal to"

        ```js
        console.log(5 > 3);       // true
        console.log(3 === 3);     // true
        ```

        Avoid `==` (two): it converts types first, so `"5" == 5` is true. `===` is strict and predictable.
    '''),
    read('Strict equality', [
        line('const speed = 70;', ''),
        line('console.log(speed >= 65);', ''),
        line('console.log(speed === 70);', ''),
        line('console.log("70" === 70);', 'A string and a number are different types.', ('What does this show?', ['`true`', '`false`'], 1, '')),
    ], output='true\ntrue\nfalse'),
    teach('Reading what the user typed', '''
        In Node, this line reads everything typed into the program and turns it into a number:

        ```js
        const n = Number(require("fs").readFileSync(0, "utf8"));
        ```

        Read it as: *read input (`0` means "the keyboard"), as text (`"utf8"`), then convert to a number.* You don't need to memorise the inside yet. Copy it when you need input.
    '''),
    read('Comparing typed input', [
        line(READ, 'If the user types 20, `n` is 20.'),
        line('console.log(n >= 18);', '', ('With 20 typed, what does this show?', ['`true`', '`false`'], 0, '')),
    ], output='true', stdin='20\n'),
    quiz(
        ('Which is the strict equality operator?', ['`=`', '`==`', '`===`'], 2, ''),
        ('What is `"5" === 5`?', ['`true`', '`false`'], 1, 'Different types.'),
    ),
    typealong('Old enough to drive?', '''
        Read an age and show whether it is 16 or more. For **20**: `true`.
    ''', ['js.compare', 'js.input', 'js.log'], [
        jwalk('Read a number into `n` with the input line', '', 'Copy the line from the lesson.', READ, '',
              [pattern('reads n', r'const\s+n\s*=\s*Number\(\s*require\(\s*"fs"\s*\)\.readFileSync\(\s*0\s*,\s*"utf8"\s*\)\s*\)', 'Use the input line from the lesson.')]),
        jwalk('Show whether `n` is **16 or more**', '', '`>=`', 'console.log(n >= 16);', '',
              [out('20', 'true', stdin='20\n'), out('15', 'false', stdin='15\n'), out('16', 'true', stdin='16\n')],
              [mistake(r'n\s*>\s*16', '"16 or more" includes 16: use `>=`.')]),
    ]),
    assignment('Lucky number', '''
        Read a number into `n` and show whether it is exactly `7` (strict equality).
    ''', ['Shows `true` for `7`', 'Shows `false` for `3`'],
        READ + '\nconsole.log(n === 7);', ['js.compare', 'js.input', 'js.log'],
        [out('Shows `true` for `7`', 'true', stdin='7\n'), out('Shows `false` for `3`', 'false', stdin='3\n')],
        ['Three equals signs.']),
], [('=== vs ==?', '=== is strict (no type conversion); prefer it.')])

# ---------------------------------------------------------------- 3
lesson(3, 'if', 18, ['js.if'], [
    teach('Run code only when true', '''
        ```js
        if (speed > 80) {
          console.log("Slow down");
        }
        ```

        - The check goes in **round brackets**.
        - The code to run goes in **curly braces** `{ }`, a **block**.
        - Indenting the block (2 spaces is common in JS) makes it readable; the braces are what count.
    '''),
    read('When the check is true', [
        line('const speed = 90;', ''),
        line('if (speed > 80) {', '90 > 80 is true.'),
        line('  console.log("Slow down");', 'Inside the block: runs.'),
        line('}', 'End of the block.'),
        line('console.log("Done");', 'After the block: always runs.', ('What shows?', ['`Slow down` then `Done`', 'Only `Done`'], 0, '')),
    ], output='Slow down\nDone'),
    teach('When it is false', '''
        If the check is false, JavaScript skips the whole block and continues after the `}`.

        Every `{` needs a matching `}`. A missing brace is one of the most common syntax errors; the editor highlights pairs to help.
    '''),
    read('Skipped block', [
        line('const speed = 50;', ''),
        line('if (speed > 80) {', 'False.'),
        line('  console.log("Slow down");', 'Skipped.'),
        line('}', ''),
        line('console.log("Done");', '', ('What shows?', ['`Slow down` then `Done`', 'Only `Done`'], 1, '')),
    ], output='Done'),
    quiz(
        ('What surrounds the code inside an if?', ['Round brackets', 'Curly braces'], 1, ''),
        ('What surrounds the check?', ['Round brackets', 'Curly braces'], 0, ''),
    ),
    typealong('Big number detector', '''
        For **150**: `Big number` then `Checked`. For **5**: just `Checked`.
    ''', ['js.if', 'js.compare', 'js.input', 'js.log', 'js.string'], [
        jwalk('Read a number into `n`', '', '', READ, '', [pattern('reads n', r'readFileSync\(\s*0', 'Use the input line.')]),
        jwalk('Write an `if` checking `n > 100` whose block shows **Big number**', '', '`if (...) {`, the log indented, then `}`.',
              'if (n > 100) {\n  console.log("Big number");\n}', '', [out('150', 'Big number', stdin='150\n'), out('5', '', stdin='5\n')]),
        jwalk('After the block, show **Checked**', 'Outside the braces, so it always runs.', '', 'console.log("Checked");', '',
              [out('150', 'Big number\nChecked', stdin='150\n'), out('5', 'Checked', stdin='5\n')]),
    ]),
    assignment('Speed warning', '''
        Read a number into `n`. If it is greater than `65`, show `Too fast`. Then always show `Drive safe`.
    ''', ['`80` → `Too fast`, `Drive safe`', '`50` → `Drive safe`'],
        READ + '\nif (n > 65) {\n  console.log("Too fast");\n}\nconsole.log("Drive safe");', ['js.if', 'js.compare', 'js.input', 'js.log', 'js.string'],
        [out('`80` → `Too fast`, `Drive safe`', 'Too fast\nDrive safe', stdin='80\n'), out('`50` → `Drive safe`', 'Drive safe', stdin='50\n')],
        ['The last log goes after the closing brace.']),
], [('Parts of an if?', '`if (check) { ... }`')])

# ---------------------------------------------------------------- 4
lesson(4, 'else and else if', 18, ['js.else'], [
    teach('The other path', '''
        `else` runs when the check is false. Exactly one block runs:

        ```js
        if (score >= 50) {
          console.log("Pass");
        } else {
          console.log("Try again");
        }
        ```
    '''),
    read('else', [
        line('const score = 30;', ''),
        line('if (score >= 50) {', 'False.'),
        line('  console.log("Pass");', ''),
        line('} else {', ''),
        line('  console.log("Try again");', '', ('What shows?', ['`Pass`', '`Try again`'], 1, '')),
        line('}', ''),
    ], output='Try again'),
    teach('More than two options', '''
        `else if` adds checks in between. JavaScript tests top to bottom and runs the **first** true block only:

        ```js
        if (speed > 100) { ... }
        else if (speed > 60) { ... }
        else { ... }
        ```

        Put the most specific check first.
    '''),
    read('else if', [
        line('const speed = 80;', ''),
        line('if (speed > 100) {', 'False.'),
        line('  console.log("Too fast");', ''),
        line('} else if (speed > 60) {', 'True: first match.'),
        line('  console.log("Cruising");', ''),
        line('} else {', 'Skipped.'),
        line('  console.log("Slow");', ''),
        line('}', '', ('What shows?', ['`Too fast`', '`Cruising`', '`Slow`'], 1, '')),
    ], output='Cruising'),
    quiz(
        ('How many blocks in an if / else if / else chain run?', ['All true ones', 'Only the first true one (or else)'], 1, ''),
        ('Does `else` have a check?', ['Yes', 'No'], 1, ''),
    ),
    typealong('Speed zones', '''
        Over 100 → `Too fast`; over 60 → `Cruising`; otherwise `Slow`.
    ''', ['js.else', 'js.if', 'js.compare', 'js.input', 'js.log', 'js.string'], [
        jwalk('Read a number into `n`', '', '', READ, '', [pattern('reads n', r'readFileSync\(\s*0', 'Use the input line.')]),
        jwalk('`if` `n > 100`, show `Too fast`', 'Highest first.', '', 'if (n > 100) {\n  console.log("Too fast");', 'The block stays open for the next part.',
              [pattern('if', r'if\s*\(\s*n\s*>\s*100\s*\)\s*\{\s*\n\s*console\.log\("Too fast"\);', 'Write the if and its log.')]),
        jwalk('`} else if` `n > 60`, show `Cruising`', '', '', '} else if (n > 60) {\n  console.log("Cruising");', '',
              [pattern('else if', r'\}\s*else\s+if\s*\(\s*n\s*>\s*60\s*\)\s*\{\s*\n\s*console\.log\("Cruising"\);', 'Add the else if.')]),
        jwalk('`} else`, show `Slow`, and close the brace', '', '', '} else {\n  console.log("Slow");\n}', '',
              [out('120', 'Too fast', stdin='120\n'), out('80', 'Cruising', stdin='80\n'), out('40', 'Slow', stdin='40\n')]),
    ]),
    assignment('Sign of a number', '''
        Read `n`. Show `Positive` if above 0, `Negative` if below 0, otherwise `Zero`.
    ''', ['`5` → `Positive`', '`-3` → `Negative`', '`0` → `Zero`'],
        READ + '\nif (n > 0) {\n  console.log("Positive");\n} else if (n < 0) {\n  console.log("Negative");\n} else {\n  console.log("Zero");\n}',
        ['js.else', 'js.if', 'js.compare', 'js.input', 'js.log', 'js.string'],
        [out('`5` → `Positive`', 'Positive', stdin='5\n'), out('`-3` → `Negative`', 'Negative', stdin='-3\n'), out('`0` → `Zero`', 'Zero', stdin='0\n')],
        ['if / else if / else.']),
], [('else if order?', 'Top to bottom; the first true block runs.')])

# ---------------------------------------------------------------- 5
lesson(5, '&&, || and !', 15, ['js.logic'], [
    teach('Combining checks', '''
        - `&&` (and): true only if **both** sides are true.
        - `||` (or): true if **at least one** side is true.
        - `!` (not): flips true and false.

        ```js
        if (age >= 13 && age <= 19) { ... }
        ```
    '''),
    read('&& and ||', [
        line('const age = 16;', ''),
        line('console.log(age >= 13 && age <= 19);', 'Both true.'),
        line('console.log(age < 5 || age > 60);', 'Both false.', ('What does this show?', ['`true`', '`false`'], 1, '')),
    ], output='true\nfalse'),
    teach('not', '''
        `!` reverses a boolean: `!true` is `false`.

        ```js
        const raining = false;
        if (!raining) {
          console.log("Track day!");
        }
        ```
    '''),
    read('!', [
        line('const raining = false;', ''),
        line('console.log(!raining);', '', ('What does this show?', ['`true`', '`false`'], 0, '')),
    ], output='true'),
    quiz(
        ('`true && false` is...', ['`true`', '`false`'], 1, ''),
        ('`false || true` is...', ['`true`', '`false`'], 0, ''),
    ),
    typealong('Teen check', '''
        13 to 19 → `Teen`; otherwise `Not a teen`.
    ''', ['js.logic', 'js.if', 'js.else', 'js.compare', 'js.input', 'js.log', 'js.string'], [
        jwalk('Read a number into `n`', '', '', READ, '', [pattern('reads n', r'readFileSync\(\s*0', 'Use the input line.')]),
        jwalk('If `n` is at least 13 **and** at most 19 show `Teen`, else `Not a teen`', '', '`&&` between two comparisons.',
              'if (n >= 13 && n <= 19) {\n  console.log("Teen");\n} else {\n  console.log("Not a teen");\n}', '',
              [out('16', 'Teen', stdin='16\n'), out('25', 'Not a teen', stdin='25\n'), out('13', 'Teen', stdin='13\n'), out('10', 'Not a teen', stdin='10\n')],
              [mistake(r'\|\|', '`||` is true for almost everyone. Both conditions must hold: `&&`.')]),
    ]),
    assignment('In range', '''
        Read `n`. Show `In range` if it is at least 1 **and** at most 10, otherwise `Out of range`.
    ''', ['`5`, `1`, `10` → `In range`', '`0`, `11` → `Out of range`'],
        READ + '\nif (n >= 1 && n <= 10) {\n  console.log("In range");\n} else {\n  console.log("Out of range");\n}',
        ['js.logic', 'js.if', 'js.else', 'js.compare', 'js.input', 'js.log', 'js.string'],
        [out('`5`, `1`, `10` → `In range`', 'In range', stdin='5\n'), out('`5`, `1`, `10` → `In range`', 'In range', stdin='1\n'), out('`5`, `1`, `10` → `In range`', 'In range', stdin='10\n'),
         out('`0`, `11` → `Out of range`', 'Out of range', stdin='0\n'), out('`0`, `11` → `Out of range`', 'Out of range', stdin='11\n')],
        ['`&&` joins the two checks.']),
], [('&& vs ||?', '&&: both true. ||: at least one true.')])

# ---------------------------------------------------------------- 6
lesson(6, 'while loops', 18, ['js.while'], [
    teach('Updating a variable from itself', '''
        `count = count + 1` adds 1 to `count`. JavaScript has shortcuts:

        ```js
        count += 1;   // same thing
        count++;      // add exactly 1
        count--;      // subtract 1
        ```

        The variable must be a `let`, because it changes.
    '''),
    read('Counting by hand', [
        line('let count = 1;', ''),
        line('count++;', '2'),
        line('count += 5;', '7'),
        line('console.log(count);', '', ('What does this show?', ['`7`', '`6`'], 0, '')),
    ], output='7'),
    teach('while repeats', '''
        ```js
        let count = 1;
        while (count <= 3) {
          console.log(count);
          count++;
        }
        ```

        The block repeats **while** the check is true. Something inside must change, or the loop never ends.
    '''),
    read('A loop step by step', [
        line('let count = 1;', ''),
        line('while (count <= 3) {', 'Checked before every round.'),
        line('  console.log(count);', ''),
        line('  count++;', 'Without this, it never stops.'),
        line('}', '', ('What shows?', ['`1` `2` `3`', '`1` forever'], 0, '')),
    ], output='1\n2\n3'),
    quiz(
        ('What does `x++` do?', ['Doubles x', 'Adds 1 to x'], 1, ''),
        ('Why must something change inside a while loop?', ['Style', 'Otherwise it never ends'], 1, ''),
    ),
    typealong('Countdown', '''
        ```
        3
        2
        1
        Go!
        ```
    ''', ['js.while', 'js.let', 'js.compare', 'js.log', 'js.string'], [
        jwalk('Create `n` with `let`, holding `3`', '', '', 'let n = 3;', '', [probe('n', 'n', '3', 'Write `let n = 3;`.')]),
        jwalk('Write a `while` loop that runs while `n > 0`, showing `n` then doing `n--`', '', '', 'while (n > 0) {\n  console.log(n);\n  n--;\n}', '',
              [out('countdown', '3\n2\n1')]),
        jwalk('After the loop, show `Go!`', '', '', 'console.log("Go!");', '', [out('go', '3\n2\n1\nGo!')]),
    ]),
    assignment('Count to five', '''
        Using a `while` loop, show `1` to `5`, each on its own line.
    ''', ['Shows 1 to 5', 'Uses while'],
        'let count = 1;\nwhile (count <= 5) {\n  console.log(count);\n  count++;\n}', ['js.while', 'js.let', 'js.compare', 'js.log'],
        [out('Shows 1 to 5', '1\n2\n3\n4\n5'), pattern('Uses while', r'\bwhile\s*\(', 'Use a `while` loop.')],
        ['Start at 1; loop while `<= 5`.']),
], [('When does a while loop stop?', 'When its check becomes false.')])

# ---------------------------------------------------------------- 7
lesson(7, 'for loops', 15, ['js.for'], [
    teach('Counting loops in one line', '''
        A `for` loop puts the counter's start, check and step in one line:

        ```js
        for (let i = 1; i <= 3; i++) {
          console.log(i);
        }
        ```

        `let i = 1` runs once; `i <= 3` is checked before each round; `i++` runs after each round.
    '''),
    read('Three parts', [
        line('for (let i = 0; i < 3; i++) {', 'i = 0, 1, 2.'),
        line('  console.log(i);', ''),
        line('}', '', ('What shows?', ['`0` `1` `2`', '`1` `2` `3`'], 0, '')),
    ], output='0\n1\n2'),
    teach('Using the counter', '''
        `i` is a normal variable inside the block: do maths with it.

        ```js
        for (let lap = 1; lap <= 3; lap++) {
          console.log(`Lap ${lap}`);
        }
        ```

        You can count by other steps: `i += 2` counts in twos.
    '''),
    read('Stepping by 5', [
        line('for (let rpm = 5000; rpm <= 6000; rpm += 500) {', ''),
        line('  console.log(rpm);', ''),
        line('}', '', ('How many lines?', ['3', '2'], 0, '5000, 5500, 6000.')),
    ], output='5000\n5500\n6000'),
    quiz(
        ('In `for (let i = 0; i < 4; i++)`, how many rounds?', ['3', '4', '5'], 1, '0, 1, 2, 3.'),
        ('When does `i++` run?', ['Before each round', 'After each round'], 1, ''),
    ),
    typealong('Even numbers', '''
        ```
        2
        4
        6
        8
        10
        ```
    ''', ['js.for', 'js.math', 'js.log'], [
        jwalk('Loop `i` from 1 to 5 and show `i * 2`', '', '`for (let i = 1; i <= 5; i++) { ... }`', 'for (let i = 1; i <= 5; i++) {\n  console.log(i * 2);\n}', '',
              [out('evens', '2\n4\n6\n8\n10')], [mistake(r'i\s*<\s*5\s*;', '`i < 5` stops at 4. Use `i <= 5`.')]),
    ]),
    assignment('Times three', '''
        Using a `for` loop, show `3`, `6`, `9`, `12`.
    ''', ['Shows 3, 6, 9, 12', 'Uses for'],
        'for (let i = 1; i <= 4; i++) {\n  console.log(i * 3);\n}', ['js.for', 'js.math', 'js.log'],
        [out('Shows 3, 6, 9, 12', '3\n6\n9\n12'), pattern('Uses for', r'\bfor\s*\(', 'Use a `for` loop.')],
        ['i from 1 to 4, times 3.']),
], [('Three parts of a for loop?', 'Start; check; step.')])
