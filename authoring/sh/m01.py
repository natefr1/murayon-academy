# Bash Module 1: the Linux terminal.
MOD[0] = 'sh-m01'

CONCEPTS.update({
    'sh.echo': 'echo and comments',
    'sh.dirs': 'directories: mkdir, cd, pwd, ls',
    'sh.files': 'files: touch, cat, cp, mv, rm',
})

lesson(1, 'Your first commands', 10, ['sh.echo'], [
    teach('The shell', '''
        A **shell** reads commands and runs programs. Bash is the standard shell on Linux and macOS servers, and comes with Git Bash on Windows.

        A command is a program name followed by **arguments**, separated by spaces:

        ```bash
        echo hello world
        ```

        `echo` prints its arguments. A script is just a file of commands that run top to bottom. Lines starting with `#` are comments.
    '''),
    sread('echo', [
        line('# my first script', 'Comments are ignored.'),
        line('echo "Hello from Bash"', 'Quotes keep the words together as one argument.'),
        line('echo one two   three', 'Unquoted extra spaces collapse: each word is a separate argument.', ('What prints?', ['`one two three`', '`one two   three`'], 0, 'echo joins its arguments with single spaces.')),
    ], output='Hello from Bash\none two three'),
    teach('Quotes keep spacing', '''
        `echo "a   b"` prints the spaces exactly, because the whole quoted text is **one** argument. Quote text you want printed as-is.
    '''),
    sread('Quoted spacing', [
        line('echo "lap   1"', '', ('What prints?', ['`lap   1`', '`lap 1`'], 0, '')),
        line('echo -n "no newline"; echo " here"', '`-n` skips the newline; `;` separates commands on one line.'),
    ], output='lap   1\nno newline here'),
    quiz(
        ('How do you write a comment in Bash?', ['`# comment`', '`// comment`'], 0, ''),
        ('What separates two commands on one line?', ['`;`', '`,`'], 0, ''),
    ),
    typealong('Status board', '''
        ```
        === MURAYON ===
        system online
        ```
    ''', ['sh.echo'], [
        walk('Print the header line', '', '', 'echo "=== MURAYON ==="', '', [out('header', '=== MURAYON ===')]),
        walk('Print the status line', '', '', 'echo "system online"', '', [out('status', '=== MURAYON ===\nsystem online')]),
    ]),
    assignment('Two lines', '''
        Print `Nathan` and then `Houston, TX` on separate lines, with a comment at the top.
    ''', ['Prints `Nathan` then `Houston, TX`'],
        '# who and where\necho "Nathan"\necho "Houston, TX"', ['sh.echo'],
        [out('Prints `Nathan` then `Houston, TX`', 'Nathan\nHouston, TX')], ['One echo per line.']),
], [('What does echo do?', 'Prints its arguments separated by spaces.')])

