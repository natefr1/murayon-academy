# Rust Module 13: concurrency.
MOD[0] = 'rs-m13'

CONCEPTS.update({
    'rs.threads': 'threads, move closures and scoped threads',
    'rs.arc-mutex': 'Arc<Mutex<T>> and atomics',
    'rs.channels': 'channels (mpsc)',
})

lesson(1, 'Threads', 15, ['rs.threads'], [
    teach('Fearless concurrency', '''
        ```rust
        let handle = std::thread::spawn(move || {
            heavy_work()
        });
        let result = handle.join().unwrap();
        ```

        `move` gives the thread ownership of what it captures, so nothing it uses can be freed early. The compiler rejects sharing non-thread-safe data: data races are compile errors, not 3 a.m. bugs.

        **Scoped threads** (`std::thread::scope`) may borrow local data because they're guaranteed to finish before the scope ends.
    '''),
    rread('spawn and join', [
        line('let h = thread::spawn(|| 6 * 7);', ''),
        line('println!("{}", h.join().unwrap());', '`join` waits and returns the closure\'s result.', ('What prints?', ['`42`', '`()`'], 0, '')),
    ], output='42', uses=('std::thread',)),
    teach('Splitting work with scope', '''
        ```rust
        thread::scope(|s| {
            for chunk in data.chunks(1000) {
                s.spawn(move || chunk.iter().sum::<u64>());
            }
        });
        ```

        Each thread borrows its own chunk; no copying, no Arc needed.
    '''),
    rread('Scoped threads', [
        line('let data: Vec<u64> = (1..=100).collect();', ''),
        line('let total: u64 = thread::scope(|s| { let hs: Vec<_> = data.chunks(25).map(|c| s.spawn(move || c.iter().sum::<u64>())).collect(); hs.into_iter().map(|h| h.join().unwrap()).sum() });', ''),
        line('println!("{total}");', '', ('What prints?', ['`5050`', '`0`'], 0, '')),
    ], output='5050', uses=('std::thread',)),
    quiz(
        ('Why `move` on a spawned closure?', ['So the thread owns what it captures', 'Speed'], 0, ''),
        ('What can scoped threads do that spawn can\'t?', ['Borrow local data', 'Run forever'], 0, ''),
    ),
    typealong('Parallel sum', '''
        ```
        sum 5000050000 with 4 threads
        ```
    ''', ['rs.threads', 'rs.slices', 'rs.iterators'], [
        walk('Write `fn parallel_sum(data: &[u64], threads: usize) -> u64` using `thread::scope` and `chunks`', '', '',
             'fn parallel_sum(data: &[u64], threads: usize) -> u64 {\n    let size = data.len().div_ceil(threads);\n    thread::scope(|s| {\n        let handles: Vec<_> = data.chunks(size).map(|c| s.spawn(move || c.iter().sum::<u64>())).collect();\n        handles.into_iter().map(|h| h.join().unwrap()).sum()\n    })\n}', '`div_ceil` rounds the chunk size up.',
             [pattern('scope', r'thread::scope', 'Use thread::scope.')]),
        walk('Sum 1..=100000 with 4 threads', '', '', RMAIN('let data: Vec<u64> = (1..=100_000).collect();\nprintln!("sum {} with 4 threads", parallel_sum(&data, 4));'), '',
             [out('sum', 'sum 5000050000 with 4 threads')]),
    ], start=rstart('std::thread')),
    assignment('Two workers', '''
        Spawn two threads returning `255` and `205`, join both, and print the sum.
    ''', ['Prints `460`'],
        rprog('', 'let a = thread::spawn(|| 255);\nlet b = thread::spawn(|| 205);\nprintln!("{}", a.join().unwrap() + b.join().unwrap());', ('std::thread',)), ['rs.threads'],
        [out('Prints `460`', '460')], ['join returns a Result.']),
], [('Why are data races compile errors in Rust?', 'The type system forbids sharing non-thread-safe data across threads.')])

