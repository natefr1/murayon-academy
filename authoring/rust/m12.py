# Rust Module 12: smart pointers.
MOD[0] = 'rs-m12'

CONCEPTS.update({
    'rs.box': 'Box<T> and recursive types',
    'rs.rc': 'Rc<T> and RefCell<T>',
    'rs.drop': 'Drop and RAII',
})

lesson(1, 'Box', 12, ['rs.box'], [
    teach('Heap allocation with one owner', '''
        `Box<T>` puts a value on the heap; the box owns it and frees it when dropped. Uses:

        - **Recursive types** (a tree node containing nodes): the compiler needs a known size, and a Box is one pointer.
        - Trait objects (`Box<dyn Trait>`, Module 9).
        - Moving big values around cheaply.

        ```rust
        enum Expr { Num(f64), Add(Box<Expr>, Box<Expr>) }
        ```
    '''),
    rread('Recursive enum', [
        line('let e = Expr::Add(Box::new(Expr::Num(2.0)), Box::new(Expr::Mul(Box::new(Expr::Num(3.0)), Box::new(Expr::Num(4.0)))));', '2 + 3 × 4'),
        line('println!("{}", eval(&e));', '', ('What prints?', ['`14`', '`20`'], 0, '')),
    ], output='14', pre=[line('enum Expr { Num(f64), Add(Box<Expr>, Box<Expr>), Mul(Box<Expr>, Box<Expr>) }', ''),
                          line('fn eval(e: &Expr) -> f64 { match e { Expr::Num(n) => *n, Expr::Add(a, b) => eval(a) + eval(b), Expr::Mul(a, b) => eval(a) * eval(b) } }', '')]),
    teach('Deref', '''
        A `Box<T>` behaves like a `T`: `*b` gets the value and method calls auto-dereference. That's the `Deref` trait, shared by all smart pointers.
    '''),
    rread('Deref', [
        line('let b = Box::new(String::from("RX-7"));', ''),
        line('println!("{} {}", b.len(), *b == "RX-7");', 'Method calls go through the box.', ('What prints?', ['`4 true`', 'A compile error'], 0, '')),
    ], output='4 true'),
    quiz(
        ('Why do recursive types need Box?', ['A Box has a known size (one pointer)', 'Speed'], 0, ''),
        ('Who frees a Box\'s contents?', ['The Box, when it is dropped', 'The GC'], 0, ''),
    ),
    typealong('Expression tree', '''
        ```
        (2 + (3 * 4)) = 14
        ```
    ''', ['rs.box', 'rs.enums', 'rs.fns'], [
        walk('Declare `enum Expr { Num(f64), Add(Box<Expr>, Box<Expr>), Mul(Box<Expr>, Box<Expr>) }` with `eval` and `show`', '', '',
             'enum Expr {\n    Num(f64),\n    Add(Box<Expr>, Box<Expr>),\n    Mul(Box<Expr>, Box<Expr>),\n}\n\nfn eval(e: &Expr) -> f64 {\n    match e {\n        Expr::Num(n) => *n,\n        Expr::Add(a, b) => eval(a) + eval(b),\n        Expr::Mul(a, b) => eval(a) * eval(b),\n    }\n}\n\nfn show(e: &Expr) -> String {\n    match e {\n        Expr::Num(n) => n.to_string(),\n        Expr::Add(a, b) => format!("({} + {})", show(a), show(b)),\n        Expr::Mul(a, b) => format!("({} * {})", show(a), show(b)),\n    }\n}', '',
             [pattern('box', r'Add\s*\(\s*Box\s*<\s*Expr\s*>', 'Box the recursive fields.')]),
        walk('Build 2 + 3 × 4 and print it with its value', '', '', RMAIN('let e = Expr::Add(\n    Box::new(Expr::Num(2.0)),\n    Box::new(Expr::Mul(Box::new(Expr::Num(3.0)), Box::new(Expr::Num(4.0)))),\n);\nprintln!("{} = {}", show(&e), eval(&e));'), '',
             [out('expr', '(2 + (3 * 4)) = 14')]),
    ]),
    assignment('Linked list length', '''
        Declare `enum List { Cons(u32, Box<List>), Nil }` and recursive `fn len(l: &List) -> usize`. Build a 3-element list and print `3`.
    ''', ['Prints `3`'],
        rprog('enum List {\n    Cons(u32, Box<List>),\n    Nil,\n}\n\nfn len(l: &List) -> usize {\n    match l {\n        List::Cons(_, rest) => 1 + len(rest),\n        List::Nil => 0,\n    }\n}', 'let l = List::Cons(1, Box::new(List::Cons(2, Box::new(List::Cons(3, Box::new(List::Nil))))));\nprintln!("{}", len(&l));'), ['rs.box', 'rs.enums'],
        [out('Prints `3`', '3')], ['Same recursion as eval.']),
], [('Name two uses of Box<T>.', 'Recursive types and trait objects (also moving large values).')])

