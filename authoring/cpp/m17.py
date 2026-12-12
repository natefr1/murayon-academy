# C++ Module 17: graphics.
MOD[0] = 'cpp-m17'

CONCEPTS.update({
    'cpp.operators': 'operator overloading for math types',
    'cpp.framebuffer': 'framebuffers and rasterising',
    'cpp.transforms': 'transforms: rotation and matrices',
})

lesson(1, 'Vector maths types', 15, ['cpp.operators'], [
    teach('Making + work for your types', '''
        Graphics and physics code is full of 2D/3D vectors. **Operator overloading** makes them read like maths:

        ```cpp
        struct Vec2 {
            double x = 0, y = 0;
            Vec2 operator+(Vec2 o) const { return {x + o.x, y + o.y}; }
            Vec2 operator*(double s) const { return {x * s, y * s}; }
            double length() const { return std::sqrt(x * x + y * y); }
        };
        Vec2 pos = start + velocity * dt;
        ```

        Overload only where the meaning is obvious.
    '''),
    cread('Vectors', [
        line('Vec2 pos{0, 0}, vel{3, 4};', ''),
        line('pos = pos + vel * 2;', ''),
        line('std::cout << pos.x << "," << pos.y << " len " << vel.length() << "\\n";', '', ('What prints?', ['`6,8 len 5`', '`3,4 len 5`'], 0, '')),
    ], output='6,8 len 5', inc=('cmath', 'iostream'),
       pre=[line('struct Vec2 {', ''), line('    double x = 0, y = 0;', ''), line('    Vec2 operator+(Vec2 o) const { return {x + o.x, y + o.y}; }', ''), line('    Vec2 operator*(double s) const { return {x * s, y * s}; }', ''), line('    double length() const { return std::sqrt(x * x + y * y); }', ''), line('};', '')]),
    teach('Dot product and printing', '''
        `a.x*b.x + a.y*b.y` (the **dot product**) tells you how aligned two directions are: lighting, field of view, "is the enemy in front of me?". Overload `operator<<` to print your types with `std::cout`.
    '''),
    cread('operator<<', [
        line('std::cout << Vec2{1.5, -2} << "\\n";', '', ('What prints?', ['`(1.5, -2)`', 'An error'], 0, '')),
    ], output='(1.5, -2)', pre=[line('struct Vec2 { double x, y; };', ''), line('std::ostream& operator<<(std::ostream& os, Vec2 v) { return os << "(" << v.x << ", " << v.y << ")"; }', 'Returns the stream so << chains.')]),
    quiz(
        ('What does `a.x*b.x + a.y*b.y` compute?', ['The dot product', 'The length'], 0, ''),
        ('Why return the stream from operator<<?', ['So calls can chain', 'Speed'], 0, ''),
    ),
    typealong('Projectile', '''
        ```
        t=0 (0, 0)
        t=1 (10, 15.1)
        t=2 (20, 20.4)
        ```
    ''', ['cpp.operators', 'cpp.struct'], [
        walk('Write `struct Vec2` with `+`, `*` (scalar) and an `operator<<`', '', '',
             'struct Vec2 {\n    double x = 0, y = 0;\n    Vec2 operator+(Vec2 o) const { return {x + o.x, y + o.y}; }\n    Vec2 operator*(double s) const { return {x * s, y * s}; }\n};\n\nstd::ostream& operator<<(std::ostream& os, Vec2 v) {\n    return os << "(" << v.x << ", " << v.y << ")";\n}', '',
             [pattern('ops', r'operator\+[\s\S]*operator\*[\s\S]*operator<<', 'Write all three operators.')]),
        walk('Simulate 2 steps of dt=1 with velocity (10, 20) and gravity (0, -9.8), printing each position', 'Update velocity by half a step, move, then the other half.', '',
             MAIN('Vec2 pos{0, 0}, vel{10, 20};\nconst Vec2 g{0, -9.8};\nfor (int t = 0; t <= 2; ++t) {\n    std::cout << "t=" << t << " " << pos << "\\n";\n    vel = vel + g * 0.5;\n    pos = pos + vel;\n    vel = vel + g * 0.5;\n}'), 'Half-step velocity updates make this exact for constant gravity.',
             [out('proj', 't=0 (0, 0)\nt=1 (10, 15.1)\nt=2 (20, 20.4)')]),
    ], start=head('iostream')),
    assignment('Dot product', '''
        Write `struct Vec2 { double x, y; };` and a free function `double dot(Vec2 a, Vec2 b)`. Print `dot({1, 0}, {0, 1})` and `dot({2, 3}, {4, 5})`.
    ''', ['Prints `0` then `23`'],
        prog('struct Vec2 {\n    double x, y;\n};\n\ndouble dot(Vec2 a, Vec2 b) {\n    return a.x * b.x + a.y * b.y;\n}\n\n' + MAIN('std::cout << dot({1, 0}, {0, 1}) << "\\n" << dot({2, 3}, {4, 5}) << "\\n";')), ['cpp.operators', 'cpp.struct'],
        [out('Prints `0` then `23`', '0\n23')], ['8 + 15.']),
], [('What is operator overloading?', 'Defining what operators like + mean for your own types.')])

