"""Bash course (v2 lessons). Run: python3 authoring/v2_bash.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='bash', lang='bash', file='main.sh', probe='')
COMMON[:] = [
    mistake(r'\bprint\(|console\.log|printf\(', 'In Bash, print with `echo "text"` (no parentheses).'),
    mistake(r'^\s*\w+\s+=\s', 'No spaces around `=` in Bash: `name=value`.'),
]


def sread(title, lines, output=None, intro=None, stdin=None):
    """A read-along of a Bash script; `lines` are line(...) dicts."""
    return read(title, lines, output=output, intro=intro, stdin=stdin)


setattr(v2lib, 'sread', sread)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sh', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
