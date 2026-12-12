# Java Module 16: distributed architecture.
MOD[0] = 'java-m16'

CONCEPTS.update({
    'java.http-client': 'calling services with HttpClient and JSON',
    'java.resilience': 'retries, timeouts, idempotency and circuit breakers',
    'java.messaging': 'events and message queues',
})

lesson(1, 'Calling other services', 15, ['java.http-client'], [
    teach('java.net.http.HttpClient', '''
        ```java
        HttpClient client = HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(2)).build();
        HttpRequest req = HttpRequest.newBuilder(URI.create("https://api.example.com/laps/7"))
            .header("Accept", "application/json")
            .timeout(Duration.ofSeconds(5))
            .build();
        HttpResponse<String> res = client.send(req, HttpResponse.BodyHandlers.ofString());
        ```

        Always set timeouts, check `res.statusCode()`, and parse JSON with a library (Jackson) into records.
    '''),
    read('Async request (reference)', [
        line('client.sendAsync(req, HttpResponse.BodyHandlers.ofString())', ''),
        line('      .thenApply(HttpResponse::body)', ''),
        line('      .thenApply(json -> mapper.readValue(json, Lap.class))', 'Jackson turns JSON into a record.'),
        line('      .join();', ''),
    ], intro='Read along.'),
    teach('Building requests safely', '''
        Encode query values with `URLEncoder.encode(value, UTF_8)`; never paste raw user input into a URL.
    '''),
    jread('URL encoding', [
        line('String q = URLEncoder.encode("RX-7 & FD", StandardCharsets.UTF_8);', ''),
        line('System.out.println("https://api.example.com/search?q=" + q);', '', ('What prints?', ['`https://api.example.com/search?q=RX-7+%26+FD`', 'The raw text'], 0, '')),
    ], output='https://api.example.com/search?q=RX-7+%26+FD', imports=('java.net.URLEncoder', 'java.nio.charset.StandardCharsets')),
    quiz(
        ('Why always set timeouts?', ['A hung service would hang yours', 'Style'], 0, ''),
        ('Encode query parameters with...', ['URLEncoder.encode', 'string concatenation'], 0, ''),
    ),
    typealong('Building a request', '''
        ```
        GET https://api.example.com/laps?driver=Ava+M&limit=5
        timeout PT5S
        ```
    ''', ['java.http-client', 'java.map'], [
        walk('Write `static String url(String base, Map<String, String> params)` encoding each value (keep the map order with LinkedHashMap)', '', '',
             M('static String url(String base, Map<String, String> params) {\n    List<String> parts = new ArrayList<>();\n    for (var e : params.entrySet()) parts.add(e.getKey() + "=" + URLEncoder.encode(e.getValue(), StandardCharsets.UTF_8));\n    return base + "?" + String.join("&", parts);\n}'), '',
             [pattern('enc', r'URLEncoder\.encode', 'Encode values.')]),
        walk('Build an `HttpRequest` (not sent) and print its method, URI and timeout', '', '',
             JMAIN('Map<String, String> params = new LinkedHashMap<>();\nparams.put("driver", "Ava M");\nparams.put("limit", "5");\nHttpRequest req = HttpRequest.newBuilder(URI.create(url("https://api.example.com/laps", params)))\n    .timeout(Duration.ofSeconds(5))\n    .GET()\n    .build();\nSystem.out.println(req.method() + " " + req.uri());\nSystem.out.println("timeout " + req.timeout().orElseThrow());'), 'Building a request needs no network.',
             [out('req', 'GET https://api.example.com/laps?driver=Ava+M&limit=5\ntimeout PT5S')]),
    ], start=jstart('java.net.URI', 'java.net.URLEncoder', 'java.net.http.HttpRequest', 'java.nio.charset.StandardCharsets', 'java.time.Duration', 'java.util.ArrayList', 'java.util.LinkedHashMap', 'java.util.List', 'java.util.Map')),
    assignment('Encode a search', '''
        Print `"https://parts.example.com/search?q=" + URLEncoder.encode("13B turbo/kit", StandardCharsets.UTF_8)`.
    ''', ['Prints `https://parts.example.com/search?q=13B+turbo%2Fkit`'],
        jprog('', 'System.out.println("https://parts.example.com/search?q=" + URLEncoder.encode("13B turbo/kit", StandardCharsets.UTF_8));', ('java.net.URLEncoder', 'java.nio.charset.StandardCharsets')),
        ['java.http-client'], [out('Prints `https://parts.example.com/search?q=13B+turbo%2Fkit`', 'https://parts.example.com/search?q=13B+turbo%2Fkit')], ['`/` becomes %2F.']),
], [('Two things every outgoing HTTP call needs?', 'Timeouts and status-code checks.')])

