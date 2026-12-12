# SQL Module 1: databases.
MOD[0] = 'sql-m01'

CONCEPTS.update({
    'sql.tables': 'tables, rows, columns and CREATE TABLE',
    'sql.insert-basic': 'INSERT and SELECT *',
    'sql.types': 'column types and NULL',
})

lesson(1, 'Tables', 12, ['sql.tables'], [
    teach('Data in tables', '''
        A **relational database** stores data in **tables**: each **row** is one thing (a car), each **column** one fact about it (name, hp). The **schema** defines the columns and their types.

        ```sql
        CREATE TABLE cars (
          id INTEGER PRIMARY KEY,
          name TEXT NOT NULL,
          hp INTEGER
        );
        ```

        Statements end with `;`. SQL keywords aren't case-sensitive; writing them in capitals is a convention. Lessons run on **SQLite** (a full database in one file).
    '''),
    sread('Create and look', [
        line('CREATE TABLE cars (id INTEGER PRIMARY KEY, name TEXT NOT NULL, hp INTEGER);', 'The schema.'),
        line("INSERT INTO cars (name, hp) VALUES ('RX-7', 255);", 'Add one row. Text uses single quotes.'),
        line('SELECT * FROM cars;', '`*` means every column.', ('What is the id?', ['1', '0'], 0, 'INTEGER PRIMARY KEY numbers rows automatically from 1.')),
    ], output='id | name | hp\n1 | RX-7 | 255'),
    teach('Primary keys', '''
        Every table should have a **primary key**: a column that uniquely identifies each row. `INTEGER PRIMARY KEY` in SQLite fills itself in.
    '''),
    sread('Automatic ids', [
        line('CREATE TABLE drivers (id INTEGER PRIMARY KEY, name TEXT);', ''),
        line("INSERT INTO drivers (name) VALUES ('Ava'), ('Sam');", 'Several rows at once.'),
        line('SELECT id, name FROM drivers;', '', ("Sam's id?", ['2', '1'], 0, '')),
    ], output='id | name\n1 | Ava\n2 | Sam'),
    quiz(
        ('What is a row?', ['One record, e.g. one car', 'One fact about every car'], 0, ''),
        ('What does a primary key do?', ['Uniquely identifies each row', 'Sorts the table'], 0, ''),
    ),
    typealong('Your first table', '''
        ```
        id | name | city
        1 | Trinity Motorsport | Houston
        ```
    ''', ['sql.tables'], [
        walk('Create a `shops` table with id, name and city', '', '', 'CREATE TABLE shops (\n  id INTEGER PRIMARY KEY,\n  name TEXT NOT NULL,\n  city TEXT\n);', '', [pattern('create', r'CREATE\s+TABLE\s+shops', 'Use CREATE TABLE shops.')]),
        walk('Insert one shop', '', '', "INSERT INTO shops (name, city) VALUES ('Trinity Motorsport', 'Houston');", '', [pattern('insert', r'INSERT\s+INTO\s+shops', 'Insert a row.')]),
        walk('Select everything', '', '', 'SELECT * FROM shops;', '', [out('select', 'id | name | city\n1 | Trinity Motorsport | Houston')]),
    ]),
    assignment('Parts table', '''
        Create `parts (id INTEGER PRIMARY KEY, name TEXT, price INTEGER)`, insert `turbo` at 2500, and `SELECT * FROM parts;`.
    ''', ['Shows the turbo row'],
        "CREATE TABLE parts (id INTEGER PRIMARY KEY, name TEXT, price INTEGER);\nINSERT INTO parts (name, price) VALUES ('turbo', 2500);\nSELECT * FROM parts;", ['sql.tables'],
        [out('Shows the turbo row', 'id | name | price\n1 | turbo | 2500')], ['CREATE, INSERT, SELECT.']),
], [('Table, row, column?', 'A table holds rows (records); columns are the facts each row has.')])

