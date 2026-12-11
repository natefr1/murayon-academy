# Python Module 13: networking. Executed inside v2_python.py. Everything runs on localhost.
MOD[0] = 'py-m13'

CONCEPTS.update({
    'py.url': 'URLs: parts and query strings',
    'py.http-get': 'HTTP requests with urllib',
    'py.http-json': 'JSON APIs over HTTP',
    'py.socket': 'TCP sockets',
    'py.protocol-design': 'designing a simple text protocol',
    'py.async-net': 'async servers and WebSockets',
})

def server(body_code):
    """Provided test-server boilerplate (in the starter file)."""
    return ('# --- provided: a tiny test server on your own machine ---\n'
            'import threading\n'
            'from http.server import HTTPServer, BaseHTTPRequestHandler\n'
            'class Handler(BaseHTTPRequestHandler):\n'
            '    def do_GET(self):\n'
            f'{body_code}'
            '        self.send_response(200)\n'
            '        self.end_headers()\n'
            '        self.wfile.write(body.encode())\n'
            '    def log_message(self, *args):\n'
            '        pass\n'
            'srv = HTTPServer(("127.0.0.1", 0), Handler)\n'
            'threading.Thread(target=srv.serve_forever, daemon=True).start()\n'
            'port = srv.server_address[1]\n'
            '# --- your code below ---\n')

TEXT_SERVER = server('        body = "pong" if self.path == "/ping" else "hello from " + self.path\n')
JSON_SERVER = server('        import json\n'
                     '        laps = {"/laps/ava": [58, 60], "/laps/sam": [57, 59]}\n'
                     '        body = json.dumps(laps.get(self.path, []))\n')

# ---------------------------------------------------------------- 1
lesson(1, 'URLs', 12, ['py.url'], [
    teach('Anatomy of a URL', '''
        `https://api.murayon.com:8443/laps?driver=ava&limit=5`

        - **scheme** `https`: the protocol
        - **host** `api.murayon.com`, **port** `8443`
        - **path** `/laps`
        - **query** `driver=ava&limit=5`: key=value pairs joined by `&`

        `urllib.parse` splits URLs into these parts.
    '''),
    read('Splitting a URL', [
        line('from urllib.parse import urlparse', ''),
        line('u = urlparse("https://api.murayon.com:8443/laps?driver=ava")', ''),
        line('print(u.hostname)', ''),
        line('print(u.path)', '', ('What does this show?', ['`/laps`', '`laps?driver=ava`'], 0, 'The query is separate.')),
    ], output='api.murayon.com\n/laps'),
    teach('Building query strings safely', '''
        Spaces and symbols aren't allowed raw in URLs; they must be **encoded** (`space` → `+` or `%20`). Don't build query strings by hand:

        ```python
        from urllib.parse import urlencode
        urlencode({"q": "rx 7", "page": 2})
        # 'q=rx+7&page=2'
        ```

        `parse_qs` goes the other way, giving a dict of lists.
    '''),
    read('Encode and decode', [
        line('from urllib.parse import urlencode, parse_qs', ''),
        line('q = urlencode({"car": "RX-7 FC", "year": 1989})', ''),
        line('print(q)', ''),
        line('print(parse_qs(q)["car"][0])', '', ('What does this show?', ['`RX-7 FC`', '`RX-7+FC`'], 0, 'Decoding restores the space.')),
    ], output='car=RX-7+FC&year=1989\nRX-7 FC'),
    quiz(
        ('In `/laps?driver=ava`, what is the query?', ['`/laps`', '`driver=ava`'], 1, ''),
        ('Why use `urlencode`?', ['Style', 'It correctly encodes spaces and symbols'], 1, ''),
    ),
    typealong('Build a search URL', '''
        We'll build a parts-search URL with an encoded query and check its parts:

        ```
        https://parts.example/search?q=front+lip&max=300
        /search
        ```
    ''', ['py.url', 'py.from-import', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `urlencode` and `urlparse` from `urllib.parse`', '', '', 'from urllib.parse import urlencode, urlparse', '',
              [pattern('import', r'from\s+urllib\.parse\s+import\s+urlencode\s*,\s*urlparse', 'Write the import.')]),
        bwalk('Store `f"https://parts.example/search?{urlencode({...})}"` in `url`, with `q` = `"front lip"` and `max` = `300`', '', '',
              'url = f"https://parts.example/search?{urlencode({\'q\': \'front lip\', \'max\': 300})}"', '',
              [probe('url', 'url', "'https://parts.example/search?q=front+lip&max=300'", 'Build the URL with urlencode.')]),
        bwalk('Show `url`, then its path', '', '', 'print(url)\nprint(urlparse(url).path)', '', [out('url', 'https://parts.example/search?q=front+lip&max=300\n/search')]),
    ]),
    assignment('Parse a query', '''
        Import `urlparse` and `parse_qs`. For `"https://murayon.com/laps?driver=Sam+Lee&limit=3"`, show the hostname, then the decoded `driver` value.
    ''', ['Shows `murayon.com` then `Sam Lee`', 'Uses parse_qs'],
        'from urllib.parse import urlparse, parse_qs\nu = urlparse("https://murayon.com/laps?driver=Sam+Lee&limit=3")\nprint(u.hostname)\nprint(parse_qs(u.query)["driver"][0])',
        ['py.url', 'py.from-import', 'py.print'],
        [out('Shows `murayon.com` then `Sam Lee`', 'murayon.com\nSam Lee'), pattern('Uses parse_qs', r'parse_qs\(', 'Decode the query with `parse_qs`.')],
        ['`u.query` is the part after `?`.']),
], [('Parts of a URL?', 'scheme, host, port, path, query.')])

