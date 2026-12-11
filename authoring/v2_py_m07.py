# Python Module 7: files and data. Executed inside v2_python.py.
MOD[0] = 'py-m07'

CONCEPTS.update({
    'py.fstring': 'f-strings: f"Lap {n}"',
    'py.write-file': 'with open(..., "w"): writing a file',
    'py.read-file': 'reading a file, .strip()',
    'py.append-file': 'appending with "a"',
    'py.split': '.split(): breaking text into parts',
    'py.json': 'json: saving and loading structured data',
    'py.csv': 'csv: reading and writing tables',
    'py.pathlib': 'pathlib.Path',
})

FILE = [mistake(r'open\([^)]*\)\s*$', 'Use `with open(...) as f:` so the file is closed for you.'),
        mistake(r'(?m)^with\s+open\([^)]*\)\s+as\s+\w+\s*$', 'The `with` line ends with a colon.')]

def fwalk(*a, **k):
    w = bwalk(*a, **k)
    w['mistakes'] = FILE + w['mistakes']
    return w

# ---------------------------------------------------------------- 1
lesson(1, 'f-strings: easier text', 12, ['py.fstring'], [
    teach('No more str() and +', '''
        Joining text with `+` and `str()` gets messy. An **f-string** lets you drop values straight into text:

        ```python
        lap = 3
        print(f"Lap {lap}")
        ```

        Put `f` right before the opening quote, then write any variable (or expression) inside `{ }`. Numbers are converted for you.
    '''),
    read('Before and after', [
        line('name = "Ava"', ''),
        line('laps = 12', ''),
        line('print(name + " ran " + str(laps) + " laps")', 'The old way.'),
        line('print(f"{name} ran {laps} laps")', 'The f-string way: same result.', ('Do both lines show the same text?', ['Yes', 'No'], 0, '')),
    ], output='Ava ran 12 laps\nAva ran 12 laps'),
    teach('Expressions and decimals', '''
        Anything inside `{ }` is worked out first: `f"{laps * 2}"`.

        Add `:.2f` to show a decimal number with exactly 2 decimal places:

        ```python
        print(f"{58.4567:.2f}")   # 58.46
        ```
    '''),
    read('Maths and rounding', [
        line('price = 19.5', ''),
        line('print(f"Two cost {price * 2}")', 'Maths inside the braces.'),
        line('print(f"{price:.2f}")', 'Two decimal places.', ('What does this show?', ['`19.5`', '`19.50`'], 1, '')),
    ], output='Two cost 39.0\n19.50'),
    quiz(
        ('What does `f"{2 + 3}"` give?', ['`"2 + 3"`', '`"5"`'], 1, ''),
        ('What is missing in `"Lap {n}"` to make it an f-string?', ['Nothing', 'An `f` before the quote'], 1, ''),
    ),
    typealong('Lap summary', '''
        We'll show a lap summary with an f-string:

        ```
        Ava: lap 3 in 58.46s
        ```
    ''', ['py.fstring', 'py.variable', 'py.print', 'py.string'], [
        fwalk('Store `"Ava"` in `driver`, `3` in `lap`, and `58.4567` in `secs`', '', 'Three variable lines.', 'driver = "Ava"\nlap = 3\nsecs = 58.4567', '',
              [probe('vars set', '(driver, lap, secs)', "('Ava', 3, 58.4567)", 'Set the three variables.')]),
        fwalk('Show `driver: lap N in X.XXs` using one f-string, with `secs` to 2 decimals', '', '`:.2f` inside the braces for secs.',
              'print(f"{driver}: lap {lap} in {secs:.2f}s")', '', [out('summary', 'Ava: lap 3 in 58.46s')],
              [mistake(r'print\(\s*"\{', 'Put `f` before the opening quote.')]),
    ]),
    assignment('Receipt line', '''
        Store `"oil"` in `item` and `24.5` in `price`. Using one f-string, show `oil costs $24.50`.
    ''', ['Shows `oil costs $24.50`', 'Uses an f-string'],
        'item = "oil"\nprice = 24.5\nprint(f"{item} costs ${price:.2f}")', ['py.fstring', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `oil costs $24.50`', 'oil costs $24.50'), pattern('Uses an f-string', r'\bf"', 'Use an f-string: `f"..."`.')],
        ['`{price:.2f}` gives two decimals.']),
], [('What does an f-string do?', 'Puts values into text: `f"Lap {n}"`.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Writing a file', 15, ['py.write-file'], [
    teach('Saving text to disk', '''
        Variables disappear when the program ends. Files stay. To write one:

        ```python
        with open("notes.txt", "w") as f:
            f.write("Hello\\n")
        ```

        - `open(name, "w")` opens the file for **writing** (creating it, or emptying it if it exists).
        - `as f` names the open file `f`.
        - `with` closes the file automatically when the indented block ends.
    '''),
    read('Writing two lines', [
        line('with open("log.txt", "w") as f:', 'Opens (or creates) log.txt for writing.'),
        line('    f.write("start\\n")', '`\\n` is a line break. `write` does not add one for you.'),
        line('    f.write("done\\n")', ''),
        line('print("saved")', 'After the block the file is closed and saved.', ('What does the program show on screen?', ['`saved`', '`start` and `done`'], 0, 'Writing goes into the file, not the screen.')),
    ], output='saved'),
    teach('"w" replaces everything', '''
        Opening with `"w"` **erases** what was in the file before. Writing twice with `"w"` leaves only the second write.

        Remember the `\\n`: without it, everything lands on one line.
    '''),
    read('Overwriting', [
        line('with open("t.txt", "w") as f:', ''),
        line('    f.write("first\\n")', ''),
        line('with open("t.txt", "w") as f:', 'Opening with "w" again empties it.'),
        line('    f.write("second\\n")', ''),
        line('print(open("t.txt").read())', 'A quick peek at the file (reading comes next lesson).', ('What does this show?', ['`first` and `second`', 'Only `second`'], 1, '')),
    ], output='second\n'),
    quiz(
        ('What does `"w"` do to an existing file?', ['Adds to the end', 'Erases it and starts fresh'], 1, ''),
        ('Why use `with`?', ['It is faster', 'It closes the file for you'], 1, ''),
        ('What does `\\n` write?', ['The letter n', 'A line break'], 1, ''),
    ),
    typealong('Save a lap log', '''
        We'll write two lap times to `laps.txt`, then confirm on screen:

        ```
        saved laps.txt
        ```
    ''', ['py.write-file', 'py.fstring', 'py.print', 'py.string'], [
        fwalk('Open `"laps.txt"` for writing as `f` using `with`', '', '`with open(..., "w") as f:`', 'with open("laps.txt", "w") as f:', '',
              [pattern('with open', r'(?m)^with\s+open\(\s*"laps\.txt"\s*,\s*"w"\s*\)\s+as\s+f\s*:\s*$', 'Write `with open("laps.txt", "w") as f:`.')]),
        fwalk('Inside, write `"58\\n"` and `"61\\n"`', 'One time per line.', 'Two `f.write(...)` lines, 4 spaces.', '    f.write("58\\n")\n    f.write("61\\n")', '',
              [probe('file contents', 'open("laps.txt").read()', "'58\\n61\\n'", 'Write `"58\\n"` then `"61\\n"`.')]),
        fwalk('After the block, show **saved laps.txt**', '', 'Left edge.', 'print("saved laps.txt")', '', [out('saved', 'saved laps.txt')]),
    ]),
    assignment('Shopping file', '''
        Write `oil` and `filter`, each on its own line, to a file called `shop.txt`. Then show `done`.
    ''', ['File `shop.txt` holds oil and filter on two lines', 'Shows `done`'],
        'with open("shop.txt", "w") as f:\n    f.write("oil\\n")\n    f.write("filter\\n")\nprint("done")', ['py.write-file', 'py.print', 'py.string'],
        [probe('File `shop.txt` holds oil and filter on two lines', 'open("shop.txt").read()', "'oil\\nfilter\\n'", 'Write `"oil\\n"` and `"filter\\n"` to shop.txt.'),
         out('Shows `done`', 'done')],
        ['`with open("shop.txt", "w") as f:`', 'End each line with `\\n`.']),
], [('How do you write a file safely?', '`with open(name, "w") as f: f.write(...)`')])

# ---------------------------------------------------------------- 3
lesson(3, 'Reading a file', 15, ['py.read-file'], [
    teach('Reading it back', '''
        Open with `"r"` (read) and call `.read()` to get the whole file as one string:

        ```python
        with open("notes.txt", "r") as f:
            text = f.read()
        ```

        `"r"` is the default, so `open("notes.txt")` means the same. Reading a file that doesn't exist raises `FileNotFoundError`.
    '''),
    read('Write then read', [
        line('with open("n.txt", "w") as f:', ''),
        line('    f.write("RX-7\\nS13\\n")', ''),
        line('with open("n.txt") as f:', 'Read mode by default.'),
        line('    text = f.read()', 'The whole file as one string.'),
        line('print(len(text))', 'Counts characters, including the two line breaks.', ('What does this show?', ['`7`', '`9`'], 1, 'RX-7 (4) + \\n + S13 (3) + \\n = 9.')),
    ], output='9'),
    teach('Line by line, and strip()', '''
        Looping over an open file gives one **line** at a time:

        ```python
        for line in f:
            print(line.strip())
        ```

        Each line still ends with its `\\n`. `.strip()` removes spaces and line breaks from both ends of a string.
    '''),
    read('Looping over lines', [
        line('with open("c.txt", "w") as f:', ''),
        line('    f.write("RX-7\\nS13\\n")', ''),
        line('with open("c.txt") as f:', ''),
        line('    for line in f:', 'One line per round.'),
        line('        print(line.strip())', 'Without strip, there would be blank lines between them.', ('What does the program show?', ['`RX-7` and `S13` on two lines', 'The whole file on one line'], 0, '')),
    ], output='RX-7\nS13'),
    quiz(
        ('What does `.read()` give?', ['A list of lines', 'The whole file as one string'], 1, ''),
        ('What does `"  hi\\n".strip()` give?', ['`"hi"`', '`"  hi"`'], 0, ''),
    ),
    typealong('Lap total from a file', '''
        We'll save lap times, read them back line by line, and add them up:

        ```
        119
        ```
    ''', ['py.read-file', 'py.write-file', 'py.for-list', 'py.counter', 'py.int-convert', 'py.variable', 'py.math', 'py.print'], [
        fwalk('Write `"58\\n61\\n"` to `laps.txt`', 'Something to read back.', '', 'with open("laps.txt", "w") as f:\n    f.write("58\\n61\\n")', '',
              [probe('file written', 'open("laps.txt").read()', "'58\\n61\\n'", 'Write the two times to laps.txt.')]),
        fwalk('Store `0` in `total`', '', '', 'total = 0', '', [probe('total 0', 'total', '0', 'Write `total = 0`.')]),
        fwalk('Open `laps.txt` for reading as `f` and loop over its lines as `line`', '', 'A `with` line, then a `for` at 4 spaces.',
              'with open("laps.txt") as f:\n    for line in f:', '', [pattern('loop', r'(?m)^with\s+open\(\s*"laps\.txt"\s*(,\s*"r"\s*)?\)\s+as\s+f\s*:\s*\n    for\s+line\s+in\s+f\s*:', 'Open the file and loop `for line in f:`.')]),
        fwalk('Inside the loop, add the line (as a whole number) to `total`', 'Each line is text like "58\\n"; strip it and convert it.', '8 spaces; `int(line.strip())`.',
              '        total = total + int(line.strip())', '', [probe('total adds', 'total', '119', 'Write `        total = total + int(line.strip())`.')]),
        fwalk('After everything, show `total`', '', 'Left edge.', 'print(total)', '', [out('119', '119')]),
    ]),
    assignment('Count lines', '''
        Write `"a\\nb\\nc\\n"` to `items.txt`. Then read it line by line, count the lines, and show the count.
    ''', ['Shows `3`', 'Reads the file with a loop'],
        'with open("items.txt", "w") as f:\n    f.write("a\\nb\\nc\\n")\ncount = 0\nwith open("items.txt") as f:\n    for line in f:\n        count = count + 1\nprint(count)',
        ['py.read-file', 'py.write-file', 'py.for-list', 'py.counter', 'py.variable', 'py.math', 'py.print'],
        [out('Shows `3`', '3'), pattern('Reads the file with a loop', r'for\s+\w+\s+in\s+f\s*:', 'Loop over the open file with `for line in f:`.')],
        ['Start a counter at 0 and add 1 per line.']),
], [('How do you loop over a file\'s lines?', '`for line in f:` (use `.strip()` to drop the line break).')])

# ---------------------------------------------------------------- 4
lesson(4, 'Appending to a file', 12, ['py.append-file'], [
    teach('Adding without erasing', '''
        `"w"` erases the file. `"a"` (**append**) keeps what's there and adds to the end:

        ```python
        with open("log.txt", "a") as f:
            f.write("new entry\\n")
        ```

        If the file doesn't exist yet, `"a"` creates it. Perfect for logs that grow over time.
    '''),
    read('Two appends', [
        line('with open("log.txt", "a") as f:', 'Creates log.txt.'),
        line('    f.write("boot\\n")', ''),
        line('with open("log.txt", "a") as f:', 'Opens again, keeping "boot".'),
        line('    f.write("ready\\n")', 'Added after it.'),
        line('print(open("log.txt").read().strip())', '', ('What does this show?', ['Only `ready`', '`boot` then `ready`'], 1, '')),
    ], output='boot\nready'),
    teach('Choosing the mode', '''
        | Mode | Does |
        |---|---|
        | `"r"` | read (default) |
        | `"w"` | write: erase first |
        | `"a"` | append: add to the end |

        Pick `"a"` whenever earlier data must survive.
    '''),
    read('w after a', [
        line('with open("x.txt", "a") as f:', ''),
        line('    f.write("1\\n")', ''),
        line('with open("x.txt", "w") as f:', '"w" erases.'),
        line('    f.write("2\\n")', ''),
        line('print(open("x.txt").read().strip())', '', ('What does this show?', ['`1` and `2`', 'Only `2`'], 1, '')),
    ], output='2'),
    quiz(
        ('Which mode adds to the end?', ['`"w"`', '`"a"`', '`"r"`'], 1, ''),
        ('What happens with `"a"` if the file does not exist?', ['Error', 'It is created'], 1, ''),
    ),
    typealong('Session log', '''
        We'll log three events with append mode, then show the log:

        ```
        start
        lap
        stop
        ```
    ''', ['py.append-file', 'py.read-file', 'py.for-list', 'py.list', 'py.print', 'py.string'], [
        fwalk('Store `["start", "lap", "stop"]` in `events`', '', '', 'events = ["start", "lap", "stop"]', '',
              [probe('events', 'events', "['start', 'lap', 'stop']", 'Store the three events.')]),
        fwalk('Loop over `events`; for each, append it plus `"\\n"` to `session.txt`', 'Opening with "a" each time keeps earlier entries.',
              '`for`, then a `with open(..., "a")` inside, then the write.', 'for e in events:\n    with open("session.txt", "a") as f:\n        f.write(e + "\\n")', '',
              [probe('file has all three', 'open("session.txt").read()', "'start\\nlap\\nstop\\n'", 'Append each event with "a" mode.')]),
        fwalk('Show the file\'s contents, stripped', '', 'Read it and `.strip()` the whole text.', 'print(open("session.txt").read().strip())', '',
              [out('log', 'start\nlap\nstop')]),
    ]),
    assignment('Guest book', '''
        Append `Ava` then `Sam` (each followed by `\\n`) to `guests.txt`, using **two separate** `with open(..., "a")` blocks. Then show the file's stripped contents.
    ''', ['Shows `Ava` then `Sam`', 'Uses append mode'],
        'with open("guests.txt", "a") as f:\n    f.write("Ava\\n")\nwith open("guests.txt", "a") as f:\n    f.write("Sam\\n")\nprint(open("guests.txt").read().strip())',
        ['py.append-file', 'py.read-file', 'py.print', 'py.string'],
        [out('Shows `Ava` then `Sam`', 'Ava\nSam'), pattern('Uses append mode', r'open\([^)]*"a"\s*\)', 'Open with `"a"`.')],
        ['Mode `"a"` in both `open` calls.']),
], [('"w" vs "a"?', '"w" erases first; "a" adds to the end.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Splitting text', 12, ['py.split'], [
    teach('One string into a list', '''
        `.split()` breaks a string into a **list** of parts. With no argument it splits on spaces:

        ```python
        "RX-7 S13 AE86".split()
        # ['RX-7', 'S13', 'AE86']
        ```

        Give it a separator to split on something else: `"a,b,c".split(",")` gives `['a', 'b', 'c']`.
    '''),
    read('Splitting on commas', [
        line('row = "Ava,58,61"', 'One line of data.'),
        line('parts = row.split(",")', 'Breaks at each comma.'),
        line('print(parts[0])', '', ('What does this show?', ['`Ava,58,61`', '`Ava`'], 1, '')),
        line('print(int(parts[1]) + int(parts[2]))', 'The parts are text; convert to add.', ('What does this show?', ['`5861`', '`119`'], 1, '')),
    ], output='Ava\n119'),
    teach('Joining back', '''
        The opposite is `.join()`: put a separator **between** the items of a list:

        ```python
        ", ".join(["RX-7", "S13"])
        # 'RX-7, S13'
        ```

        Note the order: the separator string comes first, the list goes in the brackets.
    '''),
    read('join', [
        line('cars = ["RX-7", "S13", "AE86"]', ''),
        line('print(" | ".join(cars))', '', ('What does this show?', ['`RX-7 | S13 | AE86`', "`['RX-7', 'S13', 'AE86']`"], 0, '')),
    ], output='RX-7 | S13 | AE86'),
    quiz(
        ('What is `"a b".split()`?', ["`['a', 'b']`", '`"ab"`'], 0, ''),
        ('What is `"-".join(["x", "y"])`?', ['`"x-y"`', '`"-xy"`'], 0, ''),
    ),
    typealong('Parse a result line', '''
        We'll split a comma-separated result and show the driver and their total:

        ```
        Sam: 117
        ```
    ''', ['py.split', 'py.index', 'py.list', 'py.int-convert', 'py.fstring', 'py.variable', 'py.math', 'py.print', 'py.string'], [
        fwalk('Store `"Sam,58,59"` in `row`', '', '', 'row = "Sam,58,59"', '', [probe('row', 'row', "'Sam,58,59'", 'Store the text in `row`.')]),
        fwalk('Split `row` on commas into `parts`', '', '`.split(",")`', 'parts = row.split(",")', '', [probe('parts', 'parts', "['Sam', '58', '59']", 'Write `parts = row.split(",")`.')]),
        fwalk('Store the sum of the two times (as numbers) in `total`', 'The parts are text, so convert them.', '`int(parts[1]) + int(parts[2])`.',
              'total = int(parts[1]) + int(parts[2])', '', [probe('total', 'total', '117', 'Convert both and add them.')]),
        fwalk('Show `name: total` with an f-string', '', '', 'print(f"{parts[0]}: {total}")', '', [out('Sam: 117', 'Sam: 117')]),
    ]),
    assignment('Parse a score line', '''
        Store `"Lee,60,62"` in `row`. Split it on commas, add the two numbers, and show `Lee: 122` using an f-string.
    ''', ['Shows `Lee: 122`', 'Uses split'],
        'row = "Lee,60,62"\nparts = row.split(",")\ntotal = int(parts[1]) + int(parts[2])\nprint(f"{parts[0]}: {total}")',
        ['py.split', 'py.index', 'py.list', 'py.int-convert', 'py.fstring', 'py.variable', 'py.math', 'py.print', 'py.string'],
        [out('Shows `Lee: 122`', 'Lee: 122'), pattern('Uses split', r'\.split\(', 'Use `.split(",")`.')],
        ['The parts are text: convert the numbers with `int()`.']),
], [('What does `.split(",")` do?', 'Breaks a string into a list at each comma.')])

# ---------------------------------------------------------------- 6
lesson(6, 'JSON: saving structured data', 15, ['py.json'], [
    teach('Dictionaries and lists as text', '''
        **JSON** is a text format for data: it looks almost exactly like Python dictionaries and lists. Almost every app and website speaks it.

        ```python
        import json
        text = json.dumps({"model": "RX-7", "hp": 255})
        data = json.loads(text)
        ```

        `dumps` turns data into a JSON **string**; `loads` turns it back. (The *s* is for *string*.)
    '''),
    read('Round trip', [
        line('import json', 'Loads the json module from the standard library.'),
        line('car = {"model": "RX-7", "hp": 255}', ''),
        line('text = json.dumps(car)', 'A string now.'),
        line('print(text)', 'JSON always uses double quotes.'),
        line('back = json.loads(text)', 'A dictionary again.'),
        line('print(back["hp"] + 45)', '', ('What does this show?', ['`300`', 'An error'], 0, 'It is a real dictionary with a real number.')),
    ], output='{"model": "RX-7", "hp": 255}\n300'),
    teach('Saving to a file', '''
        `json.dump(data, f)` writes data to an open file; `json.load(f)` reads it back:

        ```python
        with open("save.json", "w") as f:
            json.dump(save, f)

        with open("save.json") as f:
            save = json.load(f)
        ```

        This is how apps save settings and game progress.
    '''),
    read('Save and load', [
        line('import json', ''),
        line('settings = {"theme": "dark", "volume": 7}', ''),
        line('with open("settings.json", "w") as f:', ''),
        line('    json.dump(settings, f)', 'Saved.'),
        line('with open("settings.json") as f:', ''),
        line('    loaded = json.load(f)', 'Loaded back.'),
        line('print(loaded["theme"])', '', ('What does this show?', ['`dark`', '`theme`'], 0, '')),
    ], output='dark'),
    quiz(
        ('Which turns data into a JSON string?', ['`json.dumps`', '`json.loads`'], 0, ''),
        ('Which reads JSON from an open file?', ['`json.load(f)`', '`json.dump(f)`'], 0, ''),
    ),
    typealong('Save game', '''
        We'll save a player's progress to JSON, load it, and show the level:

        ```
        Level 4
        ```
    ''', ['py.json', 'py.write-file', 'py.read-file', 'py.dict', 'py.fstring', 'py.variable', 'py.print', 'py.string'], [
        fwalk('Import `json`', '', '', 'import json', '', [pattern('import json', r'(?m)^import\s+json\s*$', 'Write `import json`.')]),
        fwalk('Store `{"player": "Nathan", "level": 4}` in `save`', '', '', 'save = {"player": "Nathan", "level": 4}', '',
              [probe('save', 'save', "{'player': 'Nathan', 'level': 4}", 'Store the dictionary in `save`.')]),
        fwalk('Write `save` to `save.json` with `json.dump`', '', '', 'with open("save.json", "w") as f:\n    json.dump(save, f)', '',
              [probe('file saved', 'json.load(open("save.json"))', "{'player': 'Nathan', 'level': 4}", 'Dump `save` into save.json.')]),
        fwalk('Load it back into `loaded` with `json.load`', '', '', 'with open("save.json") as f:\n    loaded = json.load(f)', '',
              [probe('loaded', 'loaded["level"]', '4', 'Load the file into `loaded`.')]),
        fwalk('Show `Level N` from `loaded`', '', 'f-string.', 'print(f"Level {loaded[\'level\']}")', '', [out('Level 4', 'Level 4')]),
    ]),
    assignment('Config file', '''
        Import `json`. Save `{"units": "metric", "laps": 10}` to `config.json` with `json.dump`. Load it back into `cfg` with `json.load` and show `cfg["laps"] * 2`.
    ''', ['Shows `20`', 'config.json holds the settings'],
        'import json\nwith open("config.json", "w") as f:\n    json.dump({"units": "metric", "laps": 10}, f)\nwith open("config.json") as f:\n    cfg = json.load(f)\nprint(cfg["laps"] * 2)',
        ['py.json', 'py.write-file', 'py.read-file', 'py.dict', 'py.variable', 'py.print'],
        [out('Shows `20`', '20'), probe('config.json holds the settings', 'json.load(open("config.json"))', "{'units': 'metric', 'laps': 10}", 'Save the dictionary with `json.dump`.')],
        ['dump with "w", load with the default read mode.']),
], [('dump/load vs dumps/loads?', 'dump/load use files; dumps/loads use strings.')])

# ---------------------------------------------------------------- 7
lesson(7, 'CSV: tables', 15, ['py.csv'], [
    teach('Spreadsheet data', '''
        **CSV** (comma-separated values) stores tables: one row per line, columns separated by commas. Spreadsheets open and save it.

        The `csv` module writes rows from lists:

        ```python
        import csv
        with open("laps.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["driver", "time"])
            w.writerow(["Ava", 58])
        ```

        `newline=""` stops blank lines appearing between rows on Windows.
    '''),
    read('Writing a table', [
        line('import csv', ''),
        line('with open("t.csv", "w", newline="") as f:', ''),
        line('    w = csv.writer(f)', 'A writer for this file.'),
        line('    w.writerow(["driver", "time"])', 'The header row.'),
        line('    w.writerow(["Ava", 58])', 'A data row.'),
        line('print(open("t.csv").read().strip())', '', ('What does this show?', ['`driver,time` then `Ava,58`', "`['driver', 'time']`"], 0, '')),
    ], output='driver,time\nAva,58'),
    teach('Reading rows', '''
        `csv.reader(f)` gives each row as a **list of strings**:

        ```python
        with open("laps.csv", newline="") as f:
            for row in csv.reader(f):
                print(row[0])
        ```

        Everything comes back as text, so convert numbers with `int()`. Use `next(reader)` to skip the header row.
    '''),
    read('Reading and skipping the header', [
        line('import csv', ''),
        line('with open("r.csv", "w", newline="") as f:', ''),
        line('    csv.writer(f).writerows([["driver", "time"], ["Ava", 58], ["Sam", 61]])', '`writerows` writes several rows at once.'),
        line('with open("r.csv", newline="") as f:', ''),
        line('    reader = csv.reader(f)', ''),
        line('    next(reader)', 'Skips the header row.'),
        line('    for row in reader:', ''),
        line('        print(row[0])', '', ('What does the program show?', ['`driver`, `Ava`, `Sam`', '`Ava` then `Sam`'], 1, 'The header was skipped.')),
    ], output='Ava\nSam'),
    quiz(
        ('What does `csv.reader` give for each row?', ['A dictionary', 'A list of strings'], 1, ''),
        ('How do you skip the header row?', ['`next(reader)`', '`reader.skip()`'], 0, ''),
    ),
    typealong('Fastest lap from CSV', '''
        We'll write lap results to CSV, read them back, and find the fastest time:

        ```
        57
        ```
    ''', ['py.csv', 'py.write-file', 'py.read-file', 'py.for-list', 'py.list', 'py.int-convert', 'py.if', 'py.compare', 'py.variable', 'py.print', 'py.string'], [
        fwalk('Import `csv`', '', '', 'import csv', '', [pattern('import csv', r'(?m)^import\s+csv\s*$', 'Write `import csv`.')]),
        fwalk('Write rows `["driver","time"]`, `["Ava",58]`, `["Sam",57]`, `["Lee",61]` to `laps.csv`', '', 'Use `writerows` with a list of rows.',
              'with open("laps.csv", "w", newline="") as f:\n    csv.writer(f).writerows([["driver", "time"], ["Ava", 58], ["Sam", 57], ["Lee", 61]])', '',
              [probe('csv written', 'open("laps.csv").read().split()', "['driver,time', 'Ava,58', 'Sam,57', 'Lee,61']", 'Write the four rows.')]),
        fwalk('Store `999` in `best`', 'Any real time will be lower.', '', 'best = 999', '', [probe('best', 'best', '999', 'Write `best = 999`.')]),
        fwalk('Read `laps.csv`, skip the header, and loop over the rows as `row`', '', '',
              'with open("laps.csv", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n    for row in reader:', '',
              [pattern('reader loop', r'next\(\s*reader\s*\)\s*\n\s+for\s+row\s+in\s+reader\s*:', 'Skip the header with `next(reader)` then `for row in reader:`.')]),
        fwalk('Inside the loop, if the time is lower than `best`, store it in `best`', 'The time is text in `row[1]`.', '8 spaces for the if, 12 for its line.',
              '        if int(row[1]) < best:\n            best = int(row[1])', '', [probe('best is 57', 'best', '57', 'Compare `int(row[1]) < best` and update `best`.')]),
        fwalk('After everything, show `best`', '', 'Left edge.', 'print(best)', '', [out('57', '57')]),
    ]),
    assignment('Total sales', '''
        Import `csv`. Write rows `["item","qty"]`, `["oil",3]`, `["filter",2]` to `sales.csv`. Read it back, skip the header, and show the total quantity.
    ''', ['Shows `5`', 'Uses the csv module to read'],
        'import csv\nwith open("sales.csv", "w", newline="") as f:\n    csv.writer(f).writerows([["item", "qty"], ["oil", 3], ["filter", 2]])\ntotal = 0\nwith open("sales.csv", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n    for row in reader:\n        total = total + int(row[1])\nprint(total)',
        ['py.csv', 'py.write-file', 'py.read-file', 'py.for-list', 'py.list', 'py.int-convert', 'py.variable', 'py.print'],
        [out('Shows `5`', '5'), pattern('Uses the csv module to read', r'csv\.reader\(', 'Read with `csv.reader`.')],
        ['Convert `row[1]` with `int()` before adding.']),
], [('What does csv.writer.writerow take?', 'A list: one item per column.')])

# ---------------------------------------------------------------- 8
lesson(8, 'pathlib: working with paths', 12, ['py.pathlib'], [
    teach('Paths as objects', '''
        `pathlib.Path` represents a file or folder location and has handy methods:

        ```python
        from pathlib import Path
        p = Path("notes.txt")
        p.write_text("hello")
        print(p.read_text())
        print(p.exists())
        ```

        `write_text`/`read_text` are one-line shortcuts for the `with open(...)` pattern.
    '''),
    read('Quick read and write', [
        line('from pathlib import Path', ''),
        line('p = Path("hi.txt")', 'A path object. Nothing on disk yet.'),
        line('print(p.exists())', '', ('What does this show?', ['`True`', '`False`'], 1, 'Not created yet.')),
        line('p.write_text("RX-7")', 'Creates the file and writes in one step.'),
        line('print(p.read_text())', '', ('What does this show?', ['`RX-7`', '`hi.txt`'], 0, '')),
    ], output='False\nRX-7'),
    teach('Folders and joining paths', '''
        The `/` operator joins path parts, using the right separator for Windows or Linux automatically:

        ```python
        folder = Path("saves")
        folder.mkdir(exist_ok=True)
        f = folder / "slot1.json"
        ```

        `mkdir` makes the folder; `exist_ok=True` means "fine if it's already there". `.name` gives just the file name.
    '''),
    read('A file in a folder', [
        line('from pathlib import Path', ''),
        line('d = Path("data")', ''),
        line('d.mkdir(exist_ok=True)', 'Makes the folder.'),
        line('f = d / "a.txt"', 'data/a.txt (or data\\a.txt on Windows).'),
        line('f.write_text("x")', ''),
        line('print(f.name)', '', ('What does this show?', ['`a.txt`', '`data`'], 0, '')),
    ], output='a.txt'),
    quiz(
        ('What does `Path("x") / "y.txt"` make?', ['An error', 'The path x/y.txt'], 1, ''),
        ('What does `exist_ok=True` do in `mkdir`?', ['Deletes the folder', 'Avoids an error if it already exists'], 1, ''),
    ),
    typealong('Save slot', '''
        We'll create a `saves` folder, write a slot file in it, and confirm:

        ```
        slot1.txt True
        ```
    ''', ['py.pathlib', 'py.fstring', 'py.variable', 'py.print', 'py.string'], [
        fwalk('Import `Path` from `pathlib`', '', '', 'from pathlib import Path', '', [pattern('import', r'(?m)^from\s+pathlib\s+import\s+Path\s*$', 'Write `from pathlib import Path`.')]),
        fwalk('Make a `saves` folder (fine if it exists), stored in `folder`', '', '', 'folder = Path("saves")\nfolder.mkdir(exist_ok=True)', '',
              [probe('folder exists', 'folder.is_dir()', 'True', 'Create it with `folder.mkdir(exist_ok=True)`.')]),
        fwalk('Store `folder / "slot1.txt"` in `slot` and write `"level 4"` to it', '', '', 'slot = folder / "slot1.txt"\nslot.write_text("level 4")', '',
              [probe('slot written', 'slot.read_text()', "'level 4'", 'Write the text with `slot.write_text(...)`.')]),
        fwalk('Show the slot\'s name and whether it exists, with an f-string', '', '`.name` and `.exists()`.', 'print(f"{slot.name} {slot.exists()}")', '',
              [out('slot1.txt True', 'slot1.txt True')]),
    ]),
    assignment('Notes folder', '''
        Import `Path`. Make a folder `notes` (with `exist_ok=True`). Write `"buy oil"` to `notes/todo.txt` using `/` and `write_text`. Show the file's text with `read_text`.
    ''', ['Shows `buy oil`', 'notes/todo.txt exists'],
        'from pathlib import Path\nfolder = Path("notes")\nfolder.mkdir(exist_ok=True)\nf = folder / "todo.txt"\nf.write_text("buy oil")\nprint(f.read_text())',
        ['py.pathlib', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `buy oil`', 'buy oil'), probe('notes/todo.txt exists', '(Path("notes") / "todo.txt").exists()', 'True', 'Write the file inside the notes folder.')],
        ['Join with `/`: `Path("notes") / "todo.txt"`.']),
], [('How do you join paths with pathlib?', 'With `/`: `Path("a") / "b.txt"`.')])
