# Java Module 8: exceptions.
MOD[0] = 'java-m08'

CONCEPTS.update({
    'java.exceptions': 'try, catch, finally and throw',
    'java.checked': 'checked vs unchecked exceptions and custom exceptions',
    'java.resources': 'try-with-resources',
})

lesson(1, 'Exceptions', 15, ['java.exceptions'], [
    teach('Handling failure', '''
        ```java
        try {
            int laps = Integer.parseInt(text);
        } catch (NumberFormatException e) {
            System.out.println("not a number: " + e.getMessage());
        } finally {
            System.out.println("always runs");
        }
        ```

        `throw new IllegalArgumentException("...")` signals a problem. Catch specific types first; never silently swallow exceptions.
    '''),
    jread('Catching', [
        line('for (String s : new String[]{"58", "fast"}) {', ''),
        line('    try { System.out.println(Integer.parseInt(s) + 1); }', ''),
        line('    catch (NumberFormatException e) { System.out.println("bad: " + s); }', ''),
        line('}', '', ('Second line?', ['`bad: fast`', 'A crash'], 0, '')),
    ], output='59\nbad: fast'),
    teach('The stack trace', '''
        An uncaught exception prints a **stack trace**: the exception type, message, and the chain of method calls (top = where it happened). Read it top-down to find your line.
    '''),
    jread('finally', [
        line('try { System.out.println(10 / 0); }', ''),
        line('catch (ArithmeticException e) { System.out.println("divide by zero"); }', ''),
        line('finally { System.out.println("cleanup"); }', '', ('What is printed last?', ['`cleanup`', '`divide by zero`'], 0, '')),
    ], output='divide by zero\ncleanup'),
    quiz(
        ('When does `finally` run?', ['Always, after try/catch', 'Only on success'], 0, ''),
        ('Which exception does parseInt("x") throw?', ['NumberFormatException', 'NullPointerException'], 0, ''),
    ),
    typealong('Safe average', '''
        ```
        58.0
        error: no laps
        ```
    ''', ['java.exceptions', 'java.list'], [
        walk('Write `static double average(List<Integer> laps)` throwing `IllegalArgumentException("no laps")` when empty', '', '',
             M('static double average(List<Integer> laps) {\n    if (laps.isEmpty()) throw new IllegalArgumentException("no laps");\n    double s = 0;\n    for (int t : laps) s += t;\n    return s / laps.size();\n}'), '',
             [pattern('throw', r'throw\s+new\s+IllegalArgumentException', 'Throw IllegalArgumentException.')]),
        walk('Call it on `List.of(57, 59)` and `List.of()` in try/catch', '', '',
             JMAIN('List<List<Integer>> runs = List.of(List.of(57, 59), List.of());\nfor (List<Integer> laps : runs) {\n    try {\n        System.out.println(average(laps));\n    } catch (IllegalArgumentException e) {\n        System.out.println("error: " + e.getMessage());\n    }\n}'), '',
             [out('avg', '58.0\nerror: no laps')]),
    ], start=jstart('java.util.List')),
    assignment('Checked withdraw', '''
        Write `static int withdraw(int balance, int amount)` throwing `IllegalStateException("insufficient funds")` if amount > balance. Print `withdraw(100, 30)`, then catch and print the message for `withdraw(100, 300)`.
    ''', ['Prints `70` then `insufficient funds`'],
        jprog('static int withdraw(int balance, int amount) {\n    if (amount > balance) throw new IllegalStateException("insufficient funds");\n    return balance - amount;\n}', 'System.out.println(withdraw(100, 30));\ntry {\n    withdraw(100, 300);\n} catch (IllegalStateException e) {\n    System.out.println(e.getMessage());\n}'),
        ['java.exceptions'], [out('Prints `70` then `insufficient funds`', '70\ninsufficient funds')], ['`e.getMessage()`.']),
], [('What does finally guarantee?', 'Its code runs whether or not an exception was thrown.')])

