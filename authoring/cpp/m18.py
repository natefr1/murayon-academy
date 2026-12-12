# C++ Module 18: game development.
MOD[0] = 'cpp-m18'

CONCEPTS.update({
    'cpp.game-loop': 'the game loop and fixed timesteps',
    'cpp.ecs': 'entity-component systems',
    'cpp.collision': 'collision detection',
})

lesson(1, 'The game loop', 15, ['cpp.game-loop'], [
    teach('Input, update, render', '''
        Every game runs the same loop:

        ```cpp
        while (running) {
            processInput();
            update(dt);      // physics, AI
            render();
        }
        ```

        Physics must not depend on frame rate. A **fixed timestep** accumulates real time and steps the simulation in equal slices (e.g. 1/60 s), so a 30 fps and a 144 fps machine simulate identically.
    '''),
    cread('Fixed steps', [
        line('double accumulator = 0, dt = 0.25;', ''),
        line('int steps = 0;', ''),
        line('for (double frame : {0.3, 0.3, 0.3}) {', 'Three frames of real time.'),
        line('    accumulator += frame;', ''),
        line('    while (accumulator >= dt) { ++steps; accumulator -= dt; }', ''),
        line('}', ''),
        line('std::cout << steps << "\\n";', '0.9 s / 0.25 = 3 whole steps.', ('What prints?', ['`3`', '`4`'], 0, '')),
    ], output='3'),
    teach('Delta time', '''
        Movement uses `position += velocity * dt`. Measure frame time with `std::chrono::steady_clock`. Rendering can interpolate between the last two physics states for smoothness.
    '''),
    cread('chrono', [
        line('auto t0 = std::chrono::steady_clock::now();', ''),
        line('auto t1 = t0 + std::chrono::milliseconds(16);', 'Pretend one frame passed.'),
        line('double dt = std::chrono::duration<double>(t1 - t0).count();', 'Seconds as a double.'),
        line('std::cout << dt << "\\n";', '', ('What prints?', ['`0.016`', '`16`'], 0, '')),
    ], output='0.016', inc=('chrono', 'iostream')),
    quiz(
        ('Why a fixed timestep?', ['Physics behaves the same at any frame rate', 'Higher fps'], 0, ''),
        ('Which clock for frame timing?', ['`steady_clock`', '`system_clock`'], 0, ''),
    ),
    typealong('Car simulation', '''
        ```
        t=1.0s speed 4.0 m/s pos 2.0 m
        t=2.0s speed 8.0 m/s pos 8.0 m
        ```
    ''', ['cpp.game-loop', 'cpp.struct'], [
        walk('Write `struct Car { double pos = 0, speed = 0; void update(double dt, double accel); };` moving by the average of the old and new speed: `pos += (speed + next) / 2 * dt`', '', '',
             'struct Car {\n    double pos = 0, speed = 0;\n    void update(double dt, double accel) {\n        double next = speed + accel * dt;\n        pos += (speed + next) / 2 * dt;\n        speed = next;\n    }\n};', '',
             [pattern('update', r'void\s+update\s*\(\s*double\s+dt', 'Write update(dt, accel).')]),
        walk('Run a fixed-step loop (dt = 0.1) for 2 s with accel 4, printing each whole second', '', '',
             MAIN('Car car;\nconst double dt = 0.1;\nfor (int step = 1; step <= 20; ++step) {\n    car.update(dt, 4.0);\n    if (step % 10 == 0) {\n        std::cout << std::fixed << std::setprecision(1) << "t=" << step * dt << "s speed " << car.speed << " m/s pos " << car.pos << " m\\n";\n    }\n}'), '',
             [out('sim', 't=1.0s speed 4.0 m/s pos 2.0 m\nt=2.0s speed 8.0 m/s pos 8.0 m')]),
    ], start=head('iomanip', 'iostream')),
    assignment('Step counter', '''
        With `dt = 1.0 / 60`, accumulate frames of `0.05` seconds, five times, stepping while `accumulator >= dt`. Print the number of steps.
    ''', ['Prints `15`'],
        prog(MAIN('const double dt = 1.0 / 60;\ndouble acc = 0;\nint steps = 0;\nfor (int f = 0; f < 5; ++f) {\n    acc += 0.05;\n    while (acc >= dt) {\n        ++steps;\n        acc -= dt;\n    }\n}\nstd::cout << steps << "\\n";')), ['cpp.game-loop'],
        [out('Prints `15`', '15')], ['0.25 s × 60 Hz.']),
], [('What is a fixed timestep?', 'Simulating in equal time slices regardless of frame rate.')])

