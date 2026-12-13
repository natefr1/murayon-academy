"""Shared helpers for courses whose labs are Python programs (the Mathematics Academy).

Expected outputs are produced by running the reference code, and drill answers are computed from
Python expressions, so no number in a lesson is typed in by hand.
Usage in a course script:  from pymath import *;  setup('math100', 'm100c');  ... run()
"""
import math, os, re, subprocess, sys, tempfile
from fractions import Fraction  # noqa: F401  (available to drill expressions)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

_DIR = ['']


def setup(course_id, folder):
    COURSE.update(id=course_id, lang='python', file='main.py', probe='print("@@" + repr({}))')
    COMMON[:] = [
        mistake(r'^\s*print\s+[^(\s]', 'In Python 3, print needs parentheses: `print(x)`.'),
        mistake(r'\^', 'In Python, `^` is not a power. Use `**`: `2 ** 10`.'),
        mistake(r';\s*$', 'Python lines do not end with `;`.'),
    ]
    _DIR[0] = folder


def pyout(code, stdin=None):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'main.py')
        open(p, 'w').write(code)
        r = subprocess.run([sys.executable, '-X', 'utf8', p], capture_output=True, text=True, input=stdin, cwd=d, timeout=60)
        if r.returncode != 0:
            raise SystemExit(f'reference code failed:\n{code}\n{r.stderr}')
        return r.stdout.strip()


def pread(title, lines, intro=None):
    return read(title, lines, output=pyout('\n'.join(l['code'] for l in lines)), intro=intro)


def pwalks(start, steps):
    """steps: (goal, why, code_line, explain). Each step is checked against the output of the file so far."""
    res, code = [], start
    for i, (goal, why, ln, explain) in enumerate(steps):
        code = code + ln + '\n'
        o = pyout(code)
        if o and o != pyout(code[:len(code) - len(ln) - 1]):
            chk = out(f'step{i + 1}', o)
        else:
            first = ln.strip().split('\n')[0]
            chk = pattern(f'step{i + 1}', re.escape(first).replace('\\ ', '\\s+'), 'Write the line shown in the goal.')
        res.append(walk(goal, why, '', ln, explain, [chk]))
    return res


def passign(title, prompt, req, solution, uses, hints, start=''):
    return assignment(title, prompt, [req], solution, uses, [out(req, pyout(solution))], hints, start=start)


_ENV = {'math': math, 'Fraction': Fraction, 'sqrt': math.sqrt, 'pi': math.pi, 'log10': math.log10, 'log': math.log}


def P(q, expr, method, tol=0, unit=None, eq=None):
    assert method.strip(), f"drill needs a method hint: {q}"
    """One drill problem. `expr` is a Python expression (string) or a number; the answer is computed.
    `eq` is the original equation written as 'left == right' in x; generation fails unless the answer satisfies it."""
    ans = eval(expr, _ENV) if isinstance(expr, str) else expr
    ans = float(ans)
    if not math.isfinite(ans):
        raise SystemExit(f'drill answer is not finite: {q}')
    if eq is not None:
        left, right = eq.split('==')
        env = dict(_ENV, x=ans)
        if abs(eval(left, env) - eval(right, env)) > 1e-9 * max(1, abs(ans)):
            raise SystemExit(f'drill answer {ans} does not satisfy {eq}: {q}')
    return {'q': d(q), 'answer': round(ans, 10), 'tol': tol, **({'unit': unit} if unit else {}), 'method': d(method)}


def drill(title, problems, intro=None):
    s = {'type': 'drill', 'title': title, 'problems': problems}
    if intro:
        s['intro'] = d(intro)
    return s


def run():
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), _DIR[0], 'x')
    v2lib.include(here, *sorted(f for f in os.listdir(os.path.dirname(here)) if f.startswith('m') and f.endswith('.py')))
    for l in LESSONS:
        for st in l['steps']:
            if st['type'] == 'type':
                outs = [c['expect'] for w in st['steps'] for c in w['checks'] if c['kind'] == 'output']
                if outs:
                    block = '```\n' + outs[-1] + '\n```'
                    st['goal'] = re.sub(r'```[\s\S]*?```', lambda m: block, st['goal']) if '```' in st['goal'] else st['goal'] + '\n\n' + block
    write_course()


_N = [0]


def M(module_id, concepts):
    """Start a module: sets the module id and registers its concepts."""
    MOD[0] = module_id
    _N[0] = 0
    CONCEPTS.update(concepts)


def R(title, code, predict=None):
    """A read-along from a code block. A trailing `  ## note` on a line becomes that line's explanation.
    predict = (line_index, question, options, answer_index, why)."""
    lines = []
    for i, raw in enumerate(d(code).split('\n')):
        c, _, ex = raw.partition('  ## ')
        pr = predict[1:] if predict and predict[0] == i else None
        lines.append(line(c.rstrip(), ex.strip(), pr))
    return pread(title, lines)


def L(title, minutes, teaches, pairs, drills, quizzes, walk, assign, card, uses=None):
    """A complete lesson in the standard shape.
    pairs:   [(teach_title, teach_text, read_title, read_code[, predict]), ...]
    drills:  [P(...), ...] or []
    quizzes: [(question, options, answer, why), ...]
    walk:    (title, [(goal, code), ...])
    assign:  (title, prompt, solution, hint): the requirement is the program's actual output
    card:    (front, back)"""
    _N[0] += 1
    steps = []
    for pr in pairs:
        steps += [teach(pr[0], pr[1]), R(pr[2], pr[3], pr[4] if len(pr) > 4 else None)]
    if drills:
        steps.append(drill('Practice', drills))
    steps.append(quiz(*quizzes))
    steps.append(typealong(walk[0], '```\n```', uses or teaches, pwalks('', [(g, '', c, '') for g, c in walk[1]])))
    at, ap, asol, ah = assign
    o = pyout(d(asol))
    req = f'Prints `{o}`' if o and '\n' not in o and len(o) <= 70 and '`' not in o else 'Prints the expected output'
    steps.append(passign(at, ap, req, d(asol), teaches, [ah]))
    lesson(_N[0], title, minutes, teaches, steps, [card])


for f in (pyout, pread, pwalks, passign, P, drill, M, R, L):
    setattr(v2lib, f.__name__, f)
