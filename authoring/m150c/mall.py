# MATH150 Geometry and Spatial Reasoning.

M('m150-m01', {'m150.angles': 'angle relationships', 'm150.congruence': 'congruence and similarity', 'm150.proof': 'geometric proof'})

L('Angle relationships', 15, ['m150.angles'], [
    ('Lines and angles', '''
        - Angles on a straight line sum to 180°; around a point, 360°
        - Vertically opposite angles are equal
        - With parallel lines cut by a transversal: corresponding angles equal, alternate angles equal, co-interior angles sum to 180°
        - Triangle angles sum to 180°; an exterior angle equals the sum of the two opposite interior angles
    ''', 'Checking the triangle sum with coordinates', '''
        import math
        def angle(p, q, r):  ## angle at q
            a = (p[0] - q[0], p[1] - q[1])
            b = (r[0] - q[0], r[1] - q[1])
            return math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))))
        A, B, C = (0, 0), (7, 1), (3, 5)
        print(round(angle(B, A, C) + angle(A, B, C) + angle(A, C, B), 9))
    '''),
    ('Polygon angles', '''
        Interior angles of an n-gon sum to (n − 2) × 180° (split it into triangles). Regular n-gon: each interior angle (n − 2)·180°/n; exterior angles always sum to 360°.
    ''', 'Regular polygon angles', '''
        for n in (3, 4, 5, 6, 8, 12):
            print(n, (n - 2) * 180, round((n - 2) * 180 / n, 2))
    ''')],
    [P('Third angle of a triangle with 48° and 67°', 65, '180 − 115.', unit='°'),
     P('Interior angle sum of a hexagon', 720, '4 × 180.', unit='°'),
     P('Each interior angle of a regular octagon', 135, '1080/8.', unit='°'),
     P('Co-interior angle partner of 112°', 68, 'Sum to 180.', unit='°')],
    [('Alternate angles on parallel lines are...', ['equal', 'supplementary'], 0, ''),
     ('Exterior angles of any convex polygon sum to...', ['360°', '180°'], 0, '')],
    ('Polygon checker', [
        ('Interior angles of any simple polygon from its vertices', 'import math\ndef interior_angles(pts):\n    n = len(pts)\n    out = []\n    for i in range(n):\n        p, q, r = pts[i - 1], pts[i], pts[(i + 1) % n]\n        a1 = math.atan2(p[1] - q[1], p[0] - q[0])\n        a2 = math.atan2(r[1] - q[1], r[0] - q[0])\n        out.append(math.degrees((a1 - a2) % (2 * math.pi)))\n    return out'),
        ('A counter-clockwise pentagon: angles and their sum', 'ang = interior_angles([(0, 0), (4, 0), (5, 3), (2, 5), (-1, 3)])\nprint([round(a, 2) for a in ang], round(sum(ang), 6))')]),
    ('Exterior angle', '''
        A triangle has interior angles 40° and 75° at A and B. Print the exterior angle at C.
    ''', 'print(40 + 75)', 'Equals the sum of the two opposite interior angles.'),
    ('Angle sum of an n-gon?', '(n − 2) × 180°.'))

L('Congruence and similarity', 18, ['m150.congruence'], [
    ('Same shape, same size', '''
        **Congruent** triangles: identical shape and size. Tests: SSS, SAS, ASA, AAS, RHS (right angle, hypotenuse, side). SSA is not enough (ambiguous case).

        **Similar** triangles: same shape, scaled. Tests: AA, SSS in proportion, SAS with proportional sides.

        Scale factor k: lengths ×k, areas ×k², volumes ×k³.
    ''', 'Similar triangles measure heights', '''
        stick, stick_shadow, tower_shadow = 1.5, 2.0, 38.0
        print(stick / stick_shadow * tower_shadow)
    '''),
    ('Scaling laws', '''
        Double the size of an object: area ×4, volume (and mass) ×8. That's why large animals need thick legs, and why scale models don't behave like the full-size thing.
    ''', 'Square-cube law', '''
        for k in (1, 2, 3, 10):
            print(k, k ** 2, k ** 3, round(k ** 3 / k ** 2, 2))  ## weight per area of support grows like k
    ''')],
    [P('Tower height: 1.5 m stick casts 2 m, tower casts 38 m', 28.5, 'Similar triangles.', unit='m'),
     P('Area factor for a scale factor of 3', 9, 'k².'),
     P('Volume factor for a scale factor of 3', 27, 'k³.'),
     P('Model scale: a 1:50 model wing of 0.3 m; real wing (m)', 15, '× 50.', unit='m')],
    [('Is SSA a valid congruence test?', ['No', 'Yes'], 0, 'Two different triangles can fit.'),
     ('Doubling linear size multiplies volume by...', ['8', '4'], 0, '')],
    ('Similarity tester', [
        ('Sorted side ratios of two triangles', 'import math\ndef sides(t):\n    return sorted(math.dist(t[i], t[(i + 1) % 3]) for i in range(3))\ndef similar(t1, t2):\n    r = [b / a for a, b in zip(sides(t1), sides(t2))]\n    return max(r) - min(r) < 1e-9, round(r[0], 6)'),
        ('Compare two pairs', 'print(similar([(0, 0), (3, 0), (0, 4)], [(1, 1), (7, 1), (1, 9)]), similar([(0, 0), (3, 0), (0, 4)], [(0, 0), (4, 0), (0, 4)]))')]),
    ('Map scale', '''
        On a 1:25,000 map, a lake has area 12 cm². Print its real area in km².
    ''', 'print(12 * 25000 ** 2 / 1e10)', 'Areas scale by k²; 1 km² = 10¹⁰ cm².'),
    ('Scale factor k affects areas and volumes how?', 'Areas by k², volumes by k³.'))

