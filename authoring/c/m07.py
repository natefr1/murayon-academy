# C Module 7: bit manipulation.
MOD[0] = 'c-m07'

CONCEPTS.update({
    'c.bitops': 'bitwise operators and masks',
    'c.bitfields': 'packing fields into integers',
    'c.endian': 'endianness and byte extraction',
})

lesson(1, 'Bitwise operators', 15, ['c.bitops'], [
    teach('Flags in one byte', '''
        `&` and, `|` or, `^` xor, `~` not, `<<` `>>` shift. Use **unsigned** types for bit work.

        ```c
        uint8_t flags = 0;
        flags |= 1u << 2;              // set bit 2
        if (flags & (1u << 2)) ...     // test
        flags &= ~(1u << 2);           // clear
        flags ^= 1u << 0;              // toggle
        ```

        Microcontroller registers, network headers and file formats are all bit fields.
    '''),
    cread('Set, test, clear', [
        line('uint8_t s = 0;', ''),
        line('s |= 1u << 0;', ''),
        line('s |= 1u << 3;', ''),
        line('printf("%u %d ", s, (s & (1u << 3)) != 0);', ''),
        line('s &= (uint8_t)~(1u << 3);', ''),
        line('printf("%u\\n", s);', '', ('What prints?', ['`9 1 1`', '`8 1 0`'], 0, '')),
    ], output='9 1 1', inc=('stdint.h', 'stdio.h')),
    teach('Masks', '''
        A **mask** selects bits: `x & 0x0F` keeps the low 4 bits; `(x >> 4) & 0x0F` the next 4. Hex makes masks readable: each hex digit is 4 bits.
    '''),
    cread('Nibbles', [
        line('uint8_t b = 0xA5;', ''),
        line('printf("%u %u\\n", (b >> 4) & 0x0Fu, b & 0x0Fu);', '', ('What prints?', ['`10 5`', '`5 10`'], 0, '')),
    ], output='10 5', inc=('stdint.h', 'stdio.h')),
    quiz(
        ('Clear bit n?', ['`x &= ~(1u << n)`', '`x |= ~(1u << n)`'], 0, ''),
        ('Why use unsigned types for bits?', ['Shifts and overflow are well defined', 'They are bigger'], 0, ''),
    ),
    typealong('Status register', '''
        ```
        engine on, turbo on, fault off
        after fault: 0x0B
        ```
    ''', ['c.bitops', 'c.types'], [
        walk('Define masks `ENGINE = 1u << 0`, `TURBO = 1u << 1`, `FAULT = 1u << 3` as `enum` constants', '', '', 'enum { ENGINE = 1u << 0, TURBO = 1u << 1, FAULT = 1u << 3 };', '',
             [pattern('masks', r'FAULT\s*=\s*1u\s*<<\s*3', 'Define the masks.')]),
        walk('Set engine and turbo, report, then set fault and print the register in hex (`%02X`)', '', '', MAIN('uint8_t reg = 0;\nreg |= ENGINE | TURBO;\nprintf("engine %s, turbo %s, fault %s\\n", reg & ENGINE ? "on" : "off", reg & TURBO ? "on" : "off", reg & FAULT ? "on" : "off");\nreg |= FAULT;\nprintf("after fault: 0x%02X\\n", reg);'), '',
             [out('reg', 'engine on, turbo on, fault off\nafter fault: 0x0B')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('Count set bits', '''
        Write `int popcount(uint32_t x)` using `x & 1u` and `x >>= 1` in a loop. Print `popcount(0xF0F0)`.
    ''', ['Prints `8`'],
        prog('int popcount(uint32_t x) {\n    int n = 0;\n    while (x) {\n        n += (int)(x & 1u);\n        x >>= 1;\n    }\n    return n;\n}\n\n' + MAIN('printf("%d\\n", popcount(0xF0F0u));'), ('stdint.h', 'stdio.h')), ['c.bitops'],
        [out('Prints `8`', '8')], ['Check, then shift.']),
], [('How do you test whether bit n is set?', '`x & (1u << n)`.')])

lesson(2, 'Packing fields', 15, ['c.bitfields'], [
    teach('Several values in one integer', '''
        CAN bus frames and compact telemetry pack fields into words:

        ```c
        uint32_t frame = rpm | (gear << 16) | (brake << 20);
        uint32_t gear  = (frame >> 16) & 0xF;
        ```

        C also has **bit-fields** (`struct { unsigned gear : 4; }`), but their layout is compiler-specific, so explicit shifts and masks are preferred for data that leaves the program.
    '''),
    cread('Pack and unpack', [
        line('uint32_t frame = 6500u | (3u << 16) | (1u << 20);', ''),
        line('printf("rpm %u gear %u brake %u\\n", frame & 0xFFFFu, (frame >> 16) & 0xFu, (frame >> 20) & 1u);', '', ('What prints?', ['`rpm 6500 gear 3 brake 1`', '`rpm 3 gear 6500 brake 1`'], 0, '')),
    ], output='rpm 6500 gear 3 brake 1', inc=('stdint.h', 'stdio.h')),
    teach('Helper macros', '''
        ```c
        #define FIELD_GET(x, shift, mask) (((x) >> (shift)) & (mask))
        ```

        Or small `static inline` functions, which are type-checked.
    '''),
    cread('Bit-field struct (for internal use)', [
        line('Status st = {.gear = 5, .brake = 1};', ''),
        line('printf("%u %u %zu\\n", st.gear, st.brake, sizeof st);', 'Packed into one unsigned int.', ('What prints?', ['`5 1 4`', '`5 1 8`'], 0, '')),
    ], output='5 1 4', pre=[line('typedef struct { unsigned gear : 4; unsigned brake : 1; } Status;', '')]),
    quiz(
        ('Why prefer shifts/masks over bit-fields for file formats?', ['Bit-field layout is compiler-specific', 'Shifts are shorter'], 0, ''),
        ('`(x >> 16) & 0xF` extracts...', ['4 bits starting at bit 16', '16 bits'], 0, ''),
    ),
    typealong('CAN encoder/decoder', '''
        ```
        frame 0x00141C20 -> rpm 7200 gear 4 brake 1
        ```
    ''', ['c.bitfields', 'c.bitops', 'c.out-params'], [
        walk('Write `uint32_t encode(uint32_t rpm, uint32_t gear, uint32_t brake)` and `void decode(uint32_t f, uint32_t *rpm, uint32_t *gear, uint32_t *brake)`', '', '',
             'uint32_t encode(uint32_t rpm, uint32_t gear, uint32_t brake) {\n    return (rpm & 0xFFFFu) | ((gear & 0xFu) << 16) | ((brake & 1u) << 20);\n}\n\nvoid decode(uint32_t f, uint32_t *rpm, uint32_t *gear, uint32_t *brake) {\n    *rpm = f & 0xFFFFu;\n    *gear = (f >> 16) & 0xFu;\n    *brake = (f >> 20) & 1u;\n}', 'Masking on encode stops a too-big value spilling into other fields.',
             [pattern('codec', r'uint32_t\s+encode[\s\S]*void\s+decode', 'Write both.')]),
        walk('Round-trip 7200 rpm, gear 4, brake 1 and print the frame in hex and the decoded fields', '', '', MAIN('uint32_t f = encode(7200, 4, 1);\nuint32_t rpm, gear, brake;\ndecode(f, &rpm, &gear, &brake);\nprintf("frame 0x%08X -> rpm %u gear %u brake %u\\n", f, rpm, gear, brake);'), '',
             [out('can', 'frame 0x00141C20 -> rpm 7200 gear 4 brake 1')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('RGB565', '''
        Pack r=31, g=63, b=0 into a 16-bit RGB565 colour (`(r << 11) | (g << 5) | b`) and print it in hex with `%04X`: `FFE0`.
    ''', ['Prints `FFE0`'],
        prog(MAIN('uint16_t r = 31, g = 63, b = 0;\nuint16_t c = (uint16_t)((r << 11) | (g << 5) | b);\nprintf("%04X\\n", c);'), ('stdint.h', 'stdio.h')), ['c.bitfields'],
        [out('Prints `FFE0`', 'FFE0')], ['5 + 6 + 5 bits.']),
], [('How do you extract a field from a packed integer?', 'Shift right to its position, then mask.')])

lesson(3, 'Endianness', 12, ['c.endian'], [
    teach('Byte order', '''
        A multi-byte number is stored byte by byte. **Little-endian** (x86, ARM) puts the lowest byte first; **big-endian** ("network order") the highest first. Writing raw structs to files or sockets ties the data to one machine's order.

        Portable approach: write bytes yourself with shifts:

        ```c
        out[0] = (uint8_t)(x >> 24); out[1] = (uint8_t)(x >> 16); ...
        ```
    '''),
    cread('Inspecting bytes', [
        line('uint32_t x = 0x11223344;', ''),
        line('unsigned char b[4];', ''),
        line('memcpy(b, &x, 4);', 'Copies the bytes as stored in memory.'),
        line('printf("%02x %02x\\n", b[0], b[3]);', '', ('What prints on x86?', ['`44 11`', '`11 44`'], 0, '')),
    ], output='44 11', inc=('stdint.h', 'stdio.h', 'string.h')),
    teach('Reading back', '''
        `x = (uint32_t)b[0] << 24 | (uint32_t)b[1] << 16 | (uint32_t)b[2] << 8 | b[3];` reconstructs a big-endian value on any machine. Cast before shifting so the maths happens in 32 bits.
    '''),
    cread('Big-endian decode', [
        line('unsigned char b[4] = {0x00, 0x00, 0x19, 0x64};', ''),
        line('uint32_t x = (uint32_t)b[0] << 24 | (uint32_t)b[1] << 16 | (uint32_t)b[2] << 8 | b[3];', ''),
        line('printf("%u\\n", x);', '', ('What prints?', ['`6500`', '`1677721600`'], 0, '')),
    ], output='6500', inc=('stdint.h', 'stdio.h')),
    quiz(
        ('x86 is...', ['little-endian', 'big-endian'], 0, ''),
        ('Network byte order is...', ['big-endian', 'little-endian'], 0, ''),
    ),
    typealong('Portable serialiser', '''
        ```
        bytes: 00 00 1C 20
        back: 7200
        ```
    ''', ['c.endian', 'c.bitops', 'c.functions'], [
        walk('Write `void put_be32(uint8_t out[4], uint32_t x)` and `uint32_t get_be32(const uint8_t in[4])`', '', '', 'void put_be32(uint8_t out[4], uint32_t x) {\n    out[0] = (uint8_t)(x >> 24);\n    out[1] = (uint8_t)(x >> 16);\n    out[2] = (uint8_t)(x >> 8);\n    out[3] = (uint8_t)x;\n}\n\nuint32_t get_be32(const uint8_t in[4]) {\n    return (uint32_t)in[0] << 24 | (uint32_t)in[1] << 16 | (uint32_t)in[2] << 8 | in[3];\n}', '',
             [pattern('be', r'void\s+put_be32[\s\S]*uint32_t\s+get_be32', 'Write both functions.')]),
        walk('Round-trip 7200', '', '', MAIN('uint8_t buf[4];\nput_be32(buf, 7200);\nprintf("bytes: %02X %02X %02X %02X\\n", buf[0], buf[1], buf[2], buf[3]);\nprintf("back: %u\\n", get_be32(buf));'), '',
             [out('be', 'bytes: 00 00 1C 20\nback: 7200')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('Little-endian write', '''
        Write `void put_le16(uint8_t out[2], uint16_t x)` (low byte first) and print the bytes of 0x1234 as `34 12`.
    ''', ['Prints `34 12`'],
        prog('void put_le16(uint8_t out[2], uint16_t x) {\n    out[0] = (uint8_t)x;\n    out[1] = (uint8_t)(x >> 8);\n}\n\n' + MAIN('uint8_t b[2];\nput_le16(b, 0x1234);\nprintf("%02X %02X\\n", b[0], b[1]);'), ('stdint.h', 'stdio.h')), ['c.endian'],
        [out('Prints `34 12`', '34 12')], ['Low byte first.']),
], [('How do you serialise integers portably?', 'Write each byte with shifts in a fixed order.')])
