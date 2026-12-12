# CS Module 4: stacks and queues.
MOD[0] = 'cs-m04'

CONCEPTS.update({
    'cs.stack': 'stacks (LIFO)',
    'cs.queue': 'queues (FIFO) and ring buffers',
    'cs.pq': 'priority queues',
})

lesson(1, 'Stacks', 12, ['cs.stack'], [
    teach('Last in, first out', '''
        A **stack** supports `push`, `pop` and `peek` in O(1). The function **call stack**, undo history and expression evaluation are stacks. Implement with a dynamic array (push/pop at the end) or a linked list (push/pop at the head).
    '''),
    pread('Balanced brackets', [
        line('def balanced(s):', ''),
        line('    pairs, st = {")": "(", "]": "["}, []', ''),
        line('    for ch in s:', ''),
        line('        if ch in "([": st.append(ch)', ''),
        line('        elif ch in pairs and (not st or st.pop() != pairs[ch]): return False', ''),
        line('    return not st', ''),
        line('print(balanced("([])"), balanced("(]"))', '', ('Second result?', ['False', 'True'], 0, '')),
    ]),
    teach('Postfix evaluation', '''
        `3 4 + 2 *` = (3 + 4) × 2: push numbers, apply operators to the top two.
    '''),
    pread('Postfix', [
        line('st = []', ''),
        line('for t in "3 4 + 2 *".split():', ''),
        line('    if t in "+*": b, a = st.pop(), st.pop(); st.append(a + b if t == "+" else a * b)', ''),
        line('    else: st.append(int(t))', ''),
        line('print(st[0])', '', ('Result?', ['14', '11'], 0, '')),
    ]),
    quiz(
        ('Stack order?', ['LIFO', 'FIFO'], 0, ''),
        ('Which system structure is a stack?', ['The call stack', 'The heap'], 0, ''),
    ),
    typealong('Stack class', '''
        ```
        peek 3
        popped 3, 2
        size 1
        ```
    ''', ['cs.stack'], pwalks('', [
        ('A Stack wrapper over a list', '', 'class Stack:\n    def __init__(self):\n        self.items = []\n    def push(self, x):\n        self.items.append(x)\n    def pop(self):\n        return self.items.pop()\n    def peek(self):\n        return self.items[-1]\n\ns = Stack()\nfor x in (1, 2, 3):\n    s.push(x)\nprint("peek", s.peek())', ''),
        ('Pop twice and report the size', '', 'a, b = s.pop(), s.pop()\nprint(f"popped {a}, {b}")\nprint("size", len(s.items))', ''),
    ])),
    passign('Reverse a word', '''
        Push each letter of `"turbo"` onto a stack, then pop them all into a string and print it.
    ''', 'Prints obrut', 'st = []\nfor ch in "turbo":\n    st.append(ch)\nout = ""\nwhile st:\n    out += st.pop()\nprint(out)', ['cs.stack'], ['Popping reverses the order.']),
], [('What is LIFO?', 'Last in, first out: the stack discipline.')])

