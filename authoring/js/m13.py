# JavaScript Module 13: interactive interfaces (graphics maths, loops, collision; rendered to text grids).
MOD[0] = 'js-m13'

CONCEPTS.update({
    'js.grid': 'coordinates and drawing to a pixel grid',
    'js.game-loop': 'animation loops and delta time',
    'js.physics': 'velocity, acceleration and gravity',
    'js.collision': 'collision detection',
    'js.easing': 'easing and tweening',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Coordinates and pixels', 15, ['js.grid'], [
    teach('Screens are grids', '''
        A canvas is a grid of pixels. `(0, 0)` is the **top-left**; `x` grows right, `y` grows **down**. A `<canvas>` draws with `ctx.fillRect(x, y, w, h)`.

        To see the idea anywhere, we'll draw into a text grid: an array of rows, each an array of characters.
    '''),
    read('A tiny canvas', [
        line('const W = 5, H = 3;', ''),
        line('const grid = Array.from({ length: H }, () => Array(W).fill("."));', 'H rows of W dots.'),
        line('grid[1][3] = "#";', 'Row y=1, column x=3.'),
        line('console.log(grid.map((row) => row.join("")).join("\\n"));', '', ('Where is the #?', ['Middle row, 4th column', 'Top row'], 0, '')),
    ], output='.....\n...#.\n.....'),
    teach('Drawing shapes', '''
        A filled rectangle is two nested loops:

        ```js
        for (let y = top; y < top + h; y++)
          for (let x = left; x < left + w; x++)
            grid[y][x] = "#";
        ```

        Always check bounds so you never write outside the grid.
    '''),
    read('fillRect', [
        line('const grid = Array.from({ length: 3 }, () => Array(6).fill("."));', ''),
        line('for (let y = 1; y < 3; y++) for (let x = 2; x < 5; x++) grid[y][x] = "#";', ''),
        line('console.log(grid.map((r) => r.join("")).join("\\n"));', '', ('How many # rows?', ['2', '3'], 0, '')),
    ], output='......\n..###.\n..###.'),
    quiz(
        ('Where is (0, 0) on a canvas?', ['Top-left', 'Centre'], 0, ''),
        ('Increasing y moves...', ['Up', 'Down'], 1, ''),
    ),
    typealong('Draw a car', '''
        ```
        ..........
        ..####....
        .######...
        ..o..o....
        ```
    ''', ['js.grid', 'js.for', 'js.function', 'js.map-filter', 'js.const', 'js.log'], [
        walk('Make a 10×4 grid of `.` and a `fillRect(x, y, w, h, ch)` that only draws inside the grid', '', '',
             'const W = 10, H = 4;\nconst grid = Array.from({ length: H }, () => Array(W).fill("."));\nfunction fillRect(x, y, w, h, ch) {\n  for (let j = y; j < y + h; j++) {\n    for (let i = x; i < x + w; i++) {\n      if (i >= 0 && i < W && j >= 0 && j < H) grid[j][i] = ch;\n    }\n  }\n}', '',
             [probe('grid', 'grid.length', '4', 'Create the grid and fillRect.')]),
        walk('Draw the roof `(2,1,4,1,"#")`, body `(1,2,6,1,"#")`, wheels at `(2,3)` and `(5,3)` with `"o"`; print the grid', '', '',
             'fillRect(2, 1, 4, 1, "#");\nfillRect(1, 2, 6, 1, "#");\nfillRect(2, 3, 1, 1, "o");\nfillRect(5, 3, 1, 1, "o");\nconsole.log(grid.map((r) => r.join("")).join("\\n"));', '',
             [out('car', '..........\n..####....\n.######...\n..o..o....')]),
    ]),
    assignment('Draw a flag', '''
        Make an 8×3 grid of `.`, write the same `fillRect`, fill `(0,0,8,1,"=")` and `(0,2,8,1,"=")`, and `(3,1,2,1,"*")`. Print it.
    ''', ['Shows the flag'],
        'const W = 8, H = 3;\nconst grid = Array.from({ length: H }, () => Array(W).fill("."));\nfunction fillRect(x, y, w, h, ch) {\n  for (let j = y; j < y + h; j++) {\n    for (let i = x; i < x + w; i++) {\n      if (i >= 0 && i < W && j >= 0 && j < H) grid[j][i] = ch;\n    }\n  }\n}\nfillRect(0, 0, 8, 1, "=");\nfillRect(0, 2, 8, 1, "=");\nfillRect(3, 1, 2, 1, "*");\nconsole.log(grid.map((r) => r.join("")).join("\\n"));',
        ['js.grid', 'js.for', 'js.function', 'js.map-filter', 'js.const', 'js.log'], [out('Shows the flag', '========\n...**...\n========')], ['Reuse fillRect.']),
], [('Canvas origin?', 'Top-left; y grows downward.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Animation loops', 15, ['js.game-loop'], [
    teach('Draw, update, repeat', '''
        Animation is many still frames. Browsers call your function before each screen refresh with `requestAnimationFrame(loop)`, ~60 times a second.

        Each frame: **update** positions, then **draw**.

        Frames aren't perfectly even, so move by **speed × time since the last frame** (`dt`), not a fixed step. Then motion is smooth on any monitor.
    '''),
    read('Delta time', [
        line('let x = 0;', ''),
        line('const speed = 100;', 'pixels per second'),
        line('for (const dt of [0.016, 0.017, 0.033]) x += speed * dt;', 'Three uneven frames.'),
        line('console.log(x.toFixed(1));', '', ('What shows?', ['`6.6`', '`3.0`'], 0, '100 × 0.066 s.')),
    ], output='6.6'),
    teach('Simulating frames', '''
        To test a loop without a browser, call `update(dt)` yourself with fixed `dt` values. Game engines do this too (a **fixed timestep**) for physics that behaves the same everywhere.
    '''),
    read('A fixed-step simulation', [
        line('const car = { x: 0, speed: 20 };', ''),
        line('const update = (dt) => { car.x += car.speed * dt; };', ''),
        line('for (let i = 0; i < 60; i++) update(1 / 60);', 'One second at 60 fps.'),
        line('console.log(Math.round(car.x));', '', ('What shows?', ['`20`', '`1200`'], 0, '')),
    ], output='20'),
    quiz(
        ('Why multiply by dt?', ['Speed is the same on any frame rate', 'It is required by JS'], 0, ''),
        ('requestAnimationFrame runs about...', ['Once a second', 'Once per screen refresh'], 1, ''),
    ),
    typealong('Drag race', '''
        Two cars run for 2 seconds at 60 fps:

        ```
        A 60 B 50
        A wins
        ```
    ''', ['js.game-loop', 'js.object', 'js.for', 'js.arrow', 'js.if', 'js.else', 'js.template', 'js.log'], [
        walk('Make cars `a` (speed 30) and `b` (speed 25) at x 0, and `update(dt)` moving both', '', '',
             'const a = { x: 0, speed: 30 };\nconst b = { x: 0, speed: 25 };\nconst update = (dt) => {\n  a.x += a.speed * dt;\n  b.x += b.speed * dt;\n};', '',
             [probe('cars', '[a.speed, b.speed]', '[30,25]', 'Create both cars.')]),
        walk('Run 120 frames of `1/60`; log rounded positions and the winner', '', '',
             'for (let i = 0; i < 120; i++) update(1 / 60);\nconsole.log(`A ${Math.round(a.x)} B ${Math.round(b.x)}`);\nif (a.x > b.x) {\n  console.log("A wins");\n} else {\n  console.log("B wins");\n}', '',
             [out('race', 'A 60 B 50\nA wins')]),
    ]),
    assignment('Fall timer', '''
        A ball at `y = 0` moves down at 50 px/s. Using `update(dt)` with `dt = 1/60`, count frames until `y >= 100` and log the frame count.
    ''', ['Shows `120`'],
        'const ball = { y: 0, speed: 50 };\nconst update = (dt) => { ball.y += ball.speed * dt; };\nlet frames = 0;\nwhile (ball.y < 100 - 1e-9) {\n  update(1 / 60);\n  frames++;\n}\nconsole.log(frames);',
        ['js.game-loop', 'js.object', 'js.while', 'js.arrow', 'js.log'], [out('Shows `120`', '120')], ['`1e-9` guards against tiny floating-point errors.']),
], [('What is delta time?', 'Seconds since the last frame; move by speed × dt.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Velocity and gravity', 15, ['js.physics'], [
    teach('Position, velocity, acceleration', '''
        Each frame:

        ```js
        vel += accel * dt;   // gravity changes velocity
        pos += vel * dt;     // velocity changes position
        ```

        This is **Euler integration**, the basis of most game physics. Gravity is a constant downward acceleration (on screens, +y).
    '''),
    read('A falling ball', [
        line('let y = 0, vy = 0;', ''),
        line('const g = 980;', 'px/s², about 9.8 m/s² at 100 px per metre.'),
        line('for (let i = 0; i < 30; i++) { vy += g / 60; y += vy / 60; }', 'Half a second at 60 fps.'),
        line('console.log(Math.round(vy), Math.round(y));', '', ('Is the ball speeding up?', ['Yes', 'No'], 0, 'Velocity grows every frame.')),
    ], output='490 127'),
    teach('Bouncing', '''
        When the ball hits the floor, put it back on the floor and flip its velocity, losing some energy:

        ```js
        if (y > floor) { y = floor; vy = -vy * 0.7; }
        ```

        `0.7` is the **restitution**: 1 bounces forever, 0 doesn't bounce.
    '''),
    read('One bounce', [
        line('let y = 99, vy = 200;', ''),
        line('y += vy / 60;', ''),
        line('if (y > 100) { y = 100; vy = -vy * 0.5; }', ''),
        line('console.log(y, vy);', '', ('What shows?', ['`100 -100`', '`102 200`'], 0, '')),
    ], output='100 -100'),
    quiz(
        ('Gravity changes...', ['position directly', 'velocity'], 1, ''),
        ('Restitution 0 means...', ['no bounce', 'perfect bounce'], 0, ''),
    ),
    typealong('Jump arc', '''
        A player jumps with `vy = -400` under gravity 1000 until landing at y = 0:

        ```
        peak 77
        landed after 47 frames
        ```
    ''', ['js.physics', 'js.game-loop', 'js.let', 'js.while', 'js.math', 'js.template', 'js.log'], [
        walk('Set `y = 0`, `vy = -400`, `g = 1000`, `minY = 0`, `frames = 0`', 'Up is negative on screens.', '', 'let y = 0;\nlet vy = -400;\nconst g = 1000;\nlet minY = 0;\nlet frames = 0;', '',
             [probe('setup', '[y, vy, g]', '[0,-400,1000]', 'Create the variables.')]),
        walk('Loop (do at least one frame) while `y < 0` or `frames === 0`: update vy then y with `dt = 1/60`, track the lowest y, count frames', '', '',
             'while (frames === 0 || y < 0) {\n  vy += g / 60;\n  y += vy / 60;\n  minY = Math.min(minY, y);\n  frames++;\n}', '',
             [probe('frames', 'frames', '47', 'Simulate until landing.')]),
        walk('Log `peak` (as a positive rounded height) and the frames', '', '', 'console.log(`peak ${Math.round(-minY)}`);\nconsole.log(`landed after ${frames} frames`);', '',
             [out('arc', 'peak 77\nlanded after 47 frames')]),
    ]),
    assignment('Bounces', '''
        A ball starts at `y = 0`, `vy = 0`, gravity 1000, floor at 100, restitution 0.5. Simulate 300 frames of 1/60 s (when it passes the floor, set y to 100 and `vy = -vy * 0.5`), counting bounces. Log the bounce count (tiny bounces at the end count too).
    ''', ['Shows the bounce count'],
        'let y = 0;\nlet vy = 0;\nlet bounces = 0;\nfor (let i = 0; i < 300; i++) {\n  vy += 1000 / 60;\n  y += vy / 60;\n  if (y > 100) {\n    y = 100;\n    vy = -vy * 0.5;\n    bounces++;\n  }\n}\nconsole.log(bounces);',
        ['js.physics', 'js.game-loop', 'js.let', 'js.for', 'js.if', 'js.log'], [out('Shows the bounce count', '230')],
        ['Count every time it passes the floor.']),
], [('Euler integration order?', 'velocity += accel·dt, then position += velocity·dt.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Collision detection', 15, ['js.collision'], [
    teach('Do two boxes overlap?', '''
        Most games use **axis-aligned bounding boxes** (AABB): rectangles that never rotate. Two overlap when they overlap on **both** axes:

        ```js
        const hit = (a, b) =>
          a.x < b.x + b.w && a.x + a.w > b.x &&
          a.y < b.y + b.h && a.y + a.h > b.y;
        ```
    '''),
    read('AABB', [
        line('const hit = (a, b) => a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;', ''),
        line('const car = { x: 0, y: 0, w: 4, h: 2 };', ''),
        line('console.log(hit(car, { x: 3, y: 1, w: 2, h: 2 }), hit(car, { x: 5, y: 0, w: 1, h: 1 }));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    teach('Circles', '''
        Circles collide when the distance between centres is less than the sum of radii. Compare **squared** distances to skip the slow square root:

        ```js
        const dx = a.x - b.x, dy = a.y - b.y;
        const hit = dx * dx + dy * dy < (a.r + b.r) ** 2;
        ```

        `**` is "to the power of".
    '''),
    read('Circle hit', [
        line('const a = { x: 0, y: 0, r: 3 }, b = { x: 4, y: 3, r: 2 };', 'Distance 5, radii sum 5.'),
        line('const dx = a.x - b.x, dy = a.y - b.y;', ''),
        line('console.log(dx * dx + dy * dy < (a.r + b.r) ** 2);', 'Exactly touching is not overlapping.', ('What shows?', ['`false`', '`true`'], 0, '')),
    ], output='false'),
    quiz(
        ('AABB overlap needs overlap on...', ['either axis', 'both axes'], 1, ''),
        ('Why compare squared distances?', ['Accuracy', 'Avoids a slow square root'], 1, ''),
    ),
    typealong('Cone hits', '''
        A car drives right through cones; count which ones it hits:

        ```
        hit cone 2
        hit cone 3
        2 cones hit
        ```
    ''', ['js.collision', 'js.game-loop', 'js.for-of', 'js.arrow', 'js.array', 'js.if', 'js.template', 'js.log'], [
        walk('Write `hit(a, b)` (AABB); make `car = { x: 0, y: 5, w: 4, h: 2 }` and cones at `(10,0)`, `(20,5)`, `(30,6)` each `1×1` with `id` 1–3 and `hit: false`', '', '',
             'const hit = (a, b) => a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;\nconst car = { x: 0, y: 5, w: 4, h: 2 };\nconst cones = [\n  { id: 1, x: 10, y: 0, w: 1, h: 1, hit: false },\n  { id: 2, x: 20, y: 5, w: 1, h: 1, hit: false },\n  { id: 3, x: 30, y: 6, w: 1, h: 1, hit: false },\n];', '',
             [probe('cones', 'cones.length', '3', 'Create car and cones.')]),
        walk('Move the car 1 unit right per step for 40 steps; when it first hits a cone, mark it and log `` `hit cone ${c.id}` ``; finally log the count', '', '',
             'for (let step = 0; step < 40; step++) {\n  car.x += 1;\n  for (const c of cones) {\n    if (!c.hit && hit(car, c)) {\n      c.hit = true;\n      console.log(`hit cone ${c.id}`);\n    }\n  }\n}\nconsole.log(`${cones.filter((c) => c.hit).length} cones hit`);', '',
             [out('hits', 'hit cone 2\nhit cone 3\n2 cones hit')]),
    ]),
    assignment('Circle pickups', '''
        A player circle `{ x: 0, y: 0, r: 2 }` and coins `{x:3,y:0,r:1}`, `{x:10,y:0,r:1}`, `{x:0,y:2.5,r:1}`. Count coins overlapping the player (squared distance < (r1+r2)²) and log the count.
    ''', ['Shows `1`'],
        'const p = { x: 0, y: 0, r: 2 };\nconst coins = [{ x: 3, y: 0, r: 1 }, { x: 10, y: 0, r: 1 }, { x: 0, y: 2.5, r: 1 }];\nconst touching = (a, b) => (a.x - b.x) ** 2 + (a.y - b.y) ** 2 < (a.r + b.r) ** 2;\nconsole.log(coins.filter((c) => touching(p, c)).length);',
        ['js.collision', 'js.arrow', 'js.array', 'js.map-filter', 'js.log'], [out('Shows `1`', '1')], ['(3,0) exactly touches; (0,2.5) overlaps.']),
], [('AABB test?', 'Overlap on x and overlap on y.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Easing and tweening', 12, ['js.easing'], [
    teach('Smooth motion', '''
        A **tween** animates a value from `a` to `b` over time. `t` goes 0 → 1; **linear interpolation** gives the value:

        ```js
        const lerp = (a, b, t) => a + (b - a) * t;
        ```

        **Easing** reshapes `t` so motion starts slow and ends slow, like real objects: `easeInOut(t) = t * t * (3 - 2 * t)`.
    '''),
    read('lerp', [
        line('const lerp = (a, b, t) => a + (b - a) * t;', ''),
        line('console.log(lerp(0, 100, 0.25), lerp(50, 150, 0.5));', '', ('What shows?', ['`25 100`', '`25 75`'], 0, '')),
    ], output='25 100'),
    teach('Ease curves', '''
        | Ease | f(t) | Feel |
        |---|---|---|
        | linear | `t` | robotic |
        | easeIn | `t * t` | starts slow |
        | easeOut | `1 - (1 - t) ** 2` | ends slow |
        | easeInOut | `t * t * (3 - 2 * t)` | natural |

        CSS `transition-timing-function` uses the same idea.
    '''),
    read('Comparing at t = 0.25', [
        line('const easeIn = (t) => t * t;', ''),
        line('const easeOut = (t) => 1 - (1 - t) ** 2;', ''),
        line('console.log(easeIn(0.25), easeOut(0.25));', '', ('Which is further along at the start?', ['easeOut', 'easeIn'], 0, '')),
    ], output='0.0625 0.4375'),
    quiz(
        ('lerp(0, 10, 1) is...', ['`10`', '`0`'], 0, ''),
        ('easeOut feels...', ['fast then slow', 'slow then fast'], 0, ''),
    ),
    typealong('Slide-in menu', '''
        A menu slides from x = -200 to 0 over 5 steps with easeInOut:

        ```
        -200
        -169
        -100
        -31
        0
        ```
    ''', ['js.easing', 'js.arrow', 'js.for', 'js.const', 'js.log'], [
        walk('Write `lerp` and `easeInOut`', '', '', 'const lerp = (a, b, t) => a + (b - a) * t;\nconst easeInOut = (t) => t * t * (3 - 2 * t);', '',
             [probe('fns', '[lerp(0, 10, 0.5), easeInOut(0.5)]', '[5,0.5]', 'Write both functions.')]),
        walk('For `i` 0–4, set `t = i / 4` and log `Math.round(lerp(-200, 0, easeInOut(t)))`', '', '',
             'for (let i = 0; i <= 4; i++) {\n  const t = i / 4;\n  console.log(Math.round(lerp(-200, 0, easeInOut(t))) + 0);\n}', '`+ 0` turns -0 into 0.',
             [out('slide', '-200\n-169\n-100\n-31\n0')]),
    ]),
    assignment('Fade in', '''
        Write `lerp` and `easeIn = (t) => t * t`. Log the opacity (lerp 0→1 with easeIn) for t = 0, 0.5, 1, each rounded to 2 decimals with `Number(x.toFixed(2))`.
    ''', ['Shows `0`, `0.25`, `1`'],
        'const lerp = (a, b, t) => a + (b - a) * t;\nconst easeIn = (t) => t * t;\nfor (const t of [0, 0.5, 1]) {\n  console.log(Number(lerp(0, 1, easeIn(t)).toFixed(2)));\n}',
        ['js.easing', 'js.arrow', 'js.for-of', 'js.const', 'js.log'], [out('Shows `0`, `0.25`, `1`', '0\n0.25\n1')], ['easeIn(0.5) = 0.25.']),
], [('What does easing change?', 'The shape of t over time, so motion feels natural.')])