lesson(2, 'Inserting and reading', 12, ['sql.insert-basic'], [
    teach('INSERT and SELECT', '''
        ```sql
        INSERT INTO cars (name, hp) VALUES ('S13', 205), ('AE86', 128);
        SELECT name, hp FROM cars;
        ```

        List the columns you're filling; columns you leave out get their default (often NULL). SELECT lists the columns you want back, in the order you want.
    '''),
    sread('Choosing columns', [
        line('CREATE TABLE cars (id INTEGER PRIMARY KEY, name TEXT, make TEXT, hp INTEGER);', ''),
        line("INSERT INTO cars (name, make, hp) VALUES ('S13', 'Nissan', 205), ('AE86', 'Toyota', 128);", ''),
        line('SELECT make, name FROM cars;', 'Columns come back in the order you list them.', ('First column shown?', ['make', 'id'], 0, '')),
    ], output='make | name\nNissan | S13\nToyota | AE86'),
    teach('Expressions and aliases', '''
        SELECT can compute: `SELECT name, hp * 0.746 AS kw FROM cars;` `AS` names the result column.
    '''),
    sread('Computed columns', [
        line('CREATE TABLE cars (name TEXT, hp INTEGER);', ''),
        line("INSERT INTO cars VALUES ('S13', 205);", 'Without a column list, values go in table order.'),
        line('SELECT name, hp * 2 AS doubled FROM cars;', '', ('Column name of the second value?', ['doubled', 'hp'], 0, '')),
    ], output='name | doubled\nS13 | 410'),
    quiz(
        ('What does `SELECT *` return?', ['Every column', 'Every table'], 0, ''),
        ('What does AS do in a SELECT?', ['Names a result column', 'Creates a table'], 0, ''),
    ),
    typealong('Driver roster', '''
        ```
        name | laps
        Ava | 12
        Sam | 9
        ```
    ''', ['sql.insert-basic', 'sql.tables'], [
        walk('Create `drivers (name TEXT, laps INTEGER)`', '', '', 'CREATE TABLE drivers (name TEXT, laps INTEGER);', '', [pattern('create', r'CREATE\s+TABLE\s+drivers', 'Create drivers.')]),
        walk('Insert two drivers in one statement', '', '', "INSERT INTO drivers (name, laps) VALUES ('Ava', 12), ('Sam', 9);", '', [pattern('insert', r"VALUES\s*\('Ava',\s*12\),\s*\('Sam',\s*9\)", 'Insert both rows.')]),
        walk('Select name and laps', '', '', 'SELECT name, laps FROM drivers;', '', [out('roster', 'name | laps\nAva | 12\nSam | 9')]),
    ]),
    assignment('Kilowatts', '''
        Create `cars (name TEXT, hp INTEGER)`, insert `('Supra', 320)`, and select `name` and `hp * 0.746 AS kw`.
    ''', ['Shows `Supra | 238.72`'],
        "CREATE TABLE cars (name TEXT, hp INTEGER);\nINSERT INTO cars VALUES ('Supra', 320);\nSELECT name, hp * 0.746 AS kw FROM cars;", ['sql.insert-basic'],
        [out('Shows `Supra | 238.72`', 'name | kw\nSupra | 238.72')], ['Multiply in the SELECT.']),
], [('How do you name a computed column?', 'With AS: SELECT hp * 2 AS doubled')])

lesson(3, 'Types and NULL', 12, ['sql.types'], [
    teach('Types and missing values', '''
        Common types: `INTEGER`, `REAL` (decimals), `TEXT`, and dates stored as text like `'2026-12-12'`. Money is best stored as integer cents.

        **NULL** means "unknown / missing". It isn't zero or empty text, and it never equals anything (not even NULL): test with `IS NULL`. `COALESCE(x, default)` replaces NULL.
    '''),
    sread('NULL is not zero', [
        line('CREATE TABLE cars (name TEXT, hp INTEGER);', ''),
        line("INSERT INTO cars (name) VALUES ('Mystery');", 'hp is left out, so NULL.'),
        line("SELECT name, hp, hp = NULL AS eq, hp IS NULL AS is_null, COALESCE(hp, 0) AS hp0 FROM cars;", '', ('What is `hp = NULL`?', ['NULL', '1 (true)'], 0, 'Comparing with NULL gives NULL.')),
    ], output='name | hp | eq | is_null | hp0\nMystery | NULL | NULL | 1 | 0'),
    teach('NOT NULL', '''
        `NOT NULL` on a column makes the database refuse rows without that value, catching bugs at the door.
    '''),
    sread('typeof', [
        line("SELECT typeof(42) AS a, typeof(4.2) AS b, typeof('42') AS c, typeof(NULL) AS d;", '', ('Type of `\'42\'`?', ['text', 'integer'], 0, '')),
    ], output='a | b | c | d\ninteger | real | text | null'),
    quiz(
        ('How do you test for NULL?', ['`IS NULL`', '`= NULL`'], 0, ''),
        ('Best way to store money?', ['Integer cents', 'REAL dollars'], 0, ''),
    ),
    typealong('Service records', '''
        ```
        car | next_service
        RX-7 | 2027-01-15
        S13 | not scheduled
        ```
    ''', ['sql.types', 'sql.insert-basic'], [
        walk('A table where next_service may be NULL', '', '', 'CREATE TABLE service (car TEXT NOT NULL, next_service TEXT);\nINSERT INTO service VALUES (\'RX-7\', \'2027-01-15\'), (\'S13\', NULL);', '', [pattern('create', r'CREATE\s+TABLE\s+service', 'Create the table.')]),
        walk('Show a friendly value for missing dates', '', '', "SELECT car, COALESCE(next_service, 'not scheduled') AS next_service FROM service;", '', [out('service', 'car | next_service\nRX-7 | 2027-01-15\nS13 | not scheduled')]),
    ]),
    assignment('Count missing', '''
        Create `t (x INTEGER)`, insert 5, NULL and 7, and select `COUNT(*) AS rows_, COUNT(x) AS known` (COUNT(x) skips NULLs).
    ''', ['Shows `3 | 2`'],
        'CREATE TABLE t (x INTEGER);\nINSERT INTO t VALUES (5), (NULL), (7);\nSELECT COUNT(*) AS rows_, COUNT(x) AS known FROM t;', ['sql.types'],
        [out('Shows `3 | 2`', 'rows_ | known\n3 | 2')], ['COUNT(column) ignores NULL.']),
], [('What is NULL?', 'A missing or unknown value; test it with IS NULL.')])
