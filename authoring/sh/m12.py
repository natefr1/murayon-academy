# Bash Module 12: secure shell development.
MOD[0] = 'sh-m12'

CONCEPTS.update({
    'sh.arrays': 'arrays and safe argument lists',
    'sh.mktemp': 'temporary files with mktemp',
    'sh.validate': 'validating input with [[ =~ ]]',
})

lesson(1, 'Arrays and injection', 15, ['sh.arrays'], [
    teach('Never build commands from strings', '''
        `eval "ls $user_input"` lets input like `; rm -rf ~` run. Instead, keep arguments in an **array** and expand it with `"${args[@]}"`: each element stays one argument, whatever it contains.

        ```bash
        files=("my notes.txt" "plan.md")
        echo "${#files[@]} files"
        for f in "${files[@]}"; do echo "$f"; done
        files+=("new.txt")
        ```
    '''),
    sread('Arrays', [
        line('cars=("RX-7 FC" "S13" "AE86")', ''),
        line('echo "${#cars[@]} cars, first: ${cars[0]}"', '', ('What prints?', ['`3 cars, first: RX-7 FC`', '`4 cars, first: RX-7`'], 0, '')),
        line('for c in "${cars[@]}"; do echo "- $c"; done', ''),
    ], output='3 cars, first: RX-7 FC\n- RX-7 FC\n- S13\n- AE86'),
    teach('Building argument lists', '''
        Add options conditionally: `args=(-s); [[ $verbose == 1 ]] && args+=(-v); curl "${args[@]}" "$url"`. No quoting puzzles, no injection.
    '''),
    sread('Hostile input stays data', [
        line("input='x; echo HACKED'", ''),
        line('args=(--name "$input")', ''),
        line('printf "[%s]\\n" "${args[@]}"', 'Each element printed in brackets.', ('How many bracketed lines?', ['2', '4'], 0, '')),
    ], output='[--name]\n[x; echo HACKED]'),
    quiz(
        ('Why avoid `eval` with user input?', ['Input can run as commands', 'eval is slow'], 0, ''),
        ('How many items in `a=("x y" z)`?', ['2', '3'], 0, ''),
    ),
    typealong('rsync argument builder', '''
        ```
        [-a]
        [--delete]
        [--exclude=*.log]
        [my site/]
        ```
    ''', ['sh.arrays', 'sh.if'], [
        walk('Start an args array with `-a`, add `--delete` when mirror=1', '', '', 'mirror=1\nargs=(-a)\n[[ $mirror == 1 ]] && args+=(--delete)', '', [pattern('args', r'args\+=\(--delete\)', 'Append with +=.')]),
        walk('Add an exclude and a source folder with a space, then print each argument', '', '', 'args+=("--exclude=*.log" "my site/")\nprintf "[%s]\\n" "${args[@]}"', '', [out('args', '[-a]\n[--delete]\n[--exclude=*.log]\n[my site/]')]),
    ]),
    assignment('Array total', '''
        Store lap times `(61 59 63)` in an array and print `3 laps, total 183`.
    ''', ['Prints `3 laps, total 183`'],
        'laps=(61 59 63)\ntotal=0\nfor t in "${laps[@]}"; do\n  total=$(( total + t ))\ndone\necho "${#laps[@]} laps, total $total"', ['sh.arrays'],
        [out('Prints `3 laps, total 183`', '3 laps, total 183')], ['${#a[@]} is the count.']),
], [('How do you expand an array safely?', '"${arr[@]}": each element stays one argument.')])

