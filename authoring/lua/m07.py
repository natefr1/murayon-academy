# Lua Module 7: game programming.
MOD[0] = 'lua-m07'

CONCEPTS.update({
    'lua.gameloop': 'the game loop and delta time',
    'lua.physics': 'simple physics: velocity, gravity, collisions',
    'lua.entities': 'entities, components and input mapping',
})

lesson(1, 'The game loop', 15, ['lua.gameloop'], [
    teach('update, draw, repeat', '''
        Every game runs a loop: read input → **update** the world → **draw** it, many times a second. Frameworks like LÖVE call your functions for you:

        ```lua
        function love.update(dt) player.x = player.x + player.speed * dt end
        function love.draw() love.graphics.rectangle("fill", player.x, 100, 20, 20) end
        ```

        `dt` (delta time) is the seconds since the last frame. Multiplying by `dt` makes movement the same speed at 30 or 144 FPS.
    '''),
    sread('Frame-rate independence', [
        line('local function simulate(fps, seconds) local x, speed = 0, 100 local dt = 1 / fps for _ = 1, fps * seconds do x = x + speed * dt end return x end', ''),
        line('print(string.format("%.1f %.1f", simulate(30, 2), simulate(144, 2)))', '', ('What prints?', ['`200.0 200.0`', '`60.0 288.0`'], 0, 'Same distance at any frame rate.')),
    ], output='200.0 200.0'),
    teach('Fixed timestep', '''
        Physics is more stable with a **fixed** step (say 1/60 s). Accumulate real time and run as many fixed steps as fit:

        ```lua
        acc = acc + dt
        while acc >= STEP do physics(STEP) acc = acc - STEP end
        ```
    '''),
    sread('Accumulator', [
        line('local STEP, acc, steps = 1 / 60, 0, 0', ''),
        line('for _, dt in ipairs({0.016, 0.040, 0.010}) do acc = acc + dt while acc >= STEP do steps = steps + 1 acc = acc - STEP end end', 'A slow frame (40 ms) runs two physics steps.'),
        line('print("physics steps:", steps)', '', ('How many?', ['3', '4'], 0, '0.066 s total holds three 1/60 s steps.')),
    ], output='physics steps:\t3'),
    quiz(
        ('Why multiply movement by dt?', ['Same speed at any frame rate', 'To slow the game down'], 0, ''),
        ('Why a fixed physics step?', ['Stable, repeatable physics', 'Fewer draw calls'], 0, ''),
    ),
    typealong('Mini game loop', '''
        ```
        frame 1: x=50.0
        frame 2: x=100.0
        frame 3: x=150.0
        ```
    ''', ['lua.gameloop', 'lua.dicts'], [
        walk('Create a player and `update(dt)`', '', '', 'local player = {x = 0, speed = 100}\nlocal function update(dt)\n  player.x = player.x + player.speed * dt\nend', '', [pattern('update', r'local\s+function\s+update\s*\(\s*dt\s*\)', 'Define update(dt).')]),
        walk('Run three frames of 0.5 s, "drawing" each', '', '', 'for frame = 1, 3 do\n  update(0.5)\n  print(string.format("frame %d: x=%.1f", frame, player.x))\nend', '', [out('loop', 'frame 1: x=50.0\nframe 2: x=100.0\nframe 3: x=150.0')]),
    ]),
    assignment('Timer', '''
        A cooldown starts at 1.0 seconds. Subtract dt = 0.25 each frame and print the frame number when it reaches 0 or below: `ready at frame 4`.
    ''', ['Prints `ready at frame 4`'],
        'local cooldown = 1.0\nlocal frame = 0\nwhile cooldown > 0 do\n  frame = frame + 1\n  cooldown = cooldown - 0.25\nend\nprint("ready at frame " .. frame)', ['lua.gameloop'],
        [out('Prints `ready at frame 4`', 'ready at frame 4')], ['Loop while cooldown > 0.']),
], [('What is delta time?', 'Seconds since the last frame; multiply movement by it.')])

