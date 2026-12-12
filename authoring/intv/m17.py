# Interview Module 17: portfolio defense.
MOD[0] = 'int-m17'

CONCEPTS.update({
    'int.pitch': 'the 60-second project pitch',
    'int.tradeoffs': 'defending trade-offs',
    'int.deepdive': 'technical deep dives and metrics',
})

lesson(1, 'The project pitch', 12, ['int.pitch'], [
    teach('Sixty seconds', '''
        "Walk me through a project" is guaranteed. A strong pitch:

        1. **What** it is in one sentence
        2. **Why**: the problem and who has it
        3. **How**: the architecture in one breath
        4. **Your role** and the hardest part
        5. **Result**: users, numbers, what you'd do next

        Pick projects where you can go deep: an MNQ trading bot, a Tauri learning app, a 3D build planner.
    '''),
    sread('Pitch outline', [
        line('pitch = ["MURAYON Academy: a desktop app that teaches coding step by step", "beginners quit when tutorials jump ahead", "Tauri + Rust core, React UI, content checked by a Rust tool", "I built everything; hardest part was verifying every lesson runs", "12 courses, every exercise machine-checked"]', ''),
        line('print(len(pitch), "parts,", sum(len(p.split()) for p in pitch), "words")', '', ('Roughly how long to say?', ['Under a minute', 'Five minutes'], 0, '')),
    ], output='5 parts, 44 words'),
    teach('Lead with impact', '''
        Interviewers remember the first and last sentences. Open with what it does for someone; close with a number.
    '''),
    sread('Word budget', [
        line('words_per_minute = 140', 'Typical speaking pace.'),
        line('print(words_per_minute, "words fit in a 60-second pitch")', '', ('Is 44 words enough room?', ['Yes, with time for detail', 'No'], 0, '')),
    ], output='140 words fit in a 60-second pitch'),
    quiz(
        ('First sentence of a pitch?', ['What it is and who it helps', 'The tech stack'], 0, ''),
        ('How should a pitch end?', ['With a result or number', 'With an apology'], 0, ''),
    ),
    typealong('Pitch builder', '''
        ```
        ULTRON: an algorithmic MNQ futures trading system.
        Problem: discretionary trading is slow and emotional.
        Stack: Python signals, C# NinjaTrader bridge, Rust ZeroMQ data node.
        Result: backtested across 3 years of tick data.
        ```
    ''', ['int.pitch'], [
        walk('Fill the pitch parts', '', '', 'parts = {\n    "what": "ULTRON: an algorithmic MNQ futures trading system.",\n    "problem": "discretionary trading is slow and emotional.",\n    "stack": "Python signals, C# NinjaTrader bridge, Rust ZeroMQ data node.",\n    "result": "backtested across 3 years of tick data.",\n}', '', [pattern('parts', r'parts\s*=\s*\{', 'Create the parts.')]),
        walk('Print them as a pitch', '', '', 'print(parts["what"])\nprint("Problem:", parts["problem"])\nprint("Stack:", parts["stack"])\nprint("Result:", parts["result"])', '', [out('pitch', 'ULTRON: an algorithmic MNQ futures trading system.\nProblem: discretionary trading is slow and emotional.\nStack: Python signals, C# NinjaTrader bridge, Rust ZeroMQ data node.\nResult: backtested across 3 years of tick data.')]),
    ]),
    assignment('Speaking time', '''
        At 140 words per minute, print how many seconds a 210-word pitch takes: `90.0`.
    ''', ['Prints `90.0`'],
        'print(210 / 140 * 60)', ['int.pitch'],
        [out('Prints `90.0`', '90.0')], ['words / wpm × 60.']),
], [('Five parts of a project pitch?', 'What, why, how, your role, result.')])

