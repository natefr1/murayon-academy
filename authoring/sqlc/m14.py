# SQL Module 14: database operations.
MOD[0] = 'sql-m14'

CONCEPTS.update({
    'sql.migrations': 'schema migrations',
    'sql.backups': 'backups and restores',
    'sql.replication': 'replication and change data capture',
})

lesson(1, 'Migrations', 15, ['sql.migrations'], [
    teach('Versioned schema changes', '''
        Schemas evolve. A **migration** is a numbered script that moves the schema from one version to the next (`0003_add_vin.sql`). A `schema_migrations` table records which have run, so every environment ends up identical.

        Safe production changes are **additive**: add a nullable column, backfill, then switch code; drop old columns later. Tools: Alembic, Prisma, Flyway, `sqlx migrate`.
    '''),
    sread('Tracking versions', [
        line('CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, applied_at TEXT);', ''),
        line('CREATE TABLE cars (id INTEGER PRIMARY KEY, name TEXT); INSERT INTO schema_migrations VALUES (1, \'2026-12-01\');', 'Migration 1.'),
        line('ALTER TABLE cars ADD COLUMN vin TEXT; INSERT INTO schema_migrations VALUES (2, \'2026-12-10\');', 'Migration 2: additive.'),
        line('SELECT MAX(version) AS current FROM schema_migrations;', '', ('Current version?', ['2', '1'], 0, '')),
    ], output='current\n2'),
    teach('Expand, migrate, contract', '''
        To rename a column without downtime: add the new column, write to both, backfill old rows, move reads, then drop the old one.
    '''),
    sread('Backfill', [
        line("CREATE TABLE cars (name TEXT, hp INTEGER); INSERT INTO cars VALUES ('S13', 205), ('FD', 255);", ''),
        line('ALTER TABLE cars ADD COLUMN kw INTEGER;', 'Expand.'),
        line('UPDATE cars SET kw = CAST(hp * 0.746 AS INTEGER) WHERE kw IS NULL;', 'Backfill.'),
        line('SELECT name, kw FROM cars;', '', ('kW of the FD?', ['190', '255'], 0, '')),
    ], output='name | kw\nS13 | 152\nFD | 190'),
    quiz(
        ('What records applied migrations?', ['A schema_migrations table', 'The file names only'], 0, ''),
        ('Safest kind of production schema change?', ['Additive', 'Dropping columns first'], 0, ''),
    ),
    typealong('Run pending migrations', '''
        ```
        version
        1
        2
        3
        ```
    ''', ['sql.migrations'], [
        walk('Migration 1: initial schema, recorded', '', '', "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY);\nCREATE TABLE parts (id INTEGER PRIMARY KEY, name TEXT);\nINSERT INTO schema_migrations VALUES (1);", '', [pattern('m1', r'INSERT\s+INTO\s+schema_migrations\s+VALUES\s*\(1\)', 'Record migration 1.')]),
        walk('Migrations 2 and 3 (add columns), then list versions', '', '', "ALTER TABLE parts ADD COLUMN price INTEGER;\nINSERT INTO schema_migrations VALUES (2);\nALTER TABLE parts ADD COLUMN stock INTEGER DEFAULT 0;\nINSERT INTO schema_migrations VALUES (3);\nSELECT version FROM schema_migrations ORDER BY version;", '', [out('versions', 'version\n1\n2\n3')]),
    ]),
    assignment('Add a column', '''
        Create `drivers(name TEXT)` with Ava, add `team TEXT DEFAULT 'TMS'`, and select both columns.
    ''', ['Shows Ava | TMS'],
        "CREATE TABLE drivers (name TEXT);\nINSERT INTO drivers VALUES ('Ava');\nALTER TABLE drivers ADD COLUMN team TEXT DEFAULT 'TMS';\nSELECT name, team FROM drivers;", ['sql.migrations'],
        [out('Shows Ava | TMS', 'name | team\nAva | TMS')], ['Existing rows get the default.']),
], [('What is a migration?', 'A versioned script that changes the schema.')])