L('Geometric proof', 18, ['m150.proof'], [
    ('Arguing from what is known', '''
        A proof is a chain of statements, each justified by a definition, an earlier result or a given fact.

        Example: the angles of a triangle sum to 180°. Draw a line through one vertex parallel to the opposite side. The two alternate angles equal the base angles, and together with the top angle they form a straight line: 180°.

        A numerical check is evidence; a proof is certainty for **every** case.
    ''', 'Evidence for a theorem on random triangles', '''
        import math, random
        random.seed(1)
        def angle(p, q, r):
            a = (p[0] - q[0], p[1] - q[1]); b = (r[0] - q[0], r[1] - q[1])
            return math.degrees(math.acos(max(-1, min(1, (a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))))))
        worst = 0.0
        for _ in range(1000):
            A, B, C = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(3)]
            worst = max(worst, abs(angle(B, A, C) + angle(A, B, C) + angle(A, C, B) - 180))
        print(worst < 1e-6)
    '''),
    ("Pythagoras' theorem", '''
        One proof: four copies of a right triangle (legs a, b, hypotenuse c) arranged inside a square of side a + b leave a tilted square of side c in the middle. (a + b)² = 4·(ab/2) + c² → a² + b² = c².

        Converse: if a² + b² = c², the angle is right. Builders check corners with a 3-4-5 rope.
    ''', 'Checking corners with 3-4-5', '''
        for a, b, c in [(3, 4, 5), (0.6, 0.8, 1.0), (5, 12, 13), (6, 8, 10.2)]:
            print((a, b, c), abs(a * a + b * b - c * c) < 1e-9)
    ''')],
    [P('Hypotenuse of legs 5 and 12', 13, '√169.'),
     P('Leg b with a = 8, c = 17', 15, '√(289 − 64).'),
     P('Diagonal (four decimals) of a 3 m × 4 m × 12 m box', 13, '√(9 + 16 + 144).', tol=0.0001, unit='m')],
    [('A numerical check of a theorem is...', ['evidence, not proof', 'a proof'], 0, ''),
     ('If a² + b² = c² then the triangle...', ['has a right angle', 'is equilateral'], 0, 'The converse of Pythagoras.')],
    ('Pythagorean triples', [
        ("Euclid's formula: m² − n², 2mn, m² + n²", 'triples = sorted({tuple(sorted((m * m - n * n, 2 * m * n))) + (m * m + n * n,) for m in range(2, 8) for n in range(1, m)})'),
        ('List them and verify each', 'print(triples[:6], all(a * a + b * b == c * c for a, b, c in triples))')]),
    ('Square corner', '''
        A wall frame measures 2.4 m and 3.2 m along two edges and 4.05 m across the diagonal. Print the diagonal it should have, and whether it is within 1 cm.
    ''', 'import math\nd = math.hypot(2.4, 3.2)\nprint(d, abs(d - 4.05) <= 0.01)', 'Pythagoras gives 4.0.'),
    ('Why prove instead of measure?', 'A proof covers every case with certainty; measurements only show particular cases.'))

M('m150-m02', {'m150.circles': 'circle facts and measures', 'm150.circle-theorems': 'circle theorems', 'm150.polygon-area': 'area of polygons'})

L('Circles', 15, ['m150.circles'], [
    ('Measures of a circle', '''
        Circumference 2πr, area πr². Arc length rθ and sector area ½r²θ (θ in radians).

        A chord at distance d from the centre has length 2√(r² − d²). A tangent is perpendicular to the radius at its touching point.
    ''', 'Belt around two pulleys of equal size', '''
        import math
        r, d = 0.1, 0.6  ## pulley radius, centre distance (m)
        print(round(2 * d + 2 * math.pi * r, 4))
    '''),
    ('Chords and segments', '''
        Segment area (between chord and arc) = sector − triangle = ½r²(θ − sin θ). Used for tank volumes, road curves and arches.
    ''', 'Liquid in a horizontal tank', '''
        import math
        r, depth = 1.0, 0.5
        theta = 2 * math.acos((r - depth) / r)
        print(round(theta, 4), round(0.5 * r * r * (theta - math.sin(theta)), 4))  ## cross-section area of liquid
    ''')],
    [P('Circumference (four decimals) of r = 3', '6*math.pi', '2πr.', tol=0.0001),
     P('Area (four decimals) of r = 3', '9*math.pi', 'πr².', tol=0.0001),
     P('Chord length: r = 5, distance from centre 3', 8, '2√(25 − 9).'),
     P('Sector area (four decimals): r = 4, θ = 60°', '0.5*16*math.pi/3', '½r²θ.', tol=0.0001)],
    [('A tangent meets the radius at...', ['90°', '45°'], 0, ''),
     ('Segment area =', ['sector − triangle', 'sector + triangle'], 0, '')],
    ('Tank gauge', [
        ('Litres in a horizontal cylinder (r = 0.6 m, L = 2.5 m) by depth', 'import math\nr, L = 0.6, 2.5\ndef litres(h):\n    th = 2 * math.acos((r - h) / r)\n    return 0.5 * r * r * (th - math.sin(th)) * L * 1000'),
        ('Gauge table every 0.2 m', 'print([(round(h, 1), round(litres(h))) for h in (0.2, 0.4, 0.6, 0.8, 1.0, 1.2)])')]),
    ('Wheel turns', '''
        A wheel of diameter 0.65 m travels 1 km. Print the number of turns, rounded to 2 decimals.
    ''', 'import math\nprint(round(1000 / (math.pi * 0.65), 2))', 'Distance / circumference.'),
    ('Chord length formula?', '2√(r² − d²), with d the distance from the centre.'))

