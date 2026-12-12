# Java Module 10: data and persistence.
MOD[0] = 'java-m10'

CONCEPTS.update({
    'java.files': 'reading and writing files with java.nio',
    'java.csv': 'parsing structured text',
    'java.jdbc': 'databases with JDBC and repositories',
})

lesson(1, 'Files', 15, ['java.files'], [
    teach('java.nio.file', '''
        ```java
        Path p = Path.of("laps.txt");
        Files.writeString(p, "58\\n61\\n57\\n");
        List<String> lines = Files.readAllLines(p);
        Files.exists(p);
        ```

        These throw the checked `IOException`, so `main` declares `throws IOException` (or you catch it). For huge files, stream lines with `Files.lines(p)` inside try-with-resources.
    '''),
    read('Writing then reading', [
        line('import java.io.IOException;', ''),
        line('import java.nio.file.Files;', ''),
        line('import java.nio.file.Path;', ''),
        line('public class Main {', ''),
        line('    public static void main(String[] args) throws IOException {', '`throws IOException`: file operations can fail.'),
        line('        Path p = Path.of("laps.txt");', ''),
        line('        Files.writeString(p, "58\\n61\\n57\\n");', ''),
        line('        int sum = 0;', ''),
        line('        for (String l : Files.readAllLines(p)) sum += Integer.parseInt(l);', ''),
        line('        System.out.println(sum);', '', ('What prints?', ['`176`', '`586157`'], 0, '')),
        line('    }', ''),
        line('}', ''),
    ], output='176'),
    teach('Directories and paths', '''
        `Path.of("data", "2026", "laps.csv")` joins parts with the right separator per OS. `Files.createDirectories(dir)` makes folders; `Files.list(dir)` lists them.
    '''),
    read('Paths', [
        line('import java.nio.file.Path;', ''),
        line('public class Main {', ''),
        line('    public static void main(String[] args) {', ''),
        line('        Path p = Path.of("data", "laps.csv");', ''),
        line('        System.out.println(p.getFileName() + " in " + p.getParent());', '', ('What prints?', ['`laps.csv in data`', '`data in laps.csv`'], 0, '')),
        line('    }', ''),
        line('}', ''),
    ], output='laps.csv in data'),
    quiz(
        ('Which exception do file methods throw?', ['IOException (checked)', 'NullPointerException'], 0, ''),
        ('Read every line at once?', ['`Files.readAllLines(p)`', '`Files.read(p)`'], 0, ''),
    ),
    typealong('Session file', '''
        ```
        saved 3 laps
        best 57
        ```
    ''', ['java.files', 'java.list'], [
        walk('Write `static void save(Path p, List<Integer> laps) throws IOException` writing one lap per line', '', '',
             M('static void save(Path p, List<Integer> laps) throws IOException {\n    StringBuilder sb = new StringBuilder();\n    for (int t : laps) sb.append(t).append("\\n");\n    Files.writeString(p, sb.toString());\n}'), '',
             [pattern('save', r'throws\s+IOException', 'Declare throws IOException.')]),
        walk('In main (declared `throws IOException`), save three laps, read them back and print the count and best', '', '',
             '    public static void main(String[] args) throws IOException {\n        Path p = Path.of("session.txt");\n        save(p, List.of(58, 61, 57));\n        List<String> lines = Files.readAllLines(p);\n        System.out.println("saved " + lines.size() + " laps");\n        int best = Integer.MAX_VALUE;\n        for (String l : lines) best = Math.min(best, Integer.parseInt(l));\n        System.out.println("best " + best);\n    }\n}', '',
             [out('file', 'saved 3 laps\nbest 57')]),
    ], start=jstart('java.io.IOException', 'java.nio.file.Files', 'java.nio.file.Path', 'java.util.List')),
    assignment('Line counter', '''
        Write `"a\\nb\\nc\\n"` to `notes.txt` with `Files.writeString`, read it back with `Files.readAllLines`, and print `3 lines`. Declare `main ... throws IOException`.
    ''', ['Prints `3 lines`'],
        jstart('java.io.IOException', 'java.nio.file.Files', 'java.nio.file.Path') + '\n    public static void main(String[] args) throws IOException {\n        Path p = Path.of("notes.txt");\n        Files.writeString(p, "a\\nb\\nc\\n");\n        System.out.println(Files.readAllLines(p).size() + " lines");\n    }\n}',
        ['java.files'], [out('Prints `3 lines`', '3 lines')], ['`main(...) throws IOException`.']),
], [('Which package handles modern file I/O?', 'java.nio.file (Path and Files).')])

