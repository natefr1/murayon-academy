# Bash Module 7: process management.
MOD[0] = 'sh-m07'

CONCEPTS.update({
    'sh.jobs': 'background jobs, & and wait',
    'sh.trap': 'signals and trap',
    'sh.pipestatus': 'process IDs and pipeline status',
})

lesson(1, 'Background jobs', 12, ['sh.jobs'], [
    teach('Running in parallel', '''
        `cmd &` starts a command in the background and continues immediately. `wait` pauses until all background jobs finish; `wait $pid` waits for one.

        ```bash
        backup_db & backup_files &
        wait
        echo "all backups done"
        ```

        `$!` is the PID of the last background job. `jobs` lists them; `kill %1` stops job 1.
    '''),
    sread('Waiting for jobs', [
        line('(sleep 0.2; echo "slow done") &', '`( )` groups commands in a subshell.'),
        line('echo "fast done"', 'Runs immediately.'),
        line('wait', ''),
        line('echo "all done"', '', ('What prints first?', ['`fast done`', '`slow done`'], 0, '')),
    ], output='fast done\nslow done\nall done'),
    teach('Collecting results', '''
        Background jobs can't set variables in the parent shell. Write results to files and read them after `wait`.
    '''),
    sread('Results through files', [
        line('(echo 40 > a.out) & (echo 2 > b.out) &', ''),
        line('wait', ''),
        line('echo "sum $(( $(cat a.out) + $(cat b.out) ))"', '', ('What prints?', ['`sum 42`', '`sum 0`'], 0, '')),
    ], output='sum 42'),
    quiz(
        ('What does `&` at the end of a command do?', ['Runs it in the background', 'Runs it twice'], 0, ''),
        ('What does `$!` hold?', ['PID of the last background job', 'Last exit code'], 0, ''),
    ),
    typealong('Parallel checks', '''
        ```
        check db: ok
        check web: ok
        checks complete
        ```
    ''', ['sh.jobs', 'sh.functions'], [
        walk('Write `check()` that sleeps briefly and writes `check NAME: ok` to NAME.res', '', '', 'check() {\n  sleep 0.1\n  echo "check $1: ok" > "$1.res"\n}', '', [pattern('check', r'check\s*\(\)', 'Define check().')]),
        walk('Run two checks in the background, wait, print results in order', '', '', 'check db &\ncheck web &\nwait\ncat db.res web.res\necho "checks complete"', '', [out('parallel', 'check db: ok\ncheck web: ok\nchecks complete')]),
    ]),
    assignment('Wait for one', '''
        Start `(sleep 0.1; echo "job done")` in the background, save `$!` in `pid`, `wait "$pid"`, then print `waited`.
    ''', ['Prints `job done` then `waited`'],
        '(sleep 0.1; echo "job done") &\npid=$!\nwait "$pid"\necho "waited"', ['sh.jobs'],
        [out('Prints `job done` then `waited`', 'job done\nwaited')], ['$! right after starting the job.']),
], [('How do you wait for background jobs?', 'wait (all) or wait $pid (one).')])