L('Circle theorems', 18, ['m150.circle-theorems'], [
    ('Angles in circles', '''
        - The angle at the centre is twice the angle at the circumference on the same arc
        - Angles in the same segment are equal
        - The angle in a semicircle is 90° (Thales)
        - Opposite angles of a cyclic quadrilateral sum to 180°
        - Tangents from an external point are equal in length

        Thales' theorem lets you find the centre of a circle with a set square.
    ''', "Thales' theorem numerically", '''
        import math
        A, B = (-1, 0), (1, 0)
        for t in (0.4, 1.2, 2.5):
            P = (math.cos(t), math.sin(t))
            u = (A[0] - P[0], A[1] - P[1]); v = (B[0] - P[0], B[1] - P[1])
            print(round(u[0] * v[0] + u[1] * v[1], 12))  ## dot product 0: right angle
    '''),
    ('Circle through three points', '''
        Any three non-collinear points lie on exactly one circle: its centre is where the perpendicular bisectors of the chords meet. Used in GPS-free positioning, CAD and finding the curvature of a path.
    ''', 'Circumcentre', '''
        def circumcentre(a, b, c):
            d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
            ux = ((a[0] ** 2 + a[1] ** 2) * (b[1] - c[1]) + (b[0] ** 2 + b[1] ** 2) * (c[1] - a[1]) + (c[0] ** 2 + c[1] ** 2) * (a[1] - b[1])) / d
            uy = ((a[0] ** 2 + a[1] ** 2) * (c[0] - b[0]) + (b[0] ** 2 + b[1] ** 2) * (a[0] - c[0]) + (c[0] ** 2 + c[1] ** 2) * (b[0] - a[0])) / d
            return ux, uy
        print(circumcentre((0, 0), (4, 0), (0, 3)))
    ''')],
    [P('Angle at the circumference if the central angle is 110°', 55, 'Half.', unit='°'),
     P('Angle in a semicircle', 90, 'Thales.', unit='°'),
     P('Opposite angle in a cyclic quadrilateral to 72°', 108, 'Sum to 180°.', unit='°'),
     P('Radius of the circle through (0,0), (4,0), (0,3)', 2.5, 'Hypotenuse/2 (Thales).')],
    [('The central angle is ___ the angle at the circumference.', ['twice', 'half'], 0, ''),
     ('Opposite angles of a cyclic quadrilateral...', ['sum to 180°', 'are equal'], 0, '')],
    ('Tangent length', [
        ('Length of the tangent from an external point: √(d² − r²)', 'import math\ncentre, r = (0, 0), 5\ntangent = lambda p: math.sqrt(math.dist(p, centre) ** 2 - r * r)'),
        ('Tangent lengths from three points', 'print([round(tangent(p), 4) for p in [(13, 0), (6, 8), (10, 10)]])')]),
    ('Arch radius', '''
        An arch spans 8 m and rises 2 m. The radius satisfies r = (s²/4 + h²)/(2h) with span s and rise h. Print r.
    ''', 'print((8 ** 2 / 4 + 2 ** 2) / (2 * 2))', 'Intersecting chords.'),
    ("Thales' theorem?", 'An angle inscribed in a semicircle is a right angle.'))

L('Area of polygons', 15, ['m150.polygon-area'], [
    ('From triangles to anything', '''
        - Triangle: ½ base × height, or ½ab sin C, or Heron's formula
        - Trapezium: ½(a + b)h
        - Any polygon from coordinates: the **shoelace formula** A = ½|Σ(xᵢyᵢ₊₁ − xᵢ₊₁yᵢ)|

        Surveyors compute land areas from boundary coordinates exactly this way.
    ''', 'Shoelace on a plot of land', '''
        pts = [(0, 0), (40, 0), (52, 30), (20, 45), (-5, 25)]
        area = 0.5 * abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1])))
        print(area)
    '''),
    ('Regular polygons', '''
        A regular n-gon with circumradius R: area ½nR² sin(360°/n). As n grows it approaches πR²: Archimedes estimated π with 96-gons.
    ''', 'Polygons approaching a circle', '''
        import math
        for n in (6, 12, 96, 1000):
            print(n, round(0.5 * n * math.sin(2 * math.pi / n), 6))
        print(round(math.pi, 6))
    ''')],
    [P('Area of a triangle with sides 7 and 10 and included angle 30°', 17.5, '½ab sin C.'),
     P('Trapezium area: parallel sides 6 and 10, height 4', 32, '½(16)·4.'),
     P('Shoelace area of (0,0), (6,0), (6,4), (0,4)', 24, 'Rectangle.')],
    [('The shoelace formula needs the vertices...', ['in order around the boundary', 'in any order'], 0, ''),
     ('As n grows, a regular n-gon’s area approaches...', ['πR²', '2πR'], 0, '')],
    ('Area of a traced shape', [
        ('A GPS trace around a field (metres)', 'pts = [(0, 0), (31, 2), (58, -4), (70, 22), (55, 48), (22, 51), (-6, 30)]'),
        ('Area in m² and hectares', 'a = 0.5 * abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1])))\nprint(a, round(a / 10000, 4))')]),
    ('Hexagon', '''
        Print the area of a regular hexagon with side 4 (circumradius 4), rounded to 4 decimals.
    ''', 'import math\nprint(round(0.5 * 6 * 16 * math.sin(math.pi / 3), 4))', '½nR² sin(360°/n).'),
    ('Shoelace formula?', 'A = ½|Σ(xᵢyᵢ₊₁ − xᵢ₊₁yᵢ)| over the vertices in order.'))