lesson(2, 'Structured text', 12, ['java.csv'], [
    teach('Parsing records', '''
        CSV and similar formats: split each line, convert fields, build objects.

        ```java
        String[] parts = line.split(",");
        Lap lap = new Lap(parts[0].trim(), Integer.parseInt(parts[1].trim()));
        ```

        Validate as you parse and report the line number of bad rows. For real CSV/JSON use libraries (Jackson, OpenCSV); the principle is the same: text at the boundary, typed objects inside.
    '''),
    jread('split', [
        line('String[] parts = "Ava, 58, soft".split(",");', ''),
        line('System.out.println(parts.length + " " + parts[2].trim() + " " + (Integer.parseInt(parts[1].trim()) + 1));', '', ('What prints?', ['`3 soft 59`', '`3  soft 581`'], 0, '')),
    ], output='3 soft 59'),
    teach('Writing back out', '''
        `String.join(",", fields)` or `String.format("%s,%d", name, secs)` builds lines. Text blocks (`"""..."""`) hold multi-line sample data in code.
    '''),
    jread('Text block', [
        line('String csv = """', ''),
        line('    Ava,58', ''),
        line('    Sam,57', ''),
        line('    """;', 'Leading indentation is stripped.'),
        line('System.out.println(csv.lines().count());', '', ('What prints?', ['`2`', '`3`'], 0, '')),
    ], output='2'),
    quiz(
        ('Split a line on commas?', ['`line.split(",")`', '`line.cut(",")`'], 0, ''),
        ('Why report the line number of bad rows?', ['So the data can be fixed', 'Style'], 0, ''),
    ),
    typealong('CSV import', '''
        ```
        line 3: bad secs 'fast'
        imported 2: Sam 57, Ava 58
        ```
    ''', ['java.csv', 'java.record', 'java.exceptions', 'java.list'], [
        walk('Declare `record Lap(String driver, int secs) {}`', '', '', M('record Lap(String driver, int secs) {}'), '',
             [pattern('rec', r'record\s+Lap', 'Declare Lap.')]),
        walk('Parse a text block of three rows (one bad), report errors with line numbers, sort and print the good ones', '', '',
             JMAIN('String csv = """\n    Ava,58\n    Sam,57\n    Lee,fast\n    """;\nList<Lap> laps = new ArrayList<>();\nint n = 0;\nfor (String line : csv.lines().toList()) {\n    n++;\n    String[] f = line.split(",");\n    try {\n        laps.add(new Lap(f[0].trim(), Integer.parseInt(f[1].trim())));\n    } catch (NumberFormatException e) {\n        System.out.println("line " + n + ": bad secs \'" + f[1].trim() + "\'");\n    }\n}\nlaps.sort(Comparator.comparingInt(Lap::secs));\nList<String> shown = new ArrayList<>();\nfor (Lap l : laps) shown.add(l.driver() + " " + l.secs());\nSystem.out.println("imported " + laps.size() + ": " + String.join(", ", shown));'), '',
             [out('csv', "line 3: bad secs 'fast'\nimported 2: Sam 57, Ava 58")]),
    ], start=jstart('java.util.ArrayList', 'java.util.Comparator', 'java.util.List')),
    assignment('Parts total', '''
        Parse the text block `"turbo,900\\nseat,300\\nwing,150"` (write it as a text block or a normal string), summing the prices. Print `3 parts, $1350`.
    ''', ['Prints `3 parts, $1350`'],
        jprog('', 'String data = "turbo,900\\nseat,300\\nwing,150";\nint count = 0, total = 0;\nfor (String line : data.lines().toList()) {\n    String[] f = line.split(",");\n    total += Integer.parseInt(f[1]);\n    count++;\n}\nSystem.out.println(count + " parts, $" + total);'),
        ['java.csv'], [out('Prints `3 parts, $1350`', '3 parts, $1350')], ['`lines()` then `split`.']),
], [('Where should text be turned into typed objects?', 'At the boundary, as it is read.')])

