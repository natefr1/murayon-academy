# CS Module 18: operating systems.
MOD[0] = 'cs-m18'

CONCEPTS.update({
    'cs.processes': 'processes, threads and scheduling',
    'cs.sync': 'synchronization and deadlocks',
    'cs.filesystems': 'filesystems and memory allocation',
})

lesson(1, 'Scheduling', 15, ['cs.processes'], [
    teach('Sharing the CPU', '''
        A **process** has its own memory; **threads** share their process's memory. The OS **scheduler** decides who runs:

        - **FCFS**: first come, first served (simple, long waits behind big jobs)
        - **SJF**: shortest job first (best average wait, needs to know lengths)
        - **Round robin**: each job gets a time slice in turn (responsive)

        A **context switch** saves one task's registers and loads another's.
    '''),
    pread('Average wait: FCFS vs SJF', [
        line('jobs = [8, 4, 1]', 'Burst times, arriving together.'),
        line('def avg_wait(order):', ''),
        line('    t, waits = 0, []', ''),
        line('    for b in order: waits.append(t); t += b', ''),
        line('    return sum(waits) / len(waits)', ''),
        line('print(avg_wait(jobs), avg_wait(sorted(jobs)))', '', ('Which is better?', ['SJF', 'FCFS'], 0, '')),
    ]),
    teach('Round robin', '''
        Small time slices make interactive programs responsive at the cost of more context switches.
    '''),
    pread('Round robin order', [
        line('from collections import deque', ''),
        line('q, slice_, timeline = deque([("A", 5), ("B", 2), ("C", 3)]), 2, []', ''),
        line('while q:', ''),
        line('    name, left = q.popleft(); run = min(slice_, left); timeline.append(name * run)', ''),
        line('    if left > run: q.append((name, left - run))', ''),
        line('print("".join(timeline))', '', ('Who finishes last?', ['A', 'B'], 0, '')),
    ]),
    quiz(
        ('Process vs thread?', ['Threads share memory; processes do not', 'Same thing'], 0, ''),
        ('Which scheduler minimises average waiting?', ['Shortest job first', 'FCFS'], 0, ''),
    ),
    typealong('Turnaround times', '''
        ```
        ```
    ''', ['cs.processes'], pwalks('', [
        ('Jobs with burst times, run in SJF order', '', 'jobs = {"compile": 6, "lint": 1, "test": 3}\norder = sorted(jobs, key=jobs.get)\nprint("order:", order)', ''),
        ('Finish time of each job', '', 't = 0\nfor name in order:\n    t += jobs[name]\n    print(f"{name} done at {t}")', ''),
    ])),
    passign('FCFS wait', '''
        Jobs `[5, 3, 8]` run in arrival order. Print the average waiting time.
    ''', 'Prints the average wait', 'jobs = [5, 3, 8]\nt, waits = 0, []\nfor b in jobs:\n    waits.append(t)\n    t += b\nprint(sum(waits) / len(waits))', ['cs.processes'], ['Each job waits for all before it.']),
], [('What is a context switch?', 'Saving one task\'s state and loading another\'s so it can run.')])

