# MATH240 Linear Algebra.

M('m240-m01', {'m240.vectors': 'vectors, dot and cross products', 'm240.projection': 'projections', 'm240.mat-transform': 'matrices as transformations'})

L('Vectors and the dot product', 18, ['m240.vectors'], [
    ('Arrows and lists', '''
        A vector is a list of numbers: a direction with a length, or simply a data point (an embedding, a pixel's RGB).

        - Length |v| = √(v·v)
        - **Dot product** a·b = Σaᵢbᵢ = |a||b|cos θ
        - a·b = 0 means **perpendicular** (orthogonal)

        The dot product measures alignment: work (F·d), similarity of documents, projection.
    ''', 'Angle between two vectors', '''
        import math
        a, b = [3, 4, 0], [4, 0, 3]
        dot = sum(x * y for x, y in zip(a, b))
        na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
        print(dot, round(math.degrees(math.acos(dot / (na * nb))), 3))
    '''),
    ('The cross product', '''
        In 3D, a × b is perpendicular to both, with length |a||b| sin θ (the parallelogram's area), direction by the right-hand rule.

        a × b = (a₂b₃ − a₃b₂, a₃b₁ − a₁b₃, a₁b₂ − a₂b₁).

        Uses: surface normals in 3D graphics, torque τ = r × F, magnetic force F = qv × B.
    ''', 'Normal to a triangle', '''
        cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        p, q, r = (0, 0, 0), (2, 0, 0), (0, 3, 0)
        n = cross([q[i] - p[i] for i in range(3)], [r[i] - p[i] for i in range(3)])
        print(n, abs(n[2]) / 2)  ## normal along z, triangle area 3
    ''')],
    [P('(3, 4, 0)·(4, 0, 3)', 12, '12 + 0 + 0.'),
     P('|(2, 3, 6)|', 7, '√49.'),
     P('z-component of (1, 0, 0) × (0, 1, 0)', 1, 'i × j = k.'),
     P('Area of the parallelogram from (2, 0, 0) and (0, 3, 0)', 6, '|a × b|.')],
    [('a·b = 0 means...', ['perpendicular', 'parallel'], 0, ''),
     ('a × b is...', ['perpendicular to both', 'parallel to a'], 0, '')],
    ('Vector toolkit', [
        ('dot, norm, cross', 'import math\ndot = lambda a, b: sum(x * y for x, y in zip(a, b))\nnorm = lambda a: math.sqrt(dot(a, a))\ncross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]'),
        ('Check a × b is perpendicular to a and b', 'a, b = [1, 2, 3], [-2, 0, 5]\nc = cross(a, b)\nprint(c, dot(c, a), dot(c, b))')]),
    ('Torque vector', '''
        Print τ = r × F for r = (0.5, 0, 0) m and F = (0, 20, 10) N as a list.
    ''', 'r, F = [0.5, 0, 0], [0, 20, 10]\nprint([r[1] * F[2] - r[2] * F[1], r[2] * F[0] - r[0] * F[2], r[0] * F[1] - r[1] * F[0]])', 'Cross product formula.'),
    ('What does the dot product measure?', 'Alignment: |a||b|cos θ; zero when perpendicular.'))

L('Projections', 15, ['m240.projection'], [
    ('Shadows of vectors', '''
        Projection of b onto a: proj_a b = (a·b / a·a) a.

        The remainder b − proj_a b is perpendicular to a. Every vector splits into "along a" plus "perpendicular to a".

        Projection is the heart of least squares, Gram-Schmidt and signal decomposition.
    ''', 'Splitting a force', '''
        a = [1.0, 1.0]
        b = [3.0, 1.0]
        k = (a[0] * b[0] + a[1] * b[1]) / (a[0] ** 2 + a[1] ** 2)
        along = [k * x for x in a]
        perp = [b[i] - along[i] for i in range(2)]
        print(along, perp, along[0] * perp[0] + along[1] * perp[1])
    '''),
    ('Distance from a point to a line', '''
        The shortest distance from point p to the line through the origin along a is |p − proj_a p|.

        Used for snapping in CAD, collision tests in games and outlier detection.
    ''', 'Point-to-line distance', '''
        import math
        a, p = [2.0, 1.0], [1.0, 3.0]
        k = (a[0] * p[0] + a[1] * p[1]) / (a[0] ** 2 + a[1] ** 2)
        print(round(math.hypot(p[0] - k * a[0], p[1] - k * a[1]), 6), round(abs(2 * 3 - 1 * 1) / math.sqrt(5), 6))
    ''')],
    [P('Scalar k in proj of (3, 1) onto (1, 1)', 2, '4/2.'),
     P('Component of (3, 4) along the unit vector (1, 0)', 3, 'Dot product.'),
     P('Distance from (1, 3) to the line along (2, 1) (four decimals)', '5/math.sqrt(5)', '|cross|/|a|.', tol=0.0001)],
    [('b − proj_a b is...', ['perpendicular to a', 'parallel to a'], 0, ''),
     ('proj_a b formula?', ['(a·b/a·a) a', '(a·b) b'], 0, '')],
    ('Projection function', [
        ('Project b onto a in any dimension', 'def proj(b, a):\n    k = sum(x * y for x, y in zip(a, b)) / sum(x * x for x in a)\n    return [k * x for x in a]'),
        ('Project (1, 2, 3) onto (1, 1, 1)', 'print(proj([1, 2, 3], [1, 1, 1]))')]),
    ('Slope component', '''
        Gravity on 10 kg is (0, −98.1) N. Print the component along the slope direction (cos 20°, −sin 20°), rounded to 3 decimals.
    ''', 'import math\nd = (math.cos(math.radians(20)), -math.sin(math.radians(20)))\nprint(round(0 * d[0] + (-98.1) * d[1], 3))', 'Dot with the unit direction.'),
    ('Projection of b onto a?', '(a·b / a·a) a; the remainder is perpendicular to a.'))

