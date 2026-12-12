"""Java course (v2 lessons). Run: python3 authoring/v2_java.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='java', lang='java', file='Main.java', probe='')
COMMON[:] = [
    mistake(r'\bsystem\.out|System\.Out|System\.out\.Println', 'It is `System.out.println(...)`: capital S, lowercase out and println.'),
    mistake(r'console\.log|\bprint\(', 'Show output with `System.out.println(...)`.'),
    mistake(r'\bstring\s+\w+\s*=', '`String` starts with a capital S.'),
]


def _ind(code, n=4):
    return '\n'.join((' ' * n + x) if x else x for x in code.split('\n'))


def jread(title, body, output=None, pre=(), imports=(), intro=None, stdin=None, throws=None):
    """A read-along that is a whole program: imports, class Main, helpers (pre), then main's body."""
    lines = [line(f'import {i};', '') for i in imports]
    lines.append(line('public class Main {', 'Every Java program lives in a class; the file is Main.java.' if not pre else ''))
    for l in pre:
        l = dict(l); l['code'] = _ind(l['code']); lines.append(l)
    lines.append(line('    public static void main(String[] args)' + (f' throws {throws}' if throws else '') + ' {', '`throws Exception`: these calls can throw checked exceptions.' if throws else ''))
    for l in body:
        l = dict(l); l['code'] = _ind(l['code'], 8); lines.append(l)
    lines.append(line('    }', ''))
    lines.append(line('}', ''))
    return read(title, lines, output=output, intro=intro, stdin=stdin)


def M(code):
    """A member of class Main (method, nested record/class), indented."""
    return _ind(code)


def JMAIN(body):
    """The final type-along line: main plus the closing brace of class Main."""
    return '    public static void main(String[] args) {\n' + _ind(body, 8) + '\n    }\n}'


def jstart(*imports):
    return ''.join(f'import {i};\n' for i in imports) + ('\n' if imports else '') + 'public class Main {'


def jprog(members, body, imports=()):
    return jstart(*imports) + '\n' + (M(members) + '\n\n' if members else '') + JMAIN(body)


for f in (jread, M, JMAIN, jstart, jprog, _ind):
    setattr(v2lib, f.__name__, f)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'java', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
