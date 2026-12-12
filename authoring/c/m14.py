# C Module 14: concurrency.
MOD[0] = 'c-m14'

CONCEPTS.update({
    'c.threads': 'threads with pthreads / C11 threads',
    'c.mutex': 'data races and mutexes',
    'c.atomics': 'C11 atomics',
})

lesson(1, 'Threads', 15, ['c.threads'], [
    teach('Parallel work in C', '''
        POSIX threads (Linux, macOS, MinGW on Windows):

        ```c
        #include <pthread.h>
        void *work(void *arg) { Slice *s = arg; s->sum = ...; return NULL; }

        pthread_t t;
        pthread_create(&t, NULL, work, &slice);
        pthread_join(t, NULL);
        ```

        C11 also defines `<threads.h>` (`thrd_create`, `mtx_lock`). The safest design gives each thread **its own data** and combines results after joining.
    '''),
    cread('One worker thread', [
        line('Job j = {.n = 100};', ''),
        line('pthread_t t;', ''),
        line('pthread_create(&t, NULL, sum_to, &j);', ''),
        line('pthread_join(t, NULL);', 'Wait for it to finish.'),
        line('printf("%ld\\n", j.result);', '', ('What prints?', ['`5050`', '`0`'], 0, '')),
    ], output='5050', inc=('pthread.h', 'stdio.h'),
       pre=[line('typedef struct { long n, result; } Job;', ''), line('void *sum_to(void *arg) { Job *j = arg; j->result = 0; for (long i = 1; i <= j->n; i++) j->result += i; return NULL; }', '`void *` lets any data be passed.')]),
    teach('Splitting work', '''
        Give thread i the range `[i*n/k, (i+1)*n/k)`, each writing its own result slot. No shared writes means no locks needed.
    '''),
    cread('Four workers', [
        line('pthread_t ts[4]; Job jobs[4];', ''),
        line('for (int i = 0; i < 4; i++) { jobs[i] = (Job){i * 250 + 1, (i + 1) * 250, 0}; pthread_create(&ts[i], NULL, sum_range, &jobs[i]); }', ''),
        line('long total = 0;', ''),
        line('for (int i = 0; i < 4; i++) { pthread_join(ts[i], NULL); total += jobs[i].result; }', ''),
        line('printf("%ld\\n", total);', '', ('What prints?', ['`500500`', '`0`'], 0, '')),
    ], output='500500', inc=('pthread.h', 'stdio.h'),
       pre=[line('typedef struct { long lo, hi, result; } Job;', ''), line('void *sum_range(void *arg) { Job *j = arg; for (long i = j->lo; i <= j->hi; i++) j->result += i; return NULL; }', '')]),
    quiz(
        ('What does pthread_join do?', ['Waits for a thread to finish', 'Starts a thread'], 0, ''),
        ('Safest way to split work?', ['Each thread writes only its own data', 'Share one counter'], 0, ''),
    ),
    typealong('Parallel max', '''
        ```
        peak rpm 9400 from 4 threads
        ```
    ''', ['c.threads', 'c.structs', 'c.arrays'], [
        walk('Write `typedef struct { const int *data; size_t lo, hi; int max; } Part;` and `void *part_max(void *arg)`', '', '', 'typedef struct {\n    const int *data;\n    size_t lo, hi;\n    int max;\n} Part;\n\nvoid *part_max(void *arg) {\n    Part *p = arg;\n    p->max = p->data[p->lo];\n    for (size_t i = p->lo; i < p->hi; i++) {\n        if (p->data[i] > p->max) p->max = p->data[i];\n    }\n    return NULL;\n}', '',
             [pattern('worker', r'void\s*\*\s*part_max\s*\(\s*void\s*\*\s*arg\s*\)', 'Match the pthread signature.')]),
        walk('Split 8 readings across 4 threads, join, combine', '', '', MAIN('int rpm[8] = {4000, 6500, 7200, 9400, 5100, 8800, 3000, 9100};\npthread_t ts[4];\nPart parts[4];\nfor (int i = 0; i < 4; i++) {\n    parts[i] = (Part){rpm, (size_t)i * 2, (size_t)i * 2 + 2, 0};\n    pthread_create(&ts[i], NULL, part_max, &parts[i]);\n}\nint peak = 0;\nfor (int i = 0; i < 4; i++) {\n    pthread_join(ts[i], NULL);\n    if (parts[i].max > peak) peak = parts[i].max;\n}\nprintf("peak rpm %d from 4 threads\\n", peak);'), '',
             [out('max', 'peak rpm 9400 from 4 threads')]),
    ], start=head('pthread.h', 'stdio.h')),
    assignment('Two workers', '''
        Start two pthreads that each compute the square of their `int` argument into a results array (`results[i] = x * x`), join them, and print the sum for inputs 3 and 4: `25`.
    ''', ['Prints `25`'],
        prog('typedef struct {\n    int x, result;\n} Sq;\n\nvoid *square(void *arg) {\n    Sq *s = arg;\n    s->result = s->x * s->x;\n    return NULL;\n}\n\n' + MAIN('Sq jobs[2] = {{3, 0}, {4, 0}};\npthread_t ts[2];\nfor (int i = 0; i < 2; i++) pthread_create(&ts[i], NULL, square, &jobs[i]);\nfor (int i = 0; i < 2; i++) pthread_join(ts[i], NULL);\nprintf("%d\\n", jobs[0].result + jobs[1].result);'), ('pthread.h', 'stdio.h')), ['c.threads'],
        [out('Prints `25`', '25')], ['One struct per thread.']),
], [('How are arguments passed to a pthread?', 'Through a single void * pointer, usually to a struct.')])

