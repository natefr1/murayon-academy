# Rust Module 9: generic programming.
MOD[0] = 'rs-m09'

CONCEPTS.update({
    'rs.generics': 'generic functions and structs',
    'rs.traits': 'defining and implementing traits',
    'rs.dyn': 'trait objects: dyn Trait',
})

lesson(1, 'Generics', 15, ['rs.generics'], [
    teach('One function, many types', '''
        ```rust
        fn largest<T: PartialOrd + Copy>(items: &[T]) -> T {
            let mut best = items[0];
            for &x in items { if x > best { best = x; } }
            best
        }
        ```

        `T: PartialOrd + Copy` are **trait bounds**: T must support `>` and be copyable. Rust generates specialised code per type (monomorphisation): zero run-time cost, like C++ templates but checked up front.
    '''),
    rread('Generic function', [
        line('println!("{} {}", largest(&[3, 9, 4]), largest(&[1.5, 0.5]));', '', ('What prints?', ['`9 1.5`', 'A compile error'], 0, '')),
    ], output='9 1.5', pre=[line('fn largest<T: PartialOrd + Copy>(items: &[T]) -> T { let mut b = items[0]; for &x in items { if x > b { b = x; } } b }', '')]),
    teach('Generic structs', '''
        ```rust
        struct Ring<T> { data: Vec<T>, cap: usize }
        impl<T> Ring<T> { fn push(&mut self, x: T) { ... } }
        ```

        `where` clauses keep long bounds readable: `fn f<T>(x: T) where T: Display + Clone`.
    '''),
    rread('Generic struct', [
        line('let a = Pair { first: "Ava", second: 58 };', ''),
        line('println!("{} {}", a.first, a.second);', '', ('What prints?', ['`Ava 58`', '`58 Ava`'], 0, '')),
    ], output='Ava 58', pre=[line('struct Pair<A, B> { first: A, second: B }', '')]),
    quiz(
        ('What is `T: PartialOrd`?', ['A trait bound', 'A cast'], 0, ''),
        ('Run-time cost of generics in Rust?', ['None: code is specialised per type', 'A vtable lookup'], 0, ''),
    ),
    typealong('Telemetry ring buffer', '''
        ```
        last 3: [6500, 7000, 7500]
        ```
    ''', ['rs.generics', 'rs.structs', 'rs.vec'], [
        walk('Write `struct Ring<T> { data: Vec<T>, cap: usize }` with `new(cap)`, `push` (drop the oldest when full) and `items(&self) -> &[T]`', '', '',
             'struct Ring<T> {\n    data: Vec<T>,\n    cap: usize,\n}\n\nimpl<T> Ring<T> {\n    fn new(cap: usize) -> Self {\n        Ring { data: Vec::with_capacity(cap), cap }\n    }\n\n    fn push(&mut self, x: T) {\n        if self.data.len() == self.cap {\n            self.data.remove(0);\n        }\n        self.data.push(x);\n    }\n\n    fn items(&self) -> &[T] {\n        &self.data\n    }\n}', '',
             [pattern('ring', r'impl\s*<\s*T\s*>\s*Ring\s*<\s*T\s*>', 'Write impl<T> Ring<T>.')]),
        walk('Push five rpm values into a `Ring<u32>` of 3 and print', '', '', RMAIN('let mut r = Ring::new(3);\nfor rpm in [3000u32, 4000, 6500, 7000, 7500] {\n    r.push(rpm);\n}\nprintln!("last 3: {:?}", r.items());'), '',
             [out('ring', 'last 3: [6500, 7000, 7500]')]),
    ]),
    assignment('Generic count', '''
        Write `fn count_eq<T: PartialEq>(items: &[T], target: &T) -> usize` and print it for `[7, 3, 7, 7]` with target 7.
    ''', ['Prints `3`'],
        rprog('fn count_eq<T: PartialEq>(items: &[T], target: &T) -> usize {\n    items.iter().filter(|x| *x == target).count()\n}', 'println!("{}", count_eq(&[7, 3, 7, 7], &7));'), ['rs.generics'],
        [out('Prints `3`', '3')], ['Compare references.']),
], [('What is monomorphisation?', 'Generating specialised code for each concrete type a generic is used with.')])

