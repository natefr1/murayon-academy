# Java Module 6: collections.
MOD[0] = 'java-m06'

CONCEPTS.update({
    'java.list': 'List and ArrayList',
    'java.map': 'Map and HashMap/TreeMap',
    'java.set': 'Set, Deque and choosing a collection',
})

lesson(1, 'Lists', 15, ['java.list'], [
    teach('Growable lists', '''
        ```java
        List<Integer> laps = new ArrayList<>();
        laps.add(58);
        laps.get(0);
        laps.size();
        laps.remove(Integer.valueOf(58));   // by value
        List<String> fixed = List.of("RX-7", "S13");   // immutable
        ```

        Collections hold objects, so `int` becomes `Integer` (auto-boxing). Declare variables by the interface (`List`) and create the implementation (`ArrayList`).
    '''),
    jread('A list', [
        line('List<Integer> laps = new ArrayList<>(List.of(58, 61, 57));', ''),
        line('laps.add(59);', ''),
        line('Collections.sort(laps);', ''),
        line('System.out.println(laps + " size " + laps.size());', 'Lists print nicely.', ('What prints?', ['`[57, 58, 59, 61] size 4`', '`[58, 61, 57, 59] size 4`'], 0, '')),
    ], output='[57, 58, 59, 61] size 4', imports=('java.util.ArrayList', 'java.util.Collections', 'java.util.List')),
    teach('Sorting objects', '''
        `list.sort(Comparator.comparingInt(Lap::secs))` sorts by a field. `.reversed()` flips it; `.thenComparing(...)` breaks ties.
    '''),
    jread('Comparator', [
        line('List<Lap> laps = new ArrayList<>(List.of(new Lap("Ava", 58), new Lap("Sam", 57)));', ''),
        line('laps.sort(Comparator.comparingInt(Lap::secs));', ''),
        line('System.out.println(laps.get(0).driver());', '', ('What prints?', ['`Sam`', '`Ava`'], 0, '')),
    ], output='Sam', imports=('java.util.ArrayList', 'java.util.Comparator', 'java.util.List'), pre=[line('record Lap(String driver, int secs) {}', '')]),
    quiz(
        ('Declare a list variable as...', ['`List<T>` (the interface)', '`ArrayList<T>` always'], 0, ''),
        ('`List.of(...)` returns...', ['an immutable list', 'an ArrayList'], 0, ''),
    ),
    typealong('Leaderboard', '''
        ```
        1. Sam 57
        2. Ava 58
        3. Lee 60
        ```
    ''', ['java.list', 'java.record'], [
        walk('Declare `record Lap(String driver, int secs) {}`', '', '', M('record Lap(String driver, int secs) {}'), '',
             [pattern('rec', r'record\s+Lap', 'Declare the record.')]),
        walk('Build an `ArrayList<Lap>`, sort by secs, print ranked', '', '',
             JMAIN('List<Lap> laps = new ArrayList<>();\nlaps.add(new Lap("Ava", 58));\nlaps.add(new Lap("Lee", 60));\nlaps.add(new Lap("Sam", 57));\nlaps.sort(Comparator.comparingInt(Lap::secs));\nfor (int i = 0; i < laps.size(); i++) {\n    Lap l = laps.get(i);\n    System.out.println((i + 1) + ". " + l.driver() + " " + l.secs());\n}'), '',
             [out('board', '1. Sam 57\n2. Ava 58\n3. Lee 60')]),
    ], start=jstart('java.util.ArrayList', 'java.util.Comparator', 'java.util.List')),
    assignment('Parts total', '''
        Create `List<Integer> prices = new ArrayList<>(List.of(900, 300));`, add 150, and print `Items: 3, total: 1350` using a loop.
    ''', ['Prints `Items: 3, total: 1350`'],
        jprog('', 'List<Integer> prices = new ArrayList<>(List.of(900, 300));\nprices.add(150);\nint total = 0;\nfor (int p : prices) total += p;\nSystem.out.println("Items: " + prices.size() + ", total: " + total);', ('java.util.ArrayList', 'java.util.List')),
        ['java.list'], [out('Prints `Items: 3, total: 1350`', 'Items: 3, total: 1350')], ['Enhanced for loop.']),
], [('Why `List<Integer>` not `List<int>`?', 'Generics hold objects; int is boxed to Integer.')])