M('m150-m03', {'m150.surface-volume': 'surface area and volume', 'm150.coords-3d': '3D coordinates and distance', 'm150.vectors-3d': 'lines, planes and normals in 3D'})

L('Surface area and volume', 18, ['m150.surface-volume'], [
    ('Solids', '''
        - Prism/cylinder: V = base area × height
        - Pyramid/cone: V = ⅓ base area × height
        - Sphere: V = (4/3)πr³, surface 4πr²
        - Cylinder surface: 2πr² + 2πrh

        Material cost ~ surface area; capacity ~ volume. For a fixed volume a sphere has the least surface; among cans, height = diameter is the best.
    ''', 'Volumes of common solids', '''
        import math
        r, h = 0.05, 0.12
        print(round(math.pi * r * r * h * 1000, 4), round(math.pi * r * r * h / 3 * 1000, 4), round(4 / 3 * math.pi * r ** 3 * 1000, 4))  ## litres
    '''),
    ('Composite solids', '''
        Break complicated parts into simple solids and add (or subtract holes). A bolt: cylinder shank + hexagonal prism head. Mass = volume × density.
    ''', 'Mass of a drilled plate', '''
        import math
        L, W, T = 0.2, 0.1, 0.01  ## m
        holes, d = 4, 0.012
        V = L * W * T - holes * math.pi * (d / 2) ** 2 * T
        print(round(V * 1e6, 3), round(V * 7850, 4))  ## cm³ and kg of steel
    ''')],
    [P('Volume (four decimals, m³) of a cylinder r = 0.5, h = 2', '0.5*math.pi', 'πr²h.', tol=0.0001),
     P('Volume (four decimals) of a sphere r = 3', '36*math.pi', '(4/3)πr³.', tol=0.0001),
     P('Volume of a pyramid with base 6 × 6 and height 10', 120, '⅓·36·10.'),
     P('Surface (four decimals) of a sphere r = 2', '16*math.pi', '4πr².', tol=0.0001)],
    [('A cone holds what fraction of the cylinder with the same base and height?', ['⅓', '½'], 0, ''),
     ('For a fixed volume, the least surface area is a...', ['sphere', 'cube'], 0, '')],
    ('Tank design', [
        ('Cylindrical tank with hemispherical ends', 'import math\nr, L = 0.4, 1.5  # radius and straight length (m)\nV = math.pi * r * r * L + 4 / 3 * math.pi * r ** 3\nA = 2 * math.pi * r * L + 4 * math.pi * r * r'),
        ('Capacity in litres and surface for painting in m²', 'print(round(V * 1000, 1), round(A, 4))')]),
    ('Concrete', '''
        A cylindrical column 0.4 m in diameter and 3 m tall. Print the concrete volume (m³) rounded to 4 decimals.
    ''', 'import math\nprint(round(math.pi * 0.2 ** 2 * 3, 4))', 'πr²h.'),
    ('Pyramid and cone volume?', '⅓ × base area × height.'))

L('3D coordinates', 15, ['m150.coords-3d'], [
    ('Points in space', '''
        (x, y, z). Distance: √(Δx² + Δy² + Δz²). Midpoint: average each coordinate.

        Right-handed axes: x right, y up/forward, z toward you (conventions differ between CAD, games and robotics: check which one a tool uses).
    ''', 'Distances in 3D', '''
        import math
        A, B = (1, 2, 3), (4, 6, 15)
        print(math.dist(A, B), tuple((a + b) / 2 for a, b in zip(A, B)))
    '''),
    ('Bounding boxes', '''
        The smallest axis-aligned box around points: min and max of each coordinate. Collision detection, packaging and 3D printing start here.
    ''', 'Bounding box of a part', '''
        pts = [(0.1, 2.0, 0.5), (1.4, 0.2, 0.9), (0.8, 1.1, 2.2), (-0.3, 0.7, 1.0)]
        lo = [min(p[i] for p in pts) for i in range(3)]
        hi = [max(p[i] for p in pts) for i in range(3)]
        print(lo, hi, round((hi[0] - lo[0]) * (hi[1] - lo[1]) * (hi[2] - lo[2]), 4))
    ''')],
    [P('Distance from (1, 2, 3) to (4, 6, 15)', 13, '√(9 + 16 + 144).'),
     P('Space diagonal of a 2 × 3 × 6 box', 7, '√(4 + 9 + 36).'),
     P('Midpoint z of (1, 2, 3) and (4, 6, 15)', 9, '(3 + 15)/2.')],
    [('Distance in 3D adds...', ['Δz² under the square root', 'nothing new'], 0, ''),
     ('An axis-aligned bounding box comes from...', ['min and max of each coordinate', 'the average point'], 0, '')],
    ('Nearest neighbour in 3D', [
        ('Random points and a query', 'import math, random\nrandom.seed(2)\npts = [(random.uniform(0, 10), random.uniform(0, 10), random.uniform(0, 10)) for _ in range(500)]\nq = (5.0, 5.0, 5.0)'),
        ('Closest point and its distance', 'p = min(pts, key=lambda p: math.dist(p, q))\nprint([round(c, 3) for c in p], round(math.dist(p, q), 4))')]),
    ('Drone distance', '''
        A drone flies from (0, 0, 0) to (30, 40, 120) m. Print the straight-line distance.
    ''', 'import math\nprint(math.dist((0, 0, 0), (30, 40, 120)))', '√(900 + 1600 + 14400).'),
    ('3D distance formula?', '√(Δx² + Δy² + Δz²).'))

