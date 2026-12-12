# SQL Module 3: data manipulation.
MOD[0] = 'sql-m03'

CONCEPTS.update({
    'sql.update': 'UPDATE and DELETE',
    'sql.constraints': 'constraints: UNIQUE, CHECK, DEFAULT, FOREIGN KEY',
    'sql.upsert': 'upserts and INSERT ... SELECT',
})

SETUP = line(CARS.strip(), 'The sample `cars` table.')

lesson(1, 'UPDATE and DELETE', 12, ['sql.update'], [
    teach('Changing data', '''
        ```sql
        UPDATE cars SET hp = 280 WHERE name = 'RX-7 FD';
        DELETE FROM cars WHERE year < 1986;
        ```

        **Always write the WHERE first.** `UPDATE cars SET price = 0;` without WHERE changes every row. Run the same WHERE as a SELECT first to see what you'll hit.
    '''),
    sread('Tuning a car', [
        SETUP,
        line("UPDATE cars SET hp = hp + 25 WHERE name = 'S13';", 'New value from the old one.'),
        line("SELECT name, hp FROM cars WHERE make = 'Nissan';", '', ('New hp?', ['230', '25'], 0, '')),
    ], output='name | hp\nS13 | 230'),
    teach('Deleting', '''
        `DELETE FROM t WHERE …` removes matching rows. Many apps "soft delete" instead (set `deleted_at`) so data can be recovered.
    '''),
    sread('Delete', [
        SETUP,
        line('DELETE FROM cars WHERE price < 10000;', ''),
        line('SELECT COUNT(*) AS left FROM cars;', '', ('How many remain?', ['5', '6'], 0, 'The Miata is gone.')),
    ], output='left\n5'),
    quiz(
        ('What does UPDATE without WHERE do?', ['Changes every row', 'Nothing'], 0, ''),
        ('Safe habit before an UPDATE?', ['Run the WHERE as a SELECT first', 'Restart the database'], 0, ''),
    ),
    typealong('Price drop', '''
        ```
        name | price
        AE86 | 22500
        Supra | 63000
        ```
    ''', ['sql.update', 'sql.where'], [
        walk('Cut Toyota prices by 10%', '', '', "UPDATE cars SET price = price * 9 / 10 WHERE make = 'Toyota';", '', [pattern('update', r"UPDATE\s+cars\s+SET\s+price", 'Update price.')]),
        walk('Show the Toyotas', '', '', "SELECT name, price FROM cars WHERE make = 'Toyota';", '', [out('prices', 'name | price\nAE86 | 22500\nSupra | 63000')]),
    ], start=sql_start(CARS)),
    assignment('Remove the Mazdas', '''
        Delete every Mazda, then select the remaining car names ordered by name.
    ''', ['Shows AE86, S13, Supra'],
        CARS + "DELETE FROM cars WHERE make = 'Mazda';\nSELECT name FROM cars ORDER BY name;", ['sql.update'],
        [out('Shows AE86, S13, Supra', 'name\nAE86\nS13\nSupra')], ['DELETE ... WHERE.'], start=sql_start(CARS)),
], [('What is a soft delete?', 'Marking a row deleted instead of removing it.')])

lesson(2, 'Constraints', 15, ['sql.constraints'], [
    teach('Let the database guard your data', '''
        | constraint | guarantees |
        |---|---|
        | `NOT NULL` | value present |
        | `UNIQUE` | no duplicates |
        | `CHECK (hp > 0)` | rule holds |
        | `DEFAULT 0` | value when omitted |
        | `REFERENCES other(id)` | foreign key exists |

        A bad insert fails with an error instead of corrupting data. (The Academy runner turns on SQLite foreign keys.)
    '''),
    sread('Defaults and checks', [
        line("CREATE TABLE parts (id INTEGER PRIMARY KEY, sku TEXT UNIQUE NOT NULL, price INTEGER CHECK (price > 0), stock INTEGER DEFAULT 0);", ''),
        line("INSERT INTO parts (sku, price) VALUES ('TURBO-1', 2500);", ''),
        line('SELECT sku, price, stock FROM parts;', '', ('Stock value?', ['0', 'NULL'], 0, 'The DEFAULT.')),
    ], output='sku | price | stock\nTURBO-1 | 2500 | 0'),
    teach('Foreign keys', '''
        `customer_id INTEGER REFERENCES customers(id)` means every order must point at a real customer.
    '''),
    sread('A rejected row', [
        line('CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);', ''),
        line('CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id));', ''),
        line("INSERT INTO customers (name) VALUES ('Ava');", ''),
        line('INSERT INTO orders (customer_id) VALUES (1);', 'Fine: customer 1 exists.'),
        line('SELECT COUNT(*) AS n FROM orders;', '', ('Would customer_id 99 be accepted?', ['No', 'Yes'], 0, '')),
    ], output='n\n1'),
    quiz(
        ('Which constraint prevents duplicates?', ['UNIQUE', 'CHECK'], 0, ''),
        ('What does a foreign key guarantee?', ['The referenced row exists', 'The value is positive'], 0, ''),
    ),
    typealong('Membership table', '''
        ```
        email | tier
        ava@tms.dev | basic
        sam@tms.dev | pro
        ```
    ''', ['sql.constraints'], [
        walk('A members table with a unique email, a default tier and a check', '', '', "CREATE TABLE members (\n  id INTEGER PRIMARY KEY,\n  email TEXT UNIQUE NOT NULL,\n  tier TEXT DEFAULT 'basic' CHECK (tier IN ('basic', 'pro'))\n);", '', [pattern('create', r'UNIQUE\s+NOT\s+NULL', 'Make email unique and required.')]),
        walk('Insert one with the default and one pro, then list them', '', '', "INSERT INTO members (email) VALUES ('ava@tms.dev');\nINSERT INTO members (email, tier) VALUES ('sam@tms.dev', 'pro');\nSELECT email, tier FROM members;", '', [out('members', 'email | tier\nava@tms.dev | basic\nsam@tms.dev | pro')]),
    ]),
    assignment('Default quantity', '''
        Create `cart (item TEXT NOT NULL, qty INTEGER DEFAULT 1)`, insert `'seal'` without a qty, and select both columns.
    ''', ['Shows `seal | 1`'],
        "CREATE TABLE cart (item TEXT NOT NULL, qty INTEGER DEFAULT 1);\nINSERT INTO cart (item) VALUES ('seal');\nSELECT item, qty FROM cart;", ['sql.constraints'],
        [out('Shows `seal | 1`', 'item | qty\nseal | 1')], ['DEFAULT fills it in.']),
], [('Why use constraints?', 'The database rejects bad data before it gets stored.')])