# ---------------------------------------------------------------- 2
lesson(2, 'HTTP requests', 15, ['py.http-get'], [
    teach('Asking a server for something', '''
        **HTTP** is how browsers and apps talk to servers: the client sends a **request** (method + path), the server sends a **response** (status code + body).

        - `GET` = fetch, `POST` = send data.
        - Status `200` = OK, `404` = not found, `500` = server error.

        Python's built-in client is `urllib.request`. (The popular `requests` library is friendlier; same ideas.)
    '''),
    read('A GET to a local server', [
        line(TEXT_SERVER.strip().split('\n')[-2], 'The starter file runs a tiny server on your machine; `port` is its port number.'),
        line('import urllib.request', ''),
        line('with urllib.request.urlopen(f"http://127.0.0.1:{port}/ping") as r:', 'Sends GET /ping.'),
        line('    print(r.status, r.read().decode())', '`read()` gives bytes; `.decode()` turns them into text.', ('What does this show?', ['`200 pong`', '`404`'], 0, '')),
    ], intro='In the walkthrough, a small test server is provided at the top of the file. This read-along shows only the client part.'),
    teach('Bytes vs text', '''
        Networks carry **bytes**, not text. `.decode()` converts bytes to a string (UTF-8 by default); `.encode()` goes the other way.

        Always use `with urlopen(...) as r:` so the connection closes. A non-200 status raises `urllib.error.HTTPError`, which you can catch.
    '''),
    read('encode and decode', [
        line('data = "RX-7".encode()', 'Text → bytes.'),
        line('print(data)', 'Bytes print with a b prefix.'),
        line('print(data.decode())', 'Bytes → text.', ('What does this show?', ['`RX-7`', "`b'RX-7'`"], 0, '')),
    ], output="b'RX-7'\nRX-7"),
    quiz(
        ('What does status 404 mean?', ['OK', 'Not found'], 1, ''),
        ('What does `.decode()` do?', ['Encrypts', 'Turns bytes into text'], 1, ''),
    ),
    {'type': 'type', 'title': 'Talk to the test server', 'goal': d('''
        The top of the file has a provided test server. We'll send it two GET requests:

        ```
        200 pong
        hello from /garage
        ```
    '''), 'file': 'main.py', 'start': TEXT_SERVER, 'uses': ['py.http-get', 'py.import', 'py.fstring', 'py.print', 'py.string'], 'steps': [
        bwalk('Import `urllib.request`', '', '', 'import urllib.request', '', [pattern('import', r'(?m)^import\s+urllib\.request\s*$', 'Write `import urllib.request`.')]),
        bwalk('GET `/ping` and show the status and decoded body', '', '`with urllib.request.urlopen(f"http://127.0.0.1:{port}/ping") as r:`',
              'with urllib.request.urlopen(f"http://127.0.0.1:{port}/ping") as r:\n    print(r.status, r.read().decode())', '', [out('pong', '200 pong')]),
        bwalk('GET `/garage` and show just the decoded body', '', '', 'with urllib.request.urlopen(f"http://127.0.0.1:{port}/garage") as r:\n    print(r.read().decode())', '',
              [out('both', '200 pong\nhello from /garage')]),
    ]},
    {**assignment('GET a path', '''
        The starter file has the test server. Import `urllib.request`, GET `/tracks` and show the decoded body.
    ''', ['Shows `hello from /tracks`', 'Uses urlopen'],
        TEXT_SERVER + 'import urllib.request\nwith urllib.request.urlopen(f"http://127.0.0.1:{port}/tracks") as r:\n    print(r.read().decode())',
        ['py.http-get', 'py.import', 'py.fstring', 'py.print', 'py.string'],
        [out('Shows `hello from /tracks`', 'hello from /tracks'), pattern('Uses urlopen', r'urlopen\(', 'Use `urllib.request.urlopen`.')],
        ['Same as the walkthrough with a different path.']), 'start': TEXT_SERVER},
], [('What are GET and POST?', 'GET fetches data; POST sends data.')])

