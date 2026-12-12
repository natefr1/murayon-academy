# CS Module 17: computer architecture.
MOD[0] = 'cs-m17'

CONCEPTS.update({
    'cs.cpu': 'instructions, pipelines and branch prediction',
    'cs.cache': 'caches and locality',
    'cs.vm-simd': 'virtual memory and SIMD',
})

lesson(1, 'Inside the CPU', 15, ['cs.cpu'], [
    teach('Fetch, decode, execute', '''
        A CPU repeatedly **fetches** an instruction, **decodes** it, **executes** it and **writes back** results. A **pipeline** overlaps these stages for different instructions, like an assembly line, so ideally one instruction finishes per clock cycle.

        **Branches** (`if`) threaten the pipeline: the CPU **predicts** which way they go and throws away work on a misprediction (~15-20 cycles).
    '''),
    pread('A tiny stack machine', [
        line('program = [("push", 3), ("push", 4), ("add", None), ("push", 2), ("mul", None)]', 'Instructions for a toy CPU.'),
        line('stack = []', ''),
        line('for op, arg in program:', ''),
        line('    if op == "push": stack.append(arg)', ''),
        line('    elif op == "add": stack.append(stack.pop() + stack.pop())', ''),
        line('    elif op == "mul": stack.append(stack.pop() * stack.pop())', ''),
        line('print(stack)', '', ('Result?', ['[14]', '[9]'], 0, '')),
    ]),
    teach('Pipeline throughput', '''
        With k stages, n instructions take about k + n − 1 cycles instead of k·n.
    '''),
    pread('Cycles with and without pipelining', [
        line('k, n = 5, 100', ''),
        line('print("unpipelined:", k * n, "pipelined:", k + n - 1)', '', ('Speed-up roughly?', ['5×', '100×'], 0, '')),
    ]),
    quiz(
        ('What does a pipeline overlap?', ['Stages of different instructions', 'Two programs'], 0, ''),
        ('Cost of a branch misprediction?', ['Discarding pipelined work', 'A crash'], 0, ''),
    ),
    typealong('Toy CPU with registers', '''
        ```
        ```
    ''', ['cs.cpu'], pwalks('', [
        ('Registers and a program', '', 'regs = {"r0": 0, "r1": 0}\nprogram = [("load", "r0", 5), ("load", "r1", 7), ("add", "r0", "r1"), ("print", "r0", None)]\nprint(len(program), "instructions")', ''),
        ('Fetch-decode-execute loop', '', 'pc = 0\nwhile pc < len(program):\n    op, a, b = program[pc]\n    if op == "load":\n        regs[a] = b\n    elif op == "add":\n        regs[a] += regs[b]\n    elif op == "print":\n        print(a, "=", regs[a])\n    pc += 1', '`pc` is the program counter.'),
    ])),
    passign('Branch counter', '''
        Run the toy instructions `[("load", 3), ("dec",), ("jnz",), ("halt",)]` meaning: load a counter, decrement, jump back to `dec` while non-zero. Print how many `dec` instructions execute.
    ''', 'Prints 3', 'program = [("load", 3), ("dec",), ("jnz",), ("halt",)]\npc, counter, decs = 0, 0, 0\nwhile program[pc][0] != "halt":\n    op = program[pc]\n    if op[0] == "load":\n        counter = op[1]\n        pc += 1\n    elif op[0] == "dec":\n        counter -= 1\n        decs += 1\n        pc += 1\n    elif op[0] == "jnz":\n        pc = 1 if counter != 0 else pc + 1\nprint(decs)', ['cs.cpu'], ['Loop while the counter is non-zero.']),
], [('What is a CPU pipeline?', 'Overlapping the stages of consecutive instructions to finish about one per cycle.')])