lesson(2, 'Backups', 15, ['sql.backups'], [
    teach('Backups you have tested', '''
        - **Logical** backups dump SQL (`pg_dump`, `sqlite3 db .dump`): portable, slower to restore.
        - **Physical** backups copy data files plus write-ahead logs for **point-in-time recovery**.
        - Follow **3-2-1**: 3 copies, 2 media, 1 offsite.
        - A backup you haven't restored is a hope, not a backup: schedule restore tests and compare row counts/checksums.
    '''),
    sread('Restore check by row counts', [
        line(SHOP.strip(), 'The "production" data.'),
        line('CREATE TABLE restored_orders AS SELECT * FROM orders;', 'Simulate restoring a copy.'),
        line('SELECT (SELECT COUNT(*) FROM orders) = (SELECT COUNT(*) FROM restored_orders) AS counts_match, (SELECT SUM(amount) FROM orders) = (SELECT SUM(amount) FROM restored_orders) AS totals_match;', '', ('Both match?', ['Yes', 'No'], 0, '')),
    ], output='counts_match | totals_match\n1 | 1'),
    teach('RPO and RTO', '''
        **RPO** (recovery point objective): how much data you can afford to lose. **RTO**: how long recovery may take. Hourly backups mean up to an hour of lost data.
    '''),
    sread('Data at risk', [
        line("SELECT 24 / 4 AS backups_per_day, 4 * 60 AS worst_case_minutes_lost;", 'Backups every 4 hours.', ('Worst-case data loss?', ['240 minutes', '4 minutes'], 0, '')),
    ], output='backups_per_day | worst_case_minutes_lost\n6 | 240'),
    quiz(
        ('What does 3-2-1 mean?', ['3 copies, 2 media, 1 offsite', '3 backups per day'], 0, ''),
        ('How do you know a backup works?', ['Restore it and verify', 'Check the file size'], 0, ''),
    ),
    typealong('Verify a restore', '''
        ```
        table_name | match
        customers | 1
        orders | 1
        ```
    ''', ['sql.backups'], [
        walk('"Restore" both tables into copies', '', '', 'CREATE TABLE r_customers AS SELECT * FROM customers;\nCREATE TABLE r_orders AS SELECT * FROM orders;', '', [pattern('copy', r'CREATE\s+TABLE\s+r_orders', 'Copy both tables.')]),
        walk('Compare row counts per table', '', '', "SELECT 'customers' AS table_name, (SELECT COUNT(*) FROM customers) = (SELECT COUNT(*) FROM r_customers) AS match\nUNION ALL\nSELECT 'orders', (SELECT COUNT(*) FROM orders) = (SELECT COUNT(*) FROM r_orders);", '`UNION ALL` stacks result rows.', [out('verify', 'table_name | match\ncustomers | 1\norders | 1')]),
    ], start=sql_start(SHOP)),
    assignment('Detect a bad restore', '''
        Copy `orders` into `r` but leave out orders over 1000, then select whether the counts match as `ok`.
    ''', ['Shows 0'],
        SHOP + 'CREATE TABLE r AS SELECT * FROM orders WHERE amount <= 1000;\nSELECT (SELECT COUNT(*) FROM orders) = (SELECT COUNT(*) FROM r) AS ok;', ['sql.backups'],
        [out('Shows 0', 'ok\n0')], ['The counts differ.'], start=sql_start(SHOP)),
], [('RPO vs RTO?', 'RPO: how much data you can lose. RTO: how long recovery may take.')])

lesson(3, 'Replication and CDC', 15, ['sql.replication'], [
    teach('Copies that follow the primary', '''
        **Replication** streams changes from a primary to replicas: read scaling and failover. Asynchronous replicas can lag, so a user may not see their own write if you read from a replica (**read-your-writes** problem).

        **Change data capture (CDC)** publishes every change as an event (Debezium, logical replication) so search indexes, caches and analytics stay in sync.
    '''),
    sread('Changes as events', [
        line("CREATE TABLE cars (id INTEGER PRIMARY KEY, name TEXT, price INTEGER); CREATE TABLE changes (seq INTEGER PRIMARY KEY, op TEXT, car_id INTEGER);", ''),
        line("CREATE TRIGGER c_ins AFTER INSERT ON cars BEGIN INSERT INTO changes (op, car_id) VALUES ('insert', NEW.id); END; CREATE TRIGGER c_upd AFTER UPDATE ON cars BEGIN INSERT INTO changes (op, car_id) VALUES ('update', NEW.id); END;", 'A tiny CDC log.'),
        line("INSERT INTO cars (name, price) VALUES ('FD', 45000); UPDATE cars SET price = 47000 WHERE id = 1;", ''),
        line('SELECT seq, op, car_id FROM changes;', '', ('How many events?', ['2', '1'], 0, '')),
    ], output='seq | op | car_id\n1 | insert | 1\n2 | update | 1'),
    teach('Replication lag', '''
        A replica that has applied changes up to sequence 1 is one event behind. Route a user's reads to the primary right after they write, or wait for the replica to catch up.
    '''),
    sread('Lag in events', [
        line("SELECT 2 - 1 AS events_behind;", 'Primary at seq 2, replica at seq 1.', ('Is the replica current?', ['No', 'Yes'], 0, '')),
    ], output='events_behind\n1'),
    quiz(
        ('What is replication lag?', ['Replicas trailing the primary', 'Slow queries on the primary'], 0, ''),
        ('What does CDC provide?', ['A stream of every data change', 'Faster joins'], 0, ''),
    ),
    typealong('Apply changes to a replica', '''
        ```
        id | name | price
        1 | FD | 47000
        ```
    ''', ['sql.replication'], [
        walk('A change log and an empty replica table', '', '', "CREATE TABLE changelog (seq INTEGER PRIMARY KEY, id INTEGER, name TEXT, price INTEGER);\nINSERT INTO changelog (id, name, price) VALUES (1, 'FD', 45000), (1, 'FD', 47000);\nCREATE TABLE replica (id INTEGER PRIMARY KEY, name TEXT, price INTEGER);", '', [pattern('tables', r'CREATE\s+TABLE\s+replica', 'Create the replica.')]),
        walk('Replay the log in order with upserts', '`ORDER BY seq` keeps changes in order; the later row wins.', '', 'INSERT INTO replica (id, name, price)\nSELECT id, name, price FROM changelog WHERE true ORDER BY seq\nON CONFLICT (id) DO UPDATE SET name = excluded.name, price = excluded.price;\nSELECT * FROM replica;', '`WHERE true` is needed by SQLite before ON CONFLICT in INSERT … SELECT.', [out('replica', 'id | name | price\n1 | FD | 47000')]),
    ]),
    assignment('Count events by type', '''
        Given `events(op TEXT)` with insert, update, update, delete, select `op, COUNT(*) AS n` grouped and ordered by op.
    ''', ['Shows delete 1, insert 1, update 2'],
        "CREATE TABLE events (op TEXT);\nINSERT INTO events VALUES ('insert'), ('update'), ('update'), ('delete');\nSELECT op, COUNT(*) AS n FROM events GROUP BY op ORDER BY op;", ['sql.replication'],
        [out('Shows delete 1, insert 1, update 2', 'op | n\ndelete | 1\ninsert | 1\nupdate | 2')], ['GROUP BY op.']),
], [('What is the read-your-writes problem?', 'A user reading from a lagging replica does not see their own recent write.')])
