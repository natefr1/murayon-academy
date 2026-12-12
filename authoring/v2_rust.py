"""Rust course (v2 lessons). Run: python3 authoring/v2_rust.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='rust', lang='rust', file='main.rs', probe='')
COMMON[:] = [
    mistake(r'\bprintln\s*\(', 'println is a macro: write `println!(...)` with the `!`.'),
    mistake(r'console\.log|\bprint\(|std::cout', 'Print with `println!("{}", value);`.'),
    mistake(r'\bString\s+\w+\s*=', 'Rust declares variables with `let name: Type = value;`.'),
]


def _ind(code, n=4):
    return '\n'.join((' ' * n + x) if x else x for x in code.split('\n'))


def rread(title, body, output=None, pre=(), uses=(), intro=None, stdin=None):
    """A read-along that is a whole program: use lines, items before main (pre), then main's body."""
    lines = [line(f'use {u};', '') for u in uses]
    lines += list(pre)
    lines.append(line('fn main() {', 'Every Rust program starts in `main`.' if not pre else ''))
    for l in body:
        l = dict(l); l['code'] = _ind(l['code']); lines.append(l)
    lines.append(line('}', ''))
    return read(title, lines, output=output, intro=intro, stdin=stdin)


def RMAIN(body):
    return 'fn main() {\n' + _ind(body) + '\n}'


def rstart(*uses):
    return ''.join(f'use {u};\n' for u in uses)


def rprog(items, body, uses=()):
    return rstart(*uses) + ('\n' if uses else '') + (items + '\n\n' if items else '') + RMAIN(body)


for f in (rread, RMAIN, rstart, rprog, _ind):
    setattr(v2lib, f.__name__, f)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rust', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
