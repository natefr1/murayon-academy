"""TypeScript course (v2 lessons). Run: python3 authoring/v2_typescript.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='typescript', lang='typescript', file='main.ts', probe='console.log("@@" + JSON.stringify({}));')
COMMON[:] = [
    mistake(r':\s*(Number|String|Boolean)\b', 'Use the lowercase primitive types: `number`, `string`, `boolean`.'),
    mistake(r'\bany\b', '`any` switches off type checking. Use a real type (or `unknown`).'),
    mistake(r'\bprint\(', 'Show output with `console.log(...)`.'),
]

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ts', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