lesson(3, 'Upserts and copying', 12, ['sql.upsert'], [
    teach('Insert or update', '''
        "Add this part, or update it if it exists" is an **upsert**:

        ```sql
        INSERT INTO stock (sku, qty) VALUES ('SEAL', 5)
        ON CONFLICT (sku) DO UPDATE SET qty = qty + excluded.qty;
        ```

        `excluded` is the row you tried to insert. `INSERT INTO t SELECT …` copies query results into a table.
    '''),
    sread('Upsert', [
        line('CREATE TABLE stock (sku TEXT PRIMARY KEY, qty INTEGER);', ''),
        line("INSERT INTO stock VALUES ('SEAL', 5);", ''),
        line("INSERT INTO stock VALUES ('SEAL', 3) ON CONFLICT (sku) DO UPDATE SET qty = qty + excluded.qty;", ''),
        line('SELECT * FROM stock;', '', ('Quantity?', ['8', '3'], 0, '')),
    ], output='sku | qty\nSEAL | 8'),
    teach('INSERT ... SELECT', '''
        Build a summary or archive table straight from a query.
    '''),
    sread('Archive old cars', [
        SETUP,
        line('CREATE TABLE classics (name TEXT, year INTEGER);', ''),
        line('INSERT INTO classics SELECT name, year FROM cars WHERE year < 1990;', ''),
        line('SELECT * FROM classics;', '', ('How many classics?', ['2', '3'], 0, '')),
    ], output='name | year\nRX-7 FC | 1989\nAE86 | 1985'),
    quiz(
        ('What is `excluded` in an upsert?', ['The row you tried to insert', 'A deleted row'], 0, ''),
        ('What does ON CONFLICT need?', ['A UNIQUE or PRIMARY KEY column', 'A foreign key'], 0, ''),
    ),
    typealong('Lap personal bests', '''
        ```
        driver | best
        Ava | 59.8
        Sam | 61.2
        ```
    ''', ['sql.upsert', 'sql.constraints'], [
        walk('A table keyed by driver', '', '', 'CREATE TABLE bests (driver TEXT PRIMARY KEY, best REAL);', '', [pattern('create', r'driver\s+TEXT\s+PRIMARY\s+KEY', 'Key by driver.')]),
        walk('Record laps, keeping only the smaller time', '`min()` with two arguments picks the smaller.', '', "INSERT INTO bests VALUES ('Ava', 60.4), ('Sam', 61.2);\nINSERT INTO bests VALUES ('Ava', 59.8)\n  ON CONFLICT (driver) DO UPDATE SET best = min(best, excluded.best);\nINSERT INTO bests VALUES ('Sam', 62.0)\n  ON CONFLICT (driver) DO UPDATE SET best = min(best, excluded.best);\nSELECT * FROM bests;", '', [out('bests', 'driver | best\nAva | 59.8\nSam | 61.2')]),
    ]),
    assignment('Count visits', '''
        Create `visits (page TEXT PRIMARY KEY, n INTEGER)`. Upsert `'/parts'` three times with n = 1, adding to the count, then select the row.
    ''', ['Shows `/parts | 3`'],
        "CREATE TABLE visits (page TEXT PRIMARY KEY, n INTEGER);\nINSERT INTO visits VALUES ('/parts', 1) ON CONFLICT (page) DO UPDATE SET n = n + 1;\nINSERT INTO visits VALUES ('/parts', 1) ON CONFLICT (page) DO UPDATE SET n = n + 1;\nINSERT INTO visits VALUES ('/parts', 1) ON CONFLICT (page) DO UPDATE SET n = n + 1;\nSELECT * FROM visits;", ['sql.upsert'],
        [out('Shows `/parts | 3`', 'page | n\n/parts | 3')], ['ON CONFLICT ... DO UPDATE.']),
], [('What is an upsert?', 'Insert a row, or update it if the key already exists.')])
