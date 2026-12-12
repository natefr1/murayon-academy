# Java Module 9: functional Java.
MOD[0] = 'java-m09'

CONCEPTS.update({
    'java.lambda': 'lambdas, method references and java.util.function',
    'java.streams': 'streams: filter, map, collect',
    'java.optional': 'Optional',
})

lesson(1, 'Lambdas', 12, ['java.lambda'], [
    teach('Functions as values', '''
        A lambda implements a functional interface:

        ```java
        Predicate<Integer> fast = secs -> secs < 58;
        Function<Integer, Integer> boost = hp -> hp + 50;
        BiFunction<Integer, Integer, Integer> add = (a, b) -> a + b;
        Supplier<String> hello = () -> "hi";
        Consumer<String> log = msg -> System.out.println(msg);
        ```

        **Method references** shorten lambdas: `String::toUpperCase`, `System.out::println`, `Integer::sum`. Captured local variables must be effectively final.
    '''),
    jread('java.util.function', [
        line('Predicate<Integer> fast = s -> s < 58;', ''),
        line('Function<Integer, Integer> boost = hp -> hp + 50;', ''),
        line('System.out.println(fast.test(57) + " " + boost.andThen(boost).apply(255));', '`andThen` chains functions.', ('What prints?', ['`true 355`', '`true 305`'], 0, '')),
    ], output='true 355', imports=('java.util.function.Function', 'java.util.function.Predicate')),
    teach('Comparators', '''
        `Comparator.comparing(Lap::driver)` and `.thenComparingInt(Lap::secs)` build sorting rules from method references.
    '''),
    jread('Method references', [
        line('List<String> names = new ArrayList<>(List.of("sam", "ava"));', ''),
        line('names.replaceAll(String::toUpperCase);', ''),
        line('names.forEach(System.out::println);', ''),
    ], output='SAM\nAVA', imports=('java.util.ArrayList', 'java.util.List')),
    quiz(
        ('Which interface takes a value and returns boolean?', ['Predicate', 'Supplier'], 0, ''),
        ('`String::toUpperCase` is a...', ['method reference', 'string'], 0, ''),
    ),
    typealong('Rule engine', '''
        ```
        57: fast
        61: slow
        ```
    ''', ['java.lambda', 'java.list'], [
        walk('Write `static String classify(int secs, Predicate<Integer> isFast)` returning `fast` or `slow`', '', '', M('static String classify(int secs, Predicate<Integer> isFast) {\n    return isFast.test(secs) ? "fast" : "slow";\n}'), '',
             [pattern('pred', r'Predicate\s*<\s*Integer\s*>', 'Take a Predicate<Integer>.')]),
        walk('Classify 57 and 61 with a lambda using a captured `target = 59`', '', '', JMAIN('int target = 59;\nfor (int t : List.of(57, 61)) System.out.println(t + ": " + classify(t, s -> s < target));'), '',
             [out('rules', '57: fast\n61: slow')]),
    ], start=jstart('java.util.List', 'java.util.function.Predicate')),
    assignment('Compose', '''
        Create `Function<Integer, Integer> doubleIt = x -> x * 2;` and `Function<Integer, Integer> plusOne = x -> x + 1;`. Print `doubleIt.andThen(plusOne).apply(5)` and `doubleIt.compose(plusOne).apply(5)`.
    ''', ['Prints `11` then `12`'],
        jprog('', 'Function<Integer, Integer> doubleIt = x -> x * 2;\nFunction<Integer, Integer> plusOne = x -> x + 1;\nSystem.out.println(doubleIt.andThen(plusOne).apply(5));\nSystem.out.println(doubleIt.compose(plusOne).apply(5));', ('java.util.function.Function',)),
        ['java.lambda'], [out('Prints `11` then `12`', '11\n12')], ['compose runs the argument first.']),
], [('What is a functional interface?', 'An interface with one abstract method, implementable by a lambda.')])