L('Lines, planes and normals', 18, ['m150.vectors-3d'], [
    ('Describing flat things in space', '''
        - Line: point P plus direction d: P + td
        - Plane: normal n and a point P₀: n·(X − P₀) = 0, i.e. ax + by + cz = d
        - Normal of a triangle: cross product of two edges

        Distance from a point to a plane: |n·X − d|/|n|. Normals decide lighting in 3D graphics and contact forces in physics engines.
    ''', 'Plane through three points', '''
        A, B, C = (1, 0, 0), (0, 2, 0), (0, 0, 3)
        u = [B[i] - A[i] for i in range(3)]
        v = [C[i] - A[i] for i in range(3)]
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        d = sum(n[i] * A[i] for i in range(3))
        print(n, d)  ## 6x + 3y + 2z = 6
    '''),
    ('Line meets plane', '''
        Substitute P + td into the plane equation and solve for t: t = (d − n·P)/(n·d_dir). If n·d_dir = 0, the line is parallel. This is ray casting: how renderers and laser scanners find hit points.
    ''', 'Ray hitting a floor', '''
        P, D = (0.0, 0.0, 10.0), (1.0, 2.0, -2.0)  ## ray start and direction
        n, d = (0.0, 0.0, 1.0), 0.0  ## floor z = 0
        t = (d - sum(a * b for a, b in zip(n, P))) / sum(a * b for a, b in zip(n, D))
        print(t, tuple(P[i] + t * D[i] for i in range(3)))
    ''')],
    [P('Distance from (0, 0, 0) to the plane 6x + 3y + 2z = 6 (four decimals)', 6/7, '|0 − 6|/7.', tol=0.0001),
     P('Ray parameter t where (0,0,10) + t(1,2,−2) hits z = 0', 5, '10 − 2t = 0.'),
     P('z-component of the normal (1,0,0) × (0,1,0)', 1, 'i × j = k.')],
    [('A plane is determined by...', ['a normal and a point', 'one point'], 0, ''),
     ('If n·d = 0, a line and plane are...', ['parallel', 'perpendicular'], 0, '')],
    ('Ray-triangle test', [
        ('Möller-Trumbore ray-triangle intersection', 'def hit(O, D, A, B, C, eps=1e-12):\n    sub = lambda p, q: [p[i] - q[i] for i in range(3)]\n    cross = lambda u, v: [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]\n    dot = lambda u, v: sum(u[i] * v[i] for i in range(3))\n    e1, e2 = sub(B, A), sub(C, A)\n    p = cross(D, e2)\n    det = dot(e1, p)\n    if abs(det) < eps:\n        return None\n    s = sub(O, A)\n    u = dot(s, p) / det\n    q = cross(s, e1)\n    v = dot(D, q) / det\n    t = dot(e2, q) / det\n    return round(t, 6) if u >= 0 and v >= 0 and u + v <= 1 and t > 0 else None'),
        ('Two rays against one triangle', 'tri = ((0, 0, 0), (4, 0, 0), (0, 4, 0))\nprint(hit((1, 1, 5), (0, 0, -1), *tri), hit((5, 5, 5), (0, 0, -1), *tri))')]),
    ('Point to plane', '''
        Print the distance from (3, 1, 2) to the plane x + 2y + 2z = 3.
    ''', 'import math\nprint(abs(3 + 2 + 4 - 3) / math.sqrt(1 + 4 + 4))', '|n·X − d|/|n|.'),
    ('How do you find a triangle’s normal?', 'Take the cross product of two of its edge vectors.'))

M('m150-m04', {'m150.transformations': 'translations, rotations and reflections', 'm150.scaling': 'scaling and composition', 'm150.symmetry': 'symmetry and tessellation'})

