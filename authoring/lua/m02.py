# Lua Module 2: tables.
MOD[0] = 'lua-m02'

CONCEPTS.update({
    'lua.arrays': 'tables as arrays and ipairs',
    'lua.dicts': 'tables as dictionaries and pairs',
    'lua.nested': 'nested tables and table library',
})

lesson(1, 'Tables as arrays', 12, ['lua.arrays'], [
    teach('One data structure for everything', '''
        Lua has a single compound type: the **table**.

        ```lua
        local laps = {61.8, 60.9, 61.4}
        print(laps[1])       -- arrays start at 1!
        print(#laps)         -- length
        laps[#laps + 1] = 60.5   -- append
        table.insert(laps, 60.2) -- also append
        ```

        `for i, v in ipairs(t) do` walks an array in order.
    '''),
    sread('Arrays', [
        line('local cars = {"RX-7", "S13", "AE86"}', ''),
        line('print(cars[1], #cars)', '', ('What prints?', ['`RX-7\t3`', '`S13\t3`'], 0, 'Index 1 is the first element.')),
        line('for i, c in ipairs(cars) do print(i, c) end', ''),
    ], output='RX-7\t3\n1\tRX-7\n2\tS13\n3\tAE86'),
    teach('Removing', '''
        `table.remove(t)` pops the last item; `table.remove(t, 1)` removes the first and shifts the rest down. `table.concat(t, ", ")` joins strings.
    '''),
    sread('remove and concat', [
        line('local q = {"a", "b", "c"}', ''),
        line('local first = table.remove(q, 1)', ''),
        line('print(first, table.concat(q, ","))', '', ('What prints?', ['`a\tb,c`', '`c\ta,b`'], 0, '')),
    ], output='a\tb,c'),
    quiz(
        ('What index is the first element?', ['1', '0'], 0, ''),
        ('How do you get the length of an array table?', ['`#t`', '`t.length`'], 0, ''),
    ),
    typealong('Lap list', '''
        ```
        laps: 61, 59, 63
        best: 59
        ```
    ''', ['lua.arrays', 'lua.control'], [
        walk('Build the list and print it with table.concat', '', '', 'local laps = {61, 59, 63}\nprint("laps: " .. table.concat(laps, ", "))', '', [out('list', 'laps: 61, 59, 63')]),
        walk('Find the best lap with ipairs', '', '', 'local best = laps[1]\nfor _, t in ipairs(laps) do\n  if t < best then best = t end\nend\nprint("best: " .. best)', '`_` is the conventional name for an unused variable.', [out('best', 'laps: 61, 59, 63\nbest: 59')]),
    ]),
    assignment('Sum an array', '''
        Sum `{4, 8, 15, 16, 23, 42}` with ipairs and print `108`.
    ''', ['Prints `108`'],
        'local t = {4, 8, 15, 16, 23, 42}\nlocal s = 0\nfor _, v in ipairs(t) do\n  s = s + v\nend\nprint(s)', ['lua.arrays'],
        [out('Prints `108`', '108')], ['Accumulate in a local.']),
], [('Where do Lua arrays start?', 'At index 1.')])

