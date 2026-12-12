# Interview Module 16: behavioural interviews.
MOD[0] = 'int-m16'

CONCEPTS.update({
    'int.star': 'STAR stories',
    'int.storybank': 'a story bank mapped to common questions',
    'int.questions': 'questions to ask and following up',
})

lesson(1, 'STAR stories', 12, ['int.star'], [
    teach('Situation, Task, Action, Result', '''
        Behavioural questions ("tell me about a time you…") are scored on structure and evidence. Answer with **STAR**:

        - **Situation**: one or two sentences of context
        - **Task**: what you were responsible for
        - **Action**: what **you** did (most of the answer, say "I", not "we")
        - **Result**: the outcome, with a number if possible, and what you learned

        Aim for about two minutes.
    '''),
    sread('A STAR outline', [
        line('story = {"S": "TMS site was slow on phones", "T": "I owned the frontend", "A": "I profiled it and lazy-loaded images", "R": "load time fell from 6s to 1.8s"}', ''),
        line('for k in "STAR": print(k + ":", story[k])', '', ('Which part should be longest when spoken?', ['Action', 'Situation'], 0, '')),
    ], output='S: TMS site was slow on phones\nT: I owned the frontend\nA: I profiled it and lazy-loaded images\nR: load time fell from 6s to 1.8s'),
    teach('Quantify results', '''
        "Faster" is weak; "6s to 1.8s, a 70% drop" is strong. Count users, time saved, money, errors avoided.
    '''),
    sread('Percent improvement', [
        line('before, after = 6.0, 1.8', ''),
        line('print(f"{(before - after) / before:.0%} faster")', '', ('What prints?', ['`70% faster`', '`30% faster`'], 0, '')),
    ], output='70% faster'),
    quiz(
        ('Which STAR part matters most?', ['Action', 'Situation'], 0, ''),
        ('"We fixed it" or "I fixed it"?', ['Say what you did: "I"', '"We" always'], 0, ''),
    ),
    typealong('STAR formatter', '''
        ```
        Situation: Trading bot missed fills during news spikes
        Task: I was responsible for the execution layer
        Action: I added a ZeroMQ queue and backpressure
        Result: missed fills dropped 92%
        ```
    ''', ['int.star'], [
        walk('Store a story as a dict', '', '', 'story = {\n    "Situation": "Trading bot missed fills during news spikes",\n    "Task": "I was responsible for the execution layer",\n    "Action": "I added a ZeroMQ queue and backpressure",\n    "Result": "missed fills dropped 92%",\n}', '', [pattern('story', r'"Situation":', 'Write the story.')]),
        walk('Print it in STAR order', '', '', 'for part in ["Situation", "Task", "Action", "Result"]:\n    print(f"{part}: {story[part]}")', '', [out('star', 'Situation: Trading bot missed fills during news spikes\nTask: I was responsible for the execution layer\nAction: I added a ZeroMQ queue and backpressure\nResult: missed fills dropped 92%')]),
    ]),
    assignment('Missing part', '''
        A story dict has keys `S`, `T`, `R` but no `A`. Print which STAR parts are missing: `['A']`.
    ''', ["Prints `['A']`"],
        'story = {"S": "x", "T": "y", "R": "z"}\nprint([k for k in "STAR" if k not in story])', ['int.star'],
        [out("Prints `['A']`", "['A']")], ['Check each letter.']),
], [('What does STAR stand for?', 'Situation, Task, Action, Result.')])

