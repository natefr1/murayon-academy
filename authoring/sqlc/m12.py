# SQL Module 12: PostgreSQL features (practised in SQLite equivalents).
MOD[0] = 'sql-m12'

CONCEPTS.update({
    'sql.views': 'views',
    'sql.json': 'JSON in SQL',
    'sql.triggers': 'triggers and database-side logic',
})

lesson(1, 'Views', 12, ['sql.views'], [
    teach('Saved queries', '''
        A **view** is a named query you can select from like a table:

        ```sql
        CREATE VIEW fast_cars AS SELECT name, hp FROM cars WHERE hp > 200;
        SELECT * FROM fast_cars;
        ```

        Views hide complexity and give apps a stable interface. PostgreSQL also has **materialized views** that store results and refresh on demand (`REFRESH MATERIALIZED VIEW`). This course runs on SQLite; PostgreSQL syntax is shown where it differs.
    '''),
    sread('A view', [
        line(CARS.strip(), 'The sample cars table.'),
        line('CREATE VIEW fast_cars AS SELECT name, hp FROM cars WHERE hp > 200;', ''),
        line('SELECT * FROM fast_cars ORDER BY hp DESC;', '', ('Rows?', ['3', '6'], 0, '')),
    ], output='name | hp\nSupra | 320\nRX-7 FD | 255\nS13 | 205'),
    teach('Views stay current', '''
        A plain view runs its query each time, so it always reflects the latest data.
    '''),
    sread('Live results', [
        line(CARS.strip(), ''),
        line('CREATE VIEW fast_cars AS SELECT name FROM cars WHERE hp > 200;', ''),
        line("UPDATE cars SET hp = 230 WHERE name = 'RX-7 FC';", ''),
        line('SELECT COUNT(*) AS n FROM fast_cars;', '', ('Count now?', ['4', '3'], 0, '')),
    ], output='n\n4'),
    quiz(
        ('Does a plain view store data?', ['No, it runs its query', 'Yes'], 0, ''),
        ('PostgreSQL view that stores results?', ['Materialized view', 'Temp table'], 0, ''),
    ),
    typealong('Customer summary view', '''
        ```
        name | orders | spent
        Ava | 3 | 2050
        Sam | 1 | 2500
        Leo | 1 | 90
        Mia | 0 | 0
        ```
    ''', ['sql.views', 'sql.leftjoin'], [
        walk('Create a view summarising each customer', '', '', 'CREATE VIEW customer_summary AS\nSELECT c.id, c.name, COUNT(o.id) AS orders, COALESCE(SUM(o.amount), 0) AS spent\nFROM customers c\nLEFT JOIN orders o ON o.customer_id = c.id\nGROUP BY c.id;', '', [pattern('view', r'CREATE\s+VIEW\s+customer_summary', 'Create the view.')]),
        walk('Select from it', '', '', 'SELECT name, orders, spent FROM customer_summary ORDER BY id;', '', [out('summary', 'name | orders | spent\nAva | 3 | 2050\nSam | 1 | 2500\nLeo | 1 | 90\nMia | 0 | 0')]),
    ], start=sql_start(SHOP)),
    assignment('Classics view', '''
        Create view `classics` of cars built before 1990 (name, year) and select from it ordered by year.
    ''', ['Shows AE86 and RX-7 FC'],
        CARS + 'CREATE VIEW classics AS SELECT name, year FROM cars WHERE year < 1990;\nSELECT * FROM classics ORDER BY year;', ['sql.views'],
        [out('Shows AE86 and RX-7 FC', 'name | year\nAE86 | 1985\nRX-7 FC | 1989')], ['CREATE VIEW ... AS SELECT.'], start=sql_start(CARS)),
], [('What is a view?', 'A named, stored query you select from like a table.')])

lesson(2, 'JSON in the database', 15, ['sql.json'], [
    teach('Semi-structured data', '''
        Both PostgreSQL (`jsonb`) and SQLite store and query JSON:

        | SQLite | PostgreSQL |
        |---|---|
        | `json_extract(data, '$.hp')` | `data->>'hp'` |
        | `json_object('a', 1)` | `jsonb_build_object('a', 1)` |
        | `json_each(data)` | `jsonb_each(data)` |

        Use JSON for genuinely variable attributes (car options); keep core fields as real columns so they can be indexed and constrained.
    '''),
    sread('Extracting fields', [
        line("CREATE TABLE builds (id INTEGER PRIMARY KEY, specs TEXT); INSERT INTO builds (specs) VALUES ('{\"car\": \"RX-7\", \"boost\": 14, \"mods\": [\"turbo\", \"intake\"]}');", ''),
        line("SELECT json_extract(specs, '$.car') AS car, json_extract(specs, '$.boost') AS boost, json_array_length(specs, '$.mods') AS mods FROM builds;", '', ('Number of mods?', ['2', '3'], 0, '')),
    ], output='car | boost | mods\nRX-7 | 14 | 2'),
    teach('Arrays to rows', '''
        `json_each` turns a JSON array into rows you can join and count.
    '''),
    sread('json_each', [
        line("SELECT value AS mod FROM json_each('[\"turbo\", \"intake\", \"exhaust\"]') ORDER BY value;", '', ('First alphabetically?', ['exhaust', 'turbo'], 0, '')),
    ], output='mod\nexhaust\nintake\nturbo'),
    quiz(
        ('When is JSON a good fit?', ['Variable attributes', 'Every column'], 0, ''),
        ("PostgreSQL's text extraction operator?", ["`->>`", '`$.`'], 0, ''),
    ),
    typealong('Build sheet', '''
        ```
        car | mod
        S13 | coilovers
        S13 | turbo
        ```
    ''', ['sql.json'], [
        walk('Store a build with a JSON list of mods', '', '', "CREATE TABLE builds (car TEXT, mods TEXT);\nINSERT INTO builds VALUES ('S13', '[\"turbo\", \"coilovers\"]');", '', [pattern('json', r'INSERT\s+INTO\s+builds', 'Insert the build.')]),
        walk('Expand the mods into rows', '', '', 'SELECT b.car, j.value AS mod\nFROM builds b, json_each(b.mods) j\nORDER BY mod;', '', [out('build', 'car | mod\nS13 | coilovers\nS13 | turbo')]),
    ]),
    assignment('Build JSON', '''
        Select `json_object('car', 'FD', 'hp', 255) AS doc`.
    ''', ['Shows the JSON document'],
        "SELECT json_object('car', 'FD', 'hp', 255) AS doc;", ['sql.json'],
        [out('Shows the JSON document', 'doc\n{"car":"FD","hp":255}')], ['json_object(key, value, ...).']),
], [('How do you read a JSON field in SQLite?', "json_extract(col, '$.field').")])