L('Rigid transformations', 18, ['m150.transformations'], [
    ('Moving shapes without changing them', '''
        - Translation: add a vector
        - Rotation about the origin by θ: (x cos θ − y sin θ, x sin θ + y cos θ)
        - Reflection in the x-axis: (x, −y); in the line y = x: (y, x)

        These preserve lengths and angles (rigid motions). Rotation about another point: translate to the origin, rotate, translate back.
    ''', 'Rotating about a pivot', '''
        import math
        def rotate_about(p, c, deg):
            t = math.radians(deg)
            x, y = p[0] - c[0], p[1] - c[1]
            return (round(c[0] + x * math.cos(t) - y * math.sin(t), 6), round(c[1] + x * math.sin(t) + y * math.cos(t), 6))
        print([rotate_about(p, (2, 1), 90) for p in [(3, 1), (4, 1), (4, 3)]])
    '''),
    ('Order matters', '''
        Rotate then translate ≠ translate then rotate. Two reflections in intersecting lines equal a rotation by twice the angle between them.
    ''', 'Two reflections make a rotation', '''
        import math
        reflect = lambda p, a: (p[0] * math.cos(2 * a) + p[1] * math.sin(2 * a), p[0] * math.sin(2 * a) - p[1] * math.cos(2 * a))  ## line at angle a
        p = (1.0, 0.0)
        q = reflect(reflect(p, 0.0), math.radians(30))
        print([round(c, 6) for c in q], [round(math.cos(math.radians(60)), 6), round(math.sin(math.radians(60)), 6)])
    ''')],
    [P('x-coordinate of (3, 0) rotated 90° about the origin', 0, '(0, 3).', tol=1e-9),
     P('y-coordinate of (2, 5) reflected in the x-axis', -5, '(x, −y).'),
     P('Rotation from reflections in lines 25° apart', 50, 'Twice the angle.', unit='°')],
    [('Rigid transformations preserve...', ['lengths and angles', 'only area'], 0, ''),
     ('To rotate about point c...', ['translate c to the origin, rotate, translate back', 'rotate the coordinates directly'], 0, '')],
    ('Transform pipeline', [
        ('Apply a list of (kind, parameter) transforms in order', 'import math\ndef apply(p, ops):\n    x, y = p\n    for kind, a in ops:\n        if kind == "move":\n            x, y = x + a[0], y + a[1]\n        elif kind == "rot":\n            t = math.radians(a)\n            x, y = x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)\n        elif kind == "flipx":\n            y = -y\n    return round(x, 6), round(y, 6)'),
        ('Same steps, different order', 'p = (1, 0)\nprint(apply(p, [("rot", 90), ("move", (2, 0))]), apply(p, [("move", (2, 0)), ("rot", 90)]))')]),
    ('Reflection in y = x', '''
        Reflect the triangle (1, 2), (4, 2), (1, 6) in the line y = x. Print the new vertices.
    ''', 'print([(y, x) for x, y in [(1, 2), (4, 2), (1, 6)]])', 'Swap coordinates.'),
    ('Rotation formula?', '(x cos θ − y sin θ, x sin θ + y cos θ) about the origin.'))

L('Scaling and composition', 15, ['m150.scaling'], [
    ('Enlargements', '''
        Scaling by k about the origin: (kx, ky). About a centre c: c + k(p − c).

        Non-uniform scaling (different k in x and y) changes shapes: circles become ellipses. Negative k also reflects.

        Combine transformations as matrices (MATH240): graphics engines multiply them into one before applying to every vertex.
    ''', 'Enlarging about a centre', '''
        c, k = (1, 1), 3
        tri = [(2, 1), (3, 1), (2, 3)]
        print([(c[0] + k * (x - c[0]), c[1] + k * (y - c[1])) for x, y in tri])
    '''),
    ('Homogeneous coordinates', '''
        Write (x, y) as (x, y, 1); then translation becomes a matrix too: [[1, 0, tx], [0, 1, ty], [0, 0, 1]]. Every rigid motion and scaling is one 3×3 matrix, and composition is multiplication.
    ''', 'Composing with 3×3 matrices', '''
        import math
        T = lambda tx, ty: [[1, 0, tx], [0, 1, ty], [0, 0, 1]]
        R = lambda d: [[math.cos(math.radians(d)), -math.sin(math.radians(d)), 0], [math.sin(math.radians(d)), math.cos(math.radians(d)), 0], [0, 0, 1]]
        mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        M = mm(T(5, 0), R(90))  ## rotate, then move
        p = [1, 0, 1]
        print([round(sum(M[i][j] * p[j] for j in range(3)), 6) for i in range(2)])
    ''')],
    [P('Image of (2, 3) scaled by 2 about the origin: x', 4, '2·2.'),
     P('Area factor for scaling x by 2 and y by 3', 6, '2·3.'),
     P('Image x of (4, 1) scaled by 3 about (1, 1)', 10, '1 + 3·3.')],
    [('Scaling x and y by different factors turns a circle into...', ['an ellipse', 'a bigger circle'], 0, ''),
     ('Homogeneous coordinates let translation be...', ['a matrix multiplication', 'impossible'], 0, '')],
    ('Sprite transform', [
        ('Scale, rotate and move a square as one matrix', 'import math\nmm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]\nS = [[2, 0, 0], [0, 2, 0], [0, 0, 1]]\nc, s = math.cos(math.radians(45)), math.sin(math.radians(45))\nR = [[c, -s, 0], [s, c, 0], [0, 0, 1]]\nT = [[1, 0, 10], [0, 1, 5], [0, 0, 1]]\nM = mm(T, mm(R, S))'),
        ('Transformed corners', 'square = [(0, 0), (1, 0), (1, 1), (0, 1)]\nprint([(round(M[0][0] * x + M[0][1] * y + M[0][2], 3), round(M[1][0] * x + M[1][1] * y + M[1][2], 3)) for x, y in square])')]),
    ('Scale factor from areas', '''
        A shape’s area grows from 12 to 75 under uniform scaling. Print the scale factor.
    ''', 'import math\nprint(math.sqrt(75 / 12))', 'k = √(area ratio).'),
    ('Scaling about a centre c?', 'p ↦ c + k(p − c).'))

