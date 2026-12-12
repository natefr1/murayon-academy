"""Swift course (v2 lessons). Run: python3 authoring/v2_swift.py

main.swift allows top-level code, so programs need no main function.
Modules 10-18 (SwiftUI and Apple platforms) teach the UI code in teach steps and
run their labs on the model layer (plain Swift + Foundation), which works on Windows too.
"""
import os, sys, warnings
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
warnings.filterwarnings('ignore', category=SyntaxWarning)  # Swift's \( interpolation inside Python strings
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='swift', lang='swift', file='main.swift', probe='')
COMMON[:] = [
    mistake(r'console\.log|System\.out|println!?\s*\(|std::cout', 'Swift prints with `print(value)`.'),
    mistake(r'\blet\s+mut\b|\bvar\s+\w+\s*:=', 'Swift uses `let` for constants and `var` for variables: `var count = 0`.'),
    mistake(r';\s*$', 'Swift lines don\'t need semicolons.'),
]


def W(goal, code_line, checks, explain='', why='', hint=''):
    """One type-along step."""
    return walk(goal, why, hint, code_line, explain, checks)


def sread(title, lines, output, intro=None, stdin=None):
    return read(title, lines, output=output, intro=intro, stdin=stdin)


def MAC(body):
    """Marks SwiftUI/Apple-only code shown in a teach step."""
    return d(body) + '\n\n> **MAC**: this code needs macOS with Xcode (or the cloud Mac runner). The lab below runs everywhere.'


for f in (W, sread, MAC):
    setattr(v2lib, f.__name__, f)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'swift', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
