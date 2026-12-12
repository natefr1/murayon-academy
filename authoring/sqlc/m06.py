# SQL Module 6: advanced queries.
MOD[0] = 'sql-m06'

CONCEPTS.update({
    'sql.subqueries': 'subqueries in WHERE and FROM',
    'sql.cte': 'common table expressions (WITH)',
    'sql.recursive': 'recursive CTEs',
})

lesson(1, 'Subqueries', 15, ['sql.subqueries'], [
    teach('Queries inside queries', '''
        A subquery computes a value or list used by the outer query:

        ```sql
        SELECT name FROM cars WHERE hp > (SELECT AVG(hp) FROM cars);
        SELECT name FROM customers WHERE id IN (SELECT customer_id FROM orders);
        ```

        `EXISTS (subquery)` is true when the subquery returns any row.
    '''),
    sread('Above average', [
        line(CARS.strip(), 'The sample cars table.'),
        line('SELECT name, hp FROM cars WHERE hp > (SELECT AVG(hp) FROM cars) ORDER BY hp;', '', ('How many?', ['3', '2'], 0, 'Average is 204.')),
    ], output='name | hp\nS13 | 205\nRX-7 FD | 255\nSupra | 320'),
    teach('Correlated subqueries', '''
        A subquery can refer to the outer row: "the most expensive car **of its make**". It runs once per outer row, so watch performance.
    '''),
    sread('Best per make', [
        line(CARS.strip(), 'The sample cars table.'),
        line('SELECT make, name, price FROM cars c WHERE price = (SELECT MAX(price) FROM cars WHERE make = c.make) ORDER BY make;', '', ('Priciest Toyota?', ['Supra', 'AE86'], 0, '')),
    ], output='make | name | price\nMazda | RX-7 FD | 45000\nNissan | S13 | 15000\nToyota | Supra | 70000'),
    quiz(
        ('What does IN (subquery) check?', ['Membership in the subquery\'s results', 'Equality with one value'], 0, ''),
        ('A correlated subquery…', ['refers to the outer row', 'runs only once'], 0, ''),
    ),
    typealong('Customers who ordered', '''
        ```
        name
        Ava
        Sam
        Leo
        ```
    ''', ['sql.subqueries'], [
        walk('Customers whose id appears in orders', '', '', 'SELECT name FROM customers\nWHERE id IN (SELECT customer_id FROM orders)\nORDER BY id;', '', [out('ordered', 'name\nAva\nSam\nLeo')]),
    ], start=sql_start(SHOP)),
    assignment('Cheaper than average', '''
        Select `name` of cars whose price is below the average price, ordered by price.
    ''', ['Shows Miata, S13, RX-7 FC, AE86'],
        CARS + 'SELECT name FROM cars WHERE price < (SELECT AVG(price) FROM cars) ORDER BY price;', ['sql.subqueries'],
        [out('Shows Miata, S13, RX-7 FC, AE86', 'name\nMiata\nS13\nRX-7 FC\nAE86')], ['Scalar subquery with AVG.'], start=sql_start(CARS)),
], [('What is a correlated subquery?', 'A subquery that uses values from the current outer row.')])

lesson(2, 'CTEs', 15, ['sql.cte'], [
    teach('Name your steps', '''
        A **common table expression** names a subquery so the main query reads top to bottom:

        ```sql
        WITH spend AS (
          SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id
        )
        SELECT c.name, s.total FROM spend s JOIN customers c ON c.id = s.customer_id;
        ```

        Chain several: `WITH a AS (…), b AS (… FROM a …) SELECT …`.
    '''),
    sread('Spend with a CTE', [
        line(SHOP.strip(), 'Sample shop data.'),
        line('WITH spend AS (SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id) SELECT c.name, s.total FROM spend s JOIN customers c ON c.id = s.customer_id WHERE s.total > 1000 ORDER BY s.total DESC;', '', ('How many rows?', ['2', '3'], 0, '')),
    ], output='name | total\nSam | 2500\nAva | 2050'),
    teach('Readability wins', '''
        CTEs make complex reports reviewable: each step has a name and can be tested alone.
    '''),
    sread('Two steps', [
        line(CARS.strip(), 'The sample cars table.'),
        line('WITH stats AS (SELECT make, AVG(hp) AS avg_hp FROM cars GROUP BY make), strong AS (SELECT make FROM stats WHERE avg_hp > 200) SELECT make FROM strong ORDER BY make;', '', ('Which makes average over 200 hp?', ['Nissan, Toyota', 'Mazda'], 0, 'Mazda averages 190.')),
    ], output='make\nNissan\nToyota'),
    quiz(
        ('What keyword starts a CTE?', ['WITH', 'CTE'], 0, ''),
        ('Main benefit of CTEs?', ['Readable, named steps', 'They are always faster'], 0, ''),
    ),
    typealong('Share of revenue', '''
        ```
        name | spent | pct
        Sam | 2500 | 53.9
        Ava | 2050 | 44.2
        ```
    ''', ['sql.cte', 'sql.innerjoin'], [
        walk('CTEs for per-customer spend and the grand total, then the share', '', '', 'WITH spend AS (\n  SELECT customer_id, SUM(amount) AS spent FROM orders GROUP BY customer_id\n),\ntotal AS (\n  SELECT SUM(spent) AS t FROM spend\n)\nSELECT c.name, s.spent, round(100.0 * s.spent / total.t, 1) AS pct\nFROM spend s\nJOIN customers c ON c.id = s.customer_id\nCROSS JOIN total\nWHERE s.spent > 1000\nORDER BY s.spent DESC;', '`100.0` forces decimal division.', [out('share', 'name | spent | pct\nSam | 2500 | 53.9\nAva | 2050 | 44.2')]),
    ], start=sql_start(SHOP)),
    assignment('Big orders CTE', '''
        With a CTE `big AS (SELECT * FROM orders WHERE amount >= 600)`, select `part` from it ordered by amount.
    ''', ['Shows exhaust, coilovers, turbo'],
        SHOP + 'WITH big AS (SELECT * FROM orders WHERE amount >= 600) SELECT part FROM big ORDER BY amount;', ['sql.cte'],
        [out('Shows exhaust, coilovers, turbo', 'part\nexhaust\ncoilovers\nturbo')], ['WITH ... SELECT.'], start=sql_start(SHOP)),
], [('What is a CTE?', 'A named subquery defined with WITH before the main query.')])

