# Java Module 12: testing.
MOD[0] = 'java-m12'

CONCEPTS.update({
    'java.junit': 'unit tests and JUnit',
    'java.doubles': 'test doubles: fakes and mocks',
    'java.param-tests': 'parameterised and edge-case tests',
})

lesson(1, 'Unit tests', 15, ['java.junit'], [
    teach('JUnit 5', '''
        ```java
        class LapStatsTest {
            @Test
            void bestFindsFastestLap() {
                assertEquals(57, LapStats.best(List.of(58, 57, 61)));
            }
            @Test
            void emptyListThrows() {
                assertThrows(IllegalArgumentException.class, () -> LapStats.best(List.of()));
            }
        }
        ```

        `./gradlew test` runs every test. Names describe behaviour. Arrange, act, assert. Here you'll build a tiny runner to see what JUnit does underneath.
    '''),
    jread('A mini assertEquals', [
        line('check("adds", 2 + 2, 4);', ''),
        line('check("bad maths", 1 + 1, 3);', ''),
    ], output='✓ adds\n✗ bad maths: expected 3 but was 2',
       pre=[line('static void check(String name, Object got, Object want) {', ''), line('    if (got.equals(want)) System.out.println("✓ " + name);', ''), line('    else System.out.println("✗ " + name + ": expected " + want + " but was " + got);', ''), line('}', '')]),
    teach('Good tests', '''
        Fast, independent, deterministic (no real clock, network or random without a seed). One behaviour per test. A failing test name should tell you what broke.
    '''),
    read('JUnit assertions (reference)', [
        line('assertEquals(expected, actual);', ''),
        line('assertTrue(condition);', ''),
        line('assertThrows(IllegalArgumentException.class, () -> code());', ''),
        line('assertAll(() -> assertEquals(1, a), () -> assertEquals(2, b));', 'Reports every failure, not just the first.'),
    ], intro='Read along.'),
    quiz(
        ('Which annotation marks a JUnit test?', ['`@Test`', '`@Run`'], 0, ''),
        ('A good unit test is...', ['fast, independent and deterministic', 'connected to the real database'], 0, ''),
    ),
    typealong('Testing best()', '''
        ```
        ✓ finds the fastest lap
        ✓ empty list throws
        ✗ ignores negatives: expected 57 but was -1
        2/3 passed
        ```
    ''', ['java.junit', 'java.exceptions', 'java.lambda'], [
        walk('Write a mini runner: `static int passed, total;` and `static void test(String name, Runnable body)` catching `AssertionError`', '', '',
             M('static int passed, total;\n\nstatic void test(String name, Runnable body) {\n    total++;\n    try {\n        body.run();\n        passed++;\n        System.out.println("✓ " + name);\n    } catch (AssertionError e) {\n        System.out.println("✗ " + name + ": " + e.getMessage());\n    }\n}\n\nstatic void assertEq(Object want, Object got) {\n    if (!want.equals(got)) throw new AssertionError("expected " + want + " but was " + got);\n}'), '',
             [pattern('runner', r'static\s+void\s+test\s*\(\s*String\s+name\s*,\s*Runnable\s+body\s*\)', 'Write the runner.')]),
        walk('Write a buggy `best` and three tests; print the summary', 'The failing test found a real bug.', '',
             M('static int best(List<Integer> laps) {\n    if (laps.isEmpty()) throw new IllegalArgumentException("no laps");\n    return Collections.min(laps);\n}') + '\n\n' + JMAIN('test("finds the fastest lap", () -> assertEq(57, best(List.of(58, 57, 61))));\ntest("empty list throws", () -> {\n    try {\n        best(List.of());\n        throw new AssertionError("no exception");\n    } catch (IllegalArgumentException expected) {\n    }\n});\ntest("ignores negatives", () -> assertEq(57, best(List.of(58, -1, 57))));\nSystem.out.println(passed + "/" + total + " passed");'), '',
             [out('tests', '✓ finds the fastest lap\n✓ empty list throws\n✗ ignores negatives: expected 57 but was -1\n2/3 passed')]),
    ], start=jstart('java.util.Collections', 'java.util.List')),
    assignment('Fix and retest', '''
        Copy the runner and `assertEq`. Write a fixed `best` that ignores negative numbers, run the same "finds the fastest lap" and "ignores negatives" tests, and print `2/2 passed`.
    ''', ['Both pass and it prints `2/2 passed`'],
        jprog('static int passed, total;\n\nstatic void test(String name, Runnable body) {\n    total++;\n    try {\n        body.run();\n        passed++;\n        System.out.println("✓ " + name);\n    } catch (AssertionError e) {\n        System.out.println("✗ " + name + ": " + e.getMessage());\n    }\n}\n\nstatic void assertEq(Object want, Object got) {\n    if (!want.equals(got)) throw new AssertionError("expected " + want + " but was " + got);\n}\n\nstatic int best(List<Integer> laps) {\n    int b = Integer.MAX_VALUE;\n    for (int t : laps) {\n        if (t > 0) b = Math.min(b, t);\n    }\n    return b;\n}', 'test("finds the fastest lap", () -> assertEq(57, best(List.of(58, 57, 61))));\ntest("ignores negatives", () -> assertEq(57, best(List.of(58, -1, 57))));\nSystem.out.println(passed + "/" + total + " passed");', ('java.util.List',)),
        ['java.junit', 'java.lambda'], [out('Both pass and it prints `2/2 passed`', '✓ finds the fastest lap\n✓ ignores negatives\n2/2 passed')], ['Skip t <= 0.']),
], [('What does assertThrows check?', 'That the code throws the expected exception type.')])