lesson(3, 'Databases with JDBC', 15, ['java.jdbc'], [
    teach('Talking to SQL databases', '''
        **JDBC** is Java's database API. With a driver (Postgres, MySQL, SQLite) on the classpath:

        ```java
        try (Connection c = DriverManager.getConnection(url, user, pass);
             PreparedStatement ps = c.prepareStatement("SELECT driver, secs FROM laps WHERE secs < ?")) {
            ps.setInt(1, 59);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) System.out.println(rs.getString("driver"));
            }
        }
        ```

        **Always** use `PreparedStatement` with `?` placeholders: string-building SQL invites **SQL injection**.
    '''),
    read('Insert (reference)', [
        line('String sql = "INSERT INTO laps(driver, secs) VALUES (?, ?)";', ''),
        line('try (PreparedStatement ps = conn.prepareStatement(sql)) {', ''),
        line('    ps.setString(1, lap.driver());', 'Values are sent separately from the SQL text.'),
        line('    ps.setInt(2, lap.secs());', ''),
        line('    ps.executeUpdate();', ''),
        line('}', ''),
    ], intro='Read along (needs a database driver).'),
    teach('Repositories', '''
        Hide SQL behind an interface: `interface LapRepository { void save(Lap l); List<Lap> byDriver(String d); }`. Production uses `JdbcLapRepository`; tests use `InMemoryLapRepository`. Spring Data (Module 14) can generate repositories for you.
    '''),
    jread('Why placeholders', [
        line('String evil = "x\' OR \'1\'=\'1";', ''),
        line('String unsafe = "SELECT * FROM users WHERE name = \'" + evil + "\'";', 'Concatenation changes the query\'s meaning.'),
        line('System.out.println(unsafe);', '', ('Does this query return every user?', ['Yes: OR \'1\'=\'1\' is always true', 'No'], 0, '')),
    ], output="SELECT * FROM users WHERE name = 'x' OR '1'='1'"),
    quiz(
        ('How do you prevent SQL injection in JDBC?', ['PreparedStatement with ? placeholders', 'Escaping by hand'], 0, ''),
        ('Why put SQL behind a repository interface?', ['Swap implementations and test without a DB', 'Speed'], 0, ''),
    ),
    typealong('In-memory repository', '''
        ```
        Ava: [58, 56]
        Sam: [57]
        ```
    ''', ['java.jdbc', 'java.interface', 'java.map', 'java.record'], [
        walk('Declare `record Lap(String driver, int secs) {}` and `interface LapRepository { void save(Lap l); List<Integer> timesFor(String driver); }`', '', '',
             M('record Lap(String driver, int secs) {}\n\ninterface LapRepository {\n    void save(Lap l);\n\n    List<Integer> timesFor(String driver);\n}'), '',
             [pattern('repo', r'interface\s+LapRepository', 'Declare the interface.')]),
        walk('Write `InMemoryLapRepository` with a `Map<String, List<Integer>>` and use it', '', '',
             M('static class InMemoryLapRepository implements LapRepository {\n    private final Map<String, List<Integer>> data = new TreeMap<>();\n\n    public void save(Lap l) {\n        data.computeIfAbsent(l.driver(), k -> new ArrayList<>()).add(l.secs());\n    }\n\n    public List<Integer> timesFor(String driver) {\n        return data.getOrDefault(driver, List.of());\n    }\n}') + '\n\n' + JMAIN('LapRepository repo = new InMemoryLapRepository();\nrepo.save(new Lap("Ava", 58));\nrepo.save(new Lap("Sam", 57));\nrepo.save(new Lap("Ava", 56));\nfor (String d : List.of("Ava", "Sam")) System.out.println(d + ": " + repo.timesFor(d));'), '`computeIfAbsent` creates the list the first time.',
             [out('repo', 'Ava: [58, 56]\nSam: [57]')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List', 'java.util.Map', 'java.util.TreeMap')),
    assignment('Count by driver', '''
        Write `interface Counter { void add(String key); int count(String key); }` and a `HashMap`-backed implementation. Add Ava, Sam, Ava and print `count("Ava")` and `count("Lee")`.
    ''', ['Prints `2` then `0`'],
        jprog('interface Counter {\n    void add(String key);\n\n    int count(String key);\n}\n\nstatic class MapCounter implements Counter {\n    private final Map<String, Integer> m = new HashMap<>();\n\n    public void add(String key) {\n        m.merge(key, 1, Integer::sum);\n    }\n\n    public int count(String key) {\n        return m.getOrDefault(key, 0);\n    }\n}', 'Counter c = new MapCounter();\nc.add("Ava");\nc.add("Sam");\nc.add("Ava");\nSystem.out.println(c.count("Ava"));\nSystem.out.println(c.count("Lee"));', ('java.util.HashMap', 'java.util.Map')),
        ['java.jdbc', 'java.interface', 'java.map'], [out('Prints `2` then `0`', '2\n0')], ['merge + getOrDefault.']),
], [('What is SQL injection?', 'User input changing the meaning of a SQL query built by concatenation.')])
