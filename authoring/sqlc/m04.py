# SQL Module 4: aggregation.
MOD[0] = 'sql-m04'

CONCEPTS.update({
    'sql.aggregates': 'COUNT, SUM, AVG, MIN, MAX',
    'sql.groupby': 'GROUP BY',
    'sql.having': 'HAVING vs WHERE',
})

SETUP = line(CARS.strip(), 'The sample `cars` table.')

lesson(1, 'Aggregate functions', 12, ['sql.aggregates'], [
    teach('Many rows, one answer', '''
        Aggregates collapse rows into a single value:

        ```sql
        SELECT COUNT(*), AVG(hp), MIN(price), MAX(price), SUM(price) FROM cars;
        ```

        They ignore NULLs (except `COUNT(*)`). `COUNT(DISTINCT make)` counts different values.
    '''),
    sread('Fleet stats', [
        SETUP,
        line('SELECT COUNT(*) AS cars, COUNT(DISTINCT make) AS makes, MAX(hp) AS top_hp, SUM(price) AS total FROM cars;', '', ('How many makes?', ['3', '6'], 0, '')),
    ], output='cars | makes | top_hp | total\n6 | 3 | 320 | 182000'),
    teach('Averages and rounding', '''
        `AVG` returns a decimal; wrap it in `round(…, 1)` for display.
    '''),
    sread('Average power', [
        SETUP,
        line('SELECT round(AVG(hp), 1) AS avg_hp FROM cars;', '', ('About what?', ['204', '320'], 0, '')),
    ], output='avg_hp\n204'),
    quiz(
        ('Do aggregates count NULLs?', ['No, except COUNT(*)', 'Yes'], 0, ''),
        ('How do you count different makes?', ['`COUNT(DISTINCT make)`', '`COUNT(make)`'], 0, ''),
    ),
    typealong('Mazda summary', '''
        ```
        mazdas | cheapest | priciest
        3 | 9000 | 45000
        ```
    ''', ['sql.aggregates', 'sql.where'], [
        walk('Count Mazdas and show their price range', '', '', "SELECT COUNT(*) AS mazdas, MIN(price) AS cheapest, MAX(price) AS priciest\nFROM cars\nWHERE make = 'Mazda';", '', [out('mazda', 'mazdas | cheapest | priciest\n3 | 9000 | 45000')]),
    ], start=sql_start(CARS)),
    assignment('Total power', '''
        Select the sum of `hp` for cars built before 1991 as `total_hp`.
    ''', ['Shows `total_hp` = 444'],
        CARS + 'SELECT SUM(hp) AS total_hp FROM cars WHERE year < 1991;', ['sql.aggregates'],
        [out('Shows `total_hp` = 444', 'total_hp\n444')], ['SUM with a WHERE.'], start=sql_start(CARS)),
], [('Name five aggregate functions.', 'COUNT, SUM, AVG, MIN, MAX.')])

