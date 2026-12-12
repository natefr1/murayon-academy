# Foundations Module 1: computers.
MOD[0] = 'fnd-m01'

CONCEPTS.update({
    'fnd.ipo': 'input, processing, output',
    'fnd.hardware': 'CPU, memory and storage',
    'fnd.binary': 'bits, bytes and binary',
})

lesson(1, 'What a computer does', 10, ['fnd.ipo'], [
    teach('Input, processing, output', '''
        Every computer, from a phone to an ECU in a car, does three things:

        1. **Input**: take in data (keyboard, sensor, file, network).
        2. **Processing**: follow instructions to transform it.
        3. **Output**: show or send the result (screen, motor, file).

        A **program** is the list of instructions. In this course you'll write tiny Python programs to see each idea in action. `print(...)` is output.
    '''),
    sread('Output', [
        line('print("Hello, computer")', '`print` sends text to the screen: output.'),
        line('print(2 + 3)', 'The computer processes `2 + 3` first, then outputs the result.', ('What prints?', ['`5`', '`2 + 3`'], 0, '')),
    ], output='Hello, computer\n5'),
    teach('A program as a recipe', '''
        Instructions run **in order**, top to bottom, exactly as written. Computers do nothing you didn't say, and everything you did say, even mistakes.
    '''),
    sread('Order matters', [
        line('print("start engine")', ''),
        line('print("drive")', ''),
        line('print("stop engine")', '', ('Which line prints last?', ['`stop engine`', '`start engine`'], 0, '')),
    ], output='start engine\ndrive\nstop engine'),
    quiz(
        ('What are the three jobs of a computer?', ['Input, processing, output', 'Typing, clicking, scrolling'], 0, ''),
        ('In which order do instructions run?', ['Top to bottom, as written', 'Random'], 0, ''),
    ),
    typealong('Your first program', '''
        ```
        Hi, I'm Nathan
        2026
        ```
    ''', ['fnd.ipo'], [
        walk('Print a greeting', '', '', 'print("Hi, I\'m Nathan")', '', [out('greet', "Hi, I'm Nathan")]),
        walk('Print the result of 2000 + 26', 'The computer works out the sum before printing.', '', 'print(2000 + 26)', '', [out('year', "Hi, I'm Nathan\n2026")]),
    ]),
    assignment('Three steps', '''
        Print `input`, `processing`, `output` on three lines, in that order.
    ''', ['Prints the three words in order'],
        'print("input")\nprint("processing")\nprint("output")', ['fnd.ipo'],
        [out('Prints the three words in order', 'input\nprocessing\noutput')], ['One print per line.']),
], [('What is a program?', 'A list of instructions the computer follows in order.')])