lesson(2, 'Resilience', 15, ['java.resilience'], [
    teach('Networks fail', '''
        In distributed systems something is always down. Patterns:

        - **Retry with exponential backoff** (100 ms, 200, 400…) for transient errors.
        - Retry only **idempotent** operations, or send an **idempotency key** so a repeated payment isn't charged twice.
        - **Circuit breaker**: after N failures stop calling for a while and fail fast (Resilience4j).
        - **Timeouts** on everything.
    '''),
    jread('Backoff delays', [
        line('for (int attempt = 0; attempt < 4; attempt++) System.out.print((100 << attempt) + " ");', '`100 << n` doubles each time.'),
        line('System.out.println();', '', ('What prints?', ['`100 200 400 800`', '`100 100 100 100`'], 0, '')),
    ], output='100 200 400 800'),
    teach('Idempotency keys', '''
        The client generates a unique key per logical operation; the server remembers keys it has processed and returns the original result for repeats.
    '''),
    jread('Deduplicating', [
        line('Map<String, String> processed = new HashMap<>();', ''),
        line('for (String key : new String[]{"pay-1", "pay-1", "pay-2"}) processed.putIfAbsent(key, "charged " + key);', 'Repeats are ignored.'),
        line('System.out.println(processed.size());', '', ('What prints?', ['`2`', '`3`'], 0, '')),
    ], output='2', imports=('java.util.HashMap', 'java.util.Map')),
    quiz(
        ('Which operations are safe to retry blindly?', ['Idempotent ones', 'Payments'], 0, ''),
        ('What does a circuit breaker do when open?', ['Fails fast without calling the service', 'Retries forever'], 0, ''),
    ),
    typealong('Retry and breaker', '''
        ```
        attempt 1 failed
        attempt 2 failed
        ok on attempt 3
        breaker open: failing fast
        ```
    ''', ['java.resilience', 'java.lambda', 'java.exceptions'], [
        walk('Write `static <T> T retry(Supplier<T> call, int attempts)` logging each failure', 'Backoff sleeps omitted to keep the lesson fast.', '',
             M('static <T> T retry(Supplier<T> call, int attempts) {\n    RuntimeException last = null;\n    for (int i = 1; i <= attempts; i++) {\n        try {\n            T r = call.get();\n            System.out.println("ok on attempt " + i);\n            return r;\n        } catch (RuntimeException e) {\n            last = e;\n            System.out.println("attempt " + i + " failed");\n        }\n    }\n    throw last;\n}'), '',
             [pattern('retry', r'static\s*<\s*T\s*>\s*T\s+retry', 'Write the generic retry.')]),
        walk('Write `static class Breaker` that opens after 3 failures; use retry on a flaky call, then show the breaker failing fast', '', '',
             M('static class Breaker {\n    private int failures;\n\n    boolean open() {\n        return failures >= 3;\n    }\n\n    void fail() {\n        failures++;\n    }\n}') + '\n\n' + JMAIN('int[] calls = {0};\nretry(() -> {\n    if (++calls[0] < 3) throw new IllegalStateException("503");\n    return "ok";\n}, 5);\nBreaker b = new Breaker();\nfor (int i = 0; i < 3; i++) b.fail();\nif (b.open()) System.out.println("breaker open: failing fast");'), '',
             [out('resilience', 'attempt 1 failed\nattempt 2 failed\nok on attempt 3\nbreaker open: failing fast')]),
    ], start=jstart('java.util.function.Supplier')),
    assignment('Idempotent payments', '''
        Write `static Map<String, Integer> charges = new HashMap<>();` and `static String pay(String key, int amount)` that charges only the first time a key is seen (returns `charged N` or `duplicate`). Call pay("k1", 900) twice and pay("k2", 300), printing each result, then the total charged (`1200`).
    ''', ['Prints `charged 900`, `duplicate`, `charged 300`, `1200`'],
        jprog('static Map<String, Integer> charges = new HashMap<>();\n\nstatic String pay(String key, int amount) {\n    if (charges.containsKey(key)) return "duplicate";\n    charges.put(key, amount);\n    return "charged " + amount;\n}', 'System.out.println(pay("k1", 900));\nSystem.out.println(pay("k1", 900));\nSystem.out.println(pay("k2", 300));\nint total = 0;\nfor (int v : charges.values()) total += v;\nSystem.out.println(total);', ('java.util.HashMap', 'java.util.Map')),
        ['java.resilience', 'java.map'], [out('Prints `charged 900`, `duplicate`, `charged 300`, `1200`', 'charged 900\nduplicate\ncharged 300\n1200')], ['containsKey before charging.']),
], [('What is an idempotency key?', 'A unique id that lets the server ignore repeats of the same operation.')])

