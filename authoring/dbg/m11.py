# Debugging Module 11: production incidents.
MOD[0] = 'dbg-m11'

CONCEPTS.update({
    'dbg.triage': 'incident triage and mitigation',
    'dbg.logs-analysis': 'finding the cause in logs and metrics',
    'dbg.postmortem': 'blameless postmortems and regression tests',
})

lesson(1, 'Triage', 12, ['dbg.triage'], [
    teach('Stop the bleeding first', '''
        When production breaks, the order is:

        1. **Assess**: who is affected, how badly, since when?
        2. **Mitigate**: roll back the last deploy, turn off a feature flag, scale up. Restore service before finding the root cause.
        3. **Communicate**: status updates at a fixed rhythm.
        4. **Investigate** the root cause once users are safe.

        Severity levels (SEV1 = everything down … SEV3 = minor) decide who gets woken up.
    '''),
    sread('Severity from impact', [
        line('def severity(pct_users, data_loss):', ''),
        line('    if data_loss or pct_users >= 50: return "SEV1"', ''),
        line('    if pct_users >= 5: return "SEV2"', ''),
        line('    return "SEV3"', ''),
        line('print(severity(80, False), severity(10, False), severity(1, True))', '', ('Third result?', ['SEV1', 'SEV3'], 0, 'Any data loss is critical.')),
    ], output='SEV1 SEV2 SEV1'),
    teach('Rollback first', '''
        If errors started right after a deploy, rolling back is usually the fastest, safest mitigation, even before you know why the deploy broke things.
    '''),
    sread('Correlate with deploys', [
        line('deploys = {"14:02": "v2.3.1"}', ''),
        line('error_start = "14:03"', ''),
        line('suspect = [v for t, v in deploys.items() if t <= error_start]', ''),
        line('print("roll back", suspect[-1])', '', ('Which version?', ['v2.3.1', 'none'], 0, '')),
    ], output='roll back v2.3.1'),
    quiz(
        ('First priority in an incident?', ['Mitigate impact', 'Find the root cause'], 0, ''),
        ('Errors began a minute after a deploy. Fastest mitigation?', ['Roll back', 'Rewrite the feature'], 0, ''),
    ),
    typealong('Incident bot', '''
        ```
        SEV2: checkout errors for 12% of users
        action: roll back v4.1.0 (deployed 09:58)
        ```
    ''', ['dbg.triage'], [
        walk('Classify severity', '', '', 'def severity(pct):\n    return "SEV1" if pct >= 50 else "SEV2" if pct >= 5 else "SEV3"\n\nprint(f"{severity(12)}: checkout errors for 12% of users")', '', [out('sev', 'SEV2: checkout errors for 12% of users')]),
        walk('Find the most recent deploy before the errors', '', '', 'deploys = [("09:30", "v4.0.9"), ("09:58", "v4.1.0")]\nerrors_from = "10:01"\nt, v = [d for d in deploys if d[0] <= errors_from][-1]\nprint(f"action: roll back {v} (deployed {t})")', '', [out('rollback', 'SEV2: checkout errors for 12% of users\naction: roll back v4.1.0 (deployed 09:58)')]),
    ]),
    assignment('Who is affected', '''
        Of `{"web": 1200, "ios": 300, "android": 500}` sessions, only iOS is failing. Print the percentage affected, rounded: `15`.
    ''', ['Prints `15`'],
        'sessions = {"web": 1200, "ios": 300, "android": 500}\nprint(round(sessions["ios"] * 100 / sum(sessions.values())))', ['dbg.triage'],
        [out('Prints `15`', '15')], ['ios / total × 100.']),
], [('Mitigate or investigate first?', 'Mitigate: restore service, then find the root cause.')])

