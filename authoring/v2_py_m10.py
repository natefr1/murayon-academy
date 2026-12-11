# Python Module 10: modules and package development. Executed inside v2_python.py.
MOD[0] = 'py-m10'

CONCEPTS.update({
    'py.import': 'import: using the standard library',
    'py.from-import': 'from ... import ... and aliases',
    'py.main-guard': 'your own modules and if __name__ == "__main__"',
    'py.package': 'packages: folders with __init__.py',
    'py.venv': 'virtual environments',
    'py.pip': 'pip and requirements files',
    'py.pyproject': 'pyproject.toml',
})

# ---------------------------------------------------------------- 1
lesson(1, 'import and the standard library', 12, ['py.import'], [
    teach('Code that ships with Python', '''
        Python comes with a huge **standard library**: modules for maths, dates, files, the web and more. `import` loads one:

        ```python
        import math
        print(math.sqrt(16))   # 4.0
        ```

        Use the module name, a dot, then what you want from it. You've already used `json`, `csv` and `functools` this way.
    '''),
    read('Using math', [
        line('import math', 'Loads the math module.'),
        line('print(math.pi)', 'A value stored in the module.'),
        line('print(math.ceil(4.1))', '`ceil` rounds **up** to a whole number.', ('What does this show?', ['`4`', '`5`'], 1, '')),
    ], output='3.141592653589793\n5'),
    teach('random, made repeatable', '''
        `random` gives random numbers. `random.seed(n)` makes the sequence repeatable, which is essential for testing and simulations:

        ```python
        import random
        random.seed(1)
        print(random.randint(1, 6))   # same result every run
        ```

        `randint(a, b)` includes both ends.
    '''),
    read('A seeded dice roll', [
        line('import random', ''),
        line('random.seed(42)', 'Same seed → same numbers every time.'),
        line('roll = random.randint(1, 6)', ''),
        line('print(1 <= roll <= 6)', 'Python allows chained comparisons.', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('How do you use `sqrt` after `import math`?', ['`sqrt(9)`', '`math.sqrt(9)`'], 1, ''),
        ('What does `random.seed` do?', ['Makes numbers truly random', 'Makes the random sequence repeatable'], 1, ''),
    ),
    typealong('Wheel maths', '''
        We'll work out a wheel's circumference with `math` and round it up:

        ```
        2043
        ```
    ''', ['py.import', 'py.variable', 'py.math', 'py.print'], [
        bwalk('Import `math`', '', '', 'import math', '', [pattern('import math', r'(?m)^import\s+math\s*$', 'Write `import math`.')]),
        bwalk('Store `650` (diameter in mm) in `d`', '', '', 'd = 650', '', [probe('d', 'd', '650', 'Write `d = 650`.')]),
        bwalk('Show the circumference (`math.pi * d`) rounded up with `math.ceil`', '', '', 'print(math.ceil(math.pi * d))', '', [out('2043', '2043')]),
    ]),
    assignment('Square root', '''
        Import `math`. Store `144` in `area` and show `math.sqrt(area)`, then `math.ceil(2.01)`.
    ''', ['Shows `12.0` then `3`', 'Uses the math module'],
        'import math\narea = 144\nprint(math.sqrt(area))\nprint(math.ceil(2.01))', ['py.import', 'py.variable', 'py.print'],
        [out('Shows `12.0` then `3`', '12.0\n3'), pattern('Uses the math module', r'math\.sqrt\(', 'Use `math.sqrt`.')],
        ['Module name, dot, function.']),
], [('What is the standard library?', 'Modules that ship with Python, loaded with import.')])

# ---------------------------------------------------------------- 2
lesson(2, 'from-import and aliases', 12, ['py.from-import'], [
    teach('Importing just what you need', '''
        `from module import name` brings a name in directly, so no module prefix:

        ```python
        from math import sqrt, pi
        print(sqrt(25))
        ```

        Good for things you use a lot. The trade-off: readers can't see at a glance where `sqrt` came from.
    '''),
    read('Direct names', [
        line('from math import floor, pi', 'Two names at once.'),
        line('print(floor(pi))', '`floor` rounds down.', ('What does this show?', ['`3`', '`4`'], 0, '')),
    ], output='3'),
    teach('Aliases with as', '''
        `as` gives an import a shorter name:

        ```python
        import datetime as dt
        from statistics import mean as avg
        ```

        Some aliases are universal conventions: `import numpy as np`, `import pandas as pd`. You'll meet those in the data module.
    '''),
    read('An alias', [
        line('from statistics import mean as avg', '`mean` is now called `avg` here.'),
        line('print(avg([58, 60, 62]))', '', ('What does this show?', ['`60`', '`180`'], 0, 'The average of the three.')),
    ], output='60'),
    quiz(
        ('After `from math import sqrt`, how do you call it?', ['`math.sqrt(4)`', '`sqrt(4)`'], 1, ''),
        ('What does `import numpy as np` do?', ['Renames numpy to np for this file', 'Installs numpy'], 0, ''),
    ),
    typealong('Lap statistics', '''
        We'll import two functions from `statistics` (one with an alias) and summarise laps:

        ```
        59
        58
        ```
    ''', ['py.from-import', 'py.import', 'py.list', 'py.print'], [
        bwalk('Import `mean` and `median as mid` from `statistics`', '', '', 'from statistics import mean, median as mid', '',
              [pattern('import', r'(?m)^from\s+statistics\s+import\s+mean\s*,\s*median\s+as\s+mid\s*$', 'Write the import line.')]),
        bwalk('Store `[58, 57, 62, 58, 60]` in `laps`', '', '', 'laps = [58, 57, 62, 58, 60]', '', [probe('laps', 'laps', '[58, 57, 62, 58, 60]', 'Store the list.')]),
        bwalk('Show `mean(laps)`, then `mid(laps)`', '', '', 'print(mean(laps))\nprint(mid(laps))', '', [out('stats', '59\n58')]),
    ]),
    assignment('Rounding helpers', '''
        From `math` import `floor` and `ceil as up`. Show `floor(7.9)` then `up(7.1)`.
    ''', ['Shows `7` then `8`', 'Uses from-import with an alias'],
        'from math import floor, ceil as up\nprint(floor(7.9))\nprint(up(7.1))', ['py.from-import', 'py.import', 'py.print'],
        [out('Shows `7` then `8`', '7\n8'), pattern('Uses from-import with an alias', r'from\s+math\s+import[^\n]*ceil\s+as\s+up', 'Import `ceil as up` from math.')],
        ['`from math import floor, ceil as up`']),
], [('from-import vs import?', '`from m import x` lets you write `x` instead of `m.x`.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Your own modules', 15, ['py.main-guard'], [
    teach('Any .py file is a module', '''
        Put functions in `helpers.py` and another file can `import helpers`. That's how big programs are split into manageable files.

        Here, so the checker can run it, we'll **write** the module file from code with `pathlib`, then import it. In a real project you'd just create the file in your editor.
    '''),
    read('Making and importing a module', [
        line('from pathlib import Path', ''),
        line('Path("units.py").write_text("def km(miles):\\n    return miles * 1.6\\n")', 'Creates units.py next to our program.'),
        line('import units', 'Loads it like any module.'),
        line('print(units.km(10))', '', ('What does this show?', ['`16.0`', '`10`'], 0, '')),
    ], output='16.0'),
    teach('if __name__ == "__main__"', '''
        When a file is **run directly**, Python sets its `__name__` to `"__main__"`. When it's **imported**, `__name__` is the module's name.

        So code under this guard only runs when the file is the main program, not when someone imports it:

        ```python
        if __name__ == "__main__":
            print("running as a script")
        ```
    '''),
    read('The guard in action', [
        line('from pathlib import Path', ''),
        line('Path("tool.py").write_text("def hi():\\n    return \\"hi\\"\\nif __name__ == \\"__main__\\":\\n    print(\\"tool run directly\\")\\n")', 'tool.py has a guarded print.'),
        line('import tool', 'Imported, so its __name__ is "tool" and the guarded print does NOT run.'),
        line('print(tool.hi())', '', ('What does the program show?', ['`tool run directly` then `hi`', 'Only `hi`'], 1, '')),
    ], output='hi'),
    quiz(
        ('What is `__name__` when a file is run directly?', ['The file name', '`"__main__"`'], 1, ''),
        ('Why use the main guard?', ['Speed', 'So importing the file doesn\'t run its script code'], 1, ''),
    ),
    typealong('A geometry module', '''
        We'll write a `geometry.py` module, import it, and use it, plus guard our own script code:

        ```
        12
        ```
    ''', ['py.main-guard', 'py.import', 'py.pathlib', 'py.print', 'py.string'], [
        bwalk('Import `Path` and write `geometry.py` containing `def area(w, h):\\n    return w * h\\n`', '', '',
              'from pathlib import Path\nPath("geometry.py").write_text("def area(w, h):\\n    return w * h\\n")', '',
              [probe('module written', 'Path("geometry.py").read_text()', "'def area(w, h):\\n    return w * h\\n'", 'Write the module text exactly.')]),
        bwalk('Import `geometry`', '', '', 'import geometry', '', [probe('imported', 'geometry.area(2, 2)', '4', 'Write `import geometry`.')]),
        bwalk('Under a main guard, show `geometry.area(3, 4)`', 'Our script code only runs when this file is the main program.', '',
              'if __name__ == "__main__":\n    print(geometry.area(3, 4))', '', [out('12', '12')]),
    ]),
    assignment('Greeting module', '''
        Write `greet.py` containing `def hello(name):\\n    return "Hello, " + name\\n` using `Path(...).write_text`. Import `greet`, and under a main guard show `greet.hello("Ava")`.
    ''', ['Shows `Hello, Ava`', 'Uses a main guard'],
        'from pathlib import Path\nPath("greet.py").write_text("def hello(name):\\n    return \\"Hello, \\" + name\\n")\nimport greet\nif __name__ == "__main__":\n    print(greet.hello("Ava"))',
        ['py.main-guard', 'py.import', 'py.pathlib', 'py.print', 'py.string'],
        [out('Shows `Hello, Ava`', 'Hello, Ava'), pattern('Uses a main guard', r'if\s+__name__\s*==\s*"__main__"\s*:', 'Add `if __name__ == "__main__":`.')],
        ['Inside the module text, quotes need a backslash: `\\"Hello, \\"`.']),
], [('What does the main guard do?', 'Runs code only when the file is executed directly, not imported.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Packages', 12, ['py.package'], [
    teach('Folders of modules', '''
        A **package** is a folder of modules with an `__init__.py` file inside (it can be empty). Import with dots:

        ```
        garage/
            __init__.py
            engine.py
        ```

        ```python
        from garage.engine import start
        ```

        Packages organise larger projects, and they're what you publish to PyPI.
    '''),
    read('Building a package', [
        line('from pathlib import Path', ''),
        line('Path("garage").mkdir(exist_ok=True)', 'The package folder.'),
        line('Path("garage/__init__.py").write_text("")', 'Marks it as a package.'),
        line('Path("garage/engine.py").write_text("def start():\\n    return \\"vroom\\"\\n")', 'A module inside it.'),
        line('from garage.engine import start', 'Dots follow the folders.'),
        line('print(start())', '', ('What does this show?', ['`vroom`', 'An error'], 0, '')),
    ], output='vroom'),
    teach('What __init__.py can do', '''
        Code in `__init__.py` runs when the package is imported. It's often used to expose the main names at the top level:

        ```python
        # garage/__init__.py
        from .engine import start
        ```

        The `.` means "from this package". Now `from garage import start` works.
    '''),
    read('Re-exporting', [
        line('from pathlib import Path', ''),
        line('Path("shop").mkdir(exist_ok=True)', ''),
        line('Path("shop/prices.py").write_text("OIL = 24\\n")', ''),
        line('Path("shop/__init__.py").write_text("from .prices import OIL\\n")', 'Re-exports OIL.'),
        line('from shop import OIL', 'Straight from the package.'),
        line('print(OIL)', '', ('What does this show?', ['`24`', 'An error'], 0, '')),
    ], output='24'),
    quiz(
        ('What file marks a folder as a package?', ['`main.py`', '`__init__.py`'], 1, ''),
        ('In `from .engine import start`, what does `.` mean?', ['The current package', 'The home folder'], 0, ''),
    ),
    typealong('Tools package', '''
        We'll build a `tools` package with a `convert` module and use it:

        ```
        8.0
        ```
    ''', ['py.package', 'py.from-import', 'py.pathlib', 'py.print', 'py.string'], [
        bwalk('Import `Path`, make a `tools` folder, and an empty `tools/__init__.py`', '', '',
              'from pathlib import Path\nPath("tools").mkdir(exist_ok=True)\nPath("tools/__init__.py").write_text("")', '',
              [probe('package exists', 'Path("tools/__init__.py").exists()', 'True', 'Create the folder and the empty `__init__.py`.')]),
        bwalk('Write `tools/convert.py` with `def km(m):\\n    return m * 1.6\\n`', '', '',
              'Path("tools/convert.py").write_text("def km(m):\\n    return m * 1.6\\n")', '', [probe('module', 'Path("tools/convert.py").exists()', 'True', 'Write the module.')]),
        bwalk('From `tools.convert` import `km` and show `km(5)`', '', '', 'from tools.convert import km\nprint(km(5))', '', [out('8.0', '8.0')]),
    ]),
    assignment('Physics package', '''
        Build a package `physics` (folder + empty `__init__.py`) with a module `motion.py` containing `def speed(d, t):\\n    return d / t\\n`. Import `speed` from `physics.motion` and show `speed(100, 4)`.
    ''', ['Shows `25.0`', 'physics is a package'],
        'from pathlib import Path\nPath("physics").mkdir(exist_ok=True)\nPath("physics/__init__.py").write_text("")\nPath("physics/motion.py").write_text("def speed(d, t):\\n    return d / t\\n")\nfrom physics.motion import speed\nprint(speed(100, 4))',
        ['py.package', 'py.from-import', 'py.pathlib', 'py.print', 'py.string'],
        [out('Shows `25.0`', '25.0'), probe('physics is a package', 'Path("physics/__init__.py").exists()', 'True', 'Create `physics/__init__.py`.')],
        ['Same steps as the tools package.']),
], [('What makes a folder a package?', 'An `__init__.py` file inside it.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Virtual environments', 12, ['py.venv'], [
    teach('One environment per project', '''
        Projects need different library versions. A **virtual environment** (venv) is a private folder of packages for one project, so they never clash.

        In a terminal (not in Python):

        ```bash
        python -m venv .venv
        .venv\\Scripts\\activate      # Windows
        source .venv/bin/activate    # macOS / Linux
        ```

        Once activated, `pip install` puts packages only in `.venv`.
    '''),
    read('The workflow (terminal commands)', [
        line('python -m venv .venv', 'Creates the environment in a folder called .venv.'),
        line('.venv\\Scripts\\activate', 'Windows: switch this terminal into it. Your prompt shows (.venv).'),
        line('pip install requests', 'Installs into .venv only.'),
        line('deactivate', 'Leaves the environment.'),
    ], intro='These are terminal commands, so read along; there is nothing to run here.'),
    teach('Detecting a venv from Python', '''
        Inside a venv, `sys.prefix` (where Python looks for packages) differs from `sys.base_prefix` (the real install):

        ```python
        import sys
        print(sys.prefix != sys.base_prefix)
        ```

        True means you're in a venv. Add `.venv/` to `.gitignore`: environments are rebuilt, never committed.
    '''),
    read('Am I in a venv?', [
        line('import sys', ''),
        line('in_venv = sys.prefix != sys.base_prefix', ''),
        line('print(type(in_venv).__name__)', 'Whatever the answer, it is a boolean.', ('What does this show?', ['`bool`', '`str`'], 0, '')),
    ], output='bool'),
    quiz(
        ('Why use a virtual environment?', ['Faster Python', 'Keep each project\'s packages separate'], 1, ''),
        ('Should `.venv` be committed to git?', ['Yes', 'No: add it to .gitignore'], 1, ''),
    ),
    typealong('Environment report', '''
        We'll print a small report about the Python environment:

        ```
        venv: <True or False>
        python 3
        ```

        (The first line depends on your setup; the checker accepts either.)
    ''', ['py.venv', 'py.import', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `sys`', '', '', 'import sys', '', [pattern('import sys', r'(?m)^import\s+sys\s*$', 'Write `import sys`.')]),
        bwalk('Show `venv: ` and whether `sys.prefix != sys.base_prefix`', '', '', 'print(f"venv: {sys.prefix != sys.base_prefix}")', '',
              [pattern('venv line', r'print\(\s*f"venv: \{sys\.prefix\s*!=\s*sys\.base_prefix\}"\s*\)', 'Write the f-string print.'),
               {'kind': 'runs', 'name': 'runs'}]),
        bwalk('Show `python ` and `sys.version_info.major`', '`version_info.major` is the main version number.', '', 'print(f"python {sys.version_info.major}")', '',
              [pattern('version line', r'print\(\s*f"python \{sys\.version_info\.major\}"\s*\)', 'Write the version print.'), {'kind': 'runs', 'name': 'runs'}]),
    ]),
    assignment('Venv flag', '''
        Import `sys`. Store whether you're in a venv (`sys.prefix != sys.base_prefix`) in `in_venv` and show `type(in_venv).__name__`.
    ''', ['Shows `bool`', 'Compares sys.prefix with sys.base_prefix'],
        'import sys\nin_venv = sys.prefix != sys.base_prefix\nprint(type(in_venv).__name__)', ['py.venv', 'py.import', 'py.print'],
        [out('Shows `bool`', 'bool'), pattern('Compares sys.prefix with sys.base_prefix', r'sys\.prefix\s*!=\s*sys\.base_prefix', 'Compare `sys.prefix != sys.base_prefix`.')],
        ['`type(x).__name__` gives a type\'s name as text.']),
], [('How do you create a venv?', '`python -m venv .venv`, then activate it.')])

# ---------------------------------------------------------------- 6
lesson(6, 'pip and requirements', 12, ['py.pip'], [
    teach('Installing packages', '''
        **pip** installs packages from PyPI, the public package index:

        ```bash
        pip install requests
        pip install requests==2.32.3    # exact version
        pip freeze > requirements.txt   # record what's installed
        pip install -r requirements.txt # install from the list
        ```

        `requirements.txt` lists one package per line, usually pinned with `==` so everyone gets the same versions.
    '''),
    read('A requirements file', [
        line('requests==2.32.3', 'Package name, `==`, exact version.'),
        line('fastapi==0.115.0', ''),
        line('pytest>=8.0', '`>=` allows newer versions.'),
    ], intro='This is the text of a requirements.txt file.'),
    teach('Reading requirements in code', '''
        Tools often parse requirements files. Each line splits on `==` into a name and a version:

        ```python
        name, version = "requests==2.32.3".split("==")
        ```

        Blank lines and lines starting with `#` (comments) should be skipped.
    '''),
    read('Parsing one line', [
        line('line = "fastapi==0.115.0"', ''),
        line('name, version = line.split("==")', 'Unpacks the two parts.'),
        line('print(version)', '', ('What does this show?', ['`fastapi`', '`0.115.0`'], 1, '')),
    ], output='0.115.0'),
    quiz(
        ('What does `pip freeze > requirements.txt` do?', ['Installs packages', 'Writes the installed packages and versions to a file'], 1, ''),
        ('What does `==` mean in requirements?', ['At least that version', 'Exactly that version'], 1, ''),
    ),
    typealong('Pin checker', '''
        We'll parse a requirements text into a dictionary of name → version, skipping comments and blanks:

        ```
        {'requests': '2.32.3', 'fastapi': '0.115.0'}
        ```
    ''', ['py.pip', 'py.split', 'py.read-file', 'py.dict-update', 'py.for-list', 'py.if', 'py.logic', 'py.print', 'py.string'], [
        bwalk('Store `"# deps\\nrequests==2.32.3\\n\\nfastapi==0.115.0\\n"` in `text`', '', '', 'text = "# deps\\nrequests==2.32.3\\n\\nfastapi==0.115.0\\n"', '',
              [probe('text', 'text', "'# deps\\nrequests==2.32.3\\n\\nfastapi==0.115.0\\n'", 'Store the text exactly.')]),
        bwalk('Make an empty dict `pins`; loop over `text.split("\\n")` as `line`, stripping it', '', '',
              'pins = {}\nfor line in text.split("\\n"):\n    line = line.strip()', '', [pattern('loop', r'for\s+line\s+in\s+text\.split\(\s*"\\n"\s*\)\s*:\s*\n\s+line\s*=\s*line\.strip\(\)', 'Loop and strip as described.')]),
        bwalk('Inside: if the line is not empty and doesn\'t start with `#`, split on `==` and store it', '`.startswith("#")` checks the first characters.', '',
              '    if line != "" and not line.startswith("#"):\n        name, version = line.split("==")\n        pins[name] = version', '',
              [probe('pins', 'pins', "{'requests': '2.32.3', 'fastapi': '0.115.0'}", 'Fill `pins` as described.')]),
        bwalk('Show `pins`', '', '', 'print(pins)', '', [out('pins', "{'requests': '2.32.3', 'fastapi': '0.115.0'}")]),
    ]),
    assignment('Package names', '''
        Store `"numpy==2.1.0\\n# test\\npytest==8.3.0\\n"` in `text`. Using the same loop shape, build `pins` (skipping blanks and comments) and show `list(pins)`.
    ''', ["Shows `['numpy', 'pytest']`"],
        'text = "numpy==2.1.0\\n# test\\npytest==8.3.0\\n"\npins = {}\nfor line in text.split("\\n"):\n    line = line.strip()\n    if line != "" and not line.startswith("#"):\n        name, version = line.split("==")\n        pins[name] = version\nprint(list(pins))',
        ['py.pip', 'py.split', 'py.dict-update', 'py.for-list', 'py.if', 'py.logic', 'py.print', 'py.string'],
        [out("Shows `['numpy', 'pytest']`", "['numpy', 'pytest']")],
        ['`list(pins)` gives the keys.']),
], [('How do you install from a requirements file?', '`pip install -r requirements.txt`')])

# ---------------------------------------------------------------- 7
lesson(7, 'pyproject.toml', 15, ['py.pyproject'], [
    teach('The project\'s ID card', '''
        Modern Python projects describe themselves in **pyproject.toml**: name, version, Python version and dependencies. Build tools and PyPI read it.

        ```toml
        [project]
        name = "lapkit"
        version = "0.1.0"
        requires-python = ">=3.11"
        dependencies = ["requests>=2.32"]
        ```

        TOML is a simple settings format: `[sections]` and `key = value` lines.
    '''),
    read('Reading TOML with tomllib', [
        line('import tomllib', 'Built into Python 3.11+.'),
        line('data = tomllib.loads(\'[project]\\nname = "lapkit"\\nversion = "0.1.0"\\n\')', 'Parses TOML text into dictionaries.'),
        line('print(data["project"]["name"])', '', ('What does this show?', ['`lapkit`', '`project`'], 0, '')),
    ], output='lapkit'),
    teach('Building and publishing', '''
        With a `pyproject.toml` in place, publishing is a few commands:

        ```bash
        pip install build twine
        python -m build          # makes dist/*.whl and *.tar.gz
        twine upload dist/*      # sends them to PyPI
        ```

        After that, anyone can `pip install lapkit`. Use `pip install -e .` while developing to install your own project in editable mode.
    '''),
    read('The commands', [
        line('python -m build', 'Creates a wheel (.whl) and source archive in dist/.'),
        line('twine upload dist/*', 'Uploads to PyPI (needs an account and token).'),
        line('pip install -e .', 'Installs the project you are working on, live-linked to your source.'),
    ], intro='Terminal commands: read along.'),
    quiz(
        ('What is pyproject.toml for?', ['Running tests', 'Describing the project: name, version, dependencies'], 1, ''),
        ('What does `python -m build` produce?', ['A wheel and source archive in dist/', 'A virtual environment'], 0, ''),
    ),
    typealong('Project summary', '''
        We'll write a pyproject.toml, read it back with `tomllib`, and print a summary:

        ```
        lapkit 0.1.0
        1 dependency
        ```
    ''', ['py.pyproject', 'py.import', 'py.pathlib', 'py.dict', 'py.len', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import `tomllib` and `Path`', '', '', 'import tomllib\nfrom pathlib import Path', '',
              [pattern('imports', r'(?m)^import\s+tomllib\s*$[\s\S]*^from\s+pathlib\s+import\s+Path\s*$', 'Import both.')]),
        bwalk('Write `pyproject.toml` with a `[project]` section: name `lapkit`, version `0.1.0`, dependencies `["requests>=2.32"]`', '', '',
              'Path("pyproject.toml").write_text(\'[project]\\nname = "lapkit"\\nversion = "0.1.0"\\ndependencies = ["requests>=2.32"]\\n\')', '',
              [probe('file written', 'tomllib.loads(Path("pyproject.toml").read_text())["project"]["name"]', "'lapkit'", 'Write the TOML text.')]),
        bwalk('Parse it into `project` (the `"project"` table)', '', '`tomllib.loads(...)["project"]`.', 'project = tomllib.loads(Path("pyproject.toml").read_text())["project"]', '',
              [probe('project', 'project["version"]', "'0.1.0'", 'Parse and take the project table.')]),
        bwalk('Show `name version`, then `N dependency`', '', '', 'print(f"{project[\'name\']} {project[\'version\']}")\nprint(f"{len(project[\'dependencies\'])} dependency")', '',
              [out('summary', 'lapkit 0.1.0\n1 dependency')]),
    ]),
    assignment('Read a version', '''
        Import `tomllib` and `Path`. Write `pyproject.toml` with `[project]`, `name = "murayon"` and `version = "2.0.0"`. Parse it and show the version.
    ''', ['Shows `2.0.0`', 'Uses tomllib'],
        'import tomllib\nfrom pathlib import Path\nPath("pyproject.toml").write_text(\'[project]\\nname = "murayon"\\nversion = "2.0.0"\\n\')\nproject = tomllib.loads(Path("pyproject.toml").read_text())["project"]\nprint(project["version"])',
        ['py.pyproject', 'py.import', 'py.pathlib', 'py.dict', 'py.print', 'py.string'],
        [out('Shows `2.0.0`', '2.0.0'), pattern('Uses tomllib', r'tomllib\.loads?\(', 'Parse with `tomllib`.')],
        ['Same steps as the walkthrough.']),
], [('Which file describes a modern Python project?', 'pyproject.toml')])
