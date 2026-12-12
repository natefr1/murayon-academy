# MATH130 Module 3: coordinates and lines.
MOD[0] = 'm130-m03'

CONCEPTS.update({
    'm130.coords': 'the coordinate plane and distance',
    'm130.slope': 'slope as rate of change',
    'm130.linear-fn': 'linear functions y = mx + b',
})

lesson(1, 'The coordinate plane', 15, ['m130.coords'], [
    teach('Turning geometry into numbers', '''
        A point is an ordered pair (x, y): x horizontal, y vertical. This idea (Descartes, 1637) lets algebra describe shapes and lets computers draw them: every pixel, map position and robot pose is coordinates.

        **Distance** between (x₁, y₁) and (x₂, y₂) is Pythagoras: √((x₂ − x₁)² + (y₂ − y₁)²).

        **Midpoint**: average the coordinates: ((x₁ + x₂)/2, (y₁ + y₂)/2).
    '''),
    pread('Distance and midpoint', [
        line('import math', ''),
        line('a, b = (1, 2), (7, 10)', ''),
        line('print(math.dist(a, b))', 'A 6-8-10 right triangle.'),
        line('print(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))', ''),
    ]),
    teach('Screen coordinates', '''
        Maths puts y up; screens usually put y **down** with (0, 0) at the top-left. Converting: y_screen = height − y_math.

        Forgetting this flips every graph you draw in code. The workspace graph in this app does the conversion for you.
    '''),
    pread('Flipping y for a screen', [
        line('height = 400', ''),
        line('pts = [(0, 0), (100, 50), (200, 300)]', 'Maths coordinates.'),
        line('print([(x, height - y) for x, y in pts])', 'Screen coordinates.'),
    ]),
    drill('Coordinates', [
        P('Distance from (1, 2) to (7, 10)', 'math.dist((1,2),(7,10))', '√(36 + 64).'),
        P('Distance from (−3, 4) to (0, 0)', 5, '√(9 + 16).'),
        P('x-coordinate of the midpoint of (2, 9) and (10, −1)', '(2+10)/2', 'Average.'),
        P('Distance from (0, 0) to (5, 12)', 13, '5-12-13 triangle.'),
    ]),
    quiz(
        ('(−2, 3) is in which quadrant?', ['II', 'IV'], 0, 'x negative, y positive.'),
        ('On most screens, increasing y moves...', ['down', 'up'], 0, ''),
    ),
    typealong('Route length', '''
        ```
        ```
    ''', ['m130.coords'], pwalks('', [
        ('Waypoints of a route in metres', '', 'import math\nroute = [(0, 0), (30, 40), (30, 100), (90, 180)]', ''),
        ('Total length as the sum of segment distances', '', 'legs = [math.dist(a, b) for a, b in zip(route, route[1:])]\nprint(legs, sum(legs))', '`zip(route, route[1:])` pairs each point with the next.'),
    ])),
    passign('Farthest point', '''
        Print the point in `[(3, 4), (-6, 1), (2, -7)]` farthest from the origin.
    ''', 'Prints (2, -7)', 'import math\npts = [(3, 4), (-6, 1), (2, -7)]\nprint(max(pts, key=lambda p: math.hypot(*p)))', ['m130.coords'], ['max with a key.']),
], [('Distance formula?', '√((x₂ − x₁)² + (y₂ − y₁)²), which is Pythagoras.')])

lesson(2, 'Slope', 18, ['m130.slope'], [
    teach('Rise over run', '''
        Slope m = (y₂ − y₁)/(x₂ − x₁): how much y changes per unit of x. It's a **rate**: km per hour, dollars per unit, metres of rise per metre of run.

        - m > 0 rises, m < 0 falls, m = 0 flat
        - vertical lines have **undefined** slope (division by zero)

        A 6% road grade is slope 0.06: 6 m rise per 100 m. Slope is the seed of calculus: the derivative is slope at a single point.
    '''),
    pread('Slope as a rate', [
        line('def slope(p, q): return (q[1] - p[1]) / (q[0] - p[0])', ''),
        line('print(slope((0, 20), (4, 260)))', '20 km at t = 0 h, 260 km at t = 4 h: 60 km/h.'),
        line('print(slope((1, 5), (3, 1)))', 'Negative: falling.'),
    ]),
    teach('Parallel and perpendicular', '''
        Parallel lines have **equal** slopes. Perpendicular lines have slopes whose product is **−1**: 2 and −1/2.

        Why −1: rotating a direction (1, m) by 90° gives (−m, 1), whose slope is −1/m.
    '''),
    pread('Perpendicular slopes', [
        line('m = 2', ''),
        line('dx, dy = 1, m', ''),
        line('rx, ry = -dy, dx', 'Rotate the direction by 90°.'),
        line('print(ry / rx, m * (ry / rx))', ''),
    ]),
    drill('Slope', [
        P('Slope from (0, 20) to (4, 260)', '(260-20)/(4-0)', '240/4.'),
        P('Slope from (1, 5) to (3, 1)', '(1-5)/(3-1)', '−4/2.'),
        P('Slope perpendicular to 4', '-1/4', '−1/m.'),
        P('A ramp rises 0.5 m over 6 m. Grade in percent (one decimal)', '0.5/6*100', '0.0833 → 8.3%.', tol=0.05, unit='%'),
    ]),
    quiz(
        ('A vertical line has slope...', ['undefined', '0'], 0, ''),
        ('Lines with slopes 3 and −1/3 are...', ['perpendicular', 'parallel'], 0, ''),
    ),
    typealong('Gradient profile', '''
        ```
        ```
    ''', ['m130.slope'], pwalks('', [
        ('Elevation samples along a road: (distance m, height m)', '', 'profile = [(0, 100), (200, 108), (400, 121), (600, 119)]', ''),
        ('Grade of each section in percent, flagging any steeper than 6%', '', 'for (x1, y1), (x2, y2) in zip(profile, profile[1:]):\n    g = (y2 - y1) / (x2 - x1) * 100\n    print(f"{x1}-{x2} m: {g:+.1f}%", "STEEP" if abs(g) > 6 else "")', ''),
    ])),
    passign('Average rate', '''
        A tank holds 800 L at t = 2 min and 350 L at t = 11 min. Print the average rate of change in L/min.
    ''', 'Prints -50.0', 'print((350 - 800) / (11 - 2))', ['m130.slope'], ['Δy / Δx.']),
], [('What does slope measure?', 'The change in y per unit change in x: a rate.')])

