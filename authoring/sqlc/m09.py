# SQL Module 9: transactions.
MOD[0] = 'sql-m09'

CONCEPTS.update({
    'sql.transactions': 'BEGIN, COMMIT, ROLLBACK',
    'sql.acid': 'ACID and isolation levels',
    'sql.savepoints': 'savepoints and optimistic locking',
})

ACCOUNTS = """CREATE TABLE accounts (id INTEGER PRIMARY KEY, owner TEXT, balance INTEGER CHECK (balance >= 0));
INSERT INTO accounts (owner, balance) VALUES ('Ava', 500), ('Sam', 100);
"""

lesson(1, 'All or nothing', 15, ['sql.transactions'], [
    teach('Transactions', '''
        A **transaction** groups statements so they all happen or none do:

        ```sql
        BEGIN;
        UPDATE accounts SET balance = balance - 200 WHERE owner = 'Ava';
        UPDATE accounts SET balance = balance + 200 WHERE owner = 'Sam';
        COMMIT;
        ```

        `ROLLBACK` undoes everything since BEGIN. Without a transaction, a crash between the two updates would make money vanish.
    '''),
    sread('Commit', [
        line(ACCOUNTS.strip(), ''),
        line("BEGIN; UPDATE accounts SET balance = balance - 200 WHERE owner = 'Ava'; UPDATE accounts SET balance = balance + 200 WHERE owner = 'Sam'; COMMIT;", ''),
        line('SELECT owner, balance FROM accounts;', '', ('Total money?', ['600, unchanged', '800'], 0, '')),
    ], output='owner | balance\nAva | 300\nSam | 300'),
    teach('Rollback', '''
        If something goes wrong partway, roll back and nothing is half-done.
    '''),
    sread('Rollback', [
        line(ACCOUNTS.strip(), ''),
        line("BEGIN; UPDATE accounts SET balance = 0 WHERE owner = 'Ava'; ROLLBACK;", 'Changed our mind.'),
        line("SELECT balance FROM accounts WHERE owner = 'Ava';", '', ('Balance?', ['500', '0'], 0, '')),
    ], output='balance\n500'),
    quiz(
        ('What does ROLLBACK do?', ['Undoes changes since BEGIN', 'Deletes the table'], 0, ''),
        ('Why wrap a transfer in a transaction?', ['So both updates happen or neither does', 'For speed only'], 0, ''),
    ),
    typealong('Safe transfer', '''
        ```
        owner | balance
        Ava | 350
        Sam | 250
        ```
    ''', ['sql.transactions'], [
        walk('Transfer 150 from Ava to Sam inside a transaction, then show balances', '', '', "BEGIN;\nUPDATE accounts SET balance = balance - 150 WHERE owner = 'Ava';\nUPDATE accounts SET balance = balance + 150 WHERE owner = 'Sam';\nCOMMIT;\nSELECT owner, balance FROM accounts;", '', [out('transfer', 'owner | balance\nAva | 350\nSam | 250')]),
    ], start=sql_start(ACCOUNTS)),
    assignment('Abort', '''
        Begin a transaction, give Sam 1000, roll back, and show Sam's balance.
    ''', ['Shows 100'],
        ACCOUNTS + "BEGIN;\nUPDATE accounts SET balance = balance + 1000 WHERE owner = 'Sam';\nROLLBACK;\nSELECT balance FROM accounts WHERE owner = 'Sam';", ['sql.transactions'],
        [out('Shows 100', 'balance\n100')], ['ROLLBACK undoes it.'], start=sql_start(ACCOUNTS)),
], [('What is a transaction?', 'A group of statements that succeed or fail together.')])

lesson(2, 'ACID and isolation', 15, ['sql.acid'], [
    teach('Four guarantees', '''
        - **Atomicity**: all or nothing
        - **Consistency**: constraints always hold
        - **Isolation**: concurrent transactions don't see each other's half-done work
        - **Durability**: committed data survives crashes

        Isolation levels trade safety for speed: READ COMMITTED (Postgres default), REPEATABLE READ, SERIALIZABLE (SQLite's behaviour). Weaker levels allow anomalies like **lost updates** and **non-repeatable reads**.
    '''),
    sread('Consistency via constraints', [
        line(ACCOUNTS.strip(), 'balance has CHECK (balance >= 0).'),
        line("UPDATE accounts SET balance = balance - 50 WHERE owner = 'Sam';", 'Allowed: 100 → 50.'),
        line("SELECT balance FROM accounts WHERE owner = 'Sam';", '', ('Would withdrawing 500 succeed?', ['No: the CHECK fails', 'Yes'], 0, '')),
    ], output='balance\n50'),
    teach('Lost updates', '''
        Two clerks read stock = 5, both sell one and write 4: one sale vanished. Fix with an atomic update (`SET stock = stock - 1`) or locking.
    '''),
    sread('Atomic decrement', [
        line("CREATE TABLE stock (sku TEXT PRIMARY KEY, qty INTEGER); INSERT INTO stock VALUES ('SEAL', 5);", ''),
        line("UPDATE stock SET qty = qty - 1 WHERE sku = 'SEAL'; UPDATE stock SET qty = qty - 1 WHERE sku = 'SEAL';", 'Two sales, each relative to the current value.'),
        line('SELECT qty FROM stock;', '', ('Quantity?', ['3', '4'], 0, '')),
    ], output='qty\n3'),
    quiz(
        ('Which ACID letter means committed data survives crashes?', ['D', 'I'], 0, ''),
        ('How do you avoid a lost update on a counter?', ['`SET x = x - 1` in one statement', 'Read then write separately'], 0, ''),
    ),
    typealong('Oversell guard', '''
        ```
        sku | qty
        SEAL | 0
        ```
    ''', ['sql.acid', 'sql.transactions'], [
        walk('Stock with a non-negative check', '', '', "CREATE TABLE stock (sku TEXT PRIMARY KEY, qty INTEGER CHECK (qty >= 0));\nINSERT INTO stock VALUES ('SEAL', 2);", '', [pattern('check', r'CHECK\s*\(qty\s*>=\s*0\)', 'Add the check.')]),
        walk('Sell only while stock remains (the WHERE guards it), three attempts', '', '', "UPDATE stock SET qty = qty - 1 WHERE sku = 'SEAL' AND qty > 0;\nUPDATE stock SET qty = qty - 1 WHERE sku = 'SEAL' AND qty > 0;\nUPDATE stock SET qty = qty - 1 WHERE sku = 'SEAL' AND qty > 0;\nSELECT * FROM stock;", 'The third update matches no rows instead of overselling.', [out('guard', 'sku | qty\nSEAL | 0')]),
    ]),
    assignment('Changes count', '''
        Create `t(x)` with rows 1, 2, 3, run `UPDATE t SET x = x * 10 WHERE x > 1`, and select `changes() AS changed`.
    ''', ['Shows 2'],
        'CREATE TABLE t (x INTEGER);\nINSERT INTO t VALUES (1), (2), (3);\nUPDATE t SET x = x * 10 WHERE x > 1;\nSELECT changes() AS changed;', ['sql.acid'],
        [out('Shows 2', 'changed\n2')], ['changes() reports rows affected by the last statement.']),
], [('What does the I in ACID guarantee?', 'Concurrent transactions don\'t see each other\'s partial work.')])

