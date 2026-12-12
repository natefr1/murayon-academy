# Rust Module 6: data modelling.
MOD[0] = 'rs-m06'

CONCEPTS.update({
    'rs.structs': 'structs, impl and methods',
    'rs.enums': 'enums with data',
    'rs.derive': 'derive: Debug, Clone, PartialEq',
})

lesson(1, 'Structs and methods', 15, ['rs.structs'], [
    teach('Data plus behaviour', '''
        ```rust
        struct Car {
            model: String,
            hp: u32,
        }
        impl Car {
            fn new(model: &str, hp: u32) -> Self {      // associated function (constructor)
                Car { model: model.to_string(), hp }
            }
            fn describe(&self) -> String {              // method: borrows self
                format!("{} ({} hp)", self.model, self.hp)
            }
            fn tune(&mut self, gain: u32) { self.hp += gain; }
        }
        ```

        `Car::new(...)` calls an associated function; `car.describe()` a method.
    '''),
    rread('Methods', [
        line('let mut c = Car::new("RX-7", 255);', ''),
        line('c.tune(50);', ''),
        line('println!("{}", c.describe());', '', ('What prints?', ['`RX-7 (305 hp)`', '`RX-7 (255 hp)`'], 0, '')),
    ], output='RX-7 (305 hp)',
       pre=[line('struct Car { model: String, hp: u32 }', ''),
            line('impl Car {', ''),
            line('    fn new(model: &str, hp: u32) -> Self { Car { model: model.to_string(), hp } }', ''),
            line('    fn describe(&self) -> String { format!("{} ({} hp)", self.model, self.hp) }', ''),
            line('    fn tune(&mut self, gain: u32) { self.hp += gain; }', '`&mut self` can change fields.'),
            line('}', '')]),
    teach('self, &self, &mut self', '''
        - `&self`: read.
        - `&mut self`: modify.
        - `self`: consume (the struct is moved in).

        Fields are private to the module by default; add `pub` to expose them (Module 10).
    '''),
    rread('Tuple structs', [
        line('let p = Psi(14.7);', ''),
        line('println!("{} bar", (p.0 / 14.5 * 100.0).round() / 100.0);', '`.0` is the first field.', ('What prints?', ['`1.01 bar`', '`14.7 bar`'], 0, '')),
    ], output='1.01 bar', pre=[line('struct Psi(f64);', 'A tuple struct: a named wrapper type.')]),
    quiz(
        ('Method that modifies the struct takes...', ['`&mut self`', '`&self`'], 0, ''),
        ('`Car::new(...)` is...', ['an associated function', 'a method'], 0, ''),
    ),
    typealong('Fuel tank', '''
        ```
        level 45 / 60
        level 60 / 60
        level 52 / 60
        ```
    ''', ['rs.structs', 'rs.fns'], [
        walk('Write `struct FuelTank { capacity: f64, level: f64 }` with `new`, `fill`, `burn` (clamped) and `show`', '', '',
             'struct FuelTank {\n    capacity: f64,\n    level: f64,\n}\n\nimpl FuelTank {\n    fn new(capacity: f64) -> Self {\n        FuelTank { capacity, level: 0.0 }\n    }\n\n    fn fill(&mut self, l: f64) {\n        self.level = (self.level + l).min(self.capacity);\n    }\n\n    fn burn(&mut self, l: f64) {\n        self.level = (self.level - l).max(0.0);\n    }\n\n    fn show(&self) {\n        println!("level {} / {}", self.level, self.capacity);\n    }\n}', '',
             [pattern('impl', r'impl\s+FuelTank', 'Add an impl block.')]),
        walk('Fill 45, show; fill 30, show; burn 8, show', '', '', RMAIN('let mut t = FuelTank::new(60.0);\nt.fill(45.0);\nt.show();\nt.fill(30.0);\nt.show();\nt.burn(8.0);\nt.show();'), '',
             [out('tank', 'level 45 / 60\nlevel 60 / 60\nlevel 52 / 60')]),
    ]),
    assignment('Part struct', '''
        Write `struct Part { name: String, price: u32 }` with `fn new(name: &str, price: u32) -> Self` and `fn label(&self) -> String` returning `NAME: $PRICE`. Print the label for turbo 900.
    ''', ['Prints `turbo: $900`'],
        rprog('struct Part {\n    name: String,\n    price: u32,\n}\n\nimpl Part {\n    fn new(name: &str, price: u32) -> Self {\n        Part { name: name.to_string(), price }\n    }\n\n    fn label(&self) -> String {\n        format!("{}: ${}", self.name, self.price)\n    }\n}', 'println!("{}", Part::new("turbo", 900).label());'), ['rs.structs'],
        [out('Prints `turbo: $900`', 'turbo: $900')], ['format! builds the label.']),
], [('Three kinds of self receivers?', '&self (read), &mut self (modify), self (consume).')])