lesson(2, 'Entity-component systems', 15, ['cpp.ecs'], [
    teach('Data, not hierarchies', '''
        Deep class hierarchies (`Enemy : Character : Entity`) get rigid. **ECS** splits a game into:

        - **Entities**: just IDs.
        - **Components**: plain data (`Position`, `Velocity`, `Health`) stored in arrays.
        - **Systems**: functions that run over every entity with certain components.

        Components in contiguous arrays are cache-friendly (Module 19). Unity DOTS, Bevy and EnTT work this way.
    '''),
    cread('Component arrays', [
        line('std::vector<Position> pos{{0, 0}, {10, 0}};', 'Index = entity id.'),
        line('std::vector<Velocity> vel{{1, 0}, {0, 2}};', ''),
        line('for (std::size_t e = 0; e < pos.size(); ++e) { pos[e].x += vel[e].dx; pos[e].y += vel[e].dy; }', 'The movement system.'),
        line('std::cout << pos[1].x << "," << pos[1].y << "\\n";', '', ('What prints?', ['`10,2`', '`11,0`'], 0, '')),
    ], output='10,2', inc=('iostream', 'vector'), pre=[line('struct Position { double x, y; };', ''), line('struct Velocity { double dx, dy; };', '')]),
    teach('Optional components', '''
        Not every entity has every component. A simple approach: `std::unordered_map<Entity, Health>` for sparse components, or a bitmask per entity saying which components it has. Real ECS libraries use sparse sets or archetypes.
    '''),
    cread('Sparse component', [
        line('std::unordered_map<int, int> health{{0, 100}, {2, 40}};', 'Entity 1 has no health (scenery).'),
        line('for (auto& [e, hp] : health) hp -= 10;', 'The damage system touches only entities with health.'),
        line('std::cout << health[2] << " " << health.size() << "\\n";', '', ('What prints?', ['`30 2`', '`40 3`'], 0, '')),
    ], output='30 2', inc=('iostream', 'unordered_map')),
    quiz(
        ('In ECS, an entity is...', ['an ID', 'a class hierarchy'], 0, ''),
        ('Systems operate on...', ['all entities with certain components', 'one object'], 0, ''),
    ),
    typealong('Tiny ECS world', '''
        ```
        entity 0 at (2, 0)
        entity 1 at (10, 4)
        entity 2 at (5, 5)
        ```
    ''', ['cpp.ecs', 'cpp.struct', 'cpp.map', 'cpp.vector'], [
        walk('Write `struct World` with `std::vector<Position> pos` and `std::unordered_map<int, Velocity> vel`, plus `int spawn(Position p)`', '', '',
             'struct Position {\n    double x, y;\n};\n\nstruct Velocity {\n    double dx, dy;\n};\n\nstruct World {\n    std::vector<Position> pos;\n    std::unordered_map<int, Velocity> vel;\n    int spawn(Position p) {\n        pos.push_back(p);\n        return static_cast<int>(pos.size()) - 1;\n    }\n};', '',
             [pattern('world', r'struct\s+World', 'Write World.')]),
        walk('Write `void movement(World& w, double dt)` iterating only entities with velocity; spawn three (one static), run 2 steps of dt=1, print positions', '', '',
             'void movement(World& w, double dt) {\n    for (auto& [e, v] : w.vel) {\n        w.pos[e].x += v.dx * dt;\n        w.pos[e].y += v.dy * dt;\n    }\n}\n\n' + MAIN('World w;\nint a = w.spawn({0, 0});\nint b = w.spawn({10, 0});\nw.spawn({5, 5});\nw.vel[a] = {1, 0};\nw.vel[b] = {0, 2};\nfor (int i = 0; i < 2; ++i) movement(w, 1.0);\nfor (std::size_t e = 0; e < w.pos.size(); ++e) std::cout << "entity " << e << " at (" << w.pos[e].x << ", " << w.pos[e].y << ")\\n";'), '',
             [out('ecs', 'entity 0 at (2, 0)\nentity 1 at (10, 4)\nentity 2 at (5, 5)')]),
    ], start=head('iostream', 'unordered_map', 'vector')),
    assignment('Damage system', '''
        Store health in `std::vector<int> hp{100, 50, 20}` and armor in `std::unordered_map<int, int> armor{{0, 5}}`. Apply 30 damage to everyone, minus armor where present (`dmg - armor`). Print the three hp values: `75 20 -10`.
    ''', ['Prints `75 20 -10`'],
        prog(MAIN('std::vector<int> hp{100, 50, 20};\nstd::unordered_map<int, int> armor{{0, 5}};\nfor (std::size_t e = 0; e < hp.size(); ++e) {\n    int dmg = 30;\n    auto it = armor.find(static_cast<int>(e));\n    if (it != armor.end()) dmg -= it->second;\n    hp[e] -= dmg;\n}\nstd::cout << hp[0] << " " << hp[1] << " " << hp[2] << "\\n";'), ('iostream', 'unordered_map', 'vector')),
        ['cpp.ecs', 'cpp.map', 'cpp.vector'], [out('Prints `75 20 -10`', '75 20 -10')], ['find() to avoid inserting.']),
], [('What are the three parts of ECS?', 'Entities (ids), components (data), systems (logic).')])

