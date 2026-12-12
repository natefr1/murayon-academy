# Java Module 13: concurrency.
MOD[0] = 'java-m13'

CONCEPTS.update({
    'java.executors': 'threads, executors and futures',
    'java.sync': 'races, synchronized, atomics and concurrent collections',
    'java.async': 'CompletableFuture and virtual threads',
})

lesson(1, 'Executors', 15, ['java.executors'], [
    teach('Don\'t manage threads by hand', '''
        An **ExecutorService** runs tasks on a pool of threads and hands back `Future`s:

        ```java
        try (ExecutorService pool = Executors.newFixedThreadPool(4)) {
            Future<Integer> f = pool.submit(() -> simulateLap());
            int secs = f.get();          // waits for the result
        }                                // Java 21: close() waits for tasks
        ```

        `Callable` returns a value; `Runnable` doesn't.
    '''),
    jread('Futures', [
        line('try (ExecutorService pool = Executors.newFixedThreadPool(2)) {', ''),
        line('    Future<Integer> a = pool.submit(() -> 255);', ''),
        line('    Future<Integer> b = pool.submit(() -> 205);', ''),
        line('    System.out.println(a.get() + b.get());', ''),
        line('} catch (Exception e) { System.out.println("failed"); }', '`get()` throws checked exceptions.', ('What prints?', ['`460`', '`failed`'], 0, '')),
    ], output='460', imports=('java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors', 'java.util.concurrent.Future')),
    teach('invokeAll', '''
        `pool.invokeAll(listOfCallables)` runs a batch and returns their futures in order: perfect for "simulate these 8 setups in parallel".
    '''),
    jread('invokeAll', [
        line('List<Callable<Integer>> jobs = List.of(() -> 1, () -> 2, () -> 3);', ''),
        line('int sum = 0;', ''),
        line('try (ExecutorService pool = Executors.newFixedThreadPool(3)) { for (Future<Integer> f : pool.invokeAll(jobs)) sum += f.get(); }', ''),
        line('catch (Exception e) { sum = -1; }', ''),
        line('System.out.println(sum);', '', ('What prints?', ['`6`', '`-1`'], 0, '')),
    ], output='6', imports=('java.util.List', 'java.util.concurrent.Callable', 'java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors', 'java.util.concurrent.Future')),
    quiz(
        ('What does `future.get()` do?', ['Waits for and returns the result', 'Starts the task'], 0, ''),
        ('Callable vs Runnable?', ['Callable returns a value', 'Runnable returns a value'], 0, ''),
    ),
    typealong('Parallel simulations', '''
        ```
        best setup 2: 57.5s
        ```
    ''', ['java.executors', 'java.lambda', 'java.list'], [
        walk('Write `static double simulate(double setup)` returning `60 - setup * 2.5`', '', '', M('static double simulate(double setup) {\n    return 60 - setup * 2.5;\n}'), '',
             [pattern('sim', r'static\s+double\s+simulate', 'Write simulate.')]),
        walk('Submit setups 0, 1, 0.4 to a fixed pool, collect futures, print the best index (1-based) and time', '', '',
             '    public static void main(String[] args) throws Exception {\n        double[] setups = {0.0, 1.0, 0.4};\n        List<Future<Double>> runs = new ArrayList<>();\n        try (ExecutorService pool = Executors.newFixedThreadPool(3)) {\n            for (double s : setups) runs.add(pool.submit(() -> simulate(s)));\n            int best = 0;\n            for (int i = 1; i < runs.size(); i++) if (runs.get(i).get() < runs.get(best).get()) best = i;\n            System.out.println("best setup " + (best + 1) + ": " + runs.get(best).get() + "s");\n        }\n    }\n}', '`throws Exception` covers get()\'s checked exceptions.',
             [out('sims', 'best setup 2: 57.5s')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List', 'java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors', 'java.util.concurrent.Future')),
    assignment('Two tasks', '''
        In `main(...) throws Exception`, submit `() -> 12 * 12` and `() -> 5 * 5` to a fixed pool of 2 and print the sum of their results.
    ''', ['Prints `169`'],
        jstart('java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors', 'java.util.concurrent.Future') + '\n    public static void main(String[] args) throws Exception {\n        try (ExecutorService pool = Executors.newFixedThreadPool(2)) {\n            Future<Integer> a = pool.submit(() -> 12 * 12);\n            Future<Integer> b = pool.submit(() -> 5 * 5);\n            System.out.println(a.get() + b.get());\n        }\n    }\n}',
        ['java.executors'], [out('Prints `169`', '169')], ['Two submits, two gets.']),
], [('Why use an ExecutorService?', 'It manages a pool of threads and returns futures for task results.')])

lesson(2, 'Shared state', 15, ['java.sync'], [
    teach('Races and fixes', '''
        `count++` from many threads loses updates (read, add, write can interleave). Fixes:

        - `synchronized` methods/blocks: one thread at a time.
        - `AtomicInteger` / `LongAdder` for counters.
        - Concurrent collections: `ConcurrentHashMap`, `CopyOnWriteArrayList`, `BlockingQueue`.
        - Best: don't share; give each task its own data and combine results.
    '''),
    jread('AtomicInteger', [
        line('AtomicInteger hits = new AtomicInteger();', ''),
        line('try (ExecutorService pool = Executors.newFixedThreadPool(4)) {', ''),
        line('    for (int t = 0; t < 4; t++) pool.submit(() -> { for (int i = 0; i < 25_000; i++) hits.incrementAndGet(); });', ''),
        line('}', 'close() waits for all tasks.'),
        line('System.out.println(hits.get());', '', ('What prints?', ['`100000`', 'Something random'], 0, '')),
    ], output='100000', imports=('java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors', 'java.util.concurrent.atomic.AtomicInteger')),
    teach('ConcurrentHashMap', '''
        `map.merge(key, 1, Integer::sum)` on a `ConcurrentHashMap` is atomic per key, so many threads can tally safely.
    '''),
    jread('Concurrent tally', [
        line('ConcurrentHashMap<String, Integer> sold = new ConcurrentHashMap<>();', ''),
        line('try (ExecutorService pool = Executors.newFixedThreadPool(4)) {', ''),
        line('    for (int t = 0; t < 4; t++) pool.submit(() -> { for (int i = 0; i < 1000; i++) sold.merge("turbo", 1, Integer::sum); });', ''),
        line('}', ''),
        line('System.out.println(sold.get("turbo"));', '', ('What prints?', ['`4000`', 'Less than 4000'], 0, '')),
    ], output='4000', imports=('java.util.concurrent.ConcurrentHashMap', 'java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors')),
    quiz(
        ('Why does `count++` race?', ['Read-modify-write steps interleave', 'It is slow'], 0, ''),
        ('Thread-safe map?', ['ConcurrentHashMap', 'HashMap'], 0, ''),
    ),
    typealong('Synchronized account', '''
        ```
        balance 4000
        ```
    ''', ['java.sync', 'java.executors', 'java.encapsulation'], [
        walk('Write `static class Account` with a private `long balance` and `synchronized` `deposit` and `get`', '', '',
             M('static class Account {\n    private long balance;\n\n    synchronized void deposit(long x) {\n        balance += x;\n    }\n\n    synchronized long get() {\n        return balance;\n    }\n}'), '',
             [pattern('sync', r'synchronized\s+void\s+deposit', 'Make deposit synchronized.')]),
        walk('Have 4 pool tasks deposit 1, 1000 times each; print the balance', '', '',
             JMAIN('Account acct = new Account();\ntry (ExecutorService pool = Executors.newFixedThreadPool(4)) {\n    for (int t = 0; t < 4; t++) {\n        pool.submit(() -> {\n            for (int i = 0; i < 1000; i++) acct.deposit(1);\n        });\n    }\n}\nSystem.out.println("balance " + acct.get());'), '',
             [out('acct', 'balance 4000')]),
    ], start=jstart('java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors')),
    assignment('Atomic sum', '''
        Use an `AtomicLong total` and a pool of 2 tasks, each adding 1..1000 with `addAndGet`. Print the total (`1001000`).
    ''', ['Prints `1001000`'],
        jprog('', 'AtomicLong total = new AtomicLong();\ntry (ExecutorService pool = Executors.newFixedThreadPool(2)) {\n    for (int t = 0; t < 2; t++) {\n        pool.submit(() -> {\n            for (int i = 1; i <= 1000; i++) total.addAndGet(i);\n        });\n    }\n}\nSystem.out.println(total.get());', ('java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors', 'java.util.concurrent.atomic.AtomicLong')),
        ['java.sync', 'java.executors'], [out('Prints `1001000`', '1001000')], ['2 × 500500.']),
], [('Best way to avoid races?', 'Don\'t share mutable state; otherwise synchronize or use atomics.')])

lesson(3, 'CompletableFuture and virtual threads', 15, ['java.async'], [
    teach('Composing async work', '''
        `CompletableFuture` chains steps without blocking:

        ```java
        CompletableFuture<Integer> hp = CompletableFuture.supplyAsync(() -> fetchHp("RX-7"));
        hp.thenApply(h -> h + 50)
          .thenAccept(System.out::println)
          .join();
        CompletableFuture.allOf(a, b).join();   // wait for several
        ```

        **Virtual threads** (Java 21) are cheap threads managed by the JVM: `Executors.newVirtualThreadPerTaskExecutor()` lets a server handle 100,000 blocking requests with simple code.
    '''),
    jread('Chaining', [
        line('int r = CompletableFuture.supplyAsync(() -> 255).thenApply(h -> h + 50).thenCombine(CompletableFuture.supplyAsync(() -> 5), Integer::sum).join();', ''),
        line('System.out.println(r);', '', ('What prints?', ['`310`', '`305`'], 0, '')),
    ], output='310', imports=('java.util.concurrent.CompletableFuture',)),
    teach('Handling failures', '''
        `.exceptionally(ex -> fallback)` recovers; `.orTimeout(2, SECONDS)` fails slow calls. Exceptions inside are wrapped in `CompletionException` by `join()`.
    '''),
    jread('Virtual threads', [
        line('AtomicInteger done = new AtomicInteger();', ''),
        line('try (ExecutorService ex = Executors.newVirtualThreadPerTaskExecutor()) {', ''),
        line('    for (int i = 0; i < 10_000; i++) ex.submit(() -> { done.incrementAndGet(); });', 'Ten thousand threads, cheaply.'),
        line('}', ''),
        line('System.out.println(done.get());', '', ('What prints?', ['`10000`', 'OutOfMemoryError'], 0, '')),
    ], output='10000', imports=('java.util.concurrent.ExecutorService', 'java.util.concurrent.Executors', 'java.util.concurrent.atomic.AtomicInteger')),
    quiz(
        ('What does thenApply do?', ['Transforms the result when ready', 'Blocks the thread'], 0, ''),
        ('Main benefit of virtual threads?', ['Huge numbers of cheap blocking threads', 'Faster maths'], 0, ''),
    ),
    typealong('Parallel lookups', '''
        ```
        RX-7 255 hp, S13 205 hp
        Civic: unknown
        ```
    ''', ['java.async', 'java.map', 'java.lambda'], [
        walk('Write `static CompletableFuture<Integer> hp(String model)` using a `Map.of` catalog that fails with `IllegalArgumentException` for unknown models', '', '',
             M('static final Map<String, Integer> HP = Map.of("RX-7", 255, "S13", 205);\n\nstatic CompletableFuture<Integer> hp(String model) {\n    return CompletableFuture.supplyAsync(() -> {\n        Integer h = HP.get(model);\n        if (h == null) throw new IllegalArgumentException("unknown");\n        return h;\n    });\n}'), '',
             [pattern('cf', r'CompletableFuture\s*<\s*Integer\s*>\s+hp', 'Return CompletableFuture<Integer>.')]),
        walk('Combine RX-7 and S13 with `thenCombine`; look up Civic with `exceptionally` returning -1', '', '',
             JMAIN('String both = hp("RX-7").thenCombine(hp("S13"), (a, b) -> "RX-7 " + a + " hp, S13 " + b + " hp").join();\nSystem.out.println(both);\nint civic = hp("Civic").exceptionally(ex -> -1).join();\nSystem.out.println("Civic: " + (civic < 0 ? "unknown" : civic + " hp"));'), '',
             [out('cf', 'RX-7 255 hp, S13 205 hp\nCivic: unknown')]),
    ], start=jstart('java.util.Map', 'java.util.concurrent.CompletableFuture')),
    assignment('Async price', '''
        Use `CompletableFuture.supplyAsync(() -> 900)` and `.thenApply(p -> p * 2)`, then `join()` and print the result.
    ''', ['Prints `1800`'],
        jprog('', 'int r = CompletableFuture.supplyAsync(() -> 900).thenApply(p -> p * 2).join();\nSystem.out.println(r);', ('java.util.concurrent.CompletableFuture',)),
        ['java.async'], [out('Prints `1800`', '1800')], ['`join()` waits.']),
], [('What are virtual threads for?', 'Running very many blocking tasks cheaply with simple code.')])