lesson(2, 'Enums', 15, ['rs.enums'], [
    teach('One of several variants, each with data', '''
        Rust enums are like TypeScript discriminated unions:

        ```rust
        enum Event {
            Paid { amount: u32 },
            Refunded(u32),
            Failed(String),
        }
        fn describe(e: &Event) -> String {
            match e {
                Event::Paid { amount } => format!("paid ${amount}"),
                Event::Refunded(a) => format!("refunded ${a}"),
                Event::Failed(why) => format!("failed: {why}"),
            }
        }
        ```

        `match` must handle every variant; add one later and the compiler finds every match to update.
    '''),
    rread('Matching variants', [
        line('let flags = [Flag::Green, Flag::Yellow { sector: 2 }, Flag::Red];', ''),
        line('for f in &flags { println!("{}", action(f)); }', ''),
    ], output='race\nslow in sector 2\nstop',
       pre=[line('enum Flag { Green, Yellow { sector: u8 }, Red }', ''),
            line('fn action(f: &Flag) -> String { match f { Flag::Green => "race".to_string(), Flag::Yellow { sector } => format!("slow in sector {sector}"), Flag::Red => "stop".to_string() } }', '')]),
    teach('Methods on enums', '''
        Enums get `impl` blocks too: `impl Flag { fn is_safe(&self) -> bool { matches!(self, Flag::Green) } }`. The `matches!` macro is a one-line pattern test.
    '''),
    rread('matches!', [
        line('let t = Tyre::Wet;', ''),
        line('println!("{}", matches!(t, Tyre::Wet | Tyre::Inter));', '', ('What prints?', ['`true`', '`false`'], 0, '')),
    ], output='true', pre=[line('enum Tyre { Soft, Wet, Inter }', '')]),
    quiz(
        ('Can enum variants carry data?', ['Yes', 'No'], 0, ''),
        ('What happens if a match misses a variant?', ['Compile error', 'Run-time panic'], 0, ''),
    ),
    typealong('Payment events', '''
        ```
        paid $24
        refunded $9
        failed: card declined
        ```
    ''', ['rs.enums', 'rs.control', 'rs.string'], [
        walk('Declare `enum Event { Paid { amount: u32 }, Refunded(u32), Failed(String) }`', '', '', 'enum Event {\n    Paid { amount: u32 },\n    Refunded(u32),\n    Failed(String),\n}', '',
             [pattern('enum', r'enum\s+Event', 'Declare the enum.')]),
        walk('Write `fn describe(e: &Event) -> String` with match and print three events', '', '',
             'fn describe(e: &Event) -> String {\n    match e {\n        Event::Paid { amount } => format!("paid ${amount}"),\n        Event::Refunded(a) => format!("refunded ${a}"),\n        Event::Failed(why) => format!("failed: {why}"),\n    }\n}\n\n' + RMAIN('let events = vec![Event::Paid { amount: 24 }, Event::Refunded(9), Event::Failed("card declined".to_string())];\nfor e in &events {\n    println!("{}", describe(e));\n}'), '',
             [out('events', 'paid $24\nrefunded $9\nfailed: card declined')]),
    ]),
    assignment('Readings', '''
        Declare `enum Reading { Temp(i32), Boost(f64) }` and `fn show(r: &Reading) -> String` returning `90C` or `1.2 bar`. Print both.
    ''', ['Prints `90C` then `1.2 bar`'],
        rprog('enum Reading {\n    Temp(i32),\n    Boost(f64),\n}\n\nfn show(r: &Reading) -> String {\n    match r {\n        Reading::Temp(c) => format!("{c}C"),\n        Reading::Boost(b) => format!("{b} bar"),\n    }\n}', 'println!("{}", show(&Reading::Temp(90)));\nprintln!("{}", show(&Reading::Boost(1.2)));'), ['rs.enums'],
        [out('Prints `90C` then `1.2 bar`', '90C\n1.2 bar')], ['Same shape as Event.']),
], [('What makes Rust enums powerful?', 'Variants carry data and match must handle every variant.')])

