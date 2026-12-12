# Debugging Module 8: systems integration.
MOD[0] = 'dbg-m08'

CONCEPTS.update({
    'dbg.boundaries': 'bugs at boundaries: formats and encodings',
    'dbg.contracts': 'validating data between systems',
    'dbg.timeouts': 'timeouts, retries and partial failure',
})

lesson(1, 'Format and encoding bugs', 15, ['dbg.boundaries'], [
    teach('Where systems meet', '''
        Many bugs live at boundaries between systems:

        - text encodings (UTF-8 vs Windows-1252 → `Ã©` instead of `é`)
        - numbers as text (`"7"` + `"1"`), commas vs dots in decimals
        - dates and time zones
        - Windows `\\r\\n` vs Unix `\\n` line endings

        Decode bytes explicitly with the right encoding, and normalise data as it enters.
    '''),
    sread('Mojibake', [
        line('raw = "café".encode("utf-8")', 'Bytes as another system sends them.'),
        line('print(raw.decode("latin-1"))', 'Decoded with the wrong encoding.', ('What appears?', ['`cafÃ©`', '`café`'], 0, '')),
        line('print(raw.decode("utf-8"))', ''),
    ], output='cafÃ©\ncafé'),
    teach('Line endings', '''
        A file from Windows may end lines with `\\r\\n`. Splitting on `\\n` leaves a hidden `\\r` that breaks comparisons. `str.splitlines()` and `.strip()` handle both.
    '''),
    sread('Hidden \\r', [
        line('data = "turbo\\r\\nbrakes\\r\\n"', ''),
        line('parts = data.split("\\n")', ''),
        line('print(parts[0] == "turbo", repr(parts[0]))', '', ('Why False?', ['A hidden \\r', 'Capital letters'], 0, '')),
        line('print(data.splitlines())', ''),
    ], output="False 'turbo\\r'\n['turbo', 'brakes']"),
    quiz(
        ('`Ã©` instead of `é` means?', ['Wrong text encoding', 'A font problem'], 0, ''),
        ('Which handles both line-ending styles?', ['`splitlines()`', '`split("\\n")`'], 0, ''),
    ),
    typealong('Normalise imports', '''
        ```
        ['Ava', '61.5']
        ['Sam', '59.25']
        ```
    ''', ['dbg.boundaries'], [
        walk('Raw CSV bytes with Windows line endings and a European decimal comma', '', '', 'raw = "Ava;61,5\\r\\nSam;59,25\\r\\n".encode("utf-8")', '', [pattern('raw', r'\.encode\("utf-8"\)', 'Create the bytes.')]),
        walk('Decode, split lines safely, and normalise the decimal', '', '', 'for row in raw.decode("utf-8").splitlines():\n    name, t = row.split(";")\n    print([name, t.replace(",", ".")])', '', [out('normalise', "['Ava', '61.5']\n['Sam', '59.25']")]),
    ]),
    assignment('Strip and compare', '''
        `"  RX-7 \\r"` came from a file. Print whether it equals `"RX-7"` after `.strip()`: `True`.
    ''', ['Prints `True`'],
        'value = "  RX-7 \\r"\nprint(value.strip() == "RX-7")', ['dbg.boundaries'],
        [out('Prints `True`', 'True')], ['strip removes spaces and \\r.']),
], [('Where do integration bugs usually hide?', 'At boundaries: encodings, formats, line endings, time zones.')])

lesson(2, 'Validating contracts', 15, ['dbg.contracts'], [
    teach('Trust, but verify', '''
        When data arrives from an API, a file or another team's service, check that it matches the **contract** before using it: required fields, types, ranges.

        Failing fast at the boundary with "field `hp` missing" beats a mysterious crash three functions later.
    '''),
    sread('Checking a payload', [
        line('def validate(car):', ''),
        line('    errors = []', ''),
        line('    if "name" not in car: errors.append("name missing")', ''),
        line('    if not isinstance(car.get("hp"), int): errors.append("hp must be an int")', ''),
        line('    return errors', ''),
        line('print(validate({"name": "RX-7", "hp": 255}), validate({"hp": "255"}))', '', ('How many errors in the second?', ['2', '1'], 0, '')),
    ], output="[] ['name missing', 'hp must be an int']"),
    teach('JSON from outside', '''
        `json.loads` can fail on bad text (`json.JSONDecodeError`) and can succeed with the wrong shape. Handle both.
    '''),
    sread('Bad JSON', [
        line('import json', ''),
        line('for text in [\'{"hp": 255}\', \'{"hp": 255\']:', ''),
        line('    try: print(json.loads(text)["hp"])', ''),
        line('    except json.JSONDecodeError as e: print("bad json:", e.msg)', '', ('What is the second problem?', ['A missing closing brace', 'Wrong key'], 0, '')),
    ], output="255\nbad json: Expecting ',' delimiter"),
    quiz(
        ('Where should you validate incoming data?', ['At the boundary, as it arrives', 'Only when it crashes'], 0, ''),
        ('Can valid JSON still be wrong for your program?', ['Yes, wrong shape or types', 'No'], 0, ''),
    ),
    typealong('Order validator', '''
        ```
        order 1: ok
        order 2: qty must be positive
        order 3: sku missing
        ```
    ''', ['dbg.contracts'], [
        walk('Write `check(order)` returning the first problem or "ok"', '', '', 'def check(order):\n    if "sku" not in order:\n        return "sku missing"\n    if not isinstance(order.get("qty"), int) or order["qty"] <= 0:\n        return "qty must be positive"\n    return "ok"', '', [pattern('check', r'def\s+check\(order\):', 'Define check.')]),
        walk('Check three orders', '', '', 'orders = [{"sku": "RX7-SEAL", "qty": 2}, {"sku": "S13-TURBO", "qty": 0}, {"qty": 1}]\nfor i, o in enumerate(orders, start=1):\n    print(f"order {i}: {check(o)}")', '', [out('orders', 'order 1: ok\norder 2: qty must be positive\norder 3: sku missing')]),
    ]),
    assignment('Required keys', '''
        Print the keys missing from `{"name": "Ava"}` when `name`, `email` and `plan` are required, in that order: `['email', 'plan']`.
    ''', ["Prints `['email', 'plan']`"],
        'data = {"name": "Ava"}\nrequired = ["name", "email", "plan"]\nprint([k for k in required if k not in data])', ['dbg.contracts'],
        [out("Prints `['email', 'plan']`", "['email', 'plan']")], ['List comprehension with not in.']),
], [('What is a data contract?', 'The agreed shape, types and ranges of data passed between systems.')])

