# C Module 13: networking.
MOD[0] = 'c-m13'

CONCEPTS.update({
    'c.sockets': 'sockets: TCP clients and servers',
    'c.protocols': 'designing and parsing wire protocols',
    'c.checksums': 'checksums and message integrity',
})

lesson(1, 'Sockets', 15, ['c.sockets'], [
    teach('The network API', '''
        Every networked program (browsers, game servers, trading gateways) sits on **BSD sockets**:

        ```text
        server: socket() → bind(port) → listen() → accept() → recv()/send() → close()
        client: socket() → connect(host, port) → send()/recv() → close()
        ```

        TCP gives a reliable ordered byte stream (no message boundaries!); UDP gives fast, unreliable datagrams (game state, telemetry). On Windows the same API lives in Winsock (`WSAStartup` first).
    '''),
    read('A TCP client (POSIX reference)', [
        line('int fd = socket(AF_INET, SOCK_STREAM, 0);', 'TCP socket.'),
        line('struct sockaddr_in addr = {.sin_family = AF_INET, .sin_port = htons(8080)};', '`htons`: port to network byte order.'),
        line('inet_pton(AF_INET, "127.0.0.1", &addr.sin_addr);', ''),
        line('if (connect(fd, (struct sockaddr *)&addr, sizeof addr) < 0) { perror("connect"); return 1; }', ''),
        line('send(fd, "PING\\n", 5, 0);', ''),
        line('ssize_t n = recv(fd, buf, sizeof buf - 1, 0);', 'May return fewer bytes than sent: loop until complete.'),
        line('close(fd);', ''),
    ], intro='Read along (needs a running server).'),
    teach('Streams have no boundaries', '''
        One `send` of 100 bytes may arrive as two `recv`s of 60 and 40, or merged with the next message. Protocols must **frame** messages: a length prefix or a delimiter like `\\n`. The next lessons build exactly that, without needing a network.
    '''),
    cread('Byte order for ports', [
        line('uint16_t port = 8080;', ''),
        line('uint8_t wire[2] = {(uint8_t)(port >> 8), (uint8_t)port};', 'What htons produces: big-endian.'),
        line('printf("%02X %02X\\n", wire[0], wire[1]);', '', ('What prints?', ['`1F 90`', '`90 1F`'], 0, '8080 = 0x1F90.')),
    ], output='1F 90', inc=('stdint.h', 'stdio.h')),
    quiz(
        ('Does TCP preserve message boundaries?', ['No: it is a byte stream', 'Yes'], 0, ''),
        ('What does htons do?', ['Converts a 16-bit value to network byte order', 'Resolves a hostname'], 0, ''),
    ),
    typealong('Line framing', '''
        ```
        msg: PING
        msg: LAP 58
        partial kept: LA
        ```
    ''', ['c.sockets', 'c.strings'], [
        walk('Write `size_t take_lines(char *buf, size_t len)` that prints each complete `\\n`-terminated message and moves any partial tail to the front, returning its length', 'This is how servers handle recv() chunks.', '',
             'size_t take_lines(char *buf, size_t len) {\n    size_t start = 0;\n    for (size_t i = 0; i < len; i++) {\n        if (buf[i] == \'\\n\') {\n            printf("msg: %.*s\\n", (int)(i - start), buf + start);\n            start = i + 1;\n        }\n    }\n    memmove(buf, buf + start, len - start);\n    return len - start;\n}', '`%.*s` prints a given number of characters.',
             [pattern('frame', r'memmove', 'Keep the partial tail with memmove.')]),
        walk('Feed two "recv" chunks that split a message and print what is left', '', '', MAIN('char buf[64];\nsize_t len = 0;\nconst char *chunks[] = {"PING\\nLAP 5", "8\\nLA"};\nfor (int c = 0; c < 2; c++) {\n    size_t n = strlen(chunks[c]);\n    memcpy(buf + len, chunks[c], n);\n    len = take_lines(buf, len + n);\n}\nprintf("partial kept: %.*s\\n", (int)len, buf);'), '',
             [out('frames', 'msg: PING\nmsg: LAP 58\npartial kept: LA')]),
    ], start=head('stdio.h', 'string.h')),
    assignment('Port bytes', '''
        Print the network-order bytes of port 443 as two hex bytes: `01 BB`.
    ''', ['Prints `01 BB`'],
        prog(MAIN('uint16_t port = 443;\nprintf("%02X %02X\\n", (unsigned)(port >> 8), (unsigned)(port & 0xFF));'), ('stdint.h', 'stdio.h')), ['c.sockets'],
        [out('Prints `01 BB`', '01 BB')], ['High byte first.']),
], [('How do protocols find message boundaries in TCP?', 'Framing: length prefixes or delimiters.')])

