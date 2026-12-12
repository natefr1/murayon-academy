# Bash Module 6: file management.
MOD[0] = 'sh-m06'

CONCEPTS.update({
    'sh.find': 'find and globbing',
    'sh.perms': 'permissions and octal modes',
    'sh.archive': 'tar archives and disk usage',
})

lesson(1, 'find and globs', 15, ['sh.find'], [
    teach('Matching names', '''
        **Globs** are expanded by the shell: `*.txt` (any .txt), `log?.txt` (one character), `{a,b}.conf` (both).

        `find` walks directories recursively:

        ```bash
        find . -name "*.log" -type f
        find . -type f -size +10M
        find . -name "*.tmp" -delete
        ```
    '''),
    sread('Globs', [
        line('mkdir -p demo && cd demo && touch a.txt b.txt c.log', ''),
        line('echo *.txt', '', ('What prints?', ['`a.txt b.txt`', '`*.txt`'], 0, '')),
        line('echo {a,c}.*', ''),
    ], output='a.txt b.txt\na.txt c.log'),
    teach('find', '''
        `find` prints paths. Pipe to `sort` for stable order (find's order depends on the filesystem). `-exec cmd {} \\;` runs a command per file.
    '''),
    sread('Recursive search', [
        line('mkdir -p proj/src proj/docs && touch proj/src/main.c proj/src/util.c proj/docs/readme.md', ''),
        line('find proj -name "*.c" | sort', '', ('How many lines?', ['2', '3'], 0, '')),
        line('find proj -type d | sort', ''),
    ], output='proj/src/main.c\nproj/src/util.c\nproj\nproj/docs\nproj/src'),
    quiz(
        ('Who expands `*.txt`?', ['The shell, before the command runs', 'The command'], 0, ''),
        ('Which find test matches directories?', ['`-type d`', '`-name d`'], 0, ''),
    ),
    typealong('Clean temp files', '''
        ```
        before: 3
        after: 1
        ```
    ''', ['sh.find', 'sh.pipes'], [
        walk('Make a folder with two .tmp files and one .cfg', '', '', 'mkdir -p work && touch work/a.tmp work/b.tmp work/keep.cfg', '', [pattern('make', r'work/a\.tmp', 'Create the files.')]),
        walk('Count files, delete the .tmp ones, count again', '', '', 'echo "before: $(find work -type f | wc -l)"\nfind work -name "*.tmp" -delete\necho "after: $(find work -type f | wc -l)"', '', [out('clean', 'before: 3\nafter: 1')]),
    ]),
    assignment('Count C files', '''
        Create `code/a.c`, `code/b.c` and `code/notes.txt`, then print how many `.c` files `find` sees: `2`.
    ''', ['Prints `2`'],
        'mkdir -p code && touch code/a.c code/b.c code/notes.txt\nfind code -name "*.c" | wc -l', ['sh.find'],
        [out('Prints `2`', '2')], ['find ... | wc -l.']),
], [('How do you delete all .tmp files under a folder?', 'find dir -name "*.tmp" -delete')])