lesson(2, 'Story bank', 15, ['int.storybank'], [
    teach('Prepare 6-8 stories', '''
        Most behavioural questions map to a few themes: **conflict**, **failure**, **leadership**, **ambiguity**, **impact**, **learning fast**, **customer focus**. Prepare 6-8 STAR stories from your projects, jobs and school, and tag each with the themes it covers. One good story can answer several questions.
    '''),
    sread('Tagging stories', [
        line('bank = {"rx7 site rebuild": {"impact", "ambiguity"}, "bot outage": {"failure", "learning"}, "team project": {"conflict", "leadership"}}', ''),
        line('need = "failure"', ''),
        line('print([s for s, tags in bank.items() if need in tags])', '', ('Which story covers failure?', ['bot outage', 'team project'], 0, '')),
    ], output="['bot outage']"),
    teach('Coverage check', '''
        List the common themes and make sure every one has at least one story. Gaps are what you prepare next.
    '''),
    sread('Gaps', [
        line('themes = {"conflict", "failure", "leadership", "ambiguity", "impact"}', ''),
        line('covered = {"impact", "ambiguity", "failure"}', ''),
        line('print(sorted(themes - covered))', '', ('What is missing?', ["`['conflict', 'leadership']`", '`[]`'], 0, '')),
    ], output="['conflict', 'leadership']"),
    quiz(
        ('How many stories should you prepare?', ['About 6-8', 'One'], 0, ''),
        ('Can one story answer several questions?', ['Yes, if it covers several themes', 'No'], 0, ''),
    ),
    typealong('Pick the best story', '''
        ```
        Q: Tell me about a time you failed -> bot outage
        Q: Tell me about a conflict -> team project
        ```
    ''', ['int.storybank'], [
        walk('A story bank and question themes', '', '', 'bank = {\n    "rx7 site rebuild": {"impact", "ambiguity"},\n    "bot outage": {"failure", "learning"},\n    "team project": {"conflict", "leadership"},\n}\nquestions = {"Tell me about a time you failed": "failure", "Tell me about a conflict": "conflict"}', '', [pattern('bank', r'bank\s*=\s*\{', 'Create the bank.')]),
        walk('Match each question to the first story with its theme', '', '', 'for q, theme in questions.items():\n    pick = next(s for s, tags in bank.items() if theme in tags)\n    print(f"Q: {q} -> {pick}")', '`next(...)` returns the first match.', [out('match', 'Q: Tell me about a time you failed -> bot outage\nQ: Tell me about a conflict -> team project')]),
    ]),
    assignment('Most versatile', '''
        From `{"a": {"x", "y", "z"}, "b": {"x"}, "c": {"y", "z"}}`, print the story covering the most themes: `a`.
    ''', ['Prints `a`'],
        'bank = {"a": {"x", "y", "z"}, "b": {"x"}, "c": {"y", "z"}}\nprint(max(bank, key=lambda s: len(bank[s])))', ['int.storybank'],
        [out('Prints `a`', 'a')], ['max by number of tags.']),
], [('What is a story bank?', 'A set of prepared STAR stories tagged by the themes they cover.')])

lesson(3, 'Asking good questions', 12, ['int.questions'], [
    teach('The interview is two-way', '''
        End every interview with 2-3 thoughtful questions. Good ones show you think about the work:

        - "What does success look like in the first 90 days?"
        - "What's the hardest technical problem the team solved recently?"
        - "How are decisions made when engineers disagree?"

        Avoid questions answered on the careers page. Afterwards, send a short thank-you that references something specific.
    '''),
    sread('Filtering questions', [
        line('qs = ["What is the salary?", "What does success look like in 90 days?", "What is the hardest problem you solved recently?"]', ''),
        line('good = [q for q in qs if "salary" not in q.lower()]', 'Salary talk belongs with the recruiter.'),
        line('print(len(good))', '', ('How many to ask the engineer?', ['2', '3'], 0, '')),
    ], output='2'),
    teach('Following up', '''
        A follow-up email within a day: thank them, mention one specific topic from the conversation, and restate your interest in one line.
    '''),
    sread('Thank-you note', [
        line('name, topic = "Jordan", "the ZeroMQ order router"', ''),
        line('print(f"Hi {name}, thanks for today. I enjoyed discussing {topic}, and I\'m excited about the role.")', '', ('What makes it specific?', ['It names the topic discussed', 'It is short'], 0, '')),
    ], output="Hi Jordan, thanks for today. I enjoyed discussing the ZeroMQ order router, and I'm excited about the role."),
    quiz(
        ('How many questions to prepare for the end?', ['2-3', 'None'], 0, ''),
        ('A good follow-up email includes?', ['A specific reference to the conversation', 'Your full résumé'], 0, ''),
    ),
    typealong('Question picker', '''
        ```
        1. What does success look like in the first 90 days?
        2. How are decisions made when engineers disagree?
        ```
    ''', ['int.questions'], [
        walk('Candidate questions with a flag for "answered on the website"', '', '', 'questions = [\n    ("What does your company do?", True),\n    ("What does success look like in the first 90 days?", False),\n    ("How are decisions made when engineers disagree?", False),\n]', '', [pattern('qs', r'questions\s*=\s*\[', 'List the questions.')]),
        walk('Print only the ones not already answered online, numbered', '', '', 'n = 0\nfor q, answered in questions:\n    if not answered:\n        n += 1\n        print(f"{n}. {q}")', '', [out('picker', '1. What does success look like in the first 90 days?\n2. How are decisions made when engineers disagree?')]),
    ]),
    assignment('Thank-you generator', '''
        Write `thanks(name, topic)` returning `Thanks, NAME! I enjoyed talking about TOPIC.` and print it for `"Sam"` and `"latency budgets"`.
    ''', ['Prints `Thanks, Sam! I enjoyed talking about latency budgets.`'],
        'def thanks(name, topic):\n    return f"Thanks, {name}! I enjoyed talking about {topic}."\n\nprint(thanks("Sam", "latency budgets"))', ['int.questions'],
        [out('Prints `Thanks, Sam! I enjoyed talking about latency budgets.`', 'Thanks, Sam! I enjoyed talking about latency budgets.')], ['f-string.']),
], [('Why ask questions at the end?', 'It shows engagement and helps you judge the role.')])
