# Bash Module 5: text processing.
MOD[0] = 'sh-m05'

CONCEPTS.update({
    'sh.grep': 'grep and regular expressions',
    'sh.columns': 'cut, sort, uniq and tr',
    'sh.awk': 'sed and awk',
})

lesson(1, 'grep', 12, ['sh.grep'], [
    teach('Finding lines', '''
        `grep pattern file` prints matching lines.

        | flag | meaning |
        |---|---|
        | `-i` | ignore case |
        | `-v` | lines that do NOT match |
        | `-c` | count matches |
        | `-n` | show line numbers |
        | `-E` | extended regex (`+`, `|`, `()`) |
        | `-o` | print only the matched part |
    '''),
    sread('Searching a log', [
        line("cat > app.log <<'EOF'\nINFO start\nERROR disk full\nINFO retry\nerror timeout\nEOF", ''),
        line('grep -ic error app.log', '', ('What prints?', ['`2`', '`1`'], 0, '`-i` ignores case, `-c` counts.')),
        line('grep -n INFO app.log', ''),
    ], output='2\n1:INFO start\n3:INFO retry'),
    teach('Regex basics', '''
        `^` start of line, `$` end, `.` any char, `[0-9]` a digit, `+` one or more (with `-E`). `grep -Eo '[0-9]+'` pulls numbers out of text.
    '''),
    sread('Extracting numbers', [
        line('echo "lap 3 took 61 seconds" | grep -Eo "[0-9]+"', '', ('What prints?', ['`3` and `61` on separate lines', '`361`'], 0, '')),
    ], output='3\n61'),
    quiz(
        ('Which flag inverts a match?', ['`-v`', '`-i`'], 0, ''),
        ('What does `^ERROR` match?', ['Lines starting with ERROR', 'Lines ending with ERROR'], 0, ''),
    ),
    typealong('Error report', '''
        ```
        errors: 2
        ERROR disk full
        ERROR fan stopped
        ```
    ''', ['sh.grep', 'sh.heredoc'], [
        walk('Create a log with a here-doc', '', '', "cat > sys.log <<'EOF'\nINFO boot\nERROR disk full\nWARN hot\nERROR fan stopped\nEOF", '', [pattern('log', r'sys\.log', 'Create sys.log.')]),
        walk('Print the count of lines starting with ERROR', '', '', 'echo "errors: $(grep -c "^ERROR" sys.log)"', '', [out('count', 'errors: 2')]),
        walk('Print those lines', '', '', 'grep "^ERROR" sys.log', '', [out('lines', 'errors: 2\nERROR disk full\nERROR fan stopped')]),
    ]),
    assignment('Find the VIN digits', '''
        From `echo "VIN JM1FC3312K0712345"`, print only the run of 6 or more digits at the end using `grep -Eo "[0-9]{6,}"`.
    ''', ['Prints `0712345`'],
        'echo "VIN JM1FC3312K0712345" | grep -Eo "[0-9]{6,}"', ['sh.grep'],
        [out('Prints `0712345`', '0712345')], ['{6,} means six or more.']),
], [('grep -o does what?', 'Prints only the matching part of each line.')])