lesson(3, 'Events and queues', 15, ['java.messaging'], [
    teach('Decoupling with messages', '''
        Instead of service A calling B, C and D directly, A **publishes an event** (`OrderPlaced`) to a broker (Kafka, RabbitMQ). Each subscriber handles it in its own time:

        ```text
        orders ──OrderPlaced──▶ [broker] ──▶ email service
                                         ──▶ inventory service
                                         ──▶ analytics
        ```

        If email is down, orders still work; email catches up later. Consumers must be idempotent: messages can be delivered more than once.
    '''),
    jread('A blocking queue', [
        line('BlockingQueue<String> q = new LinkedBlockingQueue<>();', ''),
        line('q.offer("OrderPlaced#1"); q.offer("OrderPlaced#2");', ''),
        line('System.out.println(q.poll() + " then " + q.poll() + ", left " + q.size());', '', ('What prints?', ['`OrderPlaced#1 then OrderPlaced#2, left 0`', 'The reverse'], 0, 'FIFO.')),
    ], output='OrderPlaced#1 then OrderPlaced#2, left 0', imports=('java.util.concurrent.BlockingQueue', 'java.util.concurrent.LinkedBlockingQueue')),
    teach('Pub/sub in process', '''
        Inside one app, an event bus (Spring `ApplicationEventPublisher`) gives the same decoupling: publishers don't know their listeners.
    '''),
    read('Spring Kafka (reference)', [
        line('kafka.send("orders", new OrderPlaced(orderId, total));', 'Publish.'),
        line('@KafkaListener(topics = "orders")', ''),
        line('void onOrder(OrderPlaced e) { emailService.sendReceipt(e.orderId()); }', 'Consume.'),
    ], intro='Read along.'),
    quiz(
        ('Main benefit of events?', ['Services are decoupled and can fail independently', 'Lower latency always'], 0, ''),
        ('Why must consumers be idempotent?', ['Messages may arrive more than once', 'Style'], 0, ''),
    ),
    typealong('Event bus', '''
        ```
        email: receipt for order 1
        inventory: reserve for order 1
        email: receipt for order 2
        inventory: reserve for order 2
        ```
    ''', ['java.messaging', 'java.generic-class', 'java.lambda'], [
        walk('Write `static class EventBus<E>` with a list of `Consumer<E>` subscribers, `subscribe` and `publish`', '', '',
             M('static class EventBus<E> {\n    private final List<Consumer<E>> subs = new ArrayList<>();\n\n    void subscribe(Consumer<E> s) {\n        subs.add(s);\n    }\n\n    void publish(E event) {\n        for (Consumer<E> s : subs) s.accept(event);\n    }\n}'), '',
             [pattern('bus', r'static\s+class\s+EventBus\s*<\s*E\s*>', 'Write EventBus<E>.')]),
        walk('Declare `record OrderPlaced(int id) {}`, subscribe email and inventory handlers, publish two orders', '', '',
             M('record OrderPlaced(int id) {}') + '\n\n' + JMAIN('EventBus<OrderPlaced> bus = new EventBus<>();\nbus.subscribe(e -> System.out.println("email: receipt for order " + e.id()));\nbus.subscribe(e -> System.out.println("inventory: reserve for order " + e.id()));\nbus.publish(new OrderPlaced(1));\nbus.publish(new OrderPlaced(2));'), '',
             [out('bus', 'email: receipt for order 1\ninventory: reserve for order 1\nemail: receipt for order 2\ninventory: reserve for order 2')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List', 'java.util.function.Consumer')),
    assignment('Dedup consumer', '''
        Process the message ids `{1, 2, 2, 3, 1}` with a `Set<Integer> seen`, printing `handled N` only the first time each id appears.
    ''', ['Prints `handled 1`, `handled 2`, `handled 3`'],
        jprog('', 'Set<Integer> seen = new HashSet<>();\nfor (int id : new int[]{1, 2, 2, 3, 1}) {\n    if (seen.add(id)) System.out.println("handled " + id);\n}', ('java.util.HashSet', 'java.util.Set')),
        ['java.messaging', 'java.set'], [out('Prints `handled 1`, `handled 2`, `handled 3`', 'handled 1\nhandled 2\nhandled 3')], ['`seen.add` returns false for repeats.']),
], [('What is pub/sub?', 'Publishers emit events without knowing which subscribers handle them.')])
