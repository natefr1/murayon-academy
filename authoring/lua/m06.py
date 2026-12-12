# Lua Module 6: coroutines.
MOD[0] = 'lua-m06'

CONCEPTS.update({
    'lua.coroutines': 'coroutines: create, resume, yield',
    'lua.generators': 'generators with coroutine.wrap',
    'lua.scheduler': 'cooperative schedulers',
})

lesson(1, 'Coroutines', 15, ['lua.coroutines'], [
    teach('Functions that pause', '''
        A **coroutine** is a function that can stop in the middle (`yield`) and continue later (`resume`):

        ```lua
        local co = coroutine.create(function()
          print("step 1")
          coroutine.yield()
          print("step 2")
        end)
        coroutine.resume(co)   -- step 1
        coroutine.resume(co)   -- step 2
        ```

        Only one runs at a time: it's cooperative, not parallel. `coroutine.status(co)` is `suspended`, `running` or `dead`.
    '''),
    sread('Pausing', [
        line('local co = coroutine.create(function() print("warm up") coroutine.yield() print("race") end)', ''),
        line('coroutine.resume(co)', ''),
        line('print(coroutine.status(co))', '', ('What prints?', ['`suspended`', '`dead`'], 0, '')),
        line('coroutine.resume(co) print(coroutine.status(co))', ''),
    ], output='warm up\nsuspended\nrace\ndead'),
    teach('Passing values', '''
        Values flow both ways: `yield(x)` hands x to the `resume` caller; arguments to the next `resume` become yield's return values.
    '''),
    sread('Two-way values', [
        line('local co = coroutine.create(function(a) local b = coroutine.yield(a * 2) return a + b end)', ''),
        line('print(coroutine.resume(co, 5))', ''),
        line('print(coroutine.resume(co, 10))', '', ('What prints?', ['`true\t15`', '`true\t10`'], 0, '')),
    ], output='true\t10\ntrue\t15'),
    quiz(
        ('Do coroutines run in parallel?', ['No, cooperatively, one at a time', 'Yes'], 0, ''),
        ('Status after the function finishes?', ['`dead`', '`suspended`'], 0, ''),
    ),
    typealong('Traffic light', '''
        ```
        green
        yellow
        red
        ```
    ''', ['lua.coroutines', 'lua.control'], [
        walk('Create a coroutine that yields each colour', '', '', 'local light = coroutine.create(function()\n  for _, c in ipairs({"green", "yellow", "red"}) do\n    coroutine.yield(c)\n  end\nend)', '', [pattern('co', r'coroutine\.create', 'Create the coroutine.')]),
        walk('Resume it three times, printing each colour', '', '', 'for _ = 1, 3 do\n  local _, colour = coroutine.resume(light)\n  print(colour)\nend', '', [out('light', 'green\nyellow\nred')]),
    ]),
    assignment('Ticker', '''
        Make a coroutine that yields 1, 2, 3 and print each resumed value, then print the final status `dead` after one more resume.
    ''', ['Prints 1, 2, 3, then `dead`'],
        'local co = coroutine.create(function()\n  for i = 1, 3 do coroutine.yield(i) end\nend)\nfor _ = 1, 3 do\n  local _, v = coroutine.resume(co)\n  print(v)\nend\ncoroutine.resume(co)\nprint(coroutine.status(co))', ['lua.coroutines'],
        [out('Prints 1, 2, 3, then `dead`', '1\n2\n3\ndead')], ['The fourth resume lets the function finish.']),
], [('What does coroutine.yield do?', 'Pauses the coroutine and returns values to resume.')])

lesson(2, 'Generators', 12, ['lua.generators'], [
    teach('coroutine.wrap', '''
        `coroutine.wrap(f)` returns a plain function: each call resumes the coroutine and returns what it yields. That's a perfect **iterator** for a `for` loop:

        ```lua
        local function range(n)
          return coroutine.wrap(function()
            for i = 1, n do coroutine.yield(i) end
          end)
        end
        for i in range(3) do print(i) end
        ```
    '''),
    sread('Even numbers', [
        line('local function evens(limit) return coroutine.wrap(function() for i = 2, limit, 2 do coroutine.yield(i) end end) end', ''),
        line('for n in evens(6) do io.write(n, " ") end print()', '', ('What prints?', ['`2 4 6 `', '`1 2 3 `'], 0, '')),
    ], output='2 4 6 '),
    teach('Infinite sequences', '''
        A generator can run forever; the caller stops when it has enough. Nothing is computed until asked for.
    '''),
    sread('Fibonacci', [
        line('local fib = coroutine.wrap(function() local a, b = 0, 1 while true do coroutine.yield(a) a, b = b, a + b end end)', ''),
        line('for _ = 1, 8 do io.write(fib(), " ") end print()', '', ('What is the 8th number?', ['13', '21'], 0, '')),
    ], output='0 1 1 2 3 5 8 13 '),
    quiz(
        ('What does coroutine.wrap return?', ['A function that resumes the coroutine', 'A thread object'], 0, ''),
        ('Is an infinite generator a problem?', ['No, values are produced only when asked', 'Yes, it hangs'], 0, ''),
    ),
    typealong('Lap generator', '''
        ```
        lap 1: 61.0
        lap 2: 60.5
        lap 3: 60.0
        ```
    ''', ['lua.generators', 'lua.coroutines'], [
        walk('Write `laps(start, drop, n)` yielding n lap times that improve by `drop`', '', '', 'local function laps(start, drop, n)\n  return coroutine.wrap(function()\n    for i = 1, n do\n      coroutine.yield(i, start - (i - 1) * drop)\n    end\n  end)\nend', '', [pattern('wrap', r'coroutine\.wrap', 'Use coroutine.wrap.')]),
        walk('Loop over three laps', '', '', 'for i, t in laps(61.0, 0.5, 3) do\n  print(string.format("lap %d: %.1f", i, t))\nend', '', [out('laps', 'lap 1: 61.0\nlap 2: 60.5\nlap 3: 60.0')]),
    ]),
    assignment('Words generator', '''
        Write a generator `words(s)` with coroutine.wrap that yields each word (`for w in s:gmatch("%a+") do coroutine.yield(w) end`). Print the words of `"boost and spool"` joined by `|`.
    ''', ['Prints `boost|and|spool`'],
        'local function words(s)\n  return coroutine.wrap(function()\n    for w in s:gmatch("%a+") do coroutine.yield(w) end\n  end)\nend\nlocal out = {}\nfor w in words("boost and spool") do out[#out + 1] = w end\nprint(table.concat(out, "|"))', ['lua.generators'],
        [out('Prints `boost|and|spool`', 'boost|and|spool')], ['Collect into a table, then concat.']),
], [('Why use coroutines as iterators?', 'They keep their place between calls without manual state.')])

