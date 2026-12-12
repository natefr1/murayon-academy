# Lua Module 12: game ecosystems.
MOD[0] = 'lua-m12'

CONCEPTS.update({
    'lua.luau': 'Luau differences: types, compound ops, continue',
    'lua.modding': 'mod loading, load order and hooks',
    'lua.capstone': 'a scripted game system',
})

lesson(1, 'Lua vs Luau', 15, ['lua.luau'], [
    teach('Roblox\'s dialect', '''
        **Luau** (Roblox) starts from Lua 5.1 and adds:

        | Luau | Lua 5.4 equivalent |
        |---|---|
        | `x += 1` | `x = x + 1` |
        | `continue` | `goto continue` |
        | `local n: number = 5` | no type annotations |
        | `` `hi {name}` `` string interpolation | `"hi " .. name` |
        | `task.wait(1)` | your own scheduler |

        Lua 5.4 has things Luau lacks: integers vs floats, `//`, `goto`, `<const>` locals. Knowing both lets you move between Roblox, LÖVE, Neovim and engine scripting.
    '''),
    sread('goto continue (5.4)', [
        line('for i = 1, 5 do if i % 2 == 0 then goto continue end io.write(i, " ") ::continue:: end print()', 'What Luau writes as `continue`.', ('What prints?', ['`1 3 5 `', '`2 4 `'], 0, '')),
        line('local MAX <const> = 7500 print(MAX)', '`<const>` locals can\'t be reassigned.'),
    ], output='1 3 5 \n7500'),
    teach('Integers in 5.4', '''
        Lua 5.4 keeps integers and floats separate: `3 // 2` is `1`, `3 / 2` is `1.5`, `math.type(3)` is `"integer"`. Luau has only one number type (a double).
    '''),
    sread('math.type', [
        line('print(math.type(3), math.type(3.0), 7 // 2, 2^53 == 2^53 + 1)', '', ('What is math.type(3.0)?', ['`float`', '`integer`'], 0, '')),
    ], output='integer\tfloat\t3\ttrue'),
    quiz(
        ('How does Lua 5.4 write Luau\'s `x += 1`?', ['`x = x + 1`', '`x += 1`'], 0, ''),
        ('Which has separate integer and float types?', ['Lua 5.4', 'Luau'], 0, ''),
    ),
    typealong('Port Luau to Lua', '''
        ```
        3 targets hit, score 300
        ```
    ''', ['lua.luau', 'lua.control'], [
        walk('Translate `local score: number = 0` and a list of hits', '', '', 'local score = 0\nlocal hits = {true, false, true, true}', '', [pattern('score', r'local\s+score\s*=\s*0', 'No type annotation in Lua 5.4.')]),
        walk('Translate the loop that uses `continue` and `score += 100`', '', '', 'local count = 0\nfor _, hit in ipairs(hits) do\n  if not hit then goto continue end\n  score = score + 100\n  count = count + 1\n  ::continue::\nend\nprint(count .. " targets hit, score " .. score)', '', [out('port', '3 targets hit, score 300')]),
    ]),
    assignment('Interpolation by hand', '''
        Luau's `` `{name} ran {laps} laps` `` becomes `string.format` in Lua 5.4. With `name = "Ava"` and `laps = 12`, print `Ava ran 12 laps`.
    ''', ['Prints `Ava ran 12 laps`'],
        'local name, laps = "Ava", 12\nprint(string.format("%s ran %d laps", name, laps))', ['lua.luau'],
        [out('Prints `Ava ran 12 laps`', 'Ava ran 12 laps')], ['%s and %d.']),
], [('Name two Luau additions missing from Lua 5.4.', 'Compound assignment (+=) and continue; also type annotations.')])

