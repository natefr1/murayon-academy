# Bash Module 3: control flow.
MOD[0] = 'sh-m03'

CONCEPTS.update({
    'sh.if': 'if, [[ ]] tests and exit status',
    'sh.loops': 'for and while loops',
    'sh.functions': 'functions and case',
})

lesson(1, 'if and tests', 15, ['sh.if'], [
    teach('Decisions', '''
        ```bash
        if [[ $rpm -gt 7000 ]]; then
          echo "shift"
        elif [[ $rpm -lt 1000 ]]; then
          echo "stall risk"
        else
          echo "ok"
        fi
        ```

        Numbers: `-eq -ne -lt -le -gt -ge`. Strings: `==`, `!=`, `-z` (empty). Files: `-f` (file exists), `-d` (directory). Spaces inside `[[ ]]` are required.
    '''),
    sread('Shift light', [
        line('rpm=7400', ''),
        line('if [[ $rpm -gt 7000 ]]; then echo "shift"; else echo "ok"; fi', '', ('What prints?', ['`shift`', '`ok`'], 0, '')),
        line('[[ -z "$unset_var" ]] && echo "empty"', '`&&` as a short if.'),
    ], output='shift\nempty'),
    teach('Every command is a test', '''
        `if` really checks a command's **exit status**: 0 means success/true. `if grep -q x file; then` works because grep exits 0 when it finds a match.
    '''),
    sread('File tests', [
        line('touch notes.txt', ''),
        line('if [[ -f notes.txt ]]; then echo "file found"; fi', ''),
        line('if [[ -d logs ]]; then echo "logs"; else echo "no logs dir"; fi', '', ('What prints second?', ['`no logs dir`', '`logs`'], 0, '')),
    ], output='file found\nno logs dir'),
    quiz(
        ('Numeric greater-than in [[ ]]?', ['`-gt`', '`>`'], 0, '`>` compares strings inside [[ ]].'),
        ('Exit status for success?', ['0', '1'], 0, ''),
    ),
    typealong('Temperature check', '''
        ```
        coolant 104C: HOT
        ```
    ''', ['sh.if', 'sh.vars'], [
        walk('Set temp=104', '', '', 'temp=104', '', [pattern('temp', r'temp=104', 'Set temp.')]),
        walk('Print HOT above 100, else OK', '', '', 'if [[ $temp -gt 100 ]]; then\n  echo "coolant ${temp}C: HOT"\nelse\n  echo "coolant ${temp}C: OK"\nfi', '', [out('temp', 'coolant 104C: HOT')]),
    ]),
    assignment('Grade a lap', '''
        With `lap=59`, print `fast` if under 60, `ok` if under 65, else `slow`.
    ''', ['Prints `fast`'],
        'lap=59\nif [[ $lap -lt 60 ]]; then\n  echo "fast"\nelif [[ $lap -lt 65 ]]; then\n  echo "ok"\nelse\n  echo "slow"\nfi', ['sh.if'],
        [out('Prints `fast`', 'fast')], ['if / elif / else / fi.']),
], [('What does if test in Bash?', 'The exit status of a command: 0 is true.')])