L('Matrices as transformations', 20, ['m240.mat-transform'], [
    ('What a matrix does', '''
        A matrix A transforms vectors: x ↦ Ax. Its **columns** are where the basis vectors land.

        - Rotation by θ: [[cos θ, −sin θ], [sin θ, cos θ]]
        - Scaling: [[sx, 0], [0, sy]]
        - Shear: [[1, k], [0, 1]]

        Matrix multiplication AB = "do B, then A". Order matters: AB ≠ BA in general.
    ''', 'Rotating a square', '''
        import math
        th = math.radians(90)
        R = [[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]]
        mul = lambda M, v: [M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1]]
        print([[round(c, 6) for c in mul(R, p)] for p in [(1, 0), (1, 1), (0, 1)]])
    '''),
    ('Composition', '''
        To rotate then scale, multiply S·R (rightmost acts first). Graphics engines combine model, view and projection matrices into one and apply it to millions of vertices.

        In 3D graphics, 4×4 matrices with homogeneous coordinates also handle translation.
    ''', 'Order matters', '''
        def matmul(A, B):
            return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        R = [[0, -1], [1, 0]]  ## 90° rotation
        S = [[2, 0], [0, 1]]  ## stretch x
        print(matmul(S, R), matmul(R, S))
    ''')],
    [P('Image of (1, 0) under rotation by 90°: y-component', 1, 'Column 1 of R.'),
     P('[[2, 1], [0, 3]] times (1, 2): first component', 4, '2 + 2.'),
     P('Entry (1,1) of [[1, 2], [3, 4]]·[[5, 6], [7, 8]]', 19, '5 + 14.')],
    [("A matrix's columns are...", ['images of the basis vectors', 'its eigenvalues'], 0, ''),
     ('AB applied to x means...', ['B first, then A', 'A first, then B'], 0, '')],
    ('2D transformer', [
        ('Matrix multiply for any sizes', 'def matmul(A, B):\n    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]'),
        ('Rotate 30° then scale by 2, applied to the unit square', 'import math\nc, s = math.cos(math.radians(30)), math.sin(math.radians(30))\nM = matmul([[2, 0], [0, 2]], [[c, -s], [s, c]])\nsquare = [[0, 1, 1, 0], [0, 0, 1, 1]]\nprint([[round(v, 3) for v in row] for row in matmul(M, square)])')]),
    ('Shear', '''
        Apply the shear [[1, 0.5], [0, 1]] to the points (0,0), (1,0), (1,1), (0,1). Print the transformed list of tuples.
    ''', 'pts = [(0, 0), (1, 0), (1, 1), (0, 1)]\nprint([(x + 0.5 * y, y) for x, y in pts])', 'x′ = x + 0.5y.'),
    ('What is matrix multiplication geometrically?', 'Composition of transformations: AB means apply B, then A.'))

M('m240-m02', {'m240.elimination': 'Gaussian elimination', 'm240.inverse': 'matrix inverses', 'm240.det': 'determinants'})

L('Gaussian elimination', 22, ['m240.elimination'], [
    ('Solving Ax = b systematically', '''
        Write the augmented matrix [A | b]. Use row operations (swap rows, scale a row, add a multiple of one row to another) to reach upper-triangular form, then back-substitute.

        2x + y − z = 8, −3x − y + 2z = −11, −2x + y + 2z = −3 → **x = 2, y = 3, z = −1**.

        Row operations never change the solution set.
    ''', 'Elimination with partial pivoting', '''
        def solve(A, b):
            n = len(A)
            M = [row[:] + [b[i]] for i, row in enumerate(A)]
            for c in range(n):
                p = max(range(c, n), key=lambda r: abs(M[r][c]))  ## pivot: largest entry
                M[c], M[p] = M[p], M[c]
                for r in range(c + 1, n):
                    f = M[r][c] / M[c][c]
                    M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
            x = [0.0] * n
            for r in range(n - 1, -1, -1):
                x[r] = (M[r][n] - sum(M[r][k] * x[k] for k in range(r + 1, n))) / M[r][r]
            return x
        print([round(v, 10) for v in solve([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], [8, -11, -3])])
    '''),
    ('No solution, infinitely many', '''
        Elimination reveals the case:

        - a row **0 = nonzero**: inconsistent, no solution
        - a row 0 = 0 with fewer pivots than unknowns: **free variables**, infinitely many solutions
        - a pivot in every column: unique solution

        Circuits (Kirchhoff), structures (joint forces), chemistry (balancing reactions) all produce linear systems.
    ''', 'Balancing a chemical equation', '''
        from fractions import Fraction as F
        ## a C3H8 + b O2 -> c CO2 + d H2O, set d = 4: C: 3a = c, H: 8a = 2d, O: 2b = 2c + d
        d = F(4)
        a = 2 * d / 8
        c = 3 * a
        b = (2 * c + d) / 2
        print(a, b, c, d)
    ''')],
    [P('x in 2x + y − z = 8, −3x − y + 2z = −11, −2x + y + 2z = −3', 2, 'Elimination.'),
     P('z in the same system', -1, 'Back-substitution.'),
     P('Solve x + y = 10, x − y = 4 for x', 7, 'Add the equations.', eq='x - (10-x) == 4'),
     P('Oxygen coefficient b for burning propane', 5, 'C3H8 + 5O2 → 3CO2 + 4H2O.')],
    [('A row reading 0 = 5 means...', ['no solution', 'infinitely many'], 0, ''),
     ('Why pivot on the largest entry?', ['To reduce rounding error', 'It is required for any solution'], 0, '')],
    ('Circuit currents', [
        ('Kirchhoff equations for a two-loop circuit', 'A = [[1, -1, -1], [10, 5, 0], [0, -5, 20]]\nb = [0, 12, 0]'),
        ('Solve with Fractions for exact currents', 'from fractions import Fraction as F\nM = [[F(v) for v in row] + [F(b[i])] for i, row in enumerate(A)]\nfor c in range(3):\n    p = next(r for r in range(c, 3) if M[r][c] != 0)\n    M[c], M[p] = M[p], M[c]\n    M[c] = [v / M[c][c] for v in M[c]]\n    for r in range(3):\n        if r != c:\n            M[r] = [M[r][k] - M[r][c] * M[c][k] for k in range(4)]\nprint([str(M[i][3]) for i in range(3)])')]),
    ('Two equations', '''
        Solve 3x + 2y = 16, x − y = 2 and print x and y.
    ''', 'y = (16 - 3 * 2) / 5\nx = y + 2\nprint(x, y)', 'Substitute x = y + 2: 5y + 6 = 16.'),
    ('Three outcomes of elimination?', 'A unique solution, no solution (0 = nonzero), or infinitely many (free variables).'))

