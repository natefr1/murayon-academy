# SQL Module 13: database security.
MOD[0] = 'sql-m13'

CONCEPTS.update({
    'sql.injection': 'SQL injection',
    'sql.params': 'parameterized queries',
    'sql.permissions': 'least privilege, roles and row-level access',
})

USERS = """CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, password_hash TEXT, is_admin INTEGER DEFAULT 0);
INSERT INTO users (name, password_hash, is_admin) VALUES ('ava', 'h1', 1), ('sam', 'h2', 0);
"""

lesson(1, 'SQL injection', 15, ['sql.injection'], [
    teach('Data becoming code', '''
        Building SQL by pasting user input into a string lets attackers rewrite the query:

        ```python
        q = "SELECT * FROM users WHERE name = '" + name + "'"
        # name = "x' OR '1'='1"  →  every user returned
        ```

        Injection has leaked millions of records. The fix is never "escape harder": it's **parameters** (next lesson).
    '''),
    sread('The injected query', [
        line(USERS.strip(), ''),
        line("SELECT name FROM users WHERE name = 'x' OR '1'='1';", "What the pasted input turns the query into.", ('How many users leak?', ['All of them', 'None'], 0, '')),
    ], output='name\nava\nsam'),
    teach('Comment tricks', '''
        `--` comments out the rest of a query: input `ava'--` can skip a password check entirely.
    '''),
    sread('Skipping the password', [
        line(USERS.strip(), ''),
        line("SELECT name FROM users WHERE name = 'ava'--' AND password_hash = 'wrong';", 'Everything after -- is ignored.', ('Is the password checked?', ['No', 'Yes'], 0, '')),
    ], output='name\nava'),
    quiz(
        ('Root cause of SQL injection?', ['Mixing user data into SQL text', 'Weak passwords'], 0, ''),
        ('Correct fix?', ['Parameterized queries', 'Removing quotes from input'], 0, ''),
    ),
    typealong('See the attack', '''
        ```
        name | is_admin
        ava | 1
        sam | 0
        ```
    ''', ['sql.injection'], [
        walk('The query an attacker produces from input `\' OR 1=1 --`', '', '', "SELECT name, is_admin FROM users WHERE name = '' OR 1=1 --';", '', [out('attack', 'name | is_admin\nava | 1\nsam | 0')]),
    ], start=sql_start(USERS)),
    assignment('Count the leak', '''
        Write the injected query `SELECT COUNT(*) AS leaked FROM users WHERE name = 'nobody' OR '1'='1';`.
    ''', ['Shows 2'],
        USERS + "SELECT COUNT(*) AS leaked FROM users WHERE name = 'nobody' OR '1'='1';", ['sql.injection'],
        [out('Shows 2', 'leaked\n2')], ["OR '1'='1' is always true."], start=sql_start(USERS)),
], [('What is SQL injection?', 'User input changing the structure of a SQL query.')])

lesson(2, 'Parameterized queries', 15, ['sql.params'], [
    teach('Send data separately', '''
        With parameters, the SQL text has placeholders and values travel separately, so they can never become code:

        ```python
        cur.execute("SELECT * FROM users WHERE name = ?", (name,))      # Python sqlite3
        ```
        ```js
        db.prepare("SELECT * FROM users WHERE name = ?").get(name)       // Node
        ```
        ```sql
        -- PostgreSQL: $1, $2 placeholders
        ```

        Table and column names can't be parameters: pick them from an allow-list.
    '''),
    sread('Input treated as a value', [
        line(USERS.strip(), ''),
        line("SELECT COUNT(*) AS n FROM users WHERE name = 'x'' OR ''1''=''1';", 'Equivalent of binding the attack string as a parameter: it\'s just a strange name.', ('Matches?', ['0', '2'], 0, '')),
    ], output='n\n0'),
    teach('Quoting literals', '''
        Inside a SQL string, a single quote is written twice: `'O''Brien'`. Drivers do this for you when you use parameters.
    '''),
    sread('Names with quotes', [
        line("CREATE TABLE people (name TEXT); INSERT INTO people VALUES ('O''Brien');", ''),
        line('SELECT name FROM people;', '', ('Stored name?', ["O'Brien", "O''Brien"], 0, '')),
    ], output="name\nO'Brien"),
    quiz(
        ('Can a table name be a parameter?', ['No: use an allow-list', 'Yes'], 0, ''),
        ('PostgreSQL placeholder style?', ['$1, $2', '?'], 0, ''),
    ),
    typealong('Safe lookup', '''
        ```
        n
        0
        n
        1
        ```
    ''', ['sql.params', 'sql.injection'], [
        walk('The attack string bound as a value matches nobody', '', '', "SELECT COUNT(*) AS n FROM users WHERE name = ''' OR 1=1 --';", 'The whole input is one string literal.', [out('safe', 'n\n0')]),
        walk('A real name still works', '', '', "SELECT COUNT(*) AS n FROM users WHERE name = 'sam';", '', [out('real', 'n\n0\n\nn\n1')]),
    ], start=sql_start(USERS)),
    assignment('Store a quote', '''
        Insert `It's tuned` into `notes(body TEXT)` with a doubled quote and select it.
    ''', ["Shows It's tuned"],
        "CREATE TABLE notes (body TEXT);\nINSERT INTO notes VALUES ('It''s tuned');\nSELECT body FROM notes;", ['sql.params'],
        [out("Shows It's tuned", "body\nIt's tuned")], ["'' inside a string is one quote."]),
], [('Why do parameters stop injection?', 'Values are sent separately from the SQL text and never parsed as code.')])