lesson(2, 'Signals and trap', 15, ['sh.trap'], [
    teach('Signals', '''
        Signals tell a process something happened: `SIGINT` (Ctrl+C), `SIGTERM` (polite stop, sent by `kill`), `SIGKILL` (`kill -9`, cannot be caught).

        `trap` runs code when a signal arrives or the script exits:

        ```bash
        trap 'echo cleaning up; rm -f "$tmp"' EXIT
        ```

        `EXIT` fires however the script ends, which makes it perfect for cleanup.
    '''),
    sread('trap EXIT', [
        line('trap \'echo "cleanup ran"\' EXIT', ''),
        line('echo "working"', ''),
    ], output='working\ncleanup ran'),
    teach('Catching TERM', '''
        A script can catch `TERM` to finish its current item before stopping. `kill -TERM $$` sends it to ourselves (`$$` is our PID).
    '''),
    sread('Graceful stop', [
        line('trap \'echo "got TERM, saving"; exit 0\' TERM', ''),
        line('echo "running"', ''),
        line('kill -TERM $$', ''),
        line('echo "never printed"', '', ('Does the last line print?', ['No', 'Yes'], 0, 'The trap exits first.')),
    ], output='running\ngot TERM, saving'),
    quiz(
        ('Which signal cannot be trapped?', ['SIGKILL', 'SIGTERM'], 0, ''),
        ('When does `trap ... EXIT` run?', ['Whenever the script ends', 'Only on errors'], 0, ''),
    ),
    typealong('Lock cleanup', '''
        ```
        lock taken
        doing work
        lock released
        ```
    ''', ['sh.trap', 'sh.files'], [
        walk('Set a trap that removes `job.lock` and reports it', '', '', 'trap \'rm -f job.lock; echo "lock released"\' EXIT', '', [pattern('trap', r'trap\s+.*EXIT', 'Trap EXIT.')]),
        walk('Take the lock and do the work', '', '', 'touch job.lock\necho "lock taken"\necho "doing work"', '', [out('lock', 'lock taken\ndoing work\nlock released')]),
    ]),
    assignment('Goodbye message', '''
        Use `trap` so the script prints `bye` when it exits, after printing `hello`.
    ''', ['Prints `hello` then `bye`'],
        'trap \'echo "bye"\' EXIT\necho "hello"', ['sh.trap'],
        [out('Prints `hello` then `bye`', 'hello\nbye')], ['trap ... EXIT at the top.']),
], [('What is trap EXIT used for?', 'Cleanup that must happen however the script ends.')])

lesson(3, 'PIDs and pipeline status', 12, ['sh.pipestatus'], [
    teach('Who failed?', '''
        A pipeline's exit status is the **last** command's, so `false | true` succeeds. Two fixes:

        - `${PIPESTATUS[@]}` lists every command's status.
        - `set -o pipefail` makes the pipeline fail if any part fails (Module 11 uses this everywhere).
    '''),
    sread('PIPESTATUS', [
        line('false | true', ''),
        line('echo "statuses: ${PIPESTATUS[*]}"', '', ('What prints?', ['`statuses: 1 0`', '`statuses: 0`'], 0, '')),
    ], output='statuses: 1 0'),
    teach('pipefail', '''
        With `set -o pipefail`, `false | true` returns 1. Combine with `||` to react to any failure in the chain.
    '''),
    sread('pipefail', [
        line('set -o pipefail', ''),
        line('false | true || echo "pipeline failed"', '', ('Does it print?', ['Yes', 'No'], 0, '')),
    ], output='pipeline failed'),
    quiz(
        ("What is a pipeline's status by default?", ["The last command's", 'The first failure'], 0, ''),
        ('What does pipefail change?', ['Any failing command fails the pipeline', 'Nothing'], 0, ''),
    ),
    typealong('Safe pipeline', '''
        ```
        grep status: 2
        handled missing file
        ```
    ''', ['sh.pipestatus', 'sh.pipes'], [
        walk('Run a pipeline on a missing file and print grep\'s status from PIPESTATUS', 'grep exits 2 when the file is missing; wc still succeeds, hiding it.', '', 'grep x missing.txt 2>/dev/null | wc -l > /dev/null\necho "grep status: ${PIPESTATUS[0]}"', '', [out('status', 'grep status: 2')]),
        walk('Turn on pipefail and react to the failure', '', '', 'set -o pipefail\ngrep x missing.txt 2>/dev/null | wc -l > /dev/null || echo "handled missing file"', '', [out('handled', 'grep status: 2\nhandled missing file')]),
    ]),
    assignment('Detect a failure', '''
        Turn on `set -o pipefail`, then run `cat nope 2>/dev/null | sort || echo "failed"`.
    ''', ['Prints `failed`'],
        'set -o pipefail\ncat nope 2>/dev/null | sort || echo "failed"', ['sh.pipestatus'],
        [out('Prints `failed`', 'failed')], ['pipefail makes cat\'s failure count.']),
], [('What is $$?', 'The PID of the current shell.')])
