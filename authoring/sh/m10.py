# Bash Module 10: automation.
MOD[0] = 'sh-m10'

CONCEPTS.update({
    'sh.getopts': 'option parsing with getopts',
    'sh.cron': 'scheduling with cron',
    'sh.source': 'config files and source',
})

lesson(1, 'Options with getopts', 15, ['sh.getopts'], [
    teach('Real command-line tools', '''
        `getopts` parses short options like `-v -n 3 -o out.txt`:

        ```bash
        while getopts "vn:o:" opt; do
          case "$opt" in
            v) verbose=1 ;;
            n) count=$OPTARG ;;
            o) out=$OPTARG ;;
            *) echo "usage: $0 [-v] [-n N] [-o FILE]"; exit 2 ;;
          esac
        done
        shift $(( OPTIND - 1 ))   # the rest are plain arguments
        ```

        A colon after a letter means it takes a value.
    '''),
    sread('Parsing options', [
        line('set -- -v -n 3 file1 file2', 'Fake the arguments.'),
        line('verbose=0; n=1; while getopts "vn:" opt; do case "$opt" in v) verbose=1 ;; n) n=$OPTARG ;; esac; done', ''),
        line('shift $(( OPTIND - 1 ))', ''),
        line('echo "verbose=$verbose n=$n rest=$*"', '', ('What prints?', ['`verbose=1 n=3 rest=file1 file2`', '`verbose=0 n=1 rest=-v`'], 0, '')),
    ], output='verbose=1 n=3 rest=file1 file2'),
    teach('Usage messages', '''
        Every tool should print a usage line and exit with status 2 on bad options. `getopts` puts `?` in the variable for unknown flags.
    '''),
    sread('Unknown option', [
        line('set -- -x', ''),
        line('while getopts "v" opt 2>/dev/null; do case "$opt" in v) echo "v" ;; \\?) echo "usage: tool [-v]" ;; esac; done', '', ('What prints?', ['`usage: tool [-v]`', '`v`'], 0, '')),
    ], output='usage: tool [-v]'),
    quiz(
        ('What does `n:` in the optstring mean?', ['-n takes a value', '-n is optional'], 0, ''),
        ('Where does an option\'s value go?', ['`$OPTARG`', '`$1`'], 0, ''),
    ),
    typealong('Backup tool options', '''
        ```
        source=/srv/app dest=/backup keep=7 dry-run=yes
        ```
    ''', ['sh.getopts', 'sh.args'], [
        walk('Fake arguments `-d /backup -k 7 -n /srv/app` and set defaults', '', '', 'set -- -d /backup -k 7 -n /srv/app\ndest=/tmp\nkeep=3\ndry=no', '', [pattern('defaults', r'keep=3', 'Set defaults.')]),
        walk('Parse with getopts, shift, and print the settings', '', '', 'while getopts "d:k:n" opt; do\n  case "$opt" in\n    d) dest=$OPTARG ;;\n    k) keep=$OPTARG ;;\n    n) dry=yes ;;\n  esac\ndone\nshift $(( OPTIND - 1 ))\necho "source=$1 dest=$dest keep=$keep dry-run=$dry"', '', [out('opts', 'source=/srv/app dest=/backup keep=7 dry-run=yes')]),
    ]),
    assignment('Count flag', '''
        Parse `set -- -c 4` with `getopts "c:"` and print `count=4`.
    ''', ['Prints `count=4`'],
        'set -- -c 4\nwhile getopts "c:" opt; do\n  case "$opt" in\n    c) count=$OPTARG ;;\n  esac\ndone\necho "count=$count"', ['sh.getopts'],
        [out('Prints `count=4`', 'count=4')], ['c: takes a value.']),
], [('Why shift $((OPTIND - 1))?', 'To drop the parsed options and leave the plain arguments in $1, $2...')])

