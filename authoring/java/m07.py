# Java Module 7: generics.
MOD[0] = 'java-m07'

CONCEPTS.update({
    'java.generic-method': 'generic methods',
    'java.generic-class': 'generic classes and bounded types',
    'java.wildcards': 'wildcards and type erasure',
})

lesson(1, 'Generic methods', 12, ['java.generic-method'], [
    teach('Type parameters', '''
        ```java
        static <T> T first(List<T> items) {
            return items.get(0);
        }
        String s = first(List.of("RX-7", "S13"));   // T = String
        Integer n = first(List.of(58, 61));          // T = Integer
        ```

        `<T>` before the return type declares the parameter. The compiler checks types at compile time, so no casts are needed.
    '''),
    jread('Inferred T', [
        line('System.out.println(last(List.of("RX-7", "S13")) + " " + (last(List.of(58, 61)) + 1));', '', ('What prints?', ['`S13 62`', '`S13 611`'], 0, '')),
    ], output='S13 62', imports=('java.util.List',), pre=[line('static <T> T last(List<T> items) { return items.get(items.size() - 1); }', '')]),
    teach('Bounds', '''
        `<T extends Comparable<T>>` says "T must be comparable", so you can call `compareTo`:

        ```java
        static <T extends Comparable<T>> T max(T a, T b) { return a.compareTo(b) >= 0 ? a : b; }
        ```
    '''),
    jread('Bounded max', [
        line('System.out.println(max(3, 7) + " " + max("RX-7", "S13"));', '', ('What prints?', ['`7 S13`', '`7 RX-7`'], 0, '')),
    ], output='7 S13', pre=[line('static <T extends Comparable<T>> T max(T a, T b) { return a.compareTo(b) >= 0 ? a : b; }', '')]),
    quiz(
        ('Where does `<T>` go on a generic method?', ['Before the return type', 'After the name'], 0, ''),
        ('`T extends Comparable<T>` lets you call...', ['compareTo', 'add'], 0, ''),
    ),
    typealong('Generic helpers', '''
        ```
        3
        [lap, lap]
        S13
        ```
    ''', ['java.generic-method', 'java.list'], [
        walk('Write `static <T> int count(List<T> items, T target)` using `equals`', '', '', M('static <T> int count(List<T> items, T target) {\n    int n = 0;\n    for (T x : items) {\n        if (x.equals(target)) n++;\n    }\n    return n;\n}'), '',
             [pattern('count', r'static\s*<\s*T\s*>\s*int\s+count', 'Declare <T>.')]),
        walk('Write `static <T> List<T> repeat(T value, int times)`', '', '', M('static <T> List<T> repeat(T value, int times) {\n    List<T> out = new ArrayList<>();\n    for (int i = 0; i < times; i++) out.add(value);\n    return out;\n}'), '',
             [pattern('repeat', r'static\s*<\s*T\s*>\s*List\s*<\s*T\s*>\s+repeat', 'Return List<T>.')]),
        walk('Write bounded `max` and use all three', '', '',
             M('static <T extends Comparable<T>> T max(T a, T b) {\n    return a.compareTo(b) >= 0 ? a : b;\n}') + '\n\n' + JMAIN('System.out.println(count(List.of(7, 3, 7, 7), 7));\nSystem.out.println(repeat("lap", 2));\nSystem.out.println(max("RX-7", "S13"));'), '',
             [out('gen', '3\n[lap, lap]\nS13')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List')),
    assignment('Generic swap', '''
        Write `static <T> void swap(List<T> list, int i, int j)` and use it to swap the ends of `new ArrayList<>(List.of("a", "b", "c"))`, printing `[c, b, a]`.
    ''', ['Prints `[c, b, a]`'],
        jprog('static <T> void swap(List<T> list, int i, int j) {\n    T tmp = list.get(i);\n    list.set(i, list.get(j));\n    list.set(j, tmp);\n}', 'List<String> xs = new ArrayList<>(List.of("a", "b", "c"));\nswap(xs, 0, 2);\nSystem.out.println(xs);', ('java.util.ArrayList', 'java.util.List')),
        ['java.generic-method', 'java.list'], [out('Prints `[c, b, a]`', '[c, b, a]')], ['`set(i, value)`.']),
], [('Why use a bounded type parameter?', 'To call methods (like compareTo) that every allowed type has.')])

lesson(2, 'Generic classes', 15, ['java.generic-class'], [
    teach('Containers you write', '''
        ```java
        static class Box<T> {
            private final T value;
            Box(T value) { this.value = value; }
            T get() { return value; }
        }
        Box<String> b = new Box<>("RX-7");   // <> infers String
        ```

        Several parameters: `class Pair<A, B>`. Generic classes are how `List<T>`, `Map<K, V>` and `Optional<T>` are built.
    '''),
    jread('A typed box', [
        line('Box<Integer> hp = new Box<>(255);', ''),
        line('Box<String> name = new Box<>("RX-7");', ''),
        line('System.out.println(name.get() + " " + (hp.get() + 50));', '', ('What prints?', ['`RX-7 305`', 'A type error'], 0, '')),
    ], output='RX-7 305', pre=[line('static class Box<T> { private final T value; Box(T v) { value = v; } T get() { return value; } }', '')]),
    teach('Type safety', '''
        Before generics, collections held `Object` and needed casts that could fail at run time. With generics, `box.get()` already has the right type, and wrong inserts don't compile.
    '''),
    jread('Pair', [
        line('Pair<String, Integer> p = new Pair<>("Ava", 58);', ''),
        line('System.out.println(p.first() + " " + p.second());', '', ('What prints?', ['`Ava 58`', '`58 Ava`'], 0, '')),
    ], output='Ava 58', pre=[line('record Pair<A, B>(A first, B second) {}', 'Records can be generic too.')]),
    quiz(
        ('What does `<>` (diamond) do?', ['Infers type arguments', 'Means any type'], 0, ''),
        ('What did generics replace?', ['Object plus casts', 'Arrays'], 0, ''),
    ),
    typealong('Generic stack', '''
        ```
        3
        S13
        RX-7
        ```
    ''', ['java.generic-class', 'java.list'], [
        walk('Write `static class Stack<T>` wrapping an `ArrayList<T>` with `push`, `pop` and `size`', '', '',
             M('static class Stack<T> {\n    private final List<T> items = new ArrayList<>();\n\n    void push(T x) {\n        items.add(x);\n    }\n\n    T pop() {\n        return items.remove(items.size() - 1);\n    }\n\n    int size() {\n        return items.size();\n    }\n}'), '',
             [pattern('stack', r'static\s+class\s+Stack\s*<\s*T\s*>', 'Declare Stack<T>.')]),
        walk('Push three cars, print the size, pop twice', '', '', JMAIN('Stack<String> garage = new Stack<>();\ngarage.push("RX-7");\ngarage.push("S13");\ngarage.push("FD");\nSystem.out.println(garage.size());\ngarage.pop();\nSystem.out.println(garage.pop());\nSystem.out.println(garage.pop());'), '',
             [out('stack', '3\nS13\nRX-7')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List')),
    assignment('Typed cache', '''
        Write `static class Cache<K, V>` wrapping a `HashMap<K, V>` with `put`, and `V getOr(K key, V fallback)`. Store `"hp"` → 255 and print `getOr("hp", 0)` and `getOr("torque", 0)`.
    ''', ['Prints `255` then `0`'],
        jprog('static class Cache<K, V> {\n    private final Map<K, V> data = new HashMap<>();\n\n    void put(K key, V value) {\n        data.put(key, value);\n    }\n\n    V getOr(K key, V fallback) {\n        return data.getOrDefault(key, fallback);\n    }\n}', 'Cache<String, Integer> c = new Cache<>();\nc.put("hp", 255);\nSystem.out.println(c.getOr("hp", 0));\nSystem.out.println(c.getOr("torque", 0));', ('java.util.HashMap', 'java.util.Map')),
        ['java.generic-class', 'java.map'], [out('Prints `255` then `0`', '255\n0')], ['Two type parameters.']),
], [('Example of a generic class?', 'Box<T>, Pair<A, B>, List<T>, Map<K, V>.')])

lesson(3, 'Wildcards and erasure', 12, ['java.wildcards'], [
    teach('? extends and ? super', '''
        `List<Integer>` is **not** a `List<Number>`. Wildcards make methods flexible:

        - `List<? extends Number>`: read Numbers from it (producer).
        - `List<? super Integer>`: put Integers into it (consumer).

        Rule: **PECS**, Producer Extends, Consumer Super.

        ```java
        static double sum(List<? extends Number> xs) { ... }   // accepts List<Integer>, List<Double>
        ```
    '''),
    jread('extends', [
        line('System.out.println(sum(List.of(1, 2, 3)) + " " + sum(List.of(1.5, 2.5)));', '', ('What prints?', ['`6.0 4.0`', 'A type error'], 0, '')),
    ], output='6.0 4.0', imports=('java.util.List',), pre=[line('static double sum(List<? extends Number> xs) { double s = 0; for (Number n : xs) s += n.doubleValue(); return s; }', '')]),
    teach('Type erasure', '''
        Generics exist only at compile time: at run time `List<String>` and `List<Integer>` are both just `List`. So you can't write `new T()` or check `instanceof List<String>`. Kotlin and C# differ here; C++ templates generate separate code per type.
    '''),
    jread('Erased at run time', [
        line('List<String> a = new ArrayList<>();', ''),
        line('List<Integer> b = new ArrayList<>();', ''),
        line('System.out.println(a.getClass() == b.getClass());', 'Same class at run time.', ('What prints?', ['`true`', '`false`'], 0, '')),
    ], output='true', imports=('java.util.ArrayList', 'java.util.List')),
    quiz(
        ('PECS stands for...', ['Producer Extends, Consumer Super', 'Public Extends Class Super'], 0, ''),
        ('At run time, generic type arguments are...', ['erased', 'kept'], 0, ''),
    ),
    typealong('Fill and total', '''
        ```
        [1, 2, 3]
        6.0
        ```
    ''', ['java.wildcards', 'java.generic-method', 'java.list'], [
        walk('Write `static void fillUpTo(List<? super Integer> out, int n)` adding 1..n', 'A consumer: super.', '', M('static void fillUpTo(List<? super Integer> out, int n) {\n    for (int i = 1; i <= n; i++) out.add(i);\n}'), '',
             [pattern('super', r'List\s*<\s*\?\s+super\s+Integer\s*>', 'Use ? super Integer.')]),
        walk('Write `static double total(List<? extends Number> xs)`; fill a `List<Number>` and total it', 'A producer: extends.', '',
             M('static double total(List<? extends Number> xs) {\n    double s = 0;\n    for (Number n : xs) s += n.doubleValue();\n    return s;\n}') + '\n\n' + JMAIN('List<Number> nums = new ArrayList<>();\nfillUpTo(nums, 3);\nSystem.out.println(nums);\nSystem.out.println(total(nums));'), '',
             [out('pecs', '[1, 2, 3]\n6.0')]),
    ], start=jstart('java.util.ArrayList', 'java.util.List')),
    assignment('Largest number', '''
        Write `static double largest(List<? extends Number> xs)` and print it for `List.of(3, 9, 4)` and `List.of(1.5, 0.5)`.
    ''', ['Prints `9.0` then `1.5`'],
        jprog('static double largest(List<? extends Number> xs) {\n    double best = Double.NEGATIVE_INFINITY;\n    for (Number n : xs) best = Math.max(best, n.doubleValue());\n    return best;\n}', 'System.out.println(largest(List.of(3, 9, 4)));\nSystem.out.println(largest(List.of(1.5, 0.5)));', ('java.util.List',)),
        ['java.wildcards'], [out('Prints `9.0` then `1.5`', '9.0\n1.5')], ['`doubleValue()`.']),
], [('When use `? extends T`?', 'When a method only reads (produces) T values from the collection.')])