lesson(3, 'Triggers', 15, ['sql.triggers'], [
    teach('Logic that runs inside the database', '''
        A **trigger** runs automatically on INSERT, UPDATE or DELETE:

        ```sql
        CREATE TRIGGER log_price AFTER UPDATE OF price ON cars
        BEGIN
          INSERT INTO price_log (car, old, new) VALUES (OLD.name, OLD.price, NEW.price);
        END;
        ```

        Good for audit trails and `updated_at` stamps. Keep them small: hidden logic surprises people. PostgreSQL writes triggers as functions (`plpgsql`).
    '''),
    sread('Audit log', [
        line(CARS.strip(), ''),
        line('CREATE TABLE price_log (car TEXT, old INTEGER, new INTEGER);', ''),
        line('CREATE TRIGGER log_price AFTER UPDATE OF price ON cars BEGIN INSERT INTO price_log VALUES (OLD.name, OLD.price, NEW.price); END;', ''),
        line("UPDATE cars SET price = 50000 WHERE name = 'RX-7 FD';", ''),
        line('SELECT * FROM price_log;', '', ('Old price logged?', ['45000', '50000'], 0, '')),
    ], output='car | old | new\nRX-7 FD | 45000 | 50000'),
    teach('Guards', '''
        `RAISE(ABORT, 'message')` in a BEFORE trigger rejects a change.
    '''),
    sread('Block deletes', [
        line("CREATE TABLE invoices (id INTEGER PRIMARY KEY, paid INTEGER); INSERT INTO invoices VALUES (1, 1), (2, 0);", ''),
        line("CREATE TRIGGER keep_paid BEFORE DELETE ON invoices WHEN OLD.paid = 1 BEGIN SELECT RAISE(ABORT, 'paid invoices are kept'); END;", ''),
        line('DELETE FROM invoices WHERE id = 2;', 'Unpaid: allowed.'),
        line('SELECT id FROM invoices;', '', ('Could invoice 1 be deleted?', ['No', 'Yes'], 0, '')),
    ], output='id\n1'),
    quiz(
        ('What are OLD and NEW?', ['The row before and after the change', 'Table names'], 0, ''),
        ('Risk of triggers?', ['Hidden logic that surprises people', 'They are slow to write'], 0, ''),
    ),
    typealong('Stock movements', '''
        ```
        sku | change
        SEAL | 10
        SEAL | -3
        ```
    ''', ['sql.triggers'], [
        walk('Stock and a movements log', '', '', "CREATE TABLE stock (sku TEXT PRIMARY KEY, qty INTEGER);\nCREATE TABLE moves (sku TEXT, change INTEGER);\nINSERT INTO stock VALUES ('SEAL', 0);", '', [pattern('tables', r'CREATE\s+TABLE\s+moves', 'Create both tables.')]),
        walk('Trigger logging every quantity change, then two updates', '', '', "CREATE TRIGGER log_move AFTER UPDATE OF qty ON stock\nBEGIN\n  INSERT INTO moves VALUES (NEW.sku, NEW.qty - OLD.qty);\nEND;\nUPDATE stock SET qty = qty + 10 WHERE sku = 'SEAL';\nUPDATE stock SET qty = qty - 3 WHERE sku = 'SEAL';\nSELECT * FROM moves;", '', [out('moves', 'sku | change\nSEAL | 10\nSEAL | -3')]),
    ]),
    assignment('Updated stamp', '''
        Create `notes(id INTEGER PRIMARY KEY, body TEXT, edits INTEGER DEFAULT 0)` and an AFTER UPDATE OF body trigger that increments `edits`. Update note 1's body twice and select `edits`.
    ''', ['Shows 2'],
        "CREATE TABLE notes (id INTEGER PRIMARY KEY, body TEXT, edits INTEGER DEFAULT 0);\nINSERT INTO notes (body) VALUES ('v1');\nCREATE TRIGGER count_edits AFTER UPDATE OF body ON notes BEGIN UPDATE notes SET edits = edits + 1 WHERE id = NEW.id; END;\nUPDATE notes SET body = 'v2' WHERE id = 1;\nUPDATE notes SET body = 'v3' WHERE id = 1;\nSELECT edits FROM notes;", ['sql.triggers'],
        [out('Shows 2', 'edits\n2')], ['UPDATE OF body only fires on body changes.']),
], [('What is a trigger?', 'Code the database runs automatically on insert, update or delete.')])