lesson(3, 'derive', 12, ['rs.derive'], [
    teach('Free behaviour', '''
        `#[derive(...)]` generates common trait implementations:

        ```rust
        #[derive(Debug, Clone, PartialEq)]
        struct Lap { driver: String, secs: u32 }
        ```

        - `Debug`: print with `{:?}` / `{:#?}`.
        - `Clone`: `.clone()`. `Copy` for small plain types.
        - `PartialEq`: `==`. `Eq`, `Hash` for map keys; `PartialOrd`/`Ord` for sorting.
        - `Default`: `Lap::default()`.
    '''),
    rread('Debug and PartialEq', [
        line('let a = Lap { driver: "Ava".to_string(), secs: 58 };', ''),
        line('let b = a.clone();', ''),
        line('println!("{:?} {}", a, a == b);', '', ('What prints?', ['`Lap { driver: "Ava", secs: 58 } true`', 'A compile error'], 0, '')),
    ], output='Lap { driver: "Ava", secs: 58 } true', pre=[line('#[derive(Debug, Clone, PartialEq)]', ''), line('struct Lap { driver: String, secs: u32 }', '')]),
    teach('Ordering', '''
        `#[derive(PartialOrd, Ord, PartialEq, Eq)]` orders structs field by field, in declaration order. Put the sort key first, or sort with `sort_by_key(|l| l.secs)`.
    '''),
    rread('Derived ordering', [
        line('let mut v = vec![Time(61), Time(57), Time(58)];', ''),
        line('v.sort();', ''),
        line('println!("{:?}", v);', '', ('What prints?', ['`[Time(57), Time(58), Time(61)]`', 'A compile error'], 0, '')),
    ], output='[Time(57), Time(58), Time(61)]', pre=[line('#[derive(Debug, PartialEq, Eq, PartialOrd, Ord)]', ''), line('struct Time(u32);', '')]),
    quiz(
        ('Which derive enables `{:?}`?', ['Debug', 'Display'], 0, ''),
        ('Which derives are needed for HashMap keys?', ['Eq and Hash (with PartialEq)', 'Clone'], 0, ''),
    ),
    typealong('Sorted results', '''
        ```
        [Lap { driver: "Sam", secs: 57 }, Lap { driver: "Ava", secs: 58 }]
        same: true
        ```
    ''', ['rs.derive', 'rs.structs'], [
        walk('Declare `#[derive(Debug, Clone, PartialEq)] struct Lap { driver: String, secs: u32 }`', '', '', '#[derive(Debug, Clone, PartialEq)]\nstruct Lap {\n    driver: String,\n    secs: u32,\n}', '',
             [pattern('derive', r'#\[derive\(Debug,\s*Clone,\s*PartialEq\)\]', 'Derive the three traits.')]),
        walk('Sort two laps with `sort_by_key`, print with `{:?}`, and compare a clone', '', '', RMAIN('let mut laps = vec![\n    Lap { driver: "Ava".to_string(), secs: 58 },\n    Lap { driver: "Sam".to_string(), secs: 57 },\n];\nlaps.sort_by_key(|l| l.secs);\nprintln!("{:?}", laps);\nlet copy = laps[0].clone();\nprintln!("same: {}", copy == laps[0]);'), '',
             [out('derive', '[Lap { driver: "Sam", secs: 57 }, Lap { driver: "Ava", secs: 58 }]\nsame: true')]),
    ]),
    assignment('Default settings', '''
        Write `#[derive(Debug, Default)] struct Setup { tyre_psi: u32, wing: u32 }` and print `Setup::default()` with `{:?}`.
    ''', ['Prints `Setup { tyre_psi: 0, wing: 0 }`'],
        rprog('#[derive(Debug, Default)]\nstruct Setup {\n    tyre_psi: u32,\n    wing: u32,\n}', 'println!("{:?}", Setup::default());'), ['rs.derive'],
        [out('Prints `Setup { tyre_psi: 0, wing: 0 }`', 'Setup { tyre_psi: 0, wing: 0 }')], ['Default gives zeros.']),
], [('What does `#[derive(Debug)]` give you?', 'Debug printing with {:?}.')])
