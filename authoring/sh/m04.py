# Bash Module 4: streams.
MOD[0] = 'sh-m04'

CONCEPTS.update({
    'sh.redirect': 'redirection: >, >>, <, 2>',
    'sh.pipes': 'pipes',
    'sh.heredoc': 'here-documents and exit codes',
})

lesson(1, 'Redirection', 12, ['sh.redirect'], [
    teach('Three streams', '''
        Every program has **stdin** (0), **stdout** (1) and **stderr** (2).

        | syntax | meaning |
        |---|---|
        | `cmd > f` | stdout to a file (overwrite) |
        | `cmd >> f` | append |
        | `cmd < f` | stdin from a file |
        | `cmd 2> f` | stderr to a file |
        | `cmd > f 2>&1` | both to the file |
        | `cmd 2>/dev/null` | throw errors away |
    '''),
    sread('Append vs overwrite', [
        line('echo "lap 1" > log.txt', ''),
        line('echo "lap 2" >> log.txt', ''),
        line('echo "reset" > log.txt', ''),
        line('cat log.txt', '', ('What prints?', ['`reset`', 'All three lines'], 0, '`>` replaced the file.')),
    ], output='reset'),
    teach('Separating errors', '''
        Errors go to stderr, so `ls missing > out.txt` still shows the error on screen. Redirect it with `2>`.
    '''),
    sread('stderr', [
        line('ls no_such_file 2> err.txt', 'The error goes into err.txt.'),
        line('echo "errors logged: $(wc -l < err.txt)"', '', ('What prints?', ['`errors logged: 1`', '`errors logged: 0`'], 0, '')),
    ], output='errors logged: 1'),
    quiz(
        ('What does `>>` do?', ['Appends', 'Overwrites'], 0, ''),
        ('Which number is stderr?', ['2', '1'], 0, ''),
    ),
    typealong('Session log', '''
        ```
        boot
        connect
        ```
    ''', ['sh.redirect', 'sh.files'], [
        walk('Write `boot` to session.log', '', '', 'echo "boot" > session.log', '', [pattern('write', r'echo\s+"?boot"?\s*>\s*session\.log', 'Use >.')]),
        walk('Append `connect`', '', '', 'echo "connect" >> session.log', '', [pattern('append', r'>>\s*session\.log', 'Use >>.')]),
        walk('Print the log', '', '', 'cat session.log', '', [out('log', 'boot\nconnect')]),
    ]),
    assignment('Quiet errors', '''
        Try `ls ghost.txt`, discarding its error with `2>/dev/null`, and print `done` after it.
    ''', ['Prints only `done`'],
        'ls ghost.txt 2>/dev/null\necho "done"', ['sh.redirect'],
        [out('Prints only `done`', 'done')], ['/dev/null swallows anything.']),
], [('How do you send both stdout and stderr to a file?', 'cmd > file 2>&1')])

