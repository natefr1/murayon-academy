# Python Module 3: collections. Executed inside v2_python.py (shares its helpers).
MOD[0] = 'py-m03'

CONCEPTS.update({
    'py.list': 'lists: [a, b, c]',
    'py.index': 'list[0]: getting one item by position',
    'py.append': '.append() and changing an item',
    'py.len': 'len() to count items',
    'py.in': '`in` to check if something is in a collection',
    'py.for-list': 'for item in list',
    'py.slice': 'slices: list[1:3]',
    'py.tuple': 'tuples: (a, b) that never change',
    'py.dict': 'dictionaries: {"key": value}',
    'py.dict-update': 'adding to a dictionary and looping over it',
    'py.set': 'sets: {a, b} with no duplicates',
    'py.comprehension': 'list comprehensions: [x * 2 for x in nums]',
})

LIST = [mistake(r'\(\s*"[^"]*"\s*,', 'A list uses square brackets `[ ]`, not round brackets.'),
        mistake(r'\[[^\]]*"\s+"[^\]]*\]', 'Items in a list are separated by commas.')]

# ---------------------------------------------------------------- 1
lesson(1, 'Lists: many values in one variable', 15, ['py.list'], [
    teach('A list holds several values', '''
        So far each variable held **one** value. A **list** holds many, in order:

        ```python
        cars = ["RX-7", "Supra", "GT-R"]
        ```

        - Square brackets `[ ]` around the whole list.
        - A **comma** between items.
        - Each item is a normal value: text in quotes, numbers without.
    '''),
    read('Making and printing a list', [
        line('cars = ["RX-7", "Supra", "GT-R"]', 'Stores a list of three strings in `cars`.'),
        line('print(cars)', 'Prints the whole list.',
             ('What does this show?', ['`RX-7 Supra GT-R`', "`['RX-7', 'Supra', 'GT-R']`", '`cars`'], 1,
              'Python prints a list with its brackets, commas and quotes. (It uses single quotes when it prints, which means the same thing.)')),
    ], output="['RX-7', 'Supra', 'GT-R']"),
    teach('Lists of numbers', '''
        A list can hold numbers too:

        ```python
        laps = [62, 59, 61]
        ```

        Numbers have no quotes, inside a list or not. A list can even be **empty**: `[]`. That's useful when you'll add items later.
    '''),
    read('A list of numbers', [
        line('laps = [62, 59, 61]', 'Three numbers, no quotes.'),
        line('print(laps)', 'Prints the list.',
             ('What does this show?', ['`[62, 59, 61]`', '`62 59 61`', "`['62', '59', '61']`"], 0, 'Numbers print without quotes.')),
        line('empty = []', 'An empty list: brackets with nothing inside.'),
        line('print(empty)', 'Prints it.', ('What does this show?', ['`[]`', 'Nothing', 'An error'], 0, 'An empty list prints as `[]`.')),
    ], output='[62, 59, 61]\n[]'),
    quiz(
        ('Which line makes a list correctly?', ['`a = ("x", "y")`', '`a = ["x", "y"]`', '`a = ["x" "y"]`'], 1, 'Square brackets, commas between items.'),
        ('What does `print([1, 2])` show?', ['`1 2`', '`[1, 2]`', '`12`'], 1, 'Lists print with their brackets.'),
    ),
    typealong('Your garage', '''
        We'll store a list of three cars and print it:

        ```
        ['RX-7', 'S13', 'AE86']
        ```
    ''', ['py.list', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store a list of `"RX-7"`, `"S13"` and `"AE86"` in `garage`', 'One variable can now hold all three cars.',
              'Square brackets, each car in quotes, commas between.', 'garage = ["RX-7", "S13", "AE86"]', '`garage` holds three strings, in order.',
              [probe('garage holds the three cars', 'garage', "['RX-7', 'S13', 'AE86']", 'Make `garage` a list of "RX-7", "S13", "AE86" in that order.')], LIST),
        bwalk('Show `garage`', 'Check the whole list.', 'Print the variable.', 'print(garage)', 'Prints the list with brackets.',
              [out('shows the list', "['RX-7', 'S13', 'AE86']")]),
    ]),
    assignment('Lap times', '''
        Store the numbers `58`, `61` and `57` in a list called `times`, then show `times`.
    ''', ['Stores 58, 61, 57 in `times`', 'Shows `[58, 61, 57]`'],
        'times = [58, 61, 57]\nprint(times)', ['py.list', 'py.variable', 'py.print'],
        [probe('Stores 58, 61, 57 in `times`', 'times', '[58, 61, 57]', 'Make `times` a list of the numbers 58, 61, 57 (no quotes).'),
         out('Shows `[58, 61, 57]`', '[58, 61, 57]')],
        ['Square brackets, commas, no quotes for numbers.']),
], [('What makes a list?', 'Square brackets with commas between items: `[1, 2, 3]`.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Getting one item: indexes', 15, ['py.index'], [
    teach('Positions start at 0', '''
        Each item in a list has a **position**, called its **index**. Counting starts at **0**, not 1:

        ```python
        cars = ["RX-7", "Supra", "GT-R"]
        #         0        1       2
        print(cars[0])   # RX-7
        ```

        Put the index in square brackets right after the list's name.
    '''),
    read('Reading by index', [
        line('cars = ["RX-7", "Supra", "GT-R"]', 'Index 0 is RX-7, 1 is Supra, 2 is GT-R.'),
        line('print(cars[0])', 'The first item is at index 0.'),
        line('print(cars[2])', 'Index 2 is the third item.',
             ('What does this show?', ['`Supra`', '`GT-R`', 'An error'], 1, '0 → RX-7, 1 → Supra, 2 → **GT-R**.')),
    ], output='RX-7\nGT-R'),
    teach('Counting from the end', '''
        A **negative** index counts from the end:

        - `cars[-1]` is the **last** item.
        - `cars[-2]` is the second-to-last.

        Asking for an index that doesn't exist, like `cars[3]` in a 3-item list, is an error: *IndexError: list index out of range*.
    '''),
    read('Negative indexes', [
        line('cars = ["RX-7", "Supra", "GT-R"]', 'Same list.'),
        line('print(cars[-1])', '-1 is the last item.',
             ('What does this show?', ['`RX-7`', '`GT-R`', 'An error'], 1, 'The last item is **GT-R**.')),
        line('print(cars[-2])', '-2 is the one before the last.', ('What does this show?', ['`Supra`', '`RX-7`'], 0, 'Second from the end is **Supra**.')),
    ], output='GT-R\nSupra'),
    quiz(
        ('In `x = [10, 20, 30]`, what is `x[1]`?', ['`10`', '`20`', '`30`'], 1, 'Index 0 is 10, index 1 is **20**.'),
        ('What is `x[-1]` for the same list?', ['`10`', '`30`', 'An error'], 1, '-1 is always the last item.'),
        ('What happens with `x[3]`?', ['Shows `30`', 'An error: index out of range', 'Shows nothing'], 1, 'Indexes 0, 1, 2 exist; 3 does not.'),
    ),
    typealong('First and last place', '''
        We'll store race finishers in order and show who came first and last:

        ```
        Ava
        Jonathan
        ```
    ''', ['py.index', 'py.list', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store `"Ava"`, `"Matthew"`, `"Jonathan"` in a list called `finish`', 'The list order is the finishing order.',
              'Square brackets, quotes, commas.', 'finish = ["Ava", "Matthew", "Jonathan"]', 'Index 0 is the winner.',
              [probe('finish holds the three names', 'finish', "['Ava', 'Matthew', 'Jonathan']", 'Make `finish` the list "Ava", "Matthew", "Jonathan".')], LIST),
        bwalk('Show the **first** item', 'First place is at the very first position.', 'Which index is the first position?', 'print(finish[0])',
              'Index 0 → Ava.', [out('shows Ava', 'Ava')], [mistake(r'finish\[\s*1\s*\]', 'Indexes start at 0, so the first item is `[0]`.')]),
        bwalk('Show the **last** item', 'Last place is at the end of the list.', 'There is an index that always means "the last one".', 'print(finish[-1])',
              '-1 → Jonathan. It would still work if the list grew.', [out('shows Ava then Jonathan', 'Ava\nJonathan')]),
    ]),
    assignment('Podium', '''
        Store `"Gold"`, `"Silver"`, `"Bronze"` in a list called `medals`. Show the item at index `1`, then the last item.
    ''', ['Shows `Silver` then `Bronze`', 'Stores the three medals in `medals`'],
        'medals = ["Gold", "Silver", "Bronze"]\nprint(medals[1])\nprint(medals[-1])', ['py.index', 'py.list', 'py.variable', 'py.print', 'py.string'],
        [probe('Stores the three medals in `medals`', 'medals', "['Gold', 'Silver', 'Bronze']", 'Make `medals` the list "Gold", "Silver", "Bronze".'),
         out('Shows `Silver` then `Bronze`', 'Silver\nBronze')],
        ['Index 1 is the second item.', '-1 is the last item.']),
], [('What index is the first item?', '0.'), ('What does `[-1]` get?', 'The last item.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Changing a list', 15, ['py.append'], [
    teach('Adding to the end', '''
        Lists can grow. `.append(value)` adds one item to the **end**:

        ```python
        cars = ["RX-7"]
        cars.append("Supra")
        ```

        Now `cars` is `["RX-7", "Supra"]`. Note the dot: `cars.append(...)` means *"append, on the `cars` list"*.
    '''),
    read('Appending', [
        line('parts = []', 'Start with an empty list.'),
        line('parts.append("turbo")', 'Adds "turbo" to the end.'),
        line('parts.append("intercooler")', 'Adds "intercooler" after it.'),
        line('print(parts)', 'Shows the list now.',
             ('What does this show?', ["`['turbo', 'intercooler']`", "`['intercooler', 'turbo']`", '`[]`'], 0, 'Each append adds to the end, so they stay in the order added.')),
    ], output="['turbo', 'intercooler']"),
    teach('Replacing an item', '''
        To **change** an item, store a new value at its index:

        ```python
        cars[0] = "FD RX-7"
        ```

        This replaces whatever was at index 0. The list stays the same length.
    '''),
    read('Replacing by index', [
        line('cars = ["RX-7", "Supra"]', 'Two items.'),
        line('cars[1] = "GT-R"', 'Replaces the item at index 1 (Supra) with GT-R.'),
        line('print(cars)', 'Shows the list.',
             ('What does this show?', ["`['RX-7', 'Supra', 'GT-R']`", "`['RX-7', 'GT-R']`", "`['GT-R', 'Supra']`"], 1, 'Index 1 was replaced, so the list is still two items.')),
    ], output="['RX-7', 'GT-R']"),
    quiz(
        ('Where does `.append()` add an item?', ['The start', 'The end', 'Index 1'], 1, 'Always the end.'),
        ('What does this show?', ["`[1, 2, 3]`", "`[1, 9]`", "`[9, 2]`"], 1, 'Index 1 (the 2) is replaced by 9.', 'x = [1, 2]\nx[1] = 9\nprint(x)'),
    ),
    typealong('Build list', '''
        We'll start with an empty build list, add two parts, then upgrade the first one:

        ```
        ['big turbo', 'coilovers']
        ```
    ''', ['py.append', 'py.index', 'py.list', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Create an empty list called `build`', 'We will fill it as we go.', 'Brackets with nothing inside.', 'build = []',
              '`build` is an empty list.', [probe('build is empty', 'build', '[]', 'Write `build = []`.')]),
        bwalk('Append `"turbo"` to `build`', 'Adds the first part.', 'The list name, a dot, `append`, then the value in brackets.', 'build.append("turbo")',
              '`build` is now `["turbo"]`.', [probe('build has turbo', 'build', "['turbo']", 'Use `build.append("turbo")`.')]),
        bwalk('Append `"coilovers"`', 'Adds the second part at the end.', 'Same as the last line.', 'build.append("coilovers")',
              '`build` is now `["turbo", "coilovers"]`.', [probe('build has both', 'build', "['turbo', 'coilovers']", 'Append "coilovers" after "turbo".')]),
        bwalk('Replace the first item with `"big turbo"`', 'An upgrade: same position, new value.', 'Store at index 0.', 'build[0] = "big turbo"',
              'Index 0 now holds "big turbo".', [probe('first item upgraded', 'build', "['big turbo', 'coilovers']", 'Write `build[0] = "big turbo"`.')]),
        bwalk('Show `build`', 'See the final list.', 'Print it.', 'print(build)', 'The finished build list.',
              [out('shows the list', "['big turbo', 'coilovers']")]),
    ]),
    assignment('Shopping list', '''
        1. Create an empty list called `items`.
        2. Append `"oil"`, then `"filter"`.
        3. Replace the item at index 1 with `"air filter"`.
        4. Show `items`.
    ''', ['Shows `[\'oil\', \'air filter\']`', '`items` ends as oil, air filter'],
        'items = []\nitems.append("oil")\nitems.append("filter")\nitems[1] = "air filter"\nprint(items)',
        ['py.append', 'py.index', 'py.list', 'py.variable', 'py.print', 'py.string'],
        [out("Shows `['oil', 'air filter']`", "['oil', 'air filter']"),
         probe('`items` ends as oil, air filter', 'items', "['oil', 'air filter']", 'Make sure `items` ends as "oil", "air filter".'),
         pattern("Shows `['oil', 'air filter']`", r'\.append\(', 'Add the items with `.append()`.')],
        ['Start with `items = []`.', 'Index 1 is the second item.']),
], [('How do you add to the end of a list?', '`my_list.append(value)`'), ('How do you replace item 0?', '`my_list[0] = new_value`')])

# ---------------------------------------------------------------- 4
lesson(4, 'len() and in', 12, ['py.len', 'py.in'], [
    teach('Counting items with len()', '''
        `len(list)` gives the number of items in a list:

        ```python
        cars = ["RX-7", "Supra", "GT-R"]
        print(len(cars))   # 3
        ```

        It works on strings too: `len("RX-7")` is 4 (it counts characters).
    '''),
    read('len()', [
        line('cars = ["RX-7", "Supra", "GT-R"]', 'Three items.'),
        line('print(len(cars))', 'Counts them.', ('What does this show?', ['`2`', '`3`', '`[3]`'], 1, 'Three items, so **3**.')),
        line('print(len("Hello"))', 'Counts the characters in the string.', ('What does this show?', ['`1`', '`5`'], 1, 'H-e-l-l-o is 5 characters.')),
    ], output='3\n5'),
    teach('Checking with in', '''
        `in` asks *"is this value inside the list?"* and gives `True` or `False`:

        ```python
        print("Supra" in cars)    # True
        print("Civic" in cars)    # False
        ```

        Because it gives True/False, you can use it in an `if`.
    '''),
    read('in with if', [
        line('cars = ["RX-7", "Supra"]', 'Two cars.'),
        line('if "RX-7" in cars:', 'Is "RX-7" one of the items? **True**.'),
        line('    print("Rotary spotted")', 'Runs.', ('What does the program show?', ['`Rotary spotted`', 'Nothing'], 0, 'The check was True.')),
    ], output='Rotary spotted'),
    quiz(
        ('What is `len([4, 8, 15, 16])`?', ['`3`', '`4`', '`16`'], 1, 'Four items.'),
        ('What does `print(5 in [1, 2, 3])` show?', ['`True`', '`False`'], 1, '5 is not in the list.'),
    ),
    typealong('Is it in the garage?', '''
        We'll read a car name and say whether it's in the garage, then show how many cars there are.

        If the user types **S13**:

        ```
        In the garage
        3
        ```
    ''', ['py.in', 'py.len', 'py.list', 'py.if', 'py.else', 'py.input', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store `"RX-7"`, `"S13"`, `"AE86"` in `garage`', 'The list we will search.', 'A list of three strings.', 'garage = ["RX-7", "S13", "AE86"]',
              'Our garage.', [probe('garage set', 'garage', "['RX-7', 'S13', 'AE86']", 'Make `garage` the list "RX-7", "S13", "AE86".')], LIST),
        bwalk('Read what the user types into `car`', 'It is a name (text), so no `int()` this time.', 'Just `input()`.', 'car = input()',
              '`car` holds the typed text.', [pattern('reads car', r'car\s*=\s*input\(\s*\)', 'Write `car = input()`.')],
              [mistake(r'int\(\s*input', 'A car name is text, so leave out `int()`.')]),
        bwalk('Start an `if` checking whether `car` is **in** `garage`', '`in` gives True or False, perfect for an `if`.', '`if`, value, `in`, list, colon.',
              'if car in garage:', 'True when the name is one of the items.', [pattern('if car in garage:', r'(?m)^if\s+car\s+in\s+garage\s*:\s*$', 'Write `if car in garage:`.')]),
        bwalk('Inside it, show **In the garage**', 'The True path.', '4 spaces.', '    print("In the garage")', '',
              [out('S13 is in the garage', 'In the garage', stdin='S13\n')]),
        bwalk('Add `else:`', 'For names not in the list.', 'Left edge, colon.', 'else:', '', [pattern('else:', r'(?m)^else\s*:\s*$', 'Write `else:`.')]),
        bwalk('Inside it, show **Not here**', 'The False path.', '4 spaces.', '    print("Not here")', '',
              [out('Civic is not here', 'Not here', stdin='Civic\n'), out('S13 is', 'In the garage', stdin='S13\n')]),
        bwalk('After the if/else, show how many cars are in `garage`', 'Always runs, so it goes at the left edge.', 'Which function counts items?', 'print(len(garage))',
              'Shows 3.', [out('S13 → In the garage, 3', 'In the garage\n3', stdin='S13\n'), out('Civic → Not here, 3', 'Not here\n3', stdin='Civic\n')]),
    ]),
    assignment('Guest list', '''
        Store `"Ava"`, `"Matthew"`, `"Jonathan"` in a list called `guests`. Read a name from the user.

        - If the name is in `guests`, show `Welcome`; otherwise show `Not on the list`.
        - Then (always) show how many guests there are.
    ''', ['Shows `Welcome` then `3` for `Ava`', 'Shows `Not on the list` then `3` for `Sam`'],
        'guests = ["Ava", "Matthew", "Jonathan"]\nname = input()\nif name in guests:\n    print("Welcome")\nelse:\n    print("Not on the list")\nprint(len(guests))',
        ['py.in', 'py.len', 'py.list', 'py.if', 'py.else', 'py.input', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `Welcome` then `3` for `Ava`', 'Welcome\n3', stdin='Ava\n'), out('Shows `Not on the list` then `3` for `Sam`', 'Not on the list\n3', stdin='Sam\n')],
        ['Read the name with `input()` (no `int`).', '`if name in guests:` then `else:`; `len(guests)` at the left edge.']),
], [('What does `len()` give?', 'How many items (or characters).'), ('What does `x in list` give?', 'True or False.')])

# ---------------------------------------------------------------- 5
lesson(5, 'Looping over a list', 15, ['py.for-list'], [
    teach('for item in list', '''
        `for` can go through a list directly, one item each round:

        ```python
        for car in cars:
            print(car)
        ```

        Round 1, `car` is the first item; round 2, the second; and so on until the list is done. You choose the name (`car` here). Pick one that describes a single item.
    '''),
    read('Printing each item', [
        line('cars = ["RX-7", "Supra", "GT-R"]', 'Three items.'),
        line('for car in cars:', '`car` will be "RX-7", then "Supra", then "GT-R".'),
        line('    print(car)', 'Runs once per item.', ('What does the program show?', ['The three names on separate lines', "`['RX-7', 'Supra', 'GT-R']`", 'Only `GT-R`'], 0, 'One print per round, one item each.')),
    ], output='RX-7\nSupra\nGT-R'),
    teach('Adding up with a loop', '''
        A common pattern: start a total at 0, then add each item to it inside the loop.

        ```python
        total = 0
        for t in times:
            total = total + t
        ```

        After the loop, `total` holds the sum of every item. This uses `total = total + t`, the same "update from itself" trick as `count = count + 1`.
    '''),
    read('Summing a list', [
        line('times = [60, 58, 62]', 'Three numbers.'),
        line('total = 0', 'Start at 0.'),
        line('for t in times:', '`t` is 60, then 58, then 62.'),
        line('    total = total + t', '0+60=60, 60+58=118, 118+62=180.'),
        line('print(total)', 'After the loop.', ('What does this show?', ['`62`', '`180`', '`[60, 58, 62]`'], 1, 'The total of all three is **180**.')),
    ], output='180'),
    quiz(
        ('In `for x in [5, 6]:`, what is `x` in the first round?', ['`0`', '`5`', '`[5, 6]`'], 1, 'The first item.'),
        ('What does this show?', ['`3`', '`6`', '`123`'], 1, '0+1+2+3 = 6.', 'total = 0\nfor n in [1, 2, 3]:\n    total = total + n\nprint(total)'),
    ),
    typealong('Total spend', '''
        We'll add up the prices of some parts and show each one, then the total:

        ```
        250
        900
        120
        1270
        ```
    ''', ['py.for-list', 'py.counter', 'py.list', 'py.variable', 'py.int', 'py.math', 'py.print'], [
        bwalk('Store `250`, `900`, `120` in a list called `prices`', 'The numbers we will loop over.', 'A list of numbers, no quotes.', 'prices = [250, 900, 120]',
              '', [probe('prices set', 'prices', '[250, 900, 120]', 'Make `prices` the list 250, 900, 120.')], LIST),
        bwalk('Store `0` in `total`', 'The running total starts at nothing.', 'A number.', 'total = 0', '', [probe('total is 0', 'total', '0', 'Write `total = 0`.')]),
        bwalk('Start a `for` loop over `prices`, calling each item `price`', 'One round per price.', '`for`, name, `in`, list, colon.', 'for price in prices:',
              '`price` will be 250, then 900, then 120.', [pattern('for price in prices:', r'(?m)^for\s+price\s+in\s+prices\s*:\s*$', 'Write `for price in prices:`.')]),
        bwalk('Inside the loop, show `price`', 'So we can see each one.', '4 spaces.', '    print(price)', '', [out('shows each price', '250\n900\n120')]),
        bwalk('Inside the loop, add `price` to `total`', 'Builds the sum one item at a time.', 'Like `count = count + 1`, but add `price`.', '    total = total + price',
              '', [probe('total adds up', 'total', '1270', 'Inside the loop: `total = total + price`.')],
              [mistake(r'(?m)^total\s*=\s*total\s*\+\s*price', 'This needs to be inside the loop: indent it 4 spaces.')]),
        bwalk('After the loop, show `total`', 'Only once, at the end.', 'Left edge.', 'print(total)', '', [out('prices then total', '250\n900\n120\n1270')],
              [mistake(r'(?m)^\s+print\(\s*total', 'Indented, it prints every round. Move it to the left edge.')]),
    ]),
    assignment('Points total', '''
        Store `10`, `25`, `5` in a list called `points`. Using a `for` loop, show each item, then after the loop show the total.
    ''', ['Shows 10, 25, 5 then 40, each on its own line', 'Uses a `for` loop over `points`'],
        'points = [10, 25, 5]\ntotal = 0\nfor p in points:\n    print(p)\n    total = total + p\nprint(total)',
        ['py.for-list', 'py.counter', 'py.list', 'py.variable', 'py.int', 'py.math', 'py.print'],
        [out('Shows 10, 25, 5 then 40, each on its own line', '10\n25\n5\n40'),
         pattern('Uses a `for` loop over `points`', r'\bfor\s+\w+\s+in\s+points\s*:', 'Loop with `for ... in points:`.')],
        ['Start `total` at 0 before the loop.', 'Inside: print the item, add it to the total.']),
], [('How do you visit every item in a list?', '`for item in my_list:`')])

# ---------------------------------------------------------------- 6
lesson(6, 'Slices: part of a list', 12, ['py.slice'], [
    teach('Taking a section', '''
        A **slice** gets several items at once: `list[start:stop]`.

        ```python
        nums = [10, 20, 30, 40, 50]
        print(nums[1:3])   # [20, 30]
        ```

        Just like `range`, it starts **at** `start` and stops **before** `stop`. The result is a new list.
    '''),
    read('A slice', [
        line('nums = [10, 20, 30, 40, 50]', 'Indexes 0 to 4.'),
        line('print(nums[1:3])', 'Index 1 and 2 (stops before 3).', ('What does this show?', ['`[20, 30]`', '`[20, 30, 40]`', '`[10, 20, 30]`'], 0, 'Indexes 1 and 2: 20 and 30.')),
    ], output='[20, 30]'),
    teach('Leaving out start or stop', '''
        You can leave out either number:

        - `nums[:2]`: from the start, up to (not including) index 2. The **first two**.
        - `nums[2:]`: from index 2 to the end.
        - `nums[-2:]`: the **last two**.
    '''),
    read('Short slices', [
        line('nums = [10, 20, 30, 40, 50]', 'Same list.'),
        line('print(nums[:2])', 'From the start up to index 2.', ('What does this show?', ['`[10, 20]`', '`[10, 20, 30]`'], 0, 'Indexes 0 and 1.')),
        line('print(nums[-2:])', 'From second-to-last to the end.', ('What does this show?', ['`[40, 50]`', '`[50]`'], 0, 'The last two items.')),
    ], output='[10, 20]\n[40, 50]'),
    quiz(
        ('For `x = [1, 2, 3, 4]`, what is `x[1:3]`?', ['`[2, 3]`', '`[1, 2, 3]`', '`[2, 3, 4]`'], 0, 'Indexes 1 and 2.'),
        ('Which gets the first three items?', ['`x[3]`', '`x[:3]`', '`x[3:]`'], 1, 'Start to before index 3.'),
    ),
    typealong('Top three', '''
        We'll store a leaderboard and show the top three, then the rest:

        ```
        ['Ava', 'Matthew', 'Jonathan']
        ['Sam', 'Lee']
        ```
    ''', ['py.slice', 'py.list', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store `"Ava"`, `"Matthew"`, `"Jonathan"`, `"Sam"`, `"Lee"` in `board`', 'Five racers in finishing order.', 'A list of five strings.',
              'board = ["Ava", "Matthew", "Jonathan", "Sam", "Lee"]', '', [probe('board set', 'board', "['Ava', 'Matthew', 'Jonathan', 'Sam', 'Lee']", 'Make `board` the five names in order.')], LIST),
        bwalk('Show the **first three** items using a slice', 'The podium.', 'Leave out the start; stop before index 3.', 'print(board[:3])', '',
              [out('shows top three', "['Ava', 'Matthew', 'Jonathan']")]),
        bwalk('Show everything **from index 3 to the end**', 'Everyone else.', 'Leave out the stop.', 'print(board[3:])', '',
              [out('shows both slices', "['Ava', 'Matthew', 'Jonathan']\n['Sam', 'Lee']")]),
    ]),
    assignment('First two, last two', '''
        Store `1`, `2`, `3`, `4`, `5`, `6` in a list called `nums`. Using slices, show the first two items, then the last two items.
    ''', ['Shows `[1, 2]` then `[5, 6]`', 'Uses slices'],
        'nums = [1, 2, 3, 4, 5, 6]\nprint(nums[:2])\nprint(nums[-2:])', ['py.slice', 'py.list', 'py.variable', 'py.print'],
        [out('Shows `[1, 2]` then `[5, 6]`', '[1, 2]\n[5, 6]'), pattern('Uses slices', r'nums\[[^\]]*:[^\]]*\]', 'Use a slice like `nums[:2]`.')],
        ['`[:2]` is the first two.', '`[-2:]` is the last two.']),
], [('What does `x[a:b]` give?', 'Items from index a up to (not including) b.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Tuples: lists that never change', 12, ['py.tuple'], [
    teach('Round brackets, fixed values', '''
        A **tuple** is like a list, but it **can't be changed** after it's made. It uses round brackets:

        ```python
        point = (3, 7)
        print(point[0])   # 3
        ```

        Indexes, `len()`, `in` and `for` all work the same. Use a tuple for values that belong together and shouldn't change, like coordinates or an RGB color.
    '''),
    read('Reading a tuple', [
        line('glacier = (158, 195, 216)', 'An RGB color: red, green, blue.'),
        line('print(glacier[1])', 'Index 1 is green.', ('What does this show?', ['`158`', '`195`', '`216`'], 1, 'Index 1 → 195.')),
        line('print(len(glacier))', 'Counts the items.', ('What does this show?', ['`3`', '`216`'], 0, 'Three values.')),
    ], output='195\n3'),
    teach('Unpacking', '''
        You can pull a tuple's values into separate variables in one line:

        ```python
        x, y = (3, 7)
        ```

        Now `x` is 3 and `y` is 7. The number of names must match the number of values. (Trying to change a tuple item, like `point[0] = 5`, is an error.)
    '''),
    read('Unpacking a tuple', [
        line('size = (1920, 1080)', 'Width and height.'),
        line('width, height = size', '`width` gets 1920, `height` gets 1080.'),
        line('print(height)', 'Shows height.', ('What does this show?', ['`1920`', '`1080`', '`(1920, 1080)`'], 1, 'The second value went into `height`.')),
    ], output='1080'),
    quiz(
        ('What brackets make a tuple?', ['`[ ]`', '`( )`', '`{ }`'], 1, 'Round brackets.'),
        ('What happens with `t = (1, 2)` then `t[0] = 5`?', ['t becomes (5, 2)', 'An error', 'Nothing'], 1, 'Tuples cannot be changed.'),
        ('After `a, b = (4, 9)`, what is `b`?', ['`4`', '`9`'], 1, 'The second value goes to the second name.'),
    ),
    typealong('GPS point', '''
        We'll store a GPS point as a tuple, unpack it, and show each part:

        ```
        29.76
        -95.37
        ```
    ''', ['py.tuple', 'py.variable', 'py.print'], [
        bwalk('Store the tuple `(29.76, -95.37)` in `houston`', 'Latitude and longitude belong together and never change.', 'Round brackets, comma between.',
              'houston = (29.76, -95.37)', '', [probe('houston set', 'houston', '(29.76, -95.37)', 'Write `houston = (29.76, -95.37)`.')]),
        bwalk('Unpack it into `lat` and `lon`', 'Two names for the two values.', 'Two names separated by a comma, then `=` and the tuple.', 'lat, lon = houston',
              '`lat` is 29.76, `lon` is -95.37.', [probe('lat set', 'lat', '29.76', 'Write `lat, lon = houston`.'), probe('lon set', 'lon', '-95.37', 'Write `lat, lon = houston`.')]),
        bwalk('Show `lat`', '', 'Print it.', 'print(lat)', '', [out('shows lat', '29.76')]),
        bwalk('Show `lon`', '', 'Print it.', 'print(lon)', '', [out('shows both', '29.76\n-95.37')]),
    ]),
    assignment('Screen size', '''
        Store the tuple `(2560, 1440)` in `screen`. Unpack it into `w` and `h`, then show `w` and `h` on separate lines.
    ''', ['Shows `2560` then `1440`', 'Unpacks into `w` and `h`'],
        'screen = (2560, 1440)\nw, h = screen\nprint(w)\nprint(h)', ['py.tuple', 'py.variable', 'py.print'],
        [out('Shows `2560` then `1440`', '2560\n1440'), probe('Unpacks into `w` and `h`', '(w, h)', '(2560, 1440)', 'Unpack with `w, h = screen`.')],
        ['Round brackets for the tuple.', '`w, h = screen` unpacks it.']),
], [('List vs tuple?', 'A tuple uses ( ) and cannot be changed.')])

# ---------------------------------------------------------------- 8
lesson(8, 'Dictionaries: looking things up by name', 18, ['py.dict'], [
    teach('Keys and values', '''
        A **dictionary** stores pairs: a **key** and its **value**. You look values up by key instead of by position.

        ```python
        car = {"model": "RX-7", "hp": 255}
        print(car["hp"])   # 255
        ```

        - Curly braces `{ }`.
        - Each pair is `key: value`, with a colon between them.
        - Commas between pairs.
    '''),
    read('Looking up by key', [
        line('car = {"model": "RX-7", "hp": 255}', 'Two pairs: "model" → "RX-7", "hp" → 255.'),
        line('print(car["model"])', 'Looks up the value for the key "model".', ('What does this show?', ['`model`', '`RX-7`', '`255`'], 1, 'The value stored under "model".')),
        line('print(car["hp"])', 'The value for "hp".', ('What does this show?', ['`hp`', '`255`'], 1, 'The value stored under "hp".')),
    ], output='RX-7\n255'),
    teach('Missing keys', '''
        Asking for a key that isn't there is an error: `car["color"]` gives *KeyError: 'color'*.

        To check first, use `in`. On a dictionary it checks the **keys**:

        ```python
        if "color" in car:
            print(car["color"])
        ```
    '''),
    read('Checking a key', [
        line('car = {"model": "RX-7", "hp": 255}', 'Same dictionary.'),
        line('print("hp" in car)', 'Is "hp" one of the keys?', ('What does this show?', ['`True`', '`False`'], 0, '"hp" is a key.')),
        line('print("color" in car)', 'Is "color" a key?', ('What does this show?', ['`True`', '`False`'], 1, 'There is no "color" key.')),
    ], output='True\nFalse'),
    quiz(
        ('What does `d["a"]` give for `d = {"a": 1, "b": 2}`?', ['`"a"`', '`1`', '`2`'], 1, 'The value stored under key "a".'),
        ('Which symbol separates a key from its value?', ['`=`', '`:`', '`,`'], 1, 'A colon.'),
        ('What happens with `d["z"]` if there is no "z" key?', ['`None`', 'A KeyError', '`False`'], 1, 'Missing keys are an error.'),
    ),
    typealong('Spec sheet', '''
        We'll store a car's specs in a dictionary and look two of them up:

        ```
        Supra
        320
        ```
    ''', ['py.dict', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store a dictionary in `specs` with `"model"` → `"Supra"` and `"hp"` → `320`', 'Name each value by what it means.',
              'Curly braces, `key: value`, comma between pairs.', 'specs = {"model": "Supra", "hp": 320}', '',
              [probe('specs set', 'specs', "{'model': 'Supra', 'hp': 320}", 'Write `specs = {"model": "Supra", "hp": 320}`.')],
              [mistake(r'\{[^}]*"\s*=', 'Inside a dictionary, use `:` between a key and its value, not `=`.')]),
        bwalk('Show the value for `"model"`', '', 'Dictionary name, then the key in square brackets.', 'print(specs["model"])', '', [out('shows Supra', 'Supra')]),
        bwalk('Show the value for `"hp"`', '', 'Same, with the other key.', 'print(specs["hp"])', '', [out('Supra then 320', 'Supra\n320')]),
    ]),
    assignment('Profile', '''
        Store a dictionary in `me` with `"name"` → `"Nathan"` and `"city"` → `"Houston"`. Show the value for `"city"`, then the value for `"name"`.
    ''', ['Shows `Houston` then `Nathan`', 'Stores both pairs in `me`'],
        'me = {"name": "Nathan", "city": "Houston"}\nprint(me["city"])\nprint(me["name"])', ['py.dict', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `Houston` then `Nathan`', 'Houston\nNathan'),
         probe('Stores both pairs in `me`', 'sorted(me.items())', "[('city', 'Houston'), ('name', 'Nathan')]", 'Make `me` hold "name": "Nathan" and "city": "Houston".')],
        ['`{"key": value, ...}`', 'Look up with `me["city"]`.']),
], [('How do you get a value from a dictionary?', '`d["key"]`')])

# ---------------------------------------------------------------- 9
lesson(9, 'Changing and looping over dictionaries', 15, ['py.dict-update'], [
    teach('Adding and changing pairs', '''
        Store a value under a key to add or change a pair:

        ```python
        car["hp"] = 300        # changes hp
        car["color"] = "red"   # adds a new key
        ```

        If the key exists, its value is replaced. If not, a new pair is added.
    '''),
    read('Updating a dictionary', [
        line('car = {"model": "RX-7", "hp": 255}', 'Two pairs.'),
        line('car["hp"] = 300', '"hp" exists, so its value changes to 300.'),
        line('car["color"] = "red"', '"color" is new, so a pair is added.'),
        line('print(car)', 'Shows the whole dictionary.',
             ('What does this show?', ["`{'model': 'RX-7', 'hp': 300, 'color': 'red'}`", "`{'model': 'RX-7', 'hp': 255}`", "`{'color': 'red'}`"], 0, 'One changed, one added.')),
    ], output="{'model': 'RX-7', 'hp': 300, 'color': 'red'}"),
    teach('Looping over keys', '''
        `for key in dictionary:` goes through the **keys**, one per round. Use the key to look up its value:

        ```python
        for part in prices:
            print(part + ": " + str(prices[part]))
        ```
    '''),
    read('Key and value each round', [
        line('stock = {"turbo": 2, "seat": 5}', 'Two pairs.'),
        line('for item in stock:', '`item` is "turbo", then "seat".'),
        line('    print(item + " " + str(stock[item]))', 'Joins the key with its value (turned into text).',
             ('What does the program show?', ['`turbo 2` then `seat 5`', '`2` then `5`', '`turbo` then `seat`'], 0, 'Each round prints the key and its looked-up value.')),
    ], output='turbo 2\nseat 5'),
    quiz(
        ('`d = {"a": 1}` then `d["a"] = 5`. What is `d`?', ["`{'a': 1}`", "`{'a': 5}`", "`{'a': 1, 'a': 5}`"], 1, 'Existing key: value replaced.'),
        ('What does `for k in d:` go through?', ['The values', 'The keys', 'Both as pairs'], 1, 'Keys. Use `d[k]` to get each value.'),
    ),
    typealong('Inventory', '''
        We'll restock an item, add a new one, then print every item and its count:

        ```
        tires: 8
        oil: 6
        wipers: 2
        ```
    ''', ['py.dict-update', 'py.dict', 'py.for-list', 'py.str', 'py.concat', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store `{"tires": 4, "oil": 6}` in `stock`', 'The starting inventory.', 'Curly braces, key: value pairs.', 'stock = {"tires": 4, "oil": 6}', '',
              [probe('stock set', 'stock', "{'tires': 4, 'oil': 6}", 'Write `stock = {"tires": 4, "oil": 6}`.')]),
        bwalk('Change `"tires"` to `8`', 'A restock: the key exists, so its value is replaced.', 'Store under the key.', 'stock["tires"] = 8', '',
              [probe('tires is 8', 'stock["tires"]', '8', 'Write `stock["tires"] = 8`.')]),
        bwalk('Add `"wipers"` with the value `2`', 'A new key adds a new pair.', 'Same pattern with a new key.', 'stock["wipers"] = 2', '',
              [probe('wipers added', 'stock', "{'tires': 8, 'oil': 6, 'wipers': 2}", 'Write `stock["wipers"] = 2`.')]),
        bwalk('Start a `for` loop over `stock`, calling each key `item`', 'One round per item.', '`for item in stock:`', 'for item in stock:', '',
              [pattern('for item in stock:', r'(?m)^for\s+item\s+in\s+stock\s*:\s*$', 'Write `for item in stock:`.')]),
        bwalk('Inside, show the item, `": "`, and its count', 'Join the key, a separator, and the value turned into text.', 'Use `+` and `str(stock[item])`.',
              '    print(item + ": " + str(stock[item]))', '', [out('prints inventory', 'tires: 8\noil: 6\nwipers: 2')],
              [mistake(r'\+\s*stock\[item\]\s*\)', 'The count is a number. Wrap it: `str(stock[item])`.')]),
    ]),
    assignment('Scores', '''
        1. Store `{"Ava": 10, "Sam": 7}` in `scores`.
        2. Change `"Sam"` to `9` and add `"Lee"` with `4`.
        3. Loop over `scores` and show each name and score as `name: score`.
    ''', ['Shows `Ava: 10`, `Sam: 9`, `Lee: 4` on separate lines', 'Uses a `for` loop over `scores`'],
        'scores = {"Ava": 10, "Sam": 7}\nscores["Sam"] = 9\nscores["Lee"] = 4\nfor name in scores:\n    print(name + ": " + str(scores[name]))',
        ['py.dict-update', 'py.dict', 'py.for-list', 'py.str', 'py.concat', 'py.variable', 'py.print', 'py.string'],
        [out('Shows `Ava: 10`, `Sam: 9`, `Lee: 4` on separate lines', 'Ava: 10\nSam: 9\nLee: 4'),
         pattern('Uses a `for` loop over `scores`', r'\bfor\s+\w+\s+in\s+scores\s*:', 'Loop with `for ... in scores:`.')],
        ['Change and add with `scores["key"] = value`.', 'In the loop: `name + ": " + str(scores[name])`.']),
], [('How do you add a key?', '`d["new"] = value`'), ('How do you get the value inside `for k in d`?', '`d[k]`')])

