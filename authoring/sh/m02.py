# Bash Module 2: shell syntax.
MOD[0] = 'sh-m02'

CONCEPTS.update({
    'sh.vars': 'variables and $name',
    'sh.quoting': 'single vs double quotes',
    'sh.args': 'script arguments and command substitution',
})

lesson(1, 'Variables', 12, ['sh.vars'], [
    teach('name=value', '''
        ```bash
        car="RX-7"
        echo "$car"
        ```

        - **No spaces** around `=`.
        - Read a variable with `$car` (or `${car}` when it touches other text: `${car}s`).
        - Everything is text; `$(( ))` does integer maths: `$(( 3 + 4 ))`.
    '''),
    sread('Variables and maths', [
        line('car="RX-7"', ''),
        line('laps=3', ''),
        line('echo "$car did $laps laps"', ''),
        line('echo "total: $(( laps * 2 ))"', '', ('What prints?', ['`total: 6`', '`total: laps * 2`'], 0, '')),
    ], output='RX-7 did 3 laps\ntotal: 6'),
    teach('Braces', '''
        `"$cars"` looks for a variable named `cars`. Use `"${car}s"` to add text right after a variable.
    '''),
    sread('Braces', [
        line('part="turbo"', ''),
        line('echo "two ${part}s"', '', ('What prints?', ['`two turbos`', '`two `'], 0, '')),
        line('laps=$(( laps + 1 )); echo "$laps"', 'An unset variable counts as 0 in arithmetic.'),
    ], output='two turbos\n1'),
    quiz(
        ('Which line is valid?', ['`x=5`', '`x = 5`'], 0, ''),
        ('How do you add numbers?', ['`$(( a + b ))`', '`$a + $b`'], 0, ''),
    ),
    typealong('Fuel math', '''
        ```
        tank 50 L, used 18 L, left 32 L
        ```
    ''', ['sh.vars'], [
        walk('Set tank=50 and used=18', '', '', 'tank=50\nused=18', '', [pattern('vars', r'tank=50[\s\S]*used=18', 'Set both.')]),
        walk('Print what is left', '', '', 'echo "tank $tank L, used $used L, left $(( tank - used )) L"', '', [out('fuel', 'tank 50 L, used 18 L, left 32 L')]),
    ]),
    assignment('Lap average', '''
        Set `total=183` and `laps=3` and print `avg 61` using integer division.
    ''', ['Prints `avg 61`'],
        'total=183\nlaps=3\necho "avg $(( total / laps ))"', ['sh.vars'],
        [out('Prints `avg 61`', 'avg 61')], ['$(( a / b )) is integer division.']),
], [('Why no spaces around = in Bash?', '`x = 5` runs a command named x with arguments = and 5.')])

