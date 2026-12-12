# SQL Module 8: database modelling.
MOD[0] = 'sql-m08'

CONCEPTS.update({
    'sql.relationships': 'one-to-many and many-to-many relationships',
    'sql.normalization': 'normalization: removing duplication',
    'sql.schema-design': 'designing a schema from requirements',
})

lesson(1, 'Relationships', 15, ['sql.relationships'], [
    teach('How tables relate', '''
        - **One-to-many**: one customer has many orders → `orders.customer_id` references `customers.id`.
        - **Many-to-many**: cars have many parts, parts fit many cars → a **junction table** `car_parts(car_id, part_id)` with a composite primary key.
        - **One-to-one**: rare; usually an optional extension table.

        The foreign key always lives on the "many" side.
    '''),
    sread('Junction table', [
        line("CREATE TABLE cars (id INTEGER PRIMARY KEY, name TEXT); INSERT INTO cars VALUES (1, 'RX-7'), (2, 'S13');", ''),
        line("CREATE TABLE parts (id INTEGER PRIMARY KEY, name TEXT); INSERT INTO parts VALUES (1, 'coilovers'), (2, 'turbo');", ''),
        line('CREATE TABLE fits (car_id INTEGER REFERENCES cars(id), part_id INTEGER REFERENCES parts(id), PRIMARY KEY (car_id, part_id)); INSERT INTO fits VALUES (1, 1), (2, 1), (2, 2);', ''),
        line('SELECT p.name, COUNT(*) AS cars FROM fits f JOIN parts p ON p.id = f.part_id GROUP BY p.id ORDER BY p.id;', '', ('How many cars do coilovers fit?', ['2', '1'], 0, '')),
    ], output='name | cars\ncoilovers | 2\nturbo | 1'),
    teach('Composite keys', '''
        `PRIMARY KEY (car_id, part_id)` stops the same pair being stored twice.
    '''),
    sread('Parts for one car', [
        line("CREATE TABLE fits (car TEXT, part TEXT, PRIMARY KEY (car, part)); INSERT INTO fits VALUES ('S13', 'turbo'), ('S13', 'coilovers'), ('RX-7', 'coilovers');", ''),
        line("SELECT part FROM fits WHERE car = 'S13' ORDER BY part;", '', ('How many?', ['2', '3'], 0, '')),
    ], output='part\ncoilovers\nturbo'),
    quiz(
        ('Where does the foreign key go in one-to-many?', ['On the many side', 'On the one side'], 0, ''),
        ('How is many-to-many modelled?', ['A junction table', 'A comma-separated column'], 0, ''),
    ),
    typealong('Drivers and teams', '''
        ```
        team | drivers
        Trinity | 2
        Murayon | 1
        ```
    ''', ['sql.relationships'], [
        walk('Teams and drivers (one team has many drivers)', '', '', "CREATE TABLE teams (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE drivers (id INTEGER PRIMARY KEY, name TEXT, team_id INTEGER REFERENCES teams(id));\nINSERT INTO teams (name) VALUES ('Trinity'), ('Murayon');\nINSERT INTO drivers (name, team_id) VALUES ('Ava', 1), ('Sam', 1), ('Leo', 2);", '', [pattern('fk', r'team_id\s+INTEGER\s+REFERENCES\s+teams\(id\)', 'Reference teams.')]),
        walk('Count drivers per team', '', '', 'SELECT t.name AS team, COUNT(d.id) AS drivers\nFROM teams t\nLEFT JOIN drivers d ON d.team_id = t.id\nGROUP BY t.id\nORDER BY drivers DESC;', '', [out('teams', 'team | drivers\nTrinity | 2\nMurayon | 1')]),
    ]),
    assignment('Tags', '''
        Create `posts(id, title)`, `tags(id, name)` and `post_tags(post_id, tag_id)`. Tag post 1 ('Build log') with 'rotary' and 'turbo', then select the tag names for post 1 ordered by name.
    ''', ['Shows rotary and turbo'],
        "CREATE TABLE posts (id INTEGER PRIMARY KEY, title TEXT);\nCREATE TABLE tags (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE post_tags (post_id INTEGER REFERENCES posts(id), tag_id INTEGER REFERENCES tags(id), PRIMARY KEY (post_id, tag_id));\nINSERT INTO posts (title) VALUES ('Build log');\nINSERT INTO tags (name) VALUES ('turbo'), ('rotary');\nINSERT INTO post_tags VALUES (1, 1), (1, 2);\nSELECT t.name FROM post_tags pt JOIN tags t ON t.id = pt.tag_id WHERE pt.post_id = 1 ORDER BY t.name;", ['sql.relationships'],
        [out('Shows rotary and turbo', 'name\nrotary\nturbo')], ['Junction table post_tags.']),
], [('How do you model many-to-many?', 'With a junction table holding both foreign keys.')])