L('Matrix inverses', 18, ['m240.inverse'], [
    ('Undoing a transformation', '''
        A⁻¹ satisfies AA⁻¹ = A⁻¹A = I. Then Ax = b has solution x = A⁻¹b.

        2×2: [[a, b], [c, d]]⁻¹ = (1/(ad − bc)) [[d, −b], [−c, a]].

        Exists only if det ≠ 0. In practice, solve Ax = b by elimination rather than forming A⁻¹: it is faster and more accurate.
    ''', 'A 2×2 inverse', '''
        from fractions import Fraction as F
        a, b, c, d = F(4), F(7), F(2), F(6)
        det = a * d - b * c
        inv = [[d / det, -b / det], [-c / det, a / det]]
        print(det, [[str(v) for v in row] for row in inv])
        print(a * inv[0][0] + b * inv[1][0], a * inv[0][1] + b * inv[1][1])  ## first row of A·A⁻¹
    '''),
    ('Inverses in practice', '''
        Decoding: if a message was encoded by multiplying by A, decode with A⁻¹. Coordinate changes: converting from a robot's tool frame back to the world frame. Inverse of a rotation is its transpose.
    ''', 'Rotation inverse is its transpose', '''
        import math
        t = 0.7
        R = [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]
        RT = [[R[0][0], R[1][0]], [R[0][1], R[1][1]]]
        P = [[sum(R[i][k] * RT[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        print([[round(v, 12) for v in row] for row in P])
    ''')],
    [P('det [[4, 7], [2, 6]]', 10, '24 − 14.'),
     P('(1,1) entry of [[4, 7], [2, 6]]⁻¹', 0.6, '6/10.'),
     P('Solve [[2, 1], [1, 1]]x = (5, 3): x₁', 2, 'Inverse [[1, −1], [−1, 2]].'),
     P('det of a rotation matrix', 1, 'cos² + sin².')],
    [('A⁻¹ exists iff...', ['det A ≠ 0', 'A is symmetric'], 0, ''),
     ('Better way to solve Ax = b in practice?', ['Elimination (factorisation)', 'Compute A⁻¹ explicitly'], 0, '')],
    ('Gauss-Jordan inverse', [
        ('Invert by row-reducing [A | I]', 'from fractions import Fraction as F\n\ndef inverse(A):\n    n = len(A)\n    M = [[F(v) for v in row] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(A)]\n    for c in range(n):\n        p = next(r for r in range(c, n) if M[r][c] != 0)\n        M[c], M[p] = M[p], M[c]\n        M[c] = [v / M[c][c] for v in M[c]]\n        for r in range(n):\n            if r != c:\n                M[r] = [M[r][k] - M[r][c] * M[c][k] for k in range(2 * n)]\n    return [row[n:] for row in M]'),
        ('Invert a 3×3', 'print([[str(v) for v in row] for row in inverse([[2, 0, 1], [1, 1, 0], [0, 3, 1]])])')]),
    ('Decode', '''
        A message vector was encoded as y = Ax with A = [[1, 2], [3, 5]], giving y = (19, 47). Print x (as integers).
    ''', 'det = 1 * 5 - 2 * 3\ninv = [[5 / det, -2 / det], [-3 / det, 1 / det]]\ny = (19, 47)\nprint(round(inv[0][0] * y[0] + inv[0][1] * y[1]), round(inv[1][0] * y[0] + inv[1][1] * y[1]))', 'Multiply by A⁻¹.'),
    ('2×2 inverse formula?', '(1/(ad − bc))[[d, −b], [−c, a]].'))

L('Determinants', 18, ['m240.det'], [
    ('Volume scaling', '''
        det A is the factor by which A scales area (2D) or volume (3D). A negative sign means orientation flips (a mirror).

        det = 0: A squashes space flat, so it is **not invertible** (information is lost).

        3×3 by cofactors, or faster: det = product of the pivots after elimination (times −1 per row swap).
    ''', 'Area scaling of a matrix', '''
        A = [[3, 1], [1, 2]]
        det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        ## unit square maps to a parallelogram with sides (3, 1) and (1, 2)
        print(det, abs(3 * 2 - 1 * 1))
    '''),
    ('Properties', '''
        - det(AB) = det A · det B
        - det(A⁻¹) = 1/det A
        - det(Aᵀ) = det A
        - Swapping two rows flips the sign; a row of zeros gives 0

        In the change of variables formula, |det J| is the local area scale (the Jacobian from MATH230).
    ''', 'det by elimination', '''
        def det(A):
            M = [row[:] for row in A]
            n, sign, d = len(M), 1, 1.0
            for c in range(n):
                p = max(range(c, n), key=lambda r: abs(M[r][c]))
                if M[p][c] == 0:
                    return 0.0
                if p != c:
                    M[c], M[p] = M[p], M[c]
                    sign = -sign
                for r in range(c + 1, n):
                    f = M[r][c] / M[c][c]
                    M[r] = [M[r][k] - f * M[c][k] for k in range(n)]
                d *= M[c][c]
            return sign * d
        print(round(det([[2, 0, 1], [1, 3, 2], [1, 1, 1]]), 10))
    ''')],
    [P('det [[3, 1], [1, 2]]', 5, '6 − 1.'),
     P('det [[2, 0, 1], [1, 3, 2], [1, 1, 1]]', 0, 'Cofactor expansion.'),
     P('det(AB) if det A = 3, det B = −2', -6, 'Product.'),
     P('det(A⁻¹) if det A = 4', 0.25, '1/4.')],
    [('det A = 0 means...', ['A is not invertible', 'A is the identity'], 0, ''),
     ('A negative determinant means...', ['orientation flips', 'area shrinks'], 0, '')],
    ('Triangle area by determinant', [
        ('Area of a triangle from its corners', 'def tri_area(p, q, r):\n    return abs((q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])) / 2'),
        ('Three triangles', 'print(tri_area((0, 0), (4, 0), (0, 3)), tri_area((1, 1), (5, 2), (2, 6)), tri_area((0, 0), (1, 1), (2, 2)))')]),
    ('Volume of a parallelepiped', '''
        Print |det| of the matrix with rows (1, 0, 0), (1, 2, 0), (1, 1, 3): the volume spanned by those edges.
    ''', 'print(abs(1 * (2 * 3 - 0 * 1) - 0 + 0))', 'Lower-triangular: product of the diagonal.'),
    ('What does the determinant measure?', 'The factor by which the transformation scales area or volume (sign = orientation).'))