lesson(3, 'A cooperative scheduler', 15, ['lua.scheduler'], [
    teach('Many tasks, one thread', '''
        Game engines run hundreds of scripts per frame with coroutines. A **scheduler** keeps a list of coroutines and resumes each in turn; a task yields to give others a go. A task that never yields blocks everything.

        ```lua
        while #tasks > 0 do
          for i = #tasks, 1, -1 do
            local co = tasks[i]
            coroutine.resume(co)
            if coroutine.status(co) == "dead" then table.remove(tasks, i) end
          end
        end
        ```
    '''),
    sread('Round robin', [
        line('local tasks = {}', ''),
        line('local function spawn(name, n) tasks[#tasks + 1] = coroutine.create(function() for i = 1, n do print(name .. " " .. i) coroutine.yield() end end) end', ''),
        line('spawn("A", 2) spawn("B", 2)', ''),
        line('while #tasks > 0 do local live = {} for _, co in ipairs(tasks) do coroutine.resume(co) if coroutine.status(co) ~= "dead" then live[#live + 1] = co end end tasks = live end', ''),
    ], output='A 1\nB 1\nA 2\nB 2', intro='Each task prints, then yields to let the next one run.'),
    teach('Waiting', '''
        Tasks often wait for time: yield the number of ticks to sleep, and the scheduler skips the task until then. This is how `wait(1)` works in Roblox-style scripts.
    '''),
    sread('Sleeping tasks', [
        line('local tick, sleeping = 0, {}', ''),
        line('local co = coroutine.create(function() print("t" .. tick .. ": start") coroutine.yield(2) print("t" .. tick .. ": resumed") end)', ''),
        line('local _, wait = coroutine.resume(co) local wake = tick + wait', ''),
        line('while coroutine.status(co) ~= "dead" do tick = tick + 1 if tick >= wake then coroutine.resume(co) end end', '', ('At which tick does it resume?', ['2', '1'], 0, '')),
    ], output='t0: start\nt2: resumed'),
    quiz(
        ('What happens if a task never yields?', ['Everything else is blocked', 'The scheduler skips it'], 0, ''),
        ('How does a task ask to sleep?', ['It yields the number of ticks', 'It calls os.sleep'], 0, ''),
    ),
    typealong('Pit crew scheduler', '''
        ```
        tick 1: tires working
        tick 1: fuel working
        tick 2: tires done
        tick 2: fuel working
        tick 3: fuel done
        ```
    ''', ['lua.scheduler', 'lua.coroutines', 'lua.closures'], [
        walk('Write `job(name, ticks)` returning a coroutine that works for `ticks` ticks', '', '', 'local tick = 0\nlocal function job(name, ticks)\n  return coroutine.create(function()\n    for i = 1, ticks do\n      if i < ticks then print("tick " .. tick .. ": " .. name .. " working")\n      else print("tick " .. tick .. ": " .. name .. " done") end\n      coroutine.yield()\n    end\n  end)\nend', '', [pattern('job', r'local\s+function\s+job', 'Define job.')]),
        walk('Run tires (2 ticks) and fuel (3 ticks) round robin', '', '', 'local tasks = {job("tires", 2), job("fuel", 3)}\nwhile #tasks > 0 do\n  tick = tick + 1\n  local live = {}\n  for _, co in ipairs(tasks) do\n    coroutine.resume(co)\n    if coroutine.status(co) ~= "dead" then live[#live + 1] = co end\n  end\n  tasks = live\nend', 'A finished job still needs one more resume to reach "dead", which happens silently on the next tick.', [out('pit', 'tick 1: tires working\ntick 1: fuel working\ntick 2: tires done\ntick 2: fuel working\ntick 3: fuel done')]),
    ]),
    assignment('Two counters', '''
        Run two coroutines round robin: one prints `x1`, `x2`; the other prints `y1`. Expected order: `x1 y1 x2` on separate lines.
    ''', ['Prints `x1`, `y1`, `x2`'],
        'local function task(name, n)\n  return coroutine.create(function()\n    for i = 1, n do\n      print(name .. i)\n      coroutine.yield()\n    end\n  end)\nend\nlocal tasks = {task("x", 2), task("y", 1)}\nwhile #tasks > 0 do\n  local live = {}\n  for _, co in ipairs(tasks) do\n    coroutine.resume(co)\n    if coroutine.status(co) ~= "dead" then live[#live + 1] = co end\n  end\n  tasks = live\nend', ['lua.scheduler'],
        [out('Prints `x1`, `y1`, `x2`', 'x1\ny1\nx2')], ['Same loop as the walkthrough.']),
], [('What is cooperative multitasking?', 'Tasks voluntarily yield so others can run.')])