lesson(2, 'Maps', 15, ['java.map'], [
    teach('Key → value', '''
        ```java
        Map<String, Integer> best = new HashMap<>();
        best.put("Ava", 58);
        best.get("Ava");                    // 58 (null if missing)
        best.getOrDefault("Sam", 0);
        best.merge("Ava", 1, Integer::sum); // add to a counter
        for (var e : best.entrySet()) e.getKey() + e.getValue();
        ```

        `HashMap`: fast, no order. `TreeMap`: sorted keys. `LinkedHashMap`: insertion order.
    '''),
    jread('Counting', [
        line('Map<String, Integer> sold = new TreeMap<>();', 'TreeMap keeps keys sorted.'),
        line('for (String p : new String[]{"turbo", "seat", "turbo"}) sold.merge(p, 1, Integer::sum);', ''),
        line('System.out.println(sold);', '', ('What prints?', ['`{seat=1, turbo=2}`', '`{turbo=2, seat=1}`'], 0, '')),
    ], output='{seat=1, turbo=2}', imports=('java.util.Map', 'java.util.TreeMap')),
    teach('Missing keys', '''
        `get` returns `null` for missing keys; unboxing that null into an `int` throws `NullPointerException`. Use `getOrDefault`, `containsKey` or `computeIfAbsent`.
    '''),
    jread('getOrDefault', [
        line('Map<String, Integer> best = new HashMap<>(Map.of("Ava", 58));', ''),
        line('System.out.println(best.getOrDefault("Sam", -1) + " " + best.containsKey("Ava"));', '', ('What prints?', ['`-1 true`', '`null true`'], 0, '')),
    ], output='-1 true', imports=('java.util.HashMap', 'java.util.Map')),
    quiz(
        ('Which map keeps keys sorted?', ['TreeMap', 'HashMap'], 0, ''),
        ('`map.get(missing)` returns...', ['null', '0'], 0, ''),
    ),
    typealong('Best per driver', '''
        Input `5 Ava 58 Sam 57 Ava 56 Lee 60 Sam 59`, output:

        ```
        Ava 56
        Lee 60
        Sam 57
        ```
    ''', ['java.map', 'java.input', 'java.loops'], [
        walk('Read pairs into a `TreeMap<String, Integer>` keeping the minimum (`merge` with `Math::min`), then print', '', '',
             JMAIN('Scanner in = new Scanner(System.in);\nint n = in.nextInt();\nMap<String, Integer> best = new TreeMap<>();\nfor (int i = 0; i < n; i++) {\n    String name = in.next();\n    int secs = in.nextInt();\n    best.merge(name, secs, Math::min);\n}\nfor (var e : best.entrySet()) System.out.println(e.getKey() + " " + e.getValue());'), '',
             [out('best', 'Ava 56\nLee 60\nSam 57', stdin='5 Ava 58 Sam 57 Ava 56 Lee 60 Sam 59\n')]),
    ], start=jstart('java.util.Map', 'java.util.Scanner', 'java.util.TreeMap')),
    assignment('Word count', '''
        Read n words and print each with its count in alphabetical order. Input `4 rx7 s13 rx7 fd` prints `fd 1`, `rx7 2`, `s13 1`.
    ''', ['Prints the counts in key order'],
        jprog('', 'Scanner in = new Scanner(System.in);\nint n = in.nextInt();\nMap<String, Integer> counts = new TreeMap<>();\nfor (int i = 0; i < n; i++) counts.merge(in.next(), 1, Integer::sum);\nfor (var e : counts.entrySet()) System.out.println(e.getKey() + " " + e.getValue());', ('java.util.Map', 'java.util.Scanner', 'java.util.TreeMap')),
        ['java.map', 'java.input'], [out('Prints the counts in key order', 'fd 1\nrx7 2\ns13 1', stdin='4 rx7 s13 rx7 fd\n')], ['`merge(word, 1, Integer::sum)`.']),
], [('HashMap vs TreeMap?', 'HashMap: fast, unordered. TreeMap: sorted keys.')])

