# SQL Module 11: query optimization.
MOD[0] = 'sql-m11'

CONCEPTS.update({
    'sql.plans': 'reading query plans',
    'sql.sargable': 'sargable predicates and rewriting queries',
    'sql.nplus1': 'N+1 queries and set-based thinking',
})

BIG = """CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, ordered_on TEXT, total INTEGER);
WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 1000)
INSERT INTO orders (customer_id, ordered_on, total)
SELECT i % 100, date('2026-01-01', '+' || (i % 365) || ' days'), (i * 37) % 1000 FROM n;
CREATE INDEX idx_orders_date ON orders(ordered_on);
"""

lesson(1, 'Reading plans', 15, ['sql.plans'], [
    teach('What the database will do', '''
        Before tuning, read the plan. In SQLite's `EXPLAIN QUERY PLAN`:

        - `SCAN t`: reads every row
        - `SEARCH t USING INDEX …`: jumps to matching rows
        - `USE TEMP B-TREE FOR ORDER BY`: sorts separately (extra work)

        PostgreSQL's `EXPLAIN ANALYZE` also shows real row counts and timings: compare estimated and actual rows to spot bad statistics.
    '''),
    sread('A sort the index can avoid', [
        line(BIG.strip(), '1,000 orders with an index on ordered_on.'),
        line('EXPLAIN QUERY PLAN SELECT * FROM orders ORDER BY total;', 'No index on total.', ('Extra step?', ['A temp B-tree for ORDER BY', 'None'], 0, '')),
        line('EXPLAIN QUERY PLAN SELECT * FROM orders ORDER BY ordered_on;', 'The index is already in date order.'),
    ], output='plan\nSCAN orders\nUSE TEMP B-TREE FOR ORDER BY\n\nplan\nSCAN orders USING INDEX idx_orders_date'),
    teach('Measure, then change', '''
        Change one thing (an index, a rewrite), read the plan again, and time it on realistic data. Tiny test tables can hide problems.
    '''),
    sread('Range search', [
        line(BIG.strip(), ''),
        line("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE ordered_on BETWEEN '2026-03-01' AND '2026-03-31';", '', ('Scan or search?', ['Search', 'Scan'], 0, '')),
    ], output='plan\nSEARCH orders USING INDEX idx_orders_date (ordered_on>? AND ordered_on<?)'),
    quiz(
        ('What does USE TEMP B-TREE FOR ORDER BY mean?', ['An extra sort step', 'An index was used'], 0, ''),
        ('What should you compare in EXPLAIN ANALYZE?', ['Estimated vs actual rows', 'Column names'], 0, ''),
    ),
    typealong('Avoid the sort', '''
        ```
        plan
        SCAN orders USING INDEX idx_orders_total
        ```
    ''', ['sql.plans', 'sql.indexes'], [
        walk('Index total', '', '', 'CREATE INDEX idx_orders_total ON orders(total);', '', [pattern('idx', r'CREATE\s+INDEX\s+idx_orders_total', 'Create the index.')]),
        walk('Check that ORDER BY total no longer needs a temp sort', '', '', 'EXPLAIN QUERY PLAN SELECT * FROM orders ORDER BY total;', '', [out('plan', 'plan\nSCAN orders USING INDEX idx_orders_total')]),
    ], start=sql_start(BIG)),
    assignment('March revenue', '''
        Select `SUM(total) AS march` for orders dated in March 2026 using BETWEEN on ordered_on.
    ''', ['Shows the March total'],
        BIG + "SELECT SUM(total) AS march FROM orders WHERE ordered_on BETWEEN '2026-03-01' AND '2026-03-31';", ['sql.plans'],
        [out('Shows the March total', 'march\n45599')], ['BETWEEN on the indexed column.'], start=sql_start(BIG)),
], [('SCAN vs SEARCH?', 'SCAN reads every row; SEARCH uses an index to jump to matches.')])