lesson(2, 'Wire protocols', 15, ['c.protocols'], [
    teach('Length-prefixed binary messages', '''
        A compact binary protocol for telemetry:

        ```text
        [type:1][length:2 BE][payload:length]
        ```

        Writers encode with shifts; readers check that enough bytes have arrived before decoding, and **validate the length** before trusting it (a huge length from an attacker must not cause a huge allocation or an overflow).
    '''),
    cread('Encode a message', [
        line('uint8_t buf[16];', ''),
        line('size_t n = encode(buf, 0x02, (const uint8_t *)"58", 2);', ''),
        line('for (size_t i = 0; i < n; i++) printf("%02X ", buf[i]);', ''),
        line('printf("\\n");', '', ('What prints?', ['`02 00 02 35 38`', '`02 02 00 35 38`'], 0, 'Type, big-endian length, then the bytes of "58".')),
    ], output='02 00 02 35 38', inc=('stdint.h', 'stdio.h', 'string.h'),
       pre=[line('size_t encode(uint8_t *out, uint8_t type, const uint8_t *p, uint16_t len) { out[0] = type; out[1] = (uint8_t)(len >> 8); out[2] = (uint8_t)len; memcpy(out + 3, p, len); return 3u + len; }', '')]),
    teach('Defensive decoding', '''
        ```c
        if (avail < 3) return NEED_MORE;
        uint16_t len = (uint16_t)(buf[1] << 8 | buf[2]);
        if (len > MAX_PAYLOAD) return BAD_MESSAGE;
        if (avail < 3u + len) return NEED_MORE;
        ```

        Every bounds check is a potential security hole if missing.
    '''),
    cread('Need more bytes', [
        line('uint8_t partial[] = {0x02, 0x00, 0x05, 0x41};', 'Says 5 payload bytes, only 1 arrived.'),
        line('size_t avail = sizeof partial;', ''),
        line('uint16_t len = (uint16_t)(partial[1] << 8 | partial[2]);', ''),
        line('printf("%s\\n", avail < 3u + len ? "need more" : "complete");', '', ('What prints?', ['`need more`', '`complete`'], 0, '')),
    ], output='need more', inc=('stdint.h', 'stdio.h')),
    quiz(
        ('Why validate the length field?', ['Attackers can send huge or false lengths', 'Style'], 0, ''),
        ('What if fewer bytes than the length have arrived?', ['Wait for more data', 'Decode anyway'], 0, ''),
    ),
    typealong('Telemetry decoder', '''
        ```
        type 1 rpm 7200
        type 2 note 'pit'
        rejected: length 900 too large
        ```
    ''', ['c.protocols', 'c.endian', 'c.out-params'], [
        walk('Write `int decode(const uint8_t *b, size_t avail, uint8_t *type, const uint8_t **payload, uint16_t *len)` returning 0 ok, 1 need more, -1 bad (max payload 64)', '', '', '#define MAX_PAYLOAD 64\n\nint decode(const uint8_t *b, size_t avail, uint8_t *type, const uint8_t **payload, uint16_t *len) {\n    if (avail < 3) return 1;\n    *len = (uint16_t)(b[1] << 8 | b[2]);\n    if (*len > MAX_PAYLOAD) return -1;\n    if (avail < 3u + *len) return 1;\n    *type = b[0];\n    *payload = b + 3;\n    return 0;\n}', '',
             [pattern('max', r'MAX_PAYLOAD', 'Reject oversized lengths.')]),
        walk('Decode an rpm message (4-byte BE), a text note, and a malicious length', '', '', MAIN('uint8_t m1[] = {0x01, 0x00, 0x04, 0x00, 0x00, 0x1C, 0x20};\nuint8_t m2[] = {0x02, 0x00, 0x03, \'p\', \'i\', \'t\'};\nuint8_t m3[] = {0x02, 0x03, 0x84};\nconst uint8_t *msgs[] = {m1, m2, m3};\nsize_t sizes[] = {sizeof m1, sizeof m2, sizeof m3};\nfor (int i = 0; i < 3; i++) {\n    uint8_t type;\n    const uint8_t *p;\n    uint16_t len;\n    int rc = decode(msgs[i], sizes[i], &type, &p, &len);\n    if (rc == -1) printf("rejected: length %u too large\\n", (unsigned)(msgs[i][1] << 8 | msgs[i][2]));\n    else if (rc == 0 && type == 1) printf("type 1 rpm %u\\n", (unsigned)((uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 | (uint32_t)p[2] << 8 | p[3]));\n    else if (rc == 0) printf("type 2 note \'%.*s\'\\n", (int)len, (const char *)p);\n}'), '',
             [out('decode', "type 1 rpm 7200\ntype 2 note 'pit'\nrejected: length 900 too large")]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('Encode a note', '''
        Encode type 2 with payload `"box"` into `[type][len BE 2 bytes][payload]` and print the bytes in hex separated by spaces: `02 00 03 62 6F 78`.
    ''', ['Prints `02 00 03 62 6F 78`'],
        prog(MAIN('const char *note = "box";\nuint16_t len = (uint16_t)strlen(note);\nuint8_t buf[16];\nbuf[0] = 2;\nbuf[1] = (uint8_t)(len >> 8);\nbuf[2] = (uint8_t)len;\nmemcpy(buf + 3, note, len);\nfor (size_t i = 0; i < 3u + len; i++) printf(i ? " %02X" : "%02X", buf[i]);\nprintf("\\n");'), ('stdint.h', 'stdio.h', 'string.h')), ['c.protocols'],
        [out('Prints `02 00 03 62 6F 78`', '02 00 03 62 6F 78')], ['b=62, o=6F, x=78.']),
], [('What is a length-prefixed message?', 'A message that starts with its payload length so the reader knows where it ends.')])

lesson(3, 'Checksums', 12, ['c.checksums'], [
    teach('Detecting corruption', '''
        Noise on a CAN bus or serial link flips bits. Add a **checksum** the receiver recomputes:

        - Simple sum / XOR: cheap, weak.
        - **CRC** (CRC-8, CRC-16, CRC-32): catches burst errors; used by Ethernet, zip, PNG, CAN.
        - Cryptographic hashes/HMACs: detect deliberate tampering (use a vetted library).
    '''),
    cread('XOR checksum', [
        line('uint8_t data[] = {0x10, 0x20, 0x30};', ''),
        line('uint8_t x = 0;', ''),
        line('for (size_t i = 0; i < 3; i++) x ^= data[i];', ''),
        line('printf("%02X\\n", x);', '', ('What prints?', ['`00`', '`60`'], 0, '0x10 ^ 0x20 = 0x30; 0x30 ^ 0x30 = 0.')),
    ], output='00', inc=('stdint.h', 'stdio.h')),
    teach('CRC-32', '''
        The common bitwise CRC-32 (polynomial 0xEDB88320, reflected) is a short loop; tables make it faster. `crc32("123456789") == 0xCBF43926` is the standard test vector.
    '''),
    cread('CRC-32 test vector', [
        line('const char *s = "123456789";', ''),
        line('printf("%08X\\n", crc32((const uint8_t *)s, strlen(s)));', '', ('What prints?', ['`CBF43926`', '`00000000`'], 0, '')),
    ], output='CBF43926', inc=('stdint.h', 'stdio.h', 'string.h'),
       pre=[line('uint32_t crc32(const uint8_t *p, size_t n) { uint32_t c = 0xFFFFFFFFu; for (size_t i = 0; i < n; i++) { c ^= p[i]; for (int k = 0; k < 8; k++) c = (c >> 1) ^ (0xEDB88320u & (0u - (c & 1u))); } return ~c; }', '')]),
    quiz(
        ('Can a checksum stop a deliberate attacker?', ['No: use an HMAC or signature', 'Yes'], 0, ''),
        ('Which is stronger for random corruption?', ['CRC', 'A simple XOR'], 0, ''),
    ),
    typealong('Verified frames', '''
        ```
        frame ok
        corrupted frame rejected
        ```
    ''', ['c.checksums', 'c.protocols'], [
        walk('Write `uint8_t sum8(const uint8_t *p, size_t n)` (two\'s-complement sum so the frame sums to 0)', '', '', 'uint8_t sum8(const uint8_t *p, size_t n) {\n    uint8_t s = 0;\n    for (size_t i = 0; i < n; i++) s = (uint8_t)(s + p[i]);\n    return (uint8_t)(0u - s);\n}', 'Appending this byte makes the whole frame sum to zero.',
             [pattern('sum', r'uint8_t\s+sum8', 'Write sum8.')]),
        walk('Build a 4-byte frame plus checksum, verify it, flip a bit, verify again', '', '', MAIN('uint8_t f[5] = {0x01, 0x1C, 0x20, 0x04, 0};\nf[4] = sum8(f, 4);\nuint8_t total = 0;\nfor (int i = 0; i < 5; i++) total = (uint8_t)(total + f[i]);\nprintf("%s\\n", total == 0 ? "frame ok" : "frame bad");\nf[2] ^= 0x01;\ntotal = 0;\nfor (int i = 0; i < 5; i++) total = (uint8_t)(total + f[i]);\nprintf("%s\\n", total == 0 ? "frame ok" : "corrupted frame rejected");'), '',
             [out('sum', 'frame ok\ncorrupted frame rejected')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('XOR of a string', '''
        Compute the XOR of all bytes of `"RX7"` and print it in hex with `%02X`.
    ''', ['Prints `3D`'],
        prog(MAIN('const char *s = "RX7";\nunsigned x = 0;\nfor (size_t i = 0; s[i]; i++) x ^= (unsigned char)s[i];\nprintf("%02X\\n", x);')), ['c.checksums'],
        [out('Prints `3D`', '3D')], ["'R' ^ 'X' ^ '7'."]),
], [('What does a CRC detect?', 'Accidental corruption of data in transit or storage.')])