M('m240-m03', {'m240.span': 'span and linear independence', 'm240.basis': 'basis, dimension and rank', 'm240.linear-map': 'linear maps and change of basis'})

L('Span and independence', 18, ['m240.span'], [
    ('What you can reach', '''
        The **span** of vectors is everything you can build from linear combinations c₁v₁ + c₂v₂ + …

        Vectors are **linearly independent** if none is a combination of the others: c₁v₁ + … + cₖvₖ = 0 only when all c = 0.

        (1, 0) and (2, 0) span only a line (dependent). (1, 0) and (1, 1) span the whole plane (independent).
    ''', 'Testing independence with a determinant', '''
        sets = {"dependent": [(1, 2), (2, 4)], "independent": [(1, 2), (3, 1)]}
        for name, (a, b) in sets.items():
            print(name, a[0] * b[1] - a[1] * b[0])
    '''),
    ('Why it matters', '''
        Dependent features in a data set mean redundant information (multicollinearity), unstable fits and wasted storage.

        Three vectors in 3D are independent iff their determinant is non-zero. More than n vectors in nD are always dependent.
    ''', 'Detecting a redundant feature', '''
        rows = [(1, 2, 3), (2, 1, 3), (5, 4, 9)]  ## third column = first + second
        a, b, c = zip(*rows)
        print([a[i] + b[i] - c[i] for i in range(3)])  ## all zero: dependent columns
    ''')],
    [P('det of columns (1, 2), (3, 1)', -5, '1 − 6.'),
     P('Max number of independent vectors in ℝ³', 3, 'Dimension 3.'),
     P('c making (1, 2) and (3, c) dependent', 6, '1·c − 2·3 = 0.')],
    [('More than n vectors in ℝⁿ are...', ['always dependent', 'always independent'], 0, ''),
     ('Span of (1, 0) and (2, 0)?', ['A line', 'The plane'], 0, '')],
    ('Rank by elimination', [
        ('Count pivots', 'def rank(A, eps=1e-10):\n    M = [list(map(float, r)) for r in A]\n    r = 0\n    for c in range(len(M[0])):\n        p = next((i for i in range(r, len(M)) if abs(M[i][c]) > eps), None)\n        if p is None:\n            continue\n        M[r], M[p] = M[p], M[r]\n        for i in range(r + 1, len(M)):\n            f = M[i][c] / M[r][c]\n            M[i] = [M[i][k] - f * M[r][k] for k in range(len(M[0]))]\n        r += 1\n    return r'),
        ('Rank of three sets of vectors', 'print(rank([[1, 2, 3], [2, 1, 3], [5, 4, 9]]), rank([[1, 0, 0], [0, 1, 0], [0, 0, 1]]), rank([[1, 2], [2, 4], [3, 6]]))')]),
    ('Combination', '''
        Find c₁, c₂ with c₁(1, 1) + c₂(1, −1) = (5, 1). Print them.
    ''', 'print((5 + 1) / 2, (5 - 1) / 2)', 'c₁ + c₂ = 5, c₁ − c₂ = 1.'),
    ('Linear independence?', 'No vector is a combination of the others; c₁v₁ + … = 0 forces all c = 0.'))

L('Basis, dimension and rank', 18, ['m240.basis'], [
    ('Coordinates', '''
        A **basis** is an independent set that spans the space. Every vector then has **unique** coordinates in that basis. The number of basis vectors is the **dimension**.

        **Rank** of A = number of independent columns = dimension of its column space. **Rank-nullity**: rank + nullity = number of columns.

        Low rank means the data really lives in fewer dimensions than it seems: the idea behind compression and PCA.
    ''', 'Coordinates in a new basis', '''
        b1, b2 = (1, 1), (1, -1)
        v = (5, 1)
        det = b1[0] * b2[1] - b2[0] * b1[1]
        c1 = (v[0] * b2[1] - b2[0] * v[1]) / det  ## Cramer's rule
        c2 = (b1[0] * v[1] - v[0] * b1[1]) / det
        print(c1, c2)
    '''),
    ('Null space', '''
        The **null space** of A is all x with Ax = 0. If it contains more than 0, A loses information: different inputs give the same output.

        Solutions of Ax = b = one particular solution + anything in the null space.
    ''', 'A null vector', '''
        A = [[1, 2, 3], [2, 4, 6]]  ## rank 1
        x = [3, 0, -1]
        print([sum(A[i][j] * x[j] for j in range(3)) for i in range(2)])
    ''')],
    [P('Rank of [[1, 2], [2, 4]]', 1, 'Second row = 2× first.'),
     P('Nullity of a 3×5 matrix of rank 3', 2, '5 − 3.'),
     P('Dimension of ℝ⁴', 4, 'Four standard basis vectors.'),
     P('Coordinate c₁ of (5, 1) in basis (1, 1), (1, −1)', 3, '(5 + 1)/2.')],
    [('rank + nullity =', ['number of columns', 'number of rows'], 0, ''),
     ('A basis must be...', ['independent and spanning', 'orthogonal'], 0, 'Orthogonal is nice but not required.')],
    ('Null space finder', [
        ('Reduced row echelon form with Fractions', 'from fractions import Fraction as F\n\ndef rref(A):\n    M = [[F(v) for v in r] for r in A]\n    piv, r = [], 0\n    for c in range(len(M[0])):\n        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)\n        if p is None:\n            continue\n        M[r], M[p] = M[p], M[r]\n        M[r] = [v / M[r][c] for v in M[r]]\n        for i in range(len(M)):\n            if i != r:\n                M[i] = [M[i][k] - M[i][c] * M[r][k] for k in range(len(M[0]))]\n        piv.append(c)\n        r += 1\n    return M, piv'),
        ('Pivot columns of a rank-2 matrix', 'M, piv = rref([[1, 2, 1, 0], [2, 4, 0, 2], [3, 6, 1, 2]])\nprint(piv, [[str(v) for v in row] for row in M])')]),
    ('Rank check', '''
        Print the rank of [[1, 2, 3], [4, 5, 6], [7, 8, 9]] (it is singular).
    ''', 'A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nd = A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])\nprint(2 if d == 0 else 3)', 'det 0 and the first two rows are independent.'),
    ('Rank-nullity theorem?', 'rank + dimension of the null space = number of columns.'))

