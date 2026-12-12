"""Lua course (v2 lessons). Run: python3 authoring/v2_lua.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='lua', lang='lua', file='main.lua', probe='')
COMMON[:] = [
    mistake(r'console\.log|printf\(|\becho\b', 'In Lua, print with `print(...)`.'),
    mistake(r'!=', 'Lua spells "not equal" as `~=`.'),
    mistake(r'\+\+|\+=', 'Lua has no `++` or `+=`: write `x = x + 1`.'),
    mistake(r'\)\s*\{\s*$', 'Lua blocks use `then`/`do` ... `end`, not braces.'),
]

setattr(v2lib, 'sread', read)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lua', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
