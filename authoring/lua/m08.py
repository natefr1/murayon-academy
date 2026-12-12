# Lua Module 8: game AI.
MOD[0] = 'lua-m08'

CONCEPTS.update({
    'lua.fsm': 'finite-state machines',
    'lua.steering': 'steering and pathing basics',
    'lua.behaviour': 'utility scores and behaviour selection',
})

lesson(1, 'State machines', 15, ['lua.fsm'], [
    teach('One state at a time', '''
        A **finite-state machine** has states (`patrol`, `chase`, `attack`) and transitions triggered by events. In Lua each state can be a table of functions:

        ```lua
        local states = {
          patrol = {update = function(npc) if npc.sees_player then return "chase" end end},
          chase  = {update = function(npc) if npc.dist < 2 then return "attack" end end},
        }
        ```

        `update` returns the next state name, or nil to stay.
    '''),
    sread('Transition table', [
        line('local fsm = {idle = {start = "running"}, running = {pause = "paused", stop = "idle"}, paused = {resume = "running"}}', 'state → event → next state.'),
        line('local s = "idle"', ''),
        line('for _, ev in ipairs({"start", "pause", "resume", "stop"}) do s = fsm[s][ev] or s io.write(s, " ") end print()', '', ('Final state?', ['`idle`', '`running`'], 0, '')),
    ], output='running paused running idle '),
    teach('Ignoring bad events', '''
        An event with no transition leaves the state unchanged (`fsm[s][ev] or s`). This keeps NPCs from breaking on unexpected input.
    '''),
    sread('Invalid event', [
        line('local fsm = {idle = {start = "running"}, running = {stop = "idle"}}', ''),
        line('local s = "idle" s = fsm[s]["stop"] or s', 'idle has no stop transition.'),
        line('print(s)', '', ('What prints?', ['`idle`', 'An error'], 0, '')),
    ], output='idle'),
    quiz(
        ('How many states is an FSM in at once?', ['One', 'All of them'], 0, ''),
        ('What happens on an event with no transition here?', ['The state stays the same', 'It crashes'], 0, ''),
    ),
    typealong('Guard NPC', '''
        ```
        tick 1: patrol
        tick 2: chase
        tick 3: attack
        tick 4: patrol
        ```
    ''', ['lua.fsm', 'lua.functions'], [
        walk('Define states whose update returns the next state', '', '', 'local states = {\n  patrol = function(w) if w.sees then return "chase" end end,\n  chase = function(w) if w.dist < 2 then return "attack" end end,\n  attack = function(w) if not w.sees then return "patrol" end end,\n}', '', [pattern('states', r'local\s+states\s*=', 'Define the states.')]),
        walk('Run four ticks of world data', '', '', 'local state = "patrol"\nlocal world = {\n  {sees = false, dist = 9},\n  {sees = true, dist = 5},\n  {sees = true, dist = 1},\n  {sees = false, dist = 9},\n}\nfor tick, w in ipairs(world) do\n  state = states[state](w) or state\n  print("tick " .. tick .. ": " .. state)\nend', '', [out('guard', 'tick 1: patrol\ntick 2: chase\ntick 3: attack\ntick 4: patrol')]),
    ]),
    assignment('Door FSM', '''
        Build a door FSM `{closed = {open = "opened"}, opened = {close = "closed"}}`. Starting closed, apply `open`, `open`, `close` and print the final state: `closed`.
    ''', ['Prints `closed`'],
        'local fsm = {closed = {open = "opened"}, opened = {close = "closed"}}\nlocal s = "closed"\nfor _, ev in ipairs({"open", "open", "close"}) do\n  s = fsm[s][ev] or s\nend\nprint(s)', ['lua.fsm'],
        [out('Prints `closed`', 'closed')], ['fsm[s][ev] or s.']),
], [('What is a finite-state machine?', 'A system in exactly one of a set of states, switching on events.')])

