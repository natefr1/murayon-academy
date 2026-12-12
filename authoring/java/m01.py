# Java Module 1: Java architecture.
MOD[0] = 'java-m01'

CONCEPTS.update({
    'java.main': 'classes, main and System.out.println',
    'java.jvm': 'javac, bytecode and the JVM',
    'java.input': 'reading input with Scanner',
})

lesson(1, 'Your first program', 15, ['java.main'], [
    teach('Everything is in a class', '''
        Java code lives inside **classes**. A program starts at `main`:

        ```java
        public class Main {
            public static void main(String[] args) {
                System.out.println("Hello, MURAYON");
            }
        }
        ```

        The file name must match the public class: `Main.java`. `System.out.println` prints a line; `System.out.print` prints without a newline. Statements end with `;`.
    '''),
    jread('Hello', [
        line('System.out.println("Hello, MURAYON");', ''),
    ], output='Hello, MURAYON'),
    teach('Joining text', '''
        `+` joins strings and other values:

        ```java
        System.out.println("RX-7: " + 255 + " hp");
        ```

        Careful: `"Total " + 1 + 2` is `"Total 12"` (left to right, text first). Use brackets: `"Total " + (1 + 2)`.
    '''),
    jread('Concatenation', [
        line('System.out.println("Laps: " + 12);', ''),
        line('System.out.println("Total " + (1 + 2));', 'Brackets do the maths first.', ('What does the second line show?', ['`Total 3`', '`Total 12`'], 0, '')),
    ], output='Laps: 12\nTotal 3'),
    quiz(
        ('Where does a Java program start?', ['`public static void main(String[] args)`', 'The first line of the file'], 0, ''),
        ('`"x" + 1 + 2` gives...', ['`x12`', '`x3`'], 0, ''),
    ),
    typealong('Garage sign', '''
        ```
        MURAYON Garage
        Bays: 4
        ```
    ''', ['java.main'], [
        walk('Write `main` printing `MURAYON Garage` and `Bays: ` + 4', '', '', JMAIN('System.out.println("MURAYON Garage");\nSystem.out.println("Bays: " + 4);'), 'The last brace closes class Main.',
             [out('sign', 'MURAYON Garage\nBays: 4')]),
    ], start=jstart()),
    assignment('Car card', '''
        Write a complete `Main` class whose `main` prints:

        ```
        Model: RX-7
        Power: 255 hp
        ```
    ''', ['Prints both lines exactly'],
        jprog('', 'System.out.println("Model: RX-7");\nSystem.out.println("Power: " + 255 + " hp");'), ['java.main'],
        [out('Prints both lines exactly', 'Model: RX-7\nPower: 255 hp')], ['Two println calls.']),
], [('What must the file containing `public class Main` be called?', 'Main.java')])

lesson(2, 'javac and the JVM', 15, ['java.jvm'], [
    teach('Write once, run anywhere', '''
        Java compiles in two stages:

        1. `javac Main.java` turns source into **bytecode** (`Main.class`), not machine code.
        2. `java Main` starts the **JVM** (Java Virtual Machine), which runs the bytecode and **JIT-compiles** hot code to native machine code while it runs.

        The same `.class` runs on Windows, Linux and macOS. Android, Minecraft, banks and Spring servers all run on the JVM.
    '''),
    read('Commands', [
        line('javac -d out Main.java', 'Compile into the out folder.'),
        line('java -cp out Main', 'Run class Main from that folder.'),
        line('java Main.java', 'Shortcut for single files: compile and run in one step (Java 11+).'),
    ], intro='Terminal commands: read along.'),
    teach('Garbage collection', '''
        Java allocates objects with `new` and never asks you to free them: the **garbage collector** reclaims objects nothing refers to. No dangling pointers, at the cost of occasional GC work (tunable, Module 17).
    '''),
    jread('Objects without delete', [
        line('StringBuilder sb = new StringBuilder();', '`new` creates an object on the heap.'),
        line('sb.append("RX").append("-7");', ''),
        line('System.out.println(sb.toString() + " " + sb.length());', 'No free/delete needed: the GC handles it.', ('What prints?', ['`RX-7 4`', '`RX-7 3`'], 0, '')),
    ], output='RX-7 4'),
    quiz(
        ('What does javac produce?', ['Bytecode (.class files)', 'A native .exe'], 0, ''),
        ('Who frees unused objects in Java?', ['The garbage collector', 'You, with delete'], 0, ''),
        ('What does the JIT do?', ['Compiles hot bytecode to machine code at run time', 'Formats code'], 0, ''),
    ),
    typealong('Build info', '''
        ```
        Runtime: JVM
        Java version: 21 or newer
        ```
    ''', ['java.jvm', 'java.main'], [
        walk('Print `Runtime: JVM`, then use `Runtime.version().feature()` to print `Java version: 21 or newer` if it is ≥ 21', '`Runtime.version()` asks the JVM which version it is.', '',
             JMAIN('System.out.println("Runtime: JVM");\nint v = Runtime.version().feature();\nSystem.out.println("Java version: " + (v >= 21 ? "21 or newer" : "older than 21"));'), '',
             [out('info', 'Runtime: JVM\nJava version: 21 or newer')]),
    ], start=jstart()),
    assignment('StringBuilder', '''
        Use a `StringBuilder` to append `"MURAYON"`, `" "` and `"Academy"`, then print the result and its length: `MURAYON Academy 15`.
    ''', ['Prints `MURAYON Academy 15`'],
        jprog('', 'StringBuilder sb = new StringBuilder();\nsb.append("MURAYON").append(" ").append("Academy");\nSystem.out.println(sb + " " + sb.length());'), ['java.jvm', 'java.main'],
        [out('Prints `MURAYON Academy 15`', 'MURAYON Academy 15')], ['Chain `.append`.']),
], [('Two stages of running Java?', 'javac compiles to bytecode; the JVM runs (and JIT-compiles) it.')])