lesson(3, 'Collision detection', 15, ['cpp.collision'], [
    teach('Boxes and circles', '''
        Most games test simple shapes first:

        - **AABB** (axis-aligned boxes) overlap when they overlap on both x and y:
          `a.minX < b.maxX && a.maxX > b.minX && a.minY < b.maxY && a.maxY > b.minY`
        - **Circles** overlap when the distance between centres < sum of radii (compare squared distances to skip `sqrt`).

        With many objects, a **broad phase** (grid or tree) avoids testing every pair (O(n²)).
    '''),
    cread('AABB', [
        line('Box car{0, 0, 4, 2}, wall{3, 1, 6, 5};', ''),
        line('std::cout << overlaps(car, wall) << overlaps(car, Box{5, 5, 6, 6}) << "\\n";', '', ('What prints?', ['`10`', '`11`'], 0, '')),
    ], output='10', pre=[line('struct Box { double minX, minY, maxX, maxY; };', ''), line('bool overlaps(Box a, Box b) { return a.minX < b.maxX && a.maxX > b.minX && a.minY < b.maxY && a.maxY > b.minY; }', '')]),
    teach('Uniform grid', '''
        Put each object in the grid cells it touches; only test objects sharing a cell. For racing games with hundreds of cars and barriers this turns millions of checks into thousands.
    '''),
    cread('Circles without sqrt', [
        line('auto hit = [](double ax, double ay, double ar, double bx, double by, double br) { double dx = ax - bx, dy = ay - by, r = ar + br; return dx * dx + dy * dy < r * r; };', ''),
        line('std::cout << hit(0, 0, 1, 1.5, 0, 1) << hit(0, 0, 1, 3, 0, 1) << "\\n";', '', ('What prints?', ['`10`', '`11`'], 0, '')),
    ], output='10'),
    quiz(
        ('Why compare squared distances?', ['To avoid a slow sqrt', 'Accuracy'], 0, ''),
        ('What does a broad phase do?', ['Cuts down which pairs to test', 'Draws shapes'], 0, ''),
    ),
    typealong('Track limits', '''
        ```
        car 0 hits barrier 1
        car 2 hits barrier 0
        ```
    ''', ['cpp.collision', 'cpp.struct', 'cpp.vector'], [
        walk('Write `struct Box` and `bool overlaps(const Box&, const Box&)`', '', '',
             'struct Box {\n    double minX, minY, maxX, maxY;\n};\n\nbool overlaps(const Box& a, const Box& b) {\n    return a.minX < b.maxX && a.maxX > b.minX && a.minY < b.maxY && a.maxY > b.minY;\n}', '',
             [pattern('aabb', r'bool\s+overlaps', 'Write overlaps.')]),
        walk('Test three cars against two barriers and print each hit', '', '',
             MAIN('std::vector<Box> cars{{0, 0, 2, 1}, {5, 5, 7, 6}, {9, 0, 11, 1}};\nstd::vector<Box> barriers{{10, -1, 12, 3}, {1, 0.5, 3, 2}};\nfor (std::size_t c = 0; c < cars.size(); ++c)\n    for (std::size_t b = 0; b < barriers.size(); ++b)\n        if (overlaps(cars[c], barriers[b])) std::cout << "car " << c << " hits barrier " << b << "\\n";'), '',
             [out('hits', 'car 0 hits barrier 1\ncar 2 hits barrier 0')]),
    ], start=head('iostream', 'vector')),
    assignment('Point in box', '''
        Write `bool contains(Box b, double x, double y)` (inclusive edges) for `struct Box { double minX, minY, maxX, maxY; };`. Print `contains({0, 0, 10, 5}, 3, 4)` and `contains({0, 0, 10, 5}, 11, 1)` on one line: `10`.
    ''', ['Prints `10`'],
        prog('struct Box {\n    double minX, minY, maxX, maxY;\n};\n\nbool contains(Box b, double x, double y) {\n    return x >= b.minX && x <= b.maxX && y >= b.minY && y <= b.maxY;\n}\n\n' + MAIN('std::cout << contains({0, 0, 10, 5}, 3, 4) << contains({0, 0, 10, 5}, 11, 1) << "\\n";')),
        ['cpp.collision', 'cpp.struct'], [out('Prints `10`', '10')], ['Four comparisons.']),
], [('When do two AABBs overlap?', 'When their ranges overlap on both the x and y axes.')])
