# Lua Module 10: sandboxing.
MOD[0] = 'lua-m10'

CONCEPTS.update({
    'lua.env': 'environments and _ENV',
    'lua.sandbox': 'sandboxes: allow-listed globals',
    'lua.limits': 'limiting execution with debug.sethook',
})

lesson(1, 'Environments', 15, ['lua.env'], [
    teach('Where globals live', '''
        Global variables are just fields of a table. In Lua 5.4 every chunk sees its globals through `_ENV`; normally `_ENV` is `_G`, the global table.

        `load(code, name, "t", env)` runs code with **its own** environment table: the code can only see what you put in `env`. That's the foundation of sandboxing.
    '''),
    sread('Separate globals', [
        line('local env = {print = print}', ''),
        line('load("speed = 99 print(\'inside:\', speed)", "mod", "t", env)()', ''),
        line('print("outside:", speed, "env:", env.speed)', '', ('What is `speed` outside?', ['nil', '99'], 0, 'The global went into env, not _G.')),
    ], output='inside:\t99\noutside:\tnil\tenv:\t99'),
    teach('Reading through to defaults', '''
        Give the environment a metatable with `__index = safe_globals` so scripts can read allowed functions while their own globals stay separate.
    '''),
    sread('Env with fallback', [
        line('local safe = {print = print, math = math}', ''),
        line('local env = setmetatable({}, {__index = safe})', ''),
        line('load("x = math.floor(7.9) print(x)", "m", "t", env)()', ''),
        line('print(rawget(env, "x"), rawget(env, "math"))', '', ('What prints second?', ['`7\tnil`', '`7\ttable`'], 0, '')),
    ], output='7\n7\tnil'),
    quiz(
        ('What table holds globals normally?', ['`_G`', '`_LOCAL`'], 0, ''),
        ('What does load\'s 4th argument set?', ['The environment the code sees', 'The timeout'], 0, ''),
    ),
    typealong('Isolated mods', '''
        ```
        modA score 10
        modB score 99
        modA still 10
        ```
    ''', ['lua.env', 'lua.load'], [
        walk('Run two mods that both set a global `score`, each in its own env', '', '', 'local a = {print = print}\nlocal b = {print = print}\nload("score = 10 print(\'modA score \' .. score)", "A", "t", a)()\nload("score = 99 print(\'modB score \' .. score)", "B", "t", b)()', '', [out('mods', 'modA score 10\nmodB score 99')]),
        walk('Show modA was not affected', '', '', 'print("modA still " .. a.score)', '', [out('isolated', 'modA score 10\nmodB score 99\nmodA still 10')]),
    ]),
    assignment('Missing function', '''
        Run `load("print(os)", "m", "t", {print = print})()` to show a script with no `os` in its environment: prints `nil`.
    ''', ['Prints `nil`'],
        'load("print(os)", "m", "t", {print = print})()', ['lua.env'],
        [out('Prints `nil`', 'nil')], ['Only print is visible.']),
], [('What is _ENV?', 'The table a chunk uses for its global variables.')])

lesson(2, 'Building a sandbox', 15, ['lua.sandbox'], [
    teach('Allow-list, never block-list', '''
        Untrusted scripts (mods, user formulas) must not reach `os.execute`, `io.open`, `load`, `require`, `debug` or `setmetatable` on your tables. Build the environment from an **allow-list**:

        ```lua
        local safe = {
          print = print, pairs = pairs, ipairs = ipairs, tostring = tostring,
          math = {floor = math.floor, max = math.max, min = math.min},
          string = {format = string.format, upper = string.upper},
        }
        ```

        Copy sub-tables so scripts can't modify the real `math` or `string`.
    '''),
    sread('Blocked access', [
        line('local safe = {print = print, math = {floor = math.floor}}', ''),
        line('local ok, err = pcall(load("os.execute(\'rm -rf /\')", "evil", "t", safe))', ''),
        line('print(ok, err)', '', ('Does the attack run?', ['No: os is nil there', 'Yes'], 0, '')),
    ], output='false\t[string "evil"]:1: attempt to index a nil value (global \'os\')'),
    teach('Text mode only', '''
        The third argument `"t"` refuses precompiled **bytecode**, which can crash the VM if malicious. Always pass `"t"` for untrusted code.
    '''),
    sread('Bytecode refused', [
        line('local bc = string.dump(function() return 1 end)', 'Precompiled code.'),
        line('print(load(bc, "x", "t"))', '', ('What happens?', ['load refuses it', 'It runs'], 0, '')),
    ], output='nil\tattempt to load a binary chunk (mode is \'t\')'),
    quiz(
        ('Should a sandbox use an allow-list?', ['Yes', 'No, a block-list'], 0, ''),
        ('Why pass "t" to load?', ['Refuse binary bytecode', 'Enable tracing'], 0, ''),
    ),
    typealong('Formula sandbox', '''
        ```
        boost(14) = 1.95 bar
        blocked: attempt to index a nil value (global 'io')
        ```
    ''', ['lua.sandbox', 'lua.env', 'lua.errors'], [
        walk('Build an allow-listed environment', '', '', 'local function make_env()\n  return {\n    math = {floor = math.floor, max = math.max, min = math.min},\n    string = {format = string.format},\n    tostring = tostring,\n  }\nend', 'A fresh copy per script.', [pattern('env', r'local\s+function\s+make_env', 'Define make_env.')]),
        walk('Run a safe formula and a hostile one', '', '', 'local function run(src)\n  local f, err = load(src, "formula", "t", make_env())\n  if not f then return nil, err end\n  local ok, res = pcall(f)\n  if not ok then return nil, (res:gsub("^%b[]:%d+: ", "")) end\n  return res\nend\nprint(run("return string.format(\'boost(14) = %.2f bar\', 14 * 0.0689 * 2.02)"))\nlocal _, err = run("return io.open(\'secrets.txt\')")\nprint("blocked: " .. err)', '`%b[]` matches the bracketed chunk name so we can strip it.', [out('sandbox', "boost(14) = 1.95 bar\nblocked: attempt to index a nil value (global 'io')")]),
    ]),
    assignment('Safe math only', '''
        Run `return math.max(3, 9)` in an environment containing only `math = {max = math.max}` and print `9`.
    ''', ['Prints `9`'],
        'local env = {math = {max = math.max}}\nprint(load("return math.max(3, 9)", "m", "t", env)())', ['lua.sandbox'],
        [out('Prints `9`', '9')], ['load(..., "t", env)().']),
], [('Three rules for a Lua sandbox?', 'Allow-list the environment, copy sub-tables, load in "t" mode.')])

