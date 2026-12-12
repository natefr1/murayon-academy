"""Computer Science course (v2 lessons, Python). Run: python3 authoring/v2_cs.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='cs', lang='python', file='main.py', probe='print("@@" + repr({}))')
COMMON[:] = [
    mistake(r'^\s*print\s+[^(\s]', 'In Python 3, print needs parentheses: `print("hi")`.'),
    mistake(r'console\.log|System\.out|cout|echo ', 'In Python, show output with `print(...)`.'),
    mistake(r';\s*$', 'Python lines do not end with `;`.'),
]
setattr(v2lib, 'sread', read)

import re, subprocess, tempfile


def pyout(code, stdin=None):
    """Runs reference Python code and returns its output (used as the expected output)."""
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


for f in (pyout, pread, pwalks, passign):
    setattr(v2lib, f.__name__, f)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'csc', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
# Type-along goals show the program's final output: take it from the last output check so it is always exact.
for _l in LESSONS:
    for _st in _l['steps']:
        if _st['type'] == 'type':
            _outs = [c['expect'] for w in _st['steps'] for c in w['checks'] if c['kind'] == 'output']
            if _outs:
                _block = '```\n' + _outs[-1] + '\n```'
                _st['goal'] = re.sub(r'```[\s\S]*?```', lambda m: _block, _st['goal']) if '```' in _st['goal'] else _st['goal'] + '\n\n' + _block
write_course()
