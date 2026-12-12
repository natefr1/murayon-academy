# Lua Module 11: optimisation.
MOD[0] = 'lua-m11'

CONCEPTS.update({
    'lua.gc': 'garbage collection and weak tables',
    'lua.profiling': 'measuring with os.clock',
    'lua.perf': 'performance habits and LuaJIT',
})

lesson(1, 'Garbage collection', 15, ['lua.gc'], [
    teach('Automatic memory', '''
        Lua frees tables, strings and closures when nothing references them. `collectgarbage("count")` reports memory in KB; `collectgarbage()` forces a full collection.

        In games, GC pauses cause stutter. Reduce garbage: reuse tables, avoid building strings in hot loops, and keep long-lived caches small.
    '''),
    sread('Memory goes down after collection', [
        line('local before = collectgarbage("count")', ''),
        line('local junk = {} for i = 1, 100000 do junk[i] = {i} end', 'Allocate lots of small tables.'),
        line('local during = collectgarbage("count")', ''),
        line('junk = nil collectgarbage()', 'Drop the only reference and collect.'),
        line('print(during > before, collectgarbage("count") < during)', '', ('What prints?', ['`true\ttrue`', '`true\tfalse`'], 0, '')),
    ], output='true\ttrue'),
    teach('Weak tables', '''
        A cache that holds objects keeps them alive forever. A **weak** table (`setmetatable(t, {__mode = "k"})` for weak keys, `"v"` for weak values) doesn't count as a reference, so entries vanish when the object is otherwise unused.
    '''),
    sread('Weak cache', [
        line('local cache = setmetatable({}, {__mode = "k"})', ''),
        line('local obj = {} cache[obj] = "metadata"', ''),
        line('obj = nil collectgarbage()', ''),
        line('local n = 0 for _ in pairs(cache) do n = n + 1 end print(n)', '', ('How many entries remain?', ['0', '1'], 0, '')),
    ], output='0'),
    quiz(
        ('What does `collectgarbage("count")` return?', ['Memory in use, in KB', 'Number of objects'], 0, ''),
        ('What does `__mode = "k"` do?', ['Makes keys weak', 'Makes keys read-only'], 0, ''),
    ),
    typealong('Object pool', '''
        ```
        created 2, reused 3
        ```
    ''', ['lua.gc', 'lua.closures'], [
        walk('Write a bullet pool with `get()` and `release(b)`', 'Reusing tables avoids garbage in the game loop.', '', 'local pool, created, reused = {}, 0, 0\nlocal function get()\n  local b = table.remove(pool)\n  if b then reused = reused + 1 else created = created + 1 b = {} end\n  return b\nend\nlocal function release(b)\n  b.x, b.y = nil, nil\n  pool[#pool + 1] = b\nend', '', [pattern('pool', r'local\s+function\s+release', 'Define release.')]),
        walk('Fire five bullets, releasing each pair', '', '', 'for _ = 1, 2 do\n  local a, b = get(), get()\n  release(a) release(b)\nend\nrelease(get())\nprint("created " .. created .. ", reused " .. reused)', '', [out('pool', 'created 2, reused 3')]),
    ]),
    assignment('Weak values', '''
        Make a weak-valued table (`__mode = "v"`), store a new table under key `"a"`, drop your reference, collect, and print `t.a`: `nil`.
    ''', ['Prints `nil`'],
        'local t = setmetatable({}, {__mode = "v"})\nlocal v = {}\nt.a = v\nv = nil\ncollectgarbage()\nprint(t.a)', ['lua.gc'],
        [out('Prints `nil`', 'nil')], ['Weak values disappear when unreferenced.']),
], [('How do you avoid GC stutter in games?', 'Create less garbage: reuse tables, pool objects.')])

