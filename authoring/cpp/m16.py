# C++ Module 16: systems programming.
MOD[0] = 'cpp-m16'

CONCEPTS.update({
    'cpp.bits': 'bitwise operations and fixed-width integers',
    'cpp.files': 'reading and writing files',
    'cpp.binary': 'binary data, layout and endianness',
})

lesson(1, 'Bits', 15, ['cpp.bits'], [
    teach('Working at the bit level', '''
        Hardware registers, network protocols and CAN-bus car data pack values into bits. Operators: `&` and, `|` or, `^` xor, `~` not, `<<` `>>` shifts.

        ```cpp
        #include <cstdint>
        std::uint8_t flags = 0;
        flags |= 1u << 2;          // set bit 2
        bool on = flags & (1u << 2);
        flags &= ~(1u << 2);       // clear bit 2
        ```

        Use fixed-width types (`std::uint8_t`, `std::uint32_t`) when the size matters.
    '''),
    cread('Flags', [
        line('std::uint8_t status = 0;', ''),
        line('status |= 1u << 0;', 'bit 0: engine on'),
        line('status |= 1u << 3;', 'bit 3: turbo spooled'),
        line('std::cout << int(status) << " " << bool(status & (1u << 3)) << "\\n";', '`int(...)` so it prints as a number, not a char.', ('What prints?', ['`9 1`', '`8 1`'], 0, '1 + 8.')),
    ], output='9 1', inc=('cstdint', 'iostream')),
    teach('Extracting fields', '''
        To read bits 4–7 of a byte: shift right, then mask: `(b >> 4) & 0xF`. `std::bitset<8>` prints a value in binary for debugging.
    '''),
    cread('bitset', [
        line('std::uint8_t b = 0xA5;', ''),
        line('std::cout << std::bitset<8>(b) << " high=" << ((b >> 4) & 0xF) << "\\n";', '', ('What prints?', ['`10100101 high=10`', '`10100101 high=5`'], 0, '0xA = 10.')),
    ], output='10100101 high=10', inc=('bitset', 'cstdint', 'iostream')),
    quiz(
        ('Set bit n?', ['`x |= 1u << n`', '`x &= 1u << n`'], 0, ''),
        ('Clear bit n?', ['`x &= ~(1u << n)`', '`x ^= 0`'], 0, ''),
    ),
    typealong('CAN frame decoder', '''
        ```
        rpm 6500, gear 3, brake 1
        ```
    ''', ['cpp.bits'], [
        walk('A 32-bit frame packs rpm (bits 0–15), gear (bits 16–19), brake (bit 20). Write `decode(std::uint32_t f)` printing all three', '', '',
             'void decode(std::uint32_t f) {\n    std::uint32_t rpm = f & 0xFFFF;\n    std::uint32_t gear = (f >> 16) & 0xF;\n    bool brake = (f >> 20) & 1u;\n    std::cout << "rpm " << rpm << ", gear " << gear << ", brake " << brake << "\\n";\n}', '',
             [pattern('decode', r'\(\s*f\s*>>\s*16\s*\)\s*&\s*0xF', 'Shift then mask the gear.')]),
        walk('Build a frame with `|` and `<<` (6500, gear 3, brake on) and decode it', '', '',
             MAIN('std::uint32_t frame = 6500u | (3u << 16) | (1u << 20);\ndecode(frame);'), '',
             [out('can', 'rpm 6500, gear 3, brake 1')]),
    ], start=head('cstdint', 'iostream')),
    assignment('Count set bits', '''
        Write `int popcount(std::uint32_t x)` counting 1 bits with a loop (`x & 1`, `x >>= 1`). Print `popcount(0xF0F0)`.
    ''', ['Prints `8`'],
        prog('int popcount(std::uint32_t x) {\n    int n = 0;\n    while (x) {\n        n += x & 1u;\n        x >>= 1;\n    }\n    return n;\n}\n\n' + MAIN('std::cout << popcount(0xF0F0) << "\\n";'), ('cstdint', 'iostream')), ['cpp.bits'],
        [out('Prints `8`', '8')], ['Check the low bit, then shift.']),
], [('How do you test bit n?', '`x & (1u << n)`.')])

