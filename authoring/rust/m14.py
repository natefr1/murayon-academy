# Rust Module 14: asynchronous Rust.
MOD[0] = 'rs-m14'

CONCEPTS.update({
    'rs.futures': 'async fn, futures and executors',
    'rs.tokio': 'tokio: tasks, join and timeouts',
    'rs.async-design': 'async vs threads',
})

# A tiny executor used in this module's runnable examples (real apps use tokio).
BLOCK_ON = [
    line('fn block_on<F: Future>(fut: F) -> F::Output {', 'A minimal executor: real programs use tokio.'),
    line('    struct NoWake;', ''),
    line('    impl Wake for NoWake { fn wake(self: Arc<Self>) {} }', ''),
    line('    let waker = Waker::from(Arc::new(NoWake));', ''),
    line('    let mut cx = Context::from_waker(&waker);', ''),
    line('    let mut fut = pin!(fut);', ''),
    line('    loop { if let Poll::Ready(v) = fut.as_mut().poll(&mut cx) { return v; } }', 'Poll until the future is ready.'),
    line('}', ''),
]
BLOCK_ON_USES = ('std::future::Future', 'std::pin::pin', 'std::sync::Arc', 'std::task::{Context, Poll, Wake, Waker}')
BLOCK_ON_SRC = 'fn block_on<F: Future>(fut: F) -> F::Output {\n    struct NoWake;\n    impl Wake for NoWake {\n        fn wake(self: Arc<Self>) {}\n    }\n    let waker = Waker::from(Arc::new(NoWake));\n    let mut cx = Context::from_waker(&waker);\n    let mut fut = pin!(fut);\n    loop {\n        if let Poll::Ready(v) = fut.as_mut().poll(&mut cx) {\n            return v;\n        }\n    }\n}'

lesson(1, 'Futures', 15, ['rs.futures'], [
    teach('async fn returns a future', '''
        ```rust
        async fn fetch_hp(model: &str) -> u32 { ... }
        let fut = fetch_hp("RX-7");   // nothing runs yet!
        let hp = fut.await;           // inside another async fn
        ```

        A **future** is a value representing work that will finish later. It does nothing until an **executor** polls it. Rust has no built-in runtime: you pick one (tokio for servers, embassy for embedded). Here a 10-line `block_on` drives the futures so the examples run.
    '''),
    rread('Driving a future', [
        line('let fut = add_boost(255);', 'Creating the future runs nothing.'),
        line('println!("{}", block_on(fut));', '', ('What prints?', ['`305`', '`Future`'], 0, '')),
    ], output='305', uses=BLOCK_ON_USES, pre=BLOCK_ON + [line('async fn add_boost(hp: u32) -> u32 { hp + 50 }', '')]),
    teach('.await composes', '''
        Inside an `async fn`, `.await` on another future runs it to completion before continuing. Async code reads top to bottom like normal code while the executor juggles thousands of tasks.
    '''),
    rread('Awaiting inside async', [
        line('println!("{}", block_on(total()));', '', ('What prints?', ['`460`', '`255`'], 0, '')),
    ], output='460', uses=BLOCK_ON_USES, pre=BLOCK_ON + [line('async fn hp(m: &str) -> u32 { if m == "RX-7" { 255 } else { 205 } }', ''), line('async fn total() -> u32 { hp("RX-7").await + hp("S13").await }', '')]),
    quiz(
        ('What happens when you call an async fn?', ['It returns a future; nothing runs yet', 'It runs immediately'], 0, ''),
        ('Does Rust include an async runtime?', ['No: you choose one, like tokio', 'Yes'], 0, ''),
    ),
    typealong('Async pipeline', '''
        ```
        loaded 3 laps, best 57
        ```
    ''', ['rs.futures', 'rs.option'], [
        walk('Write the `block_on` helper', 'Copy it exactly; it is plumbing, not the lesson.', '', BLOCK_ON_SRC, '',
             [pattern('exec', r'fn\s+block_on', 'Write block_on.')]),
        walk('Write `async fn load() -> Vec<u32>` and `async fn best() -> Option<u32>` that awaits load; print with block_on', '', '', 'async fn load() -> Vec<u32> {\n    vec![58, 57, 61]\n}\n\nasync fn best() -> (usize, Option<u32>) {\n    let laps = load().await;\n    (laps.len(), laps.iter().copied().min())\n}\n\n' + RMAIN('let (n, b) = block_on(best());\nprintln!("loaded {n} laps, best {}", b.unwrap_or(0));'), '',
             [out('async', 'loaded 3 laps, best 57')]),
    ], start=rstart(*BLOCK_ON_USES)),
    assignment('Async double', '''
        With the same `block_on`, write `async fn double(x: u32) -> u32` and `async fn run() -> u32` returning `double(10).await + double(11).await`. Print `block_on(run())`.
    ''', ['Prints `42`'],
        rprog(BLOCK_ON_SRC + '\n\nasync fn double(x: u32) -> u32 {\n    x * 2\n}\n\nasync fn run() -> u32 {\n    double(10).await + double(11).await\n}', 'println!("{}", block_on(run()));', BLOCK_ON_USES),
        ['rs.futures'], [out('Prints `42`', '42')], ['`.await` each call.']),
], [('What drives a future to completion?', 'An executor polling it.')])