lesson(2, 'Inside the machine', 12, ['fnd.hardware'], [
    teach('The main parts', '''
        | part | job | analogy |
        |---|---|---|
        | **CPU** | runs instructions | the engine |
        | **RAM** (memory) | holds what's in use now; wiped at power-off | the workbench |
        | **Storage** (SSD) | keeps files permanently | the garage shelves |
        | **GPU** | many small calculations at once (graphics, AI) | a pit crew |

        Programs live on storage, are loaded into RAM, and the CPU runs them.
    '''),
    sread('Speeds in perspective', [
        line('ram_ns = 100', 'Reading RAM takes about 100 nanoseconds.'),
        line('ssd_ns = 100000', 'An SSD read takes about 100,000 ns.'),
        line('print(ssd_ns // ram_ns, "times slower")', '`//` divides and drops the fraction.', ('What prints?', ['`1000 times slower`', '`100 times slower`'], 0, '')),
    ], output='1000 times slower'),
    teach('Why RAM matters', '''
        More RAM lets more programs and data stay "on the workbench". When RAM runs out, the computer swaps to storage, which is far slower.
    '''),
    sread('Units', [
        line('gb = 16', ''),
        line('print(gb * 1024, "MB of RAM")', '1 GB is 1024 MB.', ('What prints?', ['`16384 MB of RAM`', '`16000 MB of RAM`'], 0, '')),
    ], output='16384 MB of RAM'),
    quiz(
        ('Which part runs instructions?', ['CPU', 'SSD'], 0, ''),
        ('What happens to RAM when power is off?', ['It is wiped', 'It keeps everything'], 0, ''),
    ),
    typealong('Spec sheet', '''
        ```
        CPU cores: 8
        RAM: 32 GB
        storage: 2048 GB
        ```
    ''', ['fnd.hardware'], [
        walk('Print the CPU and RAM lines', '', '', 'print("CPU cores:", 8)\nprint("RAM:", 32, "GB")', '`print` puts a space between items.', [out('cpu', 'CPU cores: 8\nRAM: 32 GB')]),
        walk('Print storage for a 2 TB drive (2 × 1024 GB)', '', '', 'print("storage:", 2 * 1024, "GB")', '', [out('storage', 'CPU cores: 8\nRAM: 32 GB\nstorage: 2048 GB')]),
    ]),
    assignment('Memory math', '''
        A game needs 6 GB of RAM and Chrome uses 3 GB. Print how much is left of 16 GB: `left: 7 GB`.
    ''', ['Prints `left: 7 GB`'],
        'print("left:", 16 - 6 - 3, "GB")', ['fnd.hardware'],
        [out('Prints `left: 7 GB`', 'left: 7 GB')], ['Subtract both.']),
], [('RAM vs storage?', 'RAM is fast working memory wiped at power-off; storage keeps files permanently.')])

lesson(3, 'Bits and bytes', 12, ['fnd.binary'], [
    teach('Everything is 0s and 1s', '''
        A **bit** is a single 0 or 1 (off/on). Eight bits make a **byte**, which can hold 2⁸ = 256 different values (0-255).

        Binary counts in powers of 2: `101` means 1×4 + 0×2 + 1×1 = 5. Python shows binary with `bin(5)` and reads it with `int("101", 2)`.
    '''),
    sread('Binary in Python', [
        line('print(bin(5))', '`0b` marks a binary number.'),
        line('print(int("1101", 2))', '8 + 4 + 0 + 1.', ('What prints?', ['`13`', '`1101`'], 0, '')),
        line('print(2 ** 8)', '`**` is "to the power of".'),
    ], output='0b101\n13\n256'),
    teach('Why it matters', '''
        Colours, text, sound and programs are all stored as bytes. A pixel's red level is one byte (0-255). That's why so many limits in computing are powers of 2.
    '''),
    sread('Bytes in a file', [
        line('pixels = 1920 * 1080', ''),
        line('bytes_per_pixel = 3', 'Red, green, blue: one byte each.'),
        line('print(pixels * bytes_per_pixel)', '', ('About how big is one uncompressed frame?', ['6 MB', '6 KB'], 0, '')),
    ], output='6220800'),
    quiz(
        ('How many bits in a byte?', ['8', '10'], 0, ''),
        ('What is binary `11`?', ['3', '11'], 0, ''),
    ),
    typealong('Binary converter', '''
        ```
        7 in binary is 0b111
        0b1010 is 10
        ```
    ''', ['fnd.binary'], [
        walk('Show 7 in binary', '', '', 'print("7 in binary is", bin(7))', '', [out('bin', '7 in binary is 0b111')]),
        walk('Convert 1010 back to a number', '', '', 'print("0b1010 is", int("1010", 2))', '', [out('int', '7 in binary is 0b111\n0b1010 is 10')]),
    ]),
    assignment('Max value', '''
        Print the largest number 16 bits can hold: `2 ** 16 - 1` = `65535`.
    ''', ['Prints `65535`'],
        'print(2 ** 16 - 1)', ['fnd.binary'],
        [out('Prints `65535`', '65535')], ['n bits hold 0 .. 2**n - 1.']),
], [('How many values fit in one byte?', '256 (0 to 255).')])