# ---------------------------------------------------------------- 10
lesson(10, 'Sets: no duplicates', 12, ['py.set'], [
    teach('Unique values only', '''
        A **set** holds values with **no duplicates**. Adding something that's already there does nothing.

        ```python
        tags = {"jdm", "rotary", "jdm"}
        print(len(tags))   # 2
        ```

        Sets use curly braces like dictionaries, but with single values, not `key: value` pairs. They have **no order**, so there are no indexes.
    '''),
    read('Duplicates disappear', [
        line('visits = {"Houston", "Austin", "Houston"}', 'Houston is written twice.'),
        line('print(len(visits))', 'How many unique values?', ('What does this show?', ['`2`', '`3`'], 0, 'The duplicate is dropped: 2.')),
        line('print("Austin" in visits)', '`in` works on sets too.', ('What does this show?', ['`True`', '`False`'], 0, 'Austin is in the set.')),
    ], output='2\nTrue'),
    teach('Turning a list into a set', '''
        `set(list)` makes a set from a list, which removes the duplicates. `.add(value)` adds one item.

        ```python
        unique = set([3, 3, 5])   # {3, 5}
        unique.add(7)             # {3, 5, 7}
        ```

        An empty set is `set()`. Plain `{}` makes an empty *dictionary*.
    '''),
    read('Removing duplicates', [
        line('laps = [3, 1, 3, 2, 1]', 'A list with repeats.'),
        line('unique = set(laps)', 'Keeps one of each.'),
        line('unique.add(4)', 'Adds 4.'),
        line('print(len(unique))', 'How many now?', ('What does this show?', ['`4`', '`5`', '`6`'], 0, 'Unique values 1, 2, 3, plus 4: four.')),
    ], output='4'),
    quiz(
        ('What is `len({1, 1, 1})`?', ['`1`', '`3`'], 0, 'Duplicates are removed.'),
        ('How do you make an empty set?', ['`{}`', '`set()`', '`[]`'], 1, '`{}` is an empty dictionary.'),
    ),
    typealong('Unique visitors', '''
        We'll count how many **different** people visited, even though some visited twice:

        ```
        3
        True
        ```
    ''', ['py.set', 'py.list', 'py.len', 'py.in', 'py.variable', 'py.print', 'py.string'], [
        bwalk('Store `"Ava"`, `"Sam"`, `"Ava"`, `"Lee"`, `"Sam"` in a list called `log`', 'The raw visit log, with repeats.', 'A list of five strings.',
              'log = ["Ava", "Sam", "Ava", "Lee", "Sam"]', '', [probe('log set', 'log', "['Ava', 'Sam', 'Ava', 'Lee', 'Sam']", 'Make `log` the five names in order.')], LIST),
        bwalk('Make a set from `log` and store it in `people`', 'A set keeps one of each name.', 'The `set( )` function.', 'people = set(log)', '',
              [probe('people is the unique names', 'sorted(people)', "['Ava', 'Lee', 'Sam']", 'Write `people = set(log)`.')]),
        bwalk('Show how many items `people` has', 'The number of different visitors.', 'The counting function.', 'print(len(people))', '', [out('shows 3', '3')]),
        bwalk('Show whether `"Lee"` is in `people`', '', 'Use `in`.', 'print("Lee" in people)', '', [out('3 then True', '3\nTrue')]),
    ]),
    assignment('Unique numbers', '''
        Store `5`, `2`, `5`, `9`, `2` in a list called `nums`. Make a set from it called `unique`, then add `7` to `unique`. Show how many items `unique` has.
    ''', ['Shows `4`', 'Uses a set'],
        'nums = [5, 2, 5, 9, 2]\nunique = set(nums)\nunique.add(7)\nprint(len(unique))', ['py.set', 'py.list', 'py.len', 'py.variable', 'py.print'],
        [out('Shows `4`', '4'), probe('Uses a set', 'sorted(unique)', '[2, 5, 7, 9]', 'Make `unique` with `set(nums)` and add 7 with `.add(7)`.')],
        ['`set(nums)` removes repeats.', '`.add(7)`, then `len(unique)`.']),
], [('What makes a set special?', 'No duplicates, and no order.')])

