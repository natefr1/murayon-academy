# Java Module 14: Spring Boot.
MOD[0] = 'java-m14'

CONCEPTS.update({
    'java.spring-di': 'Spring beans and dependency injection',
    'java.rest': 'REST controllers and routing',
    'java.validation': 'request validation and error responses',
})

lesson(1, 'Dependency injection', 15, ['java.spring-di'], [
    teach('Spring wires your objects', '''
        **Spring Boot** is the most common way to build Java backends. Classes marked `@Service`, `@Repository` or `@Component` become **beans**; Spring creates them and passes them into constructors:

        ```java
        @Service
        class LapService {
            private final LapRepository repo;
            LapService(LapRepository repo) { this.repo = repo; }   // injected
        }
        ```

        You never call `new LapService(...)` yourself. To see what Spring does, you'll build the same wiring by hand.
    '''),
    jread('Manual wiring', [
        line('LapRepository repo = new InMemoryRepo();', 'What Spring would create...'),
        line('LapService service = new LapService(repo);', '...and inject.'),
        line('service.record(58); service.record(57);', ''),
        line('System.out.println(service.best());', '', ('What prints?', ['`57`', '`58`'], 0, '')),
    ], output='57', imports=('java.util.ArrayList', 'java.util.Collections', 'java.util.List'),
       pre=[line('interface LapRepository { void save(int secs); List<Integer> all(); }', ''),
            line('static class InMemoryRepo implements LapRepository { final List<Integer> data = new ArrayList<>(); public void save(int s) { data.add(s); } public List<Integer> all() { return data; } }', ''),
            line('record LapService(LapRepository repo) { void record(int s) { repo.save(s); } int best() { return Collections.min(repo.all()); } }', '')]),
    teach('Starting a Spring Boot app', '''
        ```java
        @SpringBootApplication
        public class Main {
            public static void main(String[] args) { SpringApplication.run(Main.class, args); }
        }
        ```

        start.spring.io generates a project with Gradle/Maven, `spring-boot-starter-web` and an embedded Tomcat server.
    '''),
    read('Spring stereotypes (reference)', [
        line('@RestController   // HTTP endpoints', ''),
        line('@Service          // business logic', ''),
        line('@Repository       // data access', ''),
        line('@Configuration + @Bean   // hand-built beans', ''),
    ], intro='Read along.'),
    quiz(
        ('Who creates beans in Spring?', ['The Spring container', 'You, with new'], 0, ''),
        ('Preferred injection style?', ['Constructor injection', 'Static fields'], 0, ''),
    ),
    typealong('A tiny container', '''
        ```
        registered: repo, service
        best lap 57
        ```
    ''', ['java.spring-di', 'java.interface', 'java.map'], [
        walk('Write `static class Container` with a `LinkedHashMap<String, Object>` and generic `register(String name, T bean)` / `get(String name, Class<T> type)`', 'A miniature of what Spring does.', '',
             M('static class Container {\n    private final Map<String, Object> beans = new LinkedHashMap<>();\n\n    <T> T register(String name, T bean) {\n        beans.put(name, bean);\n        return bean;\n    }\n\n    <T> T get(String name, Class<T> type) {\n        return type.cast(beans.get(name));\n    }\n\n    String names() {\n        return String.join(", ", beans.keySet());\n    }\n}'), '',
             [pattern('container', r'static\s+class\s+Container', 'Write the container.')]),
        walk('Declare the repository/service types, register them (service gets the repo), then use the service from the container', '', '',
             M('interface LapRepository {\n    void save(int secs);\n\n    List<Integer> all();\n}\n\nstatic class InMemoryRepo implements LapRepository {\n    private final List<Integer> data = new ArrayList<>();\n\n    public void save(int secs) {\n        data.add(secs);\n    }\n\n    public List<Integer> all() {\n        return data;\n    }\n}\n\nrecord LapService(LapRepository repo) {\n    void record(int secs) {\n        repo.save(secs);\n    }\n\n    int best() {\n        return Collections.min(repo.all());\n    }\n}') + '\n\n' + JMAIN('Container c = new Container();\nLapRepository repo = c.register("repo", new InMemoryRepo());\nc.register("service", new LapService(repo));\nSystem.out.println("registered: " + c.names());\nLapService s = c.get("service", LapService.class);\ns.record(58);\ns.record(57);\nSystem.out.println("best lap " + s.best());'), '',
             [out('di', 'registered: repo, service\nbest lap 57')]),
    ], start=jstart('java.util.ArrayList', 'java.util.Collections', 'java.util.LinkedHashMap', 'java.util.List', 'java.util.Map')),
    assignment('Injected greeter', '''
        Declare `interface Clock { int hour(); }` and `record Greeter(Clock clock) { String greet() {...} }` returning `Morning` before 12 else `Evening`. Inject a lambda clock returning 15 and print `greet()`.
    ''', ['Prints `Evening`'],
        jprog('interface Clock {\n    int hour();\n}\n\nrecord Greeter(Clock clock) {\n    String greet() {\n        return clock.hour() < 12 ? "Morning" : "Evening";\n    }\n}', 'Greeter g = new Greeter(() -> 15);\nSystem.out.println(g.greet());'),
        ['java.spring-di', 'java.interface'], [out('Prints `Evening`', 'Evening')], ['Constructor injection via the record.']),
], [('What is dependency injection?', 'Objects receive their dependencies (usually via constructors) instead of creating them.')])