lesson(2, 'Arc and Mutex', 15, ['rs.arc-mutex'], [
    teach('Shared mutable state', '''
        To share data between spawned threads:

        - `Arc<T>`: atomic reference counting (the thread-safe `Rc`).
        - `Mutex<T>`: one thread at a time; `lock()` returns a guard that unlocks on drop.

        ```rust
        let count = Arc::new(Mutex::new(0));
        let c = Arc::clone(&count);
        thread::spawn(move || { *c.lock().unwrap() += 1; });
        ```

        For simple counters, `AtomicU64` avoids locks. Note: the data lives **inside** the mutex, so you can't forget to lock it.
    '''),
    rread('Arc<Mutex>', [
        line('let count = Arc::new(Mutex::new(0));', ''),
        line('let hs: Vec<_> = (0..4).map(|_| { let c = Arc::clone(&count); thread::spawn(move || for _ in 0..1000 { *c.lock().unwrap() += 1; }) }).collect();', ''),
        line('for h in hs { h.join().unwrap(); }', ''),
        line('println!("{}", *count.lock().unwrap());', '', ('What prints?', ['`4000`', 'Something random'], 0, '')),
    ], output='4000', uses=('std::sync::{Arc, Mutex}', 'std::thread')),
    teach('Atomics', '''
        `AtomicU64::fetch_add(1, Ordering::Relaxed)` increments without a lock. Use `Relaxed` for plain counters; stronger orderings (`SeqCst`, `Acquire/Release`) when atomics guard other data.
    '''),
    rread('AtomicU64', [
        line('let hits = Arc::new(AtomicU64::new(0));', ''),
        line('let hs: Vec<_> = (0..4).map(|_| { let h = Arc::clone(&hits); thread::spawn(move || for _ in 0..25_000 { h.fetch_add(1, Ordering::Relaxed); }) }).collect();', ''),
        line('for h in hs { h.join().unwrap(); }', ''),
        line('println!("{}", hits.load(Ordering::Relaxed));', '', ('What prints?', ['`100000`', 'Something random'], 0, '')),
    ], output='100000', uses=('std::sync::Arc', 'std::sync::atomic::{AtomicU64, Ordering}', 'std::thread')),
    quiz(
        ('Thread-safe version of Rc?', ['Arc', 'Box'], 0, ''),
        ('When is a Mutex unlocked?', ['When the guard from lock() is dropped', 'Manually only'], 0, ''),
    ),
    typealong('Shared lap log', '''
        ```
        entries: 300
        ```
    ''', ['rs.arc-mutex', 'rs.threads', 'rs.vec'], [
        walk('Create `Arc<Mutex<Vec<String>>>` and spawn 3 threads each pushing 100 entries; join and print the length', '', '', RMAIN('let log = Arc::new(Mutex::new(Vec::new()));\nlet mut handles = Vec::new();\nfor t in 0..3 {\n    let log = Arc::clone(&log);\n    handles.push(thread::spawn(move || {\n        for i in 0..100 {\n            log.lock().unwrap().push(format!("thread {t} lap {i}"));\n        }\n    }));\n}\nfor h in handles {\n    h.join().unwrap();\n}\nprintln!("entries: {}", log.lock().unwrap().len());'), '',
             [out('log', 'entries: 300')]),
    ], start=rstart('std::sync::{Arc, Mutex}', 'std::thread')),
    assignment('Bank account', '''
        Share `Arc<Mutex<i64>>` starting at 0 across 4 threads that each add 1, 1000 times. Print the balance `4000`.
    ''', ['Prints `4000`'],
        rprog('', 'let balance = Arc::new(Mutex::new(0i64));\nlet mut hs = Vec::new();\nfor _ in 0..4 {\n    let b = Arc::clone(&balance);\n    hs.push(thread::spawn(move || {\n        for _ in 0..1000 {\n            *b.lock().unwrap() += 1;\n        }\n    }));\n}\nfor h in hs {\n    h.join().unwrap();\n}\nprintln!("{}", *balance.lock().unwrap());', ('std::sync::{Arc, Mutex}', 'std::thread')),
        ['rs.arc-mutex', 'rs.threads'], [out('Prints `4000`', '4000')], ['Clone the Arc per thread.']),
], [('Why does Rust put data inside the Mutex?', 'So it is impossible to access the data without locking.')])

