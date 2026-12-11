# Python Module 11: testing. Executed inside v2_python.py.
MOD[0] = 'py-m11'

CONCEPTS.update({
    'py.assert': 'assert: checking something is true',
    'py.test-func': 'test functions and a tiny test runner',
    'py.unittest': 'unittest.TestCase',
    'py.test-raises': 'testing that errors are raised',
    'py.pytest': 'pytest style and fixtures',
    'py.mock': 'unittest.mock: faking dependencies',
    'py.property-test': 'property-based testing',
})

RUN = ('import io, unittest\n'
       'result = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.defaultTestLoader.loadTestsFromTestCase({cls}))\n'
       'print(result.testsRun, result.wasSuccessful())')

# ---------------------------------------------------------------- 1
lesson(1, 'assert', 12, ['py.assert'], [
    teach('Code that checks code', '''
        `assert condition` does nothing if the condition is True, and raises **AssertionError** if it's False:

        ```python
        assert 2 + 2 == 4        # fine, silent
        assert 2 + 2 == 5        # AssertionError
        ```

        Tests are mostly asserts: "this function, given this input, should give this output". When an assert fails, you've found a bug before your users did.
    '''),
    read('A passing assert', [
        line('def double(n):', ''),
        line('    return n * 2', ''),
        line('assert double(3) == 6', 'True, so nothing happens.'),
        line('print("all good")', '', ('What does this show?', ['`all good`', 'An AssertionError'], 0, '')),
    ], output='all good'),
    teach('Messages', '''
        Add a message after a comma to explain a failure:

        ```python
        assert result == 6, f"expected 6, got {result}"
        ```

        A good message tells you what went wrong without needing a debugger.
    '''),
    read('Catching a failure', [
        line('def half(n):', ''),
        line('    return n // 2', 'Bug: should be n / 2 for odd numbers.'),
        line('try:', ''),
        line('    assert half(5) == 2.5, f"got {half(5)}"', ''),
        line('except AssertionError as e:', ''),
        line('    print("FAIL: " + str(e))', '', ('What does this show?', ['`FAIL: got 2`', 'Nothing'], 0, 'The assert caught the bug.')),
    ], output='FAIL: got 2'),
    quiz(
        ('What does `assert True` do?', ['Raises an error', 'Nothing'], 1, ''),
        ('What error does a failed assert raise?', ['ValueError', 'AssertionError'], 1, ''),
    ),
    typealong('Check a fuel function', '''
        We'll test a fuel function with asserts and confirm they pass:

        ```
        fuel tests passed
        ```
    ''', ['py.assert', 'py.def', 'py.return', 'py.param', 'py.compare', 'py.print', 'py.string'], [
        bwalk('Define `fuel_for(laps)` returning `laps * 3`', '', '', 'def fuel_for(laps):\n    return laps * 3', '', [probe('fuel_for', 'fuel_for(2)', '6', 'Define the function.')]),
        bwalk('Assert `fuel_for(10) == 30`', '', '', 'assert fuel_for(10) == 30', '', [pattern('assert 1', r'assert\s+fuel_for\(\s*10\s*\)\s*==\s*30', 'Write `assert fuel_for(10) == 30`.'), {'kind': 'runs', 'name': 'runs'}]),
        bwalk('Assert `fuel_for(0) == 0`, with the message `"zero laps"`', 'Edge cases (like zero) are where bugs hide.', '',
              'assert fuel_for(0) == 0, "zero laps"', '', [pattern('assert 2', r'assert\s+fuel_for\(\s*0\s*\)\s*==\s*0\s*,\s*"zero laps"', 'Add the assert with its message.')]),
        bwalk('Show `fuel tests passed`', 'Only reached if every assert passed.', '', 'print("fuel tests passed")', '', [out('passed', 'fuel tests passed')]),
    ]),
    assignment('Test a function', '''
        Define `area(w, h)` returning `w * h`. Assert `area(2, 3) == 6` and `area(0, 5) == 0` (with the message `"zero width"`), then show `area tests passed`.
    ''', ['Shows `area tests passed`', 'Uses assert'],
        'def area(w, h):\n    return w * h\nassert area(2, 3) == 6\nassert area(0, 5) == 0, "zero width"\nprint("area tests passed")',
        ['py.assert', 'py.def', 'py.return', 'py.param', 'py.compare', 'py.print', 'py.string'],
        [out('Shows `area tests passed`', 'area tests passed'), pattern('Uses assert', r'assert\s+area\(', 'Use `assert area(...) == ...`.')],
        ['Same shape as the fuel tests.']),
], [('What is a test?', 'Code that checks other code gives the expected result.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Test functions and a runner', 15, ['py.test-func'], [
    teach('One test per function', '''
        Put each check in its own function whose name starts with `test_`:

        ```python
        def test_zero():
            assert fuel_for(0) == 0

        def test_ten():
            assert fuel_for(10) == 30
        ```

        Small, named tests tell you **exactly** which behaviour broke. This is the exact style pytest uses.
    '''),
    read('Running tests by hand', [
        line('def add(a, b):', ''),
        line('    return a + b', ''),
        line('def test_small():', ''),
        line('    assert add(1, 2) == 3', ''),
        line('def test_negative():', ''),
        line('    assert add(-1, 1) == 0', ''),
        line('for t in [test_small, test_negative]:', 'Functions are values: put them in a list.'),
        line('    t()', 'Call each one.'),
        line('print("2 passed")', '', ('What does this show?', ['`2 passed`', 'An error'], 0, '')),
    ], output='2 passed'),
    teach('Counting passes and failures', '''
        A test runner calls every test, catches `AssertionError`, and reports instead of stopping at the first failure:

        ```python
        for t in tests:
            try:
                t()
                passed += 1
            except AssertionError:
                failed.append(t.__name__)
        ```

        That's essentially what pytest does, plus much more.
    '''),
    read('A failing test is reported, not fatal', [
        line('def test_ok():', ''),
        line('    assert 1 == 1', ''),
        line('def test_bad():', ''),
        line('    assert 1 == 2', ''),
        line('failed = []', ''),
        line('for t in [test_ok, test_bad]:', ''),
        line('    try:', ''),
        line('        t()', ''),
        line('    except AssertionError:', ''),
        line('        failed.append(t.__name__)', ''),
        line('print(failed)', '', ('What does this show?', ["`['test_bad']`", '`[]`'], 0, '')),
    ], output="['test_bad']"),
    quiz(
        ('Why start test names with `test_`?', ['Required by Python', 'So tools like pytest find them automatically'], 1, ''),
        ('Why catch AssertionError in a runner?', ['To hide bugs', 'To keep running the other tests and report all failures'], 1, ''),
    ),
    typealong('Mini runner', '''
        We'll write two tests for a `shift` function (one deliberately wrong) and a runner that reports:

        ```
        1 passed
        failed: ['test_hold']
        ```
    ''', ['py.test-func', 'py.assert', 'py.try', 'py.except-type', 'py.counter', 'py.append', 'py.for-list', 'py.def', 'py.return', 'py.if', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Define `shift(rpm)` returning `"Shift!"` if `rpm >= 7000` else `"Hold"`', '', '',
              'def shift(rpm):\n    if rpm >= 7000:\n        return "Shift!"\n    return "Hold"', '', [probe('shift', '(shift(8000), shift(1))', "('Shift!', 'Hold')", 'Define `shift`.')]),
        bwalk('Define `test_shift` asserting `shift(7500) == "Shift!"`, and `test_hold` asserting `shift(6000) == "Shift!"` (wrong on purpose)', 'A runner must report failures.', '',
              'def test_shift():\n    assert shift(7500) == "Shift!"\ndef test_hold():\n    assert shift(6000) == "Shift!"', '',
              [pattern('tests', r'def\s+test_shift\(\s*\)\s*:[\s\S]*def\s+test_hold\(\s*\)\s*:', 'Define both test functions.')]),
        bwalk('Set `passed = 0` and `failed = []`; loop over both tests, counting passes and collecting failing names', '', '',
              'passed = 0\nfailed = []\nfor t in [test_shift, test_hold]:\n    try:\n        t()\n        passed = passed + 1\n    except AssertionError:\n        failed.append(t.__name__)', '',
              [probe('counts', '(passed, failed)', "(1, ['test_hold'])", 'Run both tests with try/except.')]),
        bwalk('Show `N passed`, then `failed: [...]`', '', '', 'print(f"{passed} passed")\nprint(f"failed: {failed}")', '', [out('report', "1 passed\nfailed: ['test_hold']")]),
    ]),
    assignment('Runner for add', '''
        Define `add(a, b)` returning `a + b`. Write `test_one` asserting `add(1, 1) == 2` and `test_two` asserting `add(2, 2) == 5` (wrong on purpose). Run both with a try/except loop and show `1 passed` and `failed: ['test_two']`.
    ''', ["Shows `1 passed` then `failed: ['test_two']`"],
        'def add(a, b):\n    return a + b\ndef test_one():\n    assert add(1, 1) == 2\ndef test_two():\n    assert add(2, 2) == 5\npassed = 0\nfailed = []\nfor t in [test_one, test_two]:\n    try:\n        t()\n        passed = passed + 1\n    except AssertionError:\n        failed.append(t.__name__)\nprint(f"{passed} passed")\nprint(f"failed: {failed}")',
        ['py.test-func', 'py.assert', 'py.try', 'py.except-type', 'py.counter', 'py.append', 'py.for-list', 'py.def', 'py.return', 'py.fstring', 'py.print', 'py.string'],
        [out("Shows `1 passed` then `failed: ['test_two']`", "1 passed\nfailed: ['test_two']")],
        ['Same runner as the walkthrough.']),
], [('What does a test runner do?', 'Calls every test, records passes and failures, reports at the end.')])

# ---------------------------------------------------------------- 3
lesson(3, 'unittest', 15, ['py.unittest'], [
    teach('The built-in test framework', '''
        `unittest` ships with Python. Tests are methods on a class that inherits from `unittest.TestCase`:

        ```python
        import unittest

        class TestFuel(unittest.TestCase):
            def test_ten(self):
                self.assertEqual(fuel_for(10), 30)
        ```

        `assertEqual(a, b)` gives a much clearer failure message than a bare assert.
    '''),
    read('Running a TestCase', [
        line('import io, unittest', ''),
        line('class TestMath(unittest.TestCase):', ''),
        line('    def test_add(self):', ''),
        line('        self.assertEqual(2 + 2, 4)', ''),
        line('    def test_true(self):', ''),
        line('        self.assertTrue(5 > 1)', ''),
        line('suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMath)', 'Collect the tests.'),
        line('result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)', 'Run them quietly.'),
        line('print(result.testsRun, result.wasSuccessful())', '', ('What does this show?', ['`2 True`', '`1 True`'], 0, '')),
    ], output='2 True'),
    teach('From the terminal', '''
        Normally you run tests from a terminal and let unittest find them:

        ```bash
        python -m unittest            # finds test_*.py files
        python -m unittest -v         # verbose: one line per test
        ```

        Other asserts: `assertNotEqual`, `assertIn(x, list)`, `assertIsNone(x)`, `assertAlmostEqual(a, b)` for decimals.
    '''),
    read('assertIn and assertAlmostEqual', [
        line('import io, unittest', ''),
        line('class T(unittest.TestCase):', ''),
        line('    def test_in(self):', ''),
        line('        self.assertIn("RX-7", ["RX-7", "S13"])', ''),
        line('    def test_float(self):', ''),
        line('        self.assertAlmostEqual(0.1 + 0.2, 0.3)', '0.1 + 0.2 is 0.30000000000000004 in floating point; "almost equal" allows that.'),
        line('r = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.defaultTestLoader.loadTestsFromTestCase(T))', ''),
        line('print(r.wasSuccessful())', '', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('What must a unittest test class inherit from?', ['`object`', '`unittest.TestCase`'], 1, ''),
        ('Why `assertAlmostEqual` for decimals?', ['It is faster', 'Floating-point maths has tiny rounding errors'], 1, ''),
    ),
    typealong('TestCase for a converter', '''
        We'll test a km converter with unittest and print a summary:

        ```
        2 True
        ```
    ''', ['py.unittest', 'py.class', 'py.inherit', 'py.method', 'py.import', 'py.def', 'py.return', 'py.print'], [
        bwalk('Import `io` and `unittest`; define `km(miles)` returning `miles * 1.6`', '', '', 'import io, unittest\ndef km(miles):\n    return miles * 1.6', '',
              [probe('km', 'km(10)', '16.0', 'Define `km`.')]),
        bwalk('Define `class TestKm(unittest.TestCase)` with `test_ten` (assertEqual `km(10)`, `16.0`) and `test_zero` (assertEqual `km(0)`, `0`)', '', '',
              'class TestKm(unittest.TestCase):\n    def test_ten(self):\n        self.assertEqual(km(10), 16.0)\n    def test_zero(self):\n        self.assertEqual(km(0), 0)', '',
              [pattern('testcase', r'class\s+TestKm\(\s*unittest\.TestCase\s*\)\s*:[\s\S]*def\s+test_ten\(\s*self\s*\)[\s\S]*def\s+test_zero\(\s*self\s*\)', 'Define the TestCase with both tests.')]),
        bwalk('Run the TestCase quietly and show `testsRun` and `wasSuccessful()`', 'This is the same pair of lines from the read-along.', '',
              RUN.format(cls='TestKm').replace('import io, unittest\n', ''), '', [out('2 True', '2 True')]),
    ]),
    assignment('Test a greeting', '''
        Import `io` and `unittest`. Define `greet(name)` returning `"Hi " + name`. Write `class TestGreet(unittest.TestCase)` with `test_ava` (assertEqual `greet("Ava")`, `"Hi Ava"`) and `test_in` (assertIn `"Hi"`, `greet("Sam")`). Run it quietly and show `testsRun` and `wasSuccessful()`.
    ''', ['Shows `2 True`', 'Uses unittest.TestCase'],
        'import io, unittest\ndef greet(name):\n    return "Hi " + name\nclass TestGreet(unittest.TestCase):\n    def test_ava(self):\n        self.assertEqual(greet("Ava"), "Hi Ava")\n    def test_in(self):\n        self.assertIn("Hi", greet("Sam"))\n' + RUN.format(cls='TestGreet').replace('import io, unittest\n', ''),
        ['py.unittest', 'py.class', 'py.inherit', 'py.method', 'py.import', 'py.def', 'py.return', 'py.print'],
        [out('Shows `2 True`', '2 True'), pattern('Uses unittest.TestCase', r'class\s+TestGreet\(\s*unittest\.TestCase\s*\)', 'Inherit from `unittest.TestCase`.')],
        ['Copy the two run lines from the walkthrough, with your class name.']),
], [('How do you write a unittest test?', 'A `test_` method on a `unittest.TestCase` subclass, using `self.assertEqual` etc.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Testing errors', 12, ['py.test-raises'], [
    teach('Errors are behaviour too', '''
        If a function should raise on bad input, test that it does. `assertRaises` as a context manager:

        ```python
        with self.assertRaises(ValueError):
            check_rpm(-5)
        ```

        The test **passes** only if the block raises that error. (pytest's version is `with pytest.raises(ValueError):`.)
    '''),
    read('Passing because it raised', [
        line('import io, unittest', ''),
        line('def check(n):', ''),
        line('    if n < 0:', ''),
        line('        raise ValueError("negative")', ''),
        line('    return n', ''),
        line('class T(unittest.TestCase):', ''),
        line('    def test_negative(self):', ''),
        line('        with self.assertRaises(ValueError):', ''),
        line('            check(-1)', ''),
        line('r = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.defaultTestLoader.loadTestsFromTestCase(T))', ''),
        line('print(r.wasSuccessful())', '', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    teach('When it does not raise', '''
        If the block finishes **without** raising, `assertRaises` fails the test. That catches a common bug: validation that silently accepts bad data.

        Test both sides: good input returns the right value, bad input raises.
    '''),
    read('Failing because it did not raise', [
        line('import io, unittest', ''),
        line('def check(n):', ''),
        line('    return n', 'Forgot to validate!'),
        line('class T(unittest.TestCase):', ''),
        line('    def test_negative(self):', ''),
        line('        with self.assertRaises(ValueError):', ''),
        line('            check(-1)', ''),
        line('r = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.defaultTestLoader.loadTestsFromTestCase(T))', ''),
        line('print(r.wasSuccessful())', '', ('What does this show?', ['`True`', '`False`'], 1, '')),
    ], output='False'),
    quiz(
        ('When does `assertRaises(ValueError)` pass?', ['When the block raises ValueError', 'When the block runs without errors'], 0, ''),
        ('Why test error cases?', ['They never happen', 'To make sure bad input is rejected, not silently accepted'], 1, ''),
    ),
    typealong('Test the price guard', '''
        We'll test a price validator for both good and bad input:

        ```
        2 True
        ```
    ''', ['py.test-raises', 'py.unittest', 'py.raise', 'py.class', 'py.inherit', 'py.method', 'py.def', 'py.if', 'py.return', 'py.print'], [
        bwalk('Import `io, unittest`; define `price(p)` raising `ValueError("bad price")` if `p <= 0`, else returning `p`', '', '',
              'import io, unittest\ndef price(p):\n    if p <= 0:\n        raise ValueError("bad price")\n    return p', '', [probe('price', 'price(5)', '5', 'Define `price`.')]),
        bwalk('Define `class TestPrice(unittest.TestCase)`: `test_good` asserts `price(10) == 10`; `test_bad` uses `assertRaises(ValueError)` around `price(0)`', '', '',
              'class TestPrice(unittest.TestCase):\n    def test_good(self):\n        self.assertEqual(price(10), 10)\n    def test_bad(self):\n        with self.assertRaises(ValueError):\n            price(0)', '',
              [pattern('tests', r'with\s+self\.assertRaises\(\s*ValueError\s*\)\s*:\s*\n\s+price\(\s*0\s*\)', 'Use `with self.assertRaises(ValueError):` around `price(0)`.')]),
        bwalk('Run it quietly and show `testsRun` and `wasSuccessful()`', '', '', RUN.format(cls='TestPrice').replace('import io, unittest\n', ''), '', [out('2 True', '2 True')]),
    ]),
    assignment('Test a speed guard', '''
        Define `speed(v)` raising `ValueError` if `v < 0`, else returning `v`. Write `TestSpeed` with `test_ok` (`speed(5) == 5`) and `test_negative` (assertRaises around `speed(-1)`). Run quietly and show `testsRun` and `wasSuccessful()`.
    ''', ['Shows `2 True`', 'Uses assertRaises'],
        'import io, unittest\ndef speed(v):\n    if v < 0:\n        raise ValueError("negative")\n    return v\nclass TestSpeed(unittest.TestCase):\n    def test_ok(self):\n        self.assertEqual(speed(5), 5)\n    def test_negative(self):\n        with self.assertRaises(ValueError):\n            speed(-1)\n' + RUN.format(cls='TestSpeed').replace('import io, unittest\n', ''),
        ['py.test-raises', 'py.unittest', 'py.raise', 'py.class', 'py.inherit', 'py.method', 'py.def', 'py.if', 'py.return', 'py.print'],
        [out('Shows `2 True`', '2 True'), pattern('Uses assertRaises', r'self\.assertRaises\(\s*ValueError\s*\)', 'Use `self.assertRaises(ValueError)`.')],
        ['Same shape as the price tests.']),
], [('How do you test that an error is raised?', '`with self.assertRaises(ErrorType):` around the call.')])

# ---------------------------------------------------------------- 5
lesson(5, 'pytest style and fixtures', 15, ['py.pytest'], [
    teach('pytest: less ceremony', '''
        **pytest** is the most popular Python test tool (`pip install pytest`). Tests are plain functions with plain `assert`. No classes needed:

        ```python
        def test_fuel():
            assert fuel_for(10) == 30
        ```

        Run `pytest` in a terminal: it finds `test_*.py` files and `test_*` functions, and shows exactly which values differed when an assert fails.
    '''),
    read('A pytest file', [
        line('# test_fuel.py', 'pytest finds files named test_*.py.'),
        line('from fuel import fuel_for', ''),
        line('def test_ten():', ''),
        line('    assert fuel_for(10) == 30', ''),
        line('def test_zero():', ''),
        line('    assert fuel_for(0) == 0', ''),
    ], intro='Read along: this file is run by the pytest tool, from a terminal.'),
    teach('Fixtures: shared setup', '''
        A **fixture** prepares something tests need. pytest passes it in by **parameter name**:

        ```python
        import pytest

        @pytest.fixture
        def garage():
            return ["RX-7", "S13"]

        def test_count(garage):
            assert len(garage) == 2
        ```

        Each test gets a **fresh** copy, so tests can't affect each other.
    '''),
    read('Fixtures by hand', [
        line('def garage():', 'Plays the role of a fixture.'),
        line('    return ["RX-7", "S13"]', 'A fresh list every call.'),
        line('def test_add(g):', ''),
        line('    g.append("AE86")', 'Changes its own copy.'),
        line('    assert len(g) == 3', ''),
        line('def test_count(g):', ''),
        line('    assert len(g) == 2', 'Unaffected by test_add.'),
        line('for t in [test_add, test_count]:', ''),
        line('    t(garage())', 'Like pytest: fresh fixture per test.'),
        line('print("both passed")', '', ('What does this show?', ['`both passed`', 'An AssertionError'], 0, 'Each test got its own list.')),
    ], output='both passed'),
    quiz(
        ('How does pytest give a test its fixture?', ['A global variable', 'A parameter with the fixture\'s name'], 1, ''),
        ('Why does each test get a fresh fixture?', ['Speed', 'So tests can\'t affect each other'], 1, ''),
    ),
    typealong('Fixture-style tests', '''
        We'll write pytest-style tests with a fixture function and run them like pytest would:

        ```
        2 passed
        ```
    ''', ['py.pytest', 'py.test-func', 'py.assert', 'py.append', 'py.len', 'py.for-list', 'py.counter', 'py.def', 'py.return', 'py.fstring', 'py.print'], [
        bwalk('Define a fixture-style function `parts()` returning `{"turbo": 900}`', '', '', 'def parts():\n    return {"turbo": 900}', '', [probe('parts', 'parts()', "{'turbo': 900}", 'Define `parts`.')]),
        bwalk('Define `test_add(p)` that adds `"seat": 300` to `p` and asserts `len(p) == 2`, and `test_fresh(p)` asserting `len(p) == 1`', '', '',
              'def test_add(p):\n    p["seat"] = 300\n    assert len(p) == 2\ndef test_fresh(p):\n    assert len(p) == 1', '',
              [pattern('tests', r'def\s+test_add\(\s*p\s*\)[\s\S]*def\s+test_fresh\(\s*p\s*\)', 'Define both tests.')]),
        bwalk('Run each with a fresh `parts()`, counting passes, then show `N passed`', '', '',
              'passed = 0\nfor t in [test_add, test_fresh]:\n    t(parts())\n    passed = passed + 1\nprint(f"{passed} passed")', '', [out('2 passed', '2 passed')]),
    ]),
    assignment('Fresh list fixture', '''
        Define `laps()` returning `[58, 61]`. Define `test_append(l)` that appends `57` and asserts `len(l) == 3`, and `test_len(l)` asserting `len(l) == 2`. Run each with a fresh `laps()`, then show `2 passed`.
    ''', ['Shows `2 passed`'],
        'def laps():\n    return [58, 61]\ndef test_append(l):\n    l.append(57)\n    assert len(l) == 3\ndef test_len(l):\n    assert len(l) == 2\npassed = 0\nfor t in [test_append, test_len]:\n    t(laps())\n    passed = passed + 1\nprint(f"{passed} passed")',
        ['py.pytest', 'py.test-func', 'py.assert', 'py.append', 'py.len', 'py.for-list', 'py.counter', 'py.def', 'py.return', 'py.fstring', 'py.print'],
        [out('Shows `2 passed`', '2 passed')],
        ['Call `laps()` again for each test.']),
], [('What is a fixture?', 'Setup a test needs, given fresh to each test by parameter name.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Mocking', 18, ['py.mock'], [
    teach('Faking what you can\'t control', '''
        Some code talks to the network, the clock or a database. Tests shouldn't: they'd be slow and flaky. A **mock** is a fake object that records how it was used and returns what you tell it:

        ```python
        from unittest.mock import Mock

        api = Mock()
        api.get_price.return_value = 24
        api.get_price("oil")   # 24
        ```
    '''),
    read('A Mock in action', [
        line('from unittest.mock import Mock', ''),
        line('weather = Mock()', 'A fake with any methods you like.'),
        line('weather.temp.return_value = 31', 'Calling `weather.temp()` will give 31.'),
        line('def track_status(w):', 'Code under test: takes the service as a parameter.'),
        line('    return "hot" if w.temp() > 30 else "ok"', ''),
        line('print(track_status(weather))', '', ('What does this show?', ['`hot`', '`ok`'], 0, '')),
    ], output='hot'),
    teach('Checking how it was called', '''
        Mocks remember their calls, so you can check your code used them correctly:

        ```python
        api.get_price.assert_called_once_with("oil")
        print(api.get_price.call_count)
        ```

        Design tip: pass services **in** as parameters (like `w` above). Then tests can hand in a mock instead of the real thing.
    '''),
    read('Verifying calls', [
        line('from unittest.mock import Mock', ''),
        line('mailer = Mock()', ''),
        line('def alert(m, temp):', ''),
        line('    if temp > 110:', ''),
        line('        m.send("overheat")', ''),
        line('alert(mailer, 120)', ''),
        line('alert(mailer, 90)', ''),
        line('print(mailer.send.call_count)', '', ('What does this show?', ['`1`', '`2`'], 0, 'Only the 120 call sent.')),
    ], output='1'),
    quiz(
        ('Why mock in tests?', ['To make tests slower', 'To avoid real network/clock/database calls'], 1, ''),
        ('How do you set what a mock method returns?', ['`m.f = 5`', '`m.f.return_value = 5`'], 1, ''),
    ),
    typealong('Mock a price API', '''
        We'll test a function that totals prices from a price service, using a mock:

        ```
        48
        True
        ```
    ''', ['py.mock', 'py.from-import', 'py.def', 'py.param', 'py.return', 'py.for-list', 'py.counter', 'py.print'], [
        bwalk('Import `Mock` from `unittest.mock`', '', '', 'from unittest.mock import Mock', '', [pattern('import', r'(?m)^from\s+unittest\.mock\s+import\s+Mock\s*$', 'Write the import.')]),
        bwalk('Define `total(service, items)` that adds `service.price(item)` for each item and returns the total', 'The service comes in as a parameter, so it can be faked.', '',
              'def total(service, items):\n    t = 0\n    for item in items:\n        t = t + service.price(item)\n    return t', '',
              [pattern('total', r'def\s+total\(\s*service\s*,\s*items\s*\)\s*:[\s\S]*service\.price\(\s*item\s*\)', 'Define `total` as described.')]),
        bwalk('Make `fake = Mock()` whose `price` returns `24`; show `total(fake, ["oil", "oil"])`', '', '',
              'fake = Mock()\nfake.price.return_value = 24\nprint(total(fake, ["oil", "oil"]))', '', [out('48', '48')]),
        bwalk('Show whether `fake.price.call_count == 2`', 'Check the code asked once per item.', '', 'print(fake.price.call_count == 2)', '', [out('48 True', '48\nTrue')]),
    ]),
    assignment('Mock a sensor', '''
        Import `Mock`. Define `status(sensor)` returning `"hot"` if `sensor.read() > 100`, else `"ok"`. Make a mock whose `read` returns `120`; show `status(mock)`, then show `mock.read.call_count`.
    ''', ['Shows `hot` then `1`', 'Uses Mock'],
        'from unittest.mock import Mock\ndef status(sensor):\n    if sensor.read() > 100:\n        return "hot"\n    return "ok"\nm = Mock()\nm.read.return_value = 120\nprint(status(m))\nprint(m.read.call_count)',
        ['py.mock', 'py.from-import', 'py.def', 'py.param', 'py.return', 'py.print'],
        [out('Shows `hot` then `1`', 'hot\n1'), pattern('Uses Mock', r'Mock\(\s*\)', 'Create a `Mock()`.')],
        ['Set `.read.return_value = 120`.']),
], [('What is a mock?', 'A fake object that returns what you set and records how it was called.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Property-based testing and coverage', 15, ['py.property-test'], [
    teach('Testing rules, not examples', '''
        Example tests check a few inputs you thought of. **Property-based** tests check a rule that must hold for **any** input, using many generated inputs:

        - Sorting twice equals sorting once.
        - Converting km → miles → km gives back the original (nearly).

        The library **Hypothesis** generates hundreds of tricky inputs for you. The idea works even with `random`.
    '''),
    read('A property with random inputs', [
        line('import random', ''),
        line('random.seed(0)', 'Repeatable.'),
        line('for _ in range(200):', '`_` is a name for a loop variable you do not use.'),
        line('    xs = [random.randint(-50, 50) for _ in range(5)]', 'A random list.'),
        line('    assert sorted(sorted(xs)) == sorted(xs)', 'The property: sorting is idempotent.'),
        line('print("property held 200 times")', '', ('What does this show?', ['`property held 200 times`', 'An AssertionError'], 0, '')),
    ], output='property held 200 times'),
    teach('Coverage: what did tests touch?', '''
        **Coverage** measures which lines your tests actually ran:

        ```bash
        pip install pytest-cov
        pytest --cov=mypackage
        ```

        Lines never run by any test are untested. Aim for high coverage on important logic, but remember: 100% coverage doesn't mean the asserts are good.
    '''),
    read('Coverage commands', [
        line('pip install pytest-cov', ''),
        line('pytest --cov=lapkit --cov-report=term-missing', 'Shows the percentage and the line numbers never run.'),
    ], intro='Terminal commands: read along.'),
    quiz(
        ('What does a property-based test check?', ['One example', 'A rule that must hold for many generated inputs'], 1, ''),
        ('Does 100% coverage prove the code is correct?', ['Yes', 'No: it only shows lines were run'], 1, ''),
    ),
    typealong('Round-trip property', '''
        We'll check that encoding then decoding a list of numbers as text gives back the original, for 300 random lists:

        ```
        round trip held 300 times
        ```
    ''', ['py.property-test', 'py.import', 'py.assert', 'py.split', 'py.comprehension', 'py.for-range', 'py.def', 'py.return', 'py.print', 'py.string'], [
        bwalk('Define `encode(xs)` returning the numbers joined with commas, and `decode(s)` turning that back into ints (empty string → `[]`)', '', '',
              'def encode(xs):\n    return ",".join(str(x) for x in xs)\ndef decode(s):\n    if s == "":\n        return []\n    return [int(p) for p in s.split(",")]', '',
              [probe('round trip', 'decode(encode([3, -1]))', '[3, -1]', 'Define both functions.')]),
        bwalk('Import `random` and seed it with `1`', '', '', 'import random\nrandom.seed(1)', '', [pattern('seed', r'random\.seed\(\s*1\s*\)', 'Seed with 1.')]),
        bwalk('300 times: make a random list of 0–6 ints between -99 and 99 and assert `decode(encode(xs)) == xs`', '`random.randint(0, 6)` picks the length.', '',
              'for _ in range(300):\n    xs = [random.randint(-99, 99) for _ in range(random.randint(0, 6))]\n    assert decode(encode(xs)) == xs', '',
              [pattern('loop', r'for\s+_\s+in\s+range\(\s*300\s*\)\s*:[\s\S]*assert\s+decode\(\s*encode\(\s*xs\s*\)\s*\)\s*==\s*xs', 'Write the property loop.'), {'kind': 'runs', 'name': 'runs'}]),
        bwalk('Show `round trip held 300 times`', '', '', 'print("round trip held 300 times")', '', [out('held', 'round trip held 300 times')]),
    ]),
    assignment('Reverse twice', '''
        Import `random` and seed it with `2`. 200 times, make a random list of 5 ints (-50 to 50) and assert that reversing it twice (`xs[::-1][::-1]`) equals `xs`. Then show `reverse property held`.
    ''', ['Shows `reverse property held`', 'Checks the property in a loop'],
        'import random\nrandom.seed(2)\nfor _ in range(200):\n    xs = [random.randint(-50, 50) for _ in range(5)]\n    assert xs[::-1][::-1] == xs\nprint("reverse property held")',
        ['py.property-test', 'py.import', 'py.assert', 'py.comprehension', 'py.for-range', 'py.print', 'py.string'],
        [out('Shows `reverse property held`', 'reverse property held'), pattern('Checks the property in a loop', r'for\s+_\s+in\s+range\(\s*200\s*\)[\s\S]*assert\s+xs\[::-1\]\[::-1\]\s*==\s*xs', 'Assert the property inside a 200-round loop.')],
        ['`xs[::-1]` is a slice that reverses a list.']),
], [('Property test vs example test?', 'Property: a rule checked on many generated inputs. Example: a few hand-picked cases.')])
