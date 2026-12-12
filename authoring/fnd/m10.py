# Foundations Module 10: the terminal.
MOD[0] = 'fnd-m10'

CONCEPTS.update({
    'fnd.cli': 'the command line and paths',
    'fnd.files': 'reading and writing files',
    'fnd.args': 'program arguments and exit codes',
})

lesson(1, 'Command line and paths', 12, ['fnd.cli'], [
    teach('Talking to the computer in text', '''
        A **terminal** runs a **shell** where you type commands: `cd` changes folder, `ls` (or `dir` on Windows) lists files, `python main.py` runs a program.

        Files live in a tree of folders. A **path** names a location: `C:\\Users\\nathan\\code\\main.py` (absolute) or `code/main.py` (relative to where you are). Python's `pathlib` handles paths on any OS.
    '''),
    sread('pathlib', [
        line('from pathlib import Path', ''),
        line('p = Path("projects") / "academy" / "main.py"', '`/` joins path parts on any OS.'),
        line('print(p.name, p.suffix, p.parent.name)', '', ('What prints?', ['`main.py .py academy`', '`projects .py main`'], 0, '')),
    ], output='main.py .py academy'),
    teach('Where am I?', '''
        `Path.cwd()` is the current folder: relative paths start there. Run a script from a different folder and its relative paths change, a classic beginner bug.
    '''),
    sread('Current folder', [
        line('from pathlib import Path', ''),
        line('print((Path.cwd() / "main.py").exists())', 'The lesson runs in the folder holding main.py.', ('What prints?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('Which command changes folder?', ['`cd`', '`ls`'], 0, ''),
        ('A relative path starts from?', ['The current folder', 'The drive root'], 0, ''),
    ),
    typealong('Path parts', '''
        ```
        file: lap_log.csv
        type: .csv
        stem: lap_log
        ```
    ''', ['fnd.cli'], [
        walk('Build a path', '', '', 'from pathlib import Path\np = Path("data") / "lap_log.csv"', '', [pattern('path', r'Path\("data"\)', 'Build the path.')]),
        walk('Print its parts', '`.stem` is the name without the extension.', '', 'print("file:", p.name)\nprint("type:", p.suffix)\nprint("stem:", p.stem)', '', [out('parts', 'file: lap_log.csv\ntype: .csv\nstem: lap_log')]),
    ]),
    assignment('Change extension', '''
        Use `Path("notes.txt").with_suffix(".md")` and print its name: `notes.md`.
    ''', ['Prints `notes.md`'],
        'from pathlib import Path\nprint(Path("notes.txt").with_suffix(".md").name)', ['fnd.cli'],
        [out('Prints `notes.md`', 'notes.md')], ['with_suffix swaps the extension.']),
], [('Absolute vs relative path?', 'Absolute starts from the root; relative from the current folder.')])

lesson(2, 'Files', 15, ['fnd.files'], [
    teach('Data that outlives the program', '''
        Variables vanish when a program ends; **files** persist. With pathlib:

        ```python
        Path("log.txt").write_text("lap 1\\n")
        text = Path("log.txt").read_text()
        ```

        For appending or line-by-line work, use `open` in a `with` block, which closes the file automatically:

        ```python
        with open("log.txt", "a") as f:
            f.write("lap 2\\n")
        ```
    '''),
    sread('Write then read', [
        line('from pathlib import Path', ''),
        line('Path("log.txt").write_text("lap 1\\n")', ''),
        line('with open("log.txt", "a") as f:', '"a" appends.'),
        line('    f.write("lap 2\\n")', ''),
        line('print(Path("log.txt").read_text().splitlines())', '', ('What prints?', ["`['lap 1', 'lap 2']`", "`['lap 2']`"], 0, '')),
    ], output="['lap 1', 'lap 2']"),
    teach('CSV', '''
        Comma-separated files are everywhere (spreadsheets export them). Split each line on commas, or use the `csv` module for real data with quotes.
    '''),
    sread('Reading CSV lines', [
        line('from pathlib import Path', ''),
        line('Path("laps.csv").write_text("Ava,61\\nSam,59\\n")', ''),
        line('for row in Path("laps.csv").read_text().splitlines():', ''),
        line('    name, t = row.split(",")', ''),
        line('    print(name, int(t) + 1)', '', ('What prints first?', ['`Ava 62`', '`Ava 61`'], 0, '')),
    ], output='Ava 62\nSam 60'),
    quiz(
        ('Why use `with open(...)`?', ['The file closes automatically', 'It is faster'], 0, ''),
        ('Which mode appends?', ['"a"', '"w"'], 0, '"w" overwrites.'),
    ),
    typealong('Save and load settings', '''
        ```
        saved 2 settings
        mode = race
        limit = 7500
        ```
    ''', ['fnd.files', 'fnd.collections'], [
        walk('Write settings as key=value lines', '', '', 'from pathlib import Path\nsettings = {"mode": "race", "limit": "7500"}\nlines = [k + "=" + v for k, v in settings.items()]\nPath("settings.txt").write_text("\\n".join(lines))\nprint("saved", len(lines), "settings")', 'A list comprehension builds a list in one line.', [out('save', 'saved 2 settings')]),
        walk('Read them back', '', '', 'for line in Path("settings.txt").read_text().splitlines():\n    key, value = line.split("=")\n    print(key, "=", value)', '', [out('load', 'saved 2 settings\nmode = race\nlimit = 7500')]),
    ]),
    assignment('Count lines', '''
        Write three lines (`a`, `b`, `c`) to `x.txt` and print how many lines it has: `3`.
    ''', ['Prints `3`'],
        'from pathlib import Path\nPath("x.txt").write_text("a\\nb\\nc\\n")\nprint(len(Path("x.txt").read_text().splitlines()))', ['fnd.files'],
        [out('Prints `3`', '3')], ['splitlines() then len().']),
], [('How do you append to a file in Python?', 'open(path, "a") inside a with block.')])

lesson(3, 'Arguments and exit codes', 12, ['fnd.args'], [
    teach('Programs talking to programs', '''
        Command-line programs take **arguments**: `python resize.py photo.jpg 800`. Python puts them in `sys.argv` (a list; `sys.argv[0]` is the script name).

        When a program finishes it returns an **exit code**: 0 for success, anything else for failure. Scripts and CI pipelines check it. `sys.exit(1)` ends with code 1.
    '''),
    sread('sys.argv', [
        line('import sys', ''),
        line('sys.argv = ["resize.py", "photo.jpg", "800"]', 'Pretend these were typed in the terminal.'),
        line('name, width = sys.argv[1], int(sys.argv[2])', ''),
        line('print(f"resize {name} to {width}px")', '', ('What prints?', ['`resize photo.jpg to 800px`', '`resize resize.py to 800px`'], 0, '')),
    ], output='resize photo.jpg to 800px'),
    teach('Usage messages', '''
        If the arguments are wrong, print how to use the program and exit with a non-zero code. Never crash with a confusing traceback.
    '''),
    sread('Exit codes', [
        line('import sys', ''),
        line('try:', ''),
        line('    sys.exit(2)', ''),
        line('except SystemExit as e:', '`sys.exit` raises SystemExit; we catch it to look.'),
        line('    print("exit code", e.code)', '', ('What prints?', ['`exit code 2`', '`exit code 0`'], 0, '')),
    ], output='exit code 2'),
    quiz(
        ('What is `sys.argv[0]`?', ['The script name', 'The first argument'], 0, ''),
        ('Which exit code means success?', ['0', '1'], 0, ''),
    ),
    typealong('Greeter tool', '''
        ```
        usage: greet.py NAME
        hello, Ava!
        ```
    ''', ['fnd.args', 'fnd.functions'], [
        walk('Write `main(argv)` that prints usage and returns 2 without a name', '', '', 'def main(argv):\n    if len(argv) < 2:\n        print("usage: greet.py NAME")\n        return 2\n    print(f"hello, {argv[1]}!")\n    return 0', 'Returning the code makes main easy to test.', [pattern('main', r'def\s+main\(argv\):', 'Define main(argv).')]),
        walk('Call it with no name, then with Ava', '', '', 'main(["greet.py"])\nmain(["greet.py", "Ava"])', '', [out('greet', 'usage: greet.py NAME\nhello, Ava!')]),
    ]),
    assignment('Sum the arguments', '''
        Given `argv = ["add.py", "3", "4", "5"]`, print the sum of the numbers after the script name: `12`.
    ''', ['Prints `12`'],
        'argv = ["add.py", "3", "4", "5"]\ntotal = 0\nfor a in argv[1:]:\n    total += int(a)\nprint(total)', ['fnd.args'],
        [out('Prints `12`', '12')], ['argv[1:] skips the script name.']),
], [('What is an exit code?', 'A number a program returns when it ends: 0 success, non-zero failure.')])
