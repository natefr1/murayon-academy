# SQL Module 15: large-scale databases.
MOD[0] = 'sql-m15'

CONCEPTS.update({
    'sql.partitioning': 'partitioning large tables',
    'sql.caching': 'caching and denormalized read models',
    'sql.capstone': 'a reporting system end to end',
})

TELEMETRY = """CREATE TABLE telemetry (car_id INTEGER, ts TEXT, rpm INTEGER);
WITH RECURSIVE n(i) AS (SELECT 0 UNION ALL SELECT i + 1 FROM n WHERE i < 599)
INSERT INTO telemetry SELECT i % 3, datetime('2026-12-01', '+' || (i * 2) || ' hours'), 3000 + (i * 97) % 4500 FROM n;
"""

lesson(1, 'Partitioning', 15, ['sql.partitioning'], [
    teach('Split by time or key', '''
        Billion-row tables are split into **partitions**, usually by time (`telemetry_2026_12`) or by key range. Queries that filter on the partition key touch only the relevant partitions (**partition pruning**), and old data can be dropped instantly by dropping a partition.

        PostgreSQL: `CREATE TABLE telemetry (…) PARTITION BY RANGE (ts);`. In SQLite we can mimic it with per-month tables and a `UNION ALL` view.
    '''),
    sread('Rows per month', [
        line(TELEMETRY.strip(), '600 readings every 2 hours from Dec 2026.'),
        line("SELECT substr(ts, 1, 7) AS month, COUNT(*) AS readings FROM telemetry GROUP BY month;", '', ('How many months of data?', ['2', '1'], 0, '1,200 hours spans into January.')),
    ], output='month | readings\n2026-12 | 372\n2027-01 | 228'),
    teach('Dropping old data', '''
        Deleting millions of rows is slow and bloats the table; dropping a whole partition is instant. Retention policies are often "keep 13 months of partitions".
    '''),
    sread('Manual partitions', [
        line(TELEMETRY.strip(), ''),
        line("CREATE TABLE t_2026_12 AS SELECT * FROM telemetry WHERE ts < '2027-01-01'; CREATE TABLE t_2027_01 AS SELECT * FROM telemetry WHERE ts >= '2027-01-01';", ''),
        line('CREATE VIEW t_all AS SELECT * FROM t_2026_12 UNION ALL SELECT * FROM t_2027_01;', ''),
        line('DROP VIEW t_all; DROP TABLE t_2026_12; CREATE VIEW t_all AS SELECT * FROM t_2027_01;', 'Retention: December expires.'),
        line('SELECT COUNT(*) AS kept FROM t_all;', '', ('Rows kept?', ['228', '600'], 0, '')),
    ], output='kept\n228'),
    quiz(
        ('What is partition pruning?', ['Skipping partitions a query cannot match', 'Deleting old rows'], 0, ''),
        ('Fastest way to remove a month of old data?', ['Drop its partition', 'DELETE with WHERE'], 0, ''),
    ),
    typealong('Monthly partitions', '''
        ```
        month | max_rpm
        2026-12 | 7487
        2027-01 | 7470
        ```
    ''', ['sql.partitioning'], [
        walk('Split telemetry into two month tables', '', '', "CREATE TABLE t_2026_12 AS SELECT * FROM telemetry WHERE ts < '2027-01-01';\nCREATE TABLE t_2027_01 AS SELECT * FROM telemetry WHERE ts >= '2027-01-01';", '', [pattern('split', r'CREATE\s+TABLE\s+t_2027_01', 'Create both partitions.')]),
        walk('A UNION ALL view over them, queried per month', '', '', 'CREATE VIEW t_all AS SELECT * FROM t_2026_12 UNION ALL SELECT * FROM t_2027_01;\nSELECT substr(ts, 1, 7) AS month, MAX(rpm) AS max_rpm FROM t_all GROUP BY month;', '', [out('parts', 'month | max_rpm\n2026-12 | 7487\n2027-01 | 7470')]),
    ], start=sql_start(TELEMETRY)),
    assignment('Readings per car', '''
        Select `car_id, COUNT(*) AS n` from telemetry for January 2027 only, grouped and ordered by car_id.
    ''', ['Shows three cars with 76 each'],
        TELEMETRY + "SELECT car_id, COUNT(*) AS n FROM telemetry WHERE ts >= '2027-01-01' GROUP BY car_id ORDER BY car_id;", ['sql.partitioning'],
        [out('Shows three cars with 76 each', 'car_id | n\n0 | 76\n1 | 76\n2 | 76')], ['Filter on the partition key.'], start=sql_start(TELEMETRY)),
], [('Why partition large tables?', 'Queries touch less data and old data is dropped instantly.')])