# ---------------------------------------------------------------- 3
lesson(3, 'JSON APIs', 15, ['py.http-json'], [
    teach('APIs speak JSON', '''
        Most web **APIs** return JSON. Fetch the body, decode it, then `json.loads` it into Python data:

        ```python
        with urllib.request.urlopen(url) as r:
            data = json.loads(r.read().decode())
        ```

        `json.load(r)` also works directly on the response.
    '''),
    read('Parsing an API response', [
        line('import json', ''),
        line('raw = b\'{"driver": "Ava", "best": 58}\'', 'What a server might send (bytes).'),
        line('data = json.loads(raw.decode())', ''),
        line('print(data["best"] + 1)', '', ('What does this show?', ['`59`', 'An error'], 0, '')),
    ], output='59'),
    teach('Sending JSON with POST', '''
        To send data, build a `Request` with a JSON body, a `Content-Type` header and method `POST`:

        ```python
        req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        ```

        **Headers** are extra key-value info on a request or response.
    '''),
    read('Building a POST request', [
        line('import json, urllib.request', ''),
        line('payload = {"driver": "Sam", "lap": 57}', ''),
        line('req = urllib.request.Request("http://example.invalid/laps", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}, method="POST")', 'Built, not sent.'),
        line('print(req.get_method(), req.data)', '', ('What does this show?', ['`POST` and the JSON bytes', '`GET None`'], 0, '')),
    ], output='POST b\'{"driver": "Sam", "lap": 57}\''),
    quiz(
        ('What turns a JSON response body into Python data?', ['`json.dumps`', '`json.loads`'], 1, ''),
        ('Which header says the body is JSON?', ['`Content-Type: application/json`', '`Accept: text`'], 0, ''),
    ),
    {'type': 'type', 'title': 'Lap API client', 'goal': d('''
        The provided server returns JSON lap lists at `/laps/ava` and `/laps/sam`. We'll fetch both and find each driver's best:

        ```
        ava 58
        sam 57
        ```
    '''), 'file': 'main.py', 'start': JSON_SERVER, 'uses': ['py.http-json', 'py.http-get', 'py.json', 'py.import', 'py.def', 'py.return', 'py.for-list', 'py.fstring', 'py.print', 'py.string'], 'steps': [
        bwalk('Import `json` and `urllib.request`', '', '', 'import json, urllib.request', '', [pattern('import', r'(?m)^import\s+json\s*,\s*urllib\.request\s*$', 'Write the import.')]),
        bwalk('Define `get_laps(name)` that GETs `/laps/{name}` and returns the parsed JSON', '', '',
              'def get_laps(name):\n    with urllib.request.urlopen(f"http://127.0.0.1:{port}/laps/{name}") as r:\n        return json.loads(r.read().decode())', '',
              [probe('get_laps', 'get_laps("ava")', '[58, 60]', 'Define `get_laps` as described.')]),
        bwalk('For `"ava"` and `"sam"`, show the name and `min` of their laps', '', '', 'for name in ["ava", "sam"]:\n    print(f"{name} {min(get_laps(name))}")', '',
              [out('bests', 'ava 58\nsam 57')]),
    ]},
    {**assignment('Total laps', '''
        Using the provided server, fetch `/laps/sam` as JSON and show the sum of its laps.
    ''', ['Shows `116`', 'Parses the response with json'],
        JSON_SERVER + 'import json, urllib.request\nwith urllib.request.urlopen(f"http://127.0.0.1:{port}/laps/sam") as r:\n    laps = json.loads(r.read().decode())\nprint(sum(laps))',
        ['py.http-json', 'py.http-get', 'py.json', 'py.import', 'py.print'],
        [out('Shows `116`', '116'), pattern('Parses the response with json', r'json\.loads?\(', 'Parse with `json.loads`.')],
        ['57 + 59 = 116.']), 'start': JSON_SERVER},
], [('How do you read a JSON API?', 'GET it, decode the bytes, json.loads the text.')])