lesson(2, 'Quoting', 12, ['sh.quoting'], [
    teach('Single vs double', '''
        - `"double"`: variables and `$( )` expand, spaces preserved.
        - `'single'`: completely literal, nothing expands.
        - `\\$`: escapes one character.

        Always wrap variables in double quotes: `"$file"`. Unquoted, a value with spaces splits into several arguments, the most common source of shell bugs.
    '''),
    sread('Expansion rules', [
        line('name="Ava"', ''),
        line('echo "hi $name"', ''),
        line("echo 'hi $name'", '', ('What prints?', ['`hi $name`', '`hi Ava`'], 0, 'Single quotes are literal.')),
    ], output='hi Ava\nhi $name'),
    teach('Word splitting', '''
        `f="my notes.txt"; touch $f` creates **two** files, `my` and `notes.txt`. `touch "$f"` creates one. Quote every expansion unless you deliberately want splitting.
    '''),
    sread('Quote your variables', [
        line('f="my notes.txt"', ''),
        line('touch "$f"', ''),
        line('ls', '', ('How many files besides main.sh?', ['One: `my notes.txt`', 'Two'], 0, '')),
    ], output='main.sh\nmy notes.txt'),
    quiz(
        ("What does `echo '$HOME'` print?", ['`$HOME`', 'Your home path'], 0, ''),
        ('Why quote `"$file"`?', ['So spaces do not split it', 'For speed'], 0, ''),
    ),
    typealong('Price tag', '''
        ```
        Part: cold air intake
        Price: $249
        ```
    ''', ['sh.quoting', 'sh.vars'], [
        walk('Store `cold air intake` in `part` and print it with double quotes', '', '', 'part="cold air intake"\necho "Part: $part"', '', [out('part', 'Part: cold air intake')]),
        walk('Print a literal dollar sign using single quotes', '', '', "echo 'Price: $249'", '', [out('price', 'Part: cold air intake\nPrice: $249')]),
    ]),
    assignment('Literal and expanded', '''
        Set `user="nate"` and print `user is nate` and then the literal text `$user`.
    ''', ['Prints `user is nate` then `$user`'],
        'user="nate"\necho "user is $user"\necho \'$user\'', ['sh.quoting'],
        [out('Prints `user is nate` then `$user`', 'user is nate\n$user')], ['Double expands, single does not.']),
], [('Single vs double quotes?', 'Double quotes expand variables; single quotes are literal.')])

lesson(3, 'Arguments and substitution', 15, ['sh.args'], [
    teach('Inputs to a script', '''
        | variable | meaning |
        |---|---|
        | `$1`, `$2` … | positional arguments |
        | `$#` | how many |
        | `"$@"` | all of them, each kept separate |
        | `${1:-default}` | `$1`, or a default if empty |

        `$(command)` runs a command and inserts its output: `today=$(date +%F)`.
    '''),
    sread('set -- fakes arguments', [
        line('set -- RX-7 FC3S 1989', '`set --` sets $1, $2, $3 (handy for practice).'),
        line('echo "$# args, first $1, last $3"', '', ('What prints?', ['`3 args, first RX-7, last 1989`', '`0 args`'], 0, '')),
        line('echo "missing: ${4:-none}"', ''),
    ], output='3 args, first RX-7, last 1989\nmissing: none'),
    teach('Command substitution', '''
        `$( )` captures output. `n=$(ls | wc -l)` counts files. Quote it: `"$(cmd)"`.
    '''),
    sread('Capturing output', [
        line('upper=$(echo "spintech" | tr a-z A-Z)', '`tr` translates characters.'),
        line('echo "app: $upper"', '', ('What prints?', ['`app: SPINTECH`', '`app: spintech`'], 0, '')),
    ], output='app: SPINTECH'),
    quiz(
        ('What does `$#` hold?', ['The number of arguments', 'The script name'], 0, ''),
        ('What does `${1:-x}` give when $1 is empty?', ['`x`', 'An error'], 0, ''),
    ),
    typealong('Greeter', '''
        ```
        hello, Ava (1 args)
        hello, guest
        ```
    ''', ['sh.args', 'sh.vars'], [
        walk('Fake one argument and greet it with the count', '', '', 'set -- Ava\necho "hello, $1 ($# args)"', '', [out('greet', 'hello, Ava (1 args)')]),
        walk('Clear the arguments and greet with a default', '`set --` with nothing clears them.', '', 'set --\necho "hello, ${1:-guest}"', '', [out('default', 'hello, Ava (1 args)\nhello, guest')]),
    ]),
    assignment('Count words', '''
        Use `set -- turbo intercooler bov` and print `3 parts: turbo intercooler bov` using `$#` and `"$@"`.
    ''', ['Prints `3 parts: turbo intercooler bov`'],
        'set -- turbo intercooler bov\necho "$# parts: $@"', ['sh.args'],
        [out('Prints `3 parts: turbo intercooler bov`', '3 parts: turbo intercooler bov')], ['$# and $@.']),
], [('What does $(cmd) do?', 'Runs cmd and inserts its output.')])