lesson(3, 'Reading input', 12, ['java.input'], [
    teach('Scanner', '''
        `java.util.Scanner` reads typed input:

        ```java
        import java.util.Scanner;
        Scanner in = new Scanner(System.in);
        int laps = in.nextInt();
        String name = in.next();        // one word
        String line = in.nextLine();    // rest of the line
        ```
    '''),
    jread('Reading numbers', [
        line('Scanner in = new Scanner(System.in);', ''),
        line('int laps = in.nextInt();', ''),
        line('int perLap = in.nextInt();', ''),
        line('System.out.println("Fuel: " + laps * perLap + " L");', '', ('Input `10 3`: what prints?', ['`Fuel: 30 L`', '`Fuel: 103 L`'], 0, '* happens before +.')),
    ], output='Fuel: 30 L', imports=('java.util.Scanner',), stdin='10 3\n'),
    teach('Mixing words and numbers', '''
        `next()` reads up to whitespace; `nextDouble()` reads decimals. Reading tokens in order matches input like `Ava 58.4`.
    '''),
    jread('Name and time', [
        line('Scanner in = new Scanner(System.in);', ''),
        line('String name = in.next();', ''),
        line('double secs = in.nextDouble();', ''),
        line('System.out.println(name + ": " + secs + "s");', '', ('Input `Ava 58.4`: what prints?', ['`Ava: 58.4s`', '`Ava 58.4`'], 0, '')),
    ], output='Ava: 58.4s', imports=('java.util.Scanner',), stdin='Ava 58.4\n'),
    quiz(
        ('Read one int?', ['`in.nextInt()`', '`in.readInt()`'], 0, ''),
        ('`next()` reads...', ['one word', 'the whole line'], 0, ''),
    ),
    typealong('Greeting', '''
        Input `Nathan 19`, output:

        ```
        Hi Nathan, next year you'll be 20
        ```
    ''', ['java.input', 'java.main'], [
        walk('In main, read a name and an age and print the greeting', '', '',
             JMAIN('Scanner in = new Scanner(System.in);\nString name = in.next();\nint age = in.nextInt();\nSystem.out.println("Hi " + name + ", next year you\'ll be " + (age + 1));'), '',
             [out('greet', "Hi Nathan, next year you'll be 20", stdin='Nathan 19\n')]),
    ], start=jstart('java.util.Scanner')),
    assignment('Split the bill', '''
        Read a total (double) and a number of people (int) and print `Each pays: ` with the share. Input `90 3` prints `Each pays: 30.0`.
    ''', ['Prints `Each pays: 30.0` for `90 3`'],
        jprog('', 'Scanner in = new Scanner(System.in);\ndouble total = in.nextDouble();\nint people = in.nextInt();\nSystem.out.println("Each pays: " + total / people);', ('java.util.Scanner',)), ['java.input'],
        [out('Prints `Each pays: 30.0` for `90 3`', 'Each pays: 30.0', stdin='90 3\n')], ['`nextDouble()` then `nextInt()`.']),
], [('Which class reads keyboard input?', 'java.util.Scanner.')])