lesson(2, 'Columns: cut, sort, uniq, tr', 15, ['sh.columns'], [
    teach('Tabular text', '''
        - `cut -d, -f2` takes field 2 of comma-separated lines.
        - `sort` sorts (`-n` numeric, `-r` reverse, `-t, -k2` by field 2).
        - `uniq -c` counts **adjacent** duplicates, so sort first.
        - `tr a-z A-Z` translates characters; `tr -d ' '` deletes them.
    '''),
    sread('CSV fields', [
        line("cat > laps.csv <<'EOF'\nAva,61\nSam,59\nAva,60\nEOF", ''),
        line('cut -d, -f1 laps.csv | sort | uniq -c', 'Counts laps per driver.', ('What prints for Ava?', ['`2 Ava`', '`1 Ava`'], 0, '')),
    ], output='      2 Ava\n      1 Sam'),
    teach('Sorting by a field', '''
        `sort -t, -k2 -n` sorts comma-separated lines by the second field, numerically.
    '''),
    sread('Fastest first', [
        line("printf 'Ava,61\\nSam,59\\nLeo,60\\n' | sort -t, -k2 -n | head -n 1", '', ('What prints?', ['`Sam,59`', '`Ava,61`'], 0, '')),
    ], output='Sam,59'),
    quiz(
        ('Why sort before `uniq -c`?', ['uniq only merges adjacent lines', 'For speed'], 0, ''),
        ('What does `cut -d: -f1` do?', ['Takes the first colon-separated field', 'Deletes colons'], 0, ''),
    ),
    typealong('Parts by brand', '''
        ```
        2 MAZDA
        1 NISSAN
        ```
    ''', ['sh.columns', 'sh.pipes'], [
        walk('Write a CSV of parts', '', '', "printf 'mazda,rotor\\nnissan,turbo\\nmazda,seal\\n' > parts.csv", '', [pattern('csv', r'parts\.csv', 'Write parts.csv.')]),
        walk('Count brands, uppercase, and trim the padding', '`awk` (next lesson) could do this too; here `tr -s` squeezes spaces.', '', "cut -d, -f1 parts.csv | sort | uniq -c | tr a-z A-Z | sed 's/^ *//'", '', [out('brands', '2 MAZDA\n1 NISSAN')]),
    ]),
    assignment('Unique drivers', '''
        From `printf 'Ava\\nSam\\nAva\\nLeo\\n'`, print the sorted unique names with `sort -u`.
    ''', ['Prints `Ava`, `Leo`, `Sam`'],
        "printf 'Ava\\nSam\\nAva\\nLeo\\n' | sort -u", ['sh.columns'],
        [out('Prints `Ava`, `Leo`, `Sam`', 'Ava\nLeo\nSam')], ['sort -u = sort | uniq.']),
], [('How do you count occurrences of each value?', 'sort | uniq -c')])

lesson(3, 'sed and awk', 15, ['sh.awk'], [
    teach('Stream editing', '''
        `sed 's/old/new/g'` replaces text on every line (`g` = every match on the line). `sed -n '2p'` prints line 2. `sed -i` edits a file in place.

        `awk` splits each line into fields `$1, $2, …` and runs a small program:

        ```bash
        awk -F, '{ sum += $2 } END { print sum }' laps.csv
        ```
    '''),
    sread('sed replace', [
        line('echo "port=8080 host=old" | sed "s/old/prod/"', '', ('What prints?', ['`port=8080 host=prod`', '`port=8080 host=old`'], 0, '')),
        line("printf 'a\\nb\\nc\\n' | sed -n '2p'", ''),
    ], output='port=8080 host=prod\nb'),
    teach('awk programs', '''
        `awk '$2 > 60 { print $1 }'` prints field 1 where field 2 is over 60. `NR` is the line number, `NF` the number of fields, `END { }` runs after the last line.
    '''),
    sread('Averages with awk', [
        line("printf 'Ava 61\\nSam 59\\nLeo 63\\n' > t.txt", ''),
        line("awk '{ s += $2 } END { print \"avg\", s / NR }' t.txt", '', ('What prints?', ['`avg 61`', '`avg 183`'], 0, '')),
        line("awk '$2 > 60 { print $1 }' t.txt", ''),
    ], output='avg 61\nAva\nLeo'),
    quiz(
        ('What does the `g` in `s/a/b/g` mean?', ['Replace every match on the line', 'Global file'], 0, ''),
        ('In awk, what is `$1`?', ['The first field', 'The first argument to the script'], 0, ''),
    ),
    typealong('Dyno sheet', '''
        ```
        runs: 3
        peak: 312 hp
        ```
    ''', ['sh.awk', 'sh.heredoc'], [
        walk('Write the dyno results', '', '', "cat > dyno.txt <<'EOF'\nrun1 298\nrun2 312\nrun3 305\nEOF", '', [pattern('dyno', r'dyno\.txt', 'Write dyno.txt.')]),
        walk('Count runs and find the peak in one awk program', '', '', 'awk \'$2 > max { max = $2 } END { print "runs: " NR; print "peak: " max " hp" }\' dyno.txt', '', [out('peak', 'runs: 3\npeak: 312 hp')]),
    ]),
    assignment('Rename in config', '''
        Write `name=draft` into `site.conf`, change `draft` to `live` with `sed -i`, and print the file.
    ''', ['Prints `name=live`'],
        'echo "name=draft" > site.conf\nsed -i "s/draft/live/" site.conf\ncat site.conf', ['sh.awk'],
        [out('Prints `name=live`', 'name=live')], ['sed -i edits in place.']),
], [('What is awk good at?', 'Processing text in columns: sums, filters, reports.')])
