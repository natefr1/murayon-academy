"""HTML course (v2 lessons). The Academy's HTML runner prints a page as an outline. Run: python3 authoring/v2_html.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='html', lang='html', file='index.html', probe='')
COMMON[:] = [
    mistake(r'<\s+\w', 'No space after `<` in a tag: write `<p>`.'),
    mistake(r'print\(|console\.log', 'HTML has no print: the content between tags is what shows.'),
]

def page(body, title='Page', head=''):
    """A complete HTML document around `body` (a string)."""
    return f'<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title>{title}</title>{head}\n</head>\n<body>\n{body}\n</body>\n</html>'

def hstart(title='Page', head=''):
    """Start of a page for type-alongs: everything up to and including <body>."""
    return f'<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title>{title}</title>{head}\n</head>\n<body>\n'

END = '</body>\n</html>'

for f in (page, hstart):
    setattr(v2lib, f.__name__, f)
setattr(v2lib, 'END', END)
setattr(v2lib, 'sread', read)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'htmlc', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