lesson(2, 'Caches', 15, ['cs.cache'], [
    teach('The memory hierarchy', '''
        Registers (~0 cycles) → L1 (~4) → L2 (~12) → L3 (~40) → RAM (~200) → SSD (~100,000). Caches hold recently used **lines** (64 bytes).

        **Temporal locality**: recently used data is used again. **Spatial locality**: nearby data is used soon. Sequential array scans are fast; random pointer chasing is slow.
    '''),
    pread('A direct-mapped cache simulation', [
        line('def misses(addresses, lines=4, line_size=16):', ''),
        line('    cache, miss = [None] * lines, 0', ''),
        line('    for a in addresses:', ''),
        line('        tag = a // line_size', ''),
        line('        if cache[tag % lines] != tag: cache[tag % lines] = tag; miss += 1', ''),
        line('    return miss', ''),
        line('print(misses(range(0, 64, 4)), misses([0, 64, 0, 64, 0, 64]))', 'Sequential vs two addresses fighting over one slot.', ('Which pattern thrashes?', ['The second', 'The first'], 0, '')),
    ]),
    teach('Row vs column order', '''
        A 2D array stored row by row is cache-friendly when you loop rows outside, columns inside.
    '''),
    pread('Hit rate by access order', [
        line('def hits(order, n=8, line_size=4):', ''),
        line('    last, h = None, 0', ''),
        line('    for r, c in order:', ''),
        line('        line = (r * n + c) // line_size', 'Which cache line the element is in.'),
        line('        h += line == last; last = line', ''),
        line('    return h', ''),
        line('rows = [(r, c) for r in range(8) for c in range(8)]', ''),
        line('cols = [(r, c) for c in range(8) for r in range(8)]', ''),
        line('print(hits(rows), hits(cols))', '', ('Which order reuses lines?', ['Row order', 'Column order'], 0, '')),
    ]),
    quiz(
        ('Size of a typical cache line?', ['64 bytes', '4 KB'], 0, ''),
        ('Spatial locality means?', ['Nearby data is used soon', 'Data is reused soon'], 0, ''),
    ),
    typealong('LRU cache simulation', '''
        ```
        ```
    ''', ['cs.cache'], pwalks('', [
        ('An LRU cache of 3 lines', '', 'from collections import OrderedDict\ncache, hits, misses = OrderedDict(), 0, 0\ncapacity = 3\nprint("capacity", capacity)', ''),
        ('Replay an access trace', '', 'for line in [1, 2, 3, 1, 4, 1, 2, 5, 1]:\n    if line in cache:\n        hits += 1\n        cache.move_to_end(line)\n    else:\n        misses += 1\n        cache[line] = True\n        if len(cache) > capacity:\n            cache.popitem(last=False)\nprint(f"hits {hits}, misses {misses}")', ''),
    ])),
    passign('Average access time', '''
        With a 95% hit rate, 4-cycle hits and 200-cycle misses, print the average access time in cycles.
    ''', 'Prints 13.8', 'print(round(0.95 * 4 + 0.05 * 200, 1))', ['cs.cache'], ['hit_rate × hit + miss_rate × miss.']),
], [('Why are sequential scans fast?', 'They use every byte of each cache line (spatial locality).')])

lesson(3, 'Virtual memory and SIMD', 15, ['cs.vm-simd'], [
    teach('Every process thinks it owns memory', '''
        **Virtual memory** gives each process its own address space, split into **pages** (often 4 KB). A **page table** maps virtual pages to physical frames; the **TLB** caches recent translations. Missing pages cause **page faults** (loaded from disk or allocated).

        **SIMD** (single instruction, multiple data) processes several values per instruction: AVX adds 8 floats at once. NumPy and game engines rely on it.
    '''),
    pread('Translating an address', [
        line('PAGE = 4096', ''),
        line('page_table = {0: 7, 1: 3, 2: 12}', 'virtual page → physical frame'),
        line('def translate(v): page, offset = divmod(v, PAGE); return page_table[page] * PAGE + offset', ''),
        line('print(translate(4100))', '', ('Which page is 4100 in?', ['Page 1', 'Page 4'], 0, '')),
    ]),
    teach('Vectorised thinking', '''
        Operating on whole arrays (instead of element-by-element loops) lets libraries use SIMD.
    '''),
    pread('Batching operations', [
        line('xs = list(range(16))', ''),
        line('lanes = 4', 'Pretend a 4-wide SIMD unit.'),
        line('ops = [xs[i:i + lanes] for i in range(0, len(xs), lanes)]', ''),
        line('print(len(xs), "adds in", len(ops), "SIMD instructions")', '', ('How many instructions?', ['4', '16'], 0, '')),
    ]),
    quiz(
        ('What maps virtual to physical pages?', ['The page table', 'The cache'], 0, ''),
        ('What does SIMD do?', ['One instruction on many values', 'Many threads'], 0, ''),
    ),
    typealong('Page fault counter', '''
        ```
        ```
    ''', ['cs.vm-simd'], pwalks('', [
        ('Two physical frames and a FIFO replacement queue', '', 'from collections import deque\nframes, resident, faults = 2, deque(), 0\nprint("frames:", frames)', ''),
        ('Replay a page reference string', '', 'for page in [0, 1, 0, 2, 0, 3, 1]:\n    if page not in resident:\n        faults += 1\n        resident.append(page)\n        if len(resident) > frames:\n            resident.popleft()\nprint("page faults:", faults)', ''),
    ])),
    passign('Offset', '''
        With 4096-byte pages, print the page number and offset of virtual address 10000 as `page 2 offset 1808`.
    ''', 'Prints page 2 offset 1808', 'page, offset = divmod(10000, 4096)\nprint(f"page {page} offset {offset}")', ['cs.vm-simd'], ['divmod.']),
], [('Why virtual memory?', 'Isolation between processes and a large, simple address space per process.')])