lesson(2, 'Tokio', 15, ['rs.tokio'], [
    teach('The standard server runtime', '''
        ```rust
        #[tokio::main]
        async fn main() {
            let (a, b) = tokio::join!(fetch("RX-7"), fetch("S13"));   // concurrently
            let handle = tokio::spawn(async { background_job().await });
            let r = tokio::time::timeout(Duration::from_secs(2), slow()).await;
        }
        ```

        Tokio runs many tasks on a few OS threads. Use async I/O (`tokio::net`, `reqwest`, `sqlx`); never block a task with `std::thread::sleep` or heavy CPU work (use `spawn_blocking`).
    '''),
    read('An axum handler (reference)', [
        line('async fn get_lap(Path(id): Path<u32>, State(db): State<Db>) -> Json<Lap> {', ''),
        line('    Json(db.lap(id).await)', ''),
        line('}', ''),
        line('let app = Router::new().route("/laps/:id", get(get_lap)).with_state(db);', 'axum: a tokio web framework.'),
    ], intro='Read along (needs the tokio and axum crates).'),
    teach('Concurrency without threads', '''
        `join!` runs futures concurrently on one task; `spawn` creates independent tasks. While one awaits the network, others make progress.
    '''),
    rread('join of two futures', [
        line('let (a, b) = block_on(async { (hp("RX-7").await, hp("S13").await) });', 'Sequential here; tokio::join! would overlap waiting.'),
        line('println!("{a} {b}");', '', ('What prints?', ['`255 205`', '`205 255`'], 0, '')),
    ], output='255 205', uses=BLOCK_ON_USES, pre=BLOCK_ON + [line('async fn hp(m: &str) -> u32 { if m == "RX-7" { 255 } else { 205 } }', '')]),
    quiz(
        ('Why not call std::thread::sleep in async code?', ['It blocks the runtime thread', 'It is slower to type'], 0, ''),
        ('`tokio::join!` does what?', ['Runs futures concurrently and waits for all', 'Joins threads'], 0, ''),
    ),
    typealong('Async block', '''
        ```
        RX-7 255, S13 205, total 460
        ```
    ''', ['rs.tokio', 'rs.futures'], [
        walk('Write `block_on` and `async fn hp(model: &str) -> u32`', '', '', BLOCK_ON_SRC + '\n\nasync fn hp(model: &str) -> u32 {\n    match model {\n        "RX-7" => 255,\n        _ => 205,\n    }\n}', '',
             [pattern('hp', r'async\s+fn\s+hp', 'Write async hp.')]),
        walk('Use an `async move` block that awaits both and returns a formatted String', '', '', RMAIN('let report = block_on(async {\n    let a = hp("RX-7").await;\n    let b = hp("S13").await;\n    format!("RX-7 {a}, S13 {b}, total {}", a + b)\n});\nprintln!("{report}");'), '',
             [out('block', 'RX-7 255, S13 205, total 460')]),
    ], start=rstart(*BLOCK_ON_USES)),
    assignment('Async sum', '''
        With `block_on`, write `async fn lap(i: u32) -> u32 { 55 + i }` and sum `lap(1)..=lap(3)` in an async block. Print `171`.
    ''', ['Prints `171`'],
        rprog(BLOCK_ON_SRC + '\n\nasync fn lap(i: u32) -> u32 {\n    55 + i\n}', 'let total = block_on(async {\n    let mut t = 0;\n    for i in 1..=3 {\n        t += lap(i).await;\n    }\n    t\n});\nprintln!("{total}");', BLOCK_ON_USES),
        ['rs.tokio', 'rs.futures'], [out('Prints `171`', '171')], ['56 + 57 + 58.']),
], [('What is tokio?', 'The most widely used async runtime for Rust.')])