lesson(2, 'Files', 15, ['cpp.files'], [
    teach('fstream', '''
        ```cpp
        #include <fstream>
        std::ofstream out("laps.csv");
        out << "Ava,58\\n";
        out.close();                 // or let RAII close it

        std::ifstream in("laps.csv");
        std::string line;
        while (std::getline(in, line)) { ... }
        ```

        Always check that the file opened: `if (!in) { /* error */ }`. `<filesystem>` handles paths, existence and directory listing.
    '''),
    cread('Write then read', [
        line('{ std::ofstream out("laps.txt"); out << "58\\n61\\n57\\n"; }', 'Closed at the end of the braces.'),
        line('std::ifstream in("laps.txt");', ''),
        line('int t, sum = 0;', ''),
        line('while (in >> t) sum += t;', '`>>` stops at end of file.'),
        line('std::cout << sum << "\\n";', '', ('What prints?', ['`176`', '`0`'], 0, '')),
    ], output='176', inc=('fstream', 'iostream')),
    teach('Parsing CSV lines', '''
        Read a line with `getline`, then split with a `std::istringstream` and `getline(ss, field, ',')`. For real CSV (quotes, commas inside fields) use a library.
    '''),
    cread('Splitting', [
        line('std::istringstream ss("Ava,58,soft");', ''),
        line('std::string name, secs, tyre;', ''),
        line('std::getline(ss, name, \',\'); std::getline(ss, secs, \',\'); std::getline(ss, tyre, \',\');', ''),
        line('std::cout << tyre << " " << std::stoi(secs) + 1 << "\\n";', '', ('What prints?', ['`soft 59`', '`soft 581`'], 0, '')),
    ], output='soft 59', inc=('iostream', 'sstream', 'string')),
    quiz(
        ('How do you check a file opened?', ['`if (!in)`', 'You can\'t'], 0, ''),
        ('Read a file line by line with...', ['`std::getline(in, line)`', '`in >> line` only'], 0, ''),
    ),
    typealong('Session file', '''
        ```
        3 laps, best Sam 57
        ```
    ''', ['cpp.files', 'cpp.string'], [
        walk('Write `session.csv` with three `name,secs` lines', '', '',
             'void writeSession() {\n    std::ofstream out("session.csv");\n    out << "Ava,58\\nSam,57\\nLee,60\\n";\n}', '',
             [pattern('write', r'std::ofstream', 'Use std::ofstream.')]),
        walk('Read it back line by line, splitting on commas, and print the count and the best', '', '',
             MAIN('writeSession();\nstd::ifstream in("session.csv");\nif (!in) {\n    std::cout << "cannot open\\n";\n    return 1;\n}\nstd::string line, bestName;\nint count = 0, best = 1 << 30;\nwhile (std::getline(in, line)) {\n    std::istringstream ss(line);\n    std::string name, secs;\n    std::getline(ss, name, \',\');\n    std::getline(ss, secs, \',\');\n    ++count;\n    if (std::stoi(secs) < best) {\n        best = std::stoi(secs);\n        bestName = name;\n    }\n}\nstd::cout << count << " laps, best " << bestName << " " << best << "\\n";'), '',
             [out('file', '3 laps, best Sam 57')]),
    ], start=head('fstream', 'iostream', 'sstream', 'string')),
    assignment('Line counter', '''
        Write three lines (`a`, `b`, `c`) to `notes.txt`, then reopen it and print how many lines it has: `3 lines`.
    ''', ['Prints `3 lines`'],
        prog(MAIN('{\n    std::ofstream out("notes.txt");\n    out << "a\\nb\\nc\\n";\n}\nstd::ifstream in("notes.txt");\nstd::string line;\nint n = 0;\nwhile (std::getline(in, line)) ++n;\nstd::cout << n << " lines\\n";'), ('fstream', 'iostream', 'string')), ['cpp.files'],
        [out('Prints `3 lines`', '3 lines')], ['Close the writer (braces) before reading.']),
], [('Which classes read and write files?', 'std::ifstream and std::ofstream.')])