lesson(2, 'Temporary files', 12, ['sh.mktemp'], [
    teach('Predictable names are a hole', '''
        `/tmp/myscript.tmp` can be pre-created by another user as a symlink to something you'll overwrite. Use `mktemp`, which makes a unique file with private permissions, and clean it up with a trap:

        ```bash
        tmp=$(mktemp)
        trap 'rm -f "$tmp"' EXIT
        ```

        `mktemp -d` makes a private directory.
    '''),
    sread('mktemp', [
        line('tmp=$(mktemp)', ''),
        line('trap \'rm -f "$tmp"\' EXIT', ''),
        line('echo "secret" > "$tmp"', ''),
        line('[[ -f $tmp ]] && echo "temp file exists, unique name: ${tmp##*/tmp.}" | sed "s/: .*/: yes/"', 'The name is random, so we only confirm it.', ('What prints?', ['`temp file exists, unique name: yes`', 'The path'], 0, '')),
    ], output='temp file exists, unique name: yes'),
    teach('Atomic writes', '''
        Write to a temp file in the same folder, then `mv` it over the target. `mv` within a filesystem is atomic: readers see the old file or the new one, never half a file.
    '''),
    sread('Atomic replace', [
        line('echo "v1" > config.json', ''),
        line('t=$(mktemp ./config.XXXXXX) && echo "v2" > "$t" && mv "$t" config.json', 'XXXXXX is replaced with random characters.'),
        line('cat config.json', '', ('What prints?', ['`v2`', '`v1`'], 0, '')),
    ], output='v2'),
    quiz(
        ('Why not use `/tmp/myscript.tmp`?', ['Another user can pre-create or link it', 'It is too long'], 0, ''),
        ('Why write to a temp file then mv?', ['The replace is atomic', 'mv is faster than echo'], 0, ''),
    ),
    typealong('Safe config update', '''
        ```
        port=9090
        temp cleaned: yes
        ```
    ''', ['sh.mktemp', 'sh.awk'], [
        walk('Create the config and a temp file next to it', '', '', 'echo "port=8080" > app.conf\nt=$(mktemp ./app.XXXXXX)', '', [pattern('mktemp', r'mktemp\s+\./app\.XXXXXX', 'Use mktemp with a template.')]),
        walk('Rewrite into the temp file, move it over, and check nothing is left behind', '', '', 'sed "s/8080/9090/" app.conf > "$t"\nmv "$t" app.conf\ncat app.conf\nleft=$(ls app.?????? 2>/dev/null | wc -l)\necho "temp cleaned: $([[ $left -eq 0 ]] && echo yes || echo no)"', '', [out('atomic', 'port=9090\ntemp cleaned: yes')]),
    ]),
    assignment('Temp dir', '''
        Make a private directory with `mktemp -d`, create `a.txt` inside it, print `1 file`, and remove the directory with `rm -r`.
    ''', ['Prints `1 file`'],
        'd=$(mktemp -d)\ntouch "$d/a.txt"\necho "$(ls "$d" | wc -l) file"\nrm -r "$d"', ['sh.mktemp'],
        [out('Prints `1 file`', '1 file')], ['mktemp -d prints the path.']),
], [('What does mktemp give you?', 'A uniquely named file with private permissions.')])

lesson(3, 'Validating input', 15, ['sh.validate'], [
    teach('Allow-lists with =~', '''
        `[[ $x =~ regex ]]` tests a regular expression (extended syntax, unquoted on the right):

        ```bash
        if [[ $user =~ ^[a-z_][a-z0-9_-]{2,31}$ ]]; then ...
        ```

        Validate anything that ends up in a path, a command, SQL, or a URL. Reject by default; accept only what matches. `BASH_REMATCH` holds the captured groups.
    '''),
    sread('Captures', [
        line('v="v2.14.3"', ''),
        line('if [[ $v =~ ^v([0-9]+)\\.([0-9]+)\\.([0-9]+)$ ]]; then echo "major ${BASH_REMATCH[1]} minor ${BASH_REMATCH[2]}"; fi', '', ('What prints?', ['`major 2 minor 14`', '`major v2 minor 14`'], 0, '')),
    ], output='major 2 minor 14'),
    teach('Path traversal', '''
        A filename like `../../etc/passwd` escapes your folder. Reject names containing `/` or starting with `.` before using them in a path.
    '''),
    sread('Safe filenames', [
        line('safe_name() { [[ $1 =~ ^[A-Za-z0-9_][A-Za-z0-9_.-]*$ ]]; }', ''),
        line('for n in report.pdf ../../etc/passwd .bashrc; do safe_name "$n" && echo "ok $n" || echo "reject $n"; done', ''),
    ], output='ok report.pdf\nreject ../../etc/passwd\nreject .bashrc'),
    quiz(
        ('Where are regex groups stored?', ['`BASH_REMATCH`', '`$1`'], 0, ''),
        ('Allow-list or block-list?', ['Allow-list', 'Block-list'], 0, ''),
    ),
    typealong('Hostname validator', '''
        ```
        ok: web-01
        reject: web_01;reboot
        reject: -bad
        ```
    ''', ['sh.validate', 'sh.loops', 'sh.functions'], [
        walk('Write `valid_host()` allowing letters, digits and inner hyphens', '', '', 'valid_host() {\n  [[ $1 =~ ^[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?$ ]]\n}', '', [pattern('host', r'valid_host\s*\(\)', 'Define valid_host().')]),
        walk('Check three names', '', '', 'for h in "web-01" "web_01;reboot" "-bad"; do\n  if valid_host "$h"; then echo "ok: $h"; else echo "reject: $h"; fi\ndone', '', [out('hosts', 'ok: web-01\nreject: web_01;reboot\nreject: -bad')]),
    ]),
    assignment('Port check', '''
        Write `valid_port()` that accepts only digits and values 1..65535. Print results for `443` and `99999` as `443 ok` and `99999 bad`.
    ''', ['Prints `443 ok` then `99999 bad`'],
        'valid_port() {\n  [[ $1 =~ ^[0-9]+$ ]] && (( $1 >= 1 && $1 <= 65535 ))\n}\nfor p in 443 99999; do\n  if valid_port "$p"; then echo "$p ok"; else echo "$p bad"; fi\ndone', ['sh.validate'],
        [out('Prints `443 ok` then `99999 bad`', '443 ok\n99999 bad')], ['Regex first, then the range.']),
], [('How do you test a regex in Bash?', '[[ $x =~ ^pattern$ ]]')])