lesson(2, 'Reading the evidence', 15, ['dbg.logs-analysis'], [
    teach('Logs, metrics, traces', '''
        - **Metrics** say *that* something is wrong (error rate, latency).
        - **Logs** say *what* happened (messages with context).
        - **Traces** say *where* time went across services.

        Start from the metric spike's start time, filter logs to that window, and group errors by type to find the dominant one.
    '''),
    sread('Grouping errors', [
        line('from collections import Counter', ''),
        line('logs = ["ERROR db timeout", "INFO ok", "ERROR db timeout", "ERROR card declined", "ERROR db timeout"]', ''),
        line('errors = Counter(l[6:] for l in logs if l.startswith("ERROR"))', ''),
        line('print(errors.most_common(1))', '', ('Dominant error?', ['db timeout', 'card declined'], 0, '')),
    ], output="[('db timeout', 3)]"),
    teach('Time windows', '''
        Compare the error mix before and after the incident started. New error types that appear exactly at the start are your strongest lead.
    '''),
    sread('New since the incident', [
        line('before = {"card declined"}', ''),
        line('after = {"card declined", "db timeout"}', ''),
        line('print(after - before)', 'Set difference: only new errors.', ('What is new?', ["`{'db timeout'}`", "`{'card declined'}`"], 0, '')),
    ], output="{'db timeout'}"),
    quiz(
        ('Which tells you *where* time went across services?', ['Traces', 'Metrics'], 0, ''),
        ('Strongest lead in logs?', ['Error types that start exactly when the incident did', 'The oldest error'], 0, ''),
    ),
    typealong('Log analyzer', '''
        ```
        window 10:00-10:05: 4 errors
        top: db timeout x3
        ```
    ''', ['dbg.logs-analysis'], [
        walk('Parse timestamped log lines', '', '', 'logs = [\n    "09:58 ERROR card declined",\n    "10:01 ERROR db timeout",\n    "10:02 ERROR db timeout",\n    "10:03 ERROR card declined",\n    "10:04 ERROR db timeout",\n    "10:09 INFO recovered",\n]\nparsed = [(l[:5], l[6:11], l[12:]) for l in logs]', '', [pattern('parse', r'parsed\s*=', 'Parse the lines.')]),
        walk('Count errors in the window and find the top one', '', '', 'from collections import Counter\nwindow = [msg for t, lvl, msg in parsed if "10:00" <= t <= "10:05" and lvl == "ERROR"]\nprint(f"window 10:00-10:05: {len(window)} errors")\nmsg, n = Counter(window).most_common(1)[0]\nprint(f"top: {msg} x{n}")', '', [out('analyze', 'window 10:00-10:05: 4 errors\ntop: db timeout x3')]),
    ]),
    assignment('Error rate', '''
        Of `["200", "500", "200", "503", "200"]` status codes, print the percentage that are 5xx: `40.0`.
    ''', ['Prints `40.0`'],
        'codes = ["200", "500", "200", "503", "200"]\nprint(sum(c.startswith("5") for c in codes) * 100 / len(codes))', ['dbg.logs-analysis'],
        [out('Prints `40.0`', '40.0')], ['True counts as 1.']),
], [('Metrics vs logs?', 'Metrics show that something is wrong; logs show what happened.')])

lesson(3, 'Postmortems', 15, ['dbg.postmortem'], [
    teach('Learn, don\'t blame', '''
        After the incident, write a **blameless postmortem**: timeline, impact, root cause, what went well, what didn't, and **action items** with owners. Ask "why?" repeatedly (the **5 whys**) to get past the trigger to the systemic cause.

        Every incident should leave behind a **regression test** so that exact failure can't ship again.
    '''),
    sread('Five whys', [
        line('whys = ["checkout failed", "db timed out", "a query scanned the whole table", "an index was dropped in a migration", "migrations are not reviewed for indexes"]', ''),
        line('for i, w in enumerate(whys): print("  " * i + w)', '', ('Which is the systemic cause?', ['migrations are not reviewed for indexes', 'checkout failed'], 0, '')),
    ], output='checkout failed\n  db timed out\n    a query scanned the whole table\n      an index was dropped in a migration\n        migrations are not reviewed for indexes'),
    teach('The regression test', '''
        Reproduce the incident's exact input in a test that fails on the broken version and passes on the fix.
    '''),
    sread('A regression test', [
        line('def parse_amount(s): return round(float(s.replace(",", "")), 2)', 'Fixed: the incident was "1,299.00" crashing.'),
        line('def test_incident_142(): assert parse_amount("1,299.00") == 1299.0', ''),
        line('test_incident_142(); print("regression test passed")', '', ('What prints?', ['`regression test passed`', 'A ValueError'], 0, '')),
    ], output='regression test passed'),
    quiz(
        ('What makes a postmortem blameless?', ['It focuses on systems, not individuals', 'Nobody writes it'], 0, ''),
        ('What should every incident leave behind?', ['A regression test and action items', 'A new framework'], 0, ''),
    ),
    typealong('Postmortem generator', '''
        ```
        # Incident 142: checkout errors
        impact: 12% of users for 18 min
        root cause: comma in amount crashed parsing
        action: add regression test (owner: Nathan)
        ```
    ''', ['dbg.postmortem'], [
        walk('Store the incident facts in a dict', '', '', 'incident = {\n    "id": 142,\n    "title": "checkout errors",\n    "pct": 12,\n    "minutes": 18,\n    "cause": "comma in amount crashed parsing",\n    "action": ("add regression test", "Nathan"),\n}', '', [pattern('dict', r'incident\s*=\s*\{', 'Create the dict.')]),
        walk('Print the summary', '', '', 'print(f"# Incident {incident[\'id\']}: {incident[\'title\']}")\nprint(f"impact: {incident[\'pct\']}% of users for {incident[\'minutes\']} min")\nprint(f"root cause: {incident[\'cause\']}")\ntask, owner = incident["action"]\nprint(f"action: {task} (owner: {owner})")', '', [out('postmortem', '# Incident 142: checkout errors\nimpact: 12% of users for 18 min\nroot cause: comma in amount crashed parsing\naction: add regression test (owner: Nathan)')]),
    ]),
    assignment('Regression test', '''
        `parse_qty(" 3 ")` crashed in production because of spaces. Write a fixed `parse_qty` using `int(s.strip())`, assert `parse_qty(" 3 ") == 3`, and print `fixed`.
    ''', ['Prints `fixed`'],
        'def parse_qty(s):\n    return int(s.strip())\n\nassert parse_qty(" 3 ") == 3\nprint("fixed")', ['dbg.postmortem'],
        [out('Prints `fixed`', 'fixed')], ['strip first.']),
], [('What are the 5 whys for?', 'Digging past the trigger to the systemic root cause.')])