lesson(2, 'Tables as dictionaries', 12, ['lua.dicts'], [
    teach('Keys and values', '''
        ```lua
        local car = {make = "Mazda", model = "RX-7", hp = 200}
        print(car.model)       -- same as car["model"]
        car.hp = 255           -- update
        car.color = "red"      -- add
        car.color = nil        -- remove
        ```

        `for k, v in pairs(t) do` visits every key, in **no particular order**. Sort the keys when order matters.
    '''),
    sread('Record', [
        line('local car = {make = "Mazda", model = "RX-7", hp = 200}', ''),
        line('car.hp = car.hp + 55', ''),
        line('print(car.make .. " " .. car.model .. ": " .. car.hp .. " hp")', '', ('What prints?', ['`Mazda RX-7: 255 hp`', '`Mazda RX-7: 200 hp`'], 0, '')),
        line('print(car.turbo)', 'Missing keys give nil.'),
    ], output='Mazda RX-7: 255 hp\nnil'),
    teach('Sorted keys', '''
        Collect keys into an array, `table.sort` it, then loop. This gives stable output for reports and tests.
    '''),
    sread('Sorted report', [
        line('local stock = {turbo = 2, brakes = 5, clutch = 1}', ''),
        line('local keys = {} for k in pairs(stock) do keys[#keys + 1] = k end', ''),
        line('table.sort(keys)', ''),
        line('for _, k in ipairs(keys) do print(k, stock[k]) end', '', ('What prints first?', ['`brakes\t5`', '`turbo\t2`'], 0, 'Alphabetical.')),
    ], output='brakes\t5\nclutch\t1\nturbo\t2'),
    quiz(
        ('Is `pairs` order guaranteed?', ['No', 'Yes, insertion order'], 0, ''),
        ('How do you delete a key?', ['Set it to nil', 'table.delete(t, k)'], 0, ''),
    ),
    typealong('Word count', '''
        ```
        rotor 2
        seal 1
        ```
    ''', ['lua.dicts', 'lua.arrays'], [
        walk('Count words in a list into a dictionary', '', '', 'local words = {"rotor", "seal", "rotor"}\nlocal count = {}\nfor _, w in ipairs(words) do\n  count[w] = (count[w] or 0) + 1\nend', '`(count[w] or 0)` starts missing keys at zero.', [pattern('count', r'count\[w\]\s*=\s*\(count\[w\]\s+or\s+0\)\s*\+\s*1', 'Count with or 0.')]),
        walk('Print the counts in sorted key order', '', '', 'local keys = {}\nfor k in pairs(count) do keys[#keys + 1] = k end\ntable.sort(keys)\nfor _, k in ipairs(keys) do print(k, count[k]) end', '', [out('words', 'rotor\t2\nseal\t1')]),
    ]),
    assignment('Price lookup', '''
        Build `prices = {intake = 249, exhaust = 899}` and print `total 1148`.
    ''', ['Prints `total 1148`'],
        'local prices = {intake = 249, exhaust = 899}\nlocal total = 0\nfor _, p in pairs(prices) do\n  total = total + p\nend\nprint("total " .. total)', ['lua.dicts'],
        [out('Prints `total 1148`', 'total 1148')], ['pairs visits every value.']),
], [('pairs vs ipairs?', 'pairs visits all keys (any order); ipairs walks 1..n in order.')])

lesson(3, 'Nested tables', 12, ['lua.nested'], [
    teach('Structures of structures', '''
        Tables hold tables, giving you records, lists of records and trees:

        ```lua
        local garage = {
          {name = "RX-7", hp = 255},
          {name = "S13", hp = 205},
        }
        print(garage[2].name)
        ```

        `table.sort(t, function(a, b) return a.hp > b.hp end)` sorts with a custom rule.
    '''),
    sread('Sort records', [
        line('local cars = {{name = "S13", hp = 205}, {name = "RX-7", hp = 255}, {name = "AE86", hp = 130}}', ''),
        line('table.sort(cars, function(a, b) return a.hp > b.hp end)', ''),
        line('for i, c in ipairs(cars) do print(i, c.name) end', '', ('Who is first?', ['`RX-7`', '`S13`'], 0, '')),
    ], output='1\tRX-7\n2\tS13\n3\tAE86'),
    teach('References', '''
        Tables are passed by **reference**: `local b = a` gives two names for one table. Copy explicitly when you need independence.
    '''),
    sread('Shared reference', [
        line('local a = {hp = 200}', ''),
        line('local b = a', ''),
        line('b.hp = 300', ''),
        line('print(a.hp)', '', ('What prints?', ['`300`', '`200`'], 0, '')),
    ], output='300'),
    quiz(
        ('After `b = a` with tables, changing b.x changes a.x?', ['Yes', 'No'], 0, ''),
        ('How do you sort by a field?', ['Pass a comparison function to table.sort', 'table.sortby'], 0, ''),
    ),
    typealong('Team standings', '''
        ```
        1. Ava 43 pts
        2. Sam 38 pts
        3. Leo 25 pts
        ```
    ''', ['lua.nested', 'lua.arrays'], [
        walk('Create a list of drivers with points', '', '', 'local drivers = {\n  {name = "Sam", pts = 38},\n  {name = "Leo", pts = 25},\n  {name = "Ava", pts = 43},\n}', '', [pattern('list', r'local\s+drivers\s*=\s*\{', 'Create the list.')]),
        walk('Sort by points descending and print', '', '', 'table.sort(drivers, function(a, b) return a.pts > b.pts end)\nfor i, d in ipairs(drivers) do\n  print(i .. ". " .. d.name .. " " .. d.pts .. " pts")\nend', '', [out('standings', '1. Ava 43 pts\n2. Sam 38 pts\n3. Leo 25 pts')]),
    ]),
    assignment('Copy a record', '''
        Write `copy(t)` making a shallow copy, change the copy's `hp` to 300, and print both: `200 300`.
    ''', ['Prints `200 300`'],
        'local function copy(t)\n  local c = {}\n  for k, v in pairs(t) do c[k] = v end\n  return c\nend\nlocal a = {hp = 200}\nlocal b = copy(a)\nb.hp = 300\nprint(a.hp .. " " .. b.hp)', ['lua.nested'],
        [out('Prints `200 300`', '200 300')], ['Copy each key with pairs.']),
], [('Are Lua tables copied on assignment?', 'No, both names refer to the same table.')])