lesson(2, 'Scheduling with cron', 12, ['sh.cron'], [
    teach('Five fields', '''
        A crontab line is `minute hour day-of-month month day-of-week command`:

        ```
        30 2 * * *   /opt/backup.sh       # 02:30 every day
        */15 * * * * /opt/health.sh       # every 15 minutes
        0 9 * * 1-5  /opt/report.sh       # 09:00 weekdays
        ```

        Edit with `crontab -e`. Cron runs with a tiny environment: use absolute paths and log output (`>> /var/log/job.log 2>&1`). systemd timers are the modern alternative.
    '''),
    sread('Reading a cron line', [
        line('entry="30 2 * * * /opt/backup.sh"', ''),
        line('set -f; set -- $entry; set +f', '`set -f` stops `*` expanding to file names while we split.'),
        line('echo "runs at $2:$1, command $6"', '', ('What prints?', ['`runs at 2:30, command /opt/backup.sh`', '`runs at 30:2`'], 0, '')),
    ], output='runs at 2:30, command /opt/backup.sh'),
    teach('Describing schedules', '''
        Turning cron syntax into words prevents the classic mistake of `* 2 * * *` (every minute between 2:00 and 2:59!).
    '''),
    sread('The every-minute trap', [
        line('m="*"; h="2"', ''),
        line('[[ $m == "*" && $h != "*" ]] && echo "warning: runs every minute of hour $h"', '', ('Does it warn?', ['Yes', 'No'], 0, '')),
    ], output='warning: runs every minute of hour 2'),
    quiz(
        ('What does `*/15` in the minute field mean?', ['Every 15 minutes', 'At minute 15'], 0, ''),
        ('Why use absolute paths in cron jobs?', ['Cron has a minimal PATH', 'For speed'], 0, ''),
    ),
    typealong('Cron describer', '''
        ```
        daily at 02:30: /opt/backup.sh
        every 15 min: /opt/health.sh
        ```
    ''', ['sh.cron', 'sh.functions'], [
        walk('Write `describe()` for the two patterns', '', '', 'describe() {\n  set -f\n  set -- $1\n  set +f\n  if [[ $1 == */* ]]; then\n    echo "every ${1#*/} min: $6"\n  else\n    printf "daily at %02d:%02d: %s\\n" "$2" "$1" "$6"\n  fi\n}', '`printf %02d` pads with zeros.', [pattern('describe', r'describe\s*\(\)', 'Define describe().')]),
        walk('Describe two entries', '', '', 'describe "30 2 * * * /opt/backup.sh"\ndescribe "*/15 * * * * /opt/health.sh"', '', [out('cron', 'daily at 02:30: /opt/backup.sh\nevery 15 min: /opt/health.sh')]),
    ]),
    assignment('Weekday report', '''
        Split `"0 9 * * 1-5 /opt/report.sh"` with `set -f; set -- $entry; set +f` and print `days 1-5 at 9:00`.
    ''', ['Prints `days 1-5 at 9:00`'],
        'entry="0 9 * * 1-5 /opt/report.sh"\nset -f\nset -- $entry\nset +f\necho "days $5 at $2:0$1"', ['sh.cron'],
        [out('Prints `days 1-5 at 9:00`', 'days 1-5 at 9:00')], ['Field 5 is day of week.']),
], [('Cron field order?', 'minute hour day-of-month month day-of-week.')])

lesson(3, 'Config files and source', 12, ['sh.source'], [
    teach('Separating settings from code', '''
        `source file` (or `. file`) runs a file in the current shell, so its variables become yours:

        ```bash
        # app.env
        PORT=8080
        MODE=race
        ```

        ```bash
        source ./app.env
        echo "$PORT"
        ```

        Only source files you trust: they can run any command. For untrusted input, parse `key=value` lines yourself.
    '''),
    sread('source', [
        line("printf 'PORT=8080\\nMODE=race\\n' > app.env", ''),
        line('source ./app.env', ''),
        line('echo "listening on $PORT in $MODE mode"', '', ('What prints?', ['`listening on 8080 in race mode`', '`listening on  in  mode`'], 0, '')),
    ], output='listening on 8080 in race mode'),
    teach('Safe parsing', '''
        `while IFS='=' read -r key value` splits each line at `=` without executing anything. Skip comments and blank lines.
    '''),
    sread('Parse without executing', [
        line("printf '# comment\\nHOST=db\\n\\nPORT=5432\\n' > db.conf", ''),
        line("while IFS='=' read -r k v; do [[ -z $k || $k == \\#* ]] && continue; echo \"$k -> $v\"; done < db.conf", '', ('How many lines print?', ['2', '4'], 0, '')),
    ], output='HOST -> db\nPORT -> 5432'),
    quiz(
        ('What does `source` do?', ['Runs a file in the current shell', 'Starts a new shell'], 0, ''),
        ('Should you source an untrusted file?', ['No: it can run any command', 'Yes'], 0, ''),
    ),
    typealong('Environment defaults', '''
        ```
        mode=prod port=9000 debug=off
        ```
    ''', ['sh.source', 'sh.args'], [
        walk('Write a config that sets MODE and PORT', '', '', "printf 'MODE=prod\\nPORT=9000\\n' > deploy.env", '', [pattern('env', r'deploy\.env', 'Write deploy.env.')]),
        walk('Source it and fall back to defaults for anything missing', '', '', 'source ./deploy.env\necho "mode=${MODE:-dev} port=${PORT:-8080} debug=${DEBUG:-off}"', '', [out('env', 'mode=prod port=9000 debug=off')]),
    ]),
    assignment('Read one key', '''
        From a file with `NAME=murayon` and `TIER=pro`, print the value of TIER by parsing (no `source`): `pro`.
    ''', ['Prints `pro`'],
        "printf 'NAME=murayon\\nTIER=pro\\n' > c.conf\nwhile IFS='=' read -r k v; do\n  [[ $k == TIER ]] && echo \"$v\"\ndone < c.conf", ['sh.source'],
        [out('Prints `pro`', 'pro')], ["IFS='=' read -r k v."]),
], [('source vs parsing?', 'source executes the file; parsing only reads key=value pairs.')])
