# Java Module 17: JVM performance.
MOD[0] = 'java-m17'

CONCEPTS.update({
    'java.memory': 'heap, stack and garbage collection',
    'java.costs': 'hidden costs: boxing, string building, allocations',
    'java.benchmark': 'measuring performance and choosing algorithms',
})

lesson(1, 'Memory and GC', 15, ['java.memory'], [
    teach('Where objects live', '''
        - **Stack**: each thread's method frames, local primitives and references.
        - **Heap**: every object (`new`). The **garbage collector** frees objects that nothing references.

        Modern collectors (G1, ZGC) are generational: most objects die young and are cheap to collect. Tune with flags like `-Xmx2g` (max heap) and `-XX:+UseZGC` (low pause times for trading or game servers).
    '''),
    jread('Runtime memory', [
        line('Runtime rt = Runtime.getRuntime();', ''),
        line('long max = rt.maxMemory();', 'The -Xmx limit (or a default).'),
        line('System.out.println(max > 0 ? "heap limit known" : "unknown");', '', ('What prints?', ['`heap limit known`', '`unknown`'], 0, '')),
    ], output='heap limit known'),
    teach('Leaks still happen', '''
        GC frees **unreachable** objects. A static `List` that keeps growing, or a cache without eviction, keeps objects reachable forever: a memory leak. Heap dumps (VisualVM, Eclipse MAT) show what's holding memory.
    '''),
    jread('Reachability', [
        line('List<int[]> cache = new ArrayList<>();', ''),
        line('for (int i = 0; i < 3; i++) cache.add(new int[1000]);', 'Still referenced, so never collected.'),
        line('cache.clear();', 'Now unreachable: eligible for GC.'),
        line('System.out.println(cache.size());', '', ('What prints?', ['`0`', '`3`'], 0, '')),
    ], output='0', imports=('java.util.ArrayList', 'java.util.List')),
    quiz(
        ('Where do objects created with new live?', ['The heap', 'The stack'], 0, ''),
        ('Can Java leak memory?', ['Yes, by keeping references alive', 'No, never'], 0, ''),
    ),
    typealong('Bounded cache', '''
        ```
        size 3, oldest evicted: lap1
        ```
    ''', ['java.memory', 'java.map'], [
        walk('Write `static class BoundedCache<K, V> extends LinkedHashMap<K, V>` overriding `removeEldestEntry` to keep at most N entries', 'Prevents an ever-growing cache.', '',
             M('static class BoundedCache<K, V> extends LinkedHashMap<K, V> {\n    private final int max;\n\n    BoundedCache(int max) {\n        this.max = max;\n    }\n\n    @Override\n    protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {\n        return size() > max;\n    }\n}'), '',
             [pattern('evict', r'removeEldestEntry', 'Override removeEldestEntry.')]),
        walk('Put four laps into a cache of 3 and print the size and whether lap1 was evicted', '', '',
             JMAIN('BoundedCache<String, Integer> cache = new BoundedCache<>(3);\nfor (int i = 1; i <= 4; i++) cache.put("lap" + i, 55 + i);\nSystem.out.println("size " + cache.size() + ", oldest evicted: " + (cache.containsKey("lap1") ? "none" : "lap1"));'), '',
             [out('cache', 'size 3, oldest evicted: lap1')]),
    ], start=jstart('java.util.LinkedHashMap', 'java.util.Map')),
    assignment('Clear the leak', '''
        Add five `new byte[1024]` arrays to a `List<byte[]>`, print its size, then clear it and print the size again.
    ''', ['Prints `5` then `0`'],
        jprog('', 'List<byte[]> buffers = new ArrayList<>();\nfor (int i = 0; i < 5; i++) buffers.add(new byte[1024]);\nSystem.out.println(buffers.size());\nbuffers.clear();\nSystem.out.println(buffers.size());', ('java.util.ArrayList', 'java.util.List')),
        ['java.memory'], [out('Prints `5` then `0`', '5\n0')], ['`clear()` drops the references.']),
], [('What does the GC collect?', 'Objects no longer reachable from any live reference.')])

