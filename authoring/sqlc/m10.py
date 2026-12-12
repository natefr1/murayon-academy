# SQL Module 10: indexing.
MOD[0] = 'sql-m10'

CONCEPTS.update({
    'sql.indexes': 'indexes and B-trees',
    'sql.composite': 'composite and covering indexes',
    'sql.index-choice': 'choosing indexes and their costs',
})

BIG = """CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total INTEGER);
WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 2000)
INSERT INTO orders (customer_id, status, total)
SELECT i % 200, CASE WHEN i % 10 = 0 THEN 'open' ELSE 'done' END, (i * 37) % 1000 FROM n;
"""

lesson(1, 'Indexes', 15, ['sql.indexes'], [
    teach('A book index for tables', '''
        Without an index, `WHERE customer_id = 42` reads every row (a **full scan**). An **index** is a sorted **B-tree** of a column's values pointing to rows, so lookups take O(log n).

        ```sql
        CREATE INDEX idx_orders_customer ON orders(customer_id);
        ```

        `EXPLAIN QUERY PLAN` shows whether a query uses an index.
    '''),
    sread('Scan vs search', [
        line(BIG.strip(), '2,000 generated orders.'),
        line("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;", 'Before indexing.'),
        line('CREATE INDEX idx_orders_customer ON orders(customer_id);', ''),
        line("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;", '', ('What changes?', ['SCAN becomes SEARCH using the index', 'Nothing'], 0, '')),
    ], output='plan\nSCAN orders\n\nplan\nSEARCH orders USING INDEX idx_orders_customer (customer_id=?)'),
    teach('Primary keys are indexed', '''
        `WHERE id = 5` on an INTEGER PRIMARY KEY is already a fast search.
    '''),
    sread('Primary key lookup', [
        line(BIG.strip(), ''),
        line('EXPLAIN QUERY PLAN SELECT * FROM orders WHERE id = 5;', '', ('Scan or search?', ['Search', 'Scan'], 0, '')),
    ], output='plan\nSEARCH orders USING INTEGER PRIMARY KEY (rowid=?)'),
    quiz(
        ('What structure do most indexes use?', ['B-tree', 'Linked list'], 0, ''),
        ('How do you see if a query uses an index in SQLite?', ['EXPLAIN QUERY PLAN', 'DESCRIBE'], 0, ''),
    ),
    typealong('Index the status', '''
        ```
        plan
        SEARCH orders USING INDEX idx_orders_status (status=?)
        ```
    ''', ['sql.indexes'], [
        walk('Create an index on status', '', '', 'CREATE INDEX idx_orders_status ON orders(status);', '', [pattern('index', r'CREATE\s+INDEX\s+idx_orders_status\s+ON\s+orders\(status\)', 'Create the index.')]),
        walk('Check the plan for open orders', '', '', "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE status = 'open';", '', [out('plan', 'plan\nSEARCH orders USING INDEX idx_orders_status (status=?)')]),
    ], start=sql_start(BIG)),
    assignment('Count open orders', '''
        Index `status`, then select `COUNT(*) AS open` for `status = 'open'`.
    ''', ['Shows 200'],
        BIG + "CREATE INDEX idx_orders_status ON orders(status);\nSELECT COUNT(*) AS open FROM orders WHERE status = 'open';", ['sql.indexes'],
        [out('Shows 200', 'open\n200')], ['Every 10th order is open.'], start=sql_start(BIG)),
], [('What does an index do?', 'Lets the database find matching rows without scanning the whole table.')])