lesson(2, 'Normalization', 15, ['sql.normalization'], [
    teach('Store each fact once', '''
        Duplicated data drifts: change a customer's city in one row and the other rows still say the old one. **Normalization** splits tables so each fact lives in one place:

        - **1NF**: one value per cell (no lists in a column)
        - **2NF/3NF**: every column depends on the key, the whole key, and nothing but the key

        Sometimes you **denormalize** on purpose for read speed, accepting the update cost.
    '''),
    sread('The update anomaly', [
        line("CREATE TABLE orders_flat (id INTEGER, customer TEXT, city TEXT, part TEXT); INSERT INTO orders_flat VALUES (1, 'Ava', 'Houston', 'intake'), (2, 'Ava', 'Houston', 'exhaust');", 'City repeated on every order.'),
        line("UPDATE orders_flat SET city = 'Austin' WHERE id = 2;", 'Only one row updated by mistake.'),
        line("SELECT DISTINCT city FROM orders_flat WHERE customer = 'Ava' ORDER BY city;", '', ('How many cities does Ava have now?', ['2', '1'], 0, 'Inconsistent data.')),
    ], output='city\nAustin\nHouston'),
    teach('1NF: no lists in cells', '''
        `parts = 'turbo,intake'` can't be indexed, joined or validated. Use one row per value instead.
    '''),
    sread('Splitting a list column', [
        line("CREATE TABLE car_parts (car TEXT, part TEXT); INSERT INTO car_parts VALUES ('S13', 'turbo'), ('S13', 'intake');", 'One row per part.'),
        line("SELECT COUNT(*) AS parts FROM car_parts WHERE car = 'S13';", '', ('Count?', ['2', '1'], 0, '')),
    ], output='parts\n2'),
    quiz(
        ('Main goal of normalization?', ['Store each fact once', 'Use fewer tables'], 0, ''),
        ('A column holding "a,b,c" breaks?', ['1NF', '3NF only'], 0, ''),
    ),
    typealong('Normalize orders', '''
        ```
        name | city | part
        Ava | Austin | intake
        Ava | Austin | exhaust
        ```
    ''', ['sql.normalization', 'sql.relationships'], [
        walk('Split customers from orders', '', '', "CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, city TEXT);\nCREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id), part TEXT);\nINSERT INTO customers (name, city) VALUES ('Ava', 'Houston');\nINSERT INTO orders (customer_id, part) VALUES (1, 'intake'), (1, 'exhaust');", '', [pattern('split', r'CREATE\s+TABLE\s+customers', 'Create customers.')]),
        walk('One UPDATE now changes the city everywhere', '', '', "UPDATE customers SET city = 'Austin' WHERE id = 1;\nSELECT c.name, c.city, o.part FROM orders o JOIN customers c ON c.id = o.customer_id ORDER BY o.id;", '', [out('norm', 'name | city | part\nAva | Austin | intake\nAva | Austin | exhaust')]),
    ]),
    assignment('Makes table', '''
        Move makes into `makes(id, name)` and give `cars(id, name, make_id)` a foreign key. Insert Mazda (RX-7, Miata) and select car and make names ordered by car name.
    ''', ['Shows Miata and RX-7 with Mazda'],
        "CREATE TABLE makes (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE cars (id INTEGER PRIMARY KEY, name TEXT, make_id INTEGER REFERENCES makes(id));\nINSERT INTO makes (name) VALUES ('Mazda');\nINSERT INTO cars (name, make_id) VALUES ('RX-7', 1), ('Miata', 1);\nSELECT c.name, m.name AS make FROM cars c JOIN makes m ON m.id = c.make_id ORDER BY c.name;", ['sql.normalization'],
        [out('Shows Miata and RX-7 with Mazda', 'name | make\nMiata | Mazda\nRX-7 | Mazda')], ['Join on make_id.']),
], [('What is an update anomaly?', 'Duplicated data becoming inconsistent when only some copies change.')])

