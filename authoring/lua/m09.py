# Lua Module 9: embedded scripting.
MOD[0] = 'lua-m09'

CONCEPTS.update({
    'lua.embedding': 'how hosts embed Lua: the C API stack',
    'lua.load': 'load: running code from strings',
    'lua.hostapi': 'designing a host API for scripts',
})

lesson(1, 'Lua inside a host', 15, ['lua.embedding'], [
    teach('Why engines embed Lua', '''
        A game or app written in C/C++/Rust embeds the Lua interpreter so designers and modders can change behaviour without recompiling. The host talks to Lua through a **virtual stack**:

        ```c
        lua_State *L = luaL_newstate();
        luaL_openlibs(L);
        lua_getglobal(L, "on_hit");     // push the function
        lua_pushinteger(L, 25);         // push an argument
        lua_pcall(L, 1, 1, 0);          // call: 1 arg, 1 result
        int hp = lua_tointeger(L, -1);  // read the result from the top
        ```

        Index -1 is the top of the stack. The C side can also register functions that scripts call.
    '''),
    sread('Script side of that call', [
        line('function on_hit(damage) local hp = 100 - damage return hp end', 'A global the host looks up by name.'),
        line('print(on_hit(25))', 'Here we call it ourselves, as the host would.', ('What would the host read from the stack?', ['75', '25'], 0, '')),
    ], output='75'),
    teach('Simulating the stack', '''
        The stack is just push, pop and index-from-top. Modelling it in Lua helps the C API make sense.
    '''),
    sread('A toy stack', [
        line('local stack = {}', ''),
        line('local function push(v) stack[#stack + 1] = v end', ''),
        line('local function at(i) return i < 0 and stack[#stack + 1 + i] or stack[i] end', 'Negative indexes count from the top, like the C API.'),
        line('push("on_hit") push(25) print(at(-1), at(1), #stack)', '', ('What prints?', ['`25\ton_hit\t2`', '`on_hit\t25\t2`'], 0, '')),
    ], output='25\ton_hit\t2'),
    quiz(
        ('How do C and Lua exchange values?', ['Through a virtual stack', 'Shared global memory'], 0, ''),
        ('In the C API, what is index -1?', ['The top of the stack', 'The bottom'], 0, ''),
    ),
    typealong('Host callback', '''
        ```
        host: calling on_lap(3, 61.4)
        script: lap 3 in 61.4
        host: script returned PB
        ```
    ''', ['lua.embedding', 'lua.functions'], [
        walk('Define the script\'s global `on_lap`', '', '', 'function on_lap(n, t)\n  print("script: lap " .. n .. " in " .. t)\n  if t < 62 then return "PB" end\n  return "slow"\nend', '', [pattern('global', r'^function\s+on_lap', 'Define a global function.')]),
        walk('Act as the host: look up the global by name and call it', '`_G` is the table of globals.', '', 'local fn = _G["on_lap"]\nprint("host: calling on_lap(3, 61.4)")\nlocal result = fn(3, 61.4)\nprint("host: script returned " .. result)', '', [out('host', 'host: calling on_lap(3, 61.4)\nscript: lap 3 in 61.4\nhost: script returned PB')]),
    ]),
    assignment('Optional hook', '''
        A host calls `on_start` only if the script defined it. Without defining it, print `no on_start hook` using `if _G.on_start then ... else ... end`.
    ''', ['Prints `no on_start hook`'],
        'if _G.on_start then\n  on_start()\nelse\n  print("no on_start hook")\nend', ['lua.embedding'],
        [out('Prints `no on_start hook`', 'no on_start hook')], ['Missing globals are nil.']),
], [('Why embed Lua in an engine?', 'So behaviour can change through scripts without recompiling the host.')])

lesson(2, 'Running code with load', 12, ['lua.load'], [
    teach('Code as data', '''
        `load(text)` compiles a string into a function (or returns `nil, err`). Hosts use it to run mod files and console commands:

        ```lua
        local f, err = load("return 2 + 3")
        print(f())        -- 5
        ```

        Always check `err`: user code can have syntax errors. Run it with `pcall` to catch runtime errors.
    '''),
    sread('load', [
        line('local f = load("return 6 * 7")', ''),
        line('print(f())', ''),
        line('print(load("return +"))', 'Syntax error: nil and a message.', ('What is the first value?', ['`nil`', '`false`'], 0, '')),
    ], output='42\nnil\t[string "return +"]:1: unexpected symbol near \'+\''),
    teach('A developer console', '''
        A console reads a line, wraps it in `return ...` so expressions show their value, and runs it with pcall.
    '''),
    sread('Console', [
        line('local function run(line) local f, err = load("return " .. line) if not f then return "syntax error" end local ok, res = pcall(f) return ok and tostring(res) or "error: " .. res end', ''),
        line('print(run("1 + 1")) print(run("1 +")) print(run("nil + 1"))', '', ('What prints second?', ['`syntax error`', '`2`'], 0, '')),
    ], output='2\nsyntax error\nerror: [string "return nil + 1"]:1: attempt to perform arithmetic on a nil value'),
    quiz(
        ('What does load return on a syntax error?', ['nil and a message', 'It raises an error'], 0, ''),
        ('Why wrap loaded code in pcall?', ['To catch runtime errors', 'To make it faster'], 0, ''),
    ),
    typealong('Formula runner', '''
        ```
        hp = 270
        torque = 240
        bad: syntax error
        ```
    ''', ['lua.load', 'lua.errors'], [
        walk('Write `eval(expr)` that loads `"return " .. expr` safely', '', '', 'local function eval(expr)\n  local f = load("return " .. expr)\n  if not f then return nil, "syntax error" end\n  local ok, v = pcall(f)\n  if not ok then return nil, "runtime error" end\n  return v\nend', '', [pattern('eval', r'local\s+function\s+eval', 'Define eval.')]),
        walk('Evaluate three formulas from a "tuning file"', '', '', 'for _, item in ipairs({{"hp", "200 * 1.35"}, {"torque", "160 * 1.5"}, {"bad", "10 *"}}) do\n  local v, err = eval(item[2])\n  if v then print(item[1] .. " = " .. string.format("%.0f", v)) else print(item[1] .. ": " .. err) end\nend', '', [out('formulas', 'hp = 270\ntorque = 240\nbad: syntax error')]),
    ]),
    assignment('Count valid', '''
        Count how many of `{"1+1", "2*", "3"}` compile with `load("return " .. s)` and print `2`.
    ''', ['Prints `2`'],
        'local n = 0\nfor _, s in ipairs({"1+1", "2*", "3"}) do\n  if load("return " .. s) then n = n + 1 end\nend\nprint(n)', ['lua.load'],
        [out('Prints `2`', '2')], ['load returns nil for bad code.']),
], [('What does load do?', 'Compiles a string of Lua into a function.')])

