# MATH100 Module 6: ratios, proportions and rates.
MOD[0] = 'm100-m06'

CONCEPTS.update({
    'm100.ratios': 'ratios',
    'm100.proportion': 'proportions and scaling',
    'm100.rates': 'rates and unit rates',
})

lesson(1, 'Ratios', 15, ['m100.ratios'], [
    teach('Comparing quantities', '''
        A **ratio** compares quantities: a 3:2 gear ratio, a 16:9 screen, a 1:50 coolant mix. Like fractions, ratios simplify by the GCF: 45:30 = 3:2.

        To split a total in a ratio, add the parts. Splitting 750 in the ratio 3:2: 5 parts, each 150, so 450 and 300.

        Careful: 3:2 means 3 parts out of **5** total, so the first share is 3/5, not 3/2.
    '''),
    pread('Splitting in a ratio', [
        line('total, ratio = 750, (3, 2)', ''),
        line('part = total / sum(ratio)', 'Value of one part.'),
        line('print([r * part for r in ratio])', '', ('What fraction is the first share?', ['3/5', '3/2'], 0, '3 parts out of 5.')),
    ]),
    teach('Ratios with three terms', '''
        Concrete 1:2:3 (cement:sand:gravel) has 6 parts. For 0.9 m³ of mix, one part is 0.15 m³: 0.15, 0.3 and 0.45 m³.

        Ratios describe **shape**, not size: a 1:2:3 mix is the same mix whether you make a bucket or a truckload.
    '''),
    pread('Three-part mix', [
        line('mix, volume = (1, 2, 3), 0.9', ''),
        line('unit = volume / sum(mix)', ''),
        line('print([round(m * unit, 2) for m in mix])', ''),
    ]),
    drill('Ratios', [
        P('Simplify 36:48. What is the first term in lowest terms?', '36//math.gcd(36,48)', 'GCF 12: 3:4.'),
        P('Share 900 in the ratio 4:5. Larger share?', '900/9*5', '9 parts of 100; the larger is 5 × 100 = 500.'),
        P('Mix 1:50 oil to fuel. Oil for 5 L of fuel, in mL?', '5000/50', '5,000 mL ÷ 50 = 100 mL.'),
        P('A 2:3:5 split of 1,200. Middle share?', '1200/10*3', '10 parts of 120: 3 × 120 = 360.'),
    ]),
    quiz(
        ('In a 3:2 ratio, the first part is what fraction of the total?', ['3/5', '2/3'], 0, ''),
        ('Simplify 45:30.', ['3:2', '9:5'], 0, 'GCF 15.'),
    ),
    typealong('Mix calculator', '''
        ```
        ```
    ''', ['m100.ratios'], pwalks('', [
        ('A ratio and a target total', '', 'parts = {"cement": 1, "sand": 2, "gravel": 3}\ntotal_kg = 1500\nunit = total_kg / sum(parts.values())', ''),
        ('Print the mass of each ingredient', '', 'for name, p in parts.items():\n    print(name, p * unit, "kg")', ''),
    ])),
    passign('Screen height', '''
        A 16:9 screen is 1,920 pixels wide. Print its height.
    ''', 'Prints 1080.0', 'print(1920 / 16 * 9)', ['m100.ratios'], ['One part = 1920 / 16.']),
], [('How do you split a total in a ratio?', 'Divide by the sum of the parts, then multiply by each part.')])