lesson(2, 'Checked and custom exceptions', 15, ['java.checked'], [
    teach('Two kinds', '''
        - **Checked** exceptions (`IOException`, anything extending `Exception` but not `RuntimeException`) must be caught or declared with `throws`.
        - **Unchecked** exceptions (`RuntimeException` and subclasses: `IllegalArgumentException`, `NullPointerException`) don't.

        ```java
        static String load(String path) throws IOException { ... }
        ```

        Use unchecked exceptions for programming errors and invalid arguments; checked for recoverable external failures.
    '''),
    jread('Declaring throws', [
        line('try { risky(); } catch (Exception e) { System.out.println("handled: " + e.getMessage()); }', 'The compiler forces this try because risky() declares a checked exception.'),
    ], output='handled: sensor offline', pre=[line('static void risky() throws Exception { throw new Exception("sensor offline"); }', '')]),
    teach('Custom exceptions', '''
        ```java
        static class PartNotFoundException extends RuntimeException {
            PartNotFoundException(String part) { super("no part: " + part); }
        }
        ```

        A named exception tells callers exactly what failed and lets them catch just that.
    '''),
    jread('Custom type', [
        line('try { throw new PartNotFound("wing"); }', ''),
        line('catch (PartNotFound e) { System.out.println(e.getMessage()); }', '', ('What prints?', ['`no part: wing`', '`wing`'], 0, '')),
    ], output='no part: wing', pre=[line('static class PartNotFound extends RuntimeException { PartNotFound(String p) { super("no part: " + p); } }', '')]),
    quiz(
        ('Must checked exceptions be handled or declared?', ['Yes', 'No'], 0, ''),
        ('IllegalArgumentException is...', ['unchecked', 'checked'], 0, ''),
    ),
    typealong('Parts catalog', '''
        ```
        turbo $900
        error: no part: wing
        ```
    ''', ['java.checked', 'java.exceptions', 'java.map'], [
        walk('Write `static class PartNotFoundException extends RuntimeException` with a constructor taking the part name', '', '',
             M('static class PartNotFoundException extends RuntimeException {\n    PartNotFoundException(String part) {\n        super("no part: " + part);\n    }\n}'), '',
             [pattern('custom', r'extends\s+RuntimeException', 'Extend RuntimeException.')]),
        walk('Write `static int price(String part)` using a `Map.of` catalog that throws for missing parts; look up turbo and wing', '', '',
             M('static final Map<String, Integer> CATALOG = Map.of("turbo", 900, "seat", 300);\n\nstatic int price(String part) {\n    Integer p = CATALOG.get(part);\n    if (p == null) throw new PartNotFoundException(part);\n    return p;\n}') + '\n\n' + JMAIN('for (String part : new String[]{"turbo", "wing"}) {\n    try {\n        System.out.println(part + " $" + price(part));\n    } catch (PartNotFoundException e) {\n        System.out.println("error: " + e.getMessage());\n    }\n}'), '',
             [out('catalog', 'turbo $900\nerror: no part: wing')]),
    ], start=jstart('java.util.Map')),
    assignment('Validation exception', '''
        Write `static class InvalidLapException extends RuntimeException` (message passed through) and `static int checkLap(int secs)` throwing it with `lap must be positive` when secs ≤ 0. Print `checkLap(58)` and then the caught message for `checkLap(-1)`.
    ''', ['Prints `58` then `lap must be positive`'],
        jprog('static class InvalidLapException extends RuntimeException {\n    InvalidLapException(String msg) {\n        super(msg);\n    }\n}\n\nstatic int checkLap(int secs) {\n    if (secs <= 0) throw new InvalidLapException("lap must be positive");\n    return secs;\n}', 'System.out.println(checkLap(58));\ntry {\n    checkLap(-1);\n} catch (InvalidLapException e) {\n    System.out.println(e.getMessage());\n}'),
        ['java.checked', 'java.exceptions'], [out('Prints `58` then `lap must be positive`', '58\nlap must be positive')], ['Pass the message to super.']),
], [('Checked vs unchecked?', 'Checked must be caught or declared; unchecked (RuntimeException) need not.')])

