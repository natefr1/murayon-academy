# Lua Module 4: metatables.
MOD[0] = 'lua-m04'

CONCEPTS.update({
    'lua.metatables': 'metatables and __index',
    'lua.classes': 'classes and methods with :',
    'lua.operators': 'operator metamethods',
})

lesson(1, 'Metatables', 15, ['lua.metatables'], [
    teach('Changing how a table behaves', '''
        A **metatable** attaches special behaviour to a table. The most important field is `__index`: where to look when a key is missing.

        ```lua
        local defaults = {color = "white", hp = 100}
        local car = setmetatable({hp = 255}, {__index = defaults})
        print(car.hp, car.color)   -- 255   white
        ```

        `__index` can also be a function `(t, key)`.
    '''),
    sread('Fallback values', [
        line('local defaults = {color = "white", gears = 5}', ''),
        line('local car = setmetatable({color = "red"}, {__index = defaults})', ''),
        line('print(car.color, car.gears, rawget(car, "gears"))', '`rawget` skips the metatable.', ('What prints?', ['`red\t5\tnil`', '`red\t5\t5`'], 0, '')),
    ], output='red\t5\tnil'),
    teach('__newindex and __tostring', '''
        `__newindex` runs when assigning a **new** key (great for read-only tables or validation). `__tostring` controls what `tostring` and `print` show.
    '''),
    sread('Read-only table', [
        line('local config = setmetatable({}, {__index = {port = 8080}, __newindex = function(t, k) error("config is read-only: " .. k, 2) end})', ''),
        line('print(config.port)', ''),
        line('print(pcall(function() config.port = 1 end))', '`pcall` catches the error.', ('What does pcall return first?', ['`false`', '`true`'], 0, '')),
    ], output='8080\nfalse\tmain.lua:3: config is read-only: port'),
    quiz(
        ('When does `__index` run?', ['When a key is missing', 'On every read'], 0, ''),
        ('What does `rawget` do?', ['Reads without metamethods', 'Reads a global'], 0, ''),
    ),
    typealong('Default settings', '''
        ```
        mode=race limit=7500 traction=on
        ```
    ''', ['lua.metatables', 'lua.dicts'], [
        walk('Create defaults and a settings table that falls back to them', '', '', 'local defaults = {mode = "street", limit = 7500, traction = "on"}\nlocal settings = setmetatable({mode = "race"}, {__index = defaults})', '', [pattern('meta', r'setmetatable\s*\(', 'Use setmetatable.')]),
        walk('Print the three settings', '', '', 'print("mode=" .. settings.mode .. " limit=" .. settings.limit .. " traction=" .. settings.traction)', '', [out('settings', 'mode=race limit=7500 traction=on')]),
    ]),
    assignment('Pretty print', '''
        Give a table `{x = 3, y = 4}` a metatable with `__tostring` returning `(3, 4)` and `print` it.
    ''', ['Prints `(3, 4)`'],
        'local p = setmetatable({x = 3, y = 4}, {\n  __tostring = function(t) return "(" .. t.x .. ", " .. t.y .. ")" end,\n})\nprint(p)', ['lua.metatables'],
        [out('Prints `(3, 4)`', '(3, 4)')], ['print calls tostring.']),
], [('What is a metatable?', 'A table of special fields that change how another table behaves.')])

lesson(2, 'Classes and methods', 15, ['lua.classes'], [
    teach('Prototype-style classes', '''
        ```lua
        local Car = {}
        Car.__index = Car

        function Car.new(name, hp)
          return setmetatable({name = name, hp = hp}, Car)
        end

        function Car:describe()       -- ":" adds a hidden self parameter
          return self.name .. " (" .. self.hp .. " hp)"
        end

        local c = Car.new("RX-7", 255)
        print(c:describe())           -- c:describe() == c.describe(c)
        ```

        Methods live in `Car`; instances find them through `__index`.
    '''),
    sread('A class', [
        line('local Car = {} Car.__index = Car', ''),
        line('function Car.new(name, hp) return setmetatable({name = name, hp = hp}, Car) end', ''),
        line('function Car:tune(extra) self.hp = self.hp + extra end', ''),
        line('local c = Car.new("RX-7", 255) c:tune(45)', ''),
        line('print(c.name, c.hp)', '', ('What prints?', ['`RX-7\t300`', '`RX-7\t255`'], 0, '')),
    ], output='RX-7\t300'),
    teach('Inheritance', '''
        A subclass's metatable points at the parent: `setmetatable(Drift, {__index = Car})`. Lookups climb the chain.
    '''),
    sread('Subclass', [
        line('local Car = {} Car.__index = Car', ''),
        line('function Car:honk() return self.name .. ": beep" end', ''),
        line('local Drift = setmetatable({}, {__index = Car}) Drift.__index = Drift', ''),
        line('function Drift:slide() return self.name .. " slides" end', ''),
        line('local d = setmetatable({name = "S13"}, Drift)', ''),
        line('print(d:slide()) print(d:honk())', '', ('Where is honk found?', ['In Car, through the chain', 'In Drift'], 0, '')),
    ], output='S13 slides\nS13: beep'),
    quiz(
        ('What does `obj:m(x)` mean?', ['`obj.m(obj, x)`', '`obj.m(x)`'], 0, ''),
        ('Why set `Car.__index = Car`?', ['So instances find methods in Car', 'To make Car read-only'], 0, ''),
    ),
    typealong('Fuel tank class', '''
        ```
        tank: 40/50 L
        tank: 50/50 L (overflow 15)
        ```
    ''', ['lua.classes', 'lua.metatables'], [
        walk('Define `Tank` with `new(cap)`', '', '', 'local Tank = {}\nTank.__index = Tank\n\nfunction Tank.new(cap)\n  return setmetatable({cap = cap, level = 0}, Tank)\nend', '', [pattern('class', r'Tank\.__index\s*=\s*Tank', 'Set __index.')]),
        walk('Add `fill(l)` returning overflow and `show()`', '', '', 'function Tank:fill(l)\n  local space = self.cap - self.level\n  local added = math.min(l, space)\n  self.level = self.level + added\n  return l - added\nend\n\nfunction Tank:show(extra)\n  print("tank: " .. self.level .. "/" .. self.cap .. " L" .. (extra or ""))\nend', '', [pattern('methods', r'function\s+Tank:fill', 'Define fill with :.')]),
        walk('Fill 40, then 25', '', '', 'local t = Tank.new(50)\nt:fill(40)\nt:show()\nlocal over = t:fill(25)\nt:show(" (overflow " .. over .. ")")', '', [out('tank', 'tank: 40/50 L\ntank: 50/50 L (overflow 15)')]),
    ]),
    assignment('Counter class', '''
        Write a `Counter` class with `new()`, `inc()` and `get()`. Increment three times and print `3`.
    ''', ['Prints `3`'],
        'local Counter = {}\nCounter.__index = Counter\nfunction Counter.new()\n  return setmetatable({n = 0}, Counter)\nend\nfunction Counter:inc()\n  self.n = self.n + 1\nend\nfunction Counter:get()\n  return self.n\nend\nlocal c = Counter.new()\nc:inc() c:inc() c:inc()\nprint(c:get())', ['lua.classes'],
        [out('Prints `3`', '3')], ['Use : for methods.']),
], [('How does a Lua instance find its methods?', 'Through its metatable\'s __index, which points at the class table.')])