lesson(3, 'Binary data', 15, ['cpp.binary'], [
    teach('Bytes, not text', '''
        Telemetry logs, game saves and network packets are **binary**: compact and fast. Write raw bytes with `std::ios::binary` and `write`:

        ```cpp
        out.write(reinterpret_cast<const char*>(&sample), sizeof(sample));
        ```

        Watch out:

        - **Padding**: the compiler may insert gaps between struct fields (`sizeof` can be bigger than the sum).
        - **Endianness**: x86/ARM are little-endian; network byte order is big-endian.
    '''),
    cread('Padding', [
        line('std::cout << sizeof(Sample) << "\\n";', 'char(1) + 3 padding + int(4).', ('What prints (typical x86-64)?', ['`8`', '`5`'], 0, '')),
    ], output='8', pre=[line('struct Sample { char gear; int rpm; };', '')]),
    teach('Explicit serialisation', '''
        For files that must work across machines, write each field yourself in a fixed byte order instead of dumping structs. `std::memcpy` safely copies bytes between objects.
    '''),
    cread('Little-endian bytes', [
        line('std::uint32_t x = 0x11223344;', ''),
        line('unsigned char b[4];', ''),
        line('std::memcpy(b, &x, 4);', ''),
        line('std::cout << std::hex << int(b[0]) << "\\n";', 'On little-endian machines the lowest byte comes first.', ('What prints on x86?', ['`44`', '`11`'], 0, '')),
    ], output='44', inc=('cstdint', 'cstring', 'iostream')),
    quiz(
        ('Why might sizeof(struct) exceed its fields?', ['Padding for alignment', 'Debug info'], 0, ''),
        ('Network byte order is...', ['big-endian', 'little-endian'], 0, ''),
    ),
    typealong('Binary log', '''
        ```
        wrote 3 samples (24 bytes)
        read back: 4000 6500 9000
        ```
    ''', ['cpp.binary', 'cpp.files', 'cpp.vector'], [
        walk('Declare `struct Sample { std::int32_t rpm; std::int32_t speed; };` (8 bytes, no padding)', '', '', 'struct Sample {\n    std::int32_t rpm;\n    std::int32_t speed;\n};', '',
             [pattern('struct', r'struct\s+Sample', 'Declare Sample.')]),
        walk('Write 3 samples with `write`, then read them back with `read` and print the rpms', '', '',
             MAIN('std::vector<Sample> out{{4000, 80}, {6500, 120}, {9000, 180}};\n{\n    std::ofstream f("log.bin", std::ios::binary);\n    f.write(reinterpret_cast<const char*>(out.data()), out.size() * sizeof(Sample));\n}\nstd::cout << "wrote " << out.size() << " samples (" << out.size() * sizeof(Sample) << " bytes)\\n";\nstd::vector<Sample> in(3);\nstd::ifstream f("log.bin", std::ios::binary);\nf.read(reinterpret_cast<char*>(in.data()), in.size() * sizeof(Sample));\nstd::cout << "read back:";\nfor (const Sample& s : in) std::cout << " " << s.rpm;\nstd::cout << "\\n";'), '',
             [out('bin', 'wrote 3 samples (24 bytes)\nread back: 4000 6500 9000')]),
    ], start=head('cstdint', 'fstream', 'iostream', 'vector')),
    assignment('Big-endian bytes', '''
        Write `void toBigEndian(std::uint32_t x, unsigned char out[4])` using shifts (`out[0] = x >> 24` ...). For `0x11223344` print the four bytes in hex separated by spaces: `11 22 33 44`.
    ''', ['Prints `11 22 33 44`'],
        prog('void toBigEndian(std::uint32_t x, unsigned char out[4]) {\n    out[0] = static_cast<unsigned char>(x >> 24);\n    out[1] = static_cast<unsigned char>(x >> 16);\n    out[2] = static_cast<unsigned char>(x >> 8);\n    out[3] = static_cast<unsigned char>(x);\n}\n\n' + MAIN('unsigned char b[4];\ntoBigEndian(0x11223344, b);\nstd::cout << std::hex << int(b[0]) << " " << int(b[1]) << " " << int(b[2]) << " " << int(b[3]) << "\\n";'), ('cstdint', 'iostream')),
        ['cpp.binary'], [out('Prints `11 22 33 44`', '11 22 33 44')], ['Shift by 24, 16, 8, 0.']),
], [('Why serialise fields explicitly?', 'To control byte order and avoid padding differences between machines.')])