lesson(2, 'Streams', 15, ['java.streams'], [
    teach('Pipelines over data', '''
        ```java
        List<String> fast = laps.stream()
            .filter(l -> l.secs() < 59)
            .sorted(Comparator.comparingInt(Lap::secs))
            .map(Lap::driver)
            .toList();
        int total = laps.stream().mapToInt(Lap::secs).sum();
        ```

        Streams are lazy: nothing runs until a **terminal** operation (`toList`, `sum`, `count`, `collect`, `forEach`).
    '''),
    jread('Pipeline', [
        line('List<Integer> laps = List.of(58, 61, 57, 59);', ''),
        line('System.out.println(laps.stream().filter(t -> t < 60).map(t -> t * 1000).toList());', '', ('What prints?', ['`[58000, 57000, 59000]`', '`[58, 57, 59]`'], 0, '')),
    ], output='[58000, 57000, 59000]', imports=('java.util.List',)),
    teach('Grouping', '''
        `Collectors.groupingBy(Lap::driver, Collectors.counting())` builds a `Map<String, Long>`; `averagingInt`, `minBy` and `joining(", ")` are other collectors.
    '''),
    jread('groupingBy', [
        line('List<Lap> laps = List.of(new Lap("Ava", 58), new Lap("Sam", 57), new Lap("Ava", 56));', ''),
        line('Map<String, Long> counts = laps.stream().collect(Collectors.groupingBy(Lap::driver, TreeMap::new, Collectors.counting()));', 'TreeMap::new keeps keys sorted.'),
        line('System.out.println(counts);', '', ('What prints?', ['`{Ava=2, Sam=1}`', '`{Sam=1, Ava=2}`'], 0, '')),
    ], output='{Ava=2, Sam=1}', imports=('java.util.List', 'java.util.Map', 'java.util.TreeMap', 'java.util.stream.Collectors'), pre=[line('record Lap(String driver, int secs) {}', '')]),
    quiz(
        ('When does a stream pipeline run?', ['At the terminal operation', 'At filter()'], 0, ''),
        ('Sum ints from objects?', ['`mapToInt(...).sum()`', '`map(...).sum()`'], 0, ''),
    ),
    typealong('Session report', '''
        ```
        fast: Ava, Sam, Ava
        total: 231
        best by driver: {Ava=56, Lee=60, Sam=57}
        ```
    ''', ['java.streams', 'java.record', 'java.lambda'], [
        walk('Declare `record Lap(String driver, int secs) {}`', '', '', M('record Lap(String driver, int secs) {}'), '',
             [pattern('rec', r'record\s+Lap', 'Declare Lap.')]),
        walk('With streams: names of laps under 59 sorted by time, the total, and best per driver with `Collectors.toMap(..., Math::min, TreeMap::new)`', '', '',
             JMAIN('List<Lap> laps = List.of(new Lap("Ava", 58), new Lap("Sam", 57), new Lap("Lee", 60), new Lap("Ava", 56));\nString fast = laps.stream()\n    .filter(l -> l.secs() < 59)\n    .sorted(Comparator.comparingInt(Lap::secs))\n    .map(Lap::driver)\n    .collect(Collectors.joining(", "));\nSystem.out.println("fast: " + fast);\nSystem.out.println("total: " + laps.stream().mapToInt(Lap::secs).sum());\nMap<String, Integer> best = laps.stream().collect(Collectors.toMap(Lap::driver, Lap::secs, Math::min, TreeMap::new));\nSystem.out.println("best by driver: " + best);'), '',
             [out('report', 'fast: Ava, Sam, Ava\ntotal: 231\nbest by driver: {Ava=56, Lee=60, Sam=57}')]),
    ], start=jstart('java.util.Comparator', 'java.util.List', 'java.util.Map', 'java.util.TreeMap', 'java.util.stream.Collectors')),
    assignment('Even squares', '''
        Using `IntStream.rangeClosed(1, 10)`, keep even numbers, square them, and print them joined with spaces: `4 16 36 64 100`.
    ''', ['Prints `4 16 36 64 100`'],
        jprog('', 'String out = IntStream.rangeClosed(1, 10)\n    .filter(n -> n % 2 == 0)\n    .map(n -> n * n)\n    .mapToObj(String::valueOf)\n    .collect(Collectors.joining(" "));\nSystem.out.println(out);', ('java.util.stream.Collectors', 'java.util.stream.IntStream')),
        ['java.streams'], [out('Prints `4 16 36 64 100`', '4 16 36 64 100')], ['`mapToObj(String::valueOf)` before joining.']),
], [('What is a terminal operation?', 'The step (toList, sum, collect...) that makes a stream actually run.')])