lesson(3, 'Least privilege', 15, ['sql.permissions'], [
    teach('Limit the blast radius', '''
        Even with parameters, assume something will go wrong:

        - apps connect as a **role** with only the rights they need (`GRANT SELECT, INSERT ON orders TO app;`), never as the superuser
        - read-only reporting users
        - **row-level security** in PostgreSQL limits rows per user (`CREATE POLICY … USING (owner = current_user)`)
        - store **password hashes** (bcrypt/argon2), never passwords
        - encrypt backups

        SQLite has no users; access is controlled by file permissions.
    '''),
    sread('Exposing only safe columns', [
        line(USERS.strip(), ''),
        line('CREATE VIEW public_users AS SELECT id, name FROM users;', 'Apps that only need names never see hashes.'),
        line("SELECT * FROM public_users;", '', ('Is password_hash visible?', ['No', 'Yes'], 0, '')),
    ], output='id | name\n1 | ava\n2 | sam'),
    teach('Row-level filtering', '''
        A view (or a PostgreSQL policy) can restrict rows to the current user's own data.
    '''),
    sread('Own rows only', [
        line(SHOP.strip(), 'Sample shop data.'),
        line("CREATE TABLE session (customer_id INTEGER); INSERT INTO session VALUES (2);", 'Pretend Sam is logged in.'),
        line('CREATE VIEW my_orders AS SELECT part, amount FROM orders WHERE customer_id = (SELECT customer_id FROM session);', ''),
        line('SELECT * FROM my_orders;', '', ('Whose orders?', ["Sam's", 'Everyone\'s'], 0, '')),
    ], output='part | amount\nturbo | 2500'),
    quiz(
        ('Should an app connect as the database superuser?', ['No', 'Yes'], 0, ''),
        ('How should passwords be stored?', ['As slow, salted hashes', 'Encrypted in a column'], 0, ''),
    ),
    typealong('Reporting view', '''
        ```
        city | customers
        Austin | 1
        Dallas | 1
        Houston | 2
        ```
    ''', ['sql.permissions', 'sql.views'], [
        walk('A view with aggregated data only (no names)', '', '', 'CREATE VIEW customers_by_city AS\nSELECT city, COUNT(*) AS customers FROM customers GROUP BY city;', '', [pattern('view', r'CREATE\s+VIEW\s+customers_by_city', 'Create the view.')]),
        walk('Query it as the reporting user would', '', '', 'SELECT * FROM customers_by_city ORDER BY city;', '', [out('report', 'city | customers\nAustin | 1\nDallas | 1\nHouston | 2')]),
    ], start=sql_start(SHOP)),
    assignment('Admins only', '''
        Create a view `admins` of user names where `is_admin = 1` and select from it.
    ''', ['Shows ava'],
        USERS + 'CREATE VIEW admins AS SELECT name FROM users WHERE is_admin = 1;\nSELECT * FROM admins;', ['sql.permissions'],
        [out('Shows ava', 'name\nava')], ['Filter in the view.'], start=sql_start(USERS)),
], [('What is least privilege?', 'Giving each user or app only the access it needs.')])
