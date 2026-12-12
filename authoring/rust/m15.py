# Rust Module 15: systems programming.
MOD[0] = 'rs-m15'

CONCEPTS.update({
    'rs.bits': 'bit manipulation and fixed-width integers',
    'rs.fs': 'files with std::fs and std::io',
    'rs.bytes': 'binary data and byte order',
})

lesson(1, 'Bits', 12, ['rs.bits'], [
    teach('Packing data into bits', '''
        Operators: `&`, `|`, `^`, `!` (bitwise not), `<<`, `>>`. Fixed widths: `u8`, `u16`, `u32`, `u64`.

        ```rust
        let mut flags: u8 = 0;
        flags |= 1 << 3;                 // set bit 3
        let on = flags & (1 << 3) != 0;
        flags &= !(1 << 3);              // clear
        ```

        Overflow is checked in debug builds; use `wrapping_add`, `checked_add` or `saturating_add` to choose behaviour explicitly. `count_ones()`, `leading_zeros()`, `rotate_left()` are built in.
    '''),
    rread('Flags', [
        line('let mut status: u8 = 0;', ''),
        line('status |= 1 << 0;', ''),
        line('status |= 1 << 3;', ''),
        line('println!("{} {:08b} {}", status, status, status.count_ones());', '`{:08b}` prints 8 binary digits.', ('What prints?', ['`9 00001001 2`', '`8 00001000 1`'], 0, '')),
    ], output='9 00001001 2'),
    teach('Explicit overflow', '''
        `200u8.checked_add(100)` is `None`; `saturating_add` clamps to 255; `wrapping_add` wraps to 44. No silent surprises.
    '''),
    rread('Overflow choices', [
        line('let x: u8 = 200;', ''),
        line('println!("{:?} {} {}", x.checked_add(100), x.saturating_add(100), x.wrapping_add(100));', '', ('What prints?', ['`None 255 44`', '`300 255 44`'], 0, '')),
    ], output='None 255 44'),
    quiz(
        ('Clear bit n?', ['`x &= !(1 << n)`', '`x &= ~(1 << n)`'], 0, 'Rust uses ! for bitwise not.'),
        ('`255u8.saturating_add(1)`?', ['255', '0'], 0, ''),
    ),
    typealong('CAN frame decoder', '''
        ```
        rpm 6500, gear 3, brake true
        ```
    ''', ['rs.bits'], [
        walk('Write `fn decode(f: u32) -> (u32, u32, bool)` (rpm bits 0-15, gear 16-19, brake bit 20)', '', '', 'fn decode(f: u32) -> (u32, u32, bool) {\n    (f & 0xFFFF, (f >> 16) & 0xF, (f >> 20) & 1 == 1)\n}', '',
             [pattern('dec', r'\(\s*f\s*>>\s*16\s*\)\s*&\s*0xF', 'Shift and mask the gear.')]),
        walk('Build a frame with `|` and `<<`, decode and print', '', '', RMAIN('let frame: u32 = 6500 | (3 << 16) | (1 << 20);\nlet (rpm, gear, brake) = decode(frame);\nprintln!("rpm {rpm}, gear {gear}, brake {brake}");'), '',
             [out('can', 'rpm 6500, gear 3, brake true')]),
    ]),
    assignment('Count bits', '''
        Print `0xF0F0u32.count_ones()` and `0x0Fu8.leading_zeros()` on one line separated by a space.
    ''', ['Prints `8 4`'],
        rprog('', 'println!("{} {}", 0xF0F0u32.count_ones(), 0x0Fu8.leading_zeros());'), ['rs.bits'],
        [out('Prints `8 4`', '8 4')], ['Built-in methods.']),
], [('How does Rust make overflow explicit?', 'checked_/saturating_/wrapping_ methods, and panics in debug builds.')])