L('Symmetry and tessellation', 15, ['m150.symmetry'], [
    ('Shapes that map onto themselves', '''
        - **Reflection symmetry**: a mirror line
        - **Rotational symmetry** of order n: looks the same after 360°/n turns
        - A regular n-gon has n mirror lines and rotational order n

        Symmetry halves design work (model half, mirror the rest) and explains crystal structures and molecule shapes.

        **Tessellation**: tiles covering the plane with no gaps. Among regular polygons only triangles, squares and hexagons work (their angles divide 360°).
    ''', 'Which regular polygons tessellate?', '''
        for n in range(3, 13):
            ang = (n - 2) * 180 / n
            if 360 % ang == 0:
                print(n, ang, int(360 / ang))
    '''),
    ('Why hexagons', '''
        Hexagons enclose the most area for a given perimeter among the three tessellating regular polygons: bees' honeycombs and many lightweight panel cores use them.
    ''', 'Area per perimeter of tessellating tiles', '''
        import math
        for n in (3, 4, 6):
            side = 1.0
            area = n * side * side / (4 * math.tan(math.pi / n))
            print(n, round(area / (n * side), 4))
    ''')],
    [P('Rotational symmetry order of a regular pentagon', 5, 'n.'),
     P('Mirror lines of a square', 4, 'n.'),
     P('Hexagons meeting at each vertex of a honeycomb', 3, '360/120.')],
    [('Which regular polygon does NOT tessellate?', ['Pentagon', 'Hexagon'], 0, '108° does not divide 360°.'),
     ('Rotational symmetry of order 6 means it matches after...', ['60° turns', '6° turns'], 0, '')],
    ('Symmetry detector', [
        ('Test a polygon for rotational symmetry of order n about its centroid', 'import math\ndef has_rot(pts, n):\n    cx = sum(p[0] for p in pts) / len(pts)\n    cy = sum(p[1] for p in pts) / len(pts)\n    t = 2 * math.pi / n\n    rot = {(round(cx + (x - cx) * math.cos(t) - (y - cy) * math.sin(t), 6), round(cy + (x - cx) * math.sin(t) + (y - cy) * math.cos(t), 6)) for x, y in pts}\n    return rot == {(round(x, 6), round(y, 6)) for x, y in pts}'),
        ('A square and a rectangle', 'sq = [(0, 0), (2, 0), (2, 2), (0, 2)]\nrect = [(0, 0), (4, 0), (4, 2), (0, 2)]\nprint(has_rot(sq, 4), has_rot(rect, 4), has_rot(rect, 2))')]),
    ('Vertex fit', '''
        Can regular octagons and squares tile together at a vertex (two octagons and one square)? Print the angle sum at the vertex.
    ''', 'print(2 * 135 + 90)', '360 means they fit.'),
    ('Why do only triangles, squares and hexagons tessellate (among regular polygons)?', 'Their interior angles (60°, 90°, 120°) divide 360° exactly.'))

M('m150-m05', {'m150.ortho': 'orthographic projection and technical drawing', 'm150.perspective': 'perspective projection', 'm150.cross-sections': 'cross-sections and spatial visualisation'})

L('Orthographic projection', 18, ['m150.ortho'], [
    ('Engineering drawings', '''
        Technical drawings show an object as separate **front, top and side** views, each a projection straight along one axis (drop one coordinate). Dimensions are true lengths.

        Hidden edges are drawn dashed. Reading three views together and imagining the solid is a core engineering skill.
    ''', 'Three views of a set of points', '''
        part = [(0, 0, 0), (4, 0, 0), (4, 2, 0), (0, 2, 0), (0, 0, 3), (4, 0, 3), (4, 2, 1), (0, 2, 1)]  ## (x, y, z)
        front = sorted({(x, z) for x, y, z in part})
        top = sorted({(x, y) for x, y, z in part})
        side = sorted({(y, z) for x, y, z in part})
        print(front, top, side, sep="\\n")
    '''),
    ('Isometric views', '''
        Isometric drawings show three faces at once with axes 120° apart: x′ = (x − y)cos 30°, y′ = z + (x + y)sin 30°. Distances along the axes stay to scale, so they can still be measured.
    ''', 'Isometric projection of a cube corner', '''
        import math
        iso = lambda x, y, z: (round((x - y) * math.cos(math.radians(30)), 4), round(z + (x + y) * math.sin(math.radians(30)), 4))
        print([iso(*p) for p in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]])
    ''')],
    [P('Front view (x, z) of the point (4, 2, 1): z', 1, 'Drop y.'),
     P('Top view (x, y) of (4, 2, 1): y', 2, 'Drop z.'),
     P('Isometric x′ (four decimals) of (1, 0, 0)', 'math.cos(math.radians(30))', '(x − y)cos 30°.', tol=0.0001)],
    [('An orthographic view projects...', ['straight along one axis', 'toward a vanishing point'], 0, ''),
     ('Hidden edges are drawn...', ['dashed', 'thicker'], 0, '')],
    ('Text drawing of a view', [
        ('Edges of a 4 × 3 block with a notch, as grid points in the front view', 'W, H = 9, 7\ngrid = [["." for _ in range(W)] for _ in range(H)]\nfront = [(x, z) for x in range(9) for z in range(7) if not (x >= 6 and z >= 4)]\nfor x, z in front:\n    grid[H - 1 - z][x] = "#"'),
        ('Print the front view', 'print("\\n".join("".join(r) for r in grid))')]),
    ('Projected length', '''
        An edge runs from (0, 0, 0) to (3, 4, 12). Print its length in the top view (x, y) and its true length.
    ''', 'import math\nprint(math.hypot(3, 4), math.dist((0, 0, 0), (3, 4, 12)))', 'Projection shortens edges not parallel to the view plane.'),
    ('Orthographic projection?', 'Viewing straight along an axis (dropping one coordinate) so lengths parallel to the view are true size.'))

