"""CSS course (v2 lessons). The Academy's CSS runner prints each rule with its specificity and,
for `/* @test path */` comments, the winning value of every property for that element.
Expected outputs are produced by running that same runner (authoring/../app/src-tauri/src/runners/css.mjs).
Run: python3 authoring/v2_css.py"""
import os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='css', lang='css', file='style.css', probe='')
COMMON[:] = [
    mistake(r'^\s*[a-z-]+\s*=\s*', 'CSS declarations use a colon: `color: red;`.'),
    mistake(r'print\(|console\.log', 'CSS has no print: rules describe how elements look.'),
]

RUNNER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app', 'src-tauri', 'src', 'runners', 'css.mjs')


def css_out(code):
    """Runs the Academy CSS runner on `code` and returns its stdout (the expected output)."""
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'style.css')
        open(p, 'w').write(code)
        r = subprocess.run(['node', RUNNER, p], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f'CSS runner failed on reference code:\n{code}\n{r.stderr}')
        return r.stdout.strip()


def cread(title, lines, intro=None):
    """A read-along whose output is the runner's output for the joined lines."""
    return read(title, lines, output=css_out('\n'.join(l['code'] for l in lines)), intro=intro)


def cwalks(start, steps):
    """steps: (goal, why, code_line, explain, extra_checks). Each step gets an output check for the file so far."""
    out_steps, code = [], start
    for i, (goal, why, ln, explain, extra) in enumerate(steps):
        code = code + ln + '\n'
        out_steps.append(walk(goal, why, '', ln, explain, [out(f'step{i + 1}', css_out(code))] + list(extra)))
    return out_steps


def cassign(title, prompt, req, solution, uses, hints, start='', extra=()):
    return assignment(title, prompt, [req] + [e['name'] for e in extra], solution, uses, [out(req, css_out(solution))] + list(extra), hints, start=start)


for f in (css_out, cread, cwalks, cassign):
    setattr(v2lib, f.__name__, f)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cssc', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
# Show the final runner output in each type-along goal.
import re as _re
for _l in LESSONS:
    for _st in _l['steps']:
        if _st['type'] == 'type':
            _outs = [c['expect'] for w in _st['steps'] for c in w['checks'] if c['kind'] == 'output']
            if _outs and '```' not in _st['goal']:
                _st['goal'] += '\n\nFinal output:\n\n```\n' + _outs[-1] + '\n```'
write_course()