lesson(2, 'Files', 15, ['rs.fs'], [
    teach('std::fs', '''
        ```rust
        use std::fs;
        fs::write("laps.txt", "58\\n61\\n57\\n")?;
        let text = fs::read_to_string("laps.txt")?;
        for line in text.lines() { ... }
        ```

        File operations return `io::Result`, so `main` can return `Result<(), Box<dyn std::error::Error>>` and use `?`. For big files, `BufReader::new(File::open(p)?).lines()` streams line by line.
    '''),
    rread('Write and read', [
        line('fs::write("laps.txt", "58\\n61\\n57\\n").unwrap();', ''),
        line('let total: u32 = fs::read_to_string("laps.txt").unwrap().lines().map(|l| l.parse::<u32>().unwrap()).sum();', ''),
        line('println!("{total}");', '', ('What prints?', ['`176`', '`586157`'], 0, '')),
    ], output='176', uses=('std::fs',)),
    teach('main returning Result', '''
        ```rust
        fn main() -> Result<(), Box<dyn std::error::Error>> {
            let text = fs::read_to_string("config.toml")?;
            Ok(())
        }
        ```

        Any error type converts into `Box<dyn Error>`, so `?` works on IO and parse errors alike.
    '''),
    read('BufReader (reference)', [
        line('let file = File::open("huge.csv")?;', ''),
        line('for line in BufReader::new(file).lines() {', 'Streams lines without loading the whole file.'),
        line('    let line = line?;', ''),
        line('}', ''),
    ], intro='Read along.'),
    quiz(
        ('Read a whole file into a String?', ['`fs::read_to_string(path)`', '`fs::open(path)`'], 0, ''),
        ('Why return Result from main?', ['To use ? on IO errors', 'Speed'], 0, ''),
    ),
    typealong('Session file', '''
        ```
        saved 3 laps
        best 57
        ```
    ''', ['rs.fs', 'rs.result', 'rs.iterators'], [
        walk('Write `fn save(path: &str, laps: &[u32]) -> std::io::Result<()>` writing one lap per line', '', '', 'fn save(path: &str, laps: &[u32]) -> std::io::Result<()> {\n    let text: String = laps.iter().map(|t| format!("{t}\\n")).collect();\n    fs::write(path, text)\n}', '',
             [pattern('save', r'->\s*std::io::Result\s*<\s*\(\s*\)\s*>', 'Return io::Result<()>.')]),
        walk('`main` returns `Result<(), Box<dyn std::error::Error>>`: save, read back with `?`, print count and best', '', '', 'fn main() -> Result<(), Box<dyn std::error::Error>> {\n    save("session.txt", &[58, 61, 57])?;\n    let text = fs::read_to_string("session.txt")?;\n    let laps: Vec<u32> = text.lines().map(|l| l.parse()).collect::<Result<_, _>>()?;\n    println!("saved {} laps", laps.len());\n    println!("best {}", laps.iter().min().unwrap());\n    Ok(())\n}', '`collect::<Result<_, _>>()` stops at the first parse error.',
             [out('file', 'saved 3 laps\nbest 57')]),
    ], start=rstart('std::fs')),
    assignment('Line counter', '''
        In `main() -> std::io::Result<()>`, write `"a\\nb\\nc\\n"` to `notes.txt`, read it back, and print `3 lines`.
    ''', ['Prints `3 lines`'],
        rstart('std::fs') + '\nfn main() -> std::io::Result<()> {\n    fs::write("notes.txt", "a\\nb\\nc\\n")?;\n    let n = fs::read_to_string("notes.txt")?.lines().count();\n    println!("{n} lines");\n    Ok(())\n}',
        ['rs.fs'], [out('Prints `3 lines`', '3 lines')], ['`?` on both calls.']),
], [('How do you use ? in main?', 'Make main return a Result.')])