L('Linear maps and change of basis', 18, ['m240.linear-map'], [
    ('Linearity', '''
        T is **linear** if T(u + v) = T(u) + T(v) and T(cv) = cT(v). Every linear map between finite spaces is a matrix.

        Differentiation is linear; so are rotations, projections, Fourier transforms, filters. Squaring and adding a constant are not.

        **Change of basis**: if P's columns are the new basis vectors, coordinates convert by x_old = P x_new, and a map's matrix becomes P⁻¹AP.
    ''', 'Differentiation as a matrix', '''
        ## basis 1, x, x², x³: coefficients (a0, a1, a2, a3)
        D = [[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [0, 0, 0, 0]]
        p = [5, -1, 4, 2]  ## 5 − x + 4x² + 2x³
        print([sum(D[i][j] * p[j] for j in range(4)) for i in range(4)])  ## −1 + 8x + 6x²
    '''),
    ('Choosing a good basis', '''
        The same transformation can look messy in one basis and simple (diagonal) in another. Finding that basis is the point of eigenvectors (next module).

        Physics picks coordinates aligned with the problem: along and perpendicular to a slope, radial and tangential in circular motion.
    ''', 'Is a map linear?', '''
        T = lambda v: (2 * v[0] + v[1], v[1] + 1)  ## adds a constant
        u, w = (1, 2), (3, -1)
        s = (u[0] + w[0], u[1] + w[1])
        print(T(s), tuple(a + b for a, b in zip(T(u), T(w))))  ## differ: not linear
    ''')],
    [P('Derivative coefficient of x for 5 − x + 4x² + 2x³', 8, '2·4.'),
     P('Is T(x) = 3x linear? (1 yes, 0 no)', 1, 'Scaling is linear.'),
     P('Is T(x) = x + 1 linear? (1 yes, 0 no)', 0, 'T(0) ≠ 0.')],
    [('A linear map always sends 0 to...', ['0', 'anything'], 0, ''),
     ('Changing basis turns A into...', ['P⁻¹AP', 'PA'], 0, '')],
    ('Integration matrix', [
        ('Antiderivative map from degree ≤ 2 to degree ≤ 3 (constant 0)', 'from fractions import Fraction as F\nI = [[0, 0, 0], [1, 0, 0], [0, F(1, 2), 0], [0, 0, F(1, 3)]]'),
        ('Integrate 3 + 2x + 6x² and differentiate back', 'p = [3, 2, 6]\nq = [sum(I[i][j] * p[j] for j in range(3)) for i in range(4)]\nD = [[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3]]\nprint([str(v) for v in q], [sum(D[i][j] * q[j] for j in range(4)) for i in range(3)])')]),
    ('Linearity test', '''
        For T(x, y) = (x − y, 3y), print whether T(u + v) == T(u) + T(v) for u = (1, 4), v = (−2, 5).
    ''', 'T = lambda p: (p[0] - p[1], 3 * p[1])\nu, v = (1, 4), (-2, 5)\nprint(T((u[0] + v[0], u[1] + v[1])) == tuple(a + b for a, b in zip(T(u), T(v))))', 'Matrices are linear.'),
    ('Linear map?', 'T(u + v) = T(u) + T(v) and T(cv) = cT(v); every one is a matrix.'))

M('m240-m04', {'m240.eigen': 'eigenvalues and eigenvectors', 'm240.diagonal': 'diagonalization', 'm240.power-iter': 'Markov chains and power iteration'})

L('Eigenvalues and eigenvectors', 22, ['m240.eigen'], [
    ('Directions that only stretch', '''
        An **eigenvector** v of A keeps its direction: Av = λv. λ is the **eigenvalue** (the stretch factor).

        Find λ from det(A − λI) = 0 (the characteristic polynomial), then v from (A − λI)v = 0.

        A = [[2, 1], [1, 2]]: λ² − 4λ + 3 = 0 → λ = 3 (v = (1, 1)) and λ = 1 (v = (1, −1)).
    ''', 'Checking Av = λv', '''
        A = [[2, 1], [1, 2]]
        for lam, v in [(3, (1, 1)), (1, (1, -1))]:
            Av = (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])
            print(lam, Av, (lam * v[0], lam * v[1]))
    '''),
    ('What eigenvalues tell you', '''
        - Vibration: eigenvalues are natural frequencies, eigenvectors the mode shapes
        - Stability: a system xₖ₊₁ = Axₖ dies out if all |λ| < 1
        - Principal stress directions, principal axes of inertia
        - Google's PageRank: the eigenvector for λ = 1 of the link matrix

        For 2×2: λ₁ + λ₂ = trace, λ₁λ₂ = det.
    ''', 'Trace and determinant', '''
        import math
        a, b, c, d = 4.0, 1.0, 2.0, 3.0
        tr, det = a + d, a * d - b * c
        disc = math.sqrt(tr * tr - 4 * det)
        print((tr + disc) / 2, (tr - disc) / 2)
    ''')],
    [P('Larger eigenvalue of [[2, 1], [1, 2]]', 3, 'λ² − 4λ + 3.', eq='x*x-4*x+3 == 0'),
     P('Larger eigenvalue of [[4, 1], [2, 3]]', 5, 'trace 7, det 10.', eq='x*x-7*x+10 == 0'),
     P('Eigenvalues of a diagonal [[5, 0], [0, −2]]: product', -10, 'Product = det.'),
     P('Sum of eigenvalues of [[1, 4], [2, 3]]', 4, 'Trace.')],
    [('Av = λv means v...', ['keeps its direction', 'becomes zero'], 0, ''),
     ('xₖ₊₁ = Axₖ decays to 0 when...', ['all |λ| < 1', 'det A = 1'], 0, '')],
    ('2×2 eigen solver', [
        ('Eigenvalues from trace and determinant', 'import math\n\ndef eig2(a, b, c, d):\n    tr, det = a + d, a * d - b * c\n    disc = tr * tr - 4 * det\n    if disc < 0:\n        return None\n    s = math.sqrt(disc)\n    return (tr + s) / 2, (tr - s) / 2'),
        ('Eigenvalues and an eigenvector for each', 'a, b, c, d = 4, 1, 2, 3\nfor lam in eig2(a, b, c, d):\n    v = (b, lam - a)\n    print(lam, v, (a * v[0] + b * v[1], c * v[0] + d * v[1]))')]),
    ('Stability', '''
        Population model xₖ₊₁ = Axₖ with A = [[0.5, 0.8], [0.3, 0.6]]. Print the largest eigenvalue rounded to 4 decimals (growth if > 1).
    ''', 'import math\na, b, c, d = 0.5, 0.8, 0.3, 0.6\ntr, det = a + d, a * d - b * c\nprint(round((tr + math.sqrt(tr * tr - 4 * det)) / 2, 4))', 'Use trace and determinant.'),
    ('Eigenvector?', 'A non-zero v with Av = λv: a direction A only stretches.'))