lesson(3, 'Timeouts and partial failure', 15, ['dbg.timeouts'], [
    teach('Networks fail in odd ways', '''
        Remote calls can be slow, fail, or **half** succeed (the payment went through but the reply was lost). Defend with:

        - **timeouts** on every network call, so a hang becomes an error
        - **retries with backoff** for transient failures
        - **idempotency keys** so a retried request isn't applied twice
        - logging enough context to reconstruct what happened
    '''),
    sread('Retry a flaky call', [
        line('attempts = 0', ''),
        line('def flaky():', ''),
        line('    global attempts; attempts += 1', ''),
        line('    if attempts < 3: raise TimeoutError("no reply")', ''),
        line('    return "ok"', ''),
        line('for i in range(5):', ''),
        line('    try: print(flaky(), "after", attempts, "attempts"); break', ''),
        line('    except TimeoutError: pass', '', ('How many attempts?', ['3', '5'], 0, '')),
    ], output='ok after 3 attempts'),
    teach('Idempotency', '''
        Send a unique key with each logical request. The server remembers keys it has processed and ignores repeats, so retries are safe.
    '''),
    sread('Duplicate-safe charges', [
        line('processed, total = set(), 0', ''),
        line('def charge(key, amount):', ''),
        line('    global total', ''),
        line('    if key in processed: return "duplicate ignored"', ''),
        line('    processed.add(key); total += amount; return "charged"', ''),
        line('print(charge("ord-1", 50), charge("ord-1", 50), total)', 'The retry carries the same key.', ('Total charged?', ['50', '100'], 0, '')),
    ], output='charged duplicate ignored 50'),
    quiz(
        ('Why put timeouts on network calls?', ['So a hang becomes a handled error', 'To make calls faster'], 0, ''),
        ('What makes retries safe for payments?', ['Idempotency keys', 'More retries'], 0, ''),
    ),
    typealong('Resilient fetch', '''
        ```
        attempt 1 failed: timeout
        attempt 2 failed: timeout
        got data on attempt 3
        ```
    ''', ['dbg.timeouts'], [
        walk('A fake service that times out twice', '', '', 'calls = 0\n\ndef service():\n    global calls\n    calls += 1\n    if calls <= 2:\n        raise TimeoutError("timeout")\n    return {"hp": 255}', '', [pattern('svc', r'raise\s+TimeoutError', 'Raise TimeoutError.')]),
        walk('Retry up to 4 times, logging each failure', '', '', 'for attempt in range(1, 5):\n    try:\n        data = service()\n        print("got data on attempt", attempt)\n        break\n    except TimeoutError as e:\n        print(f"attempt {attempt} failed: {e}")', '', [out('fetch', 'attempt 1 failed: timeout\nattempt 2 failed: timeout\ngot data on attempt 3')]),
    ]),
    assignment('Give up eventually', '''
        A function always raises `TimeoutError`. Try it 3 times and then print `gave up after 3 attempts`.
    ''', ['Prints `gave up after 3 attempts`'],
        'def always_fails():\n    raise TimeoutError("timeout")\n\nfor attempt in range(1, 4):\n    try:\n        always_fails()\n        break\n    except TimeoutError:\n        pass\nelse:\n    print("gave up after 3 attempts")', ['dbg.timeouts'],
        [out('Prints `gave up after 3 attempts`', 'gave up after 3 attempts')], ['for ... else runs when the loop did not break.']),
], [('What is an idempotency key?', 'A unique ID that lets a server ignore repeated copies of a request.')])