lesson(2, 'Synchronization', 15, ['cs.sync'], [
    teach('Coordinating threads', '''
        Shared data needs **mutual exclusion**: a **mutex/lock** lets one thread into a critical section at a time. **Semaphores** allow up to n. **Condition variables** let threads wait for a condition.

        **Deadlock** needs four conditions together (Coffman): mutual exclusion, hold and wait, no preemption, circular wait. Break any one (e.g. always lock in a fixed order) to prevent it.
    '''),
    pread('A semaphore limiting concurrency', [
        line('import threading, time', ''),
        line('sem, active, peak, lock = threading.Semaphore(2), 0, 0, threading.Lock()', ''),
        line('def job():', ''),
        line('    global active, peak', ''),
        line('    with sem:', ''),
        line('        with lock: active += 1; peak = max(peak, active)', ''),
        line('        time.sleep(0.02)', ''),
        line('        with lock: active -= 1', ''),
        line('ts = [threading.Thread(target=job) for _ in range(6)]', ''),
        line('for t in ts: t.start()', ''),
        line('for t in ts: t.join()', ''),
        line('print("max concurrent:", peak)', '', ('At most how many at once?', ['2', '6'], 0, '')),
    ]),
    teach('Detecting deadlock', '''
        Model "thread waits for a lock held by thread X" as a **wait-for graph**: a cycle means deadlock.
    '''),
    pread('Wait-for graph', [
        line('waits_for = {"T1": "T2", "T2": "T3", "T3": "T1"}', ''),
        line('t, seen = "T1", set()', ''),
        line('while t in waits_for and t not in seen: seen.add(t); t = waits_for[t]', ''),
        line('print("deadlock" if t in seen else "ok")', '', ('Result?', ['deadlock', 'ok'], 0, '')),
    ]),
    quiz(
        ('What does a mutex guarantee?', ['One thread in the critical section', 'Faster code'], 0, ''),
        ('Simple deadlock prevention?', ['Acquire locks in a fixed global order', 'Use more threads'], 0, ''),
    ),
    typealong('Bounded buffer', '''
        ```
        ```
    ''', ['cs.sync', 'cs.processes'], pwalks('', [
        ('A thread-safe queue with a size limit', '', 'import queue, threading\nbuf = queue.Queue(maxsize=2)\nresults = []\nprint("buffer size", buf.maxsize)', '`queue.Queue` uses locks and condition variables inside.'),
        ('A producer and a consumer', '', 'def producer():\n    for i in range(5):\n        buf.put(i)\n    buf.put(None)\n\ndef consumer():\n    while (item := buf.get()) is not None:\n        results.append(item * 10)\n\nts = [threading.Thread(target=producer), threading.Thread(target=consumer)]\nfor t in ts:\n    t.start()\nfor t in ts:\n    t.join()\nprint(results)', ''),
    ])),
    passign('Cycle or not', '''
        For the wait-for graph `{"A": "B", "B": "C"}`, print whether there is a deadlock (`deadlock` or `ok`).
    ''', 'Prints ok', 'waits_for = {"A": "B", "B": "C"}\nt, seen = "A", set()\nwhile t in waits_for and t not in seen:\n    seen.add(t)\n    t = waits_for[t]\nprint("deadlock" if t in seen else "ok")', ['cs.sync'], ['Follow the chain.']),
], [('Four conditions for deadlock?', 'Mutual exclusion, hold and wait, no preemption, circular wait.')])

lesson(3, 'Filesystems and allocation', 12, ['cs.filesystems'], [
    teach('Files on blocks', '''
        Disks store fixed-size **blocks**. A filesystem maps names to **inodes** (metadata + block pointers) through **directories**. **Journaling** writes intentions first so crashes don't corrupt the structure.

        Memory allocators (malloc) face the same problem: carve a big region into variable-sized pieces. **First fit**, **best fit**, and the fight against **fragmentation**.
    '''),
    pread('Blocks needed', [
        line('import math', ''),
        line('block = 4096', ''),
        line('for size in (1, 4096, 4097, 10_000): print(size, "bytes ->", math.ceil(size / block), "blocks")', '', ('Blocks for 4097 bytes?', ['2', '1'], 0, '')),
    ]),
    teach('First fit', '''
        Take the first free hole big enough and split it.
    '''),
    pread('First-fit allocation', [
        line('holes = [(0, 100), (150, 50), (300, 200)]', '(start, size)'),
        line('def alloc(n):', ''),
        line('    for i, (s, sz) in enumerate(holes):', ''),
        line('        if sz >= n: holes[i] = (s + n, sz - n); return s', ''),
        line('    return None', ''),
        line('print(alloc(120), alloc(40), holes)', '', ('Where does the 120-byte block go?', ['300', '0'], 0, 'The first hole is too small.')),
    ]),
    quiz(
        ('What does an inode hold?', ['File metadata and block pointers', 'The file name'], 0, ''),
        ('Why journaling?', ['Recover cleanly after crashes', 'Speed up reads'], 0, ''),
    ),
    typealong('Tiny filesystem', '''
        ```
        ```
    ''', ['cs.filesystems'], pwalks('', [
        ('Directories map names to inode numbers', '', 'inodes = {1: {"size": 5000, "blocks": [10, 11]}, 2: {"size": 120, "blocks": [12]}}\nroot = {"tune.bin": 1, "notes.txt": 2}\nprint(sorted(root))', ''),
        ('Look up a path and report its blocks', '', 'ino = inodes[root["tune.bin"]]\nprint(f"tune.bin: {ino[\'size\']} bytes in blocks {ino[\'blocks\']}")', ''),
    ])),
    passign('Internal waste', '''
        A 10,000-byte file on 4096-byte blocks: print the wasted bytes in the last block.
    ''', 'Prints 2288', 'import math\nsize, block = 10000, 4096\nprint(math.ceil(size / block) * block - size)', ['cs.filesystems'], ['Blocks × size − file size.']),
], [('What is fragmentation?', 'Free space split into pieces too small to use.')])