lesson(2, 'Permissions', 15, ['sh.perms'], [
    teach('rwx for user, group, others', '''
        `ls -l` shows modes like `-rwxr-x---`: owner can read/write/execute, group read/execute, others nothing.

        Octal: r=4, w=2, x=1, summed per group. `rwxr-x---` = `750`. `chmod 644 file` (rw-r--r--) is typical for files, `755` for scripts and folders. `chmod +x run.sh` adds execute.

        (On Windows, Git Bash fakes most permission bits, so we practise the maths in Bash itself.)
    '''),
    sread('Octal to letters', [
        line('mode=750', ''),
        line('for d in $(echo "$mode" | grep -o .); do r=$(( d & 4 ? 1 : 0 )); echo -n "$([[ $r == 1 ]] && echo r || echo -)"; echo -n "$([[ $(( d & 2 )) -ne 0 ]] && echo w || echo -)"; echo -n "$([[ $(( d & 1 )) -ne 0 ]] && echo x || echo -)"; done; echo', 'Each digit becomes three letters.', ('What prints?', ['`rwxr-x---`', '`rwxrwx---`'], 0, '')),
    ], output='rwxr-x---'),
    teach('Least privilege', '''
        Give the fewest permissions that work. Secrets (`.env`, SSH keys) should be `600`: only the owner can read them. Never `chmod 777`.
    '''),
    sread('Letters to octal', [
        line('perm="rw-------"', ''),
        line('n=0; for i in 0 1 2; do g=${perm:i*3:3}; v=0; [[ ${g:0:1} == r ]] && v=$((v+4)); [[ ${g:1:1} == w ]] && v=$((v+2)); [[ ${g:2:1} == x ]] && v=$((v+1)); n="$n$v"; done', '`${perm:start:len}` slices a string.'),
        line('echo "${n#0}"', '`${n#0}` strips the leading 0 we started with.', ('What prints?', ['`600`', '`700`'], 0, '')),
    ], output='600'),
    quiz(
        ('What does 7 mean in a mode?', ['rwx', 'rw-'], 0, ''),
        ('Right mode for an SSH private key?', ['600', '777'], 0, ''),
    ),
    typealong('Mode decoder', '''
        ```
        644 -> rw-r--r--
        ```
    ''', ['sh.perms', 'sh.functions'], [
        walk('Write `bits()` turning one digit into rwx letters', '', '', 'bits() {\n  local d=$1 s=""\n  (( d & 4 )) && s+="r" || s+="-"\n  (( d & 2 )) && s+="w" || s+="-"\n  (( d & 1 )) && s+="x" || s+="-"\n  echo "$s"\n}', '`(( ))` is an arithmetic test; `s+=` appends.', [pattern('bits', r'bits\s*\(\)', 'Define bits().')]),
        walk('Decode 644 digit by digit', '', '', 'm=644\necho "$m -> $(bits ${m:0:1})$(bits ${m:1:1})$(bits ${m:2:1})"', '', [out('decode', '644 -> rw-r--r--')]),
    ]),
    assignment('Script mode', '''
        Using the same idea, print what `755` means: `rwxr-xr-x`.
    ''', ['Prints `rwxr-xr-x`'],
        'bits() {\n  local d=$1 s=""\n  (( d & 4 )) && s+="r" || s+="-"\n  (( d & 2 )) && s+="w" || s+="-"\n  (( d & 1 )) && s+="x" || s+="-"\n  echo "$s"\n}\nm=755\necho "$(bits ${m:0:1})$(bits ${m:1:1})$(bits ${m:2:1})"', ['sh.perms'],
        [out('Prints `rwxr-xr-x`', 'rwxr-xr-x')], ['Reuse bits().']),
], [('Octal 644 means?', 'Owner rw-, group r--, others r--.')])

lesson(3, 'Archives and disk usage', 12, ['sh.archive'], [
    teach('tar', '''
        `tar` bundles files into one archive:

        | command | does |
        |---|---|
        | `tar -czf out.tar.gz dir` | create, gzip-compressed |
        | `tar -tzf out.tar.gz` | list contents |
        | `tar -xzf out.tar.gz -C dest` | extract into dest |

        `du -sh dir` shows a folder's size; `df -h` shows free space per disk.
    '''),
    sread('Create and list', [
        line('mkdir -p site && echo "<h1>hi</h1>" > site/index.html && echo "body{}" > site/app.css', ''),
        line('tar -czf site.tar.gz site/index.html site/app.css', 'Listing files explicitly fixes their order.'),
        line('tar -tzf site.tar.gz', '', ('How many entries?', ['2', '1'], 0, '')),
    ], output='site/index.html\nsite/app.css'),
    teach('Restoring', '''
        Extract into a fresh folder and compare with `diff -r` to prove the backup is good: a backup you haven't restored is only a hope.
    '''),
    sread('Restore and verify', [
        line('mkdir -p s && echo "v1" > s/a.txt && tar -czf s.tgz s', ''),
        line('mkdir -p restore && tar -xzf s.tgz -C restore', ''),
        line('diff -r s restore/s && echo "backup verified"', '', ('What prints?', ['`backup verified`', 'A list of differences'], 0, '')),
    ], output='backup verified'),
    quiz(
        ('What does `-z` add to tar?', ['gzip compression', 'Zip format'], 0, ''),
        ('How do you prove a backup works?', ['Restore it and compare', 'Check its size'], 0, ''),
    ),
    typealong('Config backup', '''
        ```
        archived 2 files
        restore ok
        ```
    ''', ['sh.archive', 'sh.pipes'], [
        walk('Create two config files and archive the folder', '', '', 'mkdir -p etc && echo "a=1" > etc/app.conf && echo "b=2" > etc/db.conf\ntar -czf etc.tgz etc', '', [pattern('tar', r'tar\s+-czf\s+etc\.tgz', 'Create the archive.')]),
        walk('Count archived files, then restore and verify', '', '', 'echo "archived $(tar -tzf etc.tgz | grep -c "\\.conf$") files"\nmkdir -p back && tar -xzf etc.tgz -C back\ndiff -r etc back/etc && echo "restore ok"', '', [out('backup', 'archived 2 files\nrestore ok')]),
    ]),
    assignment('List an archive', '''
        Put `notes.txt` (containing `hi`) into `n.tgz` and list the archive.
    ''', ['Prints `notes.txt`'],
        'echo "hi" > notes.txt\ntar -czf n.tgz notes.txt\ntar -tzf n.tgz', ['sh.archive'],
        [out('Prints `notes.txt`', 'notes.txt')], ['-czf then -tzf.']),
], [('tar -xzf does what?', 'Extracts a gzip-compressed archive.')])
