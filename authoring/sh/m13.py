# Bash Module 13: infrastructure engineering.
MOD[0] = 'sh-m13'

CONCEPTS.update({
    'sh.health': 'health checks and monitoring scripts',
    'sh.backup': 'backups with checksums',
    'sh.capstone': 'a provisioning script',
})

lesson(1, 'Health checks', 15, ['sh.health'], [
    teach('Is everything up?', '''
        A health check script tests each dependency, prints a clear line per check, and exits non-zero if anything failed so cron, CI or a monitor can alert:

        ```bash
        fail=0
        check "disk"  disk_ok  || fail=1
        check "api"   api_ok   || fail=1
        exit $fail
        ```

        Keep each check a function that returns 0 or 1.
    '''),
    sread('A check runner', [
        line('check() { local name=$1; shift; if "$@"; then echo "PASS $name"; else echo "FAIL $name"; return 1; fi; }', ''),
        line('fail=0', ''),
        line('check "config present" test -n "x" || fail=1', ''),
        line('check "cache dir" test -d /no/such/dir || fail=1', ''),
        line('echo "exit $fail"', '', ('What prints last?', ['`exit 1`', '`exit 0`'], 0, '')),
    ], output='PASS config present\nFAIL cache dir\nexit 1'),
    teach('Output for machines and humans', '''
        Print one stable line per check. Monitors can grep for `FAIL`; people can read it at a glance. Add timings or values (`disk 72%`) when useful.
    '''),
    sread('Summary line', [
        line('results=("PASS db" "FAIL api" "PASS disk")', ''),
        line('fails=$(printf "%s\\n" "${results[@]}" | grep -c "^FAIL")', ''),
        line('echo "${#results[@]} checks, $fails failed"', '', ('What prints?', ['`3 checks, 1 failed`', '`3 checks, 0 failed`'], 0, '')),
    ], output='3 checks, 1 failed'),
    quiz(
        ('Why exit non-zero when a check fails?', ['So schedulers and monitors can alert', 'To save memory'], 0, ''),
        ('Why make each check a function?', ['Each returns 0/1 and is easy to reuse', 'Bash requires it'], 0, ''),
    ),
    typealong('Server health', '''
        ```
        PASS config
        PASS disk 40%
        FAIL service web
        1 problem(s)
        ```
    ''', ['sh.health', 'sh.functions', 'sh.arrays'], [
        walk('Write three check functions', '', '', 'echo "port=80" > web.conf\ncheck_config() { [[ -f web.conf ]]; }\ncheck_disk() { local used=40; echo -n " $used%"; (( used < 80 )); }\ncheck_service() { [[ -f web.pid ]]; }', 'check_disk prints its value before returning.', [pattern('checks', r'check_service\s*\(\)', 'Define the checks.')]),
        walk('Run each, print PASS/FAIL lines and a problem count', '', '', 'problems=0\nfor c in "config:check_config" "disk:check_disk" "service web:check_service"; do\n  name=${c%%:*}\n  fn=${c##*:}\n  if extra=$($fn); then\n    echo "PASS $name$extra"\n  else\n    echo "FAIL $name$extra"\n    problems=$(( problems + 1 ))\n  fi\ndone\necho "$problems problem(s)"', '', [out('health', 'PASS config\nPASS disk 40%\nFAIL service web\n1 problem(s)')]),
    ]),
    assignment('Two checks', '''
        Write `check()` that runs its arguments and prints `PASS name` or `FAIL name`. Check `true` as `alpha` and `false` as `beta`.
    ''', ['Prints `PASS alpha` then `FAIL beta`'],
        'check() {\n  local name=$1\n  shift\n  if "$@"; then echo "PASS $name"; else echo "FAIL $name"; fi\n}\ncheck alpha true\ncheck beta false', ['sh.health'],
        [out('Prints `PASS alpha` then `FAIL beta`', 'PASS alpha\nFAIL beta')], ['shift, then "$@".']),
], [('What should a health check script return?', '0 if all checks pass, non-zero otherwise.')])