lesson(3, 'Designing a host API', 15, ['lua.hostapi'], [
    teach('A small, stable surface', '''
        Good scripting APIs:

        - expose a few **verbs** (`spawn`, `play_sound`, `on("event", fn)`), not engine internals
        - use **events/callbacks** so scripts react instead of polling
        - validate arguments at the boundary and give clear errors
        - version the API so old mods keep working
    '''),
    sread('Event bus', [
        line('local handlers = {}', ''),
        line('local function on(ev, fn) handlers[ev] = handlers[ev] or {} table.insert(handlers[ev], fn) end', ''),
        line('local function emit(ev, ...) for _, fn in ipairs(handlers[ev] or {}) do fn(...) end end', ''),
        line('on("lap", function(n) print("HUD: lap " .. n) end) on("lap", function(n) print("audio: beep") end)', ''),
        line('emit("lap", 2) emit("crash")', 'No crash handlers: nothing happens.', ('How many lines print?', ['2', '3'], 0, '')),
    ], output='HUD: lap 2\naudio: beep'),
    teach('Validating at the boundary', '''
        Check types where script calls enter the host and raise errors that point at the **script's** line (`error(msg, 2)`), not the engine's.
    '''),
    sread('Argument checks', [
        line('local function spawn(kind, x) if type(kind) ~= "string" then error("spawn: kind must be a string", 2) end return kind .. "@" .. x end', ''),
        line('print(spawn("cone", 5))', ''),
        line('print(select(2, pcall(spawn, 42, 1)))', '', ('What is the message about?', ['kind must be a string', 'x is nil'], 0, '')),
    ], output='cone@5\nspawn: kind must be a string'),
    quiz(
        ('Why use events instead of polling?', ['Scripts react only when something happens', 'Polling is impossible in Lua'], 0, ''),
        ('Why `error(msg, 2)`?', ['The error points at the caller', 'It retries twice'], 0, ''),
    ),
    typealong('Mod API', '''
        ```
        [mod] loaded drift-scoring
        [mod] drift score +120
        [mod] drift score +80
        total drift score 200
        ```
    ''', ['lua.hostapi', 'lua.load', 'lua.closures'], [
        walk('Build the host API: `on`, `emit` and a `log` function', '', '', 'local handlers = {}\nlocal api = {}\nfunction api.on(ev, fn)\n  handlers[ev] = handlers[ev] or {}\n  table.insert(handlers[ev], fn)\nend\nfunction api.log(msg) print("[mod] " .. msg) end\nlocal function emit(ev, ...)\n  for _, fn in ipairs(handlers[ev] or {}) do fn(...) end\nend', '', [pattern('api', r'function\s+api\.on', 'Define api.on.')]),
        walk('Load a mod from a string, giving it only the API, then emit events', '`load`\'s 4th argument is the environment the code sees.', '', 'local mod_src = [[\nlocal total = 0\napi.log("loaded drift-scoring")\napi.on("drift", function(pts)\n  total = total + pts\n  api.log("drift score +" .. pts)\nend)\napi.on("finish", function() print("total drift score " .. total) end)\n]]\nload(mod_src, "mod", "t", {api = api, print = print})()\nemit("drift", 120)\nemit("drift", 80)\nemit("finish")', '', [out('mod', '[mod] loaded drift-scoring\n[mod] drift score +120\n[mod] drift score +80\ntotal drift score 200')]),
    ]),
    assignment('Once handler', '''
        Using an event bus, register a handler for `start` that prints `go`, emit `start` twice, and print `go` twice.
    ''', ['Prints `go` twice'],
        'local handlers = {}\nlocal function on(ev, fn)\n  handlers[ev] = handlers[ev] or {}\n  table.insert(handlers[ev], fn)\nend\nlocal function emit(ev)\n  for _, fn in ipairs(handlers[ev] or {}) do fn() end\nend\non("start", function() print("go") end)\nemit("start")\nemit("start")', ['lua.hostapi'],
        [out('Prints `go` twice', 'go\ngo')], ['Handlers stay registered.']),
], [('What makes a good scripting API?', 'A small set of verbs, events, validation at the boundary, and versioning.')])