lesson(3, 'Recursive CTEs', 15, ['sql.recursive'], [
    teach('Queries that loop', '''
        `WITH RECURSIVE` has a starting query and a step that refers to the CTE itself, repeated until no new rows appear:

        ```sql
        WITH RECURSIVE n(x) AS (
          SELECT 1
          UNION ALL
          SELECT x + 1 FROM n WHERE x < 5
        )
        SELECT x FROM n;
        ```

        Uses: number series, date calendars, org charts, bills of materials.
    '''),
    sread('Counting', [
        line('WITH RECURSIVE n(x) AS (SELECT 1 UNION ALL SELECT x + 1 FROM n WHERE x < 5) SELECT group_concat(x) AS xs FROM n;', '`group_concat` joins values with commas.', ('What prints?', ['`1,2,3,4,5`', '`5`'], 0, '')),
    ], output='xs\n1,2,3,4,5'),
    teach('Walking a tree', '''
        Start at the root and repeatedly join to children, tracking depth.
    '''),
    sread('Parts tree', [
        line("CREATE TABLE parts (id INTEGER PRIMARY KEY, name TEXT, parent INTEGER); INSERT INTO parts VALUES (1, 'engine', NULL), (2, 'turbo', 1), (3, 'wastegate', 2), (4, 'intake', 1);", ''),
        line('WITH RECURSIVE tree(id, name, depth) AS (SELECT id, name, 0 FROM parts WHERE parent IS NULL UNION ALL SELECT p.id, p.name, t.depth + 1 FROM parts p JOIN tree t ON p.parent = t.id) SELECT name, depth FROM tree ORDER BY depth, name;', '', ('Depth of wastegate?', ['2', '1'], 0, '')),
    ], output='name | depth\nengine | 0\nintake | 1\nturbo | 1\nwastegate | 2'),
    quiz(
        ('Two parts of a recursive CTE?', ['A starting query and a recursive step', 'Two tables'], 0, ''),
        ('What stops the recursion?', ['The step returns no new rows', 'A LIMIT is required'], 0, ''),
    ),
    typealong('Service calendar', '''
        ```
        due
        2027-01-01
        2027-04-01
        2027-07-01
        2027-10-01
        ```
    ''', ['sql.recursive'], [
        walk('Generate a service date every 3 months for a year', '`date(d, \'+3 months\')` adds months.', '', "WITH RECURSIVE cal(due) AS (\n  SELECT '2027-01-01'\n  UNION ALL\n  SELECT date(due, '+3 months') FROM cal WHERE due < '2027-10-01'\n)\nSELECT due FROM cal;", '', [out('calendar', 'due\n2027-01-01\n2027-04-01\n2027-07-01\n2027-10-01')]),
    ]),
    assignment('Powers of two', '''
        Use a recursive CTE to list powers of two from 1 up to 64, one per row, in a column `p`.
    ''', ['Shows 1, 2, 4, 8, 16, 32, 64'],
        'WITH RECURSIVE pw(p) AS (SELECT 1 UNION ALL SELECT p * 2 FROM pw WHERE p < 64) SELECT p FROM pw;', ['sql.recursive'],
        [out('Shows 1, 2, 4, 8, 16, 32, 64', 'p\n1\n2\n4\n8\n16\n32\n64')], ['Multiply by 2 until 64.']),
], [('What are recursive CTEs good for?', 'Series and hierarchies like trees and org charts.')])