lesson(2, 'Framebuffers', 15, ['cpp.framebuffer'], [
    teach('An image is an array', '''
        A screen is a **framebuffer**: width × height pixels in one contiguous block. Pixel (x, y) lives at index `y * width + x`.

        ```cpp
        std::vector<std::uint32_t> pixels(w * h);   // 0xRRGGBB each
        pixels[y * w + x] = 0xFF0000;               // red
        ```

        Rasterising = deciding which pixels a shape covers. GPUs do this billions of times a second; you'll do it with characters.
    '''),
    cread('Index maths', [
        line('const int w = 4;', ''),
        line('std::vector<char> fb(w * 2, \'.\');', ''),
        line('fb[1 * w + 2] = \'#\';', 'Pixel (2, 1).'),
        line('for (int y = 0; y < 2; ++y) { for (int x = 0; x < w; ++x) std::cout << fb[y * w + x]; std::cout << "\\n"; }', ''),
    ], output='....\n..#.', inc=('iostream', 'vector')),
    teach('Drawing shapes', '''
        A filled rectangle is two loops. A circle: a pixel is inside when `(x-cx)² + (y-cy)² <= r²`. Lines use Bresenham's algorithm (integer-only stepping).
    '''),
    cread('Circle test', [
        line('for (int y = -2; y <= 2; ++y) { for (int x = -2; x <= 2; ++x) std::cout << (x * x + y * y <= 4 ? \'o\' : \'.\'); std::cout << "\\n"; }', ''),
    ], output='..o..\n.ooo.\nooooo\n.ooo.\n..o..'),
    quiz(
        ('Index of pixel (x, y) in a w-wide buffer?', ['`y * w + x`', '`x * w + y`'], 0, ''),
        ('Inside a circle when...', ['`dx² + dy² <= r²`', '`dx + dy <= r`'], 0, ''),
    ),
    typealong('Mini canvas', '''
        ```
        ..........
        .####.....
        .####..o..
        .####.ooo.
        .......o..
        ```
    ''', ['cpp.framebuffer', 'cpp.class', 'cpp.vector'], [
        walk('Write `class Canvas` with width, height, a `std::vector<char>` and `set(x, y, c)` (bounds-checked), `rect`, `circle` and `print`', '', '',
             'class Canvas {\n    int w, h;\n    std::vector<char> px;\npublic:\n    Canvas(int width, int height) : w(width), h(height), px(width * height, \'.\') {}\n    void set(int x, int y, char c) {\n        if (x >= 0 && x < w && y >= 0 && y < h) px[y * w + x] = c;\n    }\n    void rect(int x0, int y0, int rw, int rh, char c) {\n        for (int y = y0; y < y0 + rh; ++y)\n            for (int x = x0; x < x0 + rw; ++x) set(x, y, c);\n    }\n    void circle(int cx, int cy, int r, char c) {\n        for (int y = cy - r; y <= cy + r; ++y)\n            for (int x = cx - r; x <= cx + r; ++x)\n                if ((x - cx) * (x - cx) + (y - cy) * (y - cy) <= r * r) set(x, y, c);\n    }\n    void print() const {\n        for (int y = 0; y < h; ++y) {\n            for (int x = 0; x < w; ++x) std::cout << px[y * w + x];\n            std::cout << "\\n";\n        }\n    }\n};', '',
             [pattern('canvas', r'y\s*\*\s*w\s*\+\s*x', 'Index with y * w + x.')]),
        walk('Draw a 4×3 rect at (1, 1) and a radius-1 circle at (7, 3) on a 10×5 canvas', '', '',
             MAIN('Canvas c(10, 5);\nc.rect(1, 1, 4, 3, \'#\');\nc.circle(7, 3, 1, \'o\');\nc.print();'), '',
             [out('canvas', '..........\n.####.....\n.####..o..\n.####.ooo.\n.......o..')]),
    ], start=head('iostream', 'vector')),
    assignment('Diagonal', '''
        On a 5×5 buffer of `.`, set every pixel where x == y to `#` and print it (a diagonal from top-left).
    ''', ['Prints a 5×5 diagonal of #'],
        prog(MAIN('const int n = 5;\nstd::vector<char> fb(n * n, \'.\');\nfor (int i = 0; i < n; ++i) fb[i * n + i] = \'#\';\nfor (int y = 0; y < n; ++y) {\n    for (int x = 0; x < n; ++x) std::cout << fb[y * n + x];\n    std::cout << "\\n";\n}'), ('iostream', 'vector')),
        ['cpp.framebuffer', 'cpp.vector'], [out('Prints a 5×5 diagonal of #', '#....\n.#...\n..#..\n...#.\n....#')], ['Index i * n + i.']),
], [('What is a framebuffer?', 'A contiguous array of pixels indexed y * width + x.')])

