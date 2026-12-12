# SQL Module 2: query fundamentals.
MOD[0] = 'sql-m02'

CONCEPTS.update({
    'sql.where': 'filtering with WHERE, AND, OR, IN, BETWEEN, LIKE',
    'sql.order': 'ORDER BY and LIMIT',
    'sql.functions': 'scalar functions: text, numbers, dates, CASE',
})

SETUP = line(CARS.strip(), 'The sample `cars` table used in this module.')

lesson(1, 'WHERE', 15, ['sql.where'], [
    teach('Choosing rows', '''
        `WHERE` keeps only rows that match a condition:

        ```sql
        SELECT name FROM cars WHERE hp > 200;
        SELECT name FROM cars WHERE make = 'Mazda' AND year < 1992;
        SELECT name FROM cars WHERE make IN ('Toyota', 'Nissan');
        SELECT name FROM cars WHERE price BETWEEN 10000 AND 30000;
        SELECT name FROM cars WHERE name LIKE 'RX%';   -- % = any text
        ```
    '''),
    sread('Filtering', [
        SETUP,
        line('SELECT name, hp FROM cars WHERE hp > 200;', '', ('How many cars?', ['3', '4'], 0, '')),
        line("SELECT name FROM cars WHERE name LIKE 'RX%';", ''),
    ], output='name | hp\nRX-7 FD | 255\nS13 | 205\nSupra | 320\n\nname\nRX-7 FC\nRX-7 FD'),
    teach('AND before OR', '''
        `AND` binds tighter than `OR`. Use parentheses whenever you mix them: `WHERE (make = 'Mazda' OR make = 'Toyota') AND hp > 150`.
    '''),
    sread('Parentheses matter', [
        SETUP,
        line("SELECT name FROM cars WHERE (make = 'Mazda' OR make = 'Toyota') AND hp > 150;", '', ('Which cars?', ['RX-7 FC, RX-7 FD, Supra', 'All Mazdas'], 0, '')),
    ], output='name\nRX-7 FC\nRX-7 FD\nSupra'),
    quiz(
        ('Wildcard for "any text" in LIKE?', ['`%`', '`*`'], 0, ''),
        ('Which binds tighter?', ['AND', 'OR'], 0, ''),
    ),
    typealong('Budget shortlist', '''
        ```
        name | price
        RX-7 FC | 18000
        S13 | 15000
        ```
    ''', ['sql.where'], [
        walk('Cars between $10k and $20k', '', '', 'SELECT name, price FROM cars\nWHERE price BETWEEN 10000 AND 20000;', '', [out('shortlist', 'name | price\nRX-7 FC | 18000\nS13 | 15000')]),
    ], start=sql_start(CARS)),
    assignment('Nineties Toyotas', '''
        Select the `name` of Toyotas built in 1990 or later.
    ''', ['Shows `Supra`'],
        CARS + "SELECT name FROM cars WHERE make = 'Toyota' AND year >= 1990;", ['sql.where'],
        [out('Shows `Supra`', 'name\nSupra')], ['Two conditions with AND.'], start=sql_start(CARS)),
], [('What does LIKE \'RX%\' match?', 'Text starting with RX.')])