lesson(2, 'Pipes', 12, ['sh.pipes'], [
    teach('Chaining programs', '''
        `a | b` sends a's stdout into b's stdin. Small tools chained together do big jobs:

        ```bash
        cat access.log | grep 404 | wc -l
        ```

        Each tool does one thing well: that's the Unix philosophy.
    '''),
    sread('Count matches', [
        line('printf "ok\\nfail\\nok\\nok\\n" > results.txt', ''),
        line('grep ok results.txt | wc -l', '', ('What prints?', ['`3`', '`4`'], 0, '')),
    ], output='3'),
    teach('sort and head', '''
        `sort -n` sorts numerically, `head -n 1` keeps the first line. `sort -n | head -n 1` finds the minimum.
    '''),
    sread('Fastest lap', [
        line('printf "61.8\\n60.9\\n61.4\\n" | sort -n | head -n 1', '', ('What prints?', ['`60.9`', '`61.8`'], 0, '')),
    ], output='60.9'),
    quiz(
        ('What does `|` connect?', ["Left stdout to right stdin", 'Two files'], 0, ''),
        ('Minimum of a list of numbers?', ['`sort -n | head -n 1`', '`sort | tail -n 1`'], 0, ''),
    ),
    typealong('Top speed', '''
        ```
        top: 182
        ```
    ''', ['sh.pipes', 'sh.args'], [
        walk('Store speeds in a file', '', '', 'printf "140\\n182\\n175\\n" > speeds.txt', '', [pattern('file', r'speeds\.txt', 'Write speeds.txt.')]),
        walk('Find the maximum with sort -n and tail', '', '', 'echo "top: $(sort -n speeds.txt | tail -n 1)"', '', [out('top', 'top: 182')]),
    ]),
    assignment('Count lines', '''
        Pipe `printf "a\\nb\\nc\\n"` into `grep -v b | wc -l` to count the lines that do not contain `b`.
    ''', ['Prints `2`'],
        'printf "a\\nb\\nc\\n" | grep -v b | wc -l', ['sh.pipes'],
        [out('Prints `2`', '2')], ['grep -v inverts the match.']),
], [('What is the Unix philosophy?', 'Small tools that do one thing, chained with pipes.')])

lesson(3, 'Here-docs and exit codes', 12, ['sh.heredoc'], [
    teach('Multi-line input', '''
        A **here-document** feeds lines into a command:

        ```bash
        cat > config.ini <<EOF
        port=8080
        host=$HOSTNAME
        EOF
        ```

        `<<'EOF'` (quoted) disables expansion inside. Great for config files and templates.
    '''),
    sread('Writing a config', [
        line("cat > app.conf <<'EOF'\nmode=race\nlimit=7500\nEOF", 'Three lines go into app.conf.'),
        line('grep limit app.conf', '', ('What prints?', ['`limit=7500`', '`mode=race`'], 0, '')),
    ], output='limit=7500'),
    teach('Exit codes', '''
        `$?` holds the last command's exit status. Scripts end with `exit N`; 0 is success. `cmd1 && cmd2` runs cmd2 on success, `cmd1 || cmd2` on failure.
    '''),
    sread('$?', [
        line('echo "mode=race" > app.conf', ''),
        line('grep -q turbo app.conf', '`-q` is quiet; we only want the status.'),
        line('echo "status $?"', '', ('What prints (no turbo in the file)?', ['`status 1`', '`status 0`'], 0, '')),
        line('true && echo "true succeeded"', ''),
    ], output='status 1\ntrue succeeded'),
    quiz(
        ('What does `<<\'EOF\'` do?', ['A here-doc with no expansion', 'Reads a file named EOF'], 0, ''),
        ('Which variable holds the last exit status?', ['`$?`', '`$!`'], 0, ''),
    ),
    typealong('Inventory check', '''
        ```
        in stock: brakes
        missing: clutch
        ```
    ''', ['sh.heredoc', 'sh.if', 'sh.redirect'], [
        walk('Write an inventory file with a here-doc', '', '', "cat > stock.txt <<'EOF'\nbrakes\ntires\nEOF", '', [pattern('heredoc', r"<<'?EOF'?", 'Use a here-doc.')]),
        walk('Check two items with grep -q', '', '', 'for item in brakes clutch; do\n  if grep -q "$item" stock.txt; then\n    echo "in stock: $item"\n  else\n    echo "missing: $item"\n  fi\ndone', '', [out('stock', 'in stock: brakes\nmissing: clutch')]),
    ]),
    assignment('Status report', '''
        Run `ls nope 2>/dev/null`, save `$?` in `rc`, and print `rc=2` (ls uses 2 for a missing file).
    ''', ['Prints `rc=2`'],
        'ls nope 2>/dev/null\nrc=$?\necho "rc=$rc"', ['sh.heredoc'],
        [out('Prints `rc=2`', 'rc=2')], ['Save $? immediately.']),
], [('What does && do?', 'Runs the next command only if the previous one succeeded.')])
