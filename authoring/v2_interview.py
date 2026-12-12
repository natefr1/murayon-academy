"""Interview Prep course (v2 lessons, Python). Run: python3 authoring/v2_interview.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='interview', lang='python', file='main.py', probe='print("@@" + repr({}))')
COMMON[:] = [
    mistake(r'^\s*print\s+[^(\s]', 'In Python 3, print needs parentheses: `print("hi")`.'),
    mistake(r'console\.log|System\.out|cout|echo ', 'In Python, show output with `print(...)`.'),
    mistake(r';\s*$', 'Python lines do not end with `;`.'),
]
setattr(v2lib, 'sread', read)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'intv', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