lesson(2, 'Composite and covering indexes', 15, ['sql.composite'], [
    teach('Several columns', '''
        `CREATE INDEX idx ON orders(customer_id, status);` sorts by customer, then status. It helps queries filtering on **customer_id**, or **customer_id and status**, but not status alone: the **leftmost-prefix** rule (like a phone book sorted by last name, then first).

        A **covering** index contains every column the query needs, so the table isn't touched at all.
    '''),
    sread('Leftmost prefix', [
        line(BIG.strip(), ''),
        line('CREATE INDEX idx_cs ON orders(customer_id, status);', ''),
        line("EXPLAIN QUERY PLAN SELECT id FROM orders WHERE customer_id = 7 AND status = 'open';", ''),
    ], output='plan\nSEARCH orders USING COVERING INDEX idx_cs (customer_id=? AND status=?)'),
    teach('Covering', '''
        The plan said COVERING: `id` (the rowid) is stored in every index, so nothing else was needed.
    '''),
    sread('Not the leftmost column', [
        line(BIG.strip(), ''),
        line('CREATE INDEX idx_cs ON orders(customer_id, status);', ''),
        line("EXPLAIN QUERY PLAN SELECT total FROM orders WHERE status = 'open';", 'Filtering only on the second column.', ('Can it search the index?', ['No, it scans', 'Yes'], 0, '')),
    ], output='plan\nSCAN orders'),
    quiz(
        ('An index on (a, b) helps a filter on b alone?', ['Usually not', 'Always'], 0, ''),
        ('What is a covering index?', ['One that holds every column the query needs', 'An index on all columns'], 0, ''),
    ),
    typealong('Customer history', '''
        ```
        plan
        SEARCH orders USING INDEX idx_cust_total (customer_id=?)
        ```
    ''', ['sql.composite', 'sql.indexes'], [
        walk('Index customer then total', '', '', 'CREATE INDEX idx_cust_total ON orders(customer_id, total);', '', [pattern('idx', r'orders\(customer_id,\s*total\)', 'Two columns.')]),
        walk('A query filtering by customer and sorting by total uses it', '', '', "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 3 ORDER BY total;", 'No separate sort step is needed: the index is already in total order.', [out('plan', 'plan\nSEARCH orders USING INDEX idx_cust_total (customer_id=?)')]),
    ], start=sql_start(BIG)),
    assignment('Covering count', '''
        Create `idx_status_total ON orders(status, total)` and show the plan for `SELECT SUM(total) FROM orders WHERE status = 'open'`.
    ''', ['The plan uses a covering index'],
        BIG + "CREATE INDEX idx_status_total ON orders(status, total);\nEXPLAIN QUERY PLAN SELECT SUM(total) FROM orders WHERE status = 'open';", ['sql.composite'],
        [out('The plan uses a covering index', 'plan\nSEARCH orders USING COVERING INDEX idx_status_total (status=?)')], ['status first, then total.'], start=sql_start(BIG)),
], [('What is the leftmost-prefix rule?', 'A composite index helps only when filtering on its leading columns.')])

lesson(3, 'Choosing indexes', 12, ['sql.index-choice'], [
    teach('Indexes are not free', '''
        Every index speeds up reads that use it but **slows every write** (the B-tree must be updated) and uses disk. Index:

        - foreign keys you join on
        - columns in frequent WHERE / ORDER BY
        - selective columns (many distinct values)

        Avoid indexing tiny tables or columns with two values unless queries need the rare one. Functions on a column (`lower(email) = …`) skip a plain index: use an **expression index**.
    '''),
    sread('Expression index', [
        line("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT); INSERT INTO users (email) VALUES ('Ava@TMS.dev');", ''),
        line('CREATE INDEX idx_email_lower ON users(lower(email));', ''),
        line("EXPLAIN QUERY PLAN SELECT id FROM users WHERE lower(email) = 'ava@tms.dev';", '', ('Is the index used?', ['Yes', 'No'], 0, '')),
    ], output='plan\nSEARCH users USING COVERING INDEX idx_email_lower (<expr>=?)'),
    teach('Listing indexes', '''
        `pragma_index_list('table')` shows which indexes exist: review them, and drop unused ones.
    '''),
    sread('What exists', [
        line(BIG.strip(), ''),
        line('CREATE INDEX idx_a ON orders(customer_id); CREATE INDEX idx_b ON orders(status);', ''),
        line("SELECT name FROM pragma_index_list('orders') ORDER BY name;", '', ('How many?', ['2', '0'], 0, '')),
    ], output='name\nidx_a\nidx_b'),
    quiz(
        ('Cost of an index?', ['Slower writes and more storage', 'None'], 0, ''),
        ('Why does `WHERE lower(email) = …` skip an index on email?', ['The function changes the value', 'lower is not allowed'], 0, ''),
    ),
    typealong('Index the join', '''
        ```
        plan
        SCAN c
        SEARCH o USING INDEX idx_orders_cust (customer_id=?)
        ```
    ''', ['sql.index-choice', 'sql.innerjoin'], [
        walk('A customers table to join with', '', '', 'CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);\nINSERT INTO customers (name) VALUES (\'Ava\');', '', [pattern('cust', r'CREATE\s+TABLE\s+customers', 'Create customers.')]),
        walk('Index the foreign key and check the plan for one customer\'s orders', '', '', "CREATE INDEX idx_orders_cust ON orders(customer_id);\nEXPLAIN QUERY PLAN SELECT c.name, o.total FROM customers c JOIN orders o ON o.customer_id = c.id WHERE c.name = 'Ava';", '', [out('plan', 'plan\nSCAN c\nSEARCH o USING INDEX idx_orders_cust (customer_id=?)')]),
    ], start=sql_start(BIG)),
    assignment('Drop an index', '''
        Create `idx_tmp ON orders(total)`, drop it with `DROP INDEX idx_tmp`, and select `COUNT(*) AS indexes FROM pragma_index_list('orders')`.
    ''', ['Shows 0'],
        BIG + "CREATE INDEX idx_tmp ON orders(total);\nDROP INDEX idx_tmp;\nSELECT COUNT(*) AS indexes FROM pragma_index_list('orders');", ['sql.index-choice'],
        [out('Shows 0', 'indexes\n0')], ['DROP INDEX name.'], start=sql_start(BIG)),
], [('Which columns deserve indexes?', 'Join keys and frequent, selective WHERE/ORDER BY columns.')])
