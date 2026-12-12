# Debugging Module 6: concurrency.
MOD[0] = 'dbg-m06'

CONCEPTS.update({
    'dbg.races': 'race conditions and locks',
    'dbg.deadlock': 'deadlocks and lock ordering',
    'dbg.async': 'async bugs: forgotten awaits and blocking calls',
})

lesson(1, 'Race conditions', 15, ['dbg.races'], [
    teach('Interleaving', '''
        When threads share data, `count += 1` is really read → add → write. Two threads can both read 5 and both write 6: an update is lost. The result depends on **timing**, so the bug appears randomly.

        Fix: protect the read-modify-write with a **lock**, or don't share mutable data.
    '''),
    sread('Simulating a lost update', [
        line('count = 5', ''),
        line('a_read = count', 'Thread A reads 5.'),
        line('b_read = count', 'Thread B reads 5 before A writes.'),
        line('count = a_read + 1', ''),
        line('count = b_read + 1', 'B overwrites A\'s update.'),
        line('print(count)', '', ('Expected 7, got?', ['6', '7'], 0, '')),
    ], output='6'),
    teach('Locks', '''
        `with lock:` lets only one thread run the block at a time. Keep locked sections short.
    '''),
    sread('A safe counter', [
        line('import threading', ''),
        line('count, lock = 0, threading.Lock()', ''),
        line('def work():', ''),
        line('    global count', ''),
        line('    for _ in range(10000):', ''),
        line('        with lock: count += 1', ''),
        line('ts = [threading.Thread(target=work) for _ in range(4)]', ''),
        line('for t in ts: t.start()', ''),
        line('for t in ts: t.join()', '`join` waits for a thread to finish.'),
        line('print(count)', '', ('What prints?', ['`40000`', 'Something less'], 0, '')),
    ], output='40000'),
    quiz(
        ('Why do race conditions appear randomly?', ['They depend on thread timing', 'Python is random'], 0, ''),
        ('What does a lock guarantee?', ['Only one thread runs the block at a time', 'Faster code'], 0, ''),
    ),
    typealong('Safe bank', '''
        ```
        balance 1000
        ```
    ''', ['dbg.races'], [
        walk('An account with a lock-protected deposit', '', '', 'import threading\n\nclass Account:\n    def __init__(self):\n        self.balance = 0\n        self.lock = threading.Lock()\n\n    def deposit(self, n):\n        with self.lock:\n            self.balance += n', '', [pattern('lock', r'with\s+self\.lock:', 'Lock the update.')]),
        walk('Ten threads each deposit 1 a hundred times', '', '', 'acc = Account()\n\ndef work():\n    for _ in range(100):\n        acc.deposit(1)\n\nthreads = [threading.Thread(target=work) for _ in range(10)]\nfor t in threads:\n    t.start()\nfor t in threads:\n    t.join()\nprint("balance", acc.balance)', '', [out('bank', 'balance 1000')]),
    ]),
    assignment('Locked append', '''
        Use a lock while 3 threads each append their id (0, 1, 2) to a shared list. After joining, print `sorted(results)`: `[0, 1, 2]`.
    ''', ['Prints `[0, 1, 2]`'],
        'import threading\nresults, lock = [], threading.Lock()\n\ndef work(i):\n    with lock:\n        results.append(i)\n\nts = [threading.Thread(target=work, args=(i,)) for i in range(3)]\nfor t in ts:\n    t.start()\nfor t in ts:\n    t.join()\nprint(sorted(results))', ['dbg.races'],
        [out('Prints `[0, 1, 2]`', '[0, 1, 2]')], ['Sort because thread order varies.']),
], [('What is a race condition?', 'A bug where the result depends on the timing of concurrent operations.')])

