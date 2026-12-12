# Java Module 18: production deployment.
MOD[0] = 'java-m18'

CONCEPTS.update({
    'java.config': 'configuration from the environment',
    'java.logging': 'structured logging',
    'java.deploy': 'health checks, graceful shutdown and containers',
})

lesson(1, 'Configuration', 12, ['java.config'], [
    teach('Same jar, different environments', '''
        One build runs in dev, staging and production; only **configuration** changes. Sources (Spring Boot order): command-line args, environment variables, `application.yml`, defaults.

        ```java
        String url = System.getenv().getOrDefault("DATABASE_URL", "jdbc:h2:mem:dev");
        int port = Integer.parseInt(System.getenv().getOrDefault("PORT", "8080"));
        ```

        Load once at startup into a typed record and fail immediately if something required is missing. Secrets never go in git.
    '''),
    jread('Typed config', [
        line('Map<String, String> env = Map.of("PORT", "9090");', 'Stands in for System.getenv().'),
        line('Config c = Config.from(env);', ''),
        line('System.out.println(c.port() + " " + c.dbUrl());', '', ('What prints?', ['`9090 jdbc:h2:mem:dev`', '`8080 jdbc:h2:mem:dev`'], 0, '')),
    ], output='9090 jdbc:h2:mem:dev', imports=('java.util.Map',),
       pre=[line('record Config(int port, String dbUrl) {', ''), line('    static Config from(Map<String, String> env) { return new Config(Integer.parseInt(env.getOrDefault("PORT", "8080")), env.getOrDefault("DATABASE_URL", "jdbc:h2:mem:dev")); }', ''), line('}', '')]),
    teach('Fail fast', '''
        Collect every problem ("DATABASE_URL missing", "PORT must be a number") and throw at startup. A crash at deploy time beats a confusing failure at 3 a.m.
    '''),
    read('application.yml (reference)', [
        line('server:', ''),
        line('  port: ${PORT:8080}', 'Env var with a default.'),
        line('spring:', ''),
        line('  datasource:', ''),
        line('    url: ${DATABASE_URL}', 'Required: no default.'),
    ], intro='Read along.'),
    quiz(
        ('Where should secrets live?', ['Environment/secret manager, not git', 'In application.yml in git'], 0, ''),
        ('When should config be validated?', ['At startup', 'When first used'], 0, ''),
    ),
    typealong('loadConfig', '''
        ```
        ok: port 8080, prod true
        config errors: DATABASE_URL missing; PORT must be a number
        ```
    ''', ['java.config', 'java.record', 'java.exceptions'], [
        walk('Declare `record Config(int port, String dbUrl, boolean prod)` with `static Config load(Map<String, String> env)` collecting problems', '', '',
             M('record Config(int port, String dbUrl, boolean prod) {\n    static Config load(Map<String, String> env) {\n        List<String> problems = new ArrayList<>();\n        int port = 8080;\n        try {\n            port = Integer.parseInt(env.getOrDefault("PORT", "8080"));\n        } catch (NumberFormatException e) {\n            problems.add("PORT must be a number");\n        }\n        String db = env.get("DATABASE_URL");\n        if (db == null) problems.add(0, "DATABASE_URL missing");\n        if (!problems.isEmpty()) throw new IllegalStateException("config errors: " + String.join("; ", problems));\n        return new Config(port, db, "production".equals(env.get("APP_ENV")));\n    }\n}'), '',
             [pattern('load', r'static\s+Config\s+load', 'Write load().')]),
        walk('Load a good and a bad environment', '', '',
             JMAIN('List<Map<String, String>> envs = List.of(\n    Map.of("DATABASE_URL", "postgres://db", "APP_ENV", "production"),\n    Map.of("PORT", "abc"));\nfor (Map<String, String> env : envs) {\n    try {\n        Config c = Config.load(env);\n        System.out.println("ok: port " + c.port() + ", prod " + c.prod());\n    } catch (IllegalStateException e) {\n        System.out.println(e.getMessage());\n    }\n}'), '',
             [out('config', 'ok: port 8080, prod true\nconfig errors: DATABASE_URL missing; PORT must be a number')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List', 'java.util.Map')),
    assignment('Required key', '''
        Write `static String require(Map<String, String> env, String key)` throwing `IllegalStateException(key + " missing")` when absent. Print `require(Map.of("API_KEY", "k"), "API_KEY")`, then catch and print the message for a missing `TOKEN`.
    ''', ['Prints `k` then `TOKEN missing`'],
        jprog('static String require(Map<String, String> env, String key) {\n    String v = env.get(key);\n    if (v == null) throw new IllegalStateException(key + " missing");\n    return v;\n}', 'System.out.println(require(Map.of("API_KEY", "k"), "API_KEY"));\ntry {\n    require(Map.of(), "TOKEN");\n} catch (IllegalStateException e) {\n    System.out.println(e.getMessage());\n}', ('java.util.Map',)),
        ['java.config'], [out('Prints `k` then `TOKEN missing`', 'k\nTOKEN missing')], ['get returns null when missing.']),
], [('Why validate configuration at startup?', 'So misconfiguration fails loudly at deploy time.')])

lesson(2, 'Structured logging', 12, ['java.logging'], [
    teach('Logs for machines', '''
        Use **SLF4J** with Logback (Spring Boot's default):

        ```java
        private static final Logger log = LoggerFactory.getLogger(LapService.class);
        log.info("lap recorded driver={} secs={}", driver, secs);
        ```

        In production, output **JSON** lines so Datadog/Grafana/ELK can filter by field. Add a request id (MDC) to every line of a request. Never log passwords, tokens or card numbers.
    '''),
    jread('A JSON line', [
        line('System.out.println(json("INFO", "lap recorded", "driver", "Ava", "secs", "58"));', '', ('What prints?', ['`{"level":"INFO","msg":"lap recorded","driver":"Ava","secs":"58"}`', '`lap recorded`'], 0, '')),
    ], output='{"level":"INFO","msg":"lap recorded","driver":"Ava","secs":"58"}',
       pre=[line('static String json(String level, String msg, String... kv) {', '`String...` accepts any number of arguments.'),
            line('    StringBuilder sb = new StringBuilder("{\\"level\\":\\"" + level + "\\",\\"msg\\":\\"" + msg + "\\"");', ''),
            line('    for (int i = 0; i + 1 < kv.length; i += 2) sb.append(",\\"").append(kv[i]).append("\\":\\"").append(kv[i + 1]).append("\\"");', ''),
            line('    return sb.append("}").toString();', ''),
            line('}', '')]),
    teach('Levels', '''
        TRACE < DEBUG < INFO < WARN < ERROR. Production usually runs at INFO; turn DEBUG on for one package while investigating, without redeploying (Spring Boot Actuator `/loggers`).
    '''),
    jread('Level filter', [
        line('List<String> levels = List.of("DEBUG", "INFO", "WARN", "ERROR");', ''),
        line('int min = levels.indexOf("WARN");', ''),
        line('System.out.println(levels.stream().filter(l -> levels.indexOf(l) >= min).toList());', '', ('What prints?', ['`[WARN, ERROR]`', '`[ERROR]`'], 0, '')),
    ], output='[WARN, ERROR]', imports=('java.util.List',)),
    quiz(
        ('Typical production log level?', ['INFO', 'TRACE'], 0, ''),
        ('What must never be logged?', ['Passwords, tokens and card numbers', 'Request ids'], 0, ''),
    ),
    typealong('Request logger', '''
        ```
        {"level":"INFO","reqId":"r1","msg":"GET /laps"}
        {"level":"ERROR","reqId":"r1","msg":"db timeout"}
        ```
    ''', ['java.logging', 'java.record', 'java.list'], [
        walk('Write `record Logger(String minLevel, String reqId)` with `void log(String level, String msg)` that skips levels below the minimum and prints JSON', '', '',
             M('static final List<String> LEVELS = List.of("DEBUG", "INFO", "WARN", "ERROR");\n\nrecord Logger(String minLevel, String reqId) {\n    void log(String level, String msg) {\n        if (LEVELS.indexOf(level) < LEVELS.indexOf(minLevel)) return;\n        System.out.println("{\\"level\\":\\"" + level + "\\",\\"reqId\\":\\"" + reqId + "\\",\\"msg\\":\\"" + msg + "\\"}");\n    }\n}'), '',
             [pattern('logger', r'record\s+Logger', 'Write the Logger record.')]),
        walk('Log a debug (hidden), an info and an error for request r1', '', '', JMAIN('Logger log = new Logger("INFO", "r1");\nlog.log("DEBUG", "parsing body");\nlog.log("INFO", "GET /laps");\nlog.log("ERROR", "db timeout");'), '',
             [out('log', '{"level":"INFO","reqId":"r1","msg":"GET /laps"}\n{"level":"ERROR","reqId":"r1","msg":"db timeout"}')]),
    ], start=jstart('java.util.List')),
    assignment('Redact secrets', '''
        Write `static String redact(String line)` replacing any `password=...` value up to the next space with `password=***` (use `replaceAll("password=\\\\S+", "password=***")`). Print it for `login user=nathan password=hunter2 ok`.
    ''', ['Prints `login user=nathan password=*** ok`'],
        jprog('static String redact(String line) {\n    return line.replaceAll("password=\\\\S+", "password=***");\n}', 'System.out.println(redact("login user=nathan password=hunter2 ok"));'),
        ['java.logging'], [out('Prints `login user=nathan password=*** ok`', 'login user=nathan password=*** ok')], ['`\\\\S+` matches non-space characters.']),
], [('Why JSON logs?', 'So log tools can search and filter by field.')])

lesson(3, 'Health, shutdown and containers', 15, ['java.deploy'], [
    teach('Running in production', '''
        - **Health checks**: Spring Boot Actuator exposes `/actuator/health`; load balancers and Kubernetes use it to route traffic and restart sick instances.
        - **Graceful shutdown**: on SIGTERM, stop accepting requests, finish in-flight ones, close pools. `Runtime.getRuntime().addShutdownHook(...)` or `server.shutdown=graceful`.
        - **Containers**: package the jar in a small image (`eclipse-temurin:21-jre`), run as non-root, pass config by env vars.
    '''),
    read('Dockerfile (reference)', [
        line('FROM eclipse-temurin:21-jre', ''),
        line('WORKDIR /app', ''),
        line('COPY build/libs/app.jar app.jar', ''),
        line('USER 1000', 'Never run as root.'),
        line('ENTRYPOINT ["java", "-XX:MaxRAMPercentage=75", "-jar", "app.jar"]', 'Size the heap from the container\'s memory limit.'),
    ], intro='Read along.'),
    teach('Shutdown hooks', '''
        A hook is a thread the JVM runs on normal exit or SIGTERM. Keep hooks short; they're your last chance to flush logs and close connections.
    '''),
    jread('A shutdown hook', [
        line('Runtime.getRuntime().addShutdownHook(new Thread(() -> System.out.println("closing pool")));', ''),
        line('System.out.println("serving");', '', ('What is printed last?', ['`closing pool`', '`serving`'], 0, 'The hook runs as the JVM exits.')),
    ], output='serving\nclosing pool'),
    quiz(
        ('What uses /actuator/health?', ['Load balancers and Kubernetes probes', 'The compiler'], 0, ''),
        ('On SIGTERM a service should...', ['finish in-flight requests, then close resources', 'exit instantly'], 0, ''),
    ),
    typealong('Health and shutdown', '''
        ```
        health: UP (cache ok, db ok)
        health: DOWN (db failing)
        shutdown: draining 2 requests
        ```
    ''', ['java.deploy', 'java.map', 'java.lambda'], [
        walk('Write `static String health(Map<String, Boolean> checks)` returning `UP (...)` or `DOWN (x failing)`', '', '',
             M('static String health(Map<String, Boolean> checks) {\n    List<String> failing = new ArrayList<>();\n    List<String> ok = new ArrayList<>();\n    for (var e : checks.entrySet()) (e.getValue() ? ok : failing).add(e.getKey() + (e.getValue() ? " ok" : " failing"));\n    return failing.isEmpty() ? "UP (" + String.join(", ", ok) + ")" : "DOWN (" + String.join(", ", failing) + ")";\n}'), '',
             [pattern('health', r'static\s+String\s+health', 'Write health().')]),
        walk('Print health for a healthy and a failing check map (use TreeMap for order), then register a shutdown hook that reports in-flight requests', '', '',
             JMAIN('System.out.println("health: " + health(new TreeMap<>(Map.of("db", true, "cache", true))));\nSystem.out.println("health: " + health(new TreeMap<>(Map.of("db", false, "cache", true))));\nint inFlight = 2;\nRuntime.getRuntime().addShutdownHook(new Thread(() -> System.out.println("shutdown: draining " + inFlight + " requests")));'), '',
             [out('health', 'health: UP (cache ok, db ok)\nhealth: DOWN (db failing)\nshutdown: draining 2 requests')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List', 'java.util.Map', 'java.util.TreeMap')),
    assignment('Version endpoint', '''
        Declare `record BuildInfo(String version, String commit)` and print `version 1.4.0 (abc123)` using its fields, then add a shutdown hook printing `bye`.
    ''', ['Prints `version 1.4.0 (abc123)` then `bye`'],
        jprog('record BuildInfo(String version, String commit) {}', 'BuildInfo info = new BuildInfo("1.4.0", "abc123");\nSystem.out.println("version " + info.version() + " (" + info.commit() + ")");\nRuntime.getRuntime().addShutdownHook(new Thread(() -> System.out.println("bye")));'),
        ['java.deploy', 'java.record'], [out('Prints `version 1.4.0 (abc123)` then `bye`', 'version 1.4.0 (abc123)\nbye')], ['The hook prints after main ends.']),
], [('What does a health check endpoint let infrastructure do?', 'Route traffic away from and restart unhealthy instances.')])