lesson(2, 'Mod loading', 15, ['lua.modding'], [
    teach('Many mods, one game', '''
        A mod loader:

        1. discovers mods and reads their **manifests** (name, version, dependencies)
        2. sorts them so dependencies load first (**topological sort**)
        3. loads each in its own sandbox and registers its hooks

        Hooks let mods change behaviour without editing each other: each hook is a list of functions the game calls in order.
    '''),
    sread('Dependency order', [
        line('local mods = {ui = {"core"}, core = {}, cars = {"core", "ui"}}', 'Each mod lists what it needs.'),
        line('local order, seen = {}, {}', ''),
        line('local function visit(m) if seen[m] then return end seen[m] = true for _, dep in ipairs(mods[m]) do visit(dep) end order[#order + 1] = m end', 'Depth-first: dependencies are added before the mod.'),
        line('for _, m in ipairs({"cars", "ui", "core"}) do visit(m) end', ''),
        line('print(table.concat(order, " -> "))', '', ('What loads first?', ['`core`', '`cars`'], 0, '')),
    ], output='core -> ui -> cars'),
    teach('Filter hooks', '''
        A **filter** hook passes a value through every mod in turn, each returning a modified value: perfect for "modify car stats" or "change the price".
    '''),
    sread('Stat filters', [
        line('local filters = {function(hp) return hp + 50 end, function(hp) return hp * 1.1 end}', 'Two mods tweak horsepower.'),
        line('local hp = 200 for _, f in ipairs(filters) do hp = f(hp) end', ''),
        line('print(string.format("%.0f", hp))', '', ('What prints?', ['`275`', '`270`'], 0, '(200 + 50) × 1.1.')),
    ], output='275'),
    quiz(
        ('Why sort mods topologically?', ['So dependencies load first', 'Alphabetical order'], 0, ''),
        ('What does a filter hook do?', ['Passes a value through each mod in turn', 'Removes mods'], 0, ''),
    ),
    typealong('Mod loader', '''
        ```
        load core 1.0
        load turbo-pack 0.3
        RX-7 hp: 200 -> 260
        ```
    ''', ['lua.modding', 'lua.sandbox', 'lua.hostapi'], [
        walk('Define two mod sources with manifests and a filter hook API', '', '', 'local hooks = {car_hp = {}}\nlocal api = {\n  filter = function(name, fn) table.insert(hooks[name], fn) end,\n}\nlocal mods = {\n  {name = "turbo-pack", version = "0.3", deps = {"core"}, src = "api.filter(\'car_hp\', function(hp) return hp + 60 end)"},\n  {name = "core", version = "1.0", deps = {}, src = ""},\n}', '', [pattern('mods', r'local\s+mods\s*=', 'Define the mods.')]),
        walk('Order by dependencies, load each sandboxed, then apply the filter', '', '', 'local byname, done = {}, {}\nfor _, m in ipairs(mods) do byname[m.name] = m end\nlocal function load_mod(m)\n  if done[m.name] then return end\n  done[m.name] = true\n  for _, d in ipairs(m.deps) do load_mod(byname[d]) end\n  print("load " .. m.name .. " " .. m.version)\n  assert(load(m.src, m.name, "t", {api = api}))()\nend\nfor _, m in ipairs(mods) do load_mod(m) end\nlocal hp = 200\nfor _, f in ipairs(hooks.car_hp) do hp = f(hp) end\nprint("RX-7 hp: 200 -> " .. hp)', '', [out('loader', 'load core 1.0\nload turbo-pack 0.3\nRX-7 hp: 200 -> 260')]),
    ]),
    assignment('Load order', '''
        With `deps = {app = {"lib"}, lib = {"base"}, base = {}}`, visit `app` depth-first and print the load order: `base lib app`.
    ''', ['Prints `base lib app`'],
        'local deps = {app = {"lib"}, lib = {"base"}, base = {}}\nlocal order, seen = {}, {}\nlocal function visit(m)\n  if seen[m] then return end\n  seen[m] = true\n  for _, d in ipairs(deps[m]) do visit(d) end\n  order[#order + 1] = m\nend\nvisit("app")\nprint(table.concat(order, " "))', ['lua.modding'],
        [out('Prints `base lib app`', 'base lib app')], ['Add the mod after its dependencies.']),
], [('What does a mod manifest contain?', 'Name, version and dependencies.')])