lesson(2, 'Traits', 15, ['rs.traits'], [
    teach('Shared behaviour', '''
        A **trait** is Rust's interface:

        ```rust
        trait Vehicle {
            fn name(&self) -> String;
            fn wheels(&self) -> u32 { 4 }          // default method
        }
        struct Car;
        impl Vehicle for Car {
            fn name(&self) -> String { "car".into() }
        }
        ```

        Generic code takes `impl Vehicle` or `T: Vehicle`. Standard traits: `Display`, `Debug`, `Clone`, `Iterator`, `From`, `Default`, `Add`.
    '''),
    rread('impl Trait', [
        line('describe(&Car);', ''),
        line('describe(&Bike);', ''),
    ], output='car: 4 wheels\nbike: 2 wheels',
       pre=[line('trait Vehicle { fn name(&self) -> String; fn wheels(&self) -> u32 { 4 } }', ''),
            line('struct Car; struct Bike;', 'Unit structs: no fields.'),
            line('impl Vehicle for Car { fn name(&self) -> String { "car".into() } }', 'Uses the default wheels().'),
            line('impl Vehicle for Bike { fn name(&self) -> String { "bike".into() } fn wheels(&self) -> u32 { 2 } }', ''),
            line('fn describe(v: &impl Vehicle) { println!("{}: {} wheels", v.name(), v.wheels()); }', '')]),
    teach('Implementing std traits', '''
        `impl fmt::Display for Lap` lets you `println!("{lap}")`. `impl std::ops::Add for Vec2` gives `a + b`. Implementing standard traits makes your types feel built in.
    '''),
    rread('Add for a vector type', [
        line('let p = V2 { x: 1.0, y: 2.0 } + V2 { x: 3.0, y: 4.0 };', ''),
        line('println!("{} {}", p.x, p.y);', '', ('What prints?', ['`4 6`', 'A compile error'], 0, '')),
    ], output='4 6', uses=('std::ops::Add',),
       pre=[line('#[derive(Clone, Copy)] struct V2 { x: f64, y: f64 }', ''), line('impl Add for V2 { type Output = V2; fn add(self, o: V2) -> V2 { V2 { x: self.x + o.x, y: self.y + o.y } } }', '')]),
    quiz(
        ('What is a trait?', ['A set of methods types can implement', 'A struct field'], 0, ''),
        ('Implement which trait to use `{}` with your type?', ['Display', 'Debug'], 0, ''),
    ),
    typealong('Payment fees', '''
        ```
        card fee on $900: 27
        cash fee on $900: 0
        ```
    ''', ['rs.traits', 'rs.structs'], [
        walk('Declare `trait Payment { fn name(&self) -> &str; fn fee(&self, amount: u32) -> u32; }` and implement it for `Card` and `Cash`', '', '',
             'trait Payment {\n    fn name(&self) -> &str;\n    fn fee(&self, amount: u32) -> u32;\n}\n\nstruct Card;\nstruct Cash;\n\nimpl Payment for Card {\n    fn name(&self) -> &str {\n        "card"\n    }\n    fn fee(&self, amount: u32) -> u32 {\n        amount * 3 / 100\n    }\n}\n\nimpl Payment for Cash {\n    fn name(&self) -> &str {\n        "cash"\n    }\n    fn fee(&self, _amount: u32) -> u32 {\n        0\n    }\n}', '`_amount`: unused parameter, no warning.',
             [pattern('trait', r'trait\s+Payment', 'Declare the trait.')]),
        walk('Write `fn quote(p: &impl Payment, amount: u32)` printing the line; call for both', '', '', 'fn quote(p: &impl Payment, amount: u32) {\n    println!("{} fee on ${}: {}", p.name(), amount, p.fee(amount));\n}\n\n' + RMAIN('quote(&Card, 900);\nquote(&Cash, 900);'), '',
             [out('fees', 'card fee on $900: 27\ncash fee on $900: 0')]),
    ]),
    assignment('Display a lap', '''
        Write `struct Lap { driver: String, secs: u32 }` and `impl fmt::Display for Lap` printing `DRIVER: SECSs`. Print `Lap { driver: "Ava".into(), secs: 58 }` with `{}`.
    ''', ['Prints `Ava: 58s`'],
        rprog('struct Lap {\n    driver: String,\n    secs: u32,\n}\n\nimpl fmt::Display for Lap {\n    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {\n        write!(f, "{}: {}s", self.driver, self.secs)\n    }\n}', 'let l = Lap { driver: "Ava".into(), secs: 58 };\nprintln!("{l}");', ('std::fmt',)), ['rs.traits'],
        [out('Prints `Ava: 58s`', 'Ava: 58s')], ['`write!(f, ...)`.']),
], [('How does Rust express interfaces?', 'With traits, implemented by types via impl Trait for Type.')])