lesson(2, 'Queues and ring buffers', 15, ['cs.queue'], [
    teach('First in, first out', '''
        A **queue** supports `enqueue` at the back and `dequeue` at the front, both O(1). A Python list's `pop(0)` is O(n), so use `collections.deque`.

        A **ring buffer** (circular buffer) is a fixed array with head/tail indices that wrap around: no allocation, perfect for audio, telemetry and network buffers.
    '''),
    pread('deque', [
        line('from collections import deque', ''),
        line('q = deque()', ''),
        line('for job in ["oil", "tyres", "brakes"]: q.append(job)', ''),
        line('print(q.popleft(), list(q))', '', ('Which job is served first?', ['oil', 'brakes'], 0, '')),
    ]),
    teach('Wrapping indices', '''
        `tail = (tail + 1) % capacity`: the index wraps to 0 after the last slot.
    '''),
    pread('Ring buffer', [
        line('class Ring:', ''),
        line('    def __init__(self, cap): self.buf, self.cap, self.head, self.size = [None] * cap, cap, 0, 0', ''),
        line('    def push(self, v):', ''),
        line('        self.buf[(self.head + self.size) % self.cap] = v', ''),
        line('        if self.size < self.cap: self.size += 1', ''),
        line('        else: self.head = (self.head + 1) % self.cap', 'Full: overwrite the oldest.'),
        line('    def items(self): return [self.buf[(self.head + i) % self.cap] for i in range(self.size)]', ''),
        line('r = Ring(3)', ''),
        line('for v in range(1, 6): r.push(v)', ''),
        line('print(r.items())', '', ('Which values remain?', ['[3, 4, 5]', '[1, 2, 3]'], 0, '')),
    ]),
    quiz(
        ('Why not list.pop(0) for a queue?', ['It is O(n)', 'It raises errors'], 0, ''),
        ('What happens when a ring buffer is full here?', ['The oldest value is overwritten', 'It grows'], 0, ''),
    ),
    typealong('Telemetry buffer', '''
        ```
        last 4 rpm: [6800, 7100, 7400, 7200]
        average: 7125.0
        ```
    ''', ['cs.queue'], pwalks('', [
        ('A bounded deque keeps the latest readings', '', 'from collections import deque\nrpm = deque(maxlen=4)\nfor r in [6000, 6500, 6800, 7100, 7400, 7200]:\n    rpm.append(r)\nprint("last 4 rpm:", list(rpm))', '`maxlen` makes deque act like a ring buffer.'),
        ('Average of the window', '', 'print("average:", sum(rpm) / len(rpm))', ''),
    ])),
    passign('Service queue', '''
        Enqueue `"Ava"`, `"Sam"`, `"Leo"` in a deque, serve two customers (popleft), and print who is left as a list.
    ''', "Prints ['Leo']", 'from collections import deque\nq = deque(["Ava", "Sam", "Leo"])\nq.popleft()\nq.popleft()\nprint(list(q))', ['cs.queue'], ['popleft twice.']),
], [('What is a ring buffer?', 'A fixed array used as a queue with wrapping head and tail indices.')])

lesson(3, 'Priority queues', 12, ['cs.pq'], [
    teach('Most important first', '''
        A **priority queue** always returns the highest-priority item. Implemented with a **binary heap** (Module 7): insert and remove-min are O(log n), peek is O(1).

        Uses: schedulers, Dijkstra's algorithm, event simulations, merging sorted streams.
    '''),
    pread('heapq as a priority queue', [
        line('import heapq', ''),
        line('pq = []', ''),
        line('for prio, job in [(3, "wash"), (1, "brakes"), (2, "oil")]: heapq.heappush(pq, (prio, job))', ''),
        line('print([heapq.heappop(pq)[1] for _ in range(3)])', '', ('First job?', ['brakes', 'wash'], 0, '')),
    ]),
    teach('Stable ordering', '''
        Equal priorities: add a counter as a tie-breaker `(prio, seq, item)` so items come out in arrival order.
    '''),
    pread('Tie-breaker', [
        line('import heapq, itertools', ''),
        line('pq, seq = [], itertools.count()', ''),
        line('for job in ["a", "b", "c"]: heapq.heappush(pq, (1, next(seq), job))', ''),
        line('print([heapq.heappop(pq)[2] for _ in range(3)])', '', ('Order?', ["['a', 'b', 'c']", 'Random'], 0, '')),
    ]),
    quiz(
        ('Typical priority queue implementation?', ['Binary heap', 'Sorted linked list'], 0, ''),
        ('Cost of removing the top item?', ['O(log n)', 'O(1)'], 0, ''),
    ),
    typealong('Event simulation', '''
        ```
        t=1: car A pits
        t=3: car B pits
        t=4: car A leaves
        ```
    ''', ['cs.pq', 'cs.queue'], pwalks('', [
        ('Schedule events by time', '', 'import heapq\nevents = []\nheapq.heappush(events, (3, "car B pits"))\nheapq.heappush(events, (1, "car A pits"))\nheapq.heappush(events, (4, "car A leaves"))\nprint("scheduled", len(events))', ''),
        ('Process them in time order', '', 'while events:\n    t, what = heapq.heappop(events)\n    print(f"t={t}: {what}")', ''),
    ])),
    passign('Max priority', '''
        Use negated priorities with heapq to pop the highest of `[(2, "a"), (9, "b"), (5, "c")]` first. Print its name.
    ''', 'Prints b', 'import heapq\npq = []\nfor p, name in [(2, "a"), (9, "b"), (5, "c")]:\n    heapq.heappush(pq, (-p, name))\nprint(heapq.heappop(pq)[1])', ['cs.pq'], ['Negate for a max-heap.']),
], [('What does a priority queue return?', 'The highest-priority element first.')])
