# Java Module 11: build tools.
MOD[0] = 'java-m11'

CONCEPTS.update({
    'java.packages': 'packages, imports and access modifiers',
    'java.maven': 'Maven and Gradle projects',
    'java.deps': 'dependencies and versions',
})

lesson(1, 'Packages and access', 12, ['java.packages'], [
    teach('Organising code', '''
        Real projects put each class in its own file inside **packages** that mirror folders:

        ```java
        // src/main/java/com/murayon/spintech/Engine.java
        package com.murayon.spintech;
        public class Engine { ... }
        ```

        Access modifiers: `public` (everyone), `protected` (package + subclasses), *no modifier* (package-private), `private` (the class only). Keep things as private as possible.
    '''),
    read('Layout (reference)', [
        line('src/main/java/com/murayon/spintech/Engine.java', ''),
        line('src/main/java/com/murayon/spintech/Main.java', ''),
        line('src/test/java/com/murayon/spintech/EngineTest.java', 'Tests mirror the same package.'),
    ], intro='Read along.'),
    teach('Imports', '''
        `import java.util.List;` brings one type in; `java.lang` (String, Math, Integer) is always imported. Fully qualified names work without an import: `java.time.LocalDate.now()`.
    '''),
    jread('Fully qualified name', [
        line('java.util.List<String> parts = java.util.List.of("turbo", "seat");', 'No import line needed.'),
        line('System.out.println(parts.size());', '', ('What prints?', ['`2`', 'A compile error'], 0, '')),
    ], output='2'),
    quiz(
        ('No access modifier means...', ['package-private', 'public'], 0, ''),
        ('Which package is imported automatically?', ['java.lang', 'java.util'], 0, ''),
    ),
    typealong('Access levels', '''
        ```
        Engine 13B: 255 hp
        ```
    ''', ['java.packages', 'java.encapsulation'], [
        walk('Write `static class Engine` with a `private final String code`, a package-private `int hp`, a public constructor and a public `describe()`', '', '',
             M('static class Engine {\n    private final String code;\n    int hp;\n\n    public Engine(String code, int hp) {\n        this.code = code;\n        this.hp = hp;\n    }\n\n    public String describe() {\n        return "Engine " + code + ": " + hp + " hp";\n    }\n}'), '',
             [pattern('access', r'private\s+final\s+String\s+code', 'Make code private.')]),
        walk('Create one and print it', '', '', JMAIN('Engine e = new Engine("13B", 255);\nSystem.out.println(e.describe());'), '',
             [out('access', 'Engine 13B: 255 hp')]),
    ], start=jstart()),
    assignment('Qualified date', '''
        Without any import line, print `java.time.LocalDate.of(2026, 12, 12)`.
    ''', ['Prints `2026-12-12`', 'Uses a fully qualified name'],
        jprog('', 'System.out.println(java.time.LocalDate.of(2026, 12, 12));'), ['java.packages'],
        [out('Prints `2026-12-12`', '2026-12-12'), pattern('Uses a fully qualified name', r'java\.time\.LocalDate', 'Write java.time.LocalDate in full.')], ['LocalDate prints ISO format.']),
], [('Why keep members as private as possible?', 'So you can change them without breaking other code.')])

lesson(2, 'Maven and Gradle', 12, ['java.maven'], [
    teach('Builds you can reproduce', '''
        Nobody runs `javac` by hand on real projects. **Maven** (`pom.xml`) and **Gradle** (`build.gradle.kts`) download dependencies, compile, test and package:

        ```text
        mvn package          # compile + test + build target/app.jar
        ./gradlew build      # same with Gradle
        java -jar target/app.jar
        ```

        Both use the standard layout: `src/main/java`, `src/test/java`, `src/main/resources`.
    '''),
    read('A minimal pom.xml', [
        line('<project>', ''),
        line('  <groupId>com.murayon</groupId>', 'Organisation id.'),
        line('  <artifactId>spintech</artifactId>', 'Project name.'),
        line('  <version>1.4.0</version>', ''),
        line('  <properties><maven.compiler.release>21</maven.compiler.release></properties>', 'Target Java 21.'),
        line('  <dependencies>', ''),
        line('    <dependency><groupId>org.junit.jupiter</groupId><artifactId>junit-jupiter</artifactId><version>5.11.0</version><scope>test</scope></dependency>', 'Test-only dependency.'),
        line('  </dependencies>', ''),
        line('</project>', ''),
    ], intro='Read along.'),
    teach('Gradle Kotlin DSL', '''
        ```kotlin
        plugins { java; application }
        java { toolchain { languageVersion = JavaLanguageVersion.of(21) } }
        dependencies { testImplementation("org.junit.jupiter:junit-jupiter:5.11.0") }
        application { mainClass = "com.murayon.spintech.Main" }
        ```

        The **wrapper** (`gradlew`) pins the Gradle version so every machine builds the same way.
    '''),
    read('Everyday commands', [
        line('./gradlew test', 'Run tests.'),
        line('./gradlew run', 'Run the application.'),
        line('./gradlew build', 'Compile, test and package.'),
        line('mvn dependency:tree', 'See every library pulled in.'),
    ], intro='Read along.'),
    quiz(
        ('Where do main sources live in a Maven/Gradle project?', ['src/main/java', 'src/java'], 0, ''),
        ('What does the Gradle wrapper do?', ['Pins the Gradle version for everyone', 'Wraps exceptions'], 0, ''),
    ),
    typealong('Reading coordinates', '''
        ```
        group: com.murayon
        artifact: spintech
        version: 1.4.0
        ```
    ''', ['java.maven', 'java.csv'], [
        walk('Write `static void describe(String coords)` splitting a `group:artifact:version` string and printing each part', 'Maven coordinates identify every library.', '',
             M('static void describe(String coords) {\n    String[] p = coords.split(":");\n    System.out.println("group: " + p[0]);\n    System.out.println("artifact: " + p[1]);\n    System.out.println("version: " + p[2]);\n}'), '',
             [pattern('split', r'split\s*\(\s*":"\s*\)', 'Split on colons.')]),
        walk('Describe `com.murayon:spintech:1.4.0`', '', '', JMAIN('describe("com.murayon:spintech:1.4.0");'), '',
             [out('coords', 'group: com.murayon\nartifact: spintech\nversion: 1.4.0')]),
    ], start=jstart()),
    assignment('Artifact name', '''
        Write `static String jarName(String coords)` returning `ARTIFACT-VERSION.jar` from `group:artifact:version`. Print it for `org.junit.jupiter:junit-jupiter:5.11.0`.
    ''', ['Prints `junit-jupiter-5.11.0.jar`'],
        jprog('static String jarName(String coords) {\n    String[] p = coords.split(":");\n    return p[1] + "-" + p[2] + ".jar";\n}', 'System.out.println(jarName("org.junit.jupiter:junit-jupiter:5.11.0"));'), ['java.maven'],
        [out('Prints `junit-jupiter-5.11.0.jar`', 'junit-jupiter-5.11.0.jar')], ['Parts 1 and 2.']),
], [('What do Maven and Gradle do?', 'Fetch dependencies and compile, test and package the project.')])

