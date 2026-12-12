# Python Module 18: production Python. Executed inside v2_python.py.
MOD[0] = 'py-m18'

CONCEPTS.update({
    'py.logging': 'logging instead of print',
    'py.config': 'configuration from environment variables',
    'py.argparse': 'command-line interfaces with argparse',
    'py.health': 'health checks and metrics',
    'py.docker': 'containers and Dockerfiles',
    'py.maintenance': 'versioning and deprecations',
})

LOGCFG = 'logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout, force=True)'

# ---------------------------------------------------------------- 1
lesson(1, 'Logging', 15, ['py.logging'], [
    teach('print is for users, logging is for you', '''
        Production code uses **logging**: messages with a **level** and a source, which can be filtered and sent to files or monitoring systems.

        Levels, lowest to highest: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.

        ```python
        import logging
        log = logging.getLogger("telemetry")
        log.warning("coolant at %s C", 112)
        ```

        `%s` placeholders are filled only if the message is actually shown.
    '''),
    read('Configuring and logging', [
        line('import logging, sys', ''),
        line(LOGCFG, 'Show INFO and above, in a simple format, on standard output.'),
        line('log = logging.getLogger("garage")', 'One logger per module, named after it.'),
        line('log.debug("not shown")', 'Below INFO, filtered out.'),
        line('log.info("engine started")', ''),
        line('log.error("misfire on cyl %s", 3)', '', ('Which lines appear?', ['INFO and ERROR', 'All three'], 0, '')),
    ], output='INFO garage: engine started\nERROR garage: misfire on cyl 3'),
    teach('Logging exceptions', '''
        Inside `except`, `log.exception("message")` logs at ERROR **plus the full traceback**, exactly what you need when a server fails at 3 a.m.

        In real apps, configure logging **once** at startup (level from config) and use `getLogger(__name__)` everywhere else.
    '''),
    read('Changing the level', [
        line('import logging, sys', ''),
        line('logging.basicConfig(level=logging.WARNING, format="%(levelname)s %(message)s", stream=sys.stdout, force=True)', 'Only WARNING and above.'),
        line('log = logging.getLogger("x")', ''),
        line('log.info("hidden")', ''),
        line('log.warning("tire pressure low")', '', ('What appears?', ['`WARNING tire pressure low`', 'Both lines'], 0, '')),
    ], output='WARNING tire pressure low'),
    quiz(
        ('Which level is more severe?', ['INFO', 'ERROR'], 1, ''),
        ('What does `log.exception` add?', ['Colour', 'The full traceback'], 1, ''),
    ),
    typealong('Session logger', '''
        We'll log a session's events at the right levels:

        ```
        INFO session: started with 3 laps
        WARNING session: lap 2 slow: 64s
        INFO session: done
        ```
    ''', ['py.logging', 'py.import', 'py.for-list', 'py.enumerate-zip', 'py.if', 'py.print', 'py.string'], [
        bwalk('Import `logging, sys`; configure INFO level with format `"%(levelname)s %(name)s: %(message)s"` to stdout; get logger `"session"` as `log`', '', '',
              'import logging, sys\n' + LOGCFG + '\nlog = logging.getLogger("session")', '',
              [pattern('config', r'logging\.basicConfig\([\s\S]*level\s*=\s*logging\.INFO', 'Configure logging at INFO.')]),
        bwalk('Store `laps = [58, 64, 59]`; log INFO `"started with %s laps"` with `len(laps)`', '', '', 'laps = [58, 64, 59]\nlog.info("started with %s laps", len(laps))', '',
              [out('started', 'INFO session: started with 3 laps')]),
        bwalk('For each lap (numbered from 1), log WARNING `"lap %s slow: %ss"` if over `60`', '', '',
              'for n, t in enumerate(laps, 1):\n    if t > 60:\n        log.warning("lap %s slow: %ss", n, t)', '', [out('warned', 'INFO session: started with 3 laps\nWARNING session: lap 2 slow: 64s')]),
        bwalk('Log INFO `"done"`', '', '', 'log.info("done")', '', [out('all', 'INFO session: started with 3 laps\nWARNING session: lap 2 slow: 64s\nINFO session: done')]),
    ]),
    assignment('Temperature log', '''
        Configure logging exactly like the walkthrough, with logger `"temps"`. For readings `[90, 115, 95]`, log ERROR `"overheat: %s"` for any over `110`, then INFO `"checked %s readings"`.
    ''', ['Shows `ERROR temps: overheat: 115` then `INFO temps: checked 3 readings`', 'Uses logging'],
        'import logging, sys\n' + LOGCFG + '\nlog = logging.getLogger("temps")\nreadings = [90, 115, 95]\nfor t in readings:\n    if t > 110:\n        log.error("overheat: %s", t)\nlog.info("checked %s readings", len(readings))',
        ['py.logging', 'py.import', 'py.for-list', 'py.if', 'py.print', 'py.string'],
        [out('Shows `ERROR temps: overheat: 115` then `INFO temps: checked 3 readings`', 'ERROR temps: overheat: 115\nINFO temps: checked 3 readings'),
         pattern('Uses logging', r'log\.error\(', 'Log with `log.error`.')],
        ['Use `%s` placeholders.']),
], [('Why logging over print?', 'Levels, filtering, and routing to files/monitoring.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Configuration', 12, ['py.config'], [
    teach('Settings outside the code', '''
        Ports, database URLs and API keys differ between your laptop and the server, and secrets must never be committed. Read them from **environment variables**:

        ```python
        import os
        port = int(os.environ.get("PORT", "8000"))
        ```

        `.get(name, default)` falls back when the variable isn't set. Environment values are always **text**, so convert.
    '''),
    read('Defaults and overrides', [
        line('import os', ''),
        line('os.environ["APP_MODE"] = "prod"', 'Normally set by the server; set here for the demo.'),
        line('mode = os.environ.get("APP_MODE", "dev")', ''),
        line('workers = int(os.environ.get("WORKERS", "2"))', 'Not set, so the default.'),
        line('print(mode, workers)', '', ('What does this show?', ['`prod 2`', '`dev 2`'], 0, '')),
    ], output='prod 2'),
    teach('One settings object', '''
        Load config **once** into a single object and pass it around, instead of reading `os.environ` all over the code:

        ```python
        @dataclass
        class Settings:
            port: int
            debug: bool
        ```

        Fail at startup if a required setting (like an API key) is missing: a clear error beats a mysterious crash later.
    '''),
    read('Booleans from text', [
        line('import os', ''),
        line('os.environ["DEBUG"] = "true"', ''),
        line('debug = os.environ.get("DEBUG", "false").lower() in ("1", "true", "yes")', 'Text "false" would be truthy as a string, so compare explicitly.'),
        line('print(debug)', '', ('What does this show?', ['`True`', '`true`'], 0, '')),
    ], output='True'),
    quiz(
        ('What type are environment variable values?', ['Whatever you set', 'Always text (str)'], 1, ''),
        ('Why load config once at startup?', ['Speed only', 'One place to validate, and fail early if something is missing'], 1, ''),
    ),
    typealong('Settings loader', '''
        We'll load app settings from the environment into a dataclass, failing clearly on a missing key:

        ```
        Settings(port=9000, debug=False, api_key='abc123')
        missing API_KEY
        ```
    ''', ['py.config', 'py.dataclass', 'py.raise', 'py.except-as', 'py.try', 'py.import', 'py.def', 'py.return', 'py.if', 'py.print', 'py.string'], [
        bwalk('Import `os` and `dataclass`; define `@dataclass class Settings` with `port: int`, `debug: bool`, `api_key: str`', '', '',
              'import os\nfrom dataclasses import dataclass\n@dataclass\nclass Settings:\n    port: int\n    debug: bool\n    api_key: str', '',
              [probe('settings', 'Settings(1, False, "k").port', '1', 'Define the dataclass.')]),
        bwalk('Define `load()`: read `API_KEY` (raise `RuntimeError("missing API_KEY")` if absent), `PORT` (default `"8000"`, as int), `DEBUG` (default `"false"`, true if "1"/"true"/"yes")', '', '',
              'def load():\n    key = os.environ.get("API_KEY")\n    if not key:\n        raise RuntimeError("missing API_KEY")\n    port = int(os.environ.get("PORT", "8000"))\n    debug = os.environ.get("DEBUG", "false").lower() in ("1", "true", "yes")\n    return Settings(port, debug, key)', '',
              [pattern('load', r'raise\s+RuntimeError\(\s*"missing API_KEY"\s*\)', 'Raise when API_KEY is missing.')]),
        bwalk('Set `PORT` to `"9000"` and `API_KEY` to `"abc123"` in `os.environ`; show `load()`', '', '', 'os.environ["PORT"] = "9000"\nos.environ["API_KEY"] = "abc123"\nprint(load())', '',
              [out('loaded', "Settings(port=9000, debug=False, api_key='abc123')")]),
        bwalk('Delete `API_KEY` from `os.environ`; try `load()` and show the error message', '`del os.environ["X"]` removes a variable.', '',
              'del os.environ["API_KEY"]\ntry:\n    load()\nexcept RuntimeError as e:\n    print(e)', '', [out('both', "Settings(port=9000, debug=False, api_key='abc123')\nmissing API_KEY")]),
    ]),
    assignment('Database settings', '''
        Define `@dataclass class DB` with `url: str` and `pool: int`. Define `load_db()` that raises `RuntimeError("missing DB_URL")` if `DB_URL` is absent, and reads `POOL` (default `"5"`). Set `DB_URL` to `"sqlite:///lap.db"` and show `load_db()`.
    ''', ["Shows `DB(url='sqlite:///lap.db', pool=5)`", 'Raises when DB_URL is missing'],
        'import os\nfrom dataclasses import dataclass\n@dataclass\nclass DB:\n    url: str\n    pool: int\ndef load_db():\n    url = os.environ.get("DB_URL")\n    if not url:\n        raise RuntimeError("missing DB_URL")\n    return DB(url, int(os.environ.get("POOL", "5")))\nos.environ["DB_URL"] = "sqlite:///lap.db"\nprint(load_db())',
        ['py.config', 'py.dataclass', 'py.raise', 'py.import', 'py.def', 'py.return', 'py.if', 'py.print', 'py.string'],
        [out("Shows `DB(url='sqlite:///lap.db', pool=5)`", "DB(url='sqlite:///lap.db', pool=5)"), pattern('Raises when DB_URL is missing', r'raise\s+RuntimeError\(\s*"missing DB_URL"\s*\)', 'Raise `RuntimeError("missing DB_URL")`.')],
        ['Same shape as `load`.']),
], [('Where should secrets and per-server settings live?', 'Environment variables, loaded once at startup.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Command-line tools', 15, ['py.argparse'], [
    teach('Programs with options', '''
        `argparse` turns `python laps.py report --driver Ava --limit 3` into easy-to-use values, with automatic `--help`:

        ```python
        import argparse
        parser = argparse.ArgumentParser(description="Lap tools")
        parser.add_argument("command")
        parser.add_argument("--limit", type=int, default=5)
        args = parser.parse_args()
        ```

        Positional arguments are required; `--options` are optional.
    '''),
    read('Parsing a list of arguments', [
        line('import argparse', ''),
        line('parser = argparse.ArgumentParser()', ''),
        line('parser.add_argument("driver")', 'Positional.'),
        line('parser.add_argument("--limit", type=int, default=5)', 'Optional, converted to int.'),
        line('args = parser.parse_args(["Ava", "--limit", "3"])', 'Passing a list lets us test without a terminal.'),
        line('print(args.driver, args.limit + 1)', '', ('What does this show?', ['`Ava 4`', '`Ava 31`'], 0, '')),
    ], output='Ava 4'),
    teach('Flags and choices', '''
        - `action="store_true"`: a flag that is False unless given (`--verbose`).
        - `choices=["csv", "json"]`: only these values allowed; anything else prints an error.

        Put the CLI in a `main(argv=None)` function and call it under the main guard; tests can then call `main([...])` directly.
    '''),
    read('A flag', [
        line('import argparse', ''),
        line('p = argparse.ArgumentParser()', ''),
        line('p.add_argument("--verbose", action="store_true")', ''),
        line('p.add_argument("--fmt", choices=["csv", "json"], default="csv")', ''),
        line('a = p.parse_args(["--verbose"])', ''),
        line('print(a.verbose, a.fmt)', '', ('What does this show?', ['`True csv`', '`False csv`'], 0, '')),
    ], output='True csv'),
    quiz(
        ('What does `action="store_true"` make?', ['A required argument', 'An on/off flag'], 1, ''),
        ('Why `parse_args(list)` in tests?', ['Faster', 'To pass arguments without a real terminal'], 1, ''),
    ),
    typealong('laps CLI', '''
        We'll build a small CLI with a `main(argv)` function and call it like a test would:

        ```
        Ava: 58, 60
        Ava: 58
        ```
    ''', ['py.argparse', 'py.import', 'py.dict', 'py.slice', 'py.split', 'py.comprehension', 'py.def', 'py.default', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `argparse`; store `LAPS = {"Ava": [58, 60, 62], "Sam": [57]}`', '', '', 'import argparse\nLAPS = {"Ava": [58, 60, 62], "Sam": [57]}', '',
              [probe('laps', 'LAPS["Sam"]', '[57]', 'Create LAPS.')]),
        bwalk('Define `main(argv=None)`: a parser with positional `driver` and `--limit` (int, default 2); print `driver: ` and the first `limit` laps joined with `", "`', '', '',
              'def main(argv=None):\n    p = argparse.ArgumentParser(description="Show laps")\n    p.add_argument("driver")\n    p.add_argument("--limit", type=int, default=2)\n    args = p.parse_args(argv)\n    laps = LAPS[args.driver][:args.limit]\n    print(f"{args.driver}: " + ", ".join(str(t) for t in laps))', '',
              [pattern('main', r'def\s+main\(\s*argv\s*=\s*None\s*\)[\s\S]*parse_args\(\s*argv\s*\)', 'Define `main` and parse `argv`.')]),
        bwalk('Call `main(["Ava"])` then `main(["Ava", "--limit", "1"])`', '', '', 'main(["Ava"])\nmain(["Ava", "--limit", "1"])', '',
              [out('cli', 'Ava: 58, 60\nAva: 58')]),
    ]),
    assignment('Converter CLI', '''
        Define `main(argv=None)` with positional `value` (`type=float`) and `--to` (choices `"km"`, `"mi"`, default `"km"`). For `km` print `value * 1.6`; for `mi` print `value / 1.6`. Call `main(["10"])` and `main(["16", "--to", "mi"])`.
    ''', ['Shows `16.0` then `10.0`', 'Uses argparse'],
        'import argparse\ndef main(argv=None):\n    p = argparse.ArgumentParser()\n    p.add_argument("value", type=float)\n    p.add_argument("--to", choices=["km", "mi"], default="km")\n    args = p.parse_args(argv)\n    if args.to == "km":\n        print(args.value * 1.6)\n    else:\n        print(args.value / 1.6)\nmain(["10"])\nmain(["16", "--to", "mi"])',
        ['py.argparse', 'py.import', 'py.def', 'py.default', 'py.print'],
        [out('Shows `16.0` then `10.0`', '16.0\n10.0'), pattern('Uses argparse', r'argparse\.ArgumentParser\(', 'Use `argparse.ArgumentParser`.')],
        ['`choices=["km", "mi"]` on the option.']),
], [('How do you test a CLI?', 'Put it in main(argv) and call main([...]).')])

# ---------------------------------------------------------------- 4
lesson(4, 'Health checks and metrics', 15, ['py.health'], [
    teach('Is it alive? Is it healthy?', '''
        Servers expose a **health check**, usually `GET /health`, that load balancers and monitors call every few seconds. It returns 200 when the app and its dependencies (database, disk) are OK.

        **Metrics** are numbers tracked over time: request counts, error counts, response times. Dashboards and alerts are built on them.
    '''),
    read('A dependency-aware check', [
        line('import sqlite3', ''),
        line('def health(db):', ''),
        line('    try:', ''),
        line('        db.execute("SELECT 1")', 'Cheapest possible query.'),
        line('        return {"status": "ok"}', ''),
        line('    except sqlite3.Error:', ''),
        line('        return {"status": "db down"}', ''),
        line('db = sqlite3.connect(":memory:")', ''),
        line('print(health(db))', ''),
        line('db.close()', 'Simulate the database going away.'),
        line('print(health(db))', '', ('What does this show?', ["`{'status': 'db down'}`", "`{'status': 'ok'}`"], 0, '')),
    ], output="{'status': 'ok'}\n{'status': 'db down'}"),
    teach('Counting and timing with a decorator', '''
        A decorator can record metrics for any function without touching its code: count calls, count errors, sum time.

        Real systems export these to **Prometheus**, **Grafana** or a cloud monitor; the counting idea is the same.
    '''),
    read('A metrics dictionary', [
        line('from collections import Counter', '`Counter` is a dict that starts every count at 0.'),
        line('metrics = Counter()', ''),
        line('metrics["requests"] += 1', '`+=` is shorthand for `x = x + ...`.'),
        line('metrics["requests"] += 1', ''),
        line('metrics["errors"] += 1', ''),
        line('print(dict(metrics))', '', ('What does this show?', ["`{'requests': 2, 'errors': 1}`", "`{'requests': 1}`"], 0, '')),
    ], output="{'requests': 2, 'errors': 1}"),
    quiz(
        ('What does a health check report?', ['Code style', 'Whether the app and its dependencies are working'], 1, ''),
        ('What are metrics?', ['Log lines', 'Numbers tracked over time, like request and error counts'], 1, ''),
    ),
    typealong('Instrumented function', '''
        We'll add a metrics decorator to a function and check the counts after some calls:

        ```
        {'calls': 3, 'errors': 1}
        ```
    ''', ['py.health', 'py.decorator-args', 'py.decorator', 'py.args', 'py.try', 'py.raise', 'py.from-import', 'py.def', 'py.return', 'py.print'], [
        bwalk('Import `Counter` and `functools`; make `metrics = Counter()`', '', '', 'from collections import Counter\nimport functools\nmetrics = Counter()', '',
              [probe('metrics', 'dict(metrics)', '{}', 'Create `metrics`.')]),
        bwalk('Define decorator `measured(func)`: count `"calls"`; if the function raises, count `"errors"` and re-raise', '`raise` on its own inside `except` re-raises the same error.', '',
              'def measured(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        metrics["calls"] += 1\n        try:\n            return func(*args, **kwargs)\n        except Exception:\n            metrics["errors"] += 1\n            raise\n    return wrapper', '',
              [pattern('measured', r'metrics\["calls"\]\s*\+=\s*1[\s\S]*except\s+Exception\s*:\s*\n\s+metrics\["errors"\]\s*\+=\s*1\s*\n\s+raise', 'Count calls and errors, then re-raise.')]),
        bwalk('Decorate `fuel(laps)` that raises `ValueError` for `laps <= 0`, else returns `laps * 3`', '', '',
              '@measured\ndef fuel(laps):\n    if laps <= 0:\n        raise ValueError("bad laps")\n    return laps * 3', '', [probe('fuel', 'fuel(2)', '6', 'Decorate `fuel`.')]),
        bwalk('Call `fuel(10)`, `fuel(5)`, and `fuel(0)` (catching ValueError), then show `dict(metrics)`', '', '',
              'fuel(10)\nfuel(5)\ntry:\n    fuel(0)\nexcept ValueError:\n    pass\nprint(dict(metrics))', '`pass` means "do nothing".', [out('metrics', "{'calls': 3, 'errors': 1}")]),
    ]),
    assignment('Health with SQLite', '''
        Import `sqlite3`. Define `health(db)` returning `{"status": "ok"}` if `db.execute("SELECT 1")` works, or `{"status": "db down"}` on `sqlite3.Error`. Connect to `":memory:"`, show `health(db)`, close it, show `health(db)` again.
    ''', ["Shows `{'status': 'ok'}` then `{'status': 'db down'}`"],
        'import sqlite3\ndef health(db):\n    try:\n        db.execute("SELECT 1")\n        return {"status": "ok"}\n    except sqlite3.Error:\n        return {"status": "db down"}\ndb = sqlite3.connect(":memory:")\nprint(health(db))\ndb.close()\nprint(health(db))',
        ['py.health', 'py.try', 'py.def', 'py.return', 'py.print'],
        [out("Shows `{'status': 'ok'}` then `{'status': 'db down'}`", "{'status': 'ok'}\n{'status': 'db down'}")],
        ['The read-along shows the exact function.']),
], [('What should /health check?', 'That the app and its key dependencies respond.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Containers', 15, ['py.docker'], [
    teach('Ship the whole environment', '''
        "It works on my machine" happens because machines differ. A **container** packages your app **with** its Python version and libraries, so it runs the same everywhere.

        A **Dockerfile** is the recipe:

        ```dockerfile
        FROM python:3.13-slim
        WORKDIR /app
        COPY requirements.txt .
        RUN pip install -r requirements.txt
        COPY . .
        CMD ["fastapi", "run", "main.py", "--port", "8000"]
        ```
    '''),
    read('Building and running (terminal)', [
        line('docker build -t lapkit .', 'Builds an image from the Dockerfile in this folder.'),
        line('docker run -p 8000:8000 -e API_KEY=abc lapkit', 'Runs it; maps port 8000; passes config as env vars.'),
        line('docker ps', 'Lists running containers.'),
    ], intro='Terminal commands: read along (Docker must be installed).'),
    teach('Why the order matters', '''
        Docker caches each step. Copy `requirements.txt` and install **before** copying your code: then editing code doesn't re-install every library, and builds take seconds.

        Never bake secrets into images. Pass them at run time with `-e` or your platform's secret store, the config lesson in action.
    '''),
    read('Generating a Dockerfile', [
        line('lines = ["FROM python:3.13-slim", "WORKDIR /app", "COPY requirements.txt .", "RUN pip install -r requirements.txt", "COPY . ."]', ''),
        line('print(lines.index("COPY . .") > lines.index("RUN pip install -r requirements.txt"))', 'Code is copied after installing deps.', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('What problem do containers solve?', ['Slow code', '"Works on my machine": different environments'], 1, ''),
        ('Why install requirements before copying code?', ['Required by Docker', 'So code edits reuse the cached install step'], 1, ''),
    ),
    typealong('Dockerfile generator', '''
        We'll write a function that generates a good Dockerfile from a few settings, save it, and check it:

        ```
        FROM python:3.13-slim
        6
        True
        ```
    ''', ['py.docker', 'py.pathlib', 'py.split', 'py.list', 'py.def', 'py.default', 'py.return', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Define `dockerfile(app="main.py", port=8000, python="3.13")` returning the six Dockerfile lines joined with newlines (CMD runs `fastapi run` on `app` and `port`)', '', '',
              'def dockerfile(app="main.py", port=8000, python="3.13"):\n    lines = [\n        f"FROM python:{python}-slim",\n        "WORKDIR /app",\n        "COPY requirements.txt .",\n        "RUN pip install -r requirements.txt",\n        "COPY . .",\n        f\'CMD ["fastapi", "run", "{app}", "--port", "{port}"]\',\n    ]\n    return "\\n".join(lines) + "\\n"', '',
              [probe('dockerfile', 'dockerfile().splitlines()[0]', "'FROM python:3.13-slim'", 'Define the generator.')]),
        bwalk('Write it to `Dockerfile` with pathlib; show the first line and the number of lines', '', '',
              'from pathlib import Path\nPath("Dockerfile").write_text(dockerfile())\ntext = Path("Dockerfile").read_text().splitlines()\nprint(text[0])\nprint(len(text))', '', [out('written', 'FROM python:3.13-slim\n6')]),
        bwalk('Show whether the install line comes before `COPY . .`', 'The caching rule.', '', 'print(text.index("RUN pip install -r requirements.txt") < text.index("COPY . ."))', '',
              [out('order', 'FROM python:3.13-slim\n6\nTrue')]),
    ]),
    assignment('Custom image', '''
        Using the same `dockerfile(...)` function, show the last line of `dockerfile(app="api.py", port=9000)`.
    ''', ['Shows `CMD ["fastapi", "run", "api.py", "--port", "9000"]`'],
        'def dockerfile(app="main.py", port=8000, python="3.13"):\n    lines = [\n        f"FROM python:{python}-slim",\n        "WORKDIR /app",\n        "COPY requirements.txt .",\n        "RUN pip install -r requirements.txt",\n        "COPY . .",\n        f\'CMD ["fastapi", "run", "{app}", "--port", "{port}"]\',\n    ]\n    return "\\n".join(lines) + "\\n"\nprint(dockerfile(app="api.py", port=9000).splitlines()[-1])',
        ['py.docker', 'py.split', 'py.list', 'py.def', 'py.default', 'py.return', 'py.fstring', 'py.print', 'py.string'],
        [out('Shows `CMD ["fastapi", "run", "api.py", "--port", "9000"]`', 'CMD ["fastapi", "run", "api.py", "--port", "9000"]')],
        ['`.splitlines()[-1]` is the last line.']),
], [('What is a Dockerfile?', 'The recipe for building a container image of your app.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Versioning and maintenance', 15, ['py.maintenance'], [
    teach('Semantic versioning', '''
        Versions like `2.4.1` follow **semver**: `MAJOR.MINOR.PATCH`.

        - **PATCH** (2.4.**1**): bug fixes only.
        - **MINOR** (2.**4**.0): new features, nothing breaks.
        - **MAJOR** (**2**.0.0): breaking changes.

        Users can then upgrade patches and minors without fear. (This app uses it too: each update bumps the version.)
    '''),
    read('Comparing versions correctly', [
        line('print("2.10.0" > "2.9.0")', 'Compared as text, letter by letter: "1" < "9".'),
        line('def parse(v):', ''),
        line('    return tuple(int(p) for p in v.split("."))', 'Numbers, not text.'),
        line('print(parse("2.10.0") > parse("2.9.0"))', 'Tuples compare item by item.', ('Which is right?', ['The tuple comparison', 'The text comparison'], 0, '')),
    ], output='False\nTrue'),
    teach('Deprecations', '''
        Don't break users suddenly. Mark old functions **deprecated** first, keep them working for a while, and warn:

        ```python
        import warnings
        warnings.warn("use fuel_for() instead", DeprecationWarning, stacklevel=2)
        ```

        Then remove them in the next **major** version, and write it in the **changelog** (a file listing what changed in each version).
    '''),
    read('Catching a warning', [
        line('import warnings', ''),
        line('def old_fuel(laps):', ''),
        line('    warnings.warn("use fuel_for", DeprecationWarning, stacklevel=2)', ''),
        line('    return laps * 3', 'Still works.'),
        line('with warnings.catch_warnings(record=True) as caught:', 'Records warnings instead of printing them.'),
        line('    warnings.simplefilter("always")', ''),
        line('    result = old_fuel(2)', ''),
        line('print(result, caught[0].category.__name__)', '', ('What does this show?', ['`6 DeprecationWarning`', '`6`'], 0, '')),
    ], output='6 DeprecationWarning'),
    quiz(
        ('A new feature that breaks nothing bumps which part?', ['MAJOR', 'MINOR', 'PATCH'], 1, ''),
        ('Why deprecate before removing?', ['Tradition', 'So users have time to switch without sudden breakage'], 1, ''),
    ),
    typealong('Version bump tool', '''
        We'll write a semver bump function and a version comparison:

        ```
        2.5.0
        3.0.0
        True
        ```
    ''', ['py.maintenance', 'py.split', 'py.tuple', 'py.comprehension', 'py.raise', 'py.def', 'py.return', 'py.if', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Define `parse(v)` returning a tuple of ints from `"a.b.c"`', '', '', 'def parse(v):\n    return tuple(int(p) for p in v.split("."))', '',
              [probe('parse', 'parse("1.2.3")', '(1, 2, 3)', 'Define `parse`.')]),
        bwalk('Define `bump(v, part)`: for `"major"`, `"minor"` or `"patch"`, return the bumped version (resetting lower parts); otherwise raise `ValueError`', '', '',
              'def bump(v, part):\n    major, minor, patch = parse(v)\n    if part == "major":\n        return f"{major + 1}.0.0"\n    if part == "minor":\n        return f"{major}.{minor + 1}.0"\n    if part == "patch":\n        return f"{major}.{minor}.{patch + 1}"\n    raise ValueError(part)', '',
              [probe('bump', 'bump("1.2.3", "patch")', "'1.2.4'", 'Define `bump`.')]),
        bwalk('Show `bump("2.4.1", "minor")`, `bump("2.4.1", "major")`, and whether `parse("2.10.0") > parse("2.9.3")`', '', '',
              'print(bump("2.4.1", "minor"))\nprint(bump("2.4.1", "major"))\nprint(parse("2.10.0") > parse("2.9.3"))', '', [out('bumps', '2.5.0\n3.0.0\nTrue')]),
    ]),
    assignment('Patch release', '''
        Define `parse(v)` and `bump(v, part)` exactly as in the walkthrough. Show `bump("0.2.14", "patch")` and `bump("0.2.14", "minor")`.
    ''', ['Shows `0.2.15` then `0.3.0`'],
        'def parse(v):\n    return tuple(int(p) for p in v.split("."))\ndef bump(v, part):\n    major, minor, patch = parse(v)\n    if part == "major":\n        return f"{major + 1}.0.0"\n    if part == "minor":\n        return f"{major}.{minor + 1}.0"\n    if part == "patch":\n        return f"{major}.{minor}.{patch + 1}"\n    raise ValueError(part)\nprint(bump("0.2.14", "patch"))\nprint(bump("0.2.14", "minor"))',
        ['py.maintenance', 'py.split', 'py.tuple', 'py.comprehension', 'py.raise', 'py.def', 'py.return', 'py.if', 'py.fstring', 'py.print', 'py.string'],
        [out('Shows `0.2.15` then `0.3.0`', '0.2.15\n0.3.0')],
        ['The same two functions as the walkthrough.']),
], [('What does a MAJOR version bump signal?', 'Breaking changes.')])