lesson(3, 'Binary data', 15, ['rs.bytes'], [
    teach('Bytes and byte order', '''
        Numbers convert to and from bytes explicitly, choosing the byte order:

        ```rust
        let b = 6500u32.to_le_bytes();        // [100, 25, 0, 0]
        let n = u32::from_le_bytes(b);
        let net = 6500u32.to_be_bytes();      // network order
        ```

        This is how binary log formats, game saves and network protocols are written: field by field, with a fixed byte order, no padding surprises.
    '''),
    rread('Byte order', [
        line('let x: u32 = 0x11223344;', ''),
        line('println!("{:x?} {:x?}", x.to_le_bytes(), x.to_be_bytes());', '`{:x?}` debug-prints in hex.', ('What prints?', ['`[44, 33, 22, 11] [11, 22, 33, 44]`', 'The reverse'], 0, '')),
    ], output='[44, 33, 22, 11] [11, 22, 33, 44]'),
    teach('Writing records', '''
        Build a `Vec<u8>`, `extend_from_slice(&value.to_le_bytes())` for each field, then `fs::write`. Read back with `chunks_exact(record_size)` and `from_le_bytes(chunk[0..4].try_into().unwrap())`.
    '''),
    rread('Round trip', [
        line('let mut buf = Vec::new();', ''),
        line('for rpm in [4000u32, 9000] { buf.extend_from_slice(&rpm.to_le_bytes()); }', ''),
        line('let back: Vec<u32> = buf.chunks_exact(4).map(|c| u32::from_le_bytes(c.try_into().unwrap())).collect();', ''),
        line('println!("{} bytes {:?}", buf.len(), back);', '', ('What prints?', ['`8 bytes [4000, 9000]`', '`2 bytes [4000, 9000]`'], 0, '')),
    ], output='8 bytes [4000, 9000]'),
    quiz(
        ('What does to_le_bytes do?', ['Converts to little-endian bytes', 'Lowercases'], 0, ''),
        ('Network byte order is...', ['big-endian', 'little-endian'], 0, ''),
    ),
    typealong('Binary telemetry log', '''
        ```
        wrote 3 samples (24 bytes)
        read back: 4000@80 6500@120 9000@180
        ```
    ''', ['rs.bytes', 'rs.fs', 'rs.structs'], [
        walk('Write `struct Sample { rpm: u32, speed: u32 }` with `to_bytes(&self) -> [u8; 8]` and `from_bytes(b: &[u8]) -> Sample` (little-endian)', '', '',
             'struct Sample {\n    rpm: u32,\n    speed: u32,\n}\n\nimpl Sample {\n    fn to_bytes(&self) -> [u8; 8] {\n        let mut b = [0u8; 8];\n        b[0..4].copy_from_slice(&self.rpm.to_le_bytes());\n        b[4..8].copy_from_slice(&self.speed.to_le_bytes());\n        b\n    }\n\n    fn from_bytes(b: &[u8]) -> Sample {\n        Sample {\n            rpm: u32::from_le_bytes(b[0..4].try_into().unwrap()),\n            speed: u32::from_le_bytes(b[4..8].try_into().unwrap()),\n        }\n    }\n}', '',
             [pattern('bytes', r'to_le_bytes[\s\S]*from_le_bytes', 'Use to_le_bytes and from_le_bytes.')]),
        walk('Write three samples to `log.bin`, read and decode them', '', '', RMAIN('let samples = [Sample { rpm: 4000, speed: 80 }, Sample { rpm: 6500, speed: 120 }, Sample { rpm: 9000, speed: 180 }];\nlet mut buf = Vec::new();\nfor s in &samples {\n    buf.extend_from_slice(&s.to_bytes());\n}\nfs::write("log.bin", &buf).unwrap();\nprintln!("wrote {} samples ({} bytes)", samples.len(), buf.len());\nlet data = fs::read("log.bin").unwrap();\nlet back: Vec<String> = data.chunks_exact(8).map(Sample::from_bytes).map(|s| format!("{}@{}", s.rpm, s.speed)).collect();\nprintln!("read back: {}", back.join(" "));'), '',
             [out('bin', 'wrote 3 samples (24 bytes)\nread back: 4000@80 6500@120 9000@180')]),
    ], start=rstart('std::fs')),
    assignment('Big-endian', '''
        Print `0x11223344u32.to_be_bytes()` with `{:x?}` and then `u32::from_be_bytes([0x00, 0x00, 0x19, 0x64])`.
    ''', ['Prints `[11, 22, 33, 44]` then `6500`'],
        rprog('', 'println!("{:x?}", 0x11223344u32.to_be_bytes());\nprintln!("{}", u32::from_be_bytes([0x00, 0x00, 0x19, 0x64]));'), ['rs.bytes'],
        [out('Prints `[11, 22, 33, 44]` then `6500`', '[11, 22, 33, 44]\n6500')], ['0x1964 = 6500.']),
], [('Why serialise fields explicitly?', 'To control byte order and layout across machines.')])
