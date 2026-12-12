"""C++ course (v2 lessons). Run: python3 authoring/v2_cpp.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='cpp', lang='cpp', file='main.cpp', probe='')
COMMON[:] = [
    mistake(r'(^|[^:\w])cout\b', 'Write `std::cout` (cout lives in the `std` namespace).'),
    mistake(r'\bprint\(|console\.log', 'Show output with `std::cout << ... << "\\n";`.'),
    mistake(r'#include\s*"iostream"', 'Standard headers use angle brackets: `#include <iostream>`.'),
]


def _ind(code, n=4):
    return '\n'.join((' ' * n + x) if x else x for x in code.split('\n'))


def cread(title, body, output=None, inc=('iostream',), pre=(), intro=None, stdin=None, post=()):
    """A read-along that is a whole program: includes, optional code before main, then main's body."""
    lines = [line(f'#include <{h}>', '') for h in inc]
    lines += list(pre)
    lines.append(line('int main() {', 'Every C++ program starts in `main`.' if not pre else ''))
    for l in body:
        l = dict(l)
        l['code'] = _ind(l['code'])
        lines.append(l)
    lines.append(line('}', ''))
    lines += list(post)
    return read(title, lines, output=output, intro=intro, stdin=stdin)


def MAIN(body):
    """The final type-along line: a whole main function."""
    return 'int main() {\n' + _ind(body) + '\n}'


def prog(code, inc=('iostream',)):
    return '\n'.join(f'#include <{h}>' for h in inc) + '\n\n' + code


def head(*inc):
    return '\n'.join(f'#include <{h}>' for h in inc) + '\n'


for f in (cread, MAIN, prog, head, _ind):
    setattr(v2lib, f.__name__, f)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cpp', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