L('Diagonalization', 18, ['m240.diagonal'], [
    ('A = PDP⁻¹', '''
        If A has n independent eigenvectors, put them in P's columns and the eigenvalues in diagonal D: **A = PDP⁻¹**.

        Then powers are easy: Aᵏ = PDᵏP⁻¹, and Dᵏ just raises each eigenvalue to the k.

        Symmetric matrices always diagonalize with **orthogonal** eigenvectors (spectral theorem).
    ''', 'Fast matrix powers', '''
        ## A = [[2, 1], [1, 2]] = P D P⁻¹ with P = [[1, 1], [1, -1]], D = diag(3, 1)
        k = 10
        Ak = [[(3 ** k + 1) / 2, (3 ** k - 1) / 2], [(3 ** k - 1) / 2, (3 ** k + 1) / 2]]
        M = [[1, 0], [0, 1]]
        for _ in range(k):
            M = [[M[i][0] * 2 + M[i][1] * 1, M[i][0] * 1 + M[i][1] * 2] for i in range(2)]
        print(Ak, M)
    '''),
    ('Fibonacci from eigenvalues', '''
        (Fₙ₊₁, Fₙ) = [[1, 1], [1, 0]] (Fₙ, Fₙ₋₁). The eigenvalues are φ = (1 + √5)/2 and 1 − φ.

        So Fₙ = (φⁿ − (1 − φ)ⁿ)/√5 (Binet's formula), and Fₙ₊₁/Fₙ → φ.
    ''', "Binet's formula", '''
        import math
        phi = (1 + math.sqrt(5)) / 2
        a, b = 0, 1
        for n in range(1, 21):
            a, b = b, a + b
        print(a, round((phi ** 20 - (1 - phi) ** 20) / math.sqrt(5)))
    ''')],
    [P('Entry (1,1) of [[2, 1], [1, 2]]³', 14, '(27 + 1)/2.'),
     P('F₂₀', 6765, 'Binet or iteration.'),
     P('Golden ratio φ (six decimals)', '(1+math.sqrt(5))/2', '(1 + √5)/2.', tol=0.000001)],
    [('Why diagonalize?', ['Powers and dynamics become easy', 'It makes A symmetric'], 0, ''),
     ('Symmetric matrices have...', ['orthogonal eigenvectors', 'no real eigenvalues'], 0, 'Spectral theorem.')],
    ('Closed-form dynamics', [
        ('Two-species model A = [[0.9, 0.2], [0.1, 0.8]]: eigenvalues 1 and 0.7', 'lam = (1.0, 0.7)\nP = [[2, 1], [1, -1]]  # eigenvectors as columns'),
        ('Long-run share from the λ = 1 eigenvector', 'v = (P[0][0], P[1][0])\nprint(round(v[0] / sum(v), 6), round(v[1] / sum(v), 6))')]),
    ('Ratio', '''
        Print F₃₁/F₃₀ rounded to 10 decimals (it approaches φ).
    ''', 'a, b = 0, 1\nfor _ in range(30):\n    a, b = b, a + b\nprint(round(b / a, 10))', 'Iterate the recurrence.'),
    ('A = PDP⁻¹ gives Aᵏ =', 'PDᵏP⁻¹.'))

L('Markov chains and power iteration', 20, ['m240.power-iter'], [
    ('Repeated multiplication finds the dominant eigenvector', '''
        Multiply any starting vector by A again and again (normalising each time): it lines up with the eigenvector of the **largest |λ|**. That's **power iteration**.

        Convergence rate depends on |λ₂/λ₁|: the bigger the gap, the faster.
    ''', 'Power iteration', '''
        A = [[2, 1], [1, 3]]
        v = [1.0, 0.0]
        for _ in range(50):
            w = [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]
            n = max(abs(x) for x in w)
            v = [x / n for x in w]
        lam = (A[1][0] * v[0] + A[1][1] * v[1]) / v[1]
        print([round(x, 6) for x in v], round(lam, 6))  ## λ = (5 + √5)/2
    '''),
    ('Markov chains', '''
        A Markov chain moves between states with fixed probabilities: a column-stochastic matrix (columns sum to 1). The long-run distribution is the eigenvector with λ = 1.

        Weather: sunny → sunny 0.8, sunny → rainy 0.2; rainy → sunny 0.4, rainy → rainy 0.6. Long run: 2/3 sunny.

        PageRank is the same idea over the web's link graph.
    ''', 'Long-run weather', '''
        P = [[0.8, 0.4], [0.2, 0.6]]  ## columns: from sunny, from rainy
        x = [1.0, 0.0]
        for _ in range(100):
            x = [P[0][0] * x[0] + P[0][1] * x[1], P[1][0] * x[0] + P[1][1] * x[1]]
        print([round(v, 6) for v in x])
    ''')],
    [P('Long-run sunny share in the weather chain', '2/3', 'Solve π = Pπ.', tol=0.0001),
     P('Dominant eigenvalue of [[2, 1], [1, 3]] (six decimals)', '(5+math.sqrt(5))/2', 'Power iteration.', tol=0.000001),
     P('Columns of a stochastic matrix sum to...', 1, 'Probabilities out of each state total 1.')],
    [('Power iteration converges to the eigenvector of...', ['the largest |λ|', 'the smallest |λ|'], 0, ''),
     ("A Markov chain's long-run distribution has eigenvalue...", ['1', '0'], 0, '')],
    ('Tiny PageRank', [
        ('Links among 4 pages and the damped matrix', 'links = {0: [1, 2], 1: [2], 2: [0], 3: [2]}\nn, d = 4, 0.85\nr = [1 / n] * n'),
        ('Iterate to the ranking', 'for _ in range(100):\n    new = [(1 - d) / n] * n\n    for src, outs in links.items():\n        for dst in outs:\n            new[dst] += d * r[src] / len(outs)\n    r = new\nprint([round(v, 4) for v in r])')]),
    ('Customer churn', '''
        Each month 90% of subscribers stay and 30% of non-subscribers join. Iterate 200 times from (0.5, 0.5) and print the long-run subscriber share rounded to 4 decimals.
    ''', 'x = [0.5, 0.5]\nfor _ in range(200):\n    x = [0.9 * x[0] + 0.3 * x[1], 0.1 * x[0] + 0.7 * x[1]]\nprint(round(x[0], 4))', 'Columns: from subscriber, from non-subscriber.'),
    ('Power iteration?', 'Repeatedly multiply and normalise; the vector converges to the dominant eigenvector.'))