lesson(2, 'Sorting and limiting', 12, ['sql.order'], [
    teach('ORDER BY and LIMIT', '''
        Without `ORDER BY`, row order is not guaranteed. Sort with `ORDER BY col` (`ASC` default, `DESC` for descending); sort by several columns with commas. `LIMIT n` keeps the first n rows; `OFFSET k` skips k (pagination).
    '''),
    sread('Top three by power', [
        SETUP,
        line('SELECT name, hp FROM cars ORDER BY hp DESC LIMIT 3;', '', ('Most powerful?', ['Supra', 'RX-7 FD'], 0, '')),
    ], output='name | hp\nSupra | 320\nRX-7 FD | 255\nS13 | 205'),
    teach('Tie-breakers', '''
        `ORDER BY make, price DESC` sorts by make, then by price within each make.
    '''),
    sread('Two sort keys', [
        SETUP,
        line("SELECT make, name FROM cars WHERE make != 'Nissan' ORDER BY make, price DESC;", '', ('First Mazda listed?', ['RX-7 FD', 'Miata'], 0, 'Most expensive first.')),
    ], output='make | name\nMazda | RX-7 FD\nMazda | RX-7 FC\nMazda | Miata\nToyota | Supra\nToyota | AE86'),
    quiz(
        ('Is row order guaranteed without ORDER BY?', ['No', 'Yes'], 0, ''),
        ('Page 2 with 10 per page?', ['`LIMIT 10 OFFSET 10`', '`LIMIT 20`'], 0, ''),
    ),
    typealong('Cheapest two', '''
        ```
        name | price
        Miata | 9000
        S13 | 15000
        ```
    ''', ['sql.order'], [
        walk('Sort by price ascending and keep two', '', '', 'SELECT name, price FROM cars\nORDER BY price\nLIMIT 2;', '', [out('cheap', 'name | price\nMiata | 9000\nS13 | 15000')]),
    ], start=sql_start(CARS)),
    assignment('Oldest car', '''
        Select the `name` and `year` of the oldest car.
    ''', ['Shows `AE86 | 1985`'],
        CARS + 'SELECT name, year FROM cars ORDER BY year LIMIT 1;', ['sql.order'],
        [out('Shows `AE86 | 1985`', 'name | year\nAE86 | 1985')], ['ORDER BY year, LIMIT 1.'], start=sql_start(CARS)),
], [('How do you get the top N rows?', 'ORDER BY ... DESC LIMIT N.')])

lesson(3, 'Functions and CASE', 15, ['sql.functions'], [
    teach('Transforming values', '''
        | function | example |
        |---|---|
        | `upper`, `lower`, `length` | `upper(name)` |
        | `substr(s, start, len)` | `substr(name, 1, 4)` |
        | `||` | joins text: `make || ' ' || name` |
        | `round(x, n)`, `abs` | `round(hp * 0.746, 1)` |
        | `date('now')`, `strftime` | dates |

        `CASE WHEN … THEN … ELSE … END` is SQL's if/else.
    '''),
    sread('Text and numbers', [
        SETUP,
        line("SELECT make || ' ' || name AS car, round(hp * 0.746, 1) AS kw FROM cars WHERE year < 1990;", '', ('kW of the AE86?', ['95.5', '128'], 0, '')),
    ], output='car | kw\nMazda RX-7 FC | 149.2\nToyota AE86 | 95.5'),
    teach('CASE', '''
        Label rows by rules: power classes, price bands, status text.
    '''),
    sread('Power classes', [
        SETUP,
        line("SELECT name, CASE WHEN hp >= 250 THEN 'fast' WHEN hp >= 150 THEN 'sporty' ELSE 'momentum' END AS class FROM cars ORDER BY hp DESC;", '', ('Class of the Miata?', ['momentum', 'sporty'], 0, '')),
    ], output='name | class\nSupra | fast\nRX-7 FD | fast\nS13 | sporty\nRX-7 FC | sporty\nAE86 | momentum\nMiata | momentum'),
    quiz(
        ('How do you join text in SQLite?', ['`||`', '`+`'], 0, ''),
        ('What ends a CASE expression?', ['`END`', '`ESAC`'], 0, ''),
    ),
    typealong('Price labels', '''
        ```
        name | label
        Supra | $70k
        RX-7 FD | $45k
        ```
    ''', ['sql.functions', 'sql.order', 'sql.where'], [
        walk('Format price in thousands for cars over $40k, most expensive first', '`/ 1000` on integers drops the fraction.', '', "SELECT name, '$' || (price / 1000) || 'k' AS label\nFROM cars\nWHERE price > 40000\nORDER BY price DESC;", '', [out('labels', 'name | label\nSupra | $70k\nRX-7 FD | $45k')]),
    ], start=sql_start(CARS)),
    assignment('Era', '''
        Select `name` and an `era` column: `'80s'` for years before 1990, else `'90s'`, only for Mazdas, ordered by year.
    ''', ['Shows three Mazdas with their era'],
        CARS + "SELECT name, CASE WHEN year < 1990 THEN '80s' ELSE '90s' END AS era FROM cars WHERE make = 'Mazda' ORDER BY year;", ['sql.functions'],
        [out('Shows three Mazdas with their era', "name | era\nRX-7 FC | 80s\nMiata | 90s\nRX-7 FD | 90s")], ['CASE WHEN ... END.'], start=sql_start(CARS)),
], [('What is CASE for?', 'If/else logic inside a query.')])