# ---------------------------------------------------------------- 4
lesson(4, 'TCP sockets', 18, ['py.socket'], [
    teach('Below HTTP', '''
        HTTP runs on top of **TCP**: a reliable two-way stream of bytes between two programs. A **socket** is one end of that connection.

        - A **server** socket `bind`s to an address, `listen`s, and `accept`s connections.
        - A **client** socket `connect`s to it.
        - Both `sendall` and `recv` bytes.
    '''),
    read('Client side', [
        line('import socket', ''),
        line('c = socket.create_connection(("127.0.0.1", port))', 'Connect to a server.'),
        line('c.sendall(b"hello")', 'Send bytes.'),
        line('reply = c.recv(1024)', 'Receive up to 1024 bytes.'),
        line('c.close()', ''),
    ], intro='The client half of a connection, read along. The walkthrough builds both halves.'),
    teach('An echo server', '''
        An **echo server** sends back whatever it receives, the "hello world" of networking:

        ```python
        srv = socket.create_server(("127.0.0.1", 0))
        conn, addr = srv.accept()
        data = conn.recv(1024)
        conn.sendall(data)
        ```

        Port `0` asks the OS for any free port; `srv.getsockname()[1]` tells you which. `accept` waits for a client, so the server runs in a thread.
    '''),
    read('Server and client together', [
        line('import socket, threading', ''),
        line('srv = socket.create_server(("127.0.0.1", 0))', ''),
        line('port = srv.getsockname()[1]', ''),
        line('def serve():', ''),
        line('    conn, _ = srv.accept()', 'Waits for one client.'),
        line('    conn.sendall(conn.recv(1024).upper())', 'Echo back in capitals.'),
        line('    conn.close()', ''),
        line('threading.Thread(target=serve, daemon=True).start()', ''),
        line('c = socket.create_connection(("127.0.0.1", port))', ''),
        line('c.sendall(b"rx-7")', ''),
        line('print(c.recv(1024).decode())', '', ('What does this show?', ['`RX-7`', '`rx-7`'], 0, '')),
    ], output='RX-7'),
    quiz(
        ('Which side calls `accept`?', ['Client', 'Server'], 1, ''),
        ('What does port 0 mean when binding?', ['Port zero', 'Let the OS pick a free port'], 1, ''),
    ),
    typealong('Echo server', '''
        We'll build an echo server and talk to it:

        ```
        ping back
        ```
    ''', ['py.socket', 'py.thread', 'py.import', 'py.def', 'py.print', 'py.string'], [
        bwalk('Import `socket, threading`; create a server on `("127.0.0.1", 0)` and store its port', '', '',
              'import socket, threading\nsrv = socket.create_server(("127.0.0.1", 0))\nport = srv.getsockname()[1]', '', [probe('port', 'port > 0', 'True', 'Create the server and read its port.')]),
        bwalk('Define `serve()`: accept one connection, receive up to 1024 bytes, send back that data plus `b" back"`, close', '', '',
              'def serve():\n    conn, _ = srv.accept()\n    conn.sendall(conn.recv(1024) + b" back")\n    conn.close()', '',
              [pattern('serve', r'def\s+serve\(\s*\)\s*:[\s\S]*srv\.accept\(\s*\)[\s\S]*sendall\(', 'Define `serve` as described.')]),
        bwalk('Run `serve` in a daemon thread; connect, send `b"ping"`, and show the decoded reply', '', '',
              'threading.Thread(target=serve, daemon=True).start()\nc = socket.create_connection(("127.0.0.1", port))\nc.sendall(b"ping")\nprint(c.recv(1024).decode())\nc.close()', '',
              [out('echo', 'ping back')]),
    ]),
    assignment('Reverse server', '''
        Build a socket server (port 0, in a daemon thread) that receives one message and sends it back **reversed** (`data[::-1]`). Connect, send `b"MURAYON"`, show the decoded reply.
    ''', ['Shows `NOYARUM`', 'Uses sockets'],
        'import socket, threading\nsrv = socket.create_server(("127.0.0.1", 0))\nport = srv.getsockname()[1]\ndef serve():\n    conn, _ = srv.accept()\n    conn.sendall(conn.recv(1024)[::-1])\n    conn.close()\nthreading.Thread(target=serve, daemon=True).start()\nc = socket.create_connection(("127.0.0.1", port))\nc.sendall(b"MURAYON")\nprint(c.recv(1024).decode())\nc.close()',
        ['py.socket', 'py.thread', 'py.import', 'py.def', 'py.print', 'py.string'],
        [out('Shows `NOYARUM`', 'NOYARUM'), pattern('Uses sockets', r'socket\.create_server\(', 'Create the server with `socket.create_server`.')],
        ['Same shape as the echo server.']),
], [('What is a socket?', 'One end of a network connection that sends and receives bytes.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Designing a text protocol', 15, ['py.protocol-design'], [
    teach('Agreeing on messages', '''
        TCP just moves bytes; both sides must agree on **what the bytes mean**. That agreement is a **protocol**.

        A simple, robust design: one command per line, words separated by spaces, a newline at the end:

        ```
        GET temp\\n      →  OK 90\\n
        SET boost 1.2\\n →  OK\\n
        FOO\\n           →  ERR unknown command\\n
        ```

        Always have an error reply for bad input.
    '''),
    read('Handling one command', [
        line('def handle(line, state):', 'Pure function: easy to test without any network.'),
        line('    parts = line.strip().split()', ''),
        line('    if parts[0] == "GET" and parts[1] in state:', ''),
        line('        return f"OK {state[parts[1]]}"', ''),
        line('    return "ERR unknown command"', ''),
        line('print(handle("GET temp\\n", {"temp": 90}))', '', ('What does this show?', ['`OK 90`', '`ERR unknown command`'], 0, '')),
    ], output='OK 90'),
    teach('Separate logic from networking', '''
        Put the protocol logic in a plain function (`handle(line, state)`) and keep the socket code thin. Then you can test every command with ordinary unit tests.

        Reading lines from a socket is easiest with `conn.makefile("r")`, which gives a file-like object you can loop over.
    '''),
    read('SET then GET', [
        line('def handle(line, state):', ''),
        line('    parts = line.split()', ''),
        line('    if parts[0] == "SET":', ''),
        line('        state[parts[1]] = parts[2]', ''),
        line('        return "OK"', ''),
        line('    return f"OK {state[parts[1]]}"', ''),
        line('s = {}', ''),
        line('print(handle("SET boost 1.2", s), handle("GET boost", s))', '', ('What does this show?', ['`OK OK 1.2`', '`OK 1.2`'], 0, '')),
    ], output='OK OK 1.2'),
    quiz(
        ('What is a protocol?', ['A Python module', 'The agreed meaning of the messages'], 1, ''),
        ('Why keep `handle` separate from the socket code?', ['Speed', 'So it can be tested without a network'], 1, ''),
    ),
    typealong('Telemetry server', '''
        We'll write the protocol handler, then serve it over a socket for two commands:

        ```
        OK
        OK 7200
        ```
    ''', ['py.protocol-design', 'py.socket', 'py.thread', 'py.split', 'py.dict-update', 'py.if', 'py.for-list', 'py.def', 'py.return', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Define `handle(line, state)`: `SET key value` stores and returns `"OK"`; `GET key` returns `f"OK {value}"` if present; anything else `"ERR"`', '', '',
              'def handle(line, state):\n    parts = line.split()\n    if len(parts) == 3 and parts[0] == "SET":\n        state[parts[1]] = parts[2]\n        return "OK"\n    if len(parts) == 2 and parts[0] == "GET" and parts[1] in state:\n        return f"OK {state[parts[1]]}"\n    return "ERR"', '',
              [probe('handle', '(lambda s: (handle("SET a 1", s), handle("GET a", s), handle("X", s)))({})', "('OK', 'OK 1', 'ERR')", 'Define `handle` as described.')]),
        bwalk('Create a socket server (port 0) and a `serve()` that accepts one client and, for each line from `conn.makefile("r")`, sends `handle(line, state) + "\\n"`', '', '',
              'import socket, threading\nsrv = socket.create_server(("127.0.0.1", 0))\nport = srv.getsockname()[1]\nstate = {}\ndef serve():\n    conn, _ = srv.accept()\n    for line in conn.makefile("r"):\n        conn.sendall((handle(line, state) + "\\n").encode())\n    conn.close()', '',
              [pattern('serve', r'for\s+line\s+in\s+conn\.makefile\(\s*"r"\s*\)\s*:', 'Loop over `conn.makefile("r")`.')]),
        bwalk('Start `serve` in a daemon thread; connect; send `"SET rpm 7200\\nGET rpm\\n"`; read two reply lines and show them', '', '',
              'threading.Thread(target=serve, daemon=True).start()\nc = socket.create_connection(("127.0.0.1", port))\nc.sendall(b"SET rpm 7200\\nGET rpm\\n")\nf = c.makefile("r")\nprint(f.readline().strip())\nprint(f.readline().strip())\nc.close()', '',
              [out('replies', 'OK\nOK 7200')]),
    ]),
    assignment('Protocol unit tests', '''
        Define the same `handle(line, state)` (SET/GET/ERR). Without any network, show `handle("SET gear 4", s)`, `handle("GET gear", s)` and `handle("JUMP", s)` for `s = {}`, one per line.
    ''', ['Shows `OK`, `OK 4`, `ERR`'],
        'def handle(line, state):\n    parts = line.split()\n    if len(parts) == 3 and parts[0] == "SET":\n        state[parts[1]] = parts[2]\n        return "OK"\n    if len(parts) == 2 and parts[0] == "GET" and parts[1] in state:\n        return f"OK {state[parts[1]]}"\n    return "ERR"\ns = {}\nprint(handle("SET gear 4", s))\nprint(handle("GET gear", s))\nprint(handle("JUMP", s))',
        ['py.protocol-design', 'py.split', 'py.dict-update', 'py.if', 'py.def', 'py.return', 'py.fstring', 'py.print', 'py.string'],
        [out('Shows `OK`, `OK 4`, `ERR`', 'OK\nOK 4\nERR')],
        ['The same function as the walkthrough.']),
], [('What makes a good simple protocol?', 'One command per line, clear replies, an error reply for bad input.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Async servers and WebSockets', 15, ['py.async-net'], [
    teach('Many clients, one thread', '''
        A thread per client doesn't scale to thousands. `asyncio` servers handle many connections in one thread:

        ```python
        async def handle(reader, writer):
            line = await reader.readline()
            writer.write(line.upper())
            await writer.drain()
            writer.close()

        server = await asyncio.start_server(handle, "127.0.0.1", 0)
        ```

        Each client gets its own `handle` coroutine.
    '''),
    read('An async echo', [
        line('import asyncio', ''),
        line('async def handle(reader, writer):', ''),
        line('    data = await reader.readline()', ''),
        line('    writer.write(data.upper())', ''),
        line('    await writer.drain()', 'Wait until it is sent.'),
        line('    writer.close()', ''),
        line('async def main():', ''),
        line('    server = await asyncio.start_server(handle, "127.0.0.1", 0)', ''),
        line('    port = server.sockets[0].getsockname()[1]', ''),
        line('    reader, writer = await asyncio.open_connection("127.0.0.1", port)', 'Client side.'),
        line('    writer.write(b"boost\\n")', ''),
        line('    print((await reader.readline()).decode().strip())', ''),
        line('    server.close()', ''),
        line('asyncio.run(main())', '', ('What does this show?', ['`BOOST`', '`boost`'], 0, '')),
    ], output='BOOST'),
    teach('WebSockets', '''
        **WebSockets** keep a two-way connection open between a browser and a server, for live data: chat, dashboards, telemetry. They start as an HTTP request, then "upgrade".

        In Python the `websockets` library (`pip install websockets`) follows the same async shape: `async for message in ws:` and `await ws.send(...)`. Everything from this lesson carries over.
    '''),
    read('WebSocket server shape', [
        line('import websockets', 'Third-party: pip install websockets'),
        line('async def telemetry(ws):', ''),
        line('    async for msg in ws:', 'Each message from this client.'),
        line('        await ws.send(f"ack {msg}")', ''),
        line('# await websockets.serve(telemetry, "0.0.0.0", 8765)', 'Starts the server.'),
    ], intro='Read along: this needs the websockets package, so it is not run here.'),
    quiz(
        ('Why async servers?', ['They are simpler', 'One thread can handle many connections'], 1, ''),
        ('What are WebSockets for?', ['Downloading files', 'Live two-way messages that stay connected'], 1, ''),
    ),
    typealong('Async telemetry', '''
        We'll build an async server that replies with a reading for each sensor name, and query it twice:

        ```
        coolant=90
        oil=105
        ```
    ''', ['py.async-net', 'py.gather', 'py.async', 'py.import', 'py.dict', 'py.def', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `asyncio`; store `READINGS = {"coolant": 90, "oil": 105}`; define `async def handle(reader, writer)` that reads a line, replies `f"{name}={value}\\n"`, drains and closes', '', '',
              'import asyncio\nREADINGS = {"coolant": 90, "oil": 105}\nasync def handle(reader, writer):\n    name = (await reader.readline()).decode().strip()\n    writer.write(f"{name}={READINGS[name]}\\n".encode())\n    await writer.drain()\n    writer.close()', '',
              [pattern('handle', r'async\s+def\s+handle\(\s*reader\s*,\s*writer\s*\)\s*:[\s\S]*await\s+reader\.readline\(\s*\)[\s\S]*await\s+writer\.drain\(\s*\)', 'Define `handle` as described.')]),
        bwalk('Define `async def ask(port, name)` that connects, sends `name + "\\n"`, and returns the stripped reply', '', '',
              'async def ask(port, name):\n    reader, writer = await asyncio.open_connection("127.0.0.1", port)\n    writer.write((name + "\\n").encode())\n    reply = (await reader.readline()).decode().strip()\n    writer.close()\n    return reply', '',
              [pattern('ask', r'async\s+def\s+ask\(\s*port\s*,\s*name\s*\)\s*:[\s\S]*open_connection\(', 'Define `ask` as described.')]),
        bwalk('In `async def main()`, start the server on port 0, gather `ask` for both sensors, print each, close the server; then run it', '', '',
              'async def main():\n    server = await asyncio.start_server(handle, "127.0.0.1", 0)\n    port = server.sockets[0].getsockname()[1]\n    for r in await asyncio.gather(ask(port, "coolant"), ask(port, "oil")):\n        print(r)\n    server.close()\nasyncio.run(main())', '',
              [out('readings', 'coolant=90\noil=105')]),
    ]),
    assignment('Async uppercase server', '''
        Write an asyncio server whose `handle` reads a line and replies with it uppercased. In `main`, start it on port 0, connect with `open_connection`, send `b"murayon\\n"`, print the stripped reply, and close the server.
    ''', ['Shows `MURAYON`', 'Uses asyncio.start_server'],
        'import asyncio\nasync def handle(reader, writer):\n    writer.write((await reader.readline()).upper())\n    await writer.drain()\n    writer.close()\nasync def main():\n    server = await asyncio.start_server(handle, "127.0.0.1", 0)\n    port = server.sockets[0].getsockname()[1]\n    reader, writer = await asyncio.open_connection("127.0.0.1", port)\n    writer.write(b"murayon\\n")\n    print((await reader.readline()).decode().strip())\n    writer.close()\n    server.close()\nasyncio.run(main())',
        ['py.async-net', 'py.async', 'py.import', 'py.def', 'py.print', 'py.string'],
        [out('Shows `MURAYON`', 'MURAYON'), pattern('Uses asyncio.start_server', r'asyncio\.start_server\(', 'Start the server with `asyncio.start_server`.')],
        ['Same pieces as the walkthrough, with one client.']),
], [('How does an asyncio server serve many clients?', 'One coroutine per connection, all in one thread.')])