lesson(2, 'Backups you can trust', 15, ['sh.backup'], [
    teach('Checksums', '''
        A **checksum** (`sha256sum file`) changes if even one bit of the file changes. Store checksums next to the backup and verify after copying or restoring:

        ```bash
        sha256sum data/* > data.sha256
        sha256sum -c data.sha256   # prints OK per file, fails on any change
        ```

        A complete backup job: archive → checksum → copy offsite → test restore → prune old copies.
    '''),
    sread('Verify', [
        line('mkdir -p data && echo "laps" > data/a.txt && echo "tunes" > data/b.txt', ''),
        line('sha256sum data/a.txt data/b.txt > sums.txt', ''),
        line('sha256sum -c sums.txt', '', ('What prints?', ['`data/a.txt: OK` and `data/b.txt: OK`', 'Two hashes'], 0, '')),
    ], output='data/a.txt: OK\ndata/b.txt: OK'),
    teach('Detecting corruption', '''
        If a file changes, `sha256sum -c` prints `FAILED` and exits 1, which your script turns into an alert.
    '''),
    sread('Tampering detected', [
        line('echo "x" > f.txt && sha256sum f.txt > f.sum', ''),
        line('echo "y" > f.txt', 'The file changes after the checksum.'),
        line('sha256sum -c --quiet f.sum 2>/dev/null || echo "corruption detected"', '', ('What prints?', ['`f.txt: FAILED` then `corruption detected`', '`f.txt: OK`'], 0, '')),
    ], output='f.txt: FAILED\ncorruption detected'),
    quiz(
        ('What does `sha256sum -c` do?', ['Verifies files against stored checksums', 'Compresses files'], 0, ''),
        ('Last step of a trustworthy backup?', ['Test a restore', 'Delete the source'], 0, ''),
    ),
    typealong('Backup with verify', '''
        ```
        backup created: site.tgz
        site.tgz: OK
        restore matches
        ```
    ''', ['sh.backup', 'sh.archive'], [
        walk('Create a site folder and archive it', '', '', 'mkdir -p site && echo "<h1>TMS</h1>" > site/index.html\ntar -czf site.tgz site\necho "backup created: site.tgz"', '', [out('created', 'backup created: site.tgz')]),
        walk('Checksum the archive and verify it', '', '', 'sha256sum site.tgz > site.tgz.sha256\nsha256sum -c site.tgz.sha256', '', [out('verify', 'backup created: site.tgz\nsite.tgz: OK')]),
        walk('Restore into a temp dir and compare', '', '', 'r=$(mktemp -d)\ntar -xzf site.tgz -C "$r"\ndiff -r site "$r/site" && echo "restore matches"\nrm -r "$r"', '', [out('restore', 'backup created: site.tgz\nsite.tgz: OK\nrestore matches')]),
    ]),
    assignment('Prune old backups', '''
        Create `b1.tgz` … `b5.tgz` (empty files are fine), keep only the newest 2 by name using `ls | sort | head -n -2 | xargs rm`, and list what's left.
    ''', ['Prints `b4.tgz` then `b5.tgz`'],
        'for i in 1 2 3 4 5; do touch "b$i.tgz"; done\nls b*.tgz | sort | head -n -2 | xargs rm\nls b*.tgz', ['sh.backup'],
        [out('Prints `b4.tgz` then `b5.tgz`', 'b4.tgz\nb5.tgz')], ['head -n -2 drops the last two lines.']),
], [('How do you prove a file has not changed?', 'Compare its checksum with a stored one.')])

