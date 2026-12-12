"""JavaScript course (v2 lessons). Run: python3 authoring/v2_javascript.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='javascript', lang='javascript', file='main.js', probe='console.log("@@" + JSON.stringify({}));')
COMMON[:] = [
    mistake(r'console\.log\(\s*[A-Za-z]+(\s+[A-Za-z]+)+\s*\)', 'Text needs quotes around it. Without quotes, JavaScript treats the words as names of variables.'),
    mistake(r'\bConsole\.|console\.Log\(', 'JavaScript is case-sensitive: it is `console.log`, all lowercase.'),
    mistake(r'"[^"\n]*\'\s*\)|\'[^\'\n]*"\s*\)', 'The quotes don\'t match. Start and end the text with the same kind of quote.'),
    mistake(r'\bprint\(', 'In JavaScript you show output with `console.log(...)`, not `print`.'),
]

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'js', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course({'js-m01': 'console.log, strings, comments, const and let, numbers, joining text, template literals, types'})