lesson(3, 'Transforms', 15, ['cpp.transforms'], [
    teach('Rotating points', '''
        Rotating (x, y) by angle θ around the origin:

        ```text
        x' = x·cosθ − y·sinθ
        y' = x·sinθ + y·cosθ
        ```

        Games combine **scale, rotate, translate** into one **matrix** and multiply every vertex by it. A 2D affine transform fits in a 3×3 matrix; 3D uses 4×4 (what GLM and DirectXMath give you).
    '''),
    cread('Rotate 90°', [
        line('const double pi = std::acos(-1.0);', ''),
        line('double a = pi / 2, x = 1, y = 0;', ''),
        line('double rx = x * std::cos(a) - y * std::sin(a), ry = x * std::sin(a) + y * std::cos(a);', ''),
        line('std::cout << std::round(rx) << " " << std::round(ry) << "\\n";', 'Rounded to hide tiny float errors.', ('What prints?', ['`0 1`', '`1 0`'], 0, '')),
    ], output='0 1', inc=('cmath', 'iostream')),
    teach('Matrices', '''
        ```cpp
        struct Mat2 { double a, b, c, d; };     // [a b; c d]
        Vec2 operator*(Mat2 m, Vec2 v) { return {m.a*v.x + m.b*v.y, m.c*v.x + m.d*v.y}; }
        ```

        Multiplying matrices combines transforms; order matters (rotate-then-move ≠ move-then-rotate).
    '''),
    cread('Scale matrix', [
        line('Mat2 scale{2, 0, 0, 3};', ''),
        line('Vec2 p = scale * Vec2{1, 1};', ''),
        line('std::cout << p.x << " " << p.y << "\\n";', '', ('What prints?', ['`2 3`', '`1 1`'], 0, '')),
    ], output='2 3', pre=[line('struct Vec2 { double x, y; };', ''), line('struct Mat2 { double a, b, c, d; };', ''), line('Vec2 operator*(Mat2 m, Vec2 v) { return {m.a * v.x + m.b * v.y, m.c * v.x + m.d * v.y}; }', '')]),
    quiz(
        ('Does transform order matter?', ['Yes', 'No'], 0, ''),
        ('3D transforms usually use...', ['4×4 matrices', '2×2 matrices'], 0, ''),
    ),
    typealong('Spinning square', '''
        ```
        (1, 0) (0, 1) (-1, 0) (0, -1)
        ```
    ''', ['cpp.transforms', 'cpp.operators'], [
        walk('Write `struct Vec2`, `struct Mat2` and `Mat2 rotation(double radians)` plus `Vec2 operator*(Mat2, Vec2)`', '', '',
             'struct Vec2 {\n    double x, y;\n};\n\nstruct Mat2 {\n    double a, b, c, d;\n};\n\nMat2 rotation(double r) {\n    return {std::cos(r), -std::sin(r), std::sin(r), std::cos(r)};\n}\n\nVec2 operator*(Mat2 m, Vec2 v) {\n    return {m.a * v.x + m.b * v.y, m.c * v.x + m.d * v.y};\n}', '',
             [pattern('rot', r'Mat2\s+rotation\s*\(\s*double', 'Write rotation().')]),
        walk('Rotate (1, 0) by 0°, 90°, 180°, 270° and print rounded coordinates (use `+ 0.0` to avoid printing -0)', '', '',
             MAIN('const double pi = std::acos(-1.0);\nfor (int k = 0; k < 4; ++k) {\n    Vec2 p = rotation(k * pi / 2) * Vec2{1, 0};\n    if (k) std::cout << " ";\n    std::cout << "(" << std::round(p.x) + 0.0 << ", " << std::round(p.y) + 0.0 << ")";\n}\nstd::cout << "\\n";'), '',
             [out('spin', '(1, 0) (0, 1) (-1, 0) (0, -1)')]),
    ], start=head('cmath', 'iostream')),
    assignment('Translate then scale', '''
        Using `struct Vec2 { double x, y; };`, write `Vec2 translate(Vec2 p, Vec2 d)` and `Vec2 scale(Vec2 p, double s)`. Print `scale(translate({1, 2}, {3, 0}), 2)` as `8 4` and `translate(scale({1, 2}, 2), {3, 0})` as `5 4`.
    ''', ['Prints `8 4` then `5 4`'],
        prog('struct Vec2 {\n    double x, y;\n};\n\nVec2 translate(Vec2 p, Vec2 d) { return {p.x + d.x, p.y + d.y}; }\nVec2 scale(Vec2 p, double s) { return {p.x * s, p.y * s}; }\n\n' + MAIN('Vec2 a = scale(translate({1, 2}, {3, 0}), 2);\nVec2 b = translate(scale({1, 2}, 2), {3, 0});\nstd::cout << a.x << " " << a.y << "\\n" << b.x << " " << b.y << "\\n";')),
        ['cpp.transforms'], [out('Prints `8 4` then `5 4`', '8 4\n5 4')], ['Order changes the result.']),
], [('Formula for rotating a point?', "x' = x cosθ − y sinθ, y' = x sinθ + y cosθ.")])
