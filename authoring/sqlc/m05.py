# SQL Module 5: joins.
MOD[0] = 'sql-m05'

CONCEPTS.update({
    'sql.innerjoin': 'INNER JOIN',
    'sql.leftjoin': 'LEFT JOIN and finding missing rows',
    'sql.selfjoin': 'self joins and cross joins',
})

SHOPL = line(SHOP.strip(), 'Sample shop data: cars, customers and orders.')

lesson(1, 'INNER JOIN', 15, ['sql.innerjoin'], [
    teach('Combining tables', '''
        Data is split across tables to avoid repetition; **joins** put it back together. An inner join keeps rows that match on both sides:

        ```sql
        SELECT c.name, o.part
        FROM orders o
        JOIN customers c ON c.id = o.customer_id;
        ```

        Short **aliases** (`o`, `c`) keep queries readable.
    '''),
    sread('Who ordered what', [
        SHOPL,
        line('SELECT c.name, o.part, o.amount FROM orders o JOIN customers c ON c.id = o.customer_id ORDER BY o.id;', '', ('Who ordered the turbo?', ['Sam', 'Ava'], 0, '')),
    ], output='name | part | amount\nAva | intake | 250\nAva | coilovers | 1200\nSam | turbo | 2500\nLeo | seals | 90\nAva | exhaust | 600'),
    teach('Join then aggregate', '''
        Joins combine with GROUP BY: total spend per customer name.
    '''),
    sread('Spend by name', [
        SHOPL,
        line('SELECT c.name, SUM(o.amount) AS spent FROM orders o JOIN customers c ON c.id = o.customer_id GROUP BY c.name ORDER BY spent DESC;', '', ('Top spender?', ['Sam', 'Ava'], 0, '2500 vs 2050.')),
    ], output='name | spent\nSam | 2500\nAva | 2050\nLeo | 90'),
    quiz(
        ('Which rows does an inner join keep?', ['Rows that match on both sides', 'All rows from the left'], 0, ''),
        ('What goes after ON?', ['The matching condition', 'The table name'], 0, ''),
    ),
    typealong('Houston orders', '''
        ```
        name | part
        Ava | intake
        Ava | coilovers
        Leo | seals
        Ava | exhaust
        ```
    ''', ['sql.innerjoin', 'sql.where'], [
        walk('Join orders to customers and keep Houston', '', '', "SELECT c.name, o.part\nFROM orders o\nJOIN customers c ON c.id = o.customer_id\nWHERE c.city = 'Houston'\nORDER BY o.id;", '', [out('houston', 'name | part\nAva | intake\nAva | coilovers\nLeo | seals\nAva | exhaust')]),
    ], start=sql_start(SHOP)),
    assignment('Order cities', '''
        Select each order's `part` and the customer's `city`, for orders over 500, ordered by amount descending.
    ''', ['Shows turbo/Austin, coilovers/Houston, exhaust/Houston'],
        SHOP + 'SELECT o.part, c.city FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.amount > 500 ORDER BY o.amount DESC;', ['sql.innerjoin'],
        [out('Shows turbo/Austin, coilovers/Houston, exhaust/Houston', 'part | city\nturbo | Austin\ncoilovers | Houston\nexhaust | Houston')], ['JOIN ... ON ... WHERE.'], start=sql_start(SHOP)),
], [('Why split data into several tables?', 'To store each fact once; joins combine them when needed.')])

lesson(2, 'LEFT JOIN', 15, ['sql.leftjoin'], [
    teach('Keep everything on the left', '''
        A `LEFT JOIN` keeps **every** row from the left table; where there's no match, the right side's columns are NULL. Perfect for "including those with none":

        ```sql
        SELECT c.name, COUNT(o.id) AS orders
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.id
        GROUP BY c.id;
        ```
    '''),
    sread('Including zero', [
        SHOPL,
        line('SELECT c.name, COUNT(o.id) AS orders FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id ORDER BY c.id;', '', ('Orders for Mia?', ['0', 'She is missing'], 0, '')),
    ], output='name | orders\nAva | 3\nSam | 1\nLeo | 1\nMia | 0'),
    teach('Finding missing rows', '''
        "Customers who never ordered": LEFT JOIN, then keep rows where the right side IS NULL (an **anti-join**).
    '''),
    sread('Anti-join', [
        SHOPL,
        line('SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.id WHERE o.id IS NULL;', '', ('Who never ordered?', ['Mia', 'Leo'], 0, '')),
    ], output='name\nMia'),
    quiz(
        ('LEFT JOIN keeps?', ['All left rows, matched or not', 'Only matches'], 0, ''),
        ('Why COUNT(o.id) and not COUNT(*)?', ['COUNT(*) would count the NULL row as 1', 'It is faster'], 0, ''),
    ),
    typealong('Inactive customers', '''
        ```
        name | city
        Mia | Dallas
        ```
    ''', ['sql.leftjoin'], [
        walk('Find customers with no orders', '', '', 'SELECT c.name, c.city\nFROM customers c\nLEFT JOIN orders o ON o.customer_id = c.id\nWHERE o.id IS NULL;', '', [out('inactive', 'name | city\nMia | Dallas')]),
    ], start=sql_start(SHOP)),
    assignment('Spend with zeros', '''
        Select each customer's `name` and total spend as `COALESCE(SUM(o.amount), 0) AS spent`, ordered by customer id.
    ''', ['Shows all four customers, Mia with 0'],
        SHOP + 'SELECT c.name, COALESCE(SUM(o.amount), 0) AS spent FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id ORDER BY c.id;', ['sql.leftjoin'],
        [out('Shows all four customers, Mia with 0', 'name | spent\nAva | 2050\nSam | 2500\nLeo | 90\nMia | 0')], ['LEFT JOIN + COALESCE.'], start=sql_start(SHOP)),
], [('How do you find rows with no match?', 'LEFT JOIN, then WHERE right.id IS NULL.')])