lesson(2, 'Mutexes', 15, ['c.mutex'], [
    teach('Protecting shared data', '''
        `count++` from two threads is a **data race** (read, add, write interleave): undefined behaviour, lost updates.

        ```c
        pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
        pthread_mutex_lock(&m);
        count++;
        pthread_mutex_unlock(&m);
        ```

        Keep critical sections short. Always unlock on every path (C has no RAII; use one exit point). Lock multiple mutexes in a fixed order to avoid **deadlock**. `-fsanitize=thread` finds races.
    '''),
    cread('Locked counter', [
        line('pthread_t ts[4];', ''),
        line('for (int i = 0; i < 4; i++) pthread_create(&ts[i], NULL, add_many, NULL);', ''),
        line('for (int i = 0; i < 4; i++) pthread_join(ts[i], NULL);', ''),
        line('printf("%ld\\n", count);', 'Always exactly 40000.', ('What prints?', ['`40000`', 'Something random'], 0, '')),
    ], output='40000', inc=('pthread.h', 'stdio.h'),
       pre=[line('static long count = 0;', ''), line('static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;', ''),
            line('void *add_many(void *arg) { (void)arg; for (int i = 0; i < 10000; i++) { pthread_mutex_lock(&m); count++; pthread_mutex_unlock(&m); } return NULL; }', '')]),
    teach('Condition variables', '''
        `pthread_cond_wait(&cv, &m)` sleeps until another thread calls `pthread_cond_signal(&cv)`: the basis of job queues. Always wait in a `while (!ready)` loop.
    '''),
    read('Producer/consumer (reference)', [
        line('pthread_mutex_lock(&m);', ''),
        line('while (queue_empty()) pthread_cond_wait(&cv, &m);', 'Releases m while sleeping.'),
        line('job = queue_pop();', ''),
        line('pthread_mutex_unlock(&m);', ''),
    ], intro='Read along.'),
    quiz(
        ('What is a data race?', ['Unsynchronised access to shared data with a write', 'Two fast threads'], 0, ''),
        ('How do you avoid deadlock with two mutexes?', ['Always lock them in the same order', 'Lock them randomly'], 0, ''),
    ),
    typealong('Shared tally', '''
        ```
        turbo sold 3000
        ```
    ''', ['c.mutex', 'c.threads'], [
        walk('Declare a global `int sold` and mutex, and `void *sell(void *arg)` adding 1, 1000 times under the lock', '', '', 'static int sold = 0;\nstatic pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;\n\nvoid *sell(void *arg) {\n    (void)arg;\n    for (int i = 0; i < 1000; i++) {\n        pthread_mutex_lock(&lock);\n        sold++;\n        pthread_mutex_unlock(&lock);\n    }\n    return NULL;\n}', '',
             [pattern('lock', r'pthread_mutex_lock\s*\(\s*&lock\s*\)', 'Lock around the update.')]),
        walk('Run 3 threads, join, print', '', '', MAIN('pthread_t ts[3];\nfor (int i = 0; i < 3; i++) pthread_create(&ts[i], NULL, sell, NULL);\nfor (int i = 0; i < 3; i++) pthread_join(ts[i], NULL);\nprintf("turbo sold %d\\n", sold);'), '',
             [out('tally', 'turbo sold 3000')]),
    ], start=head('pthread.h', 'stdio.h')),
    assignment('Locked balance', '''
        With a global `long balance` and a mutex, start 4 threads that each deposit 1, 500 times. Print `2000`.
    ''', ['Prints `2000`'],
        prog('static long balance = 0;\nstatic pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;\n\nvoid *deposit(void *arg) {\n    (void)arg;\n    for (int i = 0; i < 500; i++) {\n        pthread_mutex_lock(&m);\n        balance++;\n        pthread_mutex_unlock(&m);\n    }\n    return NULL;\n}\n\n' + MAIN('pthread_t ts[4];\nfor (int i = 0; i < 4; i++) pthread_create(&ts[i], NULL, deposit, NULL);\nfor (int i = 0; i < 4; i++) pthread_join(ts[i], NULL);\nprintf("%ld\\n", balance);'), ('pthread.h', 'stdio.h')), ['c.mutex', 'c.threads'],
        [out('Prints `2000`', '2000')], ['Same as sell().']),
], [('What does a mutex guarantee?', 'Only one thread at a time runs the protected section.')])