lesson(2, 'Rc and RefCell', 15, ['rs.rc'], [
    teach('Shared ownership', '''
        Sometimes several parts own one value (a texture used by many sprites). `Rc<T>` counts owners and frees the value when the last one drops:

        ```rust
        let track = Rc::new(String::from("COTA"));
        let a = Rc::clone(&track);      // count 2 (cheap: no deep copy)
        Rc::strong_count(&track);
        ```

        `Rc` gives shared **read** access. For mutation through shared owners, wrap in `RefCell<T>`, which checks the borrowing rules at **run time** (`borrow()`, `borrow_mut()`). Threads use `Arc` and `Mutex` instead (Module 13).
    '''),
    rread('Counting owners', [
        line('let t = Rc::new(String::from("COTA"));', ''),
        line('let a = Rc::clone(&t);', ''),
        line('{ let _b = Rc::clone(&t); println!("{}", Rc::strong_count(&t)); }', ''),
        line('println!("{} {}", Rc::strong_count(&t), a);', '', ('Second line?', ['`2 COTA`', '`3 COTA`'], 0, '')),
    ], output='3\n2 COTA', uses=('std::rc::Rc',)),
    teach('Interior mutability', '''
        `Rc<RefCell<Vec<u32>>>` = many owners, all able to push. Breaking the rules (two `borrow_mut` at once) panics instead of failing to compile. Use sparingly: it moves checks from compile time to run time.
    '''),
    rread('Rc<RefCell>', [
        line('let log = Rc::new(RefCell::new(Vec::new()));', ''),
        line('let writer = Rc::clone(&log);', ''),
        line('writer.borrow_mut().push("lap 1");', ''),
        line('log.borrow_mut().push("lap 2");', ''),
        line('println!("{:?}", log.borrow());', '', ('What prints?', ['`["lap 1", "lap 2"]`', '`["lap 2"]`'], 0, '')),
    ], output='["lap 1", "lap 2"]', uses=('std::cell::RefCell', 'std::rc::Rc')),
    quiz(
        ('Does `Rc::clone` deep-copy the value?', ['No: it increments a count', 'Yes'], 0, ''),
        ('RefCell checks borrowing rules...', ['at run time', 'at compile time'], 0, ''),
    ),
    typealong('Shared event log', '''
        ```
        engine: start
        gearbox: shift 2
        3 owners, 2 entries
        ```
    ''', ['rs.rc', 'rs.structs'], [
        walk('Write `struct Component { name: &\'static str, log: Rc<RefCell<Vec<String>>> }` with `fn emit(&self, msg: &str)` pushing `name: msg`', '', '',
             "struct Component {\n    name: &'static str,\n    log: Rc<RefCell<Vec<String>>>,\n}\n\nimpl Component {\n    fn emit(&self, msg: &str) {\n        self.log.borrow_mut().push(format!(\"{}: {}\", self.name, msg));\n    }\n}", '',
             [pattern('rc', r'Rc\s*<\s*RefCell\s*<\s*Vec\s*<\s*String\s*>\s*>\s*>', 'Hold Rc<RefCell<Vec<String>>>.')]),
        walk('Share one log between two components, emit, print entries and the owner count', '', '', RMAIN('let log = Rc::new(RefCell::new(Vec::new()));\nlet engine = Component { name: "engine", log: Rc::clone(&log) };\nlet gearbox = Component { name: "gearbox", log: Rc::clone(&log) };\nengine.emit("start");\ngearbox.emit("shift 2");\nfor line in log.borrow().iter() {\n    println!("{line}");\n}\nprintln!("{} owners, {} entries", Rc::strong_count(&log), log.borrow().len());'), '',
             [out('rc', 'engine: start\ngearbox: shift 2\n3 owners, 2 entries')]),
    ], start=rstart('std::cell::RefCell', 'std::rc::Rc')),
    assignment('Shared counter', '''
        Create `Rc<RefCell<u32>>` starting at 0, clone it twice, increment through each clone (`*c.borrow_mut() += 1`), and print the value `2`.
    ''', ['Prints `2`'],
        rprog('', 'let count = Rc::new(RefCell::new(0u32));\nlet a = Rc::clone(&count);\nlet b = Rc::clone(&count);\n*a.borrow_mut() += 1;\n*b.borrow_mut() += 1;\nprintln!("{}", count.borrow());', ('std::cell::RefCell', 'std::rc::Rc')), ['rs.rc'],
        [out('Prints `2`', '2')], ['`*x.borrow_mut() += 1`.']),
], [('When do you need Rc<RefCell<T>>?', 'Shared ownership plus mutation in single-threaded code.')])