lesson(2, 'Sargable queries', 15, ['sql.sargable'], [
    teach('Let the index help', '''
        A condition is **sargable** when the database can use an index for it: the indexed column stands alone on one side.

        | slow (wraps the column) | fast |
        |---|---|
        | `WHERE substr(ordered_on, 1, 7) = '2026-03'` | `WHERE ordered_on >= '2026-03-01' AND ordered_on < '2026-04-01'` |
        | `WHERE total * 2 > 1000` | `WHERE total > 500` |
        | `WHERE name LIKE '%rx'` | `WHERE name LIKE 'rx%'` (prefix) |
    '''),
    sread('Function on the column', [
        line(BIG.strip(), ''),
        line("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE substr(ordered_on, 1, 7) = '2026-03';", '', ('Can it use idx_orders_date?', ['No', 'Yes'], 0, '')),
        line("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE ordered_on >= '2026-03-01' AND ordered_on < '2026-04-01';", ''),
    ], output="plan\nSCAN orders\n\nplan\nSEARCH orders USING INDEX idx_orders_date (ordered_on>? AND ordered_on<?)"),
    teach('Same answer, different cost', '''
        Rewrites must return identical results: check counts match before and after.
    '''),
    sread('Equivalent results', [
        line(BIG.strip(), ''),
        line("SELECT (SELECT COUNT(*) FROM orders WHERE substr(ordered_on, 1, 7) = '2026-03') = (SELECT COUNT(*) FROM orders WHERE ordered_on >= '2026-03-01' AND ordered_on < '2026-04-01') AS same;", '', ('Same count?', ['Yes (1)', 'No'], 0, '')),
    ], output='same\n1'),
    quiz(
        ('Is `WHERE year(d) = 2026` sargable?', ['No', 'Yes'], 0, ''),
        ('Which LIKE can use an index?', ["`LIKE 'rx%'`", "`LIKE '%rx'`"], 0, ''),
    ),
    typealong('Big orders, fast', '''
        ```
        plan
        SEARCH orders USING INDEX idx_total (total>?)
        ```
    ''', ['sql.sargable', 'sql.plans'], [
        walk('Index total', '', '', 'CREATE INDEX idx_total ON orders(total);', '', [pattern('idx', r'CREATE\s+INDEX\s+idx_total', 'Create the index.')]),
        walk('Rewrite `total * 2 > 1800` so the column stands alone', '', '', 'EXPLAIN QUERY PLAN SELECT * FROM orders WHERE total > 900;', '', [out('plan', 'plan\nSEARCH orders USING INDEX idx_total (total>?)')]),
    ], start=sql_start(BIG)),
    assignment('Count both ways', '''
        Show that `total * 2 > 1800` and `total > 900` count the same rows: select both counts as `a` and `b`.
    ''', ['Shows equal counts'],
        BIG + 'SELECT (SELECT COUNT(*) FROM orders WHERE total * 2 > 1800) AS a, (SELECT COUNT(*) FROM orders WHERE total > 900) AS b;', ['sql.sargable'],
        [out('Shows equal counts', 'a | b\n99 | 99')], ['Two scalar subqueries.'], start=sql_start(BIG)),
], [('What is a sargable condition?', 'One where the indexed column stands alone so an index can be used.')])

lesson(3, 'N+1 queries', 15, ['sql.nplus1'], [
    teach('One query, not a thousand', '''
        Application code often does: fetch 100 customers, then for each one run a query for their orders: **101 queries** (N+1). Each round trip costs milliseconds. Replace with one set-based query (a JOIN or GROUP BY) or one `WHERE id IN (…)` batch.

        Think in sets: describe the whole result you want, let the database do the loop.
    '''),
    sread('One grouped query', [
        line(BIG.strip(), ''),
        line('SELECT customer_id, COUNT(*) AS orders, SUM(total) AS spent FROM orders WHERE customer_id < 3 GROUP BY customer_id;', 'Replaces three separate per-customer queries.', ('How many queries?', ['1', '3'], 0, '')),
    ], output='customer_id | orders | spent\n0 | 10 | 4500\n1 | 10 | 4870\n2 | 10 | 5240'),
    teach('Batching with IN', '''
        When you already have a list of ids, fetch them all at once: `WHERE id IN (1, 5, 9)`.
    '''),
    sread('Batch fetch', [
        line(BIG.strip(), ''),
        line('SELECT id, total FROM orders WHERE id IN (5, 50, 500) ORDER BY id;', '', ('Rows?', ['3', '1'], 0, '')),
    ], output='id | total\n5 | 185\n50 | 850\n500 | 500'),
    quiz(
        ('What is the N+1 problem?', ['One query per item instead of one for all', 'A missing index'], 0, ''),
        ('Typical fix?', ['A JOIN or batched IN query', 'More servers'], 0, ''),
    ),
    typealong('Top customers in one query', '''
        ```
        customer_id | spent
        27 | 5490
        54 | 5480
        ```
    ''', ['sql.nplus1', 'sql.groupby'], [
        walk('Total per customer, top two, in a single query', '', '', 'SELECT customer_id, SUM(total) AS spent\nFROM orders\nGROUP BY customer_id\nORDER BY spent DESC\nLIMIT 2;', '', [out('top', 'customer_id | spent\n27 | 5490\n54 | 5480')]),
    ], start=sql_start(BIG)),
    assignment('Last order per customer', '''
        For customers 1 and 2, select `customer_id` and `MAX(ordered_on) AS last` in one grouped query.
    ''', ['Shows both customers\' latest dates'],
        BIG + 'SELECT customer_id, MAX(ordered_on) AS last FROM orders WHERE customer_id IN (1, 2) GROUP BY customer_id;', ['sql.nplus1'],
        [out("Shows both customers' latest dates", 'customer_id | last\n1 | 2026-12-03\n2 | 2026-12-04')], ['GROUP BY with IN.'], start=sql_start(BIG)),
], [('How do you fix N+1 queries?', 'Fetch everything in one set-based query.')])
