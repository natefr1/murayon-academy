# Bash Module 11: reliability.
MOD[0] = 'sh-m11'

CONCEPTS.update({
    'sh.strict': 'strict mode: set -euo pipefail',
    'sh.retry': 'retries with backoff',
    'sh.idempotent': 'idempotent scripts and locks',
})

lesson(1, 'Strict mode', 15, ['sh.strict'], [
    teach('Fail fast', '''
        Put this at the top of every serious script:

        ```bash
        set -euo pipefail
        ```

        - `-e`: exit when a command fails.
        - `-u`: using an unset variable is an error (catches typos).
        - `-o pipefail`: a failure anywhere in a pipeline counts.

        Commands in `if`, `while`, `&&` and `||` are allowed to fail without exiting.
    '''),
    sread('-e stops the script', [
        line('set -e', ''),
        line('echo "step 1"', ''),
        line('false', 'Fails, so the script stops here.'),
        line('echo "step 2"', '', ('Does step 2 print?', ['No', 'Yes'], 0, '')),
    ], output='step 1'),
    teach('-u catches typos', '''
        Without `-u`, `rm -rf "$BUILD_DIR/"` with a misspelt variable becomes `rm -rf /`. With `-u` the script stops instead. Use `${VAR:-}` when a variable may legitimately be unset.
    '''),
    sread('-u', [
        line('set -u', ''),
        line('echo "optional: ${MAYBE:-unset}"', 'A default makes it safe.'),
        line('( echo "$TYPO" ) 2>/dev/null || echo "caught unset variable"', 'In a subshell so the demo continues.', ('What prints second?', ['`caught unset variable`', 'An empty line'], 0, '')),
    ], output='optional: unset\ncaught unset variable'),
    quiz(
        ('What does `set -u` do?', ['Errors on unset variables', 'Uppercases output'], 0, ''),
        ('Does `-e` exit when a command in an `if` fails?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Strict deploy', '''
        ```
        building
        build failed, aborting
        ```
    ''', ['sh.strict', 'sh.functions'], [
        walk('Enable strict mode and define `build()` that fails', '', '', 'set -euo pipefail\nbuild() {\n  echo "building"\n  return 1\n}', '', [pattern('strict', r'set\s+-euo\s+pipefail', 'Enable strict mode.')]),
        walk('Only deploy when the build succeeds', 'Inside `if`, a failing command does not trigger `-e`; in a real script the else branch would `exit 1`.', '', 'if build; then\n  echo "deploying"\nelse\n  echo "build failed, aborting"\nfi', '', [out('abort', 'building\nbuild failed, aborting')]),
    ]),
    assignment('Default or fail', '''
        With `set -u`, print `env=dev` using `${APP_ENV:-dev}` (APP_ENV is unset).
    ''', ['Prints `env=dev`'],
        'set -u\necho "env=${APP_ENV:-dev}"', ['sh.strict'],
        [out('Prints `env=dev`', 'env=dev')], ['Defaults keep -u happy.']),
], [('What three options make Bash strict mode?', 'set -euo pipefail')])

lesson(2, 'Retries and backoff', 15, ['sh.retry'], [
    teach('Networks fail sometimes', '''
        Retry transient failures, waiting longer each time (**exponential backoff**: 1s, 2s, 4s…), and give up after a limit:

        ```bash
        retry() {
          local n=0 max=$1; shift
          until "$@"; do
            n=$((n + 1))
            (( n >= max )) && return 1
            sleep $(( 2 ** n ))
          done
        }
        retry 5 curl -sf https://api/health
        ```

        `"$@"` runs the command exactly as given.
    '''),
    sread('until loop', [
        line('n=0', ''),
        line('until [[ $n -ge 3 ]]; do n=$((n + 1)); echo "try $n"; done', '`until` loops while the test fails.', ('How many tries?', ['3', '0'], 0, '')),
    ], output='try 1\ntry 2\ntry 3'),
    teach('Flaky on purpose', '''
        To test retry logic, use a command that fails a set number of times: a counter in a file works across calls.
    '''),
    sread('A flaky command', [
        line('echo 0 > calls', ''),
        line('flaky() { local c=$(( $(cat calls) + 1 )); echo "$c" > calls; [[ $c -ge 3 ]]; }', 'Succeeds on the third call.'),
        line('flaky || flaky || flaky && echo "succeeded on call $(cat calls)"', '', ('What prints?', ['`succeeded on call 3`', 'Nothing'], 0, '')),
    ], output='succeeded on call 3'),
    quiz(
        ('Why back off between retries?', ['Give the failing service time to recover', 'To use less CPU'], 0, ''),
        ('Why cap the number of retries?', ['Permanent failures must still fail', 'Bash requires it'], 0, ''),
    ),
    typealong('Retry helper', '''
        ```
        attempt 1 failed
        attempt 2 failed
        ok after 3 attempts
        ```
    ''', ['sh.retry', 'sh.functions'], [
        walk('Write a flaky command that succeeds on the third call', '', '', 'echo 0 > calls\nflaky() {\n  local c=$(( $(cat calls) + 1 ))\n  echo "$c" > calls\n  [[ $c -ge 3 ]]\n}', '', [pattern('flaky', r'flaky\s*\(\)', 'Define flaky().')]),
        walk('Write `retry MAX cmd...` (no sleep, to keep the lesson fast) and use it', '', '', 'retry() {\n  local max=$1 n=1\n  shift\n  until "$@"; do\n    echo "attempt $n failed"\n    (( n >= max )) && return 1\n    n=$(( n + 1 ))\n  done\n  echo "ok after $n attempts"\n}\nretry 5 flaky', '', [out('retry', 'attempt 1 failed\nattempt 2 failed\nok after 3 attempts')]),
    ]),
    assignment('Backoff schedule', '''
        Print the waits for 4 retries with exponential backoff starting at 1 second, on one line: `1 2 4 8`.
    ''', ['Prints `1 2 4 8`'],
        'out=""\nfor n in 0 1 2 3; do\n  out+="$(( 2 ** n )) "\ndone\necho "${out% }"', ['sh.retry'],
        [out('Prints `1 2 4 8`', '1 2 4 8')], ['2 ** n.']),
], [('What is exponential backoff?', 'Doubling the wait between retries.')])

lesson(3, 'Idempotency and locks', 15, ['sh.idempotent'], [
    teach('Safe to run twice', '''
        Automation runs again after failures and on schedules, so scripts should be **idempotent**: running twice gives the same result as once.

        - `mkdir -p` instead of `mkdir`.
        - Check before appending: `grep -qxF "$line" f || echo "$line" >> f`.
        - Compare before changing; report "already done".

        To stop two copies running at once, take a **lock**: `mkdir` is atomic, so `mkdir /tmp/job.lock` succeeds for exactly one process.
    '''),
    sread('Append only once', [
        line('add_line() { grep -qxF "$1" hosts.txt 2>/dev/null || echo "$1" >> hosts.txt; }', '`-x` whole line, `-F` fixed string.'),
        line('add_line "10.0.0.5 db"; add_line "10.0.0.5 db"', 'Called twice.'),
        line('wc -l < hosts.txt', '', ('What prints?', ['`1`', '`2`'], 0, '')),
    ], output='1'),
    teach('mkdir locks', '''
        ```bash
        mkdir job.lock 2>/dev/null || { echo "already running"; exit 0; }
        trap 'rmdir job.lock' EXIT
        ```
    '''),
    sread('Second copy refuses', [
        line('mkdir job.lock && echo "first copy: got lock"', ''),
        line('mkdir job.lock 2>/dev/null || echo "second copy: already running"', '', ('What prints second?', ['`second copy: already running`', 'Nothing'], 0, '')),
        line('rmdir job.lock', ''),
    ], output='first copy: got lock\nsecond copy: already running'),
    quiz(
        ('What does idempotent mean?', ['Running twice equals running once', 'Runs very fast'], 0, ''),
        ('Why use mkdir for a lock?', ['It is atomic', 'It is short'], 0, ''),
    ),
    typealong('Ensure config line', '''
        ```
        added: max_conn=100
        present: max_conn=100
        lines: 1
        ```
    ''', ['sh.idempotent', 'sh.functions', 'sh.grep'], [
        walk('Write `ensure_line()` that reports added or present', '', '', 'ensure_line() {\n  if grep -qxF "$1" "$2" 2>/dev/null; then\n    echo "present: $1"\n  else\n    echo "$1" >> "$2"\n    echo "added: $1"\n  fi\n}', '', [pattern('ensure', r'ensure_line\s*\(\)', 'Define ensure_line().')]),
        walk('Run it twice and count lines', '', '', 'ensure_line "max_conn=100" db.conf\nensure_line "max_conn=100" db.conf\necho "lines: $(wc -l < db.conf)"', '', [out('ensure', 'added: max_conn=100\npresent: max_conn=100\nlines: 1')]),
    ]),
    assignment('Create once', '''
        Write `ensure_dir()` that prints `created DIR` the first time and `exists DIR` after, and call it twice with `data`.
    ''', ['Prints `created data` then `exists data`'],
        'ensure_dir() {\n  if [[ -d $1 ]]; then\n    echo "exists $1"\n  else\n    mkdir -p "$1"\n    echo "created $1"\n  fi\n}\nensure_dir data\nensure_dir data', ['sh.idempotent'],
        [out('Prints `created data` then `exists data`', 'created data\nexists data')], ['Check with -d first.']),
], [('How do you stop two copies of a script running?', 'Take an atomic lock, e.g. mkdir lockdir.')])