lesson(2, 'Caching and read models', 15, ['sql.caching'], [
    teach('Don\'t recompute what rarely changes', '''
        At scale, expensive queries are cached:

        - an application cache (Redis) in front of the database
        - **summary tables** / materialized views refreshed on a schedule
        - denormalized **read models** built from change events (CQRS)

        Every cache trades **freshness** for speed. Decide how stale each screen may be.
    '''),
    sread('A summary table', [
        line(TELEMETRY.strip(), ''),
        line('CREATE TABLE daily_max AS SELECT date(ts) AS day, MAX(rpm) AS max_rpm FROM telemetry GROUP BY day;', 'Precomputed once.'),
        line('SELECT COUNT(*) AS days, MAX(max_rpm) AS peak FROM daily_max;', '', ('Rows in the summary vs raw?', ['50 vs 600', '600 vs 600'], 0, '')),
    ], output='days | peak\n50 | 7487'),
    teach('Refreshing', '''
        Refresh by rebuilding (`DELETE` + `INSERT … SELECT`) or incrementally for new days only.
    '''),
    sread('Staleness', [
        line(TELEMETRY.strip(), ''),
        line('CREATE TABLE summary AS SELECT COUNT(*) AS n FROM telemetry;', ''),
        line("INSERT INTO telemetry VALUES (0, '2027-02-01 00:00:00', 8000);", 'New data arrives.'),
        line('SELECT (SELECT n FROM summary) AS cached, (SELECT COUNT(*) FROM telemetry) AS live;', '', ('Is the cache stale?', ['Yes', 'No'], 0, '')),
    ], output='cached | live\n600 | 601'),
    quiz(
        ('What does every cache trade?', ['Freshness for speed', 'Storage for security'], 0, ''),
        ('What is a read model?', ['A denormalized table shaped for queries', 'A database user'], 0, ''),
    ),
    typealong('Incremental refresh', '''
        ```
        day | max_rpm
        2027-02-01 | 8000
        ```
    ''', ['sql.caching', 'sql.upsert'], [
        walk('Build a daily summary keyed by day', '', '', 'CREATE TABLE daily (day TEXT PRIMARY KEY, max_rpm INTEGER);\nINSERT INTO daily SELECT date(ts), MAX(rpm) FROM telemetry GROUP BY date(ts);', '', [pattern('daily', r'CREATE\s+TABLE\s+daily', 'Create the summary.')]),
        walk('New data arrives; refresh only days newer than the summary', '', '', "INSERT INTO telemetry VALUES (1, '2027-02-01 08:00:00', 8000);\nINSERT INTO daily\nSELECT date(ts), MAX(rpm) FROM telemetry\nWHERE date(ts) > (SELECT MAX(day) FROM daily)\nGROUP BY date(ts)\nON CONFLICT (day) DO UPDATE SET max_rpm = excluded.max_rpm;\nSELECT * FROM daily ORDER BY day DESC LIMIT 1;", '', [out('refresh', 'day | max_rpm\n2027-02-01 | 8000')]),
    ], start=sql_start(TELEMETRY)),
    assignment('Cache hit', '''
        Create `cache(key TEXT PRIMARY KEY, value INTEGER)` with `('total_cars', 6)` and select the value for `total_cars`.
    ''', ['Shows 6'],
        "CREATE TABLE cache (key TEXT PRIMARY KEY, value INTEGER);\nINSERT INTO cache VALUES ('total_cars', 6);\nSELECT value FROM cache WHERE key = 'total_cars';", ['sql.caching'],
        [out('Shows 6', 'value\n6')], ['Primary-key lookup.']),
], [('How do summary tables speed things up?', 'Expensive aggregates are computed once and read many times.')])