lesson(3, 'Limiting execution', 15, ['lua.limits'], [
    teach('Stopping runaway scripts', '''
        A sandboxed `while true do end` still freezes the game. `debug.sethook(fn, "", count)` calls fn every `count` VM instructions; raising an error there aborts the script:

        ```lua
        debug.sethook(function() error("instruction limit", 2) end, "", 1e6)
        local ok, err = pcall(script)
        debug.sethook()   -- remove the hook
        ```

        Memory can be watched with `collectgarbage("count")` (KB). Luau and many engines provide built-in time budgets instead.
    '''),
    sread('Budget exceeded', [
        line('local function limited(f, budget) debug.sethook(function() error("budget exceeded", 0) end, "", budget) local ok, err = pcall(f) debug.sethook() return ok, err end', ''),
        line('print(limited(function() local x = 0 for i = 1, 10 do x = x + i end return x end, 100000))', ''),
        line('print(limited(function() while true do end end, 100000))', '', ('What happens to the infinite loop?', ['It is stopped with an error', 'It hangs'], 0, '')),
    ], output='true\t55\nfalse\tbudget exceeded'),
    teach('Counting work', '''
        A count hook can also **measure**: count how many times it fires to estimate how expensive a script is.
    '''),
    sread('Measuring', [
        line('local ticks = 0', ''),
        line('debug.sethook(function() ticks = ticks + 1 end, "", 1000)', ''),
        line('local s = 0 for i = 1, 100000 do s = s + i end', ''),
        line('debug.sethook()', ''),
        line('print(ticks > 10 and "expensive" or "cheap")', '', ('Roughly how much work?', ['expensive', 'cheap'], 0, '')),
    ], output='expensive'),
    quiz(
        ('What does a count hook do?', ['Calls a function every N instructions', 'Counts lines of code'], 0, ''),
        ('Why remove the hook afterwards?', ['So it does not affect the host', 'It is required to print'], 0, ''),
    ),
    typealong('Mod runner with a budget', '''
        ```
        good-mod: ok (result 5050)
        bad-mod: killed (budget exceeded)
        ```
    ''', ['lua.limits', 'lua.sandbox', 'lua.errors'], [
        walk('Write `run_mod(name, src, budget)` that loads in a sandbox under a hook', '', '', 'local function run_mod(name, src, budget)\n  local f = assert(load(src, name, "t", {}))\n  debug.sethook(function() error("budget exceeded", 0) end, "", budget)\n  local ok, res = pcall(f)\n  debug.sethook()\n  if ok then\n    print(name .. ": ok (result " .. tostring(res) .. ")")\n  else\n    print(name .. ": killed (" .. res .. ")")\n  end\nend', '', [pattern('hook', r'debug\.sethook\(function', 'Set a count hook.')]),
        walk('Run a good and a bad mod', '', '', 'run_mod("good-mod", "local s = 0 for i = 1, 100 do s = s + i end return s", 100000)\nrun_mod("bad-mod", "while true do end", 100000)', '', [out('budget', 'good-mod: ok (result 5050)\nbad-mod: killed (budget exceeded)')]),
    ]),
    assignment('Stop a loop', '''
        Use `debug.sethook` with a budget of 10000 to stop `while true do end` inside pcall, then print `stopped`.
    ''', ['Prints `stopped`'],
        'debug.sethook(function() error("limit", 0) end, "", 10000)\nlocal ok = pcall(function() while true do end end)\ndebug.sethook()\nif not ok then print("stopped") end', ['lua.limits'],
        [out('Prints `stopped`', 'stopped')], ['Remove the hook after pcall.']),
], [('How can Lua stop an infinite loop in a script?', 'A debug.sethook count hook that raises an error.')])