lesson(3, 'Drop', 12, ['rs.drop'], [
    teach('Cleanup that always runs', '''
        Implement `Drop` to run code when a value goes out of scope (Rust's RAII, like C++ destructors):

        ```rust
        struct Guard(&'static str);
        impl Drop for Guard {
            fn drop(&mut self) { println!("release {}", self.0); }
        }
        ```

        Files, sockets and mutex locks close themselves this way. Values are dropped in reverse order of declaration. `drop(x)` ends a value early.
    '''),
    rread('Drop order', [
        line('let _a = Guard("first");', ''),
        line('let _b = Guard("second");', ''),
        line('println!("working");', ''),
    ], output='working\nrelease second\nrelease first', pre=[line("struct Guard(&'static str);", ''), line('impl Drop for Guard { fn drop(&mut self) { println!("release {}", self.0); } }', '')]),
    teach('Early drop', '''
        `drop(lock_guard);` releases a lock before the end of the scope, so other threads can proceed. You can't call `.drop()` directly; use `std::mem::drop`.
    '''),
    rread('drop()', [
        line('let g = Guard("lock");', ''),
        line('drop(g);', ''),
        line('println!("after");', '', ('What is printed first?', ['`release lock`', '`after`'], 0, '')),
    ], output='release lock\nafter', pre=[line("struct Guard(&'static str);", ''), line('impl Drop for Guard { fn drop(&mut self) { println!("release {}", self.0); } }', '')]),
    quiz(
        ('When does Drop::drop run?', ['When the value goes out of scope', 'Only when called manually'], 0, ''),
        ('Drop order of locals?', ['Reverse of declaration', 'Same as declaration'], 0, ''),
    ),
    typealong('Transaction guard', '''
        ```
        begin
        rollback
        begin
        commit
        ```
    ''', ['rs.drop', 'rs.structs'], [
        walk('Write `struct Tx { done: bool }` with `fn begin() -> Tx` (prints begin), `fn commit(mut self)` (prints commit, sets done) and a `Drop` that prints rollback if not done', '', '',
             'struct Tx {\n    done: bool,\n}\n\nimpl Tx {\n    fn begin() -> Tx {\n        println!("begin");\n        Tx { done: false }\n    }\n\n    fn commit(mut self) {\n        self.done = true;\n        println!("commit");\n    }\n}\n\nimpl Drop for Tx {\n    fn drop(&mut self) {\n        if !self.done {\n            println!("rollback");\n        }\n    }\n}', '`commit(mut self)` consumes the transaction.',
             [pattern('drop', r'impl\s+Drop\s+for\s+Tx', 'Implement Drop.')]),
        walk('Write `fn pay(ok: bool)` that begins a Tx and commits only if ok; call with false then true', '', '', 'fn pay(ok: bool) {\n    let tx = Tx::begin();\n    if ok {\n        tx.commit();\n    }\n}\n\n' + RMAIN('pay(false);\npay(true);'), '',
             [out('tx', 'begin\nrollback\nbegin\ncommit')]),
    ]),
    assignment('Scope guard', '''
        Write `struct Scope(&'static str)` printing `enter NAME` when created via `Scope::new` and `leave NAME` on drop. In main, create one for `pit` inside a block, print `inside`, then print `outside` after the block.
    ''', ['Prints `enter pit`, `inside`, `leave pit`, `outside`'],
        rprog("struct Scope(&'static str);\n\nimpl Scope {\n    fn new(name: &'static str) -> Scope {\n        println!(\"enter {name}\");\n        Scope(name)\n    }\n}\n\nimpl Drop for Scope {\n    fn drop(&mut self) {\n        println!(\"leave {}\", self.0);\n    }\n}", '{\n    let _s = Scope::new("pit");\n    println!("inside");\n}\nprintln!("outside");'), ['rs.drop'],
        [out('Prints `enter pit`, `inside`, `leave pit`, `outside`', 'enter pit\ninside\nleave pit\noutside')], ['`_s` keeps it alive until the block ends.']),
], [('What is the Drop trait for?', 'Running cleanup automatically when a value goes out of scope.')])