# ---------------------------------------------------------------- 11
lesson(11, 'List comprehensions', 15, ['py.comprehension'], [
    teach('A loop in one line', '''
        Building a new list from another is so common that Python has a short form:

        ```python
        doubled = [n * 2 for n in nums]
        ```

        Read it as *"n * 2, for each n in nums"*. It does the same as:

        ```python
        doubled = []
        for n in nums:
            doubled.append(n * 2)
        ```
    '''),
    read('Doubling a list', [
        line('nums = [1, 2, 3]', 'Three numbers.'),
        line('doubled = [n * 2 for n in nums]', 'For each `n`, put `n * 2` in the new list.'),
        line('print(doubled)', '', ('What does this show?', ['`[1, 2, 3]`', '`[2, 4, 6]`', '`6`'], 1, 'Each item doubled.')),
    ], output='[2, 4, 6]'),
    teach('Keeping only some items', '''
        Add `if` at the end to keep only the items that pass a check:

        ```python
        big = [n for n in nums if n > 10]
        ```

        *"n, for each n in nums, but only if n > 10"*.
    '''),
    read('Filtering', [
        line('speeds = [45, 80, 120, 60]', 'Four speeds.'),
        line('fast = [s for s in speeds if s > 70]', 'Keeps only speeds over 70.'),
        line('print(fast)', '', ('What does this show?', ['`[80, 120]`', '`[45, 60]`', '`[120]`'], 0, '80 and 120 are over 70.')),
    ], output='[80, 120]'),
    quiz(
        ('What is `[x + 1 for x in [1, 2]]`?', ['`[1, 2]`', '`[2, 3]`', '`[1, 2, 1]`'], 1, 'Each item plus 1.'),
        ('What is `[x for x in [1, 5, 9] if x > 3]`?', ['`[5, 9]`', '`[1]`', '`[1, 5, 9]`'], 0, 'Only items over 3.'),
    ),
    typealong('Tuning numbers', '''
        We'll add 50 hp of tuning to each car's power figure, then keep only the cars over 300 hp:

        ```
        [305, 370, 250]
        [305, 370]
        ```
    ''', ['py.comprehension', 'py.list', 'py.variable', 'py.math', 'py.compare', 'py.print'], [
        bwalk('Store `255`, `320`, `200` in a list called `hp`', 'Stock power figures.', 'A list of numbers.', 'hp = [255, 320, 200]', '',
              [probe('hp set', 'hp', '[255, 320, 200]', 'Make `hp` the list 255, 320, 200.')], LIST),
        bwalk('Make `tuned`: each value in `hp` plus `50`, using a comprehension', 'One line builds the new list.', '`[expression for name in list]`.',
              'tuned = [h + 50 for h in hp]', '', [probe('tuned set', 'tuned', '[305, 370, 250]', 'Write `tuned = [h + 50 for h in hp]`.')]),
        bwalk('Show `tuned`', '', 'Print it.', 'print(tuned)', '', [out('shows tuned', '[305, 370, 250]')]),
        bwalk('Make `big`: only the values in `tuned` greater than `300`', 'Add an `if` at the end to filter.', '`[t for t in tuned if ...]`.',
              'big = [t for t in tuned if t > 300]', '', [probe('big set', 'big', '[305, 370]', 'Write `big = [t for t in tuned if t > 300]`.')]),
        bwalk('Show `big`', '', 'Print it.', 'print(big)', '', [out('both lists', '[305, 370, 250]\n[305, 370]')]),
    ]),
    assignment('Squares and evens', '''
        Store `1`, `2`, `3`, `4` in a list called `nums`.

        1. Using a comprehension, make `squares`: each number times itself. Show it.
        2. Using a comprehension with `if`, make `big`: only the items in `squares` greater than `5`. Show it.
    ''', ['Shows `[1, 4, 9, 16]` then `[9, 16]`', 'Uses comprehensions'],
        'nums = [1, 2, 3, 4]\nsquares = [n * n for n in nums]\nprint(squares)\nbig = [s for s in squares if s > 5]\nprint(big)',
        ['py.comprehension', 'py.list', 'py.variable', 'py.math', 'py.compare', 'py.print'],
        [out('Shows `[1, 4, 9, 16]` then `[9, 16]`', '[1, 4, 9, 16]\n[9, 16]'),
         pattern('Uses comprehensions', r'\[[^\]]*\bfor\b[^\]]*\bin\b[^\]]*\]', 'Build the lists with comprehensions.')],
        ['`n * n` squares a number.', 'Filter with `if s > 5` at the end.']),
], [('What does `[f(x) for x in xs]` do?', 'Builds a new list with f(x) for each x.')])