lesson(3, 'try-with-resources', 12, ['java.resources'], [
    teach('Closing automatically', '''
        Files, sockets and database connections must be closed. **try-with-resources** closes anything `AutoCloseable`, even when exceptions fly:

        ```java
        try (var reader = Files.newBufferedReader(path)) {
            ...
        }   // reader.close() called here
        ```

        It's Java's version of C++ RAII. Several resources close in reverse order.
    '''),
    jread('Auto close', [
        line('try (Res a = new Res("file"); Res b = new Res("socket")) {', ''),
        line('    System.out.println("working");', ''),
        line('}', '', ('Which closes first?', ['`socket`', '`file`'], 0, 'Reverse order of opening.')),
    ], output='open file\nopen socket\nworking\nclose socket\nclose file',
       pre=[line('static class Res implements AutoCloseable { final String n; Res(String n) { this.n = n; System.out.println("open " + n); } public void close() { System.out.println("close " + n); } }', '')]),
    teach('Closing on failure', '''
        If the body throws, resources still close before the catch block runs. No more forgotten `close()` in `finally`.
    '''),
    jread('Exception inside', [
        line('try (Res r = new Res("db")) { throw new IllegalStateException("query failed"); }', ''),
        line('catch (IllegalStateException e) { System.out.println("caught " + e.getMessage()); }', ''),
    ], output='open db\nclose db\ncaught query failed',
       pre=[line('static class Res implements AutoCloseable { final String n; Res(String n) { this.n = n; System.out.println("open " + n); } public void close() { System.out.println("close " + n); } }', '')]),
    quiz(
        ('What must a resource implement?', ['AutoCloseable', 'Serializable'], 0, ''),
        ('Does a resource close when the body throws?', ['Yes, before catch runs', 'No'], 0, ''),
    ),
    typealong('Transaction', '''
        ```
        begin
        rollback
        failed: card declined
        begin
        commit
        ```
    ''', ['java.resources', 'java.exceptions'], [
        walk('Write `static class Tx implements AutoCloseable` printing `begin`, with `commit()`, and `close()` printing `rollback` if not committed', '', '',
             M('static class Tx implements AutoCloseable {\n    private boolean done;\n\n    Tx() {\n        System.out.println("begin");\n    }\n\n    void commit() {\n        done = true;\n        System.out.println("commit");\n    }\n\n    public void close() {\n        if (!done) System.out.println("rollback");\n    }\n}'), '',
             [pattern('tx', r'implements\s+AutoCloseable', 'Implement AutoCloseable.')]),
        walk('Write `static void pay(boolean ok)` using try-with-resources; call it with false (catch) and true', '', '',
             M('static void pay(boolean ok) {\n    try (Tx tx = new Tx()) {\n        if (!ok) throw new IllegalStateException("card declined");\n        tx.commit();\n    }\n}') + '\n\n' + JMAIN('try {\n    pay(false);\n} catch (IllegalStateException e) {\n    System.out.println("failed: " + e.getMessage());\n}\npay(true);'), '',
             [out('tx', 'begin\nrollback\nfailed: card declined\nbegin\ncommit')]),
    ], start=jstart()),
    assignment('Lock resource', '''
        Write `static class Lock implements AutoCloseable` printing `lock` when created and `unlock` on close. In main use it in try-with-resources and print `inside` in the body.
    ''', ['Prints `lock`, `inside`, `unlock`'],
        jprog('static class Lock implements AutoCloseable {\n    Lock() {\n        System.out.println("lock");\n    }\n\n    public void close() {\n        System.out.println("unlock");\n    }\n}', 'try (Lock l = new Lock()) {\n    System.out.println("inside");\n}'),
        ['java.resources'], [out('Prints `lock`, `inside`, `unlock`', 'lock\ninside\nunlock')], ['Same as Tx.']),
], [('What does try-with-resources do?', 'Closes AutoCloseable resources automatically, even on exceptions.')])