M('m240-m05', {'m240.gram-schmidt': 'orthogonality and Gram-Schmidt', 'm240.lstsq': 'least squares with matrices', 'm240.svd': 'the singular value decomposition'})

L('Orthogonality and Gram-Schmidt', 18, ['m240.gram-schmidt'], [
    ('Orthonormal bases', '''
        Vectors that are mutually perpendicular and of length 1 form an **orthonormal** basis. Coordinates are then just dot products: cᵢ = v·qᵢ. No system to solve.

        **Gram-Schmidt**: take vectors one at a time, subtract their projections onto the previous ones, normalise.

        Matrix Q with orthonormal columns: QᵀQ = I, and Q preserves lengths and angles.
    ''', 'Gram-Schmidt in 3D', '''
        import math
        def gs(vs):
            qs = []
            for v in vs:
                w = list(v)
                for q in qs:
                    d = sum(a * b for a, b in zip(v, q))
                    w = [wi - d * qi for wi, qi in zip(w, q)]
                n = math.sqrt(sum(x * x for x in w))
                qs.append([x / n for x in w])
            return qs
        Q = gs([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
        print([[round(sum(a * b for a, b in zip(p, q)), 10) for q in Q] for p in Q])  ## identity
    '''),
    ('QR', '''
        Gram-Schmidt factors A = QR (Q orthonormal, R upper triangular). QR is how least-squares problems and eigenvalues are computed robustly.

        Numerically, use "modified" Gram-Schmidt (subtract projections from the running w) or Householder reflections: classical Gram-Schmidt loses orthogonality in floating point.
    ''', 'Coordinates by dot products', '''
        import math
        q1 = [1 / math.sqrt(2), 1 / math.sqrt(2)]
        q2 = [1 / math.sqrt(2), -1 / math.sqrt(2)]
        v = [5, 1]
        c1, c2 = sum(a * b for a, b in zip(v, q1)), sum(a * b for a, b in zip(v, q2))
        print(round(c1, 6), round(c2, 6), [round(c1 * q1[i] + c2 * q2[i], 10) for i in range(2)])
    ''')],
    [P('(1, 1, 0)·(1, −1, 0)', 0, 'Orthogonal.'),
     P('Length of (1/√2, 1/√2) (four decimals)', 1, 'Unit vector.', tol=0.0001),
     P('QᵀQ for orthonormal Q: entry (1,1)', 1, 'Identity.')],
    [('In an orthonormal basis, coordinates are...', ['dot products', 'found by elimination'], 0, ''),
     ('Gram-Schmidt subtracts...', ['projections onto earlier vectors', 'the mean'], 0, '')],
    ('Modified Gram-Schmidt', [
        ('Subtract from the running vector', 'import math\n\ndef mgs(vs):\n    qs = []\n    for v in vs:\n        w = list(map(float, v))\n        for q in qs:\n            d = sum(a * b for a, b in zip(w, q))\n            w = [wi - d * qi for wi, qi in zip(w, q)]\n        n = math.sqrt(sum(x * x for x in w))\n        qs.append([x / n for x in w])\n    return qs'),
        ('Orthogonality error on nearly parallel vectors', 'Q = mgs([[1, 1e-8, 0], [1, 0, 1e-8], [1, 0, 0]])\nprint(max(abs(sum(a * b for a, b in zip(Q[i], Q[j]))) for i in range(3) for j in range(i)) < 1e-6)')]),
    ('Orthogonal component', '''
        Remove from v = (2, 3, 4) its projection onto u = (1, 0, 1). Print the remaining vector.
    ''', 'v, u = [2, 3, 4], [1, 0, 1]\nk = sum(a * b for a, b in zip(v, u)) / sum(a * a for a in u)\nprint([v[i] - k * u[i] for i in range(3)])', 'k = 6/2.'),
    ('Why orthonormal bases are convenient?', 'Coordinates are dot products and QᵀQ = I, so no system needs solving.'))