lesson(3, 'Linear functions', 18, ['m130.linear-fn'], [
    teach('y = mx + b', '''
        A linear function has slope m and **intercept** b (the value at x = 0):

        cost = 0.14 × kWh + 12 (12 is the fixed monthly charge)

        **Point-slope form** builds the line from a slope and one point: y − y₁ = m(x − x₁).

        Through (2, 7) with m = 3: y = 3(x − 2) + 7 = 3x + 1.

        From two points: find m, then use point-slope.
    '''),
    pread('Line through two points', [
        line('(x1, y1), (x2, y2) = (2, 7), (5, 16)', ''),
        line('m = (y2 - y1) / (x2 - x1)', ''),
        line('b = y1 - m * x1', ''),
        line('print(m, b, [m * x + b for x in (2, 5)])', 'Both points lie on y = 3x + 1.'),
    ]),
    teach('Interpreting slope and intercept', '''
        In a model, always state what m and b **mean** in units:

        A sensor reads V = 0.01T + 0.5 (volts, °C). m = 0.01 V per °C; b = 0.5 V at 0 °C. Inverse: T = (V − 0.5)/0.01 converts readings back.

        Calibrating a sensor is finding m and b from two known points.
    '''),
    pread('Two-point calibration', [
        line('(v1, t1), (v2, t2) = (0.75, 25.0), (1.40, 90.0)', 'Readings at two known temperatures.'),
        line('m = (t2 - t1) / (v2 - v1)', '°C per volt.'),
        line('b = t1 - m * v1', ''),
        line('print(round(m, 3), round(b, 3), round(m * 1.0 + b, 2))', 'Temperature at 1.0 V.'),
    ]),
    drill('Linear functions', [
        P('Intercept of the line through (2, 7) and (5, 16)', 1, 'm = 3, b = 7 − 6.'),
        P('y = 3x + 1 at x = 12', '3*12+1', '36 + 1.'),
        P('Cost = 0.14 × kWh + 12. Cost for 300 kWh', '0.14*300+12', '42 + 12.', unit='$'),
        P('V = 0.01T + 0.5. T when V = 1.2', '(1.2-0.5)/0.01', 'T = (V − 0.5)/0.01.', tol=1e-6, unit='°C'),
    ]),
    quiz(
        ('In y = mx + b, b is...', ['the value at x = 0', 'the slope'], 0, ''),
        ('Point-slope form?', ['y − y₁ = m(x − x₁)', 'y = m + bx'], 0, ''),
    ),
    typealong('Sensor calibration', '''
        ```
        ```
    ''', ['m130.linear-fn', 'm130.slope'], pwalks('', [
        ('Fit a line from two calibration points', '', 'def fit(p, q):\n    m = (q[1] - p[1]) / (q[0] - p[0])\n    return m, p[1] - m * p[0]', ''),
        ('Calibrate and convert some voltage readings to °C', '', 'm, b = fit((0.75, 25.0), (1.40, 90.0))\nfor v in (0.6, 1.0, 1.25):\n    print(v, "V ->", round(m * v + b, 1), "°C")', ''),
    ])),
    passign('Intercept', '''
        Print the intercept b of the line through (4, 11) and (10, 29).
    ''', 'Prints -1.0', 'm = (29 - 11) / (10 - 4)\nprint(11 - m * 4)', ['m130.linear-fn'], ['m = 3; b = 11 − 12.']),
], [('Two-point calibration?', 'Find m from the two points, then b = y₁ − m·x₁.')])