lesson(3, 'Designing a schema', 15, ['sql.schema-design'], [
    teach('From requirements to tables', '''
        1. List the **entities** (nouns): customer, car, appointment, invoice.
        2. List their **attributes** and pick types and constraints.
        3. Work out the **relationships** and where the foreign keys go.
        4. Write the queries you'll need and check the schema answers them.
        5. Add indexes for the common lookups (Module 10).
    '''),
    sread('Inspecting a schema', [
        line('CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT UNIQUE);', ''),
        line("SELECT name, type, \"notnull\" AS required FROM pragma_table_info('customers');", '`pragma_table_info` lists a table\'s columns.', ('Is phone required?', ['No (0)', 'Yes (1)'], 0, '')),
    ], output='name | type | required\nid | INTEGER | 0\nname | TEXT | 1\nphone | TEXT | 0'),
    teach('Naming conventions', '''
        Plural table names, `id` primary keys, `<thing>_id` foreign keys, `created_at` timestamps, snake_case. Consistency makes joins obvious.
    '''),
    sread('Timestamps by default', [
        line("CREATE TABLE notes (id INTEGER PRIMARY KEY, body TEXT, created_at TEXT DEFAULT (datetime('now')));", ''),
        line("INSERT INTO notes (body) VALUES ('oil change');", ''),
        line('SELECT body, created_at IS NOT NULL AS stamped FROM notes;', '', ('Was it stamped?', ['Yes (1)', 'No'], 0, '')),
    ], output='body | stamped\noil change | 1'),
    quiz(
        ('First step in schema design?', ['List the entities', 'Add indexes'], 0, ''),
        ('How do you check a schema answers your needs?', ['Write the queries you will run', 'Count the tables'], 0, ''),
    ),
    typealong('Garage appointments', '''
        ```
        day | customer | car | job
        2026-12-14 | Ava | RX-7 | apex seals
        2026-12-15 | Sam | S13 | turbo install
        ```
    ''', ['sql.schema-design', 'sql.relationships', 'sql.constraints'], [
        walk('Customers, cars (owned by customers) and appointments (for a car)', '', '', "CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL);\nCREATE TABLE cars (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(id), model TEXT NOT NULL);\nCREATE TABLE appointments (id INTEGER PRIMARY KEY, car_id INTEGER NOT NULL REFERENCES cars(id), day TEXT NOT NULL, job TEXT NOT NULL);", '', [pattern('schema', r'CREATE\s+TABLE\s+appointments', 'Create all three tables.')]),
        walk('Add data and list the schedule', '', '', "INSERT INTO customers (name) VALUES ('Ava'), ('Sam');\nINSERT INTO cars (customer_id, model) VALUES (1, 'RX-7'), (2, 'S13');\nINSERT INTO appointments (car_id, day, job) VALUES (2, '2026-12-15', 'turbo install'), (1, '2026-12-14', 'apex seals');\nSELECT a.day, cu.name AS customer, c.model AS car, a.job\nFROM appointments a\nJOIN cars c ON c.id = a.car_id\nJOIN customers cu ON cu.id = c.customer_id\nORDER BY a.day;", '', [out('schedule', 'day | customer | car | job\n2026-12-14 | Ava | RX-7 | apex seals\n2026-12-15 | Sam | S13 | turbo install')]),
    ]),
    assignment('Column count', '''
        Create `invoices (id INTEGER PRIMARY KEY, appointment_id INTEGER, total_cents INTEGER NOT NULL, paid INTEGER DEFAULT 0)` and select `COUNT(*) AS columns FROM pragma_table_info('invoices')`.
    ''', ['Shows 4'],
        "CREATE TABLE invoices (id INTEGER PRIMARY KEY, appointment_id INTEGER, total_cents INTEGER NOT NULL, paid INTEGER DEFAULT 0);\nSELECT COUNT(*) AS columns FROM pragma_table_info('invoices');", ['sql.schema-design'],
        [out('Shows 4', 'columns\n4')], ['pragma_table_info.']),
], [('Five steps of schema design?', 'Entities, attributes, relationships, check with queries, then indexes.')])
