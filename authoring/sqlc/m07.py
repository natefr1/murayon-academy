# SQL Module 7: analytical SQL.
MOD[0] = 'sql-m07'

CONCEPTS.update({
    'sql.windows': 'window functions with OVER',
    'sql.ranking': 'ROW_NUMBER, RANK and top-N per group',
    'sql.lag': 'LAG/LEAD and running totals',
})

LAPS = """CREATE TABLE laps (driver TEXT, lap INTEGER, secs REAL);
INSERT INTO laps VALUES
  ('Ava', 1, 61.8), ('Ava', 2, 60.9), ('Ava', 3, 61.4),
  ('Sam', 1, 62.5), ('Sam', 2, 61.1), ('Sam', 3, 60.7);
"""

lesson(1, 'Window functions', 15, ['sql.windows'], [
    teach('Aggregates without collapsing', '''
        A **window function** computes over a set of rows but keeps every row:

        ```sql
        SELECT driver, lap, secs,
               AVG(secs) OVER (PARTITION BY driver) AS driver_avg
        FROM laps;
        ```

        `PARTITION BY` is like GROUP BY for the window; `ORDER BY` inside OVER gives running calculations.
    '''),
    sread('Each lap vs the driver average', [
        line(LAPS.strip(), 'Lap times for two drivers.'),
        line("SELECT driver, lap, secs, round(AVG(secs) OVER (PARTITION BY driver), 2) AS avg FROM laps WHERE driver = 'Ava';", '', ('Rows returned?', ['3', '1'], 0, 'Windows keep every row.')),
    ], output='driver | lap | secs | avg\nAva | 1 | 61.8 | 61.37\nAva | 2 | 60.9 | 61.37\nAva | 3 | 61.4 | 61.37'),
    teach('Difference from the best', '''
        Compare each row to its group: `secs - MIN(secs) OVER (PARTITION BY driver)`.
    '''),
    sread('Gap to personal best', [
        line(LAPS.strip(), ''),
        line("SELECT lap, round(secs - MIN(secs) OVER (PARTITION BY driver), 1) AS gap FROM laps WHERE driver = 'Sam';", '', ("Sam's gap on lap 3?", ['0', '1.8'], 0, 'Lap 3 is his best.')),
    ], output='lap | gap\n1 | 1.8\n2 | 0.4\n3 | 0'),
    quiz(
        ('GROUP BY vs window function?', ['Windows keep every row', 'They are identical'], 0, ''),
        ('What does PARTITION BY do?', ['Splits rows into groups for the window', 'Sorts the output'], 0, ''),
    ),
    typealong('Lap vs field', '''
        ```
        driver | lap | secs | field_best
        Ava | 2 | 60.9 | 60.7
        Sam | 3 | 60.7 | 60.7
        ```
    ''', ['sql.windows'], [
        walk('Show each lap with the overall best (an empty OVER covers all rows), keeping laps under 61', '', '', 'SELECT * FROM (\n  SELECT driver, lap, secs, MIN(secs) OVER () AS field_best FROM laps\n)\nWHERE secs < 61\nORDER BY driver;', 'Filter in an outer query so the window sees every lap.', [out('field', 'driver | lap | secs | field_best\nAva | 2 | 60.9 | 60.7\nSam | 3 | 60.7 | 60.7')]),
    ], start=sql_start(LAPS)),
    assignment('Count per driver', '''
        Select `driver`, `lap` and `COUNT(*) OVER (PARTITION BY driver) AS laps_done` for lap 1 rows, ordered by driver (filter in an outer query).
    ''', ['Shows Ava and Sam with 3'],
        LAPS + 'SELECT * FROM (SELECT driver, lap, COUNT(*) OVER (PARTITION BY driver) AS laps_done FROM laps) WHERE lap = 1 ORDER BY driver;', ['sql.windows'],
        [out('Shows Ava and Sam with 3', 'driver | lap | laps_done\nAva | 1 | 3\nSam | 1 | 3')], ['Window in a subquery.'], start=sql_start(LAPS)),
], [('What does OVER () mean?', 'The window is all rows of the result.')])