lesson(2, 'Deadlocks', 12, ['dbg.deadlock'], [
    teach('Waiting forever', '''
        Thread 1 holds lock A and waits for B; thread 2 holds B and waits for A. Neither can continue: a **deadlock**. The program freezes with no error.

        Prevent it by always acquiring locks in the **same order**, holding them briefly, or using timeouts (`lock.acquire(timeout=1)`) to detect trouble.
    '''),
    sread('Timeouts reveal deadlocks', [
        line('import threading', ''),
        line('a = threading.Lock()', ''),
        line('a.acquire()', 'Someone already holds it.'),
        line('got = a.acquire(timeout=0.1)', 'Instead of waiting forever, give up.'),
        line('print("acquired" if got else "timed out: possible deadlock")', '', ('What prints?', ['`timed out: possible deadlock`', '`acquired`'], 0, '')),
    ], output='timed out: possible deadlock'),
    teach('Lock ordering', '''
        If every thread takes locks in the same global order (e.g. by account id), a cycle can't form.
    '''),
    sread('Ordered acquisition', [
        line('def transfer_order(a_id, b_id): return sorted([a_id, b_id])', 'Always lock the lower id first.'),
        line('print(transfer_order(7, 3), transfer_order(3, 7))', '', ('Same order both ways?', ['Yes', 'No'], 0, '')),
    ], output='[3, 7] [3, 7]'),
    quiz(
        ('What does a deadlock look like?', ['The program freezes without an error', 'A crash with a traceback'], 0, ''),
        ('How do you prevent lock-order deadlocks?', ['Always acquire locks in the same order', 'Use more locks'], 0, ''),
    ),
    typealong('Ordered transfer', '''
        ```
        locking 1 then 2
        locking 1 then 2
        ```
    ''', ['dbg.deadlock'], [
        walk('Write `lock_order(src, dst)` returning ids in a fixed order', '', '', 'def lock_order(src, dst):\n    return (src, dst) if src < dst else (dst, src)', '', [pattern('order', r'def\s+lock_order', 'Define lock_order.')]),
        walk('Transfers in both directions use the same order', '', '', 'for src, dst in [(1, 2), (2, 1)]:\n    first, second = lock_order(src, dst)\n    print(f"locking {first} then {second}")', '', [out('order', 'locking 1 then 2\nlocking 1 then 2')]),
    ]),
    assignment('Try with timeout', '''
        Create a lock, acquire it, then try `acquire(timeout=0.05)` again and print `busy` when it fails.
    ''', ['Prints `busy`'],
        'import threading\nlock = threading.Lock()\nlock.acquire()\nif not lock.acquire(timeout=0.05):\n    print("busy")', ['dbg.deadlock'],
        [out('Prints `busy`', 'busy')], ['acquire returns False on timeout.']),
], [('What causes a deadlock?', 'Threads each holding a lock the other needs.')])

lesson(3, 'Async bugs', 15, ['dbg.async'], [
    teach('asyncio pitfalls', '''
        With `async`/`await`, tasks take turns on one thread. Typical bugs:

        - **forgotten await**: `fetch()` returns a coroutine object instead of running
        - **blocking calls** (`time.sleep`, heavy CPU work) freeze every task
        - unhandled exceptions in background tasks vanish unless awaited

        Use `await asyncio.sleep()`, and run CPU work in a thread or process.
    '''),
    sread('Forgotten await', [
        line('import asyncio', ''),
        line('async def fetch(): return 42', ''),
        line('async def main():', ''),
        line('    bad = fetch()', 'No await: a coroutine object.'),
        line('    print(type(bad).__name__)', ''),
        line('    bad.close()', 'Tidy up to avoid a warning.'),
        line('    print(await fetch())', '', ('What prints second?', ['`42`', '`coroutine`'], 0, '')),
        line('asyncio.run(main())', ''),
    ], output='coroutine\n42'),
    teach('Running concurrently', '''
        `await asyncio.gather(a(), b())` runs both and waits for all. Sequential awaits take the sum of the times; gather takes the longest.
    '''),
    sread('gather', [
        line('import asyncio', ''),
        line('async def step(name, d): await asyncio.sleep(d); return name', ''),
        line('async def main(): print(await asyncio.gather(step("tires", 0.02), step("fuel", 0.01)))', ''),
        line('asyncio.run(main())', 'Results come back in argument order.', ('What prints?', ["`['tires', 'fuel']`", "`['fuel', 'tires']`"], 0, '')),
    ], output="['tires', 'fuel']"),
    quiz(
        ('What does calling an async function without await give?', ['A coroutine object', 'The result'], 0, ''),
        ('Why is time.sleep bad inside async code?', ['It blocks every task', 'It is not allowed'], 0, ''),
    ),
    typealong('Parallel pit stop', '''
        ```
        tires done
        fuel done
        both done
        ```
    ''', ['dbg.async'], [
        walk('Two async jobs using asyncio.sleep', '', '', 'import asyncio\n\nasync def job(name, secs):\n    await asyncio.sleep(secs)\n    print(name, "done")', '', [pattern('job', r'await\s+asyncio\.sleep', 'Use await asyncio.sleep.')]),
        walk('Run them together with gather', 'tires is shorter, so it finishes first.', '', 'async def main():\n    await asyncio.gather(job("fuel", 0.05), job("tires", 0.01))\n    print("both done")\n\nasyncio.run(main())', '', [out('pit', 'tires done\nfuel done\nboth done')]),
    ]),
    assignment('Await the result', '''
        Write `async def double(n)` returning `n * 2` and print the awaited result of `double(21)` inside `asyncio.run`: `42`.
    ''', ['Prints `42`'],
        'import asyncio\n\nasync def double(n):\n    return n * 2\n\nasync def main():\n    print(await double(21))\n\nasyncio.run(main())', ['dbg.async'],
        [out('Prints `42`', '42')], ['await inside an async function.']),
], [('Most common asyncio bug?', 'Forgetting to await a coroutine.')])