lesson(3, 'Savepoints and versions', 15, ['sql.savepoints'], [
    teach('Partial rollback', '''
        A **savepoint** marks a point inside a transaction you can roll back to without abandoning everything:

        ```sql
        BEGIN;
        INSERT …;
        SAVEPOINT step2;
        INSERT …;                -- goes wrong
        ROLLBACK TO step2;       -- keep the first insert
        COMMIT;
        ```
    '''),
    sread('Keep the good part', [
        line('CREATE TABLE log (msg TEXT);', ''),
        line("BEGIN; INSERT INTO log VALUES ('import started'); SAVEPOINT rows; INSERT INTO log VALUES ('bad row'); ROLLBACK TO rows; COMMIT;", ''),
        line('SELECT msg FROM log;', '', ('What survives?', ['import started', 'both rows'], 0, '')),
    ], output='msg\nimport started'),
    teach('Optimistic locking', '''
        Web apps can't hold locks while a user edits a form. Instead store a `version`; save with `WHERE id = ? AND version = ?` and bump it. If zero rows change, someone else saved first.
    '''),
    sread('Version check', [
        line("CREATE TABLE docs (id INTEGER PRIMARY KEY, body TEXT, version INTEGER); INSERT INTO docs VALUES (1, 'v1', 1);", ''),
        line("UPDATE docs SET body = 'Ava edit', version = version + 1 WHERE id = 1 AND version = 1;", 'Ava saves first.'),
        line("UPDATE docs SET body = 'Sam edit', version = version + 1 WHERE id = 1 AND version = 1;", 'Sam read version 1 too: no match now.'),
        line('SELECT body, version FROM docs;', '', ('Whose edit won?', ['Ava', 'Sam'], 0, '')),
    ], output='body | version\nAva edit | 2'),
    quiz(
        ('What does ROLLBACK TO savepoint do?', ['Undoes work since the savepoint only', 'Ends the transaction'], 0, ''),
        ('How does optimistic locking detect a conflict?', ['The versioned UPDATE changes zero rows', 'A lock times out'], 0, ''),
    ),
    typealong('Batch import with savepoints', '''
        ```
        part
        intake
        exhaust
        ```
    ''', ['sql.savepoints', 'sql.transactions'], [
        walk('A table that rejects empty part names', '', '', "CREATE TABLE parts (part TEXT CHECK (length(part) > 0));", '', [pattern('table', r'CREATE\s+TABLE\s+parts', 'Create parts.')]),
        walk('Import three rows, rolling back only the bad one', '', '', "BEGIN;\nINSERT INTO parts VALUES ('intake');\nSAVEPOINT r2;\nINSERT INTO parts VALUES ('rotor-temp');\nROLLBACK TO r2;\nINSERT INTO parts VALUES ('exhaust');\nCOMMIT;\nSELECT part FROM parts;", 'Pretend the second row failed validation in the app.', [out('import', 'part\nintake\nexhaust')]),
    ]),
    assignment('Stale write', '''
        With `docs(id, body, version)` holding `(1, 'draft', 3)`, attempt an update `WHERE id = 1 AND version = 2` and select `changes() AS saved`.
    ''', ['Shows 0'],
        "CREATE TABLE docs (id INTEGER PRIMARY KEY, body TEXT, version INTEGER);\nINSERT INTO docs VALUES (1, 'draft', 3);\nUPDATE docs SET body = 'old', version = version + 1 WHERE id = 1 AND version = 2;\nSELECT changes() AS saved;", ['sql.savepoints'],
        [out('Shows 0', 'saved\n0')], ['The stale version matches nothing.']),
], [('What is optimistic locking?', 'Detecting conflicting edits with a version column instead of holding locks.')])