lesson(2, 'Steering and paths', 15, ['lua.steering'], [
    teach('Seek and arrive', '''
        **Seek**: move towards a target at max speed. Direction = target - position, normalised.

        **Arrive**: slow down when close, so the NPC doesn't overshoot. Distance: `math.sqrt(dx*dx + dy*dy)`.
    '''),
    sread('Seek step', [
        line('local function seek(p, t, speed) local dx, dy = t.x - p.x, t.y - p.y local d = math.sqrt(dx * dx + dy * dy) if d <= speed then return {x = t.x, y = t.y} end return {x = p.x + dx / d * speed, y = p.y + dy / d * speed} end', ''),
        line('local p = seek({x = 0, y = 0}, {x = 6, y = 8}, 5)', 'Distance 10, step 5.'),
        line('print(p.x, p.y)', '', ('What prints?', ['`3.0\t4.0`', '`6\t8`'], 0, 'Halfway along the 3-4-5 triangle.')),
    ], output='3.0\t4.0'),
    teach('Grid paths with BFS', '''
        On a tile grid, **breadth-first search** finds the shortest path: explore neighbours in waves from the start, remembering where each tile came from. (A* adds a distance estimate to explore fewer tiles.)
    '''),
    sread('BFS distance', [
        line('local grid = {"..#", ".##", "..."}', '`#` is a wall.'),
        line('local function bfs(sr, sc, tr, tc) local q, dist = {{sr, sc}}, {[sr .. "," .. sc] = 0} local head = 1 while q[head] do local r, c = q[head][1], q[head][2] head = head + 1 if r == tr and c == tc then return dist[r .. "," .. c] end for _, d in ipairs({{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) do local nr, nc = r + d[1], c + d[2] local row = grid[nr] if row and nc >= 1 and nc <= #row and row:sub(nc, nc) == "." and not dist[nr .. "," .. nc] then dist[nr .. "," .. nc] = dist[r .. "," .. c] + 1 q[#q + 1] = {nr, nc} end end end end', ''),
        line('print(bfs(1, 1, 3, 3))', '', ('Shortest path length?', ['4', '2'], 0, 'Down, down, right, right.')),
    ], output='4'),
    quiz(
        ('What does "arrive" add to seek?', ['Slowing down near the target', 'Avoiding walls'], 0, ''),
        ('Which search finds shortest paths on an unweighted grid?', ['BFS', 'DFS'], 0, ''),
    ),
    typealong('Chasing drone', '''
        ```
        step 1: 4.0, 3.0 (dist 5.0)
        step 2: 8.0, 6.0 (dist 0.0)
        ```
    ''', ['lua.steering', 'lua.functions'], [
        walk('Write `seek(p, t, speed)` that never overshoots', '', '', 'local function seek(p, t, speed)\n  local dx, dy = t.x - p.x, t.y - p.y\n  local d = math.sqrt(dx * dx + dy * dy)\n  if d <= speed then return {x = t.x + 0.0, y = t.y + 0.0} end\n  return {x = p.x + dx / d * speed, y = p.y + dy / d * speed}\nend', '', [pattern('seek', r'local\s+function\s+seek', 'Define seek.')]),
        walk('Move a drone from (0,0) to (8,6) at speed 5', '', '', 'local p, target = {x = 0, y = 0}, {x = 8, y = 6}\nfor step = 1, 2 do\n  p = seek(p, target, 5)\n  local d = math.sqrt((target.x - p.x) ^ 2 + (target.y - p.y) ^ 2)\n  print(string.format("step %d: %.1f, %.1f (dist %.1f)", step, p.x, p.y, d))\nend', '', [out('drone', 'step 1: 4.0, 3.0 (dist 5.0)\nstep 2: 8.0, 6.0 (dist 0.0)')]),
    ]),
    assignment('Distance', '''
        Write `dist(a, b)` and print the distance from `{x = 1, y = 1}` to `{x = 4, y = 5}`: `5.0`.
    ''', ['Prints `5.0`'],
        'local function dist(a, b)\n  return math.sqrt((b.x - a.x) ^ 2 + (b.y - a.y) ^ 2)\nend\nprint(dist({x = 1, y = 1}, {x = 4, y = 5}))', ['lua.steering'],
        [out('Prints `5.0`', '5.0')], ['Pythagoras.']),
], [('What is seek steering?', 'Moving straight toward a target at max speed.')])