lesson(2, 'REST controllers', 15, ['java.rest'], [
    teach('HTTP endpoints', '''
        ```java
        @RestController
        @RequestMapping("/laps")
        class LapController {
            private final LapService service;
            LapController(LapService service) { this.service = service; }

            @GetMapping("/{driver}")
            List<Lap> byDriver(@PathVariable String driver) { return service.byDriver(driver); }

            @PostMapping
            ResponseEntity<Lap> create(@RequestBody NewLap body) { ... }
        }
        ```

        Spring maps URLs to methods and converts records to/from JSON (with Jackson). Under the hood it's a **router**: match method + path, extract parameters, call a function.
    '''),
    jread('A routing table', [
        line('Map<String, Function<String, String>> routes = new LinkedHashMap<>();', ''),
        line('routes.put("GET /laps/", driver -> "[58, 57] for " + driver);', ''),
        line('String req = "GET /laps/Ava";', ''),
        line('String prefix = "GET /laps/";', ''),
        line('System.out.println(routes.get(prefix).apply(req.substring(prefix.length())));', '', ('What prints?', ['`[58, 57] for Ava`', 'null'], 0, '')),
    ], output='[58, 57] for Ava', imports=('java.util.LinkedHashMap', 'java.util.Map', 'java.util.function.Function')),
    teach('Status codes', '''
        200 OK, 201 Created, 400 Bad Request, 404 Not Found, 500 Server Error. Return `ResponseEntity.status(201).body(lap)` or `ResponseEntity.notFound().build()`.
    '''),
    read('Testing a controller (reference)', [
        line('mvc.perform(get("/laps/Ava"))', ''),
        line('   .andExpect(status().isOk())', ''),
        line('   .andExpect(jsonPath("$[0].secs").value(58));', 'MockMvc tests the HTTP layer without a real server.'),
    ], intro='Read along.'),
    quiz(
        ('What does `@PathVariable` bind?', ['A part of the URL path', 'The JSON body'], 0, ''),
        ('Status for "created"?', ['201', '200'], 0, ''),
    ),
    typealong('Mini router', '''
        ```
        200 Ava: [58, 56]
        201 created lap 3
        404 no route POST /cars
        ```
    ''', ['java.rest', 'java.map', 'java.lambda', 'java.record'], [
        walk('Declare `record Response(int status, String body) {}` and `static class Router` mapping `"METHOD /prefix"` to `Function<String, Response>` with `handle(method, path)`', '', '',
             M('record Response(int status, String body) {}\n\nstatic class Router {\n    private final Map<String, Function<String, Response>> routes = new LinkedHashMap<>();\n\n    void on(String method, String prefix, Function<String, Response> h) {\n        routes.put(method + " " + prefix, h);\n    }\n\n    Response handle(String method, String path) {\n        for (var e : routes.entrySet()) {\n            String[] key = e.getKey().split(" ", 2);\n            if (key[0].equals(method) && path.startsWith(key[1])) return e.getValue().apply(path.substring(key[1].length()));\n        }\n        return new Response(404, "no route " + method + " " + path);\n    }\n}'), '',
             [pattern('router', r'static\s+class\s+Router', 'Write the router.')]),
        walk('Register GET `/laps/` and POST `/laps` routes backed by a map, then handle three requests', '', '',
             JMAIN('Map<String, List<Integer>> laps = new TreeMap<>(Map.of("Ava", new ArrayList<>(List.of(58, 56))));\nint[] count = {2};\nRouter r = new Router();\nr.on("GET", "/laps/", driver -> new Response(200, driver + ": " + laps.getOrDefault(driver, List.of())));\nr.on("POST", "/laps", rest -> new Response(201, "created lap " + (++count[0])));\nfor (String[] req : new String[][]{{"GET", "/laps/Ava"}, {"POST", "/laps"}, {"POST", "/cars"}}) {\n    Response res = r.handle(req[0], req[1]);\n    System.out.println(res.status() + " " + res.body());\n}'), '',
             [out('router', '200 Ava: [58, 56]\n201 created lap 3\n404 no route POST /cars')]),
    ], start=jstart('java.util.ArrayList', 'java.util.LinkedHashMap', 'java.util.List', 'java.util.Map', 'java.util.TreeMap', 'java.util.function.Function')),
    assignment('Health endpoint', '''
        Using a `Map<String, Supplier<String>>`, register `"/health"` → `"UP"` and `"/version"` → `"1.4.0"`. For paths `/health`, `/version`, `/nope` print the result or `404`.
    ''', ['Prints `UP`, `1.4.0`, `404`'],
        jprog('', 'Map<String, Supplier<String>> routes = Map.of("/health", () -> "UP", "/version", () -> "1.4.0");\nfor (String p : new String[]{"/health", "/version", "/nope"}) {\n    Supplier<String> h = routes.get(p);\n    System.out.println(h == null ? "404" : h.get());\n}', ('java.util.Map', 'java.util.function.Supplier')),
        ['java.rest', 'java.map'], [out('Prints `UP`, `1.4.0`, `404`', 'UP\n1.4.0\n404')], ['A missing key gives null.']),
], [('What does a REST controller do?', 'Maps HTTP methods and paths to Java methods and returns responses.')])