lesson(3, 'Optional', 12, ['java.optional'], [
    teach('Maybe a value, explicitly', '''
        Returning `null` invites `NullPointerException`. `Optional<T>` makes "might be missing" part of the type:

        ```java
        Optional<Lap> best = laps.stream().min(Comparator.comparingInt(Lap::secs));
        best.map(Lap::driver).orElse("none");
        best.ifPresent(l -> System.out.println(l));
        ```

        Use it for return values, not fields or parameters.
    '''),
    jread('orElse', [
        line('Optional<Integer> a = Optional.of(58);', ''),
        line('Optional<Integer> b = Optional.empty();', ''),
        line('System.out.println(a.map(x -> x + 1).orElse(0) + " " + b.map(x -> x + 1).orElse(0));', '', ('What prints?', ['`59 0`', '`59 null`'], 0, '')),
    ], output='59 0', imports=('java.util.Optional',)),
    teach('Avoid get()', '''
        `optional.get()` throws if empty, which defeats the point. Prefer `orElse`, `orElseThrow(() -> new X(...))`, `map`, `filter`, `ifPresentOrElse`.
    '''),
    jread('Streams return Optionals', [
        line('Optional<Integer> slow = List.of(58, 61).stream().filter(t -> t > 70).findFirst();', ''),
        line('System.out.println(slow.isPresent() + " " + slow.orElse(-1));', '', ('What prints?', ['`false -1`', '`true 61`'], 0, '')),
    ], output='false -1', imports=('java.util.List', 'java.util.Optional')),
    quiz(
        ('Why Optional over null?', ['The type says the value may be missing', 'It is faster'], 0, ''),
        ('Safer than `get()`?', ['`orElse(...)` / `orElseThrow(...)`', '`isEmpty()` alone'], 0, ''),
    ),
    typealong('Find a driver', '''
        ```
        Sam: 57
        Lee: no laps
        ```
    ''', ['java.optional', 'java.streams', 'java.record'], [
        walk('Declare `record Lap(String driver, int secs) {}` and `static Optional<Lap> bestOf(List<Lap> laps, String who)`', '', '',
             M('record Lap(String driver, int secs) {}\n\nstatic Optional<Lap> bestOf(List<Lap> laps, String who) {\n    return laps.stream()\n        .filter(l -> l.driver().equals(who))\n        .min(Comparator.comparingInt(Lap::secs));\n}'), '',
             [pattern('opt', r'static\s+Optional\s*<\s*Lap\s*>\s+bestOf', 'Return Optional<Lap>.')]),
        walk('Look up Sam and Lee, printing the time or `no laps` with `map`/`orElse`', '', '',
             JMAIN('List<Lap> laps = List.of(new Lap("Ava", 58), new Lap("Sam", 59), new Lap("Sam", 57));\nfor (String who : List.of("Sam", "Lee")) {\n    System.out.println(who + ": " + bestOf(laps, who).map(l -> String.valueOf(l.secs())).orElse("no laps"));\n}'), '',
             [out('find', 'Sam: 57\nLee: no laps')]),
    ], start=jstart('java.util.Comparator', 'java.util.List', 'java.util.Optional')),
    assignment('Price lookup', '''
        Write `static Optional<Integer> priceOf(String part)` returning 900 for turbo, 300 for seat, else empty. Print `priceOf("seat").orElse(0)` and `priceOf("wing").orElse(0)`.
    ''', ['Prints `300` then `0`'],
        jprog('static Optional<Integer> priceOf(String part) {\n    return switch (part) {\n        case "turbo" -> Optional.of(900);\n        case "seat" -> Optional.of(300);\n        default -> Optional.empty();\n    };\n}', 'System.out.println(priceOf("seat").orElse(0));\nSystem.out.println(priceOf("wing").orElse(0));', ('java.util.Optional',)),
        ['java.optional'], [out('Prints `300` then `0`', '300\n0')], ['`Optional.empty()` for missing.']),
], [('What is Optional for?', 'Return values that may be absent, without null.')])