lesson(3, 'Capstone: shop analytics', 20, ['sql.capstone'], [
    teach('Everything together', '''
        The capstone builds a small analytics layer for the shop: a normalized schema with constraints, data loaded in a transaction, an index for the main filter, a view, and a report using joins, CTEs and window functions.
    '''),
    sread('Month-over-month with LAG', [
        line(SHOP.strip(), 'Sample shop data.'),
        line("WITH m AS (SELECT substr(ordered_on, 1, 7) AS month, SUM(amount) AS revenue FROM orders GROUP BY month) SELECT month, revenue, revenue - LAG(revenue) OVER (ORDER BY month) AS change FROM m;", '', ('December change?', ['-3260', '690'], 0, '')),
    ], output='month | revenue | change\n2026-11 | 3950 | NULL\n2026-12 | 690 | -3260'),
    teach('Report quality', '''
        Name columns clearly, round money, order results, and make sure totals reconcile with the raw data.
    '''),
    sread('Reconcile', [
        line(SHOP.strip(), ''),
        line('SELECT (SELECT SUM(amount) FROM orders) AS raw, (SELECT SUM(s) FROM (SELECT SUM(amount) AS s FROM orders GROUP BY customer_id)) AS by_customer;', '', ('Do they match?', ['Yes', 'No'], 0, '')),
    ], output='raw | by_customer\n4640 | 4640'),
    quiz(
        ('Why reconcile report totals?', ['To prove the joins did not drop or duplicate rows', 'For formatting'], 0, ''),
        ('Which feature compares a month to the previous?', ['LAG', 'HAVING'], 0, ''),
    ),
    typealong('Shop analytics', '''
        ```
        city | customers | revenue | rank
        Austin | 1 | 2500 | 1
        Houston | 2 | 2140 | 2
        Dallas | 1 | 0 | 3
        ```
    ''', ['sql.capstone', 'sql.transactions', 'sql.indexes', 'sql.views', 'sql.cte', 'sql.ranking', 'sql.leftjoin'], [
        walk('Schema with constraints', '', '', "CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, city TEXT NOT NULL);\nCREATE TABLE orders (\n  id INTEGER PRIMARY KEY,\n  customer_id INTEGER NOT NULL REFERENCES customers(id),\n  amount INTEGER NOT NULL CHECK (amount > 0)\n);", '', [pattern('schema', r'CHECK\s*\(amount\s*>\s*0\)', 'Add the constraints.')]),
        walk('Load data in one transaction and index the foreign key', '', '', "BEGIN;\nINSERT INTO customers (name, city) VALUES ('Ava', 'Houston'), ('Sam', 'Austin'), ('Leo', 'Houston'), ('Mia', 'Dallas');\nINSERT INTO orders (customer_id, amount) VALUES (1, 250), (1, 1200), (2, 2500), (3, 90), (1, 600);\nCOMMIT;\nCREATE INDEX idx_orders_customer ON orders(customer_id);", '', [pattern('load', r'COMMIT;', 'Commit the load.')]),
        walk('A per-customer view, then a ranked city report with a CTE', '', '', 'CREATE VIEW customer_revenue AS\nSELECT c.id, c.city, COALESCE(SUM(o.amount), 0) AS revenue\nFROM customers c LEFT JOIN orders o ON o.customer_id = c.id\nGROUP BY c.id;\n\nWITH city AS (\n  SELECT city, COUNT(*) AS customers, SUM(revenue) AS revenue\n  FROM customer_revenue GROUP BY city\n)\nSELECT city, customers, revenue, RANK() OVER (ORDER BY revenue DESC) AS rank\nFROM city\nORDER BY rank;', '', [out('report', 'city | customers | revenue | rank\nAustin | 1 | 2500 | 1\nHouston | 2 | 2140 | 2\nDallas | 1 | 0 | 3')]),
    ]),
    assignment('Best month', '''
        Using a CTE of monthly revenue from the shop data, select the month with the highest revenue: `month | revenue`.
    ''', ['Shows 2026-11 | 3950'],
        SHOP + 'WITH m AS (SELECT substr(ordered_on, 1, 7) AS month, SUM(amount) AS revenue FROM orders GROUP BY month) SELECT month, revenue FROM m ORDER BY revenue DESC LIMIT 1;', ['sql.capstone'],
        [out('Shows 2026-11 | 3950', 'month | revenue\n2026-11 | 3950')], ['CTE, ORDER BY, LIMIT.'], start=sql_start(SHOP)),
], [('What does the SQL capstone combine?', 'Schema design, transactions, indexes, views, CTEs and window functions.')])