L('Perspective projection', 18, ['m150.perspective'], [
    ('How cameras and eyes see', '''
        A pinhole camera at the origin looking along +z maps (x, y, z) to (f·x/z, f·y/z). Farther objects look smaller; parallel lines meet at **vanishing points**.

        Every 3D game and photograph follows this. Undoing it (from images back to 3D) is how photogrammetry and stereo vision measure the world.
    ''', 'Project points onto an image', '''
        f = 800  ## focal length in pixels
        pts = [(1, 0.5, 5), (1, 0.5, 10), (1, 0.5, 20)]
        print([(round(f * x / z, 1), round(f * y / z, 1)) for x, y, z in pts])
    '''),
    ('Depth from two cameras', '''
        Stereo: two cameras a baseline B apart see a point at horizontal pixel positions differing by disparity d. Depth z = f·B/d. Closer objects have bigger disparity.
    ''', 'Stereo depth', '''
        f, B = 800.0, 0.12  ## pixels, metres
        for d in (96, 48, 24, 12):
            print(d, round(f * B / d, 3))
    ''')],
    [P('Image x (pixels) of (1, 0.5, 5) with f = 800', 160, 'f·x/z.'),
     P('Depth (m) for disparity 48 px, f = 800 px, B = 0.12 m', 2, 'fB/d.', unit='m'),
     P('Size factor when an object moves twice as far away', 0.5, '1/z.')],
    [('In perspective, parallel lines...', ['meet at a vanishing point', 'stay parallel'], 0, ''),
     ('Stereo depth is inversely proportional to...', ['disparity', 'focal length'], 0, '')],
    ('Wireframe renderer', [
        ('Cube corners placed 4 m in front of a camera', 'f = 400\ncube = [(x, y, z + 4) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]\nproject = lambda p: (round(f * p[0] / p[2], 1), round(f * p[1] / p[2], 1))'),
        ('Image coordinates of each corner (near face is larger)', 'print([project(p) for p in cube])')]),
    ('Object height from an image', '''
        A person 1.8 m tall appears 240 px tall with f = 800 px. Print their distance from the camera (m).
    ''', 'print(800 * 1.8 / 240)', 'z = f·H/h.'),
    ('Pinhole projection?', '(x, y, z) ↦ (f·x/z, f·y/z): farther things look smaller.'))

L('Cross-sections and spatial visualisation', 15, ['m150.cross-sections'], [
    ('Slicing solids', '''
        Slicing a solid with a plane gives a cross-section:

        - Cylinder: circle (perpendicular), rectangle (along the axis), ellipse (tilted)
        - Cone: circle, ellipse, parabola, hyperbola (the **conic sections**)
        - Cube: square, rectangle, triangle, even a regular hexagon

        CT scanners, 3D printers (layer slicing) and section views in drawings all rely on cross-sections.
    ''', 'Slicing a sphere', '''
        import math
        R = 5.0
        for h in (0, 3, 4, 4.9):  ## distance of the cutting plane from the centre
            print(h, round(math.sqrt(R * R - h * h), 4))  ## radius of the circular slice
    '''),
    ('3D printing layers', '''
        A slicer cuts the model into thin horizontal layers and prints each cross-section. Volume ≈ Σ (layer area × layer height): the same idea as integration.
    ''', 'Volume of a cone from its slices', '''
        import math
        R, H, n = 2.0, 6.0, 600
        dz = H / n
        V = sum(math.pi * (R * (1 - (i + 0.5) * dz / H)) ** 2 * dz for i in range(n))
        print(round(V, 4), round(math.pi * R * R * H / 3, 4))
    ''')],
    [P('Slice radius of a sphere R = 5 cut 3 from the centre', 4, '√(25 − 9).'),
     P('Slice radius (four decimals) of a cone (R = 2, H = 6) at height 3', 1, 'Linear taper: R(1 − z/H).', tol=0.0001),
     P('Number of 0.2 mm layers in a 30 mm tall print', 150, '30/0.2.')],
    [('A tilted plane through a cylinder gives...', ['an ellipse', 'a circle'], 0, ''),
     ('Slicing a solid and adding layer volumes is like...', ['integration', 'differentiation'], 0, '')],
    ('Slicer', [
        ('Cross-section area of a hemisphere (R = 30 mm) at each layer', 'import math\nR, layer = 30.0, 0.2\nareas = [math.pi * (R * R - (k * layer) ** 2) for k in range(int(R / layer))]'),
        ('Layer count and volume vs exact (cm³)', 'print(len(areas), round(sum(a * layer for a in areas) / 1000, 3), round(2 / 3 * math.pi * R ** 3 / 1000, 3))')]),
    ('Ellipse slice', '''
        A cylinder of radius 3 is cut by a plane at 60° to its axis. The ellipse has semi-minor axis 3 and semi-major axis 3/cos 30°. Print the semi-major axis rounded to 4 decimals.
    ''', 'import math\nprint(round(3 / math.cos(math.radians(30)), 4))', 'Tilt stretches one axis.'),
    ('What is a cross-section?', 'The 2D shape made by slicing a solid with a plane.'))