lesson(2, 'Loops', 15, ['sh.loops'], [
    teach('for and while', '''
        ```bash
        for car in RX7 S13 AE86; do echo "$car"; done
        for i in {1..3}; do echo "$i"; done
        n=3; while [[ $n -gt 0 ]]; do echo "$n"; n=$((n-1)); done
        ```

        `for f in *.txt` loops over files matching a pattern. `break` and `continue` work as in other languages.
    '''),
    sread('Counting laps', [
        line('for i in {1..3}; do echo "lap $i"; done', '', ('How many lines?', ['3', '1'], 0, '')),
        line('n=2; while [[ $n -gt 0 ]]; do echo "T-$n"; n=$((n - 1)); done', ''),
    ], output='lap 1\nlap 2\nlap 3\nT-2\nT-1'),
    teach('Reading lines', '''
        `while IFS= read -r line; do ...; done < file` reads a file line by line safely (keeps spaces and backslashes).
    '''),
    sread('Line by line', [
        line('printf "RX7\\nS13\\n" > cars.txt', '`printf` understands `\\n`.'),
        line('while IFS= read -r car; do echo "car: $car"; done < cars.txt', ''),
    ], output='car: RX7\ncar: S13'),
    quiz(
        ('What does `{1..3}` expand to?', ['`1 2 3`', '`1..3`'], 0, ''),
        ('Safe way to read a file line by line?', ['`while IFS= read -r line`', '`for line in $(cat f)`'], 0, ''),
    ),
    typealong('Total the laps', '''
        ```
        total 183
        ```
    ''', ['sh.loops', 'sh.vars'], [
        walk('Start total at 0', '', '', 'total=0', '', [pattern('total', r'total=0', 'Start at zero.')]),
        walk('Add each lap time and print the total', '', '', 'for t in 61 60 62; do\n  total=$(( total + t ))\ndone\necho "total $total"', '', [out('total', 'total 183')]),
    ]),
    assignment('Even numbers', '''
        Loop from 1 to 8 and print only the even numbers, one per line. Use `continue` to skip the odd ones.
    ''', ['Prints 2, 4, 6, 8 on separate lines'],
        'for i in {1..8}; do\n  if [[ $(( i % 2 )) -ne 0 ]]; then\n    continue\n  fi\n  echo "$i"\ndone', ['sh.loops'],
        [out('Prints 2, 4, 6, 8 on separate lines', '2\n4\n6\n8')], ['i % 2 is 0 for evens.']),
], [('How do you loop over a range?', 'for i in {1..N}; do ...; done')])

lesson(3, 'Functions and case', 15, ['sh.functions'], [
    teach('Functions', '''
        ```bash
        greet() {
          local name="$1"
          echo "hi $name"
        }
        greet Ava
        ```

        Functions take arguments like scripts (`$1`, `$#`). `local` keeps variables inside the function. `return` sets an exit status (0-255); to return data, **echo** it and capture with `$( )`.
    '''),
    sread('Returning data', [
        line('square() { echo $(( $1 * $1 )); }', ''),
        line('s=$(square 7)', ''),
        line('echo "7 squared is $s"', '', ('What prints?', ['`7 squared is 49`', '`7 squared is 0`'], 0, '')),
    ], output='7 squared is 49'),
    teach('case', '''
        `case` matches a value against patterns:

        ```bash
        case "$cmd" in
          start) echo "starting" ;;
          stop|halt) echo "stopping" ;;
          *) echo "unknown" ;;
        esac
        ```
    '''),
    sread('Command dispatch', [
        line('cmd="halt"', ''),
        line('case "$cmd" in start) echo "starting" ;; stop|halt) echo "stopping" ;; *) echo "unknown" ;; esac', '', ('What prints?', ['`stopping`', '`unknown`'], 0, '')),
    ], output='stopping'),
    quiz(
        ('How does a function return text?', ['echo it and capture with $( )', 'return "text"'], 0, ''),
        ('What does `local` do?', ['Keeps a variable inside the function', 'Makes it global'], 0, ''),
    ),
    typealong('Service control', '''
        ```
        engine: started
        engine: stopped
        engine: unknown action 'jump'
        ```
    ''', ['sh.functions', 'sh.if'], [
        walk('Write `control()` that uses case on $1', '', '', 'control() {\n  case "$1" in\n    start) echo "engine: started" ;;\n    stop) echo "engine: stopped" ;;\n    *) echo "engine: unknown action \'$1\'" ;;\n  esac\n}', '', [pattern('fn', r'control\s*\(\)\s*\{', 'Define control().')]),
        walk('Call it three times', '', '', 'control start\ncontrol stop\ncontrol jump', '', [out('control', "engine: started\nengine: stopped\nengine: unknown action 'jump'")]),
    ]),
    assignment('Max of two', '''
        Write `max()` that echoes the larger of `$1` and `$2`, and print `max 7 12`'s result: `12`.
    ''', ['Prints `12`'],
        'max() {\n  if [[ $1 -gt $2 ]]; then\n    echo "$1"\n  else\n    echo "$2"\n  fi\n}\nmax 7 12', ['sh.functions'],
        [out('Prints `12`', '12')], ['Compare with -gt and echo the winner.']),
], [('How do you match many patterns in Bash?', 'case "$x" in pat) ... ;; esac')])