lesson(3, 'Utility AI', 15, ['lua.behaviour'], [
    teach('Score every option', '''
        Instead of hard rules, **utility AI** scores each possible action from 0 to 1 based on the situation, then picks the highest:

        ```lua
        scores.heal   = 1 - hp / max_hp
        scores.attack = enemy_near and 0.7 or 0
        scores.flee   = hp < 20 and 0.9 or 0
        ```

        It produces believable, adaptable behaviour and is easy to tune.
    '''),
    sread('Pick the best', [
        line('local function best(scores) local name, top = nil, -1 for k, v in pairs(scores) do if v > top then name, top = k, v end end return name end', ''),
        line('print(best({heal = 0.2, attack = 0.7, flee = 0.1}))', '', ('What prints?', ['`attack`', '`heal`'], 0, '')),
    ], output='attack'),
    teach('Curves', '''
        Raw values make poor scores. Shape them with curves: `(1 - hp/max)^2` stays low until health is really low, then rises fast. Clamp scores to 0..1.
    '''),
    sread('A response curve', [
        line('local function urgency(hp) return (1 - hp / 100) ^ 2 end', ''),
        line('print(string.format("%.2f %.2f %.2f", urgency(90), urgency(50), urgency(10)))', '', ('Which is highest?', ['hp 10', 'hp 90'], 0, '')),
    ], output='0.01 0.25 0.81'),
    quiz(
        ('How does utility AI choose?', ['Highest-scoring action', 'First matching rule'], 0, ''),
        ('Why use curves?', ['To shape how urgency grows', 'To save memory'], 0, ''),
    ),
    typealong('Rival driver brain', '''
        ```
        hp 90 tyres 80 gap 0.5 -> overtake
        hp 90 tyres 15 gap 3.0 -> pit
        hp 30 tyres 70 gap 5.0 -> defend
        ```
    ''', ['lua.behaviour', 'lua.functions'], [
        walk('Write `decide(s)` scoring overtake, pit and defend', '', '', 'local function decide(s)\n  local scores = {\n    overtake = s.gap < 1 and 0.8 or 0.1,\n    pit = (1 - s.tyres / 100) ^ 2,\n    defend = s.hp < 50 and 0.6 or 0.2,\n  }\n  local name, top = nil, -1\n  for _, k in ipairs({"overtake", "pit", "defend"}) do\n    if scores[k] > top then name, top = k, scores[k] end\n  end\n  return name\nend', 'Looping a fixed list keeps ties deterministic.', [pattern('decide', r'local\s+function\s+decide', 'Define decide.')]),
        walk('Decide for three situations', '', '', 'for _, s in ipairs({\n  {hp = 90, tyres = 80, gap = 0.5},\n  {hp = 90, tyres = 15, gap = 3.0},\n  {hp = 30, tyres = 70, gap = 5.0},\n}) do\n  print(string.format("hp %d tyres %d gap %.1f -> %s", s.hp, s.tyres, s.gap, decide(s)))\nend', '', [out('brain', 'hp 90 tyres 80 gap 0.5 -> overtake\nhp 90 tyres 15 gap 3.0 -> pit\nhp 30 tyres 70 gap 5.0 -> defend')]),
    ]),
    assignment('Clamp a score', '''
        Write `clamp01(x)` and print `clamp01(-0.5)`, `clamp01(0.4)`, `clamp01(1.7)` on one line separated by spaces: `0 0.4 1`.
    ''', ['Prints `0 0.4 1`'],
        'local function clamp01(x)\n  if x < 0 then return 0 end\n  if x > 1 then return 1 end\n  return x\nend\nprint(clamp01(-0.5) .. " " .. clamp01(0.4) .. " " .. clamp01(1.7))', ['lua.behaviour'],
        [out('Prints `0 0.4 1`', '0 0.4 1')], ['Return integer 0 and 1 at the ends.']),
], [('What is utility AI?', 'Scoring every possible action and choosing the best.')])
