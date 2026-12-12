# Lua Module 3: functions.
MOD[0] = 'lua-m03'

CONCEPTS.update({
    'lua.functions': 'functions and multiple returns',
    'lua.closures': 'closures and upvalues',
    'lua.varargs': 'variadic functions and higher-order functions',
})

lesson(1, 'Functions', 12, ['lua.functions'], [
    teach('Defining functions', '''
        ```lua
        local function area(w, h)
          return w * h
        end
        ```

        Functions can return **several values**: `return min, max`. Missing arguments are `nil`; extra ones are ignored. Functions are values, so you can store them in variables and tables.
    '''),
    sread('Multiple returns', [
        line('local function minmax(t) local lo, hi = t[1], t[1] for _, v in ipairs(t) do if v < lo then lo = v end if v > hi then hi = v end end return lo, hi end', ''),
        line('local lo, hi = minmax({61, 59, 63})', ''),
        line('print(lo, hi)', '', ('What prints?', ['`59\t63`', '`61\t63`'], 0, '')),
    ], output='59\t63'),
    teach('Default arguments', '''
        Lua has no default-argument syntax; use `x = x or default` at the top of the function.
    '''),
    sread('Defaults', [
        line('local function greet(name) name = name or "driver" return "hi " .. name end', ''),
        line('print(greet("Ava"), greet())', '', ('What prints?', ['`hi Ava\thi driver`', 'An error'], 0, '')),
    ], output='hi Ava\thi driver'),
    quiz(
        ('Can a Lua function return two values?', ['Yes', 'No'], 0, ''),
        ('What is a missing argument?', ['nil', '0'], 0, ''),
    ),
    typealong('Power to weight', '''
        ```
        RX-7: 0.19 hp/kg
        ```
    ''', ['lua.functions', 'lua.print'], [
        walk('Write `ratio(hp, kg)` returning hp per kg', '', '', 'local function ratio(hp, kg)\n  return hp / kg\nend', '', [pattern('fn', r'local\s+function\s+ratio\s*\(\s*hp\s*,\s*kg\s*\)', 'Define ratio(hp, kg).')]),
        walk('Print it with two decimals using string.format', '`%.2f` formats a float with 2 decimals.', '', 'print(string.format("RX-7: %.2f hp/kg", ratio(255, 1310)))', '', [out('ratio', 'RX-7: 0.19 hp/kg')]),
    ]),
    assignment('Divide with remainder', '''
        Write `divmod(a, b)` returning `a // b, a % b` and print the results for 17 and 5: `3\t2`.
    ''', ['Prints `3` and `2` separated by a tab'],
        'local function divmod(a, b)\n  return a // b, a % b\nend\nprint(divmod(17, 5))', ['lua.functions'],
        [out('Prints `3` and `2` separated by a tab', '3\t2')], ['print shows both returns.']),
], [('How do you give a parameter a default?', 'x = x or default at the start of the function.')])