lesson(2, 'GROUP BY', 15, ['sql.groupby'], [
    teach('One row per group', '''
        `GROUP BY make` splits rows into groups and runs the aggregates per group:

        ```sql
        SELECT make, COUNT(*), AVG(hp) FROM cars GROUP BY make;
        ```

        Every selected column must be either in GROUP BY or inside an aggregate.
    '''),
    sread('Per make', [
        SETUP,
        line('SELECT make, COUNT(*) AS n, MAX(hp) AS top FROM cars GROUP BY make ORDER BY n DESC, make;', '', ('How many Mazdas?', ['3', '2'], 0, '')),
    ], output='make | n | top\nMazda | 3 | 255\nToyota | 2 | 320\nNissan | 1 | 205'),
    teach('Grouping by an expression', '''
        Group by a computed value: decade, price band, month of an order date (`substr(date, 1, 7)`).
    '''),
    sread('By decade', [
        SETUP,
        line("SELECT ((year / 10) * 10) || 's' AS decade, COUNT(*) AS n FROM cars GROUP BY decade ORDER BY decade;", '', ('Cars from the 1990s?', ['4', '2'], 0, '')),
    ], output='decade | n\n1980s | 2\n1990s | 4'),
    quiz(
        ('What must a selected non-aggregate column be?', ['In GROUP BY', 'Unique'], 0, ''),
        ('How many rows does GROUP BY make return?', ['One per make', 'One per car'], 0, ''),
    ),
    typealong('Monthly sales', '''
        ```
        month | orders | revenue
        2026-11 | 3 | 3950
        2026-12 | 2 | 690
        ```
    ''', ['sql.groupby', 'sql.aggregates'], [
        walk('Group orders by month', '', '', 'SELECT substr(ordered_on, 1, 7) AS month, COUNT(*) AS orders, SUM(amount) AS revenue\nFROM orders\nGROUP BY month\nORDER BY month;', '', [out('monthly', 'month | orders | revenue\n2026-11 | 3 | 3950\n2026-12 | 2 | 690')]),
    ], start=sql_start(SHOP)),
    assignment('Average price per make', '''
        Select `make` and the average price as an integer (`CAST(AVG(price) AS INTEGER) AS avg_price`), ordered by make.
    ''', ['Shows three makes with average prices'],
        CARS + 'SELECT make, CAST(AVG(price) AS INTEGER) AS avg_price FROM cars GROUP BY make ORDER BY make;', ['sql.groupby'],
        [out('Shows three makes with average prices', 'make | avg_price\nMazda | 24000\nNissan | 15000\nToyota | 47500')], ['GROUP BY make.'], start=sql_start(CARS)),
], [('What does GROUP BY do?', 'Splits rows into groups so aggregates run per group.')])

lesson(3, 'HAVING', 12, ['sql.having'], [
    teach('Filtering groups', '''
        `WHERE` filters **rows** before grouping; `HAVING` filters **groups** after aggregating:

        ```sql
        SELECT make, COUNT(*) FROM cars
        WHERE year >= 1985
        GROUP BY make
        HAVING COUNT(*) >= 2;
        ```

        Order of clauses: SELECT … FROM … WHERE … GROUP BY … HAVING … ORDER BY … LIMIT.
    '''),
    sread('Makes with 2+ cars', [
        SETUP,
        line('SELECT make, COUNT(*) AS n FROM cars GROUP BY make HAVING COUNT(*) >= 2 ORDER BY make;', '', ('Is Nissan included?', ['No', 'Yes'], 0, 'Only one Nissan.')),
    ], output='make | n\nMazda | 3\nToyota | 2'),
    teach('Both together', '''
        Use WHERE for row-level conditions (cheaper, it shrinks the data first) and HAVING only for conditions on aggregates.
    '''),
    sread('WHERE then HAVING', [
        line(SHOP.strip(), 'Sample shop data: customers and orders.'),
        line('SELECT customer_id, SUM(amount) AS spent FROM orders WHERE amount > 100 GROUP BY customer_id HAVING SUM(amount) > 1000;', '', ('Who qualifies?', ['customers 1 and 2', 'only customer 3'], 0, '')),
    ], output='customer_id | spent\n1 | 2050\n2 | 2500'),
    quiz(
        ('WHERE vs HAVING?', ['WHERE filters rows, HAVING filters groups', 'They are the same'], 0, ''),
        ('Can WHERE use COUNT(*)?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Big spenders', '''
        ```
        customer_id | orders | spent
        1 | 3 | 2050
        ```
    ''', ['sql.having', 'sql.groupby'], [
        walk('Customers with more than one order', '', '', 'SELECT customer_id, COUNT(*) AS orders, SUM(amount) AS spent\nFROM orders\nGROUP BY customer_id\nHAVING COUNT(*) > 1;', '', [out('spenders', 'customer_id | orders | spent\n1 | 3 | 2050')]),
    ], start=sql_start(SHOP)),
    assignment('Powerful makes', '''
        Select makes whose maximum hp is over 250, with `MAX(hp) AS top`, ordered by make.
    ''', ['Shows Mazda 255 and Toyota 320'],
        CARS + 'SELECT make, MAX(hp) AS top FROM cars GROUP BY make HAVING MAX(hp) > 250 ORDER BY make;', ['sql.having'],
        [out('Shows Mazda 255 and Toyota 320', 'make | top\nMazda | 255\nToyota | 320')], ['HAVING MAX(hp) > 250.'], start=sql_start(CARS)),
], [('Order of SQL clauses?', 'SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.')])
