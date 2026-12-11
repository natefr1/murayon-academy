# Python Module 5: object-oriented programming. Executed inside v2_python.py.
MOD[0] = 'py-m05'

CONCEPTS.update({
    'py.class': 'classes and objects',
    'py.attr': 'attributes: obj.name = value',
    'py.init': '__init__ and self',
    'py.method': 'methods: functions inside a class',
    'py.state': 'methods that change an object',
    'py.str-method': '__str__: how an object prints',
    'py.inherit': 'inheritance: class Child(Parent)',
    'py.super': 'overriding methods and super()',
    'py.property': '@property',
    'py.dataclass': '@dataclass',
})

CLS = [mistake(r'(?m)^class\s+\w+\s*$', 'The `class` line ends with a colon.'),
       mistake(r'def\s+\w+\(\s*\)', 'A method inside a class needs `self` as its first parameter.')]

def cwalk(*a, **k):
    w = bwalk(*a, **k)
    w['mistakes'] = CLS + w['mistakes']
    return w

# ---------------------------------------------------------------- 1
lesson(1, 'Classes and objects', 15, ['py.class', 'py.attr'], [
    teach('A blueprint for things', '''
        A **class** is a blueprint. An **object** is one thing built from it.

        ```python
        class Car:
            pass

        mine = Car()
        ```

        `class Car:` makes the blueprint (`pass` means "nothing here yet"). `Car()` builds one object from it. You can build as many as you like, and each is separate.
    '''),
    read('Building objects', [
        line('class Car:', 'Defines a class called `Car`. Class names start with a capital letter.'),
        line('    pass', 'An empty body for now.'),
        line('a = Car()', 'Builds one Car object.'),
        line('b = Car()', 'Builds another, separate one.'),
        line('print(a == b)', 'Are they the same object?', ('What does this show?', ['`True`', '`False`'], 1, 'Two separate objects, so **False**.')),
    ], output='False'),
    teach('Attributes: data on an object', '''
        An object can hold named values called **attributes**. Use a dot:

        ```python
        mine.model = "RX-7"
        print(mine.model)
        ```

        Each object has its own attributes. Setting `a.model` doesn't affect `b`.
    '''),
    read('Two cars, two models', [
        line('class Car:', 'The blueprint.'),
        line('    pass', ''),
        line('a = Car()', 'One car...'),
        line('a.model = "RX-7"', '...with its own `model`.'),
        line('b = Car()', 'Another car...'),
        line('b.model = "Supra"', '...with a different `model`.'),
        line('print(a.model)', '', ('What does this show?', ['`RX-7`', '`Supra`'], 0, 'Each object keeps its own attributes.')),
    ], output='RX-7'),
    quiz(
        ('What does `Car()` do?', ['Defines a class', 'Builds a new object from the Car class'], 1, ''),
        ('How do you read the `hp` attribute of `car`?', ['`car[hp]`', '`car.hp`', '`hp.car`'], 1, 'A dot between object and attribute.'),
    ),
    typealong('A garage of objects', '''
        We'll make a `Car` class, build one car, give it a model and hp, and show them:

        ```
        RX-7
        255
        ```
    ''', ['py.class', 'py.attr', 'py.variable', 'py.print', 'py.string'], [
        cwalk('Define a class called `Car` with an empty body', 'The blueprint comes first.', '`class`, name, colon; then `pass` indented.', 'class Car:\n    pass', '',
              [pattern('class Car', r'(?m)^class\s+Car\s*:\s*\n\s+pass', 'Write `class Car:` and an indented `pass`.')]),
        cwalk('Build a `Car` and store it in `mine`', '', 'The class name with `()`.', 'mine = Car()', '',
              [probe('mine is a Car', 'type(mine).__name__', "'Car'", 'Write `mine = Car()`.')]),
        cwalk('Set `mine.model` to `"RX-7"`', 'Attributes are set with a dot.', '', 'mine.model = "RX-7"', '', [probe('model set', 'mine.model', "'RX-7'", 'Write `mine.model = "RX-7"`.')]),
        cwalk('Set `mine.hp` to `255`', '', '', 'mine.hp = 255', '', [probe('hp set', 'mine.hp', '255', 'Write `mine.hp = 255`.')]),
        cwalk('Show `mine.model`, then `mine.hp`', '', 'Two prints.', 'print(mine.model)\nprint(mine.hp)', '', [out('RX-7 then 255', 'RX-7\n255')]),
    ]),
    assignment('Your phone', '''
        Define a class `Phone` with an empty body. Build one and store it in `p`. Set `p.brand` to `"Pixel"` and `p.storage` to `256`. Show both.
    ''', ['Shows `Pixel` then `256`', '`p` is a Phone with both attributes'],
        'class Phone:\n    pass\np = Phone()\np.brand = "Pixel"\np.storage = 256\nprint(p.brand)\nprint(p.storage)', ['py.class', 'py.attr', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `Pixel` then `256`', 'Pixel\n256'), probe('`p` is a Phone with both attributes', '(type(p).__name__, p.brand, p.storage)', "('Phone', 'Pixel', 256)", 'Build `p = Phone()` and set both attributes.')],
        ['`class Phone:` then `pass`.', 'Set attributes with `p.brand = ...`.']),
], [('Class vs object?', 'A class is the blueprint; an object is one thing built from it.')])

# ---------------------------------------------------------------- 2
lesson(2, '__init__ and self', 18, ['py.init'], [
    teach('Setting attributes when an object is built', '''
        Setting attributes one by one is easy to forget. `__init__` runs **automatically** every time an object is built:

        ```python
        class Car:
            def __init__(self, model):
                self.model = model

        mine = Car("RX-7")
        ```

        The arguments in `Car("RX-7")` go to `__init__`'s parameters. (Those are two underscores on each side.)
    '''),
    read('What happens on Car("RX-7")', [
        line('class Car:', 'The blueprint.'),
        line('    def __init__(self, model):', 'Runs when a Car is built. `model` receives "RX-7".'),
        line('        self.model = model', 'Stores it as an attribute on the new object.'),
        line('mine = Car("RX-7")', 'Builds a Car; `__init__` runs with model = "RX-7".'),
        line('print(mine.model)', '', ('What does this show?', ['`model`', '`RX-7`'], 1, '`__init__` stored it on the object.')),
    ], output='RX-7'),
    teach('What self is', '''
        `self` is **the object being built** (or used). Python passes it in automatically, so you never write it in the call.

        `self.model = model` means *"on this object, store the value of the `model` parameter as its `model` attribute"*.

        Every method in a class takes `self` as its **first** parameter.
    '''),
    read('Two parameters', [
        line('class Car:', ''),
        line('    def __init__(self, model, hp):', '`self` first, then the real inputs.'),
        line('        self.model = model', ''),
        line('        self.hp = hp', ''),
        line('s = Car("Supra", 320)', '`model` = "Supra", `hp` = 320. `self` is filled in automatically.'),
        line('print(s.hp)', '', ('What does this show?', ['`Supra`', '`320`'], 1, '')),
    ], output='320'),
    quiz(
        ('When does `__init__` run?', ['Only when you call it by name', 'Automatically when an object is built'], 1, ''),
        ('What is `self`?', ['The class', 'The object the method is working on', 'A keyword for the first argument you pass'], 1, ''),
        ('For `def __init__(self, a, b)`, how many values go in the call `Thing(...)`?', ['1', '2', '3'], 1, '`self` is filled in automatically.'),
    ),
    typealong('A Driver class', '''
        We'll make a `Driver` class whose `__init__` stores a name and number, then build a driver:

        ```
        Ava
        7
        ```
    ''', ['py.init', 'py.class', 'py.attr', 'py.param', 'py.variable', 'py.print', 'py.string'], [
        cwalk('Start a class called `Driver`', '', '', 'class Driver:', '', [pattern('class Driver:', r'(?m)^class\s+Driver\s*:\s*$', 'Write `class Driver:`.')]),
        cwalk('Inside it, start `__init__` with parameters `self`, `name`, `number`', 'Runs every time a Driver is built.', '4 spaces; `self` first.',
              '    def __init__(self, name, number):', '', [pattern('init line', r'(?m)^    def\s+__init__\(\s*self\s*,\s*name\s*,\s*number\s*\)\s*:\s*$', 'Write `    def __init__(self, name, number):`.')]),
        cwalk('Store both on the object', 'Each parameter becomes an attribute on `self`.', '8 spaces; `self.name = name`, and the same for number.',
              '        self.name = name\n        self.number = number', '',
              [probe('stores both', '(lambda d: (d.name, d.number))(Driver("X", 1))', "('X', 1)", 'Inside `__init__`: `self.name = name` and `self.number = number`.')]),
        cwalk('Build a Driver `"Ava"` with number `7`, stored in `d`', '', 'Pass the two values; no `self`.', 'd = Driver("Ava", 7)', '',
              [probe('d built', '(d.name, d.number)', "('Ava', 7)", 'Write `d = Driver("Ava", 7)`.')]),
        cwalk('Show `d.name`, then `d.number`', '', '', 'print(d.name)\nprint(d.number)', '', [out('Ava then 7', 'Ava\n7')]),
    ]),
    assignment('Part class', '''
        Define a class `Part` whose `__init__(self, name, price)` stores `name` and `price` on the object. Build `Part("turbo", 900)` as `t` and show `t.name` then `t.price`.
    ''', ['Shows `turbo` then `900`', '`__init__` stores name and price'],
        'class Part:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\nt = Part("turbo", 900)\nprint(t.name)\nprint(t.price)',
        ['py.init', 'py.class', 'py.attr', 'py.param', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `turbo` then `900`', 'turbo\n900'), probe('`__init__` stores name and price', '(lambda p: (p.name, p.price))(Part("a", 1))', "('a', 1)", 'Store both with `self.name = name` and `self.price = price`.')],
        ['`self` is the first parameter.', 'Build with `Part("turbo", 900)`.']),
], [('What does `self.x = x` in `__init__` do?', 'Stores the parameter x as an attribute on the new object.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Methods', 15, ['py.method'], [
    teach('Functions that belong to a class', '''
        A **method** is a function defined inside a class. It works on one object through `self`:

        ```python
        class Car:
            def __init__(self, model):
                self.model = model

            def describe(self):
                return "This is a " + self.model
        ```

        Call it with a dot: `mine.describe()`. Python passes `mine` in as `self`.
    '''),
    read('Calling a method', [
        line('class Car:', ''),
        line('    def __init__(self, model):', ''),
        line('        self.model = model', ''),
        line('    def describe(self):', 'A method. `self` is the object it is called on.'),
        line('        return "This is a " + self.model', 'Reads that object\'s attribute.'),
        line('print(Car("GT-R").describe())', 'Build a Car and call its method.', ('What does this show?', ['`This is a GT-R`', '`This is a model`'], 0, '`self.model` is "GT-R".')),
    ], output='This is a GT-R'),
    teach('Methods with extra parameters', '''
        After `self`, a method can take more parameters, like any function:

        ```python
        def time_for(self, km):
            return km / self.speed
        ```

        Call: `car.time_for(100)`. `self` is filled in; `km` gets 100.
    '''),
    read('A method with an input', [
        line('class Runner:', ''),
        line('    def __init__(self, speed):', ''),
        line('        self.speed = speed', ''),
        line('    def distance(self, hours):', '`self` plus one real input.'),
        line('        return self.speed * hours', ''),
        line('print(Runner(10).distance(3))', '', ('What does this show?', ['`13`', '`30`'], 1, '10 × 3.')),
    ], output='30'),
    quiz(
        ('What is the first parameter of every method?', ['`this`', '`self`', 'Nothing'], 1, ''),
        ('How do you call `honk` on `car`?', ['`honk(car)`', '`car.honk()`', '`Car.honk`'], 1, ''),
    ),
    typealong('Fuel tank', '''
        We'll give a `Car` a method that works out its range from fuel and efficiency:

        ```
        400
        ```
    ''', ['py.method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.param', 'py.math', 'py.print'], [
        cwalk('Define `class Car:` with an `__init__(self, litres)` that stores `self.litres`', 'Each car has its own fuel.', '',
              'class Car:\n    def __init__(self, litres):\n        self.litres = litres', '',
              [probe('stores litres', 'Car(5).litres', '5', 'Store `self.litres = litres` in `__init__`.')]),
        cwalk('Add a method `range_km(self, per_litre)` that returns `self.litres * per_litre`', 'Uses this car\'s fuel and an efficiency passed in.',
              'A `def` at 4 spaces, `return` at 8.', '    def range_km(self, per_litre):\n        return self.litres * per_litre', '',
              [probe('range_km works', 'Car(2).range_km(10)', '20', 'Add `    def range_km(self, per_litre):` returning `self.litres * per_litre`.')]),
        cwalk('Build `Car(40)` as `c` and show `c.range_km(10)`', '', '', 'c = Car(40)\nprint(c.range_km(10))', '', [out('shows 400', '400')]),
    ]),
    assignment('Rectangle', '''
        Define `class Rect` with `__init__(self, w, h)` storing both, and a method `area(self)` that returns `w * h` (from `self`). Show `Rect(3, 5).area()`.
    ''', ['Shows `15`', '`area` is a method using self'],
        'class Rect:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    def area(self):\n        return self.w * self.h\nprint(Rect(3, 5).area())',
        ['py.method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.param', 'py.math', 'py.print'],
        [out('Shows `15`', '15'), probe('`area` is a method using self', 'Rect(2, 7).area()', '14', 'Define `area(self)` returning `self.w * self.h`.')],
        ['Store `self.w` and `self.h` in `__init__`.']),
], [('What is a method?', 'A function inside a class; it gets the object as `self`.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Methods that change an object', 15, ['py.state'], [
    teach('Objects remember changes', '''
        A method can **change** the object's attributes. The change stays on that object:

        ```python
        class Counter:
            def __init__(self):
                self.count = 0

            def click(self):
                self.count = self.count + 1
        ```

        Each `c.click()` adds 1 to **that** counter's `count`. This stored data is called the object's **state**.
    '''),
    read('Clicking', [
        line('class Counter:', ''),
        line('    def __init__(self):', 'No extra inputs.'),
        line('        self.count = 0', 'Every counter starts at 0.'),
        line('    def click(self):', ''),
        line('        self.count = self.count + 1', 'Updates this object\'s count.'),
        line('c = Counter()', ''),
        line('c.click()', ''),
        line('c.click()', ''),
        line('print(c.count)', '', ('What does this show?', ['`0`', '`1`', '`2`'], 2, 'Two clicks.')),
    ], output='2'),
    teach('Each object has its own state', '''
        Two counters don't share a count. `a.click()` changes `a.count` only.

        That's the point of objects: each one carries its own data, and its methods keep that data in order.
    '''),
    read('Separate states', [
        line('class Counter:', ''),
        line('    def __init__(self):', ''),
        line('        self.count = 0', ''),
        line('    def click(self):', ''),
        line('        self.count = self.count + 1', ''),
        line('a = Counter()', ''),
        line('b = Counter()', ''),
        line('a.click()', 'Only `a` changes.'),
        line('print(b.count)', '', ('What does this show?', ['`0`', '`1`'], 0, '`b` was never clicked.')),
    ], output='0'),
    quiz(
        ('What is an object\'s state?', ['Its class name', 'The data stored in its attributes'], 1, ''),
        ('If `a.click()` runs, does `b.count` change?', ['Yes', 'No'], 1, 'Each object has its own attributes.'),
    ),
    typealong('Bank account', '''
        We'll build an account that remembers its balance through deposits and a withdrawal:

        ```
        150
        ```
    ''', ['py.state', 'py.method', 'py.init', 'py.class', 'py.attr', 'py.param', 'py.math', 'py.print'], [
        cwalk('Define `class Account:` with `__init__(self)` setting `self.balance` to `0`', 'Every account starts empty.', '',
              'class Account:\n    def __init__(self):\n        self.balance = 0', '', [probe('starts at 0', 'Account().balance', '0', 'Set `self.balance = 0` in `__init__`.')]),
        cwalk('Add `deposit(self, amount)` that adds `amount` to `self.balance`', 'Changes this account\'s state.', '',
              '    def deposit(self, amount):\n        self.balance = self.balance + amount', '',
              [probe('deposit works', '(lambda a: (a.deposit(5), a.balance)[1])(Account())', '5', 'Add `deposit` that does `self.balance = self.balance + amount`.')]),
        cwalk('Add `withdraw(self, amount)` that subtracts `amount`', '', '',
              '    def withdraw(self, amount):\n        self.balance = self.balance - amount', '',
              [probe('withdraw works', '(lambda a: (a.withdraw(5), a.balance)[1])(Account())', '-5', 'Add `withdraw` that subtracts `amount`.')]),
        cwalk('Build an account `acc`, deposit `100` twice, withdraw `50`, show the balance', '', 'Four lines, then a print.',
              'acc = Account()\nacc.deposit(100)\nacc.deposit(100)\nacc.withdraw(50)\nprint(acc.balance)', '', [out('shows 150', '150')]),
    ]),
    assignment('Odometer', '''
        Define `class Odometer` with `__init__(self)` setting `self.km` to `0`, and `drive(self, distance)` that adds `distance` to `self.km`.

        Build one as `o`, drive `120` then `30`, and show `o.km`.
    ''', ['Shows `150`', '`drive` changes the odometer\'s km'],
        'class Odometer:\n    def __init__(self):\n        self.km = 0\n    def drive(self, distance):\n        self.km = self.km + distance\no = Odometer()\no.drive(120)\no.drive(30)\nprint(o.km)',
        ['py.state', 'py.method', 'py.init', 'py.class', 'py.attr', 'py.param', 'py.math', 'py.print'],
        [out('Shows `150`', '150'), probe("`drive` changes the odometer's km", '(lambda x: (x.drive(7), x.drive(3), x.km)[2])(Odometer())', '10', '`drive` should add `distance` to `self.km`.')],
        ['Start `self.km` at 0.', '`self.km = self.km + distance`.']),
], [('How does a method change an object?', 'By assigning to `self.something`.')])

# ---------------------------------------------------------------- 5
lesson(5, '__str__: how an object prints', 12, ['py.str-method'], [
    teach('Default printing is ugly', '''
        Printing an object normally shows something like `<__main__.Car object at 0x7f...>`. Not useful.

        Define `__str__(self)` to choose what `print` (and `str()`) shows:

        ```python
        def __str__(self):
            return self.model + " (" + str(self.hp) + " hp)"
        ```

        It must **return** a string.
    '''),
    read('A friendly print', [
        line('class Car:', ''),
        line('    def __init__(self, model, hp):', ''),
        line('        self.model = model', ''),
        line('        self.hp = hp', ''),
        line('    def __str__(self):', 'Called automatically by `print`.'),
        line('        return self.model + " (" + str(self.hp) + " hp)"', 'Builds the text to show.'),
        line('print(Car("RX-7", 255))', '', ('What does this show?', ['`<Car object>`', '`RX-7 (255 hp)`'], 1, '`print` uses `__str__`.')),
    ], output='RX-7 (255 hp)'),
    teach('str() uses it too', '''
        `str(obj)` also calls `__str__`, so objects can be joined into larger strings:

        ```python
        print("Winner: " + str(car))
        ```

        Methods with double underscores like `__init__` and `__str__` are called **dunder** (double-underscore) methods. Python calls them for you at the right moment.
    '''),
    read('Joining an object into text', [
        line('class Team:', ''),
        line('    def __init__(self, name):', ''),
        line('        self.name = name', ''),
        line('    def __str__(self):', ''),
        line('        return "Team " + self.name', ''),
        line('print("Winner: " + str(Team("MMS")))', '`str()` calls `__str__`.', ('What does this show?', ['`Winner: Team MMS`', '`Winner: MMS`'], 0, '')),
    ], output='Winner: Team MMS'),
    quiz(
        ('What must `__str__` do?', ['Print the object', 'Return a string'], 1, ''),
        ('When is `__str__` called?', ['Only by name', 'By `print(obj)` and `str(obj)`'], 1, ''),
    ),
    typealong('Printable lap', '''
        We'll make a `Lap` that prints nicely:

        ```
        Lap 3: 58s
        ```
    ''', ['py.str-method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.str', 'py.concat', 'py.print', 'py.string'], [
        cwalk('Define `class Lap:` with `__init__(self, number, seconds)` storing both', '', '',
              'class Lap:\n    def __init__(self, number, seconds):\n        self.number = number\n        self.seconds = seconds', '',
              [probe('stores both', '(lambda l: (l.number, l.seconds))(Lap(1, 2))', '(1, 2)', 'Store both parameters on `self`.')]),
        cwalk('Add `__str__` returning `"Lap " + number + ": " + seconds + "s"`', 'Both are numbers, so wrap them in `str()`.', '',
              '    def __str__(self):\n        return "Lap " + str(self.number) + ": " + str(self.seconds) + "s"', '',
              [probe('__str__ works', 'str(Lap(1, 60))', "'Lap 1: 60s'", 'Return `"Lap " + str(self.number) + ": " + str(self.seconds) + "s"`.')]),
        cwalk('Show `Lap(3, 58)`', '', 'Just print the object.', 'print(Lap(3, 58))', '', [out('shows the lap', 'Lap 3: 58s')]),
    ]),
    assignment('Printable part', '''
        Define `class Part` with `__init__(self, name, price)` and a `__str__` that returns `name + ": $" + price`. Show `Part("seat", 300)`.
    ''', ['Shows `seat: $300`', 'Uses `__str__`'],
        'class Part:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\n    def __str__(self):\n        return self.name + ": $" + str(self.price)\nprint(Part("seat", 300))',
        ['py.str-method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.str', 'py.concat', 'py.print', 'py.string'],
        [out('Shows `seat: $300`', 'seat: $300'), probe('Uses `__str__`', 'str(Part("x", 1))', "'x: $1'", 'Define `__str__` returning the text.')],
        ['`price` is a number: `str(self.price)`.']),
], [('What does `__str__` control?', 'What `print(obj)` and `str(obj)` show.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Inheritance', 18, ['py.inherit'], [
    teach('Building on another class', '''
        A class can **inherit** from another: it gets all of the parent's methods and attributes for free.

        ```python
        class Vehicle:
            def __init__(self, name):
                self.name = name
            def start(self):
                return self.name + " started"

        class Truck(Vehicle):
            pass
        ```

        `Truck(Vehicle)` means *"a Truck is a kind of Vehicle"*. `Truck("F-150").start()` works, even though Truck defines nothing.
    '''),
    read('Inherited methods', [
        line('class Vehicle:', 'The parent.'),
        line('    def __init__(self, name):', ''),
        line('        self.name = name', ''),
        line('    def start(self):', ''),
        line('        return self.name + " started"', ''),
        line('class Truck(Vehicle):', 'The child, built on Vehicle.'),
        line('    pass', 'Adds nothing.'),
        line('print(Truck("F-150").start())', 'Uses Vehicle\'s `__init__` and `start`.', ('What does this show?', ['`F-150 started`', 'An error'], 0, 'Inherited from the parent.')),
    ], output='F-150 started'),
    teach('Adding to the child', '''
        The child can add **new** methods the parent doesn't have:

        ```python
        class Truck(Vehicle):
            def tow(self):
                return self.name + " is towing"
        ```

        A Truck can `start()` (inherited) **and** `tow()` (its own). A plain Vehicle can't tow.
    '''),
    read('Child-only methods', [
        line('class Vehicle:', ''),
        line('    def __init__(self, name):', ''),
        line('        self.name = name', ''),
        line('class Bike(Vehicle):', ''),
        line('    def wheelie(self):', 'Only Bikes have this.'),
        line('        return self.name + " wheelie!"', ''),
        line('print(Bike("R6").wheelie())', '', ('What does this show?', ['`R6 wheelie!`', 'An error'], 0, '')),
    ], output='R6 wheelie!'),
    quiz(
        ('In `class B(A):`, which is the parent?', ['A', 'B'], 0, ''),
        ('Does the child get the parent\'s methods?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Race car', '''
        We'll make a `Car` parent and a `RaceCar` child that adds a launch method:

        ```
        GT3 started
        GT3 launches!
        ```
    ''', ['py.inherit', 'py.method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.concat', 'py.print', 'py.string'], [
        cwalk('Define `class Car:` with `__init__(self, name)` and `start(self)` returning `name + " started"`', 'The parent with shared behavior.', '',
              'class Car:\n    def __init__(self, name):\n        self.name = name\n    def start(self):\n        return self.name + " started"', '',
              [probe('Car works', 'Car("A").start()', "'A started'", 'Define the Car class with `__init__` and `start`.')]),
        cwalk('Define `class RaceCar(Car):` with a method `launch(self)` returning `name + " launches!"`', 'Inherits `start`, adds `launch`.', '',
              'class RaceCar(Car):\n    def launch(self):\n        return self.name + " launches!"', '',
              [probe('RaceCar inherits and adds', '(RaceCar("B").start(), RaceCar("B").launch())', "('B started', 'B launches!')", 'Write `class RaceCar(Car):` with a `launch` method.')]),
        cwalk('Build `RaceCar("GT3")` as `r`; show `r.start()` then `r.launch()`', '', '', 'r = RaceCar("GT3")\nprint(r.start())\nprint(r.launch())', '',
              [out('both lines', 'GT3 started\nGT3 launches!')]),
    ]),
    assignment('Animals', '''
        Define `class Animal` with `__init__(self, name)` and `eat(self)` returning `name + " eats"`.
        Define `class Dog(Animal)` adding `bark(self)` returning `name + " barks"`.

        Build `Dog("Rex")` and show `eat()` then `bark()`.
    ''', ['Shows `Rex eats` then `Rex barks`', '`Dog` inherits from `Animal`'],
        'class Animal:\n    def __init__(self, name):\n        self.name = name\n    def eat(self):\n        return self.name + " eats"\nclass Dog(Animal):\n    def bark(self):\n        return self.name + " barks"\nd = Dog("Rex")\nprint(d.eat())\nprint(d.bark())',
        ['py.inherit', 'py.method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.concat', 'py.print', 'py.string'],
        [out('Shows `Rex eats` then `Rex barks`', 'Rex eats\nRex barks'), probe('`Dog` inherits from `Animal`', 'issubclass(Dog, Animal)', 'True', 'Write `class Dog(Animal):`.')],
        ['The parent goes in the brackets: `class Dog(Animal):`.']),
], [('What does `class B(A)` mean?', 'B inherits everything from A and can add more.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Overriding and super()', 18, ['py.super'], [
    teach('Replacing a parent method', '''
        If the child defines a method with the **same name** as the parent's, the child's version wins. This is **overriding**:

        ```python
        class Vehicle:
            def sound(self):
                return "vroom"

        class EV(Vehicle):
            def sound(self):
                return "hum"
        ```

        `EV().sound()` gives "hum". Different classes answering the same call in their own way is called **polymorphism**.
    '''),
    read('Same call, different answers', [
        line('class Vehicle:', ''),
        line('    def sound(self):', ''),
        line('        return "vroom"', ''),
        line('class EV(Vehicle):', ''),
        line('    def sound(self):', 'Overrides the parent version.'),
        line('        return "hum"', ''),
        line('for v in [Vehicle(), EV()]:', 'Same method name on each.'),
        line('    print(v.sound())', '', ('What does the program show?', ['`vroom` then `hum`', '`vroom` twice'], 0, 'Each object uses its own class\'s version.')),
    ], output='vroom\nhum'),
    teach('super(): use the parent\'s version too', '''
        Often the child wants the parent's `__init__` **plus** something extra. `super()` calls the parent's version:

        ```python
        class EV(Vehicle):
            def __init__(self, name, battery):
                super().__init__(name)
                self.battery = battery
        ```

        The parent sets `self.name`; the child adds `self.battery`. No copy-pasting.
    '''),
    read('Extending __init__', [
        line('class Vehicle:', ''),
        line('    def __init__(self, name):', ''),
        line('        self.name = name', ''),
        line('class EV(Vehicle):', ''),
        line('    def __init__(self, name, battery):', 'Takes one extra input.'),
        line('        super().__init__(name)', 'Runs Vehicle\'s `__init__`, which sets `self.name`.'),
        line('        self.battery = battery', 'Then adds its own attribute.'),
        line('e = EV("Model 3", 75)', ''),
        line('print(e.name + " " + str(e.battery))', '', ('What does this show?', ['`Model 3 75`', 'An error'], 0, 'Both attributes are set.')),
    ], output='Model 3 75'),
    quiz(
        ('What is overriding?', ['Deleting a parent method', 'Defining a method with the same name in the child'], 1, ''),
        ('What does `super().__init__(name)` do?', ['Builds a new parent object', 'Runs the parent\'s `__init__` on this object'], 1, ''),
    ),
    typealong('Electric car', '''
        We'll override a method and extend `__init__` with `super()`:

        ```
        Taycan: 93 kWh
        hum
        ```
    ''', ['py.super', 'py.inherit', 'py.method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.str', 'py.concat', 'py.print', 'py.string'], [
        cwalk('Define `class Car:` with `__init__(self, name)` and `sound(self)` returning `"vroom"`', '', '',
              'class Car:\n    def __init__(self, name):\n        self.name = name\n    def sound(self):\n        return "vroom"', '',
              [probe('Car works', '(Car("a").name, Car("a").sound())', "('a', 'vroom')", 'Define Car with `__init__` and `sound`.')]),
        cwalk('Start `class EV(Car):` with `__init__(self, name, kwh)`', 'One extra input on top of the parent\'s.', '',
              'class EV(Car):\n    def __init__(self, name, kwh):', '', [pattern('EV init', r'(?m)^class\s+EV\(\s*Car\s*\)\s*:\s*\n    def\s+__init__\(\s*self\s*,\s*name\s*,\s*kwh\s*\)\s*:', 'Write `class EV(Car):` and its `__init__(self, name, kwh):`.')]),
        cwalk('In it, call the parent `__init__` with `name`, then store `self.kwh`', 'The parent handles `name`; we add `kwh`.', '8 spaces.',
              '        super().__init__(name)\n        self.kwh = kwh', '', [probe('EV init works', '(EV("x", 1).name, EV("x", 1).kwh)', "('x', 1)", 'Call `super().__init__(name)` then `self.kwh = kwh`.')]),
        cwalk('Override `sound(self)` in `EV` to return `"hum"`', '', '4 spaces for the def.', '    def sound(self):\n        return "hum"', '',
              [probe('EV sound', 'EV("x", 1).sound()', "'hum'", 'Add `sound` in EV returning "hum".')]),
        cwalk('Build `EV("Taycan", 93)` as `e`; show `name: kwh kWh`, then its sound', '', '',
              'e = EV("Taycan", 93)\nprint(e.name + ": " + str(e.kwh) + " kWh")\nprint(e.sound())', '', [out('both lines', 'Taycan: 93 kWh\nhum')]),
    ]),
    assignment('Shapes', '''
        Define `class Shape` with `__init__(self, name)` and `area(self)` returning `0`.
        Define `class Square(Shape)` with `__init__(self, side)` that calls `super().__init__("square")` and stores `side`, and overrides `area` to return `side * side`.

        Build `Square(4)`; show its `name`, then its `area()`.
    ''', ['Shows `square` then `16`', 'Square overrides area and uses super()'],
        'class Shape:\n    def __init__(self, name):\n        self.name = name\n    def area(self):\n        return 0\nclass Square(Shape):\n    def __init__(self, side):\n        super().__init__("square")\n        self.side = side\n    def area(self):\n        return self.side * self.side\ns = Square(4)\nprint(s.name)\nprint(s.area())',
        ['py.super', 'py.inherit', 'py.method', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.print', 'py.string'],
        [out('Shows `square` then `16`', 'square\n16'),
         probe('Square overrides area and uses super()', '(Shape("x").area(), Square(3).area(), Square(3).name)', "(0, 9, 'square')", 'Override `area` in Square and call `super().__init__("square")`.')],
        ['`super().__init__("square")` sets the name.', 'Square\'s `area` returns `self.side * self.side`.']),
], [('What does `super()` give you?', 'Access to the parent class\'s methods from the child.')])

# ---------------------------------------------------------------- 8
lesson(8, '@property', 12, ['py.property'], [
    teach('A method that looks like an attribute', '''
        Some values are **worked out** from others, like a car's power-to-weight ratio. Put `@property` above a method and it is read like an attribute, with no brackets:

        ```python
        class Car:
            def __init__(self, hp, kg):
                self.hp = hp
                self.kg = kg

            @property
            def ratio(self):
                return self.hp / self.kg
        ```

        `car.ratio`, not `car.ratio()`.
    '''),
    read('Always up to date', [
        line('class Box:', ''),
        line('    def __init__(self, w, h):', ''),
        line('        self.w = w', ''),
        line('        self.h = h', ''),
        line('    @property', 'Marks the next method as a property.'),
        line('    def area(self):', ''),
        line('        return self.w * self.h', ''),
        line('b = Box(2, 3)', ''),
        line('b.w = 10', 'Change a stored value.'),
        line('print(b.area)', 'Read like an attribute; worked out right now.', ('What does this show?', ['`6`', '`30`'], 1, 'It uses the current w (10) × h (3).')),
    ], output='30'),
    teach('Why not store it?', '''
        If you stored `self.area = w * h` in `__init__`, it would go **stale** when `w` changes. A property is recalculated every time it's read, so it can never be out of date.

        The `@` line is a **decorator**: a marker that changes how the function below it behaves. More on these later.
    '''),
    read('Stale vs live', [
        line('class Tank:', ''),
        line('    def __init__(self, litres):', ''),
        line('        self.litres = litres', ''),
        line('    @property', ''),
        line('    def gallons(self):', ''),
        line('        return self.litres // 4', 'Roughly 4 litres per gallon (`//` drops the remainder).'),
        line('t = Tank(40)', ''),
        line('t.litres = 20', ''),
        line('print(t.gallons)', '', ('What does this show?', ['`10`', '`5`'], 1, 'Worked out from the current 20 litres.')),
    ], output='5'),
    quiz(
        ('How do you read a property called `ratio`?', ['`car.ratio()`', '`car.ratio`'], 1, 'No brackets.'),
        ('Why use a property instead of storing the value?', ['It is faster', 'It is always worked out from current data, so never stale'], 1, ''),
    ),
    typealong('Power to weight', '''
        We'll add a property that works out horsepower per 100 kg:

        ```
        20
        25
        ```
    ''', ['py.property', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.math', 'py.print'], [
        cwalk('Define `class Car:` with `__init__(self, hp, kg)` storing both', '', '',
              'class Car:\n    def __init__(self, hp, kg):\n        self.hp = hp\n        self.kg = kg', '', [probe('stores both', '(Car(1, 2).hp, Car(1, 2).kg)', '(1, 2)', 'Store `hp` and `kg` on self.')]),
        cwalk('Add a property `per_100kg` returning `self.hp * 100 // self.kg`', 'Worked out fresh every time it is read.', '`@property` on its own line, then the method.',
              '    @property\n    def per_100kg(self):\n        return self.hp * 100 // self.kg', '',
              [probe('property works', 'Car(100, 1000).per_100kg', '10', 'Put `@property` above `def per_100kg(self):`.')]),
        cwalk('Build `Car(250, 1250)` as `c` and show `c.per_100kg`', 'No brackets when reading a property.', '', 'c = Car(250, 1250)\nprint(c.per_100kg)', '',
              [out('shows 20', '20')], [mistake(r'per_100kg\(\)', 'A property is read without brackets.')]),
        cwalk('Change `c.kg` to `1000` and show `c.per_100kg` again', 'It recalculates from the new weight.', '', 'c.kg = 1000\nprint(c.per_100kg)', '',
              [out('20 then 25', '20\n25')]),
    ]),
    assignment('Rectangle area property', '''
        Define `class Rect` with `__init__(self, w, h)` and an `area` **property** returning `w * h`. Build `Rect(2, 3)` as `r`, show `r.area`, set `r.w = 5`, show `r.area` again.
    ''', ['Shows `6` then `15`', '`area` is a property'],
        'class Rect:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    @property\n    def area(self):\n        return self.w * self.h\nr = Rect(2, 3)\nprint(r.area)\nr.w = 5\nprint(r.area)',
        ['py.property', 'py.init', 'py.class', 'py.attr', 'py.return', 'py.math', 'py.print'],
        [out('Shows `6` then `15`', '6\n15'), probe('`area` is a property', 'isinstance(Rect.__dict__["area"], property)', 'True', 'Put `@property` above `def area(self):`.')],
        ['`@property` goes directly above `def area(self):`.', 'Read it as `r.area`.']),
], [('What does @property do?', 'Lets a method be read like an attribute, worked out each time.')])

# ---------------------------------------------------------------- 9
lesson(9, '@dataclass', 15, ['py.dataclass'], [
    teach('Classes that are mostly data', '''
        Many classes just store some values. Writing `__init__` for each is repetitive. `@dataclass` writes it for you:

        ```python
        from dataclasses import dataclass

        @dataclass
        class Part:
            name: str
            price: int
        ```

        You list the fields with their **types** (`str` for text, `int` for whole numbers). `Part("seat", 300)` now works.
    '''),
    read('A dataclass', [
        line('from dataclasses import dataclass', '`import` brings in a tool from Python\'s standard library.'),
        line('@dataclass', 'Decorator: generate `__init__` and more.'),
        line('class Part:', ''),
        line('    name: str', 'A field called `name`, holding text.'),
        line('    price: int', 'A field called `price`, a whole number.'),
        line('p = Part("seat", 300)', 'Fields filled in order.'),
        line('print(p.price)', '', ('What does this show?', ['`seat`', '`300`'], 1, '')),
    ], output='300'),
    teach('Free printing and comparing', '''
        A dataclass also gets a readable print and `==` for free:

        ```python
        print(Part("seat", 300))
        # Part(name='seat', price=300)

        Part("seat", 300) == Part("seat", 300)   # True
        ```

        Normal classes compare as different objects; dataclasses compare their **fields**.
    '''),
    read('Printing and ==', [
        line('from dataclasses import dataclass', ''),
        line('@dataclass', ''),
        line('class Point:', ''),
        line('    x: int', ''),
        line('    y: int', ''),
        line('print(Point(1, 2))', 'Auto-generated print.'),
        line('print(Point(1, 2) == Point(1, 2))', '', ('What does this show?', ['`True`', '`False`'], 0, 'Dataclasses compare field by field.')),
    ], output='Point(x=1, y=2)\nTrue'),
    quiz(
        ('What does `@dataclass` write for you?', ['Nothing', '`__init__`, printing and `==`'], 1, ''),
        ('How are fields listed?', ['`name = str`', '`name: str`'], 1, 'Name, colon, type.'),
    ),
    typealong('Lap record', '''
        We'll define a dataclass for lap records and use it:

        ```
        Lap(driver='Ava', seconds=58)
        58
        ```
    ''', ['py.dataclass', 'py.class', 'py.attr', 'py.variable', 'py.print', 'py.string'], [
        cwalk('Import `dataclass` from `dataclasses`', 'Brings in the decorator.', '`from ... import ...`.', 'from dataclasses import dataclass', '',
              [pattern('import', r'(?m)^from\s+dataclasses\s+import\s+dataclass\s*$', 'Write `from dataclasses import dataclass`.')]),
        cwalk('Define a dataclass `Lap` with fields `driver: str` and `seconds: int`', '', '`@dataclass` above `class Lap:`, fields indented.',
              '@dataclass\nclass Lap:\n    driver: str\n    seconds: int', '', [probe('Lap works', 'Lap("a", 1).seconds', '1', 'Define the dataclass with the two fields.')]),
        cwalk('Build `Lap("Ava", 58)` as `best`; show `best`, then `best.seconds`', '', '', 'best = Lap("Ava", 58)\nprint(best)\nprint(best.seconds)', '',
              [out('both lines', "Lap(driver='Ava', seconds=58)\n58")]),
    ]),
    assignment('Coordinates', '''
        Import `dataclass`. Define a dataclass `Point` with fields `x: int` and `y: int`. Show `Point(3, 4)`, then show whether `Point(3, 4) == Point(3, 4)`.
    ''', ['Shows `Point(x=3, y=4)` then `True`', '`Point` is a dataclass'],
        'from dataclasses import dataclass\n@dataclass\nclass Point:\n    x: int\n    y: int\nprint(Point(3, 4))\nprint(Point(3, 4) == Point(3, 4))',
        ['py.dataclass', 'py.class', 'py.attr', 'py.print'],
        [out('Shows `Point(x=3, y=4)` then `True`', 'Point(x=3, y=4)\nTrue'), probe('`Point` is a dataclass', 'hasattr(Point, "__dataclass_fields__")', 'True', 'Put `@dataclass` above `class Point:`.')],
        ['Import first, then `@dataclass` above the class.']),
], [('When should you use @dataclass?', 'For classes that mainly store data.')])