L('Least squares with matrices', 20, ['m240.lstsq'], [
    ('Overdetermined systems', '''
        More equations than unknowns (data points vs parameters) usually has no exact solution. Find x minimising |Ax − b|².

        The residual must be perpendicular to the column space: Aᵀ(Ax − b) = 0, the **normal equations**:

        **AᵀAx = Aᵀb**.

        Fit any model linear in its parameters: lines, polynomials, sums of sines.
    ''', 'Fitting a parabola', '''
        xs = [0, 1, 2, 3, 4]
        ys = [1.1, 1.9, 5.2, 9.8, 17.1]
        A = [[1, x, x * x] for x in xs]
        AtA = [[sum(A[k][i] * A[k][j] for k in range(5)) for j in range(3)] for i in range(3)]
        Atb = [sum(A[k][i] * ys[k] for k in range(5)) for i in range(3)]
        M = [AtA[i] + [Atb[i]] for i in range(3)]
        for c in range(3):
            for r in range(c + 1, 3):
                f = M[r][c] / M[c][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(4)]
        x = [0.0] * 3
        for r in (2, 1, 0):
            x[r] = (M[r][3] - sum(M[r][k] * x[k] for k in range(r + 1, 3))) / M[r][r]
        print([round(v, 4) for v in x])
    '''),
    ('Conditioning', '''
        AᵀA squares the condition number: nearly dependent columns make the normal equations unstable. Robust software uses QR or the SVD instead.

        Centring and scaling inputs (x − mean) helps a lot.
    ''', 'Prediction from the fit', '''
        c = [1.0829, -0.0957, 1.0214]  ## the fitted a, b, c from above, rounded
        print(round(c[0] + c[1] * 5 + c[2] * 25, 3))  ## extrapolating to x = 5: use with caution
    ''')],
    [P('Normal equations: AᵀA for A = [[1, 0], [1, 1], [1, 2]], entry (1,2)', 3, 'Σx = 0 + 1 + 2.'),
     P('Least-squares slope through (0, 0), (1, 1), (2, 3)', 1.5, 'm = (nΣxy − ΣxΣy)/(nΣx² − (Σx)²) = (21 − 12)/6.'),
     P('Number of unknowns fitting a + bx + cx²', 3, 'a, b and c.')],
    [('The least-squares residual is perpendicular to...', ['the column space of A', 'b'], 0, ''),
     ('AᵀA can be unstable because...', ['it squares the condition number', 'it is not square'], 0, '')],
    ('Sinusoid fit', [
        ('Fit y = a·sin t + b·cos t to noisy samples', 'import math, random\nrandom.seed(3)\nts = [k * 0.2 for k in range(60)]\nys = [2.0 * math.sin(t) - 1.0 * math.cos(t) + random.gauss(0, 0.1) for t in ts]\nS = [math.sin(t) for t in ts]\nC = [math.cos(t) for t in ts]'),
        ('Solve the 2×2 normal equations', 'ss, sc, cc = sum(s * s for s in S), sum(s * c for s, c in zip(S, C)), sum(c * c for c in C)\nsy, cy = sum(s * y for s, y in zip(S, ys)), sum(c * y for c, y in zip(C, ys))\ndet = ss * cc - sc * sc\nprint(round((sy * cc - sc * cy) / det, 2), round((ss * cy - sc * sy) / det, 2))')]),
    ('Line fit', '''
        Fit y = a + bx to (1, 2), (2, 2.9), (3, 4.2), (4, 4.8) by least squares. Print a and b rounded to 3 decimals.
    ''', 'xs, ys = [1, 2, 3, 4], [2, 2.9, 4.2, 4.8]\nn = 4\nsx, sy = sum(xs), sum(ys)\nsxy, sxx = sum(x * y for x, y in zip(xs, ys)), sum(x * x for x in xs)\nb = (n * sxy - sx * sy) / (n * sxx - sx * sx)\na = (sy - b * sx) / n\nprint(round(a, 3), round(b, 3))', 'Normal equations for a line.'),
    ('Normal equations?', 'AᵀAx = Aᵀb, the condition that the residual is perpendicular to the columns of A.'))

L('The singular value decomposition', 22, ['m240.svd'], [
    ('Every matrix is rotate-stretch-rotate', '''
        **A = UΣVᵀ**: V and U are orthogonal (rotations/reflections), Σ is diagonal with **singular values** σ₁ ≥ σ₂ ≥ … ≥ 0.

        σᵢ² are the eigenvalues of AᵀA. The number of non-zero σᵢ is the rank.

        Keeping only the largest k singular values gives the **best rank-k approximation** (Eckart–Young): image compression, PCA, noise removal, recommender systems.
    ''', 'Singular values of a 2×2', '''
        import math
        A = [[3, 0], [4, 5]]
        AtA = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        tr = AtA[0][0] + AtA[1][1]
        det = AtA[0][0] * AtA[1][1] - AtA[0][1] * AtA[1][0]
        l1 = (tr + math.sqrt(tr * tr - 4 * det)) / 2
        l2 = (tr - math.sqrt(tr * tr - 4 * det)) / 2
        print(round(math.sqrt(l1), 6), round(math.sqrt(l2), 6))  ## √45 and √5
    '''),
    ('Compression', '''
        An m × n image stored as rank k needs k(m + n + 1) numbers instead of mn. When the singular values fall fast, a small k looks almost identical.

        The condition number σ₁/σₙ measures how much a linear system amplifies errors.
    ''', 'Rank-1 approximation by power iteration', '''
        import math
        A = [[4, 2, 2], [2, 3, 1], [2, 1, 3]]
        v = [1.0, 1.0, 1.0]
        for _ in range(200):
            u = [sum(A[i][j] * v[j] for j in range(3)) for i in range(3)]
            v = [sum(A[i][j] * u[i] for i in range(3)) for j in range(3)]  ## AᵀA v
            n = math.sqrt(sum(x * x for x in v))
            v = [x / n for x in v]
        Av = [sum(A[i][j] * v[j] for j in range(3)) for i in range(3)]
        s1 = math.sqrt(sum(x * x for x in Av))
        print(round(s1, 6))
    ''')],
    [P('Largest singular value of [[3, 0], [4, 5]] (six decimals)', 'math.sqrt(45)', '√(largest eigenvalue of AᵀA).', tol=0.000001),
     P('Storage for a rank-10 approximation of a 100 × 200 image', 3010, '10(100 + 200 + 1).'),
     P('Singular values of diag(3, −2): the smaller one', 2, 'Absolute values.')],
    [('Singular values squared are eigenvalues of...', ['AᵀA', 'A + Aᵀ'], 0, ''),
     ('Truncating the SVD gives...', ['the best low-rank approximation', 'the inverse'], 0, 'Eckart–Young.')],
    ('Low-rank compression', [
        ('A matrix that is nearly rank 1', 'import random\nrandom.seed(5)\nu = [1, 2, 3, 4]\nv = [2, 1, 0.5, 3, 1]\nA = [[u[i] * v[j] + random.gauss(0, 0.05) for j in range(5)] for i in range(4)]'),
        ('Rank-1 fit by alternating least squares and its error', 'a, b = [1.0] * 4, [1.0] * 5\nfor _ in range(100):\n    a = [sum(A[i][j] * b[j] for j in range(5)) / sum(x * x for x in b) for i in range(4)]\n    b = [sum(A[i][j] * a[i] for i in range(4)) / sum(x * x for x in a) for j in range(5)]\nerr = max(abs(A[i][j] - a[i] * b[j]) for i in range(4) for j in range(5))\nprint(err < 0.2)')]),
    ('Condition number', '''
        For A = [[1, 0], [0, 0.001]], print the condition number σ₁/σ₂.
    ''', 'print(1 / 0.001)', 'Singular values 1 and 0.001.'),
    ('What does the SVD give you?', 'A = UΣVᵀ; truncating to the largest singular values gives the best low-rank approximation.'))
