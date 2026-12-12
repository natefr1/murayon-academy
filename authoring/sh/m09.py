# Bash Module 9: system administration.
MOD[0] = 'sh-m09'

CONCEPTS.update({
    'sh.users': 'users, groups and /etc/passwd',
    'sh.disk': 'disk space monitoring',
    'sh.logs': 'logs and log rotation',
})

lesson(1, 'Users and groups', 15, ['sh.users'], [
    teach('Who can do what', '''
        Every process runs as a **user**. `/etc/passwd` lists accounts, one per line:

        ```
        name:x:UID:GID:comment:home:shell
        ```

        UID 0 is **root**. Service accounts (UID < 1000 on most distros) usually have the shell `/usr/sbin/nologin`. Commands: `id`, `whoami`, `useradd`, `usermod -aG group user`, `sudo`.
    '''),
    sread('Reading passwd', [
        line("cat > passwd <<'EOF'\nroot:x:0:0:root:/root:/bin/bash\nwww-data:x:33:33::/var/www:/usr/sbin/nologin\nnathan:x:1000:1000:Nathan:/home/nathan:/bin/bash\nEOF", ''),
        line("awk -F: '$3 >= 1000 { print $1 }' passwd", 'Human accounts.', ('What prints?', ['`nathan`', '`root`'], 0, '')),
        line("awk -F: '$7 ~ /nologin/ { print $1 \" cannot log in\" }' passwd", ''),
    ], output='nathan\nwww-data cannot log in'),
    teach('Auditing root access', '''
        Any account with UID 0 is root, whatever its name. Security audits check that only `root` has UID 0.
    '''),
    sread('UID 0 audit', [
        line("printf 'root:x:0:0::/root:/bin/bash\\ntoor:x:0:0::/root:/bin/bash\\n' > p2", ''),
        line("awk -F: '$3 == 0 && $1 != \"root\" { print \"ALERT: \" $1 \" has UID 0\" }' p2", '', ('What prints?', ['`ALERT: toor has UID 0`', 'Nothing'], 0, '')),
    ], output='ALERT: toor has UID 0'),
    quiz(
        ('Which UID is root?', ['0', '1000'], 0, ''),
        ('What does `/usr/sbin/nologin` mean?', ['The account cannot log in interactively', 'It has no password'], 0, ''),
    ),
    typealong('Login shells report', '''
        ```
        bash: 2
        nologin: 1
        ```
    ''', ['sh.users', 'sh.columns'], [
        walk('Write a sample passwd file', '', '', "cat > pw <<'EOF'\nroot:x:0:0::/root:/bin/bash\nsshd:x:74:74::/var/empty:/usr/sbin/nologin\nava:x:1001:1001::/home/ava:/bin/bash\nEOF", '', [pattern('pw', r'cat\s*>\s*pw', 'Write pw.')]),
        walk('Count accounts per shell name', '', '', "awk -F: '{ n = split($7, a, \"/\"); print a[n] }' pw | sort | uniq -c | awk '{ print $2 \": \" $1 }'", '', [out('shells', 'bash: 2\nnologin: 1')]),
    ]),
    assignment('Home of a user', '''
        From a passwd line `ava:x:1001:1001::/home/ava:/bin/bash` in a file, print ava's home directory with `awk -F:`.
    ''', ['Prints `/home/ava`'],
        "echo 'ava:x:1001:1001::/home/ava:/bin/bash' > pw\nawk -F: '$1 == \"ava\" { print $6 }' pw", ['sh.users'],
        [out('Prints `/home/ava`', '/home/ava')], ['Field 6.']),
], [('What does /etc/passwd field 3 hold?', 'The UID.')])