lesson(3, 'Capstone: a scripted race', 20, ['lua.capstone'], [
    teach('Everything together', '''
        The capstone combines the course: classes for cars, a fixed-timestep loop, an FSM for race states, an event bus, and a sandboxed mod that reacts to events. This is how real engines split work between host code and scripts.
    '''),
    sread('Race FSM', [
        line('local race = {grid = {go = "racing"}, racing = {finish = "done"}}', ''),
        line('local s = "grid" s = race[s].go print(s)', '', ('What prints?', ['`racing`', '`grid`'], 0, '')),
    ], output='racing'),
    teach('Deterministic simulation', '''
        Fixed timesteps and no randomness make a simulation **deterministic**: the same inputs give the same results, which makes replays, networking and tests possible.
    '''),
    sread('Same inputs, same result', [
        line('local function sim(speed) local x = 0 for _ = 1, 10 do x = x + speed * 0.1 end return x end', ''),
        line('print(sim(50) == sim(50), string.format("%.1f", sim(50)))', '', ('Is it repeatable?', ['Yes', 'No'], 0, '')),
    ], output='true\t50.0'),
    quiz(
        ('Why keep simulations deterministic?', ['Replays, networking and tests', 'Better graphics'], 0, ''),
        ('What connects mods to game events?', ['An event bus', 'Global variables'], 0, ''),
    ),
    typealong('Drag race', '''
        ```
        race: racing
        [commentary] RX-7 crosses 400 m at t=5.5
        [commentary] S13 crosses 400 m at t=6.3
        race: done
        winner: RX-7
        ```
    ''', ['lua.capstone', 'lua.classes', 'lua.fsm', 'lua.hostapi', 'lua.sandbox', 'lua.gameloop'], [
        walk('A Car class with `update(dt)`', '', '', 'local Car = {}\nCar.__index = Car\nfunction Car.new(name, accel)\n  return setmetatable({name = name, accel = accel, v = 0, x = 0, done = false}, Car)\nend\nfunction Car:update(dt)\n  self.v = self.v + self.accel * dt\n  self.x = self.x + self.v * dt\nend', '', [pattern('car', r'function\s+Car:update', 'Define Car:update.')]),
        walk('Event bus, race FSM, and a sandboxed commentary mod', '', '', 'local handlers = {}\nlocal function on(ev, fn) handlers[ev] = handlers[ev] or {} table.insert(handlers[ev], fn) end\nlocal function emit(ev, ...) for _, fn in ipairs(handlers[ev] or {}) do fn(...) end end\nlocal fsm = {grid = {go = "racing"}, racing = {finish = "done"}}\nlocal state = "grid"\nlocal function event(ev)\n  state = fsm[state][ev] or state\n  print("race: " .. state)\nend\nlocal mod = "on(\'cross\', function(name, t) print(string.format(\'[commentary] %s crosses 400 m at t=%.1f\', name, t)) end)"\nassert(load(mod, "commentary", "t", {on = on, print = print, string = {format = string.format}}))()', '', [pattern('mod', r'load\(mod,', 'Load the mod sandboxed.')]),
        walk('Run the fixed-step race until both cars finish', '', '', 'local cars = {Car.new("RX-7", 26), Car.new("S13", 20)}\nlocal t, DT, winner = 0, 0.1, nil\nevent("go")\nwhile state == "racing" do\n  t = t + DT\n  local finished = 0\n  for _, c in ipairs(cars) do\n    if not c.done then\n      c:update(DT)\n      if c.x >= 400 then\n        c.done = true\n        winner = winner or c.name\n        emit("cross", c.name, t)\n      end\n    end\n    if c.done then finished = finished + 1 end\n  end\n  if finished == #cars then event("finish") end\nend\nprint("winner: " .. winner)', '', [out('race', 'race: racing\n[commentary] RX-7 crosses 400 m at t=5.5\n[commentary] S13 crosses 400 m at t=6.3\nrace: done\nwinner: RX-7')]),
    ]),
    assignment('Lap counter mod', '''
        With an event bus, load a sandboxed mod that counts `lap` events and prints `laps: 3` when it receives `finish`. Emit `lap` three times, then `finish`.
    ''', ['Prints `laps: 3`'],
        'local handlers = {}\nlocal function on(ev, fn)\n  handlers[ev] = handlers[ev] or {}\n  table.insert(handlers[ev], fn)\nend\nlocal function emit(ev)\n  for _, fn in ipairs(handlers[ev] or {}) do fn() end\nend\nlocal src = "local n = 0 on(\'lap\', function() n = n + 1 end) on(\'finish\', function() print(\'laps: \' .. n) end)"\nassert(load(src, "laps", "t", {on = on, print = print}))()\nfor _ = 1, 3 do emit("lap") end\nemit("finish")', ['lua.capstone'],
        [out('Prints `laps: 3`', 'laps: 3')], ['The mod keeps its own local counter.']),
], [('How do engines split work between host and scripts?', 'The host runs the loop and physics; scripts react to events through a small API.')])