lesson(2, 'Defending trade-offs', 15, ['int.tradeoffs'], [
    teach('"Why did you choose X?"', '''
        Every design choice is a trade-off. Answer with: the **options** you considered, the **criteria** that mattered, why the choice won, and what it **costs** (and when you'd switch).

        "I chose Tauri over Electron because the installer is ~10× smaller and the Rust core runs the content checker; the cost is a smaller ecosystem and WebView differences across OSes."
    '''),
    sread('Weighted decision', [
        line('weights = {"size": 3, "ecosystem": 2, "rust_core": 3}', ''),
        line('scores = {"Tauri": {"size": 5, "ecosystem": 3, "rust_core": 5}, "Electron": {"size": 2, "ecosystem": 5, "rust_core": 1}}', ''),
        line('totals = {k: sum(weights[c] * v[c] for c in weights) for k, v in scores.items()}', ''),
        line('print(totals)', '', ('Which wins?', ['Tauri', 'Electron'], 0, '')),
    ], output="{'Tauri': 36, 'Electron': 19}"),
    teach('Admit the costs', '''
        Naming the downside shows judgement. "It doesn't matter" is never a good answer; "it matters less than X because…" is.
    '''),
    sread('When to switch', [
        line('users = 50_000', ''),
        line('print("revisit SQLite -> Postgres" if users > 10_000 else "SQLite is fine")', 'State the threshold at which your choice stops being right.', ('What prints?', ['revisit SQLite -> Postgres', 'SQLite is fine'], 0, '')),
    ], output='revisit SQLite -> Postgres'),
    quiz(
        ('A strong trade-off answer includes?', ['Options, criteria, choice and its cost', 'Only the choice'], 0, ''),
        ('Why mention downsides?', ['It shows judgement', 'It loses points'], 0, ''),
    ),
    typealong('Decision matrix', '''
        ```
        Rust: 41
        C++: 33
        choice: Rust
        ```
    ''', ['int.tradeoffs'], [
        walk('Criteria weights and option scores for a data node', '', '', 'weights = {"safety": 4, "speed": 3, "libraries": 2}\noptions = {\n    "Rust": {"safety": 5, "speed": 5, "libraries": 3},\n    "C++": {"safety": 2, "speed": 5, "libraries": 5},\n}', '', [pattern('matrix', r'weights\s*=\s*\{', 'Set the weights.')]),
        walk('Score each option and pick the best', '', '', 'totals = {name: sum(weights[c] * s[c] for c in weights) for name, s in options.items()}\nfor name, t in totals.items():\n    print(f"{name}: {t}")\nprint("choice:", max(totals, key=totals.get))', '', [out('decision', 'Rust: 41\nC++: 33\nchoice: Rust')]),
    ]),
    assignment('Cost note', '''
        Write `explain(choice, cost)` returning `Chose CHOICE; the cost is COST.` and print it for `"SQLite"` and `"no concurrent writers"`.
    ''', ['Prints `Chose SQLite; the cost is no concurrent writers.`'],
        'def explain(choice, cost):\n    return f"Chose {choice}; the cost is {cost}."\n\nprint(explain("SQLite", "no concurrent writers"))', ['int.tradeoffs'],
        [out('Prints `Chose SQLite; the cost is no concurrent writers.`', 'Chose SQLite; the cost is no concurrent writers.')], ['f-string.']),
], [('How do you answer "why X?"', 'Options considered, criteria, why X won, and its cost.')])

lesson(3, 'Deep dives and metrics', 15, ['int.deepdive'], [
    teach('Going three levels down', '''
        Interviewers probe: "how does that work?" → "what happens when it fails?" → "how would it scale?" Be ready to draw the data flow, explain one tricky bug you fixed, and show how you **measured** success (latency, error rate, test coverage, users).

        Keep a short metrics sheet per project.
    '''),
    sread('Latency percentiles', [
        line('lat = sorted([12, 15, 11, 14, 90, 13, 12, 16, 14, 13])', 'ms per request.'),
        line('p50 = lat[len(lat) // 2]', ''),
        line('p90 = lat[int(len(lat) * 0.9)]', ''),
        line('print("p50", p50, "ms, p90", p90, "ms")', '', ('Why quote p90, not the average?', ['Tail latency is what users feel', 'It is smaller'], 0, '')),
    ], output='p50 14 ms, p90 90 ms'),
    teach('The bug story', '''
        Have one bug story ready: symptom, how you found it (method!), root cause, fix, and the test that now prevents it. It shows debugging skill directly.
    '''),
    sread('Before/after metrics', [
        line('before = {"p90_ms": 90, "errors_pct": 2.5}', ''),
        line('after = {"p90_ms": 18, "errors_pct": 0.1}', ''),
        line('for k in before: print(k, before[k], "->", after[k])', '', ('Which improved more in relative terms?', ['errors_pct (25×)', 'p90_ms (5×)'], 0, '')),
    ], output='p90_ms 90 -> 18\nerrors_pct 2.5 -> 0.1'),
    quiz(
        ('Why use percentiles for latency?', ['Averages hide slow tail requests', 'They are easier to compute'], 0, ''),
        ('What should a bug story include?', ['Symptom, method, root cause, fix, test', 'Only the fix'], 0, ''),
    ),
    typealong('Metrics sheet', '''
        ```
        project: SpinTech
        calculations verified: 2081
        p50 render: 8 ms
        crash-free sessions: 99.6%
        ```
    ''', ['int.deepdive'], [
        walk('Raw measurements', '', '', 'renders = [7, 8, 9, 8, 30, 8, 7]\nsessions, crashes = 2500, 10', '', [pattern('data', r'renders\s*=\s*\[', 'Record the measurements.')]),
        walk('Compute and print the sheet', '', '', 'p50 = sorted(renders)[len(renders) // 2]\nprint("project: SpinTech")\nprint("calculations verified:", 2081)\nprint("p50 render:", p50, "ms")\nprint(f"crash-free sessions: {(sessions - crashes) / sessions:.1%}")', '', [out('sheet', 'project: SpinTech\ncalculations verified: 2081\np50 render: 8 ms\ncrash-free sessions: 99.6%')]),
    ]),
    assignment('Speed-up factor', '''
        A query went from 840 ms to 35 ms. Print the speed-up as `24x faster`.
    ''', ['Prints `24x faster`'],
        'before, after = 840, 35\nprint(f"{before // after}x faster")', ['int.deepdive'],
        [out('Prints `24x faster`', '24x faster')], ['before // after.']),
], [('What makes a project deep dive convincing?', 'Clear data flow, a real bug story, and measured results.')])