lesson(3, 'Capstone: provisioning script', 20, ['sh.capstone'], [
    teach('Everything together', '''
        A provisioning script sets up an app environment from nothing, and is safe to re-run:

        1. strict mode and a lock
        2. parse options
        3. create the directory layout idempotently
        4. write config atomically from a template
        5. run health checks and exit with their status

        This capstone builds a miniature version that runs inside the lesson folder.
    '''),
    sread('Templates with envsubst-style replacement', [
        line("tpl='server {{HOST}}:{{PORT}}'", ''),
        line('out=${tpl//\\{\\{HOST\\}\\}/db.internal}; out=${out//\\{\\{PORT\\}\\}/5432}', 'Replace each placeholder.'),
        line('echo "$out"', '', ('What prints?', ['`server db.internal:5432`', '`server {{HOST}}:{{PORT}}`'], 0, '')),
    ], output='server db.internal:5432'),
    teach('Logging helper', '''
        A `log()` function with a level keeps output consistent: `log INFO "created dirs"`. Send it to stderr in real tools; here it goes to stdout so you can see it.
    '''),
    sread('log()', [
        line('log() { echo "[$1] $2"; }', ''),
        line('log INFO "starting"; log WARN "low disk"', '', ('What prints first?', ['`[INFO] starting`', '`INFO starting`'], 0, '')),
    ], output='[INFO] starting\n[WARN] low disk'),
    quiz(
        ('Why make a provisioning script idempotent?', ['It must be safe to re-run after a failure', 'It runs faster'], 0, ''),
        ('How should config files be written?', ['Atomically: temp file then mv', 'Directly with >'], 0, ''),
    ),
    typealong('provision.sh', '''
        ```
        [INFO] env=staging root=srv
        [INFO] layout ready
        [INFO] wrote srv/etc/app.conf
        PASS layout
        PASS config
        [INFO] provisioned (run 1)
        [INFO] layout ready
        [INFO] config unchanged
        PASS layout
        PASS config
        [INFO] provisioned (run 2)
        ```
    ''', ['sh.capstone', 'sh.strict', 'sh.getopts', 'sh.idempotent', 'sh.mktemp', 'sh.health', 'sh.functions'], [
        walk('Strict mode, a log helper and option parsing', '', '', 'set -euo pipefail\nlog() { echo "[$1] $2"; }\nset -- -e staging -r srv\nenv=dev\nroot=.\nwhile getopts "e:r:" opt; do\n  case "$opt" in\n    e) env=$OPTARG ;;\n    r) root=$OPTARG ;;\n  esac\ndone\nlog INFO "env=$env root=$root"', '', [out('opts', '[INFO] env=staging root=srv')]),
        walk('Idempotent layout and atomic config writing', '', '', 'layout() {\n  mkdir -p "$root"/{etc,log,data}\n  log INFO "layout ready"\n}\n\nwrite_config() {\n  local target="$root/etc/app.conf" t\n  t=$(mktemp "$root/etc/.app.XXXXXX")\n  printf "env=%s\\nlog_dir=%s/log\\n" "$env" "$root" > "$t"\n  if [[ -f $target ]] && cmp -s "$t" "$target"; then\n    rm -f "$t"\n    log INFO "config unchanged"\n  else\n    mv "$t" "$target"\n    log INFO "wrote $target"\n  fi\n}', '`cmp -s` is silent and exits 0 when files are identical.', [pattern('fns', r'write_config\s*\(\)', 'Define layout and write_config.')]),
        walk('Health checks and a run function, then run twice', '', '', 'checks() {\n  local ok=0\n  if [[ -d $root/etc && -d $root/log && -d $root/data ]]; then echo "PASS layout"; else echo "FAIL layout"; ok=1; fi\n  if grep -qx "env=$env" "$root/etc/app.conf"; then echo "PASS config"; else echo "FAIL config"; ok=1; fi\n  return $ok\n}\n\nprovision() {\n  layout\n  write_config\n  checks\n  log INFO "provisioned (run $1)"\n}\n\nprovision 1\nprovision 2', '', [out('provision', '[INFO] env=staging root=srv\n[INFO] layout ready\n[INFO] wrote srv/etc/app.conf\nPASS layout\nPASS config\n[INFO] provisioned (run 1)\n[INFO] layout ready\n[INFO] config unchanged\nPASS layout\nPASS config\n[INFO] provisioned (run 2)')]),
    ]),
    assignment('Template filler', '''
        Write `render()` that replaces `{{NAME}}` in its first argument with its second, and print `render "hello {{NAME}}" Nathan`.
    ''', ['Prints `hello Nathan`'],
        'render() {\n  local t=$1\n  echo "${t//\\{\\{NAME\\}\\}/$2}"\n}\nrender "hello {{NAME}}" Nathan', ['sh.capstone'],
        [out('Prints `hello Nathan`', 'hello Nathan')], ['${var//pattern/replacement}.']),
], [('What makes a provisioning script safe to re-run?', 'Idempotent steps, atomic writes, a lock and checks.')])
