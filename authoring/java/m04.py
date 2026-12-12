# Java Module 4: objects.
MOD[0] = 'java-m04'

CONCEPTS.update({
    'java.class': 'classes, fields and constructors',
    'java.encapsulation': 'private fields, getters and invariants',
    'java.record': 'records, equals and toString',
})

lesson(1, 'Classes and constructors', 15, ['java.class'], [
    teach('Blueprints for objects', '''
        ```java
        static class Car {
            String model;
            int hp;
            Car(String model, int hp) {
                this.model = model;
                this.hp = hp;
            }
            String describe() { return model + " (" + hp + " hp)"; }
        }
        Car rx7 = new Car("RX-7", 255);
        ```

        `this` refers to the current object. Methods without `static` are **instance methods**: they act on one object. (Here classes are nested `static class` inside Main so everything fits in one file; normally each class gets its own file.)
    '''),
    jread('Objects', [
        line('Car a = new Car("RX-7", 255);', ''),
        line('Car b = new Car("S13", 205);', ''),
        line('System.out.println(a.describe() + ", " + b.describe());', '', ('What prints?', ['`RX-7 (255 hp), S13 (205 hp)`', 'An error'], 0, '')),
    ], output='RX-7 (255 hp), S13 (205 hp)',
       pre=[line('static class Car {', ''), line('    String model; int hp;', ''), line('    Car(String model, int hp) { this.model = model; this.hp = hp; }', 'Constructor: same name as the class, no return type.'), line('    String describe() { return model + " (" + hp + " hp)"; }', ''), line('}', '')]),
    teach('References', '''
        Variables hold **references** to objects. `Car c = a;` makes two names for one car; changing `c.hp` changes `a.hp`. `null` means "no object", and calling a method on it throws `NullPointerException`.
    '''),
    jread('Shared reference', [
        line('Car a = new Car("RX-7", 255);', ''),
        line('Car c = a;', ''),
        line('c.hp += 50;', ''),
        line('System.out.println(a.hp);', '', ('What prints?', ['`305`', '`255`'], 0, '')),
    ], output='305', pre=[line('static class Car { String model; int hp; Car(String m, int h) { model = m; hp = h; } }', '')]),
    quiz(
        ('What does `this.model = model` do?', ['Sets the field from the parameter', 'Nothing'], 0, ''),
        ('Calling a method on null throws...', ['NullPointerException', 'nothing'], 0, ''),
    ),
    typealong('Driver objects', '''
        ```
        #7 Ava (3 wins)
        #12 Sam (5 wins)
        ```
    ''', ['java.class', 'java.loops'], [
        walk('Write `static class Driver` with `number`, `name`, `wins`, a constructor and `String tag()`', '', '',
             M('static class Driver {\n    int number;\n    String name;\n    int wins;\n\n    Driver(int number, String name, int wins) {\n        this.number = number;\n        this.name = name;\n        this.wins = wins;\n    }\n\n    String tag() {\n        return "#" + number + " " + name + " (" + wins + " wins)";\n    }\n}'), '',
             [pattern('class', r'static\s+class\s+Driver', 'Declare the class.')]),
        walk('Create an array of two drivers and print their tags', '', '',
             JMAIN('Driver[] grid = { new Driver(7, "Ava", 3), new Driver(12, "Sam", 5) };\nfor (Driver d : grid) System.out.println(d.tag());'), '',
             [out('drivers', '#7 Ava (3 wins)\n#12 Sam (5 wins)')]),
    ], start=jstart()),
    assignment('Part class', '''
        Write `static class Part` with `name` and `price`, a constructor, and `String label()` returning `NAME: $PRICE`. Print the label of `new Part("turbo", 900)`.
    ''', ['Prints `turbo: $900`'],
        jprog('static class Part {\n    String name;\n    int price;\n\n    Part(String name, int price) {\n        this.name = name;\n        this.price = price;\n    }\n\n    String label() {\n        return name + ": $" + price;\n    }\n}', 'System.out.println(new Part("turbo", 900).label());'), ['java.class'],
        [out('Prints `turbo: $900`', 'turbo: $900')], ['Same shape as Driver.']),
], [('What is a constructor?', 'A special method with the class name that initialises a new object.')])