lesson(3, 'Self and cross joins', 15, ['sql.selfjoin'], [
    teach('Joining a table to itself', '''
        A **self join** relates rows of one table: employees and their managers, cars from the same make. Use two aliases:

        ```sql
        SELECT a.name, b.name FROM cars a JOIN cars b ON a.make = b.make AND a.id < b.id;
        ```

        A **cross join** pairs every row with every row (n × m rows): useful for generating combinations, dangerous by accident.
    '''),
    sread('Same-make pairs', [
        line(CARS.strip(), 'The sample cars table.'),
        line('SELECT a.name AS car, b.name AS rival FROM cars a JOIN cars b ON a.make = b.make AND a.id < b.id ORDER BY a.id, b.id;', '`a.id < b.id` avoids pairing a car with itself or listing pairs twice.', ('How many pairs?', ['4', '6'], 0, '3 Mazda pairs + 1 Toyota pair.')),
    ], output='car | rival\nRX-7 FC | RX-7 FD\nRX-7 FC | Miata\nRX-7 FD | Miata\nAE86 | Supra'),
    teach('Cross joins', '''
        Every tyre with every wheel size: `SELECT * FROM tyres CROSS JOIN sizes`.
    '''),
    sread('All combinations', [
        line("CREATE TABLE colors (c TEXT); INSERT INTO colors VALUES ('red'), ('white');", ''),
        line("CREATE TABLE wheels (w TEXT); INSERT INTO wheels VALUES ('15in'), ('17in');", ''),
        line('SELECT c, w FROM colors CROSS JOIN wheels ORDER BY c, w;', '', ('How many combos?', ['4', '2'], 0, '')),
    ], output='c | w\nred | 15in\nred | 17in\nwhite | 15in\nwhite | 17in'),
    quiz(
        ('Why two aliases in a self join?', ['To refer to the table twice', 'For speed'], 0, ''),
        ('Rows from a cross join of 3 and 4 rows?', ['12', '7'], 0, ''),
    ),
    typealong('Mentors', '''
        ```
        mechanic | mentor
        Leo | Ava
        Mia | Ava
        Sam | Leo
        ```
    ''', ['sql.selfjoin'], [
        walk('Staff with a mentor_id pointing at another staff row', '', '', "CREATE TABLE staff (id INTEGER PRIMARY KEY, name TEXT, mentor_id INTEGER REFERENCES staff(id));\nINSERT INTO staff (name, mentor_id) VALUES ('Ava', NULL), ('Leo', 1), ('Mia', 1), ('Sam', 2);", '', [pattern('staff', r'REFERENCES\s+staff\(id\)', 'Reference the same table.')]),
        walk('Join staff to itself to show each mentor', '', '', 'SELECT s.name AS mechanic, m.name AS mentor\nFROM staff s\nJOIN staff m ON m.id = s.mentor_id\nORDER BY s.name;', '', [out('mentors', 'mechanic | mentor\nLeo | Ava\nMia | Ava\nSam | Leo')]),
    ]),
    assignment('More powerful rivals', '''
        For each car, list cars of the **same make** with more hp: columns `car`, `stronger`, ordered by car then stronger.
    ''', ['Shows the four stronger-rival pairs'],
        CARS + 'SELECT a.name AS car, b.name AS stronger FROM cars a JOIN cars b ON a.make = b.make AND b.hp > a.hp ORDER BY a.name, b.name;', ['sql.selfjoin'],
        [out('Shows the four stronger-rival pairs', 'car | stronger\nAE86 | Supra\nMiata | RX-7 FC\nMiata | RX-7 FD\nRX-7 FC | RX-7 FD')], ['Self join on make with b.hp > a.hp.'], start=sql_start(CARS)),
], [('What is a self join?', 'Joining a table to itself with two aliases.')])