lesson(3, 'Channels', 15, ['rs.channels'], [
    teach('Share by communicating', '''
        A **channel** sends values from producers to a consumer:

        ```rust
        let (tx, rx) = std::sync::mpsc::channel();
        thread::spawn(move || { tx.send(6500).unwrap(); });
        let rpm = rx.recv().unwrap();
        ```

        `mpsc` = multiple producers, single consumer: clone `tx` for each producer. Iterating `for msg in rx` ends when every sender is dropped. Ownership of each message moves through the channel.
    '''),
    rread('Telemetry stream', [
        line('let (tx, rx) = mpsc::channel();', ''),
        line('thread::spawn(move || for rpm in [4000, 6000, 8000] { tx.send(rpm).unwrap(); });', 'tx is dropped when the thread ends.'),
        line('let total: u32 = rx.iter().sum();', 'Ends when the sender is gone.'),
        line('println!("{total}");', '', ('What prints?', ['`18000`', 'It hangs forever'], 0, '')),
    ], output='18000', uses=('std::sync::mpsc', 'std::thread')),
    teach('Pipelines', '''
        Chain stages with channels: sensor thread → filter thread → logger thread. Each stage owns its state; no locks needed. `sync_channel(n)` bounds the queue to apply back-pressure.
    '''),
    rread('Several producers', [
        line('let (tx, rx) = mpsc::channel();', ''),
        line('for id in 0..3 { let tx = tx.clone(); thread::spawn(move || tx.send(id).unwrap()); }', ''),
        line('drop(tx);', 'Drop the original so the loop can end.'),
        line('let mut got: Vec<i32> = rx.iter().collect(); got.sort();', ''),
        line('println!("{:?}", got);', '', ('What prints?', ['`[0, 1, 2]`', 'It hangs'], 0, '')),
    ], output='[0, 1, 2]', uses=('std::sync::mpsc', 'std::thread')),
    quiz(
        ('When does `for x in rx` end?', ['When every sender has been dropped', 'After one message'], 0, ''),
        ('How do you get several producers?', ['Clone the sender', 'Clone the receiver'], 0, ''),
    ),
    typealong('Sensor pipeline', '''
        ```
        consumed 5 samples, peak 8000
        ```
    ''', ['rs.channels', 'rs.threads'], [
        walk('Spawn a producer sending 5 rpm samples, consume them in main tracking count and peak', '', '', RMAIN('let (tx, rx) = mpsc::channel();\nlet producer = thread::spawn(move || {\n    for rpm in [4000u32, 5500, 8000, 7200, 6100] {\n        tx.send(rpm).unwrap();\n    }\n});\nlet mut count = 0;\nlet mut peak = 0;\nfor rpm in rx {\n    count += 1;\n    peak = peak.max(rpm);\n}\nproducer.join().unwrap();\nprintln!("consumed {count} samples, peak {peak}");'), '',
             [out('pipe', 'consumed 5 samples, peak 8000')]),
    ], start=rstart('std::sync::mpsc', 'std::thread')),
    assignment('Workers report', '''
        Spawn 4 threads that each send `id * 10` through a cloned sender. Drop the original sender, collect results, sort, and print `[0, 10, 20, 30]`.
    ''', ['Prints `[0, 10, 20, 30]`'],
        rprog('', 'let (tx, rx) = mpsc::channel();\nfor id in 0..4 {\n    let tx = tx.clone();\n    thread::spawn(move || tx.send(id * 10).unwrap());\n}\ndrop(tx);\nlet mut got: Vec<i32> = rx.iter().collect();\ngot.sort();\nprintln!("{:?}", got);', ('std::sync::mpsc', 'std::thread')),
        ['rs.channels', 'rs.threads'], [out('Prints `[0, 10, 20, 30]`', '[0, 10, 20, 30]')], ['Remember drop(tx).']),
], [('What does mpsc stand for?', 'Multiple producer, single consumer.')])