lesson(2, 'Encapsulation', 15, ['java.encapsulation'], [
    teach('Protect the rules', '''
        Make fields `private` and expose methods that enforce **invariants**:

        ```java
        static class FuelTank {
            private final double capacity;
            private double level;
            FuelTank(double capacity) { this.capacity = capacity; }
            void fill(double l) { if (l > 0) level = Math.min(capacity, level + l); }
            double getLevel() { return level; }
        }
        ```

        Outside code can't set a negative level. `final` fields can only be set once (in the constructor).
    '''),
    jread('Rules enforced', [
        line('FuelTank t = new FuelTank(60);', ''),
        line('t.fill(80);', 'Clamped to capacity.'),
        line('t.fill(-5);', 'Ignored.'),
        line('System.out.println(t.getLevel());', '', ('What prints?', ['`60.0`', '`75.0`'], 0, '')),
    ], output='60.0',
       pre=[line('static class FuelTank {', ''), line('    private final double capacity; private double level;', ''), line('    FuelTank(double c) { capacity = c; }', ''), line('    void fill(double l) { if (l > 0) level = Math.min(capacity, level + l); }', ''), line('    double getLevel() { return level; }', ''), line('}', '')]),
    teach('Validate in constructors', '''
        Throw for invalid arguments so a bad object can never exist:

        ```java
        if (capacity <= 0) throw new IllegalArgumentException("capacity must be positive");
        ```
    '''),
    jread('Rejecting bad input', [
        line('try { new Tank(-1); } catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }', '', ('What prints?', ['`capacity must be positive`', 'Nothing'], 0, '')),
    ], output='capacity must be positive', pre=[line('static class Tank { Tank(double c) { if (c <= 0) throw new IllegalArgumentException("capacity must be positive"); } }', '')]),
    quiz(
        ('Why make fields private?', ['So only the class\'s methods can enforce its rules', 'Speed'], 0, ''),
        ('`final` field means...', ['set once, never reassigned', 'static'], 0, ''),
    ),
    typealong('Lap timer class', '''
        ```
        2 laps, best 57
        ```
    ''', ['java.encapsulation', 'java.class'], [
        walk('Write `static class LapTimer` with a private `ArrayList<Integer> laps`, `add(int secs)` ignoring non-positive, `count()` and `best()`', '`ArrayList` is a growable list (Module 6).', '',
             M('static class LapTimer {\n    private final ArrayList<Integer> laps = new ArrayList<>();\n\n    void add(int secs) {\n        if (secs > 0) laps.add(secs);\n    }\n\n    int count() {\n        return laps.size();\n    }\n\n    int best() {\n        int b = Integer.MAX_VALUE;\n        for (int t : laps) b = Math.min(b, t);\n        return b;\n    }\n}'), '',
             [pattern('private', r'private\s+final\s+ArrayList', 'Keep the list private.')]),
        walk('Add 58, -1, 57 and print the summary', '', '', JMAIN('LapTimer t = new LapTimer();\nt.add(58);\nt.add(-1);\nt.add(57);\nSystem.out.println(t.count() + " laps, best " + t.best());'), '',
             [out('timer', '2 laps, best 57')]),
    ], start=jstart('java.util.ArrayList')),
    assignment('Bank account', '''
        Write `static class Account` with a private `long balance`, `deposit(long x)` (ignore ≤ 0), `boolean withdraw(long x)` (false if not enough), and `getBalance()`. Deposit 100, withdraw 30, try to withdraw 500, then print the balance `70`.
    ''', ['Prints `70`'],
        jprog('static class Account {\n    private long balance;\n\n    void deposit(long x) {\n        if (x > 0) balance += x;\n    }\n\n    boolean withdraw(long x) {\n        if (x > balance) return false;\n        balance -= x;\n        return true;\n    }\n\n    long getBalance() {\n        return balance;\n    }\n}', 'Account a = new Account();\na.deposit(100);\na.withdraw(30);\na.withdraw(500);\nSystem.out.println(a.getBalance());'),
        ['java.encapsulation', 'java.class'], [out('Prints `70`', '70')], ['Rules inside the methods.']),
], [('What is encapsulation?', 'Private data changed only through methods that keep it valid.')])