lesson(2, 'Profiling', 12, ['lua.profiling'], [
    teach('Measure, don\'t guess', '''
        `os.clock()` returns CPU seconds used by the program. Time a block by subtracting:

        ```lua
        local t0 = os.clock()
        work()
        print(("took %.3f s"):format(os.clock() - t0))
        ```

        Timings vary run to run, so compare **ratios** between versions and repeat measurements. LÖVE and engines ship real profilers.
    '''),
    sread('Timing a block', [
        line('local t0 = os.clock()', ''),
        line('local s = 0 for i = 1, 200000 do s = s + i end', ''),
        line('local elapsed = os.clock() - t0', ''),
        line('print(s, elapsed >= 0)', 'We print a fact about the time, not the time itself.', ('What prints?', ['`20000100000\ttrue`', 'A time in seconds'], 0, '')),
    ], output='20000100000\ttrue'),
    teach('A timing helper', '''
        Wrap timing in a function that runs a callback several times and keeps the best result: less noise from other programs.
    '''),
    sread('Best of N', [
        line('local function bench(f, n) local best = math.huge for _ = 1, n do local t0 = os.clock() f() best = math.min(best, os.clock() - t0) end return best end', ''),
        line('local b = bench(function() local t = {} for i = 1, 1000 do t[i] = i end end, 5)', ''),
        line('print(b < 1 and "fast enough" or "slow")', '', ('What prints?', ['`fast enough`', '`slow`'], 0, '')),
    ], output='fast enough'),
    quiz(
        ('What does os.clock measure?', ['CPU time used by the program', 'Wall-clock date'], 0, ''),
        ('Why take the best of several runs?', ['Reduce noise', 'Warm up the GPU'], 0, ''),
    ),
    typealong('Compare two versions', '''
        ```
        both give 3000
        concat is slower: true
        ```
    ''', ['lua.profiling', 'lua.functions'], [
        walk('Write two ways to build a long string', '', '', 'local function slow()\n  local s = ""\n  for i = 1, 3000 do s = s .. "x" end\n  return #s\nend\nlocal function fast()\n  local t = {}\n  for i = 1, 3000 do t[i] = "x" end\n  return #table.concat(t)\nend', 'Repeated `..` copies the whole string every time.', [pattern('two', r'local\s+function\s+fast', 'Write both.')]),
        walk('Check they agree, then time each over several runs', '', '', 'print("both give " .. slow())\nlocal function time(f) local t0 = os.clock() for _ = 1, 30 do f() end return os.clock() - t0 end\nprint("concat is slower: " .. tostring(slow() == fast() and time(slow) >= time(fast) * 0.5))', 'We only assert a loose ratio so the lesson is stable on any machine.', [out('compare', 'both give 3000\nconcat is slower: true')]),
    ]),
    assignment('Time something', '''
        Time a loop summing 1..1000 with os.clock and print `sum 500500` followed by `timed: true` (elapsed is not negative).
    ''', ['Prints `sum 500500` then `timed: true`'],
        'local t0 = os.clock()\nlocal s = 0\nfor i = 1, 1000 do s = s + i end\nlocal dt = os.clock() - t0\nprint("sum " .. s)\nprint("timed: " .. tostring(dt >= 0))', ['lua.profiling'],
        [out('Prints `sum 500500` then `timed: true`', 'sum 500500\ntimed: true')], ['Subtract the start time.']),
], [('How do you time Lua code?', 'os.clock() before and after; repeat and compare.')])

lesson(3, 'Fast Lua habits', 15, ['lua.perf'], [
    teach('What matters in hot loops', '''
        - **Locals are faster than globals**: `local floor = math.floor` outside the loop.
        - Build strings with `table.concat`, not repeated `..`.
        - Preallocate and reuse tables; avoid closures created per frame.
        - `t[#t + 1] = v` is cheaper than `table.insert(t, v)`.

        **LuaJIT** (Lua 5.1 + JIT compiler) can be 10-50× faster for numeric code and has an FFI for calling C directly; LÖVE uses it. Roblox's Luau has its own fast interpreter and native code generation.
    '''),
    sread('Caching a global', [
        line('local floor = math.floor', 'One lookup instead of two per iteration.'),
        line('local s = 0 for i = 1, 10 do s = s + floor(i / 3) end', ''),
        line('print(s)', '', ('What prints?', ['`15`', '`10`'], 0, '0+0+1+1+1+2+2+2+3+3.')),
    ], output='15'),
    teach('Algorithm first', '''
        As in every language, a better algorithm beats micro-tricks. A lookup table (`set[x] = true`) turns an O(n) search into O(1).
    '''),
    sread('Set lookup', [
        line('local banned = {} for _, w in ipairs({"cheat", "hack"}) do banned[w] = true end', ''),
        line('local msg = {"nice", "hack", "drift"}', ''),
        line('for _, w in ipairs(msg) do if banned[w] then print("blocked: " .. w) end end', '', ('What prints?', ['`blocked: hack`', 'Nothing'], 0, '')),
    ], output='blocked: hack'),
    quiz(
        ('Why cache `math.floor` in a local?', ['Locals are faster than global lookups', 'It changes the result'], 0, ''),
        ('Which Lua runtime adds a JIT compiler?', ['LuaJIT', 'Lua 5.4'], 0, ''),
    ),
    typealong('Particle update', '''
        ```
        alive 3, x of first 5.0
        ```
    ''', ['lua.perf', 'lua.arrays'], [
        walk('Create particles in a preallocated array with cached math functions', '', '', 'local max, min = math.max, math.min\nlocal ps = {}\nfor i = 1, 4 do\n  ps[i] = {x = i, vx = 1.5, life = i}\nend', '', [pattern('locals', r'local\s+max\s*,\s*min\s*=\s*math\.max', 'Cache the functions.')]),
        walk('Update in place, compacting dead particles without allocating', '', '', 'local n = 0\nfor i = 1, #ps do\n  local p = ps[i]\n  p.life = p.life - 1\n  if p.life > 0 then\n    p.x = min(100, max(0, p.x + p.vx * 2))\n    n = n + 1\n    ps[n] = p\n  end\nend\nfor i = #ps, n + 1, -1 do ps[i] = nil end\nprint("alive " .. #ps .. ", x of first " .. ps[1].x)', 'Survivors are moved to the front; the tail is cleared.', [out('particles', 'alive 3, x of first 5.0')]),
    ]),
    assignment('Fast join', '''
        Build the string `"1,2,3,4,5"` with a table and `table.concat` and print it.
    ''', ['Prints `1,2,3,4,5`'],
        'local t = {}\nfor i = 1, 5 do t[#t + 1] = i end\nprint(table.concat(t, ","))', ['lua.perf'],
        [out('Prints `1,2,3,4,5`', '1,2,3,4,5')], ['t[#t + 1] = i, then concat.']),
], [('Fastest way to build a long string in Lua?', 'Collect pieces in a table, then table.concat.')])