lesson(3, 'Validation and errors', 15, ['java.validation'], [
    teach('Reject bad input at the edge', '''
        Spring uses **Bean Validation**:

        ```java
        record NewLap(@NotBlank String driver, @Positive int secs) {}
        @PostMapping ResponseEntity<?> create(@Valid @RequestBody NewLap body) { ... }
        ```

        Invalid requests never reach your service. A `@RestControllerAdvice` turns exceptions into consistent error JSON:

        ```json
        { "status": 400, "errors": ["secs must be positive"] }
        ```
    '''),
    jread('Collecting errors', [
        line('List<String> errors = validate("", -3);', ''),
        line('System.out.println(errors);', '', ('What prints?', ['`[driver required, secs must be positive]`', '`[]`'], 0, '')),
    ], output='[driver required, secs must be positive]', imports=('java.util.ArrayList', 'java.util.List'),
       pre=[line('static List<String> validate(String driver, int secs) { List<String> e = new ArrayList<>(); if (driver.isBlank()) e.add("driver required"); if (secs <= 0) e.add("secs must be positive"); return e; }', '')]),
    teach('Never leak internals', '''
        Map known exceptions (`NotFoundException` → 404, validation → 400) and log unknown ones with a 500 and a generic message. Stack traces in responses help attackers, not users.
    '''),
    jread('Mapping exceptions', [
        line('System.out.println(toStatus(new IllegalArgumentException("bad")) + " " + toStatus(new NullPointerException()));', '', ('What prints?', ['`400 500`', '`500 500`'], 0, '')),
    ], output='400 500', pre=[line('static int toStatus(Exception e) { return e instanceof IllegalArgumentException ? 400 : 500; }', '')]),
    quiz(
        ('What does @Valid trigger?', ['Bean Validation of the request body', 'Authentication'], 0, ''),
        ('What should a 500 response contain?', ['A generic message (details only in logs)', 'The stack trace'], 0, ''),
    ),
    typealong('Validated endpoint', '''
        ```
        201 {"driver":"Ava","secs":58}
        400 {"errors":["driver required","secs must be positive"]}
        ```
    ''', ['java.validation', 'java.record', 'java.list'], [
        walk('Declare `record NewLap(String driver, int secs)` with `List<String> errors()` returning validation messages', '', '',
             M('record NewLap(String driver, int secs) {\n    List<String> errors() {\n        List<String> e = new ArrayList<>();\n        if (driver == null || driver.isBlank()) e.add("driver required");\n        if (secs <= 0) e.add("secs must be positive");\n        return e;\n    }\n}'), '',
             [pattern('errs', r'List\s*<\s*String\s*>\s+errors\s*\(', 'Add errors().')]),
        walk('Write `static String create(NewLap body)` returning `201 {json}` or `400 {"errors":[...]}`; call it twice', '', '',
             M('static String create(NewLap body) {\n    List<String> errs = body.errors();\n    if (!errs.isEmpty()) {\n        List<String> quoted = new ArrayList<>();\n        for (String e : errs) quoted.add("\\"" + e + "\\"");\n        return "400 {\\"errors\\":[" + String.join(",", quoted) + "]}";\n    }\n    return "201 {\\"driver\\":\\"" + body.driver() + "\\",\\"secs\\":" + body.secs() + "}";\n}') + '\n\n' + JMAIN('System.out.println(create(new NewLap("Ava", 58)));\nSystem.out.println(create(new NewLap("", -1)));'), '',
             [out('valid', '201 {"driver":"Ava","secs":58}\n400 {"errors":["driver required","secs must be positive"]}')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List')),
    assignment('Signup validation', '''
        Write `static List<String> check(String email, int age)` with errors `email invalid` (no `@`) and `must be 18+`. Print `check("n@x.com", 19)` and `check("nope", 12)`.
    ''', ['Prints `[]` then `[email invalid, must be 18+]`'],
        jprog('static List<String> check(String email, int age) {\n    List<String> e = new ArrayList<>();\n    if (!email.contains("@")) e.add("email invalid");\n    if (age < 18) e.add("must be 18+");\n    return e;\n}', 'System.out.println(check("n@x.com", 19));\nSystem.out.println(check("nope", 12));', ('java.util.ArrayList', 'java.util.List')),
        ['java.validation', 'java.list'], [out('Prints `[]` then `[email invalid, must be 18+]`', '[]\n[email invalid, must be 18+]')], ['Collect every problem.']),
], [('Where should request validation happen?', 'At the edge, before the service layer.')])