lesson(3, 'Operator metamethods', 12, ['lua.operators'], [
    teach('Custom maths', '''
        | metamethod | operator |
        |---|---|
        | `__add` `__sub` `__mul` | `+ - *` |
        | `__eq` `__lt` `__le` | `== < <=` |
        | `__len` | `#` |
        | `__call` | calling the table like a function |
        | `__concat` | `..` |

        Perfect for vectors in game code.
    '''),
    sread('Vectors', [
        line('local V = {} V.__index = V', ''),
        line('local function vec(x, y) return setmetatable({x = x, y = y}, V) end', ''),
        line('V.__add = function(a, b) return vec(a.x + b.x, a.y + b.y) end', ''),
        line('V.__tostring = function(v) return "(" .. v.x .. ", " .. v.y .. ")" end', ''),
        line('print(tostring(vec(1, 2) + vec(3, 4)))', '', ('What prints?', ['`(4, 6)`', 'An error'], 0, '')),
    ], output='(4, 6)'),
    teach('__call', '''
        `__call` makes a table callable: handy for classes (`Car("RX-7")`) or memoised functions.
    '''),
    sread('Callable class', [
        line('local Car = setmetatable({}, {__call = function(cls, name) return {name = name} end})', ''),
        line('print(Car("FD").name)', '', ('What prints?', ['`FD`', 'An error'], 0, '')),
    ], output='FD'),
    quiz(
        ('Which metamethod handles `a + b`?', ['`__add`', '`__plus`'], 0, ''),
        ('What does `__call` enable?', ['Calling a table like a function', 'Method calls with :'], 0, ''),
    ),
    typealong('Money type', '''
        ```
        $12.50 + $7.75 = $20.25
        true
        ```
    ''', ['lua.operators', 'lua.classes'], [
        walk('Define `Money` storing cents, with `__tostring`', '', '', 'local Money = {}\nMoney.__index = Money\nlocal function money(cents)\n  return setmetatable({cents = cents}, Money)\nend\nMoney.__tostring = function(m)\n  return string.format("$%d.%02d", m.cents // 100, m.cents % 100)\nend', 'Integer cents avoid float rounding errors.', [pattern('money', r'Money\.__tostring', 'Define __tostring.')]),
        walk('Add `__add` and `__lt`, then use them', '', '', 'Money.__add = function(a, b) return money(a.cents + b.cents) end\nMoney.__lt = function(a, b) return a.cents < b.cents end\nlocal a, b = money(1250), money(775)\nprint(tostring(a) .. " + " .. tostring(b) .. " = " .. tostring(a + b))\nprint(b < a)', '', [out('money', '$12.50 + $7.75 = $20.25\ntrue')]),
    ]),
    assignment('Vector length', '''
        Give a vector metatable a `__len` returning the integer length `math.floor(math.sqrt(x*x + y*y))` and print `#vec(3, 4)`: `5`.
    ''', ['Prints `5`'],
        'local V = {}\nV.__index = V\nV.__len = function(v) return math.floor(math.sqrt(v.x * v.x + v.y * v.y)) end\nlocal function vec(x, y) return setmetatable({x = x, y = y}, V) end\nprint(#vec(3, 4))', ['lua.operators'],
        [out('Prints `5`', '5')], ['__len runs for #.']),
], [('How do you overload + for a table?', 'Set __add in its metatable.')])
