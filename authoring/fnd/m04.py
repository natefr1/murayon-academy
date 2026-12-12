# Foundations Module 4: data representation.
MOD[0] = 'fnd-m04'

CONCEPTS.update({
    'fnd.types': 'data types: int, float, str, bool',
    'fnd.text': 'text as numbers: characters and encodings',
    'fnd.collections': 'lists and dictionaries',
})

lesson(1, 'Types of data', 12, ['fnd.types'], [
    teach('Every value has a type', '''
        | type | example | for |
        |---|---|---|
        | `int` | `42` | whole numbers |
        | `float` | `61.42` | decimals |
        | `str` | `"RX-7"` | text |
        | `bool` | `True` | yes/no |

        `type(x)` tells you the type. Converting: `int("42")`, `float("1.5")`, `str(7)`. Types decide what operations make sense: `"7" + "1"` is `"71"`, not `8`.
    '''),
    sread('Types', [
        line('print(type(42).__name__, type(61.4).__name__, type("hi").__name__)', ''),
        line('print("7" + "1", 7 + 1)', '', ('What prints?', ['`71 8`', '`8 8`'], 0, 'Joining text vs adding numbers.')),
    ], output='int float str\n71 8'),
    teach('Floats are approximate', '''
        Decimals are stored in binary, so some can't be exact: `0.1 + 0.2` is `0.30000000000000004`. Round for display: `round(x, 2)`.
    '''),
    sread('Float surprise', [
        line('print(0.1 + 0.2)', ''),
        line('print(round(0.1 + 0.2, 2))', '', ('What prints second?', ['`0.3`', '`0.30000000000000004`'], 0, '')),
    ], output='0.30000000000000004\n0.3'),
    quiz(
        ('What type is `"42"`?', ['str', 'int'], 0, ''),
        ('How do you turn `"5"` into a number?', ['`int("5")`', '`str(5)`'], 0, ''),
    ),
    typealong('Converting input', '''
        ```
        total laps: 15
        ```
    ''', ['fnd.types'], [
        walk('Text values as they might arrive from a form', '', '', 'a = "7"\nb = "8"', '', [pattern('text', r'a\s*=\s*"7"', 'Store the text values.')]),
        walk('Convert to int before adding', '', '', 'print("total laps:", int(a) + int(b))', '', [out('total', 'total laps: 15')]),
    ]),
    assignment('Price with tax', '''
        Convert `"19.99"` to a float, multiply by 1.0825 (Houston sales tax), and print it rounded to 2 decimals: `21.64`.
    ''', ['Prints `21.64`'],
        'price = float("19.99")\nprint(round(price * 1.0825, 2))', ['fnd.types'],
        [out('Prints `21.64`', '21.64')], ['float(), then round(x, 2).']),
], [('Why does "7" + "1" give "71"?', 'They are strings, so + joins them.')])

lesson(2, 'Text is numbers too', 12, ['fnd.text'], [
    teach('Characters have codes', '''
        Each character is stored as a number. `ord("A")` is 65; `chr(65)` is `"A"`. **Unicode** gives every character in every language a number (`ord("é")` is 233, emoji too), and **UTF-8** stores those numbers as 1-4 bytes.
    '''),
    sread('Codes', [
        line('print(ord("A"), ord("a"), chr(66))', '', ('What prints?', ['`65 97 B`', '`1 1 B`'], 0, '')),
        line('print(len("日本".encode("utf-8")))', 'Japanese characters take 3 bytes each in UTF-8.'),
    ], output='65 97 B\n6'),
    teach('Strings are sequences', '''
        A string is a sequence of characters: `s[0]` is the first, `len(s)` the length, `s.upper()` capitals.
    '''),
    sread('Indexing', [
        line('car = "Mazda"', ''),
        line('print(car[0], car[-1], len(car))', '`-1` is the last character.', ('What prints?', ['`M a 5`', '`M z 5`'], 0, '')),
    ], output='M a 5'),
    quiz(
        ('What does `ord("A")` return?', ['65', '"A"'], 0, ''),
        ('Which index is the first character?', ['0', '1'], 0, ''),
    ),
    typealong('Secret shift', '''
        ```
        IBM
        ```
    ''', ['fnd.text', 'fnd.loops'], [
        walk('Start with the word HAL and an empty result', '', '', 'word = "HAL"\nresult = ""', '', [pattern('word', r'word\s*=\s*"HAL"', 'Store HAL.')]),
        walk('Shift each letter forward by one with ord/chr', '', '', 'for ch in word:\n    result = result + chr(ord(ch) + 1)\nprint(result)', '', [out('shift', 'IBM')]),
    ]),
    assignment('Initials', '''
        For `name = "Nathan Muraya"`, print the first letter of each word: `NM`.
    ''', ['Prints `NM`'],
        'name = "Nathan Muraya"\nfirst, last = name.split()\nprint(first[0] + last[0])', ['fnd.text'],
        [out('Prints `NM`', 'NM')], ['split() breaks at spaces.']),
], [('What is Unicode?', 'A numbering of every character in every writing system.')])

lesson(3, 'Lists and dictionaries', 15, ['fnd.collections'], [
    teach('Groups of values', '''
        A **list** keeps items in order:

        ```python
        laps = [61.8, 60.9, 61.4]
        laps.append(60.5)
        print(laps[0], len(laps))
        ```

        A **dictionary** maps keys to values:

        ```python
        car = {"make": "Mazda", "hp": 255}
        print(car["make"])
        ```
    '''),
    sread('List', [
        line('laps = [61.8, 60.9, 61.4]', ''),
        line('laps.append(60.5)', ''),
        line('print(len(laps), min(laps))', '', ('What prints?', ['`4 60.5`', '`3 60.9`'], 0, '')),
    ], output='4 60.5'),
    teach('Dictionaries', '''
        Look up by key, add by assigning, loop with `.items()`.
    '''),
    sread('Dictionary', [
        line('stock = {"turbo": 2, "brakes": 5}', ''),
        line('stock["clutch"] = 1', ''),
        line('for part, n in stock.items():', ''),
        line('    print(part, n)', '', ('How many lines print?', ['3', '2'], 0, '')),
    ], output='turbo 2\nbrakes 5\nclutch 1'),
    quiz(
        ('How do you add to the end of a list?', ['`.append(x)`', '`.add(x)`'], 0, ''),
        ('How do you read a value from a dict?', ['`d["key"]`', '`d.key()`'], 0, ''),
    ),
    typealong('Garage inventory', '''
        ```
        cars: ['RX-7', 'S13']
        RX-7 hp: 255
        ```
    ''', ['fnd.collections'], [
        walk('Make a list of cars and print it', '', '', 'cars = ["RX-7", "S13"]\nprint("cars:", cars)', '', [out('list', "cars: ['RX-7', 'S13']")]),
        walk('Make a dict of horsepower and print the RX-7\'s', '', '', 'hp = {"RX-7": 255, "S13": 205}\nprint("RX-7 hp:", hp["RX-7"])', '', [out('dict', "cars: ['RX-7', 'S13']\nRX-7 hp: 255")]),
    ]),
    assignment('Total stock', '''
        Sum the values of `{"turbo": 2, "brakes": 5, "clutch": 1}` and print `8`.
    ''', ['Prints `8`'],
        'stock = {"turbo": 2, "brakes": 5, "clutch": 1}\ntotal = 0\nfor n in stock.values():\n    total = total + n\nprint(total)', ['fnd.collections'],
        [out('Prints `8`', '8')], ['Loop over .values().']),
], [('List vs dictionary?', 'A list is ordered by position; a dictionary looks up values by key.')])