lesson(2, 'Proportions and scaling', 18, ['m100.proportion'], [
    teach('Two ratios that are equal', '''
        A **proportion** says two ratios are equal: 3/8 = x/56. Solve by **cross-multiplying**: 8x = 3 × 56, so x = 21.

        Better still, find the **scale factor**: 56 is 8 × 7, so x = 3 × 7 = 21.

        Proportions answer "same rate, different size" questions: scale drawings, recipes, exchange rates, unit conversions. Before using one, check the relationship is really proportional: doubling one quantity must double the other.
    '''),
    pread('Solving a proportion', [
        line('a, b, d = 3, 8, 56', 'Solve a/b = x/d.'),
        line('print(a * d / b, a * (d // b))', 'Cross-multiplying and the scale factor agree.'),
        line('print(1 / 50 * 4200)', 'A 1:50 drawing: 4,200 mm becomes 84 mm.'),
    ]),
    teach('When it is not proportional', '''
        Many relationships are **not** proportional, and proportional reasoning then gives wrong answers:

        - Doubling a square's side multiplies its area by 4 (area scales with length²)
        - Doubling a sphere's radius multiplies its volume by 8 (length³)
        - A taxi fare with a fixed starting charge isn't proportional to distance

        This is why scale models behave differently from the real thing.
    '''),
    pread('Area and volume scale faster', [
        line('k = 2', 'Scale factor for length.'),
        line('print("length x", k, "area x", k ** 2, "volume x", k ** 3)', ''),
        line('fare = lambda km: 3.5 + 1.8 * km', 'Fixed charge plus a rate: not proportional.'),
        line('print(fare(10), 2 * fare(5))', 'Twice the distance is not twice the fare.'),
    ]),
    drill('Proportions', [
        P('5/12 = x/84', '5*84/12', 'Scale factor 7: x = 35.'),
        P('A map scale is 1:25,000. 6 cm on the map is how many km?', '6*25000/100000', '150,000 cm = 1.5 km.'),
        P('A model is built at 1:24. If the model is 18 cm long, real length in metres?', '18*24/100', '18 × 24 = 432 cm = 4.32 m.'),
        P('A shape is scaled up 3× in length. By what factor does its area grow?', 9, 'Area scales with length²: 3² = 9.'),
    ]),
    quiz(
        ('Doubling a cube\'s side multiplies its volume by...', ['8', '2'], 0, '2³.'),
        ('Is a fare of $3.50 + $1.80/km proportional to distance?', ['No', 'Yes'], 0, 'The fixed part breaks proportionality.'),
    ),
    typealong('Scale-drawing converter', '''
        ```
        ```
    ''', ['m100.proportion'], pwalks('', [
        ('A scale and some real dimensions in mm', '', 'scale = 50\nreal = {"wall": 4200, "door": 900, "window": 1500}', ''),
        ('Print each drawing length in mm', '', 'for name, mm in real.items():\n    print(name, mm / scale, "mm on paper")', ''),
    ])),
    passign('Paint for a bigger room', '''
        2.5 L of paint covers 30 m². Print how many litres cover 84 m².
    ''', 'Prints 7.0', 'print(2.5 / 30 * 84)', ['m100.proportion'], ['Litres per m², times 84.']),
], [('When does proportional reasoning fail?', 'When the relationship has a fixed part or scales with a power, like area or volume.')])

lesson(3, 'Rates and unit rates', 15, ['m100.rates'], [
    teach('A ratio with units', '''
        A **rate** compares quantities with different units: km/h, $/kWh, MB/s, L/100 km. A **unit rate** has 1 in the denominator.

        Unit rates make comparisons fair: 18 GB for $27 is $1.50/GB; 50 GB for $65 is $1.30/GB.

        **Units cancel like numbers**: 120 km/h × 2.5 h = 300 km (the hours cancel). Write units through every step and many errors become obvious.
    '''),
    pread('Comparing by unit rate', [
        line('plans = {"A": (18, 27), "B": (50, 65)}', '(GB, $)'),
        line('for name, (gb, cost) in plans.items(): print(name, cost / gb, "$/GB")', ''),
        line('print(120 * 2.5, "km")', 'km/h × h = km.'),
    ]),
    teach('Converting rates', '''
        Multiply by conversion factors equal to 1, chosen so units cancel:

        72 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 20 m/s.

        Shortcut worth knowing: km/h ÷ 3.6 = m/s.
    '''),
    pread('Unit factors', [
        line('kmh = 72', ''),
        line('print(kmh * 1000 / 3600, kmh / 3.6)', ''),
        line('mb_s = 25', 'Download speed in megabytes per second.'),
        line('print(4_000 / mb_s / 60, "minutes for 4 GB")', 'MB ÷ (MB/s) = s, ÷ 60 = min.'),
    ]),
    drill('Rates', [
        P('108 km/h in m/s', '108/3.6', '108 ÷ 3.6 = 30.'),
        P('A pump moves 450 L in 6 min. Litres per minute?', '450/6', '450 ÷ 6 = 75.'),
        P('Fuel: 8.4 L used for 120 km. Litres per 100 km?', '8.4/120*100', '8.4 ÷ 1.2 = 7.'),
        P('A 3 GB file at 12 MB/s takes how many seconds? (1 GB = 1000 MB)', '3000/12', '3,000 ÷ 12 = 250 s.'),
    ]),
    quiz(
        ('km/h to m/s?', ['Divide by 3.6', 'Multiply by 3.6'], 0, ''),
        ('What does a unit rate have in the denominator?', ['1 unit', '100 units'], 0, ''),
    ),
    typealong('Trip planner', '''
        ```
        ```
    ''', ['m100.rates'], pwalks('', [
        ('Distance, speed and consumption', '', 'distance_km, speed_kmh, l_per_100km, price_per_l = 340, 95, 7.8, 1.65', ''),
        ('Time in hours and minutes, fuel and cost', 'Write units in the variable names to keep them straight.', 'hours = distance_km / speed_kmh\nfuel_l = distance_km / 100 * l_per_100km\nprint(f"{int(hours)} h {round(hours % 1 * 60)} min")\nprint(f"fuel {fuel_l:.1f} L, cost ${fuel_l * price_per_l:.2f}")', ''),
    ])),
    passign('Cost per kWh', '''
        A bill charges $96.60 for 690 kWh. Print the price per kWh rounded to 3 decimals.
    ''', 'Prints 0.14', 'print(round(96.60 / 690, 3))', ['m100.rates'], ['Dollars divided by kWh.']),
], [('Why write units in every step?', 'They cancel like numbers, so a wrong unit at the end exposes a mistake.')])
