# Python Module 14: backend development. Executed inside v2_python.py.
MOD[0] = 'py-m14'
FAPI = ('fastapi', 'httpx')

CONCEPTS.update({
    'py.fastapi': 'FastAPI apps and routes',
    'py.fastapi-params': 'path and query parameters',
    'py.pydantic': 'request bodies with Pydantic models',
    'py.http-errors': 'status codes and HTTPException',
    'py.sqlite': 'SQLite databases with sqlite3',
    'py.api-db': 'an API backed by a database',
    'py.auth': 'authentication: API keys and password hashing',
})

TC = 'from fastapi.testclient import TestClient\nclient = TestClient(app)'

# ---------------------------------------------------------------- 1
lesson(1, 'Your first API', 15, ['py.fastapi'], [
    teach('What a backend is', '''
        A **backend** is a program on a server that apps talk to over HTTP. A **REST API** organises it as **routes**: a method plus a path, like `GET /laps`.

        **FastAPI** is a modern Python framework for building them:

        ```python
        from fastapi import FastAPI
        app = FastAPI()

        @app.get("/")
        def home():
            return {"status": "ok"}
        ```

        Returned dictionaries are sent as JSON automatically.
    '''),
    read('Testing without a server', [
        line('from fastapi import FastAPI', ''),
        line('app = FastAPI()', 'The application.'),
        line('@app.get("/")', 'Route decorator: GET requests to / call the function below.'),
        line('def home():', ''),
        line('    return {"status": "ok"}', ''),
        line('from fastapi.testclient import TestClient', 'Sends requests to the app directly, no network needed.'),
        line('client = TestClient(app)', ''),
        line('r = client.get("/")', ''),
        line('print(r.status_code, r.json())', '', ('What does this show?', ["`200 {'status': 'ok'}`", '`404`'], 0, '')),
    ], output="200 {'status': 'ok'}"),
    teach('Running it for real', '''
        To serve the API on your machine, save it as `main.py` and run (after `pip install "fastapi[standard]"`):

        ```bash
        fastapi dev main.py
        ```

        Then open `http://127.0.0.1:8000/docs`: FastAPI generates interactive documentation from your code. In these lessons, `TestClient` lets the checker call your routes directly.
    '''),
    read('Two routes', [
        line('from fastapi import FastAPI', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('app = FastAPI()', ''),
        line('@app.get("/health")', ''),
        line('def health():', ''),
        line('    return {"ok": True}', ''),
        line('@app.get("/version")', ''),
        line('def version():', ''),
        line('    return {"version": "0.1.0"}', ''),
        line('print(TestClient(app).get("/version").json()["version"])', '', ('What does this show?', ['`0.1.0`', '`True`'], 0, '')),
    ], output='0.1.0'),
    quiz(
        ('What does `@app.get("/laps")` do?', ['Downloads laps', 'Makes the function below handle GET /laps'], 1, ''),
        ('What is TestClient for?', ['Production traffic', 'Calling routes in tests without a running server'], 1, ''),
    ),
    typealong('Garage API', '''
        We'll build an API with a home route and a cars route, and call both:

        ```
        200 {'app': 'garage'}
        ['RX-7', 'S13']
        ```
    ''', ['py.fastapi', 'py.decorator', 'py.from-import', 'py.def', 'py.return', 'py.dict', 'py.list', 'py.print', 'py.string'], [
        bwalk('Import `FastAPI`, create `app`', '', '', 'from fastapi import FastAPI\napp = FastAPI()', '', [probe('app', 'type(app).__name__', "'FastAPI'", 'Create `app = FastAPI()`.')]),
        bwalk('Add `GET /` returning `{"app": "garage"}`', '', '', '@app.get("/")\ndef home():\n    return {"app": "garage"}', '',
              [pattern('route', r'@app\.get\(\s*"/"\s*\)\s*\ndef\s+\w+\(\s*\)\s*:\s*\n\s+return\s+\{\s*"app"\s*:\s*"garage"\s*\}', 'Add the route.')]),
        bwalk('Add `GET /cars` returning `["RX-7", "S13"]`', '', '', '@app.get("/cars")\ndef cars():\n    return ["RX-7", "S13"]', '',
              [pattern('cars', r'@app\.get\(\s*"/cars"\s*\)', 'Add the /cars route.')]),
        bwalk('Make a `TestClient`; show `/`\'s status and JSON, then `/cars`\'s JSON', '', '',
              TC + '\nr = client.get("/")\nprint(r.status_code, r.json())\nprint(client.get("/cars").json())', '', [out('calls', "200 {'app': 'garage'}\n['RX-7', 'S13']")]),
    ]),
    assignment('Status API', '''
        Build a FastAPI `app` with `GET /status` returning `{"online": True}`. Using `TestClient`, show the status code and JSON.
    ''', ["Shows `200 {'online': True}`", 'Defines a GET /status route'],
        'from fastapi import FastAPI\napp = FastAPI()\n@app.get("/status")\ndef status():\n    return {"online": True}\n' + TC + '\nr = client.get("/status")\nprint(r.status_code, r.json())',
        ['py.fastapi', 'py.decorator', 'py.from-import', 'py.def', 'py.return', 'py.dict', 'py.print'],
        [out("Shows `200 {'online': True}`", "200 {'online': True}"), pattern('Defines a GET /status route', r'@app\.get\(\s*"/status"\s*\)', 'Add `@app.get("/status")`.')],
        ['Same shape as the garage API.']),
], [('What is a route?', 'A method + path handled by a function, e.g. GET /laps.')], FAPI)

# ---------------------------------------------------------------- 2
lesson(2, 'Path and query parameters', 15, ['py.fastapi-params'], [
    teach('Values in the path', '''
        Put `{name}` in the path and a matching **function parameter**; FastAPI fills it in:

        ```python
        @app.get("/drivers/{driver_id}")
        def driver(driver_id: int):
            return {"id": driver_id}
        ```

        The type hint matters: FastAPI converts `"7"` to `7`, and answers **422** automatically if it can't.
    '''),
    read('A path parameter', [
        line('from fastapi import FastAPI', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('app = FastAPI()', ''),
        line('@app.get("/laps/{n}")', ''),
        line('def lap(n: int):', 'Converted to int.'),
        line('    return {"lap": n, "next": n + 1}', ''),
        line('client = TestClient(app)', ''),
        line('print(client.get("/laps/4").json())', ''),
        line('print(client.get("/laps/four").status_code)', 'Not a number.', ('What does this show?', ['`200`', '`422`'], 1, 'Validation error, for free.')),
    ], output="{'lap': 4, 'next': 5}\n422"),
    teach('Query parameters', '''
        Function parameters **not** in the path become **query parameters**: `/search?q=turbo&limit=5`.

        ```python
        @app.get("/search")
        def search(q: str, limit: int = 10):
            ...
        ```

        A default value makes it optional.
    '''),
    read('Optional query', [
        line('from fastapi import FastAPI', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('app = FastAPI()', ''),
        line('@app.get("/parts")', ''),
        line('def parts(max_price: int = 1000):', ''),
        line('    return [p for p, c in [("turbo", 900), ("seat", 300)] if c <= max_price]', ''),
        line('client = TestClient(app)', ''),
        line('print(client.get("/parts").json())', 'Default 1000.'),
        line('print(client.get("/parts?max_price=500").json())', '', ('What does this show?', ["`['seat']`", "`['turbo', 'seat']`"], 0, '')),
    ], output="['turbo', 'seat']\n['seat']"),
    quiz(
        ('In `/drivers/{id}`, how does the function receive `id`?', ['A global variable', 'A parameter with the same name'], 1, ''),
        ('What status does FastAPI return when a parameter has the wrong type?', ['500', '422'], 1, ''),
    ),
    typealong('Lap lookup API', '''
        We'll serve laps by driver name (path) with an optional limit (query):

        ```
        [58, 60]
        [58]
        404
        ```
    ''', ['py.fastapi-params', 'py.fastapi', 'py.hints', 'py.default', 'py.slice', 'py.dict', 'py.def', 'py.return', 'py.print', 'py.string'], [
        bwalk('Create `app`; store `LAPS = {"ava": [58, 60, 61], "sam": [57, 59]}`', '', '',
              'from fastapi import FastAPI\napp = FastAPI()\nLAPS = {"ava": [58, 60, 61], "sam": [57, 59]}', '', [probe('laps', 'LAPS["sam"]', '[57, 59]', 'Set up `app` and `LAPS`.')]),
        bwalk('Add `GET /laps/{driver}` with `limit: int = 2`, returning the first `limit` laps', '', '',
              '@app.get("/laps/{driver}")\ndef laps(driver: str, limit: int = 2):\n    return LAPS[driver][:limit]', '',
              [pattern('route', r'@app\.get\(\s*"/laps/\{driver\}"\s*\)\s*\ndef\s+\w+\(\s*driver\s*:\s*str\s*,\s*limit\s*:\s*int\s*=\s*2\s*\)', 'Add the route with both parameters.')]),
        bwalk('With a TestClient, show `/laps/ava`, then `/laps/ava?limit=1`', '', '', TC + '\nprint(client.get("/laps/ava").json())\nprint(client.get("/laps/ava?limit=1").json())', '',
              [out('two calls', '[58, 60]\n[58]')]),
        bwalk('Show the status code for an unknown route, `/nope`', 'Unknown paths get 404 automatically.', '', 'print(client.get("/nope").status_code)', '',
              [out('three', '[58, 60]\n[58]\n404')]),
    ]),
    assignment('Square API', '''
        Build `GET /square/{n}` (with `n: int`) returning `{"result": n * n}`. Using `TestClient`, show the JSON for `/square/9` and the status code for `/square/nine`.
    ''', ["Shows `{'result': 81}` then `422`"],
        'from fastapi import FastAPI\napp = FastAPI()\n@app.get("/square/{n}")\ndef square(n: int):\n    return {"result": n * n}\n' + TC + '\nprint(client.get("/square/9").json())\nprint(client.get("/square/nine").status_code)',
        ['py.fastapi-params', 'py.fastapi', 'py.hints', 'py.dict', 'py.def', 'py.return', 'py.print'],
        [out("Shows `{'result': 81}` then `422`", "{'result': 81}\n422")],
        ['`{n}` in the path and `n: int` in the function.']),
], [('Path vs query parameter?', 'Path: part of the URL path ({id}). Query: after ? (name=value).')], FAPI)

# ---------------------------------------------------------------- 3
lesson(3, 'Request bodies with Pydantic', 15, ['py.pydantic'], [
    teach('Validated JSON input', '''
        For `POST` requests, describe the expected JSON body with a **Pydantic model**:

        ```python
        from pydantic import BaseModel

        class Lap(BaseModel):
            driver: str
            seconds: float
        ```

        A route parameter typed `lap: Lap` receives the body, already validated: missing or wrong fields get an automatic 422.
    '''),
    read('Posting a lap', [
        line('from fastapi import FastAPI', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('from pydantic import BaseModel', ''),
        line('class Lap(BaseModel):', 'Looks like a dataclass.'),
        line('    driver: str', ''),
        line('    seconds: float', ''),
        line('app = FastAPI()', ''),
        line('@app.post("/laps")', 'POST, not GET.'),
        line('def add(lap: Lap):', 'The JSON body becomes a Lap object.'),
        line('    return {"saved": lap.driver}', ''),
        line('client = TestClient(app)', ''),
        line('print(client.post("/laps", json={"driver": "Ava", "seconds": 58.2}).json())', '`json=` sends a JSON body.'),
        line('print(client.post("/laps", json={"driver": "Ava"}).status_code)', 'Missing seconds.', ('What does this show?', ['`200`', '`422`'], 1, '')),
    ], output="{'saved': 'Ava'}\n422"),
    teach('Models in responses', '''
        Models can be **returned** too; FastAPI turns them into JSON. `model.model_dump()` gives a plain dict.

        Optional fields get defaults: `notes: str = ""`. Using the same model for input and output keeps your API's shape consistent and documented.
    '''),
    read('Returning a model', [
        line('from pydantic import BaseModel', ''),
        line('class Part(BaseModel):', ''),
        line('    name: str', ''),
        line('    price: int', ''),
        line('    notes: str = ""', 'Optional, defaults to empty.'),
        line('p = Part(name="seat", price=300)', ''),
        line('print(p.model_dump())', '', ('What does this show?', ["`{'name': 'seat', 'price': 300, 'notes': ''}`", "`Part(name='seat')`"], 0, '')),
    ], output="{'name': 'seat', 'price': 300, 'notes': ''}"),
    quiz(
        ('What happens if a POST body is missing a required field?', ['The route crashes', 'FastAPI replies 422 automatically'], 1, ''),
        ('How does the TestClient send a JSON body?', ['`body=`', '`json=`'], 1, ''),
    ),
    typealong('Parts API', '''
        We'll accept new parts by POST, store them in a list, and list them:

        ```
        201
        [{'name': 'turbo', 'price': 900}]
        ```
    ''', ['py.pydantic', 'py.fastapi', 'py.class', 'py.hints', 'py.append', 'py.list', 'py.def', 'py.return', 'py.print', 'py.string'], [
        bwalk('Import `FastAPI` and `BaseModel`; define `class Part(BaseModel)` with `name: str` and `price: int`; create `app` and `PARTS = []`', '', '',
              'from fastapi import FastAPI\nfrom pydantic import BaseModel\nclass Part(BaseModel):\n    name: str\n    price: int\napp = FastAPI()\nPARTS = []', '',
              [probe('model', 'Part(name="a", price=1).price', '1', 'Define the model, app and list.')]),
        bwalk('Add `POST /parts` (with `status_code=201`) that appends `part.model_dump()` to `PARTS` and returns `part`', '201 means "created".', '`@app.post("/parts", status_code=201)`',
              '@app.post("/parts", status_code=201)\ndef add_part(part: Part):\n    PARTS.append(part.model_dump())\n    return part', '',
              [pattern('post', r'@app\.post\(\s*"/parts"\s*,\s*status_code\s*=\s*201\s*\)', 'Add the POST route with status 201.')]),
        bwalk('Add `GET /parts` returning `PARTS`', '', '', '@app.get("/parts")\ndef list_parts():\n    return PARTS', '', [pattern('get', r'@app\.get\(\s*"/parts"\s*\)', 'Add the GET route.')]),
        bwalk('POST `{"name": "turbo", "price": 900}` and show the status; then show GET `/parts` JSON', '', '',
              TC + '\nprint(client.post("/parts", json={"name": "turbo", "price": 900}).status_code)\nprint(client.get("/parts").json())', '',
              [out('created and listed', "201\n[{'name': 'turbo', 'price': 900}]")]),
    ]),
    assignment('Driver signup', '''
        Define `class Driver(BaseModel)` with `name: str` and `number: int`. Add `POST /drivers` returning `{"welcome": driver.name}`. Using TestClient, show the JSON for posting `{"name": "Sam", "number": 12}`, then the status code for posting `{"name": "Sam"}`.
    ''', ["Shows `{'welcome': 'Sam'}` then `422`"],
        'from fastapi import FastAPI\nfrom pydantic import BaseModel\nclass Driver(BaseModel):\n    name: str\n    number: int\napp = FastAPI()\n@app.post("/drivers")\ndef signup(driver: Driver):\n    return {"welcome": driver.name}\n' + TC + '\nprint(client.post("/drivers", json={"name": "Sam", "number": 12}).json())\nprint(client.post("/drivers", json={"name": "Sam"}).status_code)',
        ['py.pydantic', 'py.fastapi', 'py.class', 'py.hints', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out("Shows `{'welcome': 'Sam'}` then `422`", "{'welcome': 'Sam'}\n422")],
        ['The parameter `driver: Driver` receives the body.']),
], [('What does a Pydantic model give an API?', 'Automatic validation of JSON bodies (422 on bad input).')], FAPI)

# ---------------------------------------------------------------- 4
lesson(4, 'Errors and status codes', 12, ['py.http-errors'], [
    teach('Saying "no" properly', '''
        Good APIs answer with the right **status code**:

        | Code | Meaning |
        |---|---|
        | 200 / 201 | OK / created |
        | 400 | bad request |
        | 401 / 403 | not logged in / not allowed |
        | 404 | not found |
        | 500 | server bug |

        In FastAPI, `raise HTTPException(status_code=404, detail="...")` sends an error response.
    '''),
    read('A 404 with detail', [
        line('from fastapi import FastAPI, HTTPException', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('app = FastAPI()', ''),
        line('CARS = {"rx7": "Mazda RX-7"}', ''),
        line('@app.get("/cars/{key}")', ''),
        line('def car(key: str):', ''),
        line('    if key not in CARS:', ''),
        line('        raise HTTPException(status_code=404, detail="car not found")', ''),
        line('    return {"name": CARS[key]}', ''),
        line('r = TestClient(app).get("/cars/civic")', ''),
        line('print(r.status_code, r.json())', '', ('What does this show?', ["`404 {'detail': 'car not found'}`", '`500`'], 0, '')),
    ], output="404 {'detail': 'car not found'}"),
    teach('400 for business rules', '''
        Pydantic catches **shape** problems (422). Your own rules, like "price must be positive" or "lap can't be under 30 s", should raise **400** with a clear `detail` message.

        The client can then show that message to the user.
    '''),
    read('A rule check', [
        line('from fastapi import FastAPI, HTTPException', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('app = FastAPI()', ''),
        line('@app.get("/fuel/{laps}")', ''),
        line('def fuel(laps: int):', ''),
        line('    if laps <= 0:', ''),
        line('        raise HTTPException(status_code=400, detail="laps must be positive")', ''),
        line('    return {"litres": laps * 3}', ''),
        line('print(TestClient(app).get("/fuel/0").status_code)', '', ('What does this show?', ['`400`', '`422`'], 0, '')),
    ], output='400'),
    quiz(
        ('Which status means "not found"?', ['400', '404'], 1, ''),
        ('How do you send an error from a FastAPI route?', ['`return 404`', '`raise HTTPException(status_code=404, ...)`'], 1, ''),
    ),
    typealong('Safe parts lookup', '''
        We'll return a part's price, with a 404 for unknown parts and a 400 for a bad discount:

        ```
        200 {'price': 900}
        404
        400 discount too big
        ```
    ''', ['py.http-errors', 'py.fastapi-params', 'py.fastapi', 'py.raise', 'py.default', 'py.dict', 'py.in', 'py.if', 'py.logic', 'py.def', 'py.return', 'py.print', 'py.string'], [
        bwalk('Import `FastAPI, HTTPException`; create `app`; `PRICES = {"turbo": 900, "seat": 300}`', '', '',
              'from fastapi import FastAPI, HTTPException\napp = FastAPI()\nPRICES = {"turbo": 900, "seat": 300}', '', [probe('prices', 'PRICES["seat"]', '300', 'Set up the app and prices.')]),
        bwalk('Add `GET /price/{part}` with `discount: int = 0`: 404 `"unknown part"` if missing; 400 `"discount too big"` if discount > 50; else `{"price": price - discount}`', '', '',
              '@app.get("/price/{part}")\ndef price(part: str, discount: int = 0):\n    if part not in PRICES:\n        raise HTTPException(status_code=404, detail="unknown part")\n    if discount > 50:\n        raise HTTPException(status_code=400, detail="discount too big")\n    return {"price": PRICES[part] - discount}', '',
              [pattern('route', r'raise\s+HTTPException\(\s*status_code\s*=\s*404[\s\S]*raise\s+HTTPException\(\s*status_code\s*=\s*400', 'Raise 404 then 400 as described.')]),
        bwalk('Show status+JSON for `/price/turbo`, the status for `/price/wing`, and status+detail for `/price/seat?discount=80`', '', '',
              TC + '\nr = client.get("/price/turbo")\nprint(r.status_code, r.json())\nprint(client.get("/price/wing").status_code)\nr = client.get("/price/seat?discount=80")\nprint(r.status_code, r.json()["detail"])', '',
              [out('three calls', "200 {'price': 900}\n404\n400 discount too big")]),
    ]),
    assignment('Driver lookup', '''
        Build `GET /drivers/{number}` (`number: int`) using `DRIVERS = {7: "Ava", 12: "Sam"}`: return `{"name": ...}` or raise a 404 with detail `"no such driver"`. Show the JSON for `/drivers/7`, then status and detail for `/drivers/99`.
    ''', ["Shows `{'name': 'Ava'}` then `404 no such driver`"],
        'from fastapi import FastAPI, HTTPException\napp = FastAPI()\nDRIVERS = {7: "Ava", 12: "Sam"}\n@app.get("/drivers/{number}")\ndef driver(number: int):\n    if number not in DRIVERS:\n        raise HTTPException(status_code=404, detail="no such driver")\n    return {"name": DRIVERS[number]}\n' + TC + '\nprint(client.get("/drivers/7").json())\nr = client.get("/drivers/99")\nprint(r.status_code, r.json()["detail"])',
        ['py.http-errors', 'py.fastapi-params', 'py.fastapi', 'py.raise', 'py.dict', 'py.in', 'py.if', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out("Shows `{'name': 'Ava'}` then `404 no such driver`", "{'name': 'Ava'}\n404 no such driver")],
        ['Check `if number not in DRIVERS:` first.']),
], [('422 vs 400?', '422: body/params have the wrong shape. 400: your own rule was broken.')], FAPI)

# ---------------------------------------------------------------- 5
lesson(5, 'SQLite databases', 18, ['py.sqlite'], [
    teach('Data that survives restarts', '''
        Lists in memory vanish when the server restarts. A **database** stores data on disk. **SQLite** is a whole database in one file, built into Python:

        ```python
        import sqlite3
        db = sqlite3.connect("garage.db")
        db.execute("CREATE TABLE cars (name TEXT, hp INTEGER)")
        ```

        Databases are queried with **SQL**: `CREATE TABLE`, `INSERT`, `SELECT`. (The SQL course goes deep; here we use the basics.)
    '''),
    read('Create, insert, select', [
        line('import sqlite3', ''),
        line('db = sqlite3.connect(":memory:")', '":memory:" makes a temporary database, perfect for tests.'),
        line('db.execute("CREATE TABLE cars (name TEXT, hp INTEGER)")', 'A table with two columns.'),
        line('db.execute("INSERT INTO cars VALUES (?, ?)", ("RX-7", 255))', '`?` placeholders, values passed separately.'),
        line('db.execute("INSERT INTO cars VALUES (?, ?)", ("S13", 205))', ''),
        line('rows = db.execute("SELECT name FROM cars WHERE hp > 210").fetchall()', 'A list of row tuples.'),
        line('print(rows)', '', ('What does this show?', ["`[('RX-7',)]`", "`['RX-7', 'S13']`"], 0, 'Each row is a tuple, even with one column.')),
    ], output="[('RX-7',)]"),
    teach('Never build SQL with f-strings', '''
        Always use `?` placeholders for values. Building SQL with f-strings allows **SQL injection**: a user typing `'; DROP TABLE cars; --` could destroy your data.

        ```python
        db.execute("SELECT * FROM cars WHERE name = ?", (name,))   # safe
        ```

        Call `db.commit()` to save changes to a file database.
    '''),
    read('Counting with SQL', [
        line('import sqlite3', ''),
        line('db = sqlite3.connect(":memory:")', ''),
        line('db.execute("CREATE TABLE laps (driver TEXT, secs INTEGER)")', ''),
        line('db.executemany("INSERT INTO laps VALUES (?, ?)", [("Ava", 58), ("Ava", 60), ("Sam", 57)])', 'Many rows at once.'),
        line('print(db.execute("SELECT COUNT(*) FROM laps WHERE driver = ?", ("Ava",)).fetchone()[0])', '`fetchone()` gives one row.', ('What does this show?', ['`2`', '`3`'], 0, '')),
    ], output='2'),
    quiz(
        ('What does `?` in SQL do?', ['Marks a placeholder for a safely-passed value', 'Asks a question'], 0, ''),
        ('Why never build SQL with f-strings?', ['Speed', 'SQL injection'], 1, ''),
    ),
    typealong('Lap database', '''
        We'll store laps in SQLite and query the best lap per driver:

        ```
        [('Ava', 58), ('Sam', 57)]
        ```
    ''', ['py.sqlite', 'py.import', 'py.list', 'py.tuple', 'py.print', 'py.string'], [
        bwalk('Import `sqlite3`; connect to `":memory:"` as `db`; create table `laps (driver TEXT, secs INTEGER)`', '', '',
              'import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE laps (driver TEXT, secs INTEGER)")', '',
              [probe('table', 'db.execute("SELECT COUNT(*) FROM laps").fetchone()[0]', '0', 'Create the table.')]),
        bwalk('Insert `("Ava", 58)`, `("Ava", 61)`, `("Sam", 57)`, `("Sam", 59)` with `executemany`', '', '',
              'db.executemany("INSERT INTO laps VALUES (?, ?)", [("Ava", 58), ("Ava", 61), ("Sam", 57), ("Sam", 59)])', '',
              [probe('rows', 'db.execute("SELECT COUNT(*) FROM laps").fetchone()[0]', '4', 'Insert all four rows.')]),
        bwalk('Select `driver, MIN(secs)` grouped by driver, ordered by driver, and show the rows', '`GROUP BY` makes one row per driver; `MIN` picks the smallest.', '',
              'print(db.execute("SELECT driver, MIN(secs) FROM laps GROUP BY driver ORDER BY driver").fetchall())', '',
              [out('bests', "[('Ava', 58), ('Sam', 57)]")]),
    ]),
    assignment('Parts table', '''
        In an in-memory SQLite database, create `parts (name TEXT, price INTEGER)`, insert `("turbo", 900)`, `("seat", 300)`, `("wheels", 700)`, then show the names of parts under `800`, ordered by name, using a `?` placeholder for 800.
    ''', ["Shows `[('seat',), ('wheels',)]`", 'Uses a ? placeholder'],
        'import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE parts (name TEXT, price INTEGER)")\ndb.executemany("INSERT INTO parts VALUES (?, ?)", [("turbo", 900), ("seat", 300), ("wheels", 700)])\nprint(db.execute("SELECT name FROM parts WHERE price < ? ORDER BY name", (800,)).fetchall())',
        ['py.sqlite', 'py.import', 'py.list', 'py.tuple', 'py.print', 'py.string'],
        [out("Shows `[('seat',), ('wheels',)]`", "[('seat',), ('wheels',)]"), pattern('Uses a ? placeholder', r'price\s*<\s*\?', 'Use `price < ?` with `(800,)`.')],
        ['`(800,)` is a one-item tuple.']),
], [('How do you pass values into SQL safely?', '`?` placeholders with a tuple of values.')])

# ---------------------------------------------------------------- 6
lesson(6, 'An API with a database', 18, ['py.api-db'], [
    teach('Routes that read and write SQL', '''
        Put the two together: routes call the database instead of a Python list.

        ```python
        @app.post("/laps", status_code=201)
        def add(lap: Lap):
            db.execute("INSERT INTO laps VALUES (?, ?)", (lap.driver, lap.secs))
            db.commit()
            return lap
        ```

        For a quick app, a module-level connection is fine; we pass `check_same_thread=False` because FastAPI may call routes from other threads.
    '''),
    read('One route, one query', [
        line('import sqlite3', ''),
        line('from fastapi import FastAPI', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('db = sqlite3.connect(":memory:", check_same_thread=False)', ''),
        line('db.execute("CREATE TABLE cars (name TEXT)")', ''),
        line('db.execute("INSERT INTO cars VALUES (\'RX-7\')")', ''),
        line('app = FastAPI()', ''),
        line('@app.get("/cars")', ''),
        line('def cars():', ''),
        line('    return [row[0] for row in db.execute("SELECT name FROM cars")]', 'Turn row tuples into a plain list.'),
        line('print(TestClient(app).get("/cars").json())', '', ('What does this show?', ["`['RX-7']`", "`[('RX-7',)]`"], 0, '')),
    ], output="['RX-7']"),
    teach('Shaping responses', '''
        Rows are tuples; APIs should return clear JSON objects. Build dicts from rows:

        ```python
        return [{"driver": d, "secs": s} for d, s in rows]
        ```

        Bigger projects use an **ORM** (like SQLAlchemy or SQLModel) to map rows to classes. Same idea, more automation.
    '''),
    read('Rows to dicts', [
        line('rows = [("Ava", 58), ("Sam", 57)]', 'What a SELECT might return.'),
        line('print([{"driver": d, "secs": s} for d, s in rows][1])', '', ('What does this show?', ["`{'driver': 'Sam', 'secs': 57}`", "`('Sam', 57)`"], 0, '')),
    ], output="{'driver': 'Sam', 'secs': 57}"),
    quiz(
        ('Why `check_same_thread=False` here?', ['Speed', 'FastAPI may run routes on other threads'], 1, ''),
        ('What is an ORM?', ['A database', 'A library mapping rows to classes'], 1, ''),
    ),
    typealong('Laps service', '''
        We'll build POST and GET routes backed by SQLite:

        ```
        201
        201
        [{'driver': 'Sam', 'secs': 57}, {'driver': 'Ava', 'secs': 58}]
        ```
    ''', ['py.api-db', 'py.sqlite', 'py.pydantic', 'py.fastapi', 'py.comprehension', 'py.class', 'py.def', 'py.return', 'py.print', 'py.string'], [
        bwalk('Set up: imports, `db` (in memory, `check_same_thread=False`) with table `laps (driver TEXT, secs INTEGER)`, `class Lap(BaseModel)` (`driver: str`, `secs: int`), and `app`', '', '',
              'import sqlite3\nfrom fastapi import FastAPI\nfrom pydantic import BaseModel\ndb = sqlite3.connect(":memory:", check_same_thread=False)\ndb.execute("CREATE TABLE laps (driver TEXT, secs INTEGER)")\nclass Lap(BaseModel):\n    driver: str\n    secs: int\napp = FastAPI()', '',
              [probe('setup', 'Lap(driver="a", secs=1).secs', '1', 'Set everything up.')]),
        bwalk('Add `POST /laps` (status 201) inserting the lap and returning it', '', '',
              '@app.post("/laps", status_code=201)\ndef add(lap: Lap):\n    db.execute("INSERT INTO laps VALUES (?, ?)", (lap.driver, lap.secs))\n    db.commit()\n    return lap', '',
              [pattern('post', r'@app\.post\(\s*"/laps"\s*,\s*status_code\s*=\s*201\s*\)[\s\S]*INSERT\s+INTO\s+laps\s+VALUES\s*\(\s*\?\s*,\s*\?\s*\)', 'Insert with placeholders.')]),
        bwalk('Add `GET /laps` returning dicts for all laps ordered by `secs`', '', '',
              '@app.get("/laps")\ndef all_laps():\n    rows = db.execute("SELECT driver, secs FROM laps ORDER BY secs").fetchall()\n    return [{"driver": d, "secs": s} for d, s in rows]', '',
              [pattern('get', r'@app\.get\(\s*"/laps"\s*\)', 'Add the GET route.')]),
        bwalk('POST Ava 58 and Sam 57 (show each status), then show GET `/laps`', '', '',
              TC + '\nprint(client.post("/laps", json={"driver": "Ava", "secs": 58}).status_code)\nprint(client.post("/laps", json={"driver": "Sam", "secs": 57}).status_code)\nprint(client.get("/laps").json())', '',
              [out('service', "201\n201\n[{'driver': 'Sam', 'secs': 57}, {'driver': 'Ava', 'secs': 58}]")]),
    ]),
    assignment('Notes service', '''
        Build a FastAPI app backed by an in-memory SQLite table `notes (text TEXT)`: `POST /notes` (status 201) takes a model with `text: str` and inserts it; `GET /notes` returns a list of the texts. Post `"buy oil"` then `"check tires"`, and show GET `/notes`.
    ''', ["Shows `['buy oil', 'check tires']`", 'Uses SQL placeholders'],
        'import sqlite3\nfrom fastapi import FastAPI\nfrom pydantic import BaseModel\ndb = sqlite3.connect(":memory:", check_same_thread=False)\ndb.execute("CREATE TABLE notes (text TEXT)")\nclass Note(BaseModel):\n    text: str\napp = FastAPI()\n@app.post("/notes", status_code=201)\ndef add(note: Note):\n    db.execute("INSERT INTO notes VALUES (?)", (note.text,))\n    db.commit()\n    return note\n@app.get("/notes")\ndef notes():\n    return [row[0] for row in db.execute("SELECT text FROM notes")]\n' + TC + '\nclient.post("/notes", json={"text": "buy oil"})\nclient.post("/notes", json={"text": "check tires"})\nprint(client.get("/notes").json())',
        ['py.api-db', 'py.sqlite', 'py.pydantic', 'py.fastapi', 'py.comprehension', 'py.class', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out("Shows `['buy oil', 'check tires']`", "['buy oil', 'check tires']"), pattern('Uses SQL placeholders', r'VALUES\s*\(\s*\?\s*\)', 'Insert with `VALUES (?)`.')],
        ['`(note.text,)` is a one-item tuple.']),
], [('Where should API data live long-term?', 'In a database, queried with placeholders.')], FAPI)

# ---------------------------------------------------------------- 7
lesson(7, 'Authentication', 18, ['py.auth'], [
    teach('Never store passwords', '''
        Store a **hash** of the password, never the password itself. A hash is a one-way scramble: easy to compute, impossible to reverse.

        Use a slow hash with a random **salt**, built into Python:

        ```python
        import hashlib, os
        salt = os.urandom(16)
        h = hashlib.pbkdf2_hmac("sha256", b"hunter2", salt, 100_000)
        ```

        To check a login, hash the attempt with the same salt and compare.
    '''),
    read('Hash and verify', [
        line('import hashlib, hmac, os', ''),
        line('salt = os.urandom(16)', 'Random bytes, stored alongside the hash.'),
        line('stored = hashlib.pbkdf2_hmac("sha256", b"rotary", salt, 100_000)', '100,000 rounds: slow on purpose, to make guessing expensive.'),
        line('attempt = hashlib.pbkdf2_hmac("sha256", b"rotary", salt, 100_000)', ''),
        line('print(hmac.compare_digest(stored, attempt))', '`compare_digest` compares safely (constant time).'),
        line('print(b"rotary" in stored)', 'The password is not inside the hash.', ('What does this show?', ['`True`', '`False`'], 1, '')),
    ], output='True\nFalse'),
    teach('Protecting routes with an API key', '''
        Clients prove who they are with a token in a **header**. FastAPI reads headers with `Header`:

        ```python
        from fastapi import Header, HTTPException

        @app.get("/secret")
        def secret(x_api_key: str = Header()):
            if x_api_key != KEY:
                raise HTTPException(status_code=401)
        ```

        `x_api_key` reads the `x-api-key` header. Real apps keep keys in environment variables, never in code.
    '''),
    read('Calling with a header', [
        line('from fastapi import FastAPI, Header, HTTPException', ''),
        line('from fastapi.testclient import TestClient', ''),
        line('app = FastAPI()', ''),
        line('@app.get("/garage")', ''),
        line('def garage(x_api_key: str = Header()):', ''),
        line('    if x_api_key != "k1":', ''),
        line('        raise HTTPException(status_code=401, detail="bad key")', ''),
        line('    return ["RX-7"]', ''),
        line('client = TestClient(app)', ''),
        line('print(client.get("/garage", headers={"x-api-key": "k1"}).json())', ''),
        line('print(client.get("/garage", headers={"x-api-key": "nope"}).status_code)', '', ('What does this show?', ['`401`', '`200`'], 0, '')),
    ], output="['RX-7']\n401"),
    quiz(
        ('How should passwords be stored?', ['Plain text', 'Salted slow hash'], 1, ''),
        ('Which status means "not authenticated"?', ['401', '404'], 0, ''),
    ),
    typealong('Login and protected route', '''
        We'll store a hashed password, check logins, and protect a route with the resulting token:

        ```
        200
        401
        ['secret setup sheet']
        ```
    ''', ['py.auth', 'py.http-errors', 'py.pydantic', 'py.fastapi', 'py.import', 'py.def', 'py.if', 'py.return', 'py.print', 'py.string'], [
        bwalk('Import `hashlib, hmac, os`; make `SALT = os.urandom(16)`; define `hash_pw(pw)` returning `pbkdf2_hmac("sha256", pw.encode(), SALT, 100_000)`; store `USER_HASH = hash_pw("rotary")` and `TOKEN = "t-123"`', '', '',
              'import hashlib, hmac, os\nSALT = os.urandom(16)\ndef hash_pw(pw):\n    return hashlib.pbkdf2_hmac("sha256", pw.encode(), SALT, 100_000)\nUSER_HASH = hash_pw("rotary")\nTOKEN = "t-123"', '',
              [probe('hash check', 'hmac.compare_digest(hash_pw("rotary"), USER_HASH)', 'True', 'Set up the hash function and stored hash.')]),
        bwalk('Create `app` and `class Login(BaseModel)` with `password: str`; add `POST /login` returning `{"token": TOKEN}` if the hash matches, else raising 401', '', '',
              'from fastapi import FastAPI, Header, HTTPException\nfrom pydantic import BaseModel\napp = FastAPI()\nclass Login(BaseModel):\n    password: str\n@app.post("/login")\ndef login(body: Login):\n    if not hmac.compare_digest(hash_pw(body.password), USER_HASH):\n        raise HTTPException(status_code=401, detail="wrong password")\n    return {"token": TOKEN}', '',
              [pattern('login', r'@app\.post\(\s*"/login"\s*\)[\s\S]*compare_digest\(', 'Compare hashes with `hmac.compare_digest`.')]),
        bwalk('Add `GET /setups` requiring header `x-token` equal to `TOKEN` (else 401), returning `["secret setup sheet"]`', '', '',
              '@app.get("/setups")\ndef setups(x_token: str = Header()):\n    if x_token != TOKEN:\n        raise HTTPException(status_code=401, detail="bad token")\n    return ["secret setup sheet"]', '',
              [pattern('setups', r'def\s+setups\(\s*x_token\s*:\s*str\s*=\s*Header\(\s*\)\s*\)', 'Read the header with `x_token: str = Header()`.')]),
        bwalk('Show the status of a correct login, of a wrong one, then GET `/setups` with the token from the correct login', '', '',
              TC + '\nr = client.post("/login", json={"password": "rotary"})\nprint(r.status_code)\nprint(client.post("/login", json={"password": "piston"}).status_code)\nprint(client.get("/setups", headers={"x-token": r.json()["token"]}).json())', '',
              [out('flow', "200\n401\n['secret setup sheet']")]),
    ]),
    assignment('Password checker', '''
        Using `hashlib.pbkdf2_hmac("sha256", ..., salt, 100_000)` with `salt = os.urandom(16)`, store the hash of `"jdm4life"`. Define `check(pw)` returning whether the hash of `pw` matches (use `hmac.compare_digest`). Show `check("jdm4life")` then `check("guess")`.
    ''', ['Shows `True` then `False`', 'Uses pbkdf2_hmac and compare_digest'],
        'import hashlib, hmac, os\nsalt = os.urandom(16)\nstored = hashlib.pbkdf2_hmac("sha256", "jdm4life".encode(), salt, 100_000)\ndef check(pw):\n    return hmac.compare_digest(hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 100_000), stored)\nprint(check("jdm4life"))\nprint(check("guess"))',
        ['py.auth', 'py.import', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out('Shows `True` then `False`', 'True\nFalse'), pattern('Uses pbkdf2_hmac and compare_digest', r'pbkdf2_hmac\([\s\S]*compare_digest\(', 'Hash with pbkdf2_hmac and compare with compare_digest.')],
        ['`.encode()` turns the password string into bytes.']),
], [('Why salt and slow-hash passwords?', 'So stolen hashes cannot be reversed or guessed cheaply.')], FAPI)