lesson(3, 'Atomics', 12, ['c.atomics'], [
    teach('Lock-free counters', '''
        C11 `<stdatomic.h>`:

        ```c
        atomic_long hits = 0;
        atomic_fetch_add(&hits, 1);        // or simply hits++ on an atomic
        long v = atomic_load(&hits);
        ```

        Atomic operations are indivisible: no lost updates, no lock. Good for counters and flags; anything involving several variables still needs a mutex. Memory orderings (`memory_order_relaxed`, `acquire/release`) control visibility of *other* data.
    '''),
    cread('Atomic counter', [
        line('pthread_t ts[4];', ''),
        line('for (int i = 0; i < 4; i++) pthread_create(&ts[i], NULL, hit, NULL);', ''),
        line('for (int i = 0; i < 4; i++) pthread_join(ts[i], NULL);', ''),
        line('printf("%ld\\n", atomic_load(&hits));', '', ('What prints?', ['`100000`', 'Something random'], 0, '')),
    ], output='100000', inc=('pthread.h', 'stdatomic.h', 'stdio.h'),
       pre=[line('static atomic_long hits = 0;', ''), line('void *hit(void *arg) { (void)arg; for (int i = 0; i < 25000; i++) atomic_fetch_add(&hits, 1); return NULL; }', '')]),
    teach('Flags', '''
        `atomic_bool stop = false;` set by one thread and polled by workers is the standard shutdown signal. `volatile` is **not** a substitute: it doesn't make operations atomic.
    '''),
    cread('Compare-and-swap', [
        line('atomic_int best = 60;', ''),
        line('int seen = atomic_load(&best);', ''),
        line('while (57 < seen && !atomic_compare_exchange_weak(&best, &seen, 57)) {}', 'Retry until we install 57 or someone beat us.'),
        line('printf("%d\\n", atomic_load(&best));', '', ('What prints?', ['`57`', '`60`'], 0, '')),
    ], output='57', inc=('stdatomic.h', 'stdio.h')),
    quiz(
        ('Is `volatile` enough for thread safety?', ['No', 'Yes'], 0, ''),
        ('When do you still need a mutex?', ['When several variables must change together', 'Never'], 0, ''),
    ),
    typealong('Atomic work counter', '''
        ```
        processed 800 items
        ```
    ''', ['c.atomics', 'c.threads'], [
        walk('Declare `static atomic_int processed = 0;` and a worker adding 100', '', '', 'static atomic_int processed = 0;\n\nvoid *worker(void *arg) {\n    (void)arg;\n    for (int i = 0; i < 100; i++) atomic_fetch_add(&processed, 1);\n    return NULL;\n}', '',
             [pattern('atomic', r'atomic_fetch_add', 'Use atomic_fetch_add.')]),
        walk('Run 8 workers and print', '', '', MAIN('pthread_t ts[8];\nfor (int i = 0; i < 8; i++) pthread_create(&ts[i], NULL, worker, NULL);\nfor (int i = 0; i < 8; i++) pthread_join(ts[i], NULL);\nprintf("processed %d items\\n", atomic_load(&processed));'), '',
             [out('atomic', 'processed 800 items')]),
    ], start=head('pthread.h', 'stdatomic.h', 'stdio.h')),
    assignment('Atomic sum', '''
        Use `static atomic_long total` and two pthreads each adding 1..1000. Print `1001000`.
    ''', ['Prints `1001000`'],
        prog('static atomic_long total = 0;\n\nvoid *add_range(void *arg) {\n    (void)arg;\n    for (long i = 1; i <= 1000; i++) atomic_fetch_add(&total, i);\n    return NULL;\n}\n\n' + MAIN('pthread_t a, b;\npthread_create(&a, NULL, add_range, NULL);\npthread_create(&b, NULL, add_range, NULL);\npthread_join(a, NULL);\npthread_join(b, NULL);\nprintf("%ld\\n", atomic_load(&total));'), ('pthread.h', 'stdatomic.h', 'stdio.h')), ['c.atomics', 'c.threads'],
        [out('Prints `1001000`', '1001000')], ['2 × 500500.']),
], [('What makes an atomic operation safe across threads?', 'It is indivisible: no other thread sees it half-done.')])