lesson(3, 'Dependencies and versions', 12, ['java.deps'], [
    teach('Semantic versions', '''
        Libraries use **MAJOR.MINOR.PATCH**: patch = fixes, minor = new features, major = breaking changes. Upgrade patches freely; read release notes for majors.

        Dependency hygiene:

        - Pin versions (no "latest").
        - Use a **BOM** to align families of libraries (Spring, Jackson).
        - Scan for vulnerabilities (OWASP Dependency-Check, Dependabot).
    '''),
    jread('Comparing versions', [
        line('int[] a = parse("1.10.0"), b = parse("1.9.3");', ''),
        line('System.out.println(a[1] > b[1]);', 'Compare numbers, not strings ("10" < "9" as text).', ('What prints?', ['`true`', '`false`'], 0, '')),
    ], output='true', pre=[line('static int[] parse(String v) { String[] p = v.split("\\\\."); return new int[]{Integer.parseInt(p[0]), Integer.parseInt(p[1]), Integer.parseInt(p[2])}; }', '`split` takes a regex, so the dot is escaped.')]),
    teach('Transitive dependencies', '''
        Libraries pull in their own libraries. Two different versions of the same library can conflict; `mvn dependency:tree` / `gradle dependencies` show who brought what.
    '''),
    read('Gradle version catalog (reference)', [
        line('[versions]', ''),
        line('junit = "5.11.0"', ''),
        line('[libraries]', ''),
        line('junit = { module = "org.junit.jupiter:junit-jupiter", version.ref = "junit" }', 'One place for every version.'),
    ], intro='gradle/libs.versions.toml: read along.'),
    quiz(
        ('A MAJOR version bump means...', ['breaking changes', 'bug fixes only'], 0, ''),
        ('What are transitive dependencies?', ['Libraries your libraries depend on', 'Test libraries'], 0, ''),
    ),
    typealong('Upgrade advisor', '''
        ```
        1.4.2 -> 1.4.3: patch (safe)
        1.4.2 -> 1.5.0: minor (new features)
        1.4.2 -> 2.0.0: major (read release notes)
        ```
    ''', ['java.deps', 'java.methods'], [
        walk('Write `static String kind(String from, String to)` comparing parts and returning the bump description', '', '',
             M('static String kind(String from, String to) {\n    String[] a = from.split("\\\\."), b = to.split("\\\\.");\n    if (!a[0].equals(b[0])) return "major (read release notes)";\n    if (!a[1].equals(b[1])) return "minor (new features)";\n    return "patch (safe)";\n}'), '',
             [pattern('kind', r'static\s+String\s+kind', 'Write kind().')]),
        walk('Print it for three upgrades', '', '', JMAIN('for (String to : new String[]{"1.4.3", "1.5.0", "2.0.0"}) System.out.println("1.4.2 -> " + to + ": " + kind("1.4.2", to));'), '',
             [out('advisor', '1.4.2 -> 1.4.3: patch (safe)\n1.4.2 -> 1.5.0: minor (new features)\n1.4.2 -> 2.0.0: major (read release notes)')]),
    ], start=jstart()),
    assignment('Next version', '''
        Write `static String next(String v, String kind)` for `major`/`minor`/`patch` (major resets minor and patch). Print `next("1.4.2", "minor")` and `next("1.4.2", "major")`.
    ''', ['Prints `1.5.0` then `2.0.0`'],
        jprog('static String next(String v, String kind) {\n    String[] p = v.split("\\\\.");\n    int ma = Integer.parseInt(p[0]), mi = Integer.parseInt(p[1]), pa = Integer.parseInt(p[2]);\n    return switch (kind) {\n        case "major" -> (ma + 1) + ".0.0";\n        case "minor" -> ma + "." + (mi + 1) + ".0";\n        default -> ma + "." + mi + "." + (pa + 1);\n    };\n}', 'System.out.println(next("1.4.2", "minor"));\nSystem.out.println(next("1.4.2", "major"));'),
        ['java.deps'], [out('Prints `1.5.0` then `2.0.0`', '1.5.0\n2.0.0')], ['Split on `\\\\.`.']),
], [('Why pin dependency versions?', 'So builds are reproducible and upgrades are deliberate.')])
