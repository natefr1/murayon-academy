"""Shared helpers for writing v2 lessons in any language.

A course script sets COURSE, execs its module files (which call lesson(...)), then calls write_course().
Lesson shape: (teach, read)+ -> quiz -> type-along -> assignment. Teach <= 120 words.
Assignments use only what the type-along practised (the content checker enforces it)."""
import json, os, glob, textwrap

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'academy-content')

COURSE = {'id': '', 'lang': '', 'file': '', 'probe': None}   # set by the course script
CONCEPTS = {}
LESSONS = []
MOD = ['']
COMMON = []   # mistakes added to every walkthrough step of this course


def d(s): return textwrap.dedent(s).strip('\n')


def teach(title, body, code=None):
    s = {'type': 'teach', 'title': title, 'body': d(body)}
    if code: s['code'] = d(code)
    return s


def read(title, lines, output=None, intro=None, stdin=None):
    s = {'type': 'read', 'title': title, 'lines': lines}
    if output is not None: s['output'] = output
    if intro: s['intro'] = d(intro)
    if stdin is not None: s['stdin'] = stdin
    return s


def line(code, explain, predict=None):
    l = {'code': code, 'explain': d(explain)}
    if predict: l['predict'] = {'question': predict[0], 'options': predict[1], 'answer': predict[2], 'why': d(predict[3])}
    return l


def quiz(*qs):
    return {'type': 'quiz', 'questions': [dict(q=q[0], options=q[1], answer=q[2], why=d(q[3]), **({'code': d(q[4])} if len(q) > 4 else {})) for q in qs]}


def out(name, expect, stdin=None):
    c = {'kind': 'output', 'name': name, 'expect': expect}
    if stdin is not None: c['stdin'] = stdin
    return c


def probe(name, expr, expect, say, stdin=None):
    """Appends COURSE['probe'].format(expr) to the learner's code; its @@ lines are compared with `expect`."""
    c = {'kind': 'probe', 'name': name, 'probe': COURSE['probe'].format(expr), 'expect': expect, 'say': say}
    if stdin is not None: c['stdin'] = stdin
    return c


def pattern(name, regex, say):
    return {'kind': 'pattern', 'name': name, 'regex': regex, 'say': say}


def runs(name='runs'):
    return {'kind': 'runs', 'name': name}


def mistake(regex, say): return {'regex': regex, 'say': say}


def walk(goal, why, hint, code_line, explain, checks, mistakes=()):
    return {'goal': d(goal), 'why': d(why), 'hint': d(hint), 'line': code_line, 'explain': d(explain),
            'checks': checks, 'mistakes': list(mistakes) + COMMON}


def typealong(title, goal, uses, steps, start=''):
    return {'type': 'type', 'title': title, 'goal': d(goal), 'file': COURSE['file'], 'start': start, 'uses': uses, 'steps': steps}


def assignment(title, prompt, reqs, solution, uses, checks, hints, start=''):
    return {'type': 'assignment', 'title': title, 'prompt': d(prompt), 'requirements': reqs, 'file': COURSE['file'], 'start': start,
            'solution': d(solution) + '\n', 'uses': uses, 'checks': checks, 'hints': hints}


def lesson(n, title, minutes, teaches, steps, cards=(), packages=()):
    m = MOD[0]
    LESSONS.append({'id': f'{m}-l{n:02d}', 'course': COURSE['id'], 'module': m, 'title': title, 'minutes': minutes,
                    'lang': COURSE['lang'], 'teaches': teaches, 'steps': steps,
                    'cards': [{'front': a, 'back': b} for a, b in cards], **({'packages': list(packages)} if packages else {})})


def include(here, *names):
    """Exec module files (which call lesson(...)) in this namespace, in order."""
    g = globals()
    for n in names:
        exec(open(os.path.join(os.path.dirname(here), n)).read(), g)


def write_course(summaries=None):
    cid = COURSE['id']
    cf = f'{ROOT}/{cid}/course.json'
    c = json.load(open(cf))
    for m in c['modules']:
        m['lessons'] = [l['id'] for l in LESSONS if l['module'] == m['id']]
        if summaries and m['id'] in summaries:
            m['summary'] = summaries[m['id']]
    json.dump(c, open(cf, 'w'), indent=2, ensure_ascii=False)
    os.makedirs(f'{ROOT}/{cid}/lessons', exist_ok=True)
    for f in glob.glob(f'{ROOT}/{cid}/lessons/*.json'):
        os.remove(f)
    json.dump(CONCEPTS, open(f'{ROOT}/{cid}/concepts.json', 'w'), indent=2, ensure_ascii=False)
    for l in LESSONS:
        json.dump(l, open(f"{ROOT}/{cid}/lessons/{l['id']}.json", 'w'), indent=2, ensure_ascii=False)
    print(len(LESSONS), cid, 'lessons')
