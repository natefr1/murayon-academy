# C Module 15: embedded systems.
MOD[0] = 'c-m15'

CONCEPTS.update({
    'c.registers': 'memory-mapped registers and volatile',
    'c.fixed-point': 'fixed-point arithmetic',
    'c.ring-buffer': 'ring buffers and ISR-safe design',
})

lesson(1, 'Registers and volatile', 15, ['c.registers'], [
    teach('Talking to hardware', '''
        On a microcontroller (an ECU, a dash display), peripherals appear as **memory-mapped registers** at fixed addresses:

        ```c
        #define GPIOA_ODR (*(volatile uint32_t *)0x48000014u)
        GPIOA_ODR |= 1u << 5;          // turn on the LED on pin 5
        ```

        `volatile` tells the compiler every read/write really happens (the hardware may change the value or react to writes), so it must not cache or remove them. Here we simulate registers with a variable.
    '''),
    cread('Simulated register', [
        line('volatile uint32_t ODR = 0;', 'Stands in for a hardware register.'),
        line('ODR |= 1u << 5;', 'LED on.'),
        line('ODR |= 1u << 7;', 'Buzzer on.'),
        line('ODR &= ~(1u << 5);', 'LED off.'),
        line('printf("0x%02X\\n", (unsigned)ODR);', '', ('What prints?', ['`0x80`', '`0xA0`'], 0, '')),
    ], output='0x80', inc=('stdint.h', 'stdio.h')),
    teach('Read-modify-write', '''
        `REG |= mask` reads, modifies and writes. If an interrupt changes the register in between, updates can be lost; many chips offer separate SET/CLEAR registers to avoid this.
    '''),
    cread('Register struct', [
        line('Uart u = {0};', ''),
        line('u.CR |= UART_ENABLE | UART_TX;', ''),
        line('printf("%u %u\\n", (unsigned)u.CR, (unsigned)((u.CR & UART_TX) != 0));', '', ('What prints?', ['`5 1`', '`3 1`'], 0, '')),
    ], output='5 1', inc=('stdint.h', 'stdio.h'),
       pre=[line('typedef struct { volatile uint32_t CR, SR, DR; } Uart;', 'Registers laid out as a struct (as vendor headers do).'), line('enum { UART_ENABLE = 1u << 0, UART_TX = 1u << 2 };', '')]),
    quiz(
        ('What does volatile tell the compiler?', ['Every access must really happen', 'The variable is thread-safe'], 0, ''),
        ('How are peripherals accessed on microcontrollers?', ['Through memory-mapped registers', 'Through files'], 0, ''),
    ),
    typealong('Dash warning lights', '''
        ```
        lights 0x05: oil on, temp off, check on
        lights 0x04: oil off, temp off, check on
        ```
    ''', ['c.registers', 'c.bitops'], [
        walk('Define masks OIL (bit 0), TEMP (bit 1), CHECK (bit 2) and `void report(uint8_t r)`', '', '', 'enum { OIL = 1u << 0, TEMP = 1u << 1, CHECK = 1u << 2 };\n\nvoid report(uint8_t r) {\n    printf("lights 0x%02X: oil %s, temp %s, check %s\\n", r, r & OIL ? "on" : "off", r & TEMP ? "on" : "off", r & CHECK ? "on" : "off");\n}', '',
             [pattern('masks', r'CHECK\s*=\s*1u\s*<<\s*2', 'Define the masks.')]),
        walk('Use a `volatile uint8_t` register: set OIL and CHECK, report; clear OIL, report', '', '', MAIN('volatile uint8_t dash = 0;\ndash |= OIL | CHECK;\nreport(dash);\ndash &= (uint8_t)~OIL;\nreport(dash);'), '',
             [out('dash', 'lights 0x05: oil on, temp off, check on\nlights 0x04: oil off, temp off, check on')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('Toggle a pin', '''
        Using `volatile uint8_t port = 0;`, toggle bit 3 three times with `^=` and print the final value in hex (`0x08`).
    ''', ['Prints `0x08`'],
        prog(MAIN('volatile uint8_t port = 0;\nfor (int i = 0; i < 3; i++) port ^= (uint8_t)(1u << 3);\nprintf("0x%02X\\n", (unsigned)port);'), ('stdint.h', 'stdio.h')), ['c.registers'],
        [out('Prints `0x08`', '0x08')], ['An odd number of toggles.']),
], [('Why must hardware registers be volatile?', 'So the compiler never caches or removes their reads and writes.')])

lesson(2, 'Fixed-point maths', 15, ['c.fixed-point'], [
    teach('Fractions without floats', '''
        Many microcontrollers have no FPU (or it's slow). **Fixed-point** stores a scaled integer: Q16.16 means value × 65536.

        ```c
        typedef int32_t q16;
        #define Q16(x) ((q16)((x) * 65536.0))
        q16 mul(q16 a, q16 b) { return (q16)(((int64_t)a * b) >> 16); }
        ```

        Multiply in a wider type, then shift back. Precision is fixed: 1/65536 here. Even simpler: store milli-units (1.234 bar = 1234).
    '''),
    cread('Q16.16 multiply', [
        line('q16 boost = Q16(1.5), gain = Q16(2.25);', ''),
        line('q16 r = mul(boost, gain);', ''),
        line('printf("%.4f\\n", r / 65536.0);', 'Convert back only for display.', ('What prints?', ['`3.3750`', '`3.0000`'], 0, '')),
    ], output='3.3750', inc=('stdint.h', 'stdio.h'),
       pre=[line('typedef int32_t q16;', ''), line('#define Q16(x) ((q16)((x) * 65536.0))', ''), line('q16 mul(q16 a, q16 b) { return (q16)(((int64_t)a * b) >> 16); }', '')]),
    teach('Milli-units', '''
        Sensors often report integers already: 1234 mbar, 905 = 90.5 °C. Keep integer units through the pipeline and format at the end with `/ 1000` and `% 1000`.
    '''),
    cread('Milli-bar to text', [
        line('int32_t mbar = 1234;', ''),
        line('printf("%d.%03d bar\\n", mbar / 1000, mbar % 1000);', '', ('What prints?', ['`1.234 bar`', '`1234 bar`'], 0, '')),
    ], output='1.234 bar', inc=('stdint.h', 'stdio.h')),
    quiz(
        ('Why multiply fixed-point values in a wider type?', ['To avoid overflow before shifting back', 'Speed'], 0, ''),
        ('Q16.16 value 1.0 is stored as...', ['65536', '1'], 0, ''),
    ),
    typealong('Boost controller step', '''
        ```
        target 1.200 bar, actual 0.950 bar, duty +25.0%
        ```
    ''', ['c.fixed-point', 'c.types'], [
        walk('Write `int32_t pduty(int32_t target_mbar, int32_t actual_mbar, int32_t kp_permille)` returning the duty change in tenths of a percent: `(target - actual) * kp / 1000`', 'All integer maths: mbar × gain in ‰.', '', 'int32_t pduty(int32_t target_mbar, int32_t actual_mbar, int32_t kp_permille) {\n    return (target_mbar - actual_mbar) * kp_permille / 1000;\n}', '',
             [pattern('p', r'int32_t\s+pduty', 'Write pduty.')]),
        walk('Compute for target 1200, actual 950, kp 1000 and print with milli/tenth formatting', '', '', MAIN('int32_t target = 1200, actual = 950;\nint32_t d = pduty(target, actual, 1000);\nprintf("target %d.%03d bar, actual %d.%03d bar, duty +%d.%d%%\\n", target / 1000, target % 1000, actual / 1000, actual % 1000, d / 10, d % 10);'), '`%%` prints a percent sign.',
             [out('pid', 'target 1.200 bar, actual 0.950 bar, duty +25.0%')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('Celsius tenths', '''
        A sensor reports `int16_t raw = 905` (tenths of °C). Print `90.5 C` using integer division and modulo only.
    ''', ['Prints `90.5 C`'],
        prog(MAIN('int16_t raw = 905;\nprintf("%d.%d C\\n", raw / 10, raw % 10);'), ('stdint.h', 'stdio.h')), ['c.fixed-point'],
        [out('Prints `90.5 C`', '90.5 C')], ['/ 10 and % 10.']),
], [('What is fixed-point arithmetic?', 'Representing fractions as scaled integers.')])

lesson(3, 'Ring buffers', 15, ['c.ring-buffer'], [
    teach('The embedded data structure', '''
        A **ring buffer** (circular queue) has a fixed array and two indexes: an interrupt handler writes at `head`, the main loop reads at `tail`. No malloc, constant memory, O(1) operations: perfect for UART bytes or sensor samples.

        ```c
        #define N 8                     // power of two: wrap with & (N - 1)
        buf[head & (N - 1)] = byte; head++;
        ```

        With one producer and one consumer each touching only its own index, it can even be lock-free.
    '''),
    cread('Wrap-around', [
        line('unsigned head = 0;', ''),
        line('int buf[4] = {0};', ''),
        line('for (int x = 1; x <= 6; x++) buf[head++ & 3] = x;', 'Indexes 0,1,2,3,0,1.'),
        line('printf("%d %d %d %d\\n", buf[0], buf[1], buf[2], buf[3]);', '', ('What prints?', ['`5 6 3 4`', '`1 2 3 4`'], 0, '')),
    ], output='5 6 3 4'),
    teach('Full vs empty', '''
        Using free-running counters: `count = head - tail`. Empty when 0, full when `N`. Unsigned subtraction handles wrap-around of the counters themselves.
    '''),
    read('ISR producer (reference)', [
        line('void USART1_IRQHandler(void) {', 'Runs when a byte arrives.'),
        line('    uint8_t b = USART1->DR;', ''),
        line('    if (rx_head - rx_tail < N) rx_buf[rx_head++ & (N - 1)] = b;', 'Drop bytes if full.'),
        line('}', ''),
    ], intro='Read along.'),
    quiz(
        ('Why size ring buffers as a power of two?', ['Wrap with a cheap & mask', 'Required by C'], 0, ''),
        ('Main advantage in embedded code?', ['Fixed memory and O(1) without malloc', 'Unlimited size'], 0, ''),
    ),
    typealong('UART receive buffer', '''
        ```
        pushed 10, dropped 2
        read: ABCDEFGH
        ```
    ''', ['c.ring-buffer', 'c.structs'], [
        walk('Write `typedef struct { uint8_t buf[8]; unsigned head, tail; } Ring;` with `int ring_push(Ring *r, uint8_t b)` (0 if full) and `int ring_pop(Ring *r, uint8_t *out)`', '', '', '#define RN 8u\n\ntypedef struct {\n    uint8_t buf[RN];\n    unsigned head, tail;\n} Ring;\n\nint ring_push(Ring *r, uint8_t b) {\n    if (r->head - r->tail == RN) return 0;\n    r->buf[r->head++ & (RN - 1)] = b;\n    return 1;\n}\n\nint ring_pop(Ring *r, uint8_t *out) {\n    if (r->head == r->tail) return 0;\n    *out = r->buf[r->tail++ & (RN - 1)];\n    return 1;\n}', '',
             [pattern('ring', r'int\s+ring_push[\s\S]*int\s+ring_pop', 'Write push and pop.')]),
        walk('Push "ABCDEFGHIJ" (two are dropped), then pop everything', '', '', MAIN('Ring r = {0};\nconst char *msg = "ABCDEFGHIJ";\nint pushed = 0, dropped = 0;\nfor (size_t i = 0; msg[i]; i++) {\n    pushed++;\n    if (!ring_push(&r, (uint8_t)msg[i])) dropped++;\n}\nprintf("pushed %d, dropped %d\\nread: ", pushed, dropped);\nuint8_t b;\nwhile (ring_pop(&r, &b)) putchar(b);\nputchar(\'\\n\');'), '',
             [out('ring', 'pushed 10, dropped 2\nread: ABCDEFGH')]),
    ], start=head('stdint.h', 'stdio.h')),
    assignment('Moving average', '''
        Keep the last 4 readings in a ring (`int win[4]`, index `n++ & 3`) and print the average after each of `{10, 20, 30, 40, 50}` once at least 4 are in: `25` then `35`.
    ''', ['Prints `25` then `35`'],
        prog(MAIN('int win[4] = {0};\nunsigned n = 0;\nint readings[] = {10, 20, 30, 40, 50};\nfor (int i = 0; i < 5; i++) {\n    win[n++ & 3] = readings[i];\n    if (n >= 4) printf("%d\\n", (win[0] + win[1] + win[2] + win[3]) / 4);\n}')), ['c.ring-buffer'],
        [out('Prints `25` then `35`', '25\n35')], ['Average once n >= 4.']),
], [('What is a ring buffer?', 'A fixed-size circular queue with wrapping head and tail indexes.')])