lesson(2, 'Hidden costs', 15, ['java.costs'], [
    teach('Small things in hot loops', '''
        - **Boxing**: `List<Integer>` stores objects; summing a million boxes is slower than an `int[]`.
        - **String concatenation in loops** creates many temporary strings; use `StringBuilder`.
        - **Allocations** in tight loops pressure the GC; reuse buffers.
        - Use primitive streams (`IntStream`) and presize collections (`new ArrayList<>(n)`).

        Only optimise code that profiling shows is hot.
    '''),
    jread('StringBuilder', [
        line('StringBuilder sb = new StringBuilder();', ''),
        line('for (int i = 1; i <= 5; i++) sb.append(i).append(i < 5 ? "," : "");', 'One growing buffer, not 10 temporary strings.'),
        line('System.out.println(sb);', '', ('What prints?', ['`1,2,3,4,5`', '`12345`'], 0, '')),
    ], output='1,2,3,4,5'),
    teach('Integer caching trap', '''
        `Integer` values -128..127 are cached, so `==` on boxes sometimes "works" and sometimes doesn't. Always compare boxed numbers with `.equals` (or unbox).
    '''),
    jread('== on boxes', [
        line('Integer a = 127, b = 127, c = 1000, d = 1000;', ''),
        line('System.out.println((a == b) + " " + (c == d) + " " + c.equals(d));', '', ('What prints?', ['`true false true`', '`true true true`'], 0, 'Only small values are cached.')),
    ], output='true false true'),
    quiz(
        ('Faster for summing a million numbers?', ['int[]', 'List<Integer>'], 0, ''),
        ('Compare two Integer objects with...', ['.equals', '=='], 0, ''),
    ),
    typealong('Counting allocations away', '''
        ```
        boxed sum 499500
        primitive sum 499500
        same: true
        ```
    ''', ['java.costs', 'java.list', 'java.streams'], [
        walk('Write `static long boxedSum(int n)` (List<Integer>) and `static long primitiveSum(int n)` (int[] / loop)', '', '',
             M('static long boxedSum(int n) {\n    List<Integer> xs = new ArrayList<>(n);\n    for (int i = 0; i < n; i++) xs.add(i);\n    long s = 0;\n    for (Integer x : xs) s += x;\n    return s;\n}\n\nstatic long primitiveSum(int n) {\n    int[] xs = new int[n];\n    for (int i = 0; i < n; i++) xs[i] = i;\n    long s = 0;\n    for (int x : xs) s += x;\n    return s;\n}'), '',
             [pattern('both', r'boxedSum[\s\S]*primitiveSum', 'Write both versions.')]),
        walk('Print both for n = 1000 and that they match', '', '', JMAIN('long a = boxedSum(1000), b = primitiveSum(1000);\nSystem.out.println("boxed sum " + a);\nSystem.out.println("primitive sum " + b);\nSystem.out.println("same: " + (a == b));'), '',
             [out('sums', 'boxed sum 499500\nprimitive sum 499500\nsame: true')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List')),
    assignment('Join with StringBuilder', '''
        Build `A-B-C-D` from the letters A..D with a `StringBuilder` in a loop (no `+` inside the loop) and print it.
    ''', ['Prints `A-B-C-D`', 'Uses StringBuilder'],
        jprog('', 'StringBuilder sb = new StringBuilder();\nfor (char c = \'A\'; c <= \'D\'; c++) {\n    if (sb.length() > 0) sb.append(\'-\');\n    sb.append(c);\n}\nSystem.out.println(sb);'),
        ['java.costs'], [out('Prints `A-B-C-D`', 'A-B-C-D'), pattern('Uses StringBuilder', r'StringBuilder', 'Use a StringBuilder.')], ['Append a dash before every letter but the first.']),
], [('Why avoid string + in loops?', 'Each + creates a new temporary String.')])

lesson(3, 'Measuring performance', 15, ['java.benchmark'], [
    teach('Benchmarks lie unless done right', '''
        The JIT optimises code as it warms up, and may delete work whose result is unused. Use **JMH** (Java Microbenchmark Harness) for real numbers:

        ```java
        @Benchmark
        public long sum(State s) { return s.data.stream().mapToLong(x -> x).sum(); }
        ```

        For whole apps: profilers (async-profiler, JFR + JDK Mission Control). And remember: algorithm choice beats micro-tuning.
    '''),
    jread('Counting work', [
        line('long ops = 0;', 'Counting operations gives the same answer on every machine.'),
        line('int n = 1000;', ''),
        line('for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) ops++;', 'All pairs: O(n²).'),
        line('System.out.println(ops);', '', ('What prints?', ['`499500`', '`1000`'], 0, '')),
    ], output='499500'),
    teach('JFR', '''
        `java -XX:StartFlightRecording=duration=30s,filename=app.jfr -jar app.jar` records CPU, allocation and GC events with tiny overhead, even in production.
    '''),
    jread('nanoTime', [
        line('long t0 = System.nanoTime();', ''),
        line('long s = 0; for (int i = 0; i < 1000; i++) s += i;', ''),
        line('long elapsed = System.nanoTime() - t0;', 'Use nanoTime (monotonic), not currentTimeMillis, for durations.'),
        line('System.out.println(s + " " + (elapsed >= 0));', '', ('What prints?', ['`499500 true`', '`499500 false`'], 0, '')),
    ], output='499500 true'),
    quiz(
        ('Why use JMH?', ['It handles JIT warm-up and dead-code elimination', 'It is the only timer'], 0, ''),
        ('Clock for measuring durations?', ['System.nanoTime()', 'System.currentTimeMillis()'], 0, ''),
    ),
    typealong('O(n²) vs O(n)', '''
        ```
        slow: dup=true ops=19900
        fast: dup=true ops=200
        ```
    ''', ['java.benchmark', 'java.set'], [
        walk('Write `static boolean slowDup(int[] a, long[] ops)` comparing all pairs, counting comparisons', '', '',
             M('static boolean slowDup(int[] a, long[] ops) {\n    boolean found = false;\n    for (int i = 0; i < a.length; i++)\n        for (int j = i + 1; j < a.length; j++) {\n            ops[0]++;\n            if (a[i] == a[j]) found = true;\n        }\n    return found;\n}'), '',
             [pattern('slow', r'static\s+boolean\s+slowDup', 'Write slowDup.')]),
        walk('Write `static boolean fastDup(int[] a, long[] ops)` with a HashSet; compare on 200 numbers with one duplicate', '', '',
             M('static boolean fastDup(int[] a, long[] ops) {\n    Set<Integer> seen = new HashSet<>();\n    boolean found = false;\n    for (int x : a) {\n        ops[0]++;\n        if (!seen.add(x)) found = true;\n    }\n    return found;\n}') + '\n\n' + JMAIN('int[] a = new int[200];\nfor (int i = 0; i < 200; i++) a[i] = i;\na[199] = 5;\nlong[] s = {0}, f = {0};\nboolean d1 = slowDup(a, s), d2 = fastDup(a, f);\nSystem.out.println("slow: dup=" + d1 + " ops=" + s[0]);\nSystem.out.println("fast: dup=" + d2 + " ops=" + f[0]);'), '',
             [out('ops', 'slow: dup=true ops=19900\nfast: dup=true ops=200')]),
    ], start=jstart('java.util.HashSet', 'java.util.Set')),
    assignment('Binary search steps', '''
        Write `static int steps(int[] sorted, int target)` counting iterations of binary search. For `0..1023` and target 1023, print `11`.
    ''', ['Prints `11`'],
        jprog('static int steps(int[] sorted, int target) {\n    int lo = 0, hi = sorted.length - 1, n = 0;\n    while (lo <= hi) {\n        n++;\n        int mid = (lo + hi) >>> 1;\n        if (sorted[mid] == target) break;\n        if (sorted[mid] < target) lo = mid + 1;\n        else hi = mid - 1;\n    }\n    return n;\n}', 'int[] a = new int[1024];\nfor (int i = 0; i < a.length; i++) a[i] = i;\nSystem.out.println(steps(a, 1023));'),
        ['java.benchmark'], [out('Prints `11`', '11')], ['`(lo + hi) >>> 1` avoids overflow.']),
], [('First step to make code faster?', 'Measure, then fix the algorithm before micro-tuning.')])