lesson(2, 'Test doubles', 15, ['java.doubles'], [
    teach('Replacing dependencies', '''
        When code depends on an interface, tests pass a **double**:

        - **Fake**: a working lightweight implementation (in-memory repository).
        - **Stub**: returns canned answers (`clock.now()` → 9:00).
        - **Mock/spy**: records calls so you can verify them.

        **Mockito** generates mocks: `Mailer m = mock(Mailer.class); verify(m).send("ava@x.com", "Welcome");`. Hand-written fakes are often clearer.
    '''),
    jread('A spy', [
        line('SpyMailer m = new SpyMailer();', ''),
        line('new Signup(m).register("nathan@x.com");', ''),
        line('System.out.println(m.sent);', '', ('What prints?', ['`[nathan@x.com:Welcome]`', '`[]`'], 0, '')),
    ], output='[nathan@x.com:Welcome]', imports=('java.util.ArrayList', 'java.util.List'),
       pre=[line('interface Mailer { void send(String to, String subject); }', ''),
            line('static class SpyMailer implements Mailer { final List<String> sent = new ArrayList<>(); public void send(String to, String s) { sent.add(to + ":" + s); } }', ''),
            line('record Signup(Mailer mailer) { void register(String email) { if (email.contains("@")) mailer.send(email, "Welcome"); } }', '')]),
    teach('Don\'t over-mock', '''
        Mock the edges (network, clock, email), not your own simple classes. Tests full of `verify(...)` break on every refactor without catching real bugs.
    '''),
    jread('Stub clock', [
        line('Clock nine = () -> 9;', 'A lambda stub.'),
        line('System.out.println(greet(nine));', '', ('What prints?', ['`Morning`', '`Evening`'], 0, '')),
    ], output='Morning', pre=[line('interface Clock { int hour(); }', ''), line('static String greet(Clock c) { return c.hour() < 12 ? "Morning" : "Evening"; }', '')]),
    quiz(
        ('A spy...', ['records calls for later checks', 'speeds up tests'], 0, ''),
        ('What should you mock?', ['External edges like network and clock', 'Every class'], 0, ''),
    ),
    typealong('Testing a service', '''
        ```
        ✓ sends welcome email
        ✓ rejects invalid address
        ```
    ''', ['java.doubles', 'java.interface', 'java.list'], [
        walk('Declare `interface Mailer`, a `SpyMailer`, and `record Signup(Mailer mailer)` with `boolean register(String email)`', '', '',
             M('interface Mailer {\n    void send(String to, String subject);\n}\n\nstatic class SpyMailer implements Mailer {\n    final List<String> sent = new ArrayList<>();\n\n    public void send(String to, String subject) {\n        sent.add(to + ":" + subject);\n    }\n}\n\nrecord Signup(Mailer mailer) {\n    boolean register(String email) {\n        if (!email.contains("@")) return false;\n        mailer.send(email, "Welcome");\n        return true;\n    }\n}'), '',
             [pattern('spy', r'class\s+SpyMailer\s+implements\s+Mailer', 'Write the spy.')]),
        walk('Check both behaviours with spies and print ✓/✗', '', '',
             JMAIN('SpyMailer a = new SpyMailer();\nnew Signup(a).register("nathan@x.com");\nSystem.out.println((a.sent.equals(List.of("nathan@x.com:Welcome")) ? "✓" : "✗") + " sends welcome email");\nSpyMailer b = new SpyMailer();\nboolean ok = new Signup(b).register("nope");\nSystem.out.println((!ok && b.sent.isEmpty() ? "✓" : "✗") + " rejects invalid address");'), '',
             [out('doubles', '✓ sends welcome email\n✓ rejects invalid address')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List')),
    assignment('Stubbed expiry', '''
        Declare `interface Clock { long now(); }` and `static boolean expired(Clock c, long at)` (now > at). Using lambda stubs returning 100 and 300, print `expired` for at=200: `false` then `true`.
    ''', ['Prints `false` then `true`'],
        jprog('interface Clock {\n    long now();\n}\n\nstatic boolean expired(Clock c, long at) {\n    return c.now() > at;\n}', 'System.out.println(expired(() -> 100, 200));\nSystem.out.println(expired(() -> 300, 200));'),
        ['java.doubles', 'java.interface'], [out('Prints `false` then `true`', 'false\ntrue')], ['Lambdas as stubs.']),
], [('Fake vs stub vs spy?', 'Fake: working light version. Stub: canned answers. Spy: records calls.')])

lesson(3, 'Parameterised tests', 12, ['java.param-tests'], [
    teach('Many cases, one test', '''
        JUnit's `@ParameterizedTest` runs one test body over many inputs:

        ```java
        @ParameterizedTest
        @CsvSource({"0,1", "30,2", "129,4", "200,5"})
        void gearFor(int kmh, int gear) {
            assertEquals(gear, Gears.forSpeed(kmh));
        }
        ```

        Cover **boundaries**: the last value in a range and the first value of the next. Most bugs live there.
    '''),
    jread('Table of cases', [
        line('int[][] cases = {{0, 1}, {29, 1}, {30, 2}, {60, 3}};', 'speed, expected gear'),
        line('int ok = 0;', ''),
        line('for (int[] c : cases) if (gear(c[0]) == c[1]) ok++;', ''),
        line('System.out.println(ok + "/" + cases.length);', '', ('What prints?', ['`4/4`', '`3/4`'], 0, '')),
    ], output='4/4', pre=[line('static int gear(int kmh) { return kmh < 30 ? 1 : kmh < 60 ? 2 : 3; }', '')]),
    teach('Property-style checks', '''
        Some tests check a **rule** over many generated inputs: "sorting twice equals sorting once", "parse(format(x)) == x". Libraries: jqwik. Use a fixed random seed so failures reproduce.
    '''),
    jread('Seeded randomness', [
        line('java.util.Random r = new java.util.Random(42);', 'Same seed, same numbers every run.'),
        line('int fails = 0;', ''),
        line('for (int i = 0; i < 1000; i++) { int x = r.nextInt(1000); if (Math.abs(-x) != x) fails++; }', ''),
        line('System.out.println(fails);', '', ('What prints?', ['`0`', '`1000`'], 0, '')),
    ], output='0'),
    quiz(
        ('Where do bugs cluster?', ['At range boundaries', 'In the middle of ranges'], 0, ''),
        ('Why seed random tests?', ['So failures reproduce', 'Speed'], 0, ''),
    ),
    typealong('Gear table test', '''
        ```
        6/6 cases passed
        ```
    ''', ['java.param-tests', 'java.methods'], [
        walk('Write `static int gearFor(int kmh)` (1 <30, 2 <60, 3 <90, 4 <130, else 5)', '', '',
             M('static int gearFor(int kmh) {\n    if (kmh < 30) return 1;\n    if (kmh < 60) return 2;\n    if (kmh < 90) return 3;\n    if (kmh < 130) return 4;\n    return 5;\n}'), '',
             [pattern('gear', r'static\s+int\s+gearFor', 'Write gearFor.')]),
        walk('Run a table of 6 boundary cases and print how many passed', '', '',
             JMAIN('int[][] cases = {{0, 1}, {29, 1}, {30, 2}, {89, 3}, {129, 4}, {130, 5}};\nint ok = 0;\nfor (int[] c : cases) {\n    if (gearFor(c[0]) == c[1]) ok++;\n    else System.out.println("FAIL speed " + c[0]);\n}\nSystem.out.println(ok + "/" + cases.length + " cases passed");'), '',
             [out('table', '6/6 cases passed')]),
    ], start=jstart()),
    assignment('Leap year table', '''
        Write `static boolean leap(int y)` (divisible by 4, except centuries unless divisible by 400). Test `{2024 true, 2026 false, 1900 false, 2000 true}` in a table and print `4/4`.
    ''', ['Prints `4/4`'],
        jprog('static boolean leap(int y) {\n    return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;\n}', 'int[] years = {2024, 2026, 1900, 2000};\nboolean[] want = {true, false, false, true};\nint ok = 0;\nfor (int i = 0; i < years.length; i++) {\n    if (leap(years[i]) == want[i]) ok++;\n}\nSystem.out.println(ok + "/" + years.length);'),
        ['java.param-tests'], [out('Prints `4/4`', '4/4')], ['Two parallel arrays.']),
], [('What is a parameterised test?', 'One test body run over a table of inputs and expected outputs.')])