lesson(2, 'Physics', 15, ['lua.physics'], [
    teach('Velocity and gravity', '''
        Each step (Euler integration):

        ```lua
        vy = vy + gravity * dt     -- acceleration changes velocity
        y  = y  + vy * dt          -- velocity changes position
        ```

        A bounce flips velocity and loses some energy: `vy = -vy * 0.6`.
    '''),
    sread('Falling', [
        line('local y, vy, g, dt = 0, 0, 10, 0.5', 'y grows downward, like screen coordinates.'),
        line('for _ = 1, 3 do vy = vy + g * dt y = y + vy * dt end', ''),
        line('print(y, vy)', '', ('What prints?', ['`15.0\t15.0`', '`45.0\t30.0`'], 0, 'vy: 5, 10, 15; y: 2.5, 7.5, 15.')),
    ], output='15.0\t15.0'),
    teach('AABB collisions', '''
        Most 2D games test **axis-aligned bounding boxes**: two rectangles overlap if they overlap on both x and y.

        ```lua
        a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h
        ```
    '''),
    sread('Overlap test', [
        line('local function hit(a, b) return a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h end', ''),
        line('local car = {x = 0, y = 0, w = 4, h = 2}', ''),
        line('print(hit(car, {x = 3, y = 1, w = 2, h = 2}), hit(car, {x = 5, y = 0, w = 1, h = 1}))', '', ('What prints?', ['`true\tfalse`', '`false\tfalse`'], 0, '')),
    ], output='true\tfalse'),
    quiz(
        ('What changes velocity each step?', ['Acceleration', 'Position'], 0, ''),
        ('When do two AABBs overlap?', ['When they overlap on both axes', 'When their centres match'], 0, ''),
    ),
    typealong('Bouncing ball', '''
        ```
        bounce 1 at step 3
        bounce 2 at step 5
        ```
    ''', ['lua.physics', 'lua.control'], [
        walk('Set up a ball above the ground', '', '', 'local ball = {y = 0, vy = 0}\nlocal GROUND, G, DT = 10, 10, 0.5\nlocal bounces = 0', '', [pattern('ball', r'local\s+ball\s*=', 'Create the ball.')]),
        walk('Step physics, bouncing with 50% energy loss, until two bounces', '', '', 'local step = 0\nwhile bounces < 2 do\n  step = step + 1\n  ball.vy = ball.vy + G * DT\n  ball.y = ball.y + ball.vy * DT\n  if ball.y >= GROUND then\n    ball.y = GROUND\n    ball.vy = -ball.vy * 0.5\n    bounces = bounces + 1\n    print("bounce " .. bounces .. " at step " .. step)\n  end\nend', '', [out('bounce', 'bounce 1 at step 3\nbounce 2 at step 5')]),
    ]),
    assignment('Point in box', '''
        Write `inside(p, box)` for a point `{x, y}` and print the results for `{x = 2, y = 2}` and `{x = 9, y = 2}` against `{x = 0, y = 0, w = 5, h = 5}`: `true` then `false`.
    ''', ['Prints `true` then `false`'],
        'local function inside(p, b)\n  return p.x >= b.x and p.x <= b.x + b.w and p.y >= b.y and p.y <= b.y + b.h\nend\nlocal box = {x = 0, y = 0, w = 5, h = 5}\nprint(inside({x = 2, y = 2}, box))\nprint(inside({x = 9, y = 2}, box))', ['lua.physics'],
        [out('Prints `true` then `false`', 'true\nfalse')], ['Check both axes.']),
], [('What is Euler integration?', 'velocity += acceleration*dt; position += velocity*dt each step.')])

lesson(3, 'Entities and input', 15, ['lua.entities'], [
    teach('Entity-component style', '''
        Instead of deep class trees, games compose **entities** from components:

        ```lua
        local e = {pos = {x = 0, y = 0}, vel = {x = 5, y = 0}, sprite = "car"}
        ```

        **Systems** loop over every entity that has the components they need: a movement system handles anything with `pos` and `vel`.
    '''),
    sread('A movement system', [
        line('local world = {{name = "car", pos = {x = 0}, vel = {x = 5}}, {name = "cone", pos = {x = 9}}}', 'The cone has no vel.'),
        line('local function move(dt) for _, e in ipairs(world) do if e.pos and e.vel then e.pos.x = e.pos.x + e.vel.x * dt end end end', ''),
        line('move(2)', ''),
        line('for _, e in ipairs(world) do print(e.name, e.pos.x) end', '', ('Where is the cone?', ['9', '19'], 0, '')),
    ], output='car\t10\ncone\t9'),
    teach('Input mapping', '''
        Map physical keys to **actions** (`"space" → "jump"`), so players can rebind keys and gamepads work too. Game logic only asks "is jump pressed?".
    '''),
    sread('Action map', [
        line('local bindings = {w = "throttle", s = "brake", space = "handbrake"}', ''),
        line('local pressed = {"w", "space", "x"}', 'Keys this frame; x is unbound.'),
        line('for _, k in ipairs(pressed) do print(k, bindings[k] or "unbound") end', ''),
    ], output='w\tthrottle\nspace\thandbrake\nx\tunbound'),
    quiz(
        ('What does a system act on?', ['Entities with the components it needs', 'One class'], 0, ''),
        ('Why map keys to actions?', ['Rebinding and multiple devices', 'Speed'], 0, ''),
    ),
    typealong('Drift controller', '''
        ```
        throttle -> speed 10
        throttle -> speed 20
        handbrake -> drift!
        brake -> speed 10
        ```
    ''', ['lua.entities', 'lua.dicts', 'lua.functions'], [
        walk('Create a car entity, bindings and action handlers', '', '', 'local car = {speed = 0}\nlocal bindings = {w = "throttle", s = "brake", space = "handbrake"}\nlocal actions = {\n  throttle = function(e) e.speed = e.speed + 10 return "speed " .. e.speed end,\n  brake = function(e) e.speed = math.max(0, e.speed - 10) return "speed " .. e.speed end,\n  handbrake = function(e) return "drift!" end,\n}', 'Functions stored in a table by action name.', [pattern('actions', r'local\s+actions\s*=', 'Create the actions table.')]),
        walk('Feed a key sequence through the bindings', '', '', 'for _, key in ipairs({"w", "w", "space", "s"}) do\n  local action = bindings[key]\n  print(action .. " -> " .. actions[action](car))\nend', '', [out('drift', 'throttle -> speed 10\nthrottle -> speed 20\nhandbrake -> drift!\nbrake -> speed 10')]),
    ]),
    assignment('Count by component', '''
        Given entities `{ {hp = 10}, {hp = 5, ai = true}, {ai = true} }`, print how many have `ai`: `2`.
    ''', ['Prints `2`'],
        'local world = {{hp = 10}, {hp = 5, ai = true}, {ai = true}}\nlocal n = 0\nfor _, e in ipairs(world) do\n  if e.ai then n = n + 1 end\nend\nprint(n)', ['lua.entities'],
        [out('Prints `2`', '2')], ['Check the field exists.']),
], [('What is an entity in an ECS?', 'An object made of components, processed by systems.')])