lesson(2, 'Ranking', 15, ['sql.ranking'], [
    teach('ROW_NUMBER and RANK', '''
        ```sql
        ROW_NUMBER() OVER (ORDER BY secs)          -- 1, 2, 3 …
        RANK()       OVER (ORDER BY secs)          -- ties share, then skip
        DENSE_RANK() OVER (ORDER BY secs)          -- ties share, no gaps
        ```

        **Top-N per group**: number rows within each partition, then keep `rn <= N`.
    '''),
    sread('Fastest lap per driver', [
        line(LAPS.strip(), ''),
        line('SELECT driver, lap, secs FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY driver ORDER BY secs) AS rn FROM laps) WHERE rn = 1 ORDER BY secs;', '', ('Overall fastest?', ['Sam', 'Ava'], 0, '')),
    ], output='driver | lap | secs\nSam | 3 | 60.7\nAva | 2 | 60.9'),
    teach('Ties', '''
        With two equal values, RANK gives 1, 1, 3; DENSE_RANK gives 1, 1, 2; ROW_NUMBER gives 1, 2, 3 (arbitrary order).
    '''),
    sread('Rank vs dense rank', [
        line("CREATE TABLE s (name TEXT, pts INT); INSERT INTO s VALUES ('A', 10), ('B', 10), ('C', 8);", ''),
        line('SELECT name, RANK() OVER (ORDER BY pts DESC) AS r, DENSE_RANK() OVER (ORDER BY pts DESC) AS d FROM s ORDER BY name;', '', ("C's RANK?", ['3', '2'], 0, '')),
    ], output='name | r | d\nA | 1 | 1\nB | 1 | 1\nC | 3 | 2'),
    quiz(
        ('How do you get the top 2 per group?', ['ROW_NUMBER over a partition, keep rn <= 2', 'LIMIT 2'], 0, ''),
        ('Which ranking has no gaps after ties?', ['DENSE_RANK', 'RANK'], 0, ''),
    ),
    typealong('Leaderboard', '''
        ```
        pos | driver | best
        1 | Sam | 60.7
        2 | Ava | 60.9
        ```
    ''', ['sql.ranking', 'sql.groupby'], [
        walk('Best lap per driver, ranked', '', '', 'SELECT RANK() OVER (ORDER BY best) AS pos, driver, best\nFROM (SELECT driver, MIN(secs) AS best FROM laps GROUP BY driver)\nORDER BY pos;', '', [out('board', 'pos | driver | best\n1 | Sam | 60.7\n2 | Ava | 60.9')]),
    ], start=sql_start(LAPS)),
    assignment('Second-fastest lap', '''
        Show each driver's **second-fastest** lap (`driver`, `secs`), ordered by driver.
    ''', ['Shows Ava 61.4 and Sam 61.1'],
        LAPS + 'SELECT driver, secs FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY driver ORDER BY secs) AS rn FROM laps) WHERE rn = 2 ORDER BY driver;', ['sql.ranking'],
        [out('Shows Ava 61.4 and Sam 61.1', 'driver | secs\nAva | 61.4\nSam | 61.1')], ['rn = 2.'], start=sql_start(LAPS)),
], [('RANK vs ROW_NUMBER?', 'RANK gives ties the same position; ROW_NUMBER is always unique.')])

lesson(3, 'LAG, LEAD and running totals', 15, ['sql.lag'], [
    teach('Looking at neighbours', '''
        `LAG(x) OVER (ORDER BY …)` reads the previous row's value; `LEAD` the next. Great for change since last lap, day-over-day sales.

        A running total: `SUM(x) OVER (ORDER BY date)`.
    '''),
    sread('Improvement per lap', [
        line(LAPS.strip(), ''),
        line("SELECT lap, secs, round(secs - LAG(secs) OVER (ORDER BY lap), 1) AS change FROM laps WHERE driver = 'Sam';", '', ('Change on lap 1?', ['NULL', '0'], 0, 'No previous lap.')),
    ], output='lap | secs | change\n1 | 62.5 | NULL\n2 | 61.1 | -1.4\n3 | 60.7 | -0.4'),
    teach('Cumulative sums', '''
        Running totals turn daily numbers into progress toward a goal.
    '''),
    sread('Running revenue', [
        line(SHOP.strip(), 'Sample shop data.'),
        line('SELECT ordered_on, amount, SUM(amount) OVER (ORDER BY ordered_on) AS running FROM orders ORDER BY ordered_on;', '', ('Final running total?', ['4640', '600'], 0, '')),
    ], output='ordered_on | amount | running\n2026-11-02 | 250 | 250\n2026-11-05 | 2500 | 2750\n2026-11-20 | 1200 | 3950\n2026-12-01 | 90 | 4040\n2026-12-03 | 600 | 4640'),
    quiz(
        ('What does LAG return on the first row?', ['NULL', '0'], 0, ''),
        ('How do you make a running total?', ['SUM(x) OVER (ORDER BY …)', 'GROUP BY'], 0, ''),
    ),
    typealong('Cumulative race time', '''
        ```
        lap | secs | total
        1 | 61.8 | 61.8
        2 | 60.9 | 122.7
        3 | 61.4 | 184.1
        ```
    ''', ['sql.lag', 'sql.windows'], [
        walk('Running total of Ava\'s lap times', '', '', "SELECT lap, secs, round(SUM(secs) OVER (ORDER BY lap), 1) AS total\nFROM laps\nWHERE driver = 'Ava';", '', [out('total', 'lap | secs | total\n1 | 61.8 | 61.8\n2 | 60.9 | 122.7\n3 | 61.4 | 184.1')]),
    ], start=sql_start(LAPS)),
    assignment('Next lap', '''
        For Ava, select `lap` and the next lap's time `LEAD(secs) OVER (ORDER BY lap) AS next_secs`.
    ''', ['Shows 60.9, 61.4, NULL'],
        LAPS + "SELECT lap, LEAD(secs) OVER (ORDER BY lap) AS next_secs FROM laps WHERE driver = 'Ava';", ['sql.lag'],
        [out('Shows 60.9, 61.4, NULL', 'lap | next_secs\n1 | 60.9\n2 | 61.4\n3 | NULL')], ['LEAD looks ahead.'], start=sql_start(LAPS)),
], [('What do LAG and LEAD do?', 'Read the previous or next row\'s value in a window.')])