lesson(3, 'Records', 12, ['java.record'], [
    teach('Data classes in one line', '''
        A **record** (Java 16+) is an immutable data carrier with constructor, getters, `equals`, `hashCode` and `toString` generated:

        ```java
        record Lap(String driver, int secs) {}
        Lap l = new Lap("Ava", 58);
        l.driver();       // accessor
        l.toString();     // Lap[driver=Ava, secs=58]
        ```

        Use records for values: results, DTOs, coordinates. Add validation in a compact constructor.
    '''),
    jread('Record features', [
        line('Lap a = new Lap("Ava", 58);', ''),
        line('Lap b = new Lap("Ava", 58);', ''),
        line('System.out.println(a + " " + a.equals(b));', 'equals compares fields.', ('What prints?', ['`Lap[driver=Ava, secs=58] true`', '`Lap@1a2b false`'], 0, '')),
    ], output='Lap[driver=Ava, secs=58] true', pre=[line('record Lap(String driver, int secs) {}', '')]),
    teach('Compact constructors', '''
        ```java
        record Lap(String driver, int secs) {
            Lap {
                if (secs <= 0) throw new IllegalArgumentException("secs must be positive");
            }
        }
        ```

        Plain classes need `equals`/`hashCode`/`toString` written by hand (or IDE-generated) to behave like values.
    '''),
    jread('Validation', [
        line('try { new Lap("Sam", -1); } catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }', '', ('What prints?', ['`secs must be positive`', 'Nothing'], 0, '')),
    ], output='secs must be positive', pre=[line('record Lap(String driver, int secs) { Lap { if (secs <= 0) throw new IllegalArgumentException("secs must be positive"); } }', '')]),
    quiz(
        ('Are record fields mutable?', ['No, records are immutable', 'Yes'], 0, ''),
        ('How do you read a record field?', ['`lap.secs()`', '`lap.getSecs()`'], 0, ''),
    ),
    typealong('Results with records', '''
        ```
        Result[driver=Sam, secs=57]
        same: true
        ```
    ''', ['java.record', 'java.loops'], [
        walk('Declare `record Result(String driver, int secs)` with a compact constructor rejecting secs ≤ 0', '', '',
             M('record Result(String driver, int secs) {\n    Result {\n        if (secs <= 0) throw new IllegalArgumentException("secs must be positive");\n    }\n}'), '',
             [pattern('record', r'record\s+Result\s*\(\s*String\s+driver\s*,\s*int\s+secs\s*\)', 'Declare the record.')]),
        walk('Find the fastest of three results, print it, and compare two equal records', '', '',
             JMAIN('Result[] rs = { new Result("Ava", 58), new Result("Sam", 57), new Result("Lee", 60) };\nResult best = rs[0];\nfor (Result r : rs) if (r.secs() < best.secs()) best = r;\nSystem.out.println(best);\nSystem.out.println("same: " + best.equals(new Result("Sam", 57)));'), '',
             [out('records', 'Result[driver=Sam, secs=57]\nsame: true')]),
    ], start=jstart()),
    assignment('Point record', '''
        Declare `record Point(int x, int y)` with a method `int manhattan()` returning `Math.abs(x) + Math.abs(y)`. Print `new Point(3, -4)` and its manhattan distance.
    ''', ['Prints `Point[x=3, y=-4]` then `7`'],
        jprog('record Point(int x, int y) {\n    int manhattan() {\n        return Math.abs(x) + Math.abs(y);\n    }\n}', 'Point p = new Point(3, -4);\nSystem.out.println(p);\nSystem.out.println(p.manhattan());'), ['java.record'],
        [out('Prints `Point[x=3, y=-4]` then `7`', 'Point[x=3, y=-4]\n7')], ['Records can have methods.']),
], [('What does a record generate?', 'Constructor, accessors, equals, hashCode and toString.')])