lesson(3, 'Sets and deques', 12, ['java.set'], [
    teach('Choosing a collection', '''
        | need | use |
        |---|---|
        | ordered list, index access | `ArrayList` |
        | unique values, fast lookup | `HashSet` (`TreeSet` sorted) |
        | key → value | `HashMap` / `TreeMap` |
        | stack or queue | `ArrayDeque` |
        | always take the smallest | `PriorityQueue` |

        ```java
        Deque<String> stack = new ArrayDeque<>();
        stack.push("a"); stack.pop();
        Queue<String> q = new ArrayDeque<>();
        q.offer("a"); q.poll();
        ```
    '''),
    jread('Unique', [
        line('Set<String> seen = new TreeSet<>(List.of("ava", "sam", "ava", "lee"));', ''),
        line('System.out.println(seen + " " + seen.contains("sam"));', '', ('What prints?', ['`[ava, lee, sam] true`', '`[ava, sam, ava, lee] true`'], 0, '')),
    ], output='[ava, lee, sam] true', imports=('java.util.List', 'java.util.Set', 'java.util.TreeSet')),
    teach('Priority queues', '''
        `PriorityQueue` always hands out the smallest element (or by a comparator): event schedulers, Dijkstra, "next car to pit".
    '''),
    jread('PriorityQueue', [
        line('PriorityQueue<Integer> pq = new PriorityQueue<>(List.of(61, 57, 58));', ''),
        line('System.out.println(pq.poll() + " " + pq.poll());', '', ('What prints?', ['`57 58`', '`61 57`'], 0, '')),
    ], output='57 58', imports=('java.util.List', 'java.util.PriorityQueue')),
    quiz(
        ('Best structure for a stack?', ['ArrayDeque', 'LinkedList always'], 0, ''),
        ('PriorityQueue.poll() returns...', ['the smallest element', 'the first inserted'], 0, ''),
    ),
    typealong('Bracket checker', '''
        ```
        ([]{}) ok
        ([)] broken
        ```
    ''', ['java.set', 'java.methods'], [
        walk('Write `static boolean balanced(String s)` using an `ArrayDeque<Character>` as a stack', '', '',
             M('static boolean balanced(String s) {\n    Deque<Character> stack = new ArrayDeque<>();\n    for (char c : s.toCharArray()) {\n        if (c == \'(\' || c == \'[\' || c == \'{\') {\n            stack.push(c);\n        } else {\n            if (stack.isEmpty()) return false;\n            char open = stack.pop();\n            if ((c == \')\' && open != \'(\') || (c == \']\' && open != \'[\') || (c == \'}\' && open != \'{\')) return false;\n        }\n    }\n    return stack.isEmpty();\n}'), '',
             [pattern('deque', r'Deque\s*<\s*Character\s*>', 'Use a Deque<Character>.')]),
        walk('Check two strings', '', '', JMAIN('for (String s : new String[]{"([]{})", "([)]"}) System.out.println(s + " " + (balanced(s) ? "ok" : "broken"));'), '',
             [out('brackets', '([]{}) ok\n([)] broken')]),
    ], start=jstart('java.util.ArrayDeque', 'java.util.Deque')),
    assignment('Unique visitors', '''
        Read n names and print the number of unique names and them sorted: `3 [ava, lee, sam]` for input `5 ava sam ava lee sam`.
    ''', ['Prints `3 [ava, lee, sam]`'],
        jprog('', 'Scanner in = new Scanner(System.in);\nint n = in.nextInt();\nSet<String> seen = new TreeSet<>();\nfor (int i = 0; i < n; i++) seen.add(in.next());\nSystem.out.println(seen.size() + " " + seen);', ('java.util.Scanner', 'java.util.Set', 'java.util.TreeSet')),
        ['java.set', 'java.input'], [out('Prints `3 [ava, lee, sam]`', '3 [ava, lee, sam]', stdin='5 ava sam ava lee sam\n')], ['A TreeSet sorts.']),
], [('Collection for unique values?', 'A Set (HashSet, or TreeSet for sorted).')])