lesson(2, 'Closures', 15, ['lua.closures'], [
    teach('Functions that remember', '''
        A function created inside another captures the outer local variables (**upvalues**) and keeps them alive:

        ```lua
        local function counter()
          local n = 0
          return function()
            n = n + 1
            return n
          end
        end
        local next_id = counter()
        print(next_id(), next_id())   -- 1  2
        ```

        Closures give you private state without classes.
    '''),
    sread('Independent counters', [
        line('local function counter() local n = 0 return function() n = n + 1 return n end end', ''),
        line('local a, b = counter(), counter()', ''),
        line('a() a()', ''),
        line('print(a(), b())', '', ('What prints?', ['`3\t1`', '`3\t3`'], 0, 'Each call to counter makes a new n.')),
    ], output='3\t1'),
    teach('Configuring behaviour', '''
        A function that returns a function can bake in settings: `make_multiplier(2)` returns a doubler.
    '''),
    sread('Function factories', [
        line('local function multiplier(k) return function(x) return x * k end end', ''),
        line('local double, triple = multiplier(2), multiplier(3)', ''),
        line('print(double(21), triple(7))', '', ('What prints?', ['`42\t21`', '`21\t21`'], 0, '')),
    ], output='42\t21'),
    quiz(
        ('What is an upvalue?', ['An outer local captured by a closure', 'A global variable'], 0, ''),
        ('Do two closures from separate calls share state?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Lap timer', '''
        ```
        lap 1: 61
        lap 2: 59
        best so far: 59
        ```
    ''', ['lua.closures', 'lua.functions'], [
        walk('Write `make_timer()` returning a function that records a lap time', '', '', 'local function make_timer()\n  local laps, best = 0, math.huge\n  return function(t)\n    laps = laps + 1\n    if t < best then best = t end\n    print("lap " .. laps .. ": " .. t)\n    return best\n  end\nend', '`math.huge` is infinity.', [pattern('timer', r'local\s+function\s+make_timer', 'Define make_timer.')]),
        walk('Record two laps and print the best', '', '', 'local record = make_timer()\nrecord(61)\nprint("best so far: " .. record(59))', '', [out('timer', 'lap 1: 61\nlap 2: 59\nbest so far: 59')]),
    ]),
    assignment('Accumulator', '''
        Write `make_acc()` returning a function that adds its argument to a running total and returns it. Print the results of adding 5 then 10: `5` then `15`.
    ''', ['Prints `5` then `15`'],
        'local function make_acc()\n  local total = 0\n  return function(x)\n    total = total + x\n    return total\n  end\nend\nlocal add = make_acc()\nprint(add(5))\nprint(add(10))', ['lua.closures'],
        [out('Prints `5` then `15`', '5\n15')], ['Keep total in the outer function.']),
], [('What is a closure?', 'A function together with the outer variables it captured.')])

lesson(3, 'Varargs and higher-order functions', 15, ['lua.varargs'], [
    teach('...', '''
        `...` collects any number of arguments:

        ```lua
        local function sum(...)
          local s = 0
          for _, v in ipairs({...}) do s = s + v end
          return s
        end
        ```

        `select("#", ...)` counts them (including nils). `table.pack(...)` stores them with a field `n`; `table.unpack(t)` spreads a table back into arguments.
    '''),
    sread('Variadic sum', [
        line('local function sum(...) local s = 0 for _, v in ipairs({...}) do s = s + v end return s end', ''),
        line('print(sum(1, 2, 3), sum(), select("#", "a", "b"))', '', ('What prints?', ['`6\t0\t2`', '`6\tnil\t2`'], 0, '')),
        line('print(math.max(table.unpack({4, 9, 2})))', ''),
    ], output='6\t0\t2\n9'),
    teach('map and filter', '''
        Functions that take functions let you write loops once: `map(t, f)` applies f to each element, `filter(t, pred)` keeps matches.
    '''),
    sread('map', [
        line('local function map(t, f) local r = {} for i, v in ipairs(t) do r[i] = f(v) end return r end', ''),
        line('local mph = map({100, 200}, function(k) return k * 0.621 end)', ''),
        line('print(string.format("%.1f %.1f", mph[1], mph[2]))', '', ('What prints?', ['`62.1 124.2`', '`100 200`'], 0, '')),
    ], output='62.1 124.2'),
    quiz(
        ('What does `table.unpack({1, 2})` give?', ['Two values: 1, 2', 'A table'], 0, ''),
        ('How do you count varargs including nils?', ['`select("#", ...)`', '`#...`'], 0, ''),
    ),
    typealong('Filter fast laps', '''
        ```
        fast laps: 59, 60
        ```
    ''', ['lua.varargs', 'lua.functions'], [
        walk('Write `filter(t, pred)`', '', '', 'local function filter(t, pred)\n  local r = {}\n  for _, v in ipairs(t) do\n    if pred(v) then r[#r + 1] = v end\n  end\n  return r\nend', '', [pattern('filter', r'local\s+function\s+filter', 'Define filter.')]),
        walk('Keep laps under 61 and print them', '', '', 'local fast = filter({61, 59, 63, 60}, function(t) return t < 61 end)\nprint("fast laps: " .. table.concat(fast, ", "))', '', [out('fast', 'fast laps: 59, 60')]),
    ]),
    assignment('Average of anything', '''
        Write `avg(...)` returning the average of its arguments and print `avg(60, 62, 64)`: `62.0`.
    ''', ['Prints `62.0`'],
        'local function avg(...)\n  local t = {...}\n  local s = 0\n  for _, v in ipairs(t) do s = s + v end\n  return s / #t\nend\nprint(avg(60, 62, 64))', ['lua.varargs'],
        [out('Prints `62.0`', '62.0')], ['{...} makes a table.']),
], [('What does ... mean in a parameter list?', 'Any number of extra arguments.')])