lesson(2, 'Disk space', 12, ['sh.disk'], [
    teach('Full disks break everything', '''
        `df -h` shows usage per filesystem; `du -sh *` shows what's big in a folder. A monitoring script parses `df -P` (POSIX format, one line per filesystem):

        ```
        Filesystem 1024-blocks Used Available Capacity Mounted on
        /dev/sda1  41152736 37037462 4115274 90% /
        ```
    '''),
    sread('Parsing df output', [
        line("cat > df.txt <<'EOF'\nFilesystem 1024-blocks Used Available Capacity Mounted on\n/dev/sda1 41152736 37037462 4115274 90% /\n/dev/sdb1 103081248 20616250 82464998 20% /data\nEOF", 'Saved output so the lesson is repeatable.'),
        line("awk 'NR > 1 { gsub(\"%\", \"\", $5); if ($5 > 80) print $6 \" is \" $5 \"% full\" }' df.txt", '', ('Which mount is reported?', ['`/`', '`/data`'], 0, '')),
    ], output='/ is 90% full'),
    teach('Finding the culprits', '''
        `du -s * | sort -n | tail -n 3` lists the three biggest entries. Logs and caches are the usual suspects.
    '''),
    sread('Biggest folders', [
        line("printf '120 cache\\n4 etc\\n980 logs\\n15 src\\n' | sort -n | tail -n 2", 'Pretend this is `du -s *` output.', ('What prints last?', ['`980 logs`', '`120 cache`'], 0, '')),
    ], output='120 cache\n980 logs'),
    quiz(
        ('Why use `df -P` in scripts?', ['Stable one-line-per-filesystem format', 'It is faster'], 0, ''),
        ('Which command shows folder sizes?', ['`du`', '`df`'], 0, ''),
    ),
    typealong('Disk alert', '''
        ```
        OK /data 20%
        ALERT / 90%
        ```
    ''', ['sh.disk', 'sh.awk'], [
        walk('Save df output with two filesystems', '', '', "printf 'Filesystem 1024-blocks Used Available Capacity Mounted on\\n/dev/sdb1 100 20 80 20%% /data\\n/dev/sda1 100 90 10 90%% /\\n' > df.txt", '`%%` is a literal % in printf.', [pattern('df', r'df\.txt', 'Write df.txt.')]),
        walk('Print OK or ALERT for each with a threshold of 80', '', '', "awk 'NR > 1 { p = $5; sub(\"%\", \"\", p); print (p > 80 ? \"ALERT \" : \"OK \") $6 \" \" $5 }' df.txt", '', [out('alert', 'OK /data 20%\nALERT / 90%')]),
    ]),
    assignment('Percent free', '''
        Given `used=37` and `size=50` (GB), print `free 26%` (integer maths: `(size - used) * 100 / size`).
    ''', ['Prints `free 26%`'],
        'used=37\nsize=50\necho "free $(( (size - used) * 100 / size ))%"', ['sh.disk'],
        [out('Prints `free 26%`', 'free 26%')], ['Multiply before dividing.']),
], [('What tells you which folder is filling a disk?', 'du -s * | sort -n')])

lesson(3, 'Logs and rotation', 15, ['sh.logs'], [
    teach('Where logs live', '''
        Classic logs live in `/var/log` (`syslog`, `auth.log`, `nginx/access.log`). systemd's journal is read with `journalctl -u service --since today`.

        **Rotation** stops logs filling the disk: rename `app.log` → `app.log.1`, shift older ones up, delete the oldest. `logrotate` does this on real servers.
    '''),
    sread('Failed logins', [
        line("cat > auth.log <<'EOF'\nDec 12 Failed password for root from 1.2.3.4\nDec 12 Accepted password for nathan from 10.0.0.2\nDec 12 Failed password for root from 1.2.3.4\nDec 12 Failed password for admin from 5.6.7.8\nEOF", ''),
        line("grep 'Failed password' auth.log | awk '{ print $NF }' | sort | uniq -c | sort -rn | head -n 1", '`$NF` is the last field.', ('Top offender?', ['`2 1.2.3.4`', '`1 5.6.7.8`'], 0, '')),
    ], output='      2 1.2.3.4'),
    teach('Rotating by hand', '''
        Rotate from the oldest down so nothing is overwritten: `.2 → .3`, `.1 → .2`, current → `.1`, then start a fresh empty log.
    '''),
    sread('Rotate once', [
        line('echo "old" > app.log.1; echo "new" > app.log', ''),
        line('mv app.log.1 app.log.2; mv app.log app.log.1; : > app.log', '`: > f` truncates or creates f.'),
        line('echo "$(cat app.log.2) $(cat app.log.1) [$(cat app.log)]"', '', ('What prints?', ['`old new []`', '`new old []`'], 0, '')),
    ], output='old new []'),
    quiz(
        ('Why rotate logs?', ['So they do not fill the disk', 'To encrypt them'], 0, ''),
        ('In awk, `$NF` is?', ['The last field', 'The field count'], 0, ''),
    ),
    typealong('Rotation function', '''
        ```
        app.log.1: day3
        app.log.2: day2
        app.log.3: day1
        ```
    ''', ['sh.logs', 'sh.loops', 'sh.functions'], [
        walk('Write `rotate()` that keeps 3 old logs', '', '', 'rotate() {\n  rm -f app.log.3\n  for i in 2 1; do\n    [[ -f app.log.$i ]] && mv "app.log.$i" "app.log.$(( i + 1 ))"\n  done\n  mv app.log app.log.1\n  : > app.log\n}', '', [pattern('rotate', r'rotate\s*\(\)', 'Define rotate().')]),
        walk('Simulate three days and print the archives', '', '', 'for day in day1 day2 day3; do\n  echo "$day" > app.log\n  rotate\ndone\nfor i in 1 2 3; do echo "app.log.$i: $(cat app.log.$i)"; done', '', [out('rotated', 'app.log.1: day3\napp.log.2: day2\napp.log.3: day1')]),
    ]),
    assignment('Count accepted logins', '''
        Write an auth log with two `Accepted` lines and one `Failed` line, and print `accepted: 2` using `grep -c`.
    ''', ['Prints `accepted: 2`'],
        "printf 'Accepted a\\nFailed b\\nAccepted c\\n' > auth.log\necho \"accepted: $(grep -c Accepted auth.log)\"", ['sh.logs'],
        [out('Prints `accepted: 2`', 'accepted: 2')], ['grep -c counts lines.']),
], [('Which tool reads systemd logs?', 'journalctl.')])