lesson(3, 'Trait objects', 15, ['rs.dyn'], [
    teach('Different types in one collection', '''
        Generics pick one type at compile time. To store **different** types together, use a **trait object**: `Box<dyn Trait>` or `&dyn Trait`:

        ```rust
        let shapes: Vec<Box<dyn Shape>> = vec![Box::new(Circle(2.0)), Box::new(Rect(2.0, 3.0))];
        for s in &shapes { println!("{}", s.area()); }
        ```

        Calls go through a vtable (dynamic dispatch), like C++ virtual functions. Use generics for speed, `dyn` for flexibility.
    '''),
    rread('Vec of Box<dyn>', [
        line('let engines: Vec<Box<dyn Sound>> = vec![Box::new(Rotary), Box::new(V8)];', ''),
        line('for e in &engines { println!("{}", e.noise()); }', ''),
    ], output='brap\nrumble',
       pre=[line('trait Sound { fn noise(&self) -> &str; }', ''), line('struct Rotary; struct V8;', ''),
            line('impl Sound for Rotary { fn noise(&self) -> &str { "brap" } }', ''), line('impl Sound for V8 { fn noise(&self) -> &str { "rumble" } }', '')]),
    teach('Static vs dynamic dispatch', '''
        - `fn run(x: &impl Trait)`: static, inlined, one copy per type.
        - `fn run(x: &dyn Trait)`: dynamic, one copy, vtable call.

        Plugins, UI widgets and game entities often use `dyn`; hot maths uses generics.
    '''),
    rread('&dyn parameter', [
        line('let pick: &dyn Sound = if true { &Rotary } else { &V8 };', 'Chosen at run time.'),
        line('println!("{}", pick.noise());', '', ('What prints?', ['`brap`', '`rumble`'], 0, '')),
    ], output='brap', pre=[line('trait Sound { fn noise(&self) -> &str; }', ''), line('struct Rotary; struct V8;', ''),
            line('impl Sound for Rotary { fn noise(&self) -> &str { "brap" } }', ''), line('impl Sound for V8 { fn noise(&self) -> &str { "rumble" } }', '')]),
    quiz(
        ('Store different types implementing a trait in one Vec with...', ['`Vec<Box<dyn Trait>>`', '`Vec<impl Trait>`'], 0, ''),
        ('`dyn` calls use...', ['a vtable (dynamic dispatch)', 'inlining'], 0, ''),
    ),
    typealong('Shapes', '''
        ```
        circle 12.57
        rect 6.00
        total 18.57
        ```
    ''', ['rs.dyn', 'rs.traits'], [
        walk('Declare `trait Shape { fn area(&self) -> f64; fn name(&self) -> &str; }` and implement it for `Circle(f64)` and `Rect(f64, f64)`', '', '',
             'trait Shape {\n    fn area(&self) -> f64;\n    fn name(&self) -> &str;\n}\n\nstruct Circle(f64);\nstruct Rect(f64, f64);\n\nimpl Shape for Circle {\n    fn area(&self) -> f64 {\n        std::f64::consts::PI * self.0 * self.0\n    }\n    fn name(&self) -> &str {\n        "circle"\n    }\n}\n\nimpl Shape for Rect {\n    fn area(&self) -> f64 {\n        self.0 * self.1\n    }\n    fn name(&self) -> &str {\n        "rect"\n    }\n}', '',
             [pattern('impls', r'impl\s+Shape\s+for\s+Circle[\s\S]*impl\s+Shape\s+for\s+Rect', 'Implement for both.')]),
        walk('Store both in `Vec<Box<dyn Shape>>`, print each area (2 decimals) and the total', '', '', RMAIN('let shapes: Vec<Box<dyn Shape>> = vec![Box::new(Circle(2.0)), Box::new(Rect(2.0, 3.0))];\nlet mut total = 0.0;\nfor s in &shapes {\n    println!("{} {:.2}", s.name(), s.area());\n    total += s.area();\n}\nprintln!("total {:.2}", total);'), '',
             [out('shapes', 'circle 12.57\nrect 6.00\ntotal 18.57')]),
    ]),
    assignment('Notifiers', '''
        Declare `trait Notifier { fn send(&self, msg: &str) -> String; }`, `struct Sms` (returns `[sms] MSG`) and `struct Email` (returns `[email] MSG`). Put both in `Vec<Box<dyn Notifier>>` and print each result for `pit now`.
    ''', ['Prints `[sms] pit now` then `[email] pit now`'],
        rprog('trait Notifier {\n    fn send(&self, msg: &str) -> String;\n}\n\nstruct Sms;\nstruct Email;\n\nimpl Notifier for Sms {\n    fn send(&self, msg: &str) -> String {\n        format!("[sms] {msg}")\n    }\n}\n\nimpl Notifier for Email {\n    fn send(&self, msg: &str) -> String {\n        format!("[email] {msg}")\n    }\n}', 'let all: Vec<Box<dyn Notifier>> = vec![Box::new(Sms), Box::new(Email)];\nfor n in &all {\n    println!("{}", n.send("pit now"));\n}'),
        ['rs.dyn', 'rs.traits'], [out('Prints `[sms] pit now` then `[email] pit now`', '[sms] pit now\n[email] pit now')], ['Same shape as Shape.']),
], [('impl Trait vs dyn Trait?', 'impl: static dispatch, specialised. dyn: dynamic dispatch via vtable.')])
