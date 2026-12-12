# Foundations Module 9: abstraction.
MOD[0] = 'fnd-m09'

CONCEPTS.update({
    'fnd.abstraction': 'abstraction: hiding details behind a name',
    'fnd.classes': 'classes and objects',
    'fnd.interfaces': 'interfaces: same calls, different implementations',
})

lesson(1, 'Hiding details', 12, ['fnd.abstraction'], [
    teach('Use it without knowing how it works', '''
        You drive a car without knowing how fuel injection is timed: the pedal is an **abstraction**. In code, a function name is an abstraction: `sorted(laps)` hides the sorting algorithm.

        Good abstractions let you think at a higher level. Layers stack up: transistors → CPU instructions → Python → your functions → your app.
    '''),
    sread('Using an abstraction', [
        line('laps = [61.8, 60.9, 61.4]', ''),
        line('print(sorted(laps))', 'We don\'t need to know how sorted works.', ('What prints?', ['`[60.9, 61.4, 61.8]`', '`[61.8, 60.9, 61.4]`'], 0, '')),
    ], output='[60.9, 61.4, 61.8]'),
    teach('Making your own', '''
        When you find yourself repeating details, give them a name. Callers then read the intent, not the mechanics.
    '''),
    sread('Naming the intent', [
        line('def is_personal_best(lap, history):', ''),
        line('    return lap < min(history)', 'The detail is hidden here.'),
        line('print(is_personal_best(60.1, [61.8, 60.9]))', 'Reads like English.', ('What prints?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    quiz(
        ('What is an abstraction?', ['A simple interface hiding details', 'A bug'], 0, ''),
        ('Is `sorted()` an abstraction?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Hide the formula', '''
        ```
        power-to-weight: 0.195
        ```
    ''', ['fnd.abstraction', 'fnd.params'], [
        walk('Write `power_to_weight(hp, kg)`', '', '', 'def power_to_weight(hp, kg):\n    return round(hp / kg, 3)', '', [pattern('def', r'def\s+power_to_weight', 'Define it.')]),
        walk('Call it for the RX-7 (255 hp, 1310 kg)', '', '', 'print("power-to-weight:", power_to_weight(255, 1310))', '', [out('ptw', 'power-to-weight: 0.195')]),
    ]),
    assignment('Fahrenheit', '''
        Write `to_f(c)` returning `c * 9 / 5 + 32` and print `to_f(100)`: `212.0`.
    ''', ['Prints `212.0`'],
        'def to_f(c):\n    return c * 9 / 5 + 32\n\nprint(to_f(100))', ['fnd.abstraction'],
        [out('Prints `212.0`', '212.0')], ['The formula lives in the function.']),
], [('Why do abstractions matter?', 'They let you think about what something does, not how.')])

lesson(2, 'Classes and objects', 15, ['fnd.classes'], [
    teach('Data and behaviour together', '''
        A **class** is a blueprint; **objects** are things built from it. Each object has its own data (attributes) and shares behaviour (methods):

        ```python
        class Car:
            def __init__(self, name, hp):
                self.name = name
                self.hp = hp

            def tune(self, extra):
                self.hp += extra
        ```

        `__init__` sets up a new object; `self` is the object itself.
    '''),
    sread('Making objects', [
        line('class Car:', ''),
        line('    def __init__(self, name, hp):', ''),
        line('        self.name = name', ''),
        line('        self.hp = hp', ''),
        line('    def tune(self, extra):', ''),
        line('        self.hp += extra', ''),
        line('a = Car("RX-7", 255)', ''),
        line('b = Car("S13", 205)', ''),
        line('a.tune(45)', ''),
        line('print(a.name, a.hp, b.hp)', '', ('What prints?', ['`RX-7 300 205`', '`RX-7 300 250`'], 0, 'Each object has its own hp.')),
    ], output='RX-7 300 205'),
    teach('Methods describe behaviour', '''
        A method that returns a description is common: `def describe(self): return f"{self.name}: {self.hp} hp"`.
    '''),
    sread('describe', [
        line('class Part:', ''),
        line('    def __init__(self, name, price):', ''),
        line('        self.name, self.price = name, price', ''),
        line('    def describe(self):', ''),
        line('        return f"{self.name} (${self.price})"', ''),
        line('print(Part("intake", 249).describe())', '', ('What prints?', ['`intake ($249)`', '`Part`'], 0, '')),
    ], output='intake ($249)'),
    quiz(
        ('What is `self`?', ['The object the method is called on', 'The class name'], 0, ''),
        ('When does `__init__` run?', ['When a new object is created', 'When the program ends'], 0, ''),
    ),
    typealong('Lap timer class', '''
        ```
        3 laps, best 59
        ```
    ''', ['fnd.classes'], [
        walk('Define `Timer` with an empty list of laps and an `add` method', '', '', 'class Timer:\n    def __init__(self):\n        self.laps = []\n\n    def add(self, t):\n        self.laps.append(t)', '', [pattern('class', r'class\s+Timer', 'Define Timer.')]),
        walk('Add a `summary` method, then use it', '', '', 'def summary(self):\n    return f"{len(self.laps)} laps, best {min(self.laps)}"\n\nTimer.summary = summary\nt = Timer()\nfor lap in [61, 59, 63]:\n    t.add(lap)\nprint(t.summary())', 'Attaching a function to the class after the fact works the same as defining it inside.', [out('timer', '3 laps, best 59')]),
    ]),
    assignment('Bank account', '''
        Write a class `Account` with `balance` starting at 0 and `deposit(amount)`. Deposit 50 and 25 and print the balance: `75`.
    ''', ['Prints `75`'],
        'class Account:\n    def __init__(self):\n        self.balance = 0\n\n    def deposit(self, amount):\n        self.balance += amount\n\nacc = Account()\nacc.deposit(50)\nacc.deposit(25)\nprint(acc.balance)', ['fnd.classes'],
        [out('Prints `75`', '75')], ['self.balance += amount.']),
], [('Class vs object?', 'A class is the blueprint; an object is one thing built from it.')])

lesson(3, 'Interfaces', 15, ['fnd.interfaces'], [
    teach('Same question, different answers', '''
        If several classes have methods with the same names, code can use any of them without knowing which it has. That shared set of methods is an **interface**:

        ```python
        class Petrol:   def range_km(self): return 500
        class Electric: def range_km(self): return 400
        for car in [Petrol(), Electric()]:
            print(car.range_km())
        ```

        This is **polymorphism**: one call, many forms.
    '''),
    sread('Polymorphism', [
        line('class Petrol:', ''),
        line('    def refuel(self): return "pump fuel"', ''),
        line('class Electric:', ''),
        line('    def refuel(self): return "plug in"', ''),
        line('for car in [Petrol(), Electric()]:', ''),
        line('    print(car.refuel())', '', ('What prints second?', ['`plug in`', '`pump fuel`'], 0, '')),
    ], output='pump fuel\nplug in'),
    teach('Programming to the interface', '''
        A function that only relies on `refuel()` works with any future car type too: add a `Hydrogen` class and nothing else changes.
    '''),
    sread('Extensible', [
        line('class Hydrogen:', ''),
        line('    def refuel(self): return "fill H2"', ''),
        line('def service(car): return "service: " + car.refuel()', ''),
        line('print(service(Hydrogen()))', '', ('Did service need changing?', ['No', 'Yes'], 0, '')),
    ], output='service: fill H2'),
    quiz(
        ('What is polymorphism?', ['One call working on many types', 'Many variables'], 0, ''),
        ('Why program to an interface?', ['New types work without changing old code', 'It runs faster'], 0, ''),
    ),
    typealong('Sensors', '''
        ```
        coolant: 92 C
        boost: 14 psi
        ```
    ''', ['fnd.interfaces', 'fnd.classes'], [
        walk('Two sensor classes with `read()` and `label()`', '', '', 'class Coolant:\n    def read(self): return 92\n    def label(self): return "coolant: {} C"\n\nclass Boost:\n    def read(self): return 14\n    def label(self): return "boost: {} psi"', '`"{}".format(x)` fills the braces.', [pattern('classes', r'class\s+Boost', 'Write both classes.')]),
        walk('Display any sensor through the same two calls', '', '', 'for s in [Coolant(), Boost()]:\n    print(s.label().format(s.read()))', '', [out('sensors', 'coolant: 92 C\nboost: 14 psi')]),
    ]),
    assignment('Shapes', '''
        Write `Square(side)` and `Circle(r)` classes with `area()` (use 3.14 for π). Print the areas of `Square(2)` and `Circle(1)`: `4` and `3.14`.
    ''', ['Prints `4` then `3.14`'],
        'class Square:\n    def __init__(self, side):\n        self.side = side\n    def area(self):\n        return self.side * self.side\n\nclass Circle:\n    def __init__(self, r):\n        self.r = r\n    def area(self):\n        return 3.14 * self.r * self.r\n\nfor s in [Square(2), Circle(1)]:\n    print(s.area())', ['fnd.interfaces'],
        [out('Prints `4` then `3.14`', '4\n3.14')], ['Both classes have area().']),
], [('What is an interface?', 'A shared set of methods different classes provide.')])