lesson(3, 'Async or threads?', 12, ['rs.async-design'], [
    teach('Choosing', '''
        - **Many waiting tasks** (web servers, websockets, scrapers): async. 10,000 connections on a few threads.
        - **CPU-heavy work** (simulation, image processing): threads or `rayon` for data parallelism.
        - **Mixed**: async for I/O, `spawn_blocking` / a thread pool for crunching.

        Async adds complexity (pinning, `Send` bounds, colored functions). Don't use it for a CLI that does one thing at a time.
    '''),
    rread('CPU work on threads', [
        line('let total: u64 = thread::scope(|s| { let a = s.spawn(|| (1..=500_000u64).sum::<u64>()); let b = s.spawn(|| (500_001..=1_000_000u64).sum::<u64>()); a.join().unwrap() + b.join().unwrap() });', ''),
        line('println!("{total}");', '', ('What prints?', ['`500000500000`', '`0`'], 0, '')),
    ], output='500000500000', uses=('std::thread',)),
    teach('Send and Sync', '''
        `Send`: safe to move to another thread. `Sync`: safe to share references between threads. The compiler checks them automatically: `Rc` isn't Send, so it can't cross into a tokio task or thread.
    '''),
    read('rayon (reference)', [
        line('use rayon::prelude::*;', ''),
        line('let best = setups.par_iter().map(simulate).min_by(|a, b| a.total_cmp(b));', '`par_iter` spreads work across all cores.'),
    ], intro='Read along.'),
    quiz(
        ('Best fit for async?', ['Many concurrent I/O-bound tasks', 'Heavy number crunching'], 0, ''),
        ('What does `Send` mean?', ['Safe to move to another thread', 'Can be sent over the network'], 0, ''),
    ),
    typealong('CPU split', '''
        ```
        best setup 2: 57.5
        ```
    ''', ['rs.async-design', 'rs.threads'], [
        walk('Write `fn simulate(setup: f64) -> f64` returning `60.0 - setup * 2.5`', '', '', 'fn simulate(setup: f64) -> f64 {\n    60.0 - setup * 2.5\n}', '',
             [pattern('sim', r'fn\s+simulate', 'Write simulate.')]),
        walk('Run 3 setups on scoped threads and print the best (1-based index)', '', '', RMAIN('let setups = [0.0, 1.0, 0.4];\nlet results: Vec<f64> = thread::scope(|s| {\n    let hs: Vec<_> = setups.iter().map(|&x| s.spawn(move || simulate(x))).collect();\n    hs.into_iter().map(|h| h.join().unwrap()).collect()\n});\nlet (i, best) = results.iter().enumerate().min_by(|a, b| a.1.total_cmp(b.1)).unwrap();\nprintln!("best setup {}: {}", i + 1, best);'), '`total_cmp` orders f64 safely.',
             [out('cpu', 'best setup 2: 57.5')]),
    ], start=rstart('std::thread')),
    assignment('Send check', '''
        Move a `Vec<u32>` (which is Send) into `thread::spawn(move || v.iter().sum::<u32>())`, join, and print `176` for `vec![58, 61, 57]`.
    ''', ['Prints `176`'],
        rprog('', 'let v = vec![58u32, 61, 57];\nlet h = thread::spawn(move || v.iter().sum::<u32>());\nprintln!("{}", h.join().unwrap());', ('std::thread',)), ['rs.async-design', 'rs.threads'],
        [out('Prints `176`', '176')], ['`move` transfers the Vec.']),
], [('Async or threads for CPU-heavy work?', 'Threads (or rayon); async is for I/O-bound concurrency.')])