lesson(2, 'Directories', 12, ['sh.dirs'], [
    teach('Where am I?', '''
        The shell always has a **current directory**.

        | command | does |
        |---|---|
        | `pwd` | print working directory |
        | `ls` | list files |
        | `mkdir name` | make a directory (`-p` makes parents too) |
        | `cd name` | change directory (`cd ..` goes up) |

        Paths starting with `/` are absolute; others are relative to where you are.
    '''),
    sread('Making folders', [
        line('mkdir -p garage/tools', 'Creates garage and garage/tools.'),
        line('cd garage', ''),
        line('ls', '', ('What prints?', ['`tools`', '`garage`'], 0, 'We are inside garage now.')),
    ], output='tools'),
    teach('Getting back', '''
        `cd ..` goes up one level. `basename "$PWD"` prints just the current folder's name (`$PWD` holds the full path).
    '''),
    sread('Up and down', [
        line('mkdir -p shop/parts && cd shop/parts', '`&&` runs the second command only if the first succeeded.'),
        line('basename "$PWD"', ''),
        line('cd ..', ''),
        line('basename "$PWD"', '', ('What prints second?', ['`shop`', '`parts`'], 0, '')),
    ], output='parts\nshop'),
    quiz(
        ('Which command shows the current directory?', ['`pwd`', '`cd`'], 0, ''),
        ('What does `mkdir -p a/b` do?', ['Creates a and a/b', 'Fails if a is missing'], 0, ''),
    ),
    typealong('Project skeleton', '''
        ```
        docs
        src
        ```
    ''', ['sh.dirs'], [
        walk('Create `project/src` and `project/docs`', '', '', 'mkdir -p project/src project/docs', '', [pattern('mkdir', r'mkdir\s+-p\s+project/src', 'Use mkdir -p.')]),
        walk('List the project folder', '`ls` sorts names alphabetically.', '', 'ls project', '', [out('list', 'docs\nsrc')]),
    ]),
    assignment('Nested folders', '''
        Create `cars/rx7/parts`, `cd` into `cars/rx7`, and print the current folder name with `basename "$PWD"`.
    ''', ['Prints `rx7`'],
        'mkdir -p cars/rx7/parts\ncd cars/rx7\nbasename "$PWD"', ['sh.dirs'],
        [out('Prints `rx7`', 'rx7')], ['mkdir -p, cd, basename.']),
], [('Absolute vs relative path?', 'Absolute starts with /; relative is from the current directory.')])

lesson(3, 'Files', 12, ['sh.files'], [
    teach('Working with files', '''
        | command | does |
        |---|---|
        | `touch f` | create an empty file |
        | `cat f` | print a file |
        | `cp a b` | copy |
        | `mv a b` | move or rename |
        | `rm f` | delete (no recycle bin!) |

        `echo "text" > f` writes text into a file (you'll learn `>` properly in Module 4).
    '''),
    sread('Copy and rename', [
        line('echo "13B rotary" > engine.txt', ''),
        line('cp engine.txt backup.txt', ''),
        line('mv engine.txt motor.txt', ''),
        line('ls', '', ('What prints?', ['`backup.txt` and `motor.txt`', '`engine.txt`'], 0, '')),
    ], output='backup.txt\nmain.sh\nmotor.txt', intro='Scripts run in a fresh folder that holds only `main.sh`.'),
    teach('Reading files', '''
        `cat` prints a whole file. `rm` deletes for good: there's no undo, so check what you're deleting.
    '''),
    sread('cat and rm', [
        line('echo "FC3S" > model.txt', ''),
        line('cat model.txt', ''),
        line('rm model.txt', ''),
        line('ls model.txt 2>/dev/null || echo "gone"', '`||` runs when the left side fails.', ('What prints last?', ['`gone`', '`model.txt`'], 0, '')),
    ], output='FC3S\ngone'),
    quiz(
        ('How do you rename a file?', ['`mv old new`', '`cp old new`'], 0, ''),
        ('Can you undo `rm`?', ['No', 'Yes, from the trash'], 0, ''),
    ),
    typealong('Parts list', '''
        ```
        turbo
        turbo
        ```
    ''', ['sh.files', 'sh.echo'], [
        walk('Write `turbo` into parts.txt', '', '', 'echo "turbo" > parts.txt', '', [pattern('write', r'echo\s+"?turbo"?\s*>\s*parts\.txt', 'Write with >.')]),
        walk('Copy it to spare.txt', '', '', 'cp parts.txt spare.txt', '', [pattern('cp', r'cp\s+parts\.txt\s+spare\.txt', 'Use cp.')]),
        walk('Print both files', '', '', 'cat parts.txt spare.txt', '', [out('cat', 'turbo\nturbo')]),
    ]),
    assignment('Rename and show', '''
        Write `v1` into `draft.txt`, rename it to `final.txt`, and print it with `cat`.
    ''', ['Prints `v1`'],
        'echo "v1" > draft.txt\nmv draft.txt final.txt\ncat final.txt', ['sh.files'],
        [out('Prints `v1`', 'v1')], ['echo >, mv, cat.']),
], [('What does mv do?', 'Moves or renames a file.')])
