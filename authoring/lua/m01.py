# Lua Module 1: fundamentals.
MOD[0] = 'lua-m01'

CONCEPTS.update({
    'lua.print': 'print, comments and strings',
    'lua.vars': 'local variables, numbers and nil',
    'lua.control': 'if, for and while',
})

lesson(1, 'Hello, Lua', 10, ['lua.print'], [
    teach('A tiny language that runs everywhere', '''
        Lua is small, fast and embeddable: Roblox (Luau), World of Warcraft addons, Neovim, LÖVE games and countless engines use it for scripting.

        ```lua
        -- a comment
        print("Hello")
        print("lap", 3)        -- several values, separated by tabs
        print("lap " .. 3)     -- .. joins strings
        ```
    '''),
    sread('First script', [
        line('-- my first Lua script', 'Comments start with `--`.'),
        line('print("Hello from Lua")', ''),
        line('print("lap " .. 3 .. " of " .. 10)', '`..` concatenates; numbers convert to text.', ('What prints?', ['`lap 3 of 10`', '`lap 3of 10`'], 0, '')),
    ], output='Hello from Lua\nlap 3 of 10'),
    teach('Strings', '''
        Single or double quotes both work. `#s` is a string's length. `[[ ... ]]` is a multi-line string. `string.upper(s)` or `s:upper()` uppercases.
    '''),
    sread('String basics', [
        line('local name = "spintech"', ''),
        line('print(#name, name:upper())', '', ('What prints?', ['`8\tSPINTECH`', '`8 spintech`'], 0, 'print separates values with a tab.')),
    ], output='8\tSPINTECH'),
    quiz(
        ('How do you join strings in Lua?', ['`..`', '`+`'], 0, ''),
        ('How does a comment start?', ['`--`', '`//`'], 0, ''),
    ),
    typealong('Garage sign', '''
        ```
        TRINITY MOTORSPORT
        open 9 to 5
        ```
    ''', ['lua.print'], [
        walk('Print the name in capitals using :upper()', '', '', 'print(("Trinity Motorsport"):upper())', 'Parentheses let you call a method on a literal.', [out('name', 'TRINITY MOTORSPORT')]),
        walk('Print the hours with ..', '', '', 'print("open " .. 9 .. " to " .. 5)', '', [out('hours', 'TRINITY MOTORSPORT\nopen 9 to 5')]),
    ]),
    assignment('Length check', '''
        Print `RX-7 has 4 characters` using `#`.
    ''', ['Prints `RX-7 has 4 characters`'],
        'local car = "RX-7"\nprint(car .. " has " .. #car .. " characters")', ['lua.print'],
        [out('Prints `RX-7 has 4 characters`', 'RX-7 has 4 characters')], ['#car is the length.']),
], [('What does # do to a string?', 'Gives its length.')])

lesson(2, 'Variables and numbers', 12, ['lua.vars'], [
    teach('local by default', '''
        ```lua
        local laps = 3        -- integer
        local best = 61.42    -- float
        local done = false
        local nothing = nil   -- "no value"
        ```

        Always write `local`: without it a variable is **global**, a classic source of bugs. Maths: `+ - * /` (always float), `//` floor division, `%` remainder, `^` power. `type(x)` names the type.
    '''),
    sread('Numbers', [
        line('local a, b = 7, 2', 'Multiple assignment.'),
        line('print(a / b, a // b, a % b)', '', ('What prints?', ['`3.5\t3\t1`', '`3\t3\t1`'], 0, '`/` always gives a float.')),
        line('print(2 ^ 10, type(a), type(nil))', ''),
    ], output='3.5\t3\t1\n1024.0\tnumber\tnil'),
    teach('nil and truthiness', '''
        Only `nil` and `false` are false. `0` and `""` are **true**. `x or default` picks a default when x is nil.
    '''),
    sread('Defaults with or', [
        line('local tune = nil', ''),
        line('print(tune or "stock")', '', ('What prints?', ['`stock`', '`nil`'], 0, '')),
        line('print(0 and "zero is true")', '`and` returns the second value when the first is true.'),
    ], output='stock\nzero is true'),
    quiz(
        ('What is `7 // 2`?', ['3', '3.5'], 0, ''),
        ('Is `0` true in Lua?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Fuel math', '''
        ```
        used 18 L, left 32 L (64%)
        ```
    ''', ['lua.vars', 'lua.print'], [
        walk('Declare tank and used as locals', '', '', 'local tank, used = 50, 18', '', [pattern('locals', r'local\s+tank\s*,\s*used', 'Declare both.')]),
        walk('Print usage with a percentage using //', '', '', 'local left = tank - used\nprint("used " .. used .. " L, left " .. left .. " L (" .. left * 100 // tank .. "%)")', '', [out('fuel', 'used 18 L, left 32 L (64%)')]),
    ]),
    assignment('Default driver', '''
        With `local driver = nil`, print `driver: guest` using `or`.
    ''', ['Prints `driver: guest`'],
        'local driver = nil\nprint("driver: " .. (driver or "guest"))', ['lua.vars'],
        [out('Prints `driver: guest`', 'driver: guest')], ['Wrap the or in parentheses.']),
], [('Which values are false in Lua?', 'Only nil and false.')])

lesson(3, 'Control flow', 15, ['lua.control'], [
    teach('if, for, while', '''
        ```lua
        if rpm > 7000 then
          print("shift")
        elseif rpm < 1000 then
          print("stall")
        else
          print("ok")
        end

        for i = 1, 3 do print(i) end          -- 1, 2, 3
        for i = 10, 0, -5 do print(i) end      -- 10, 5, 0
        while n > 0 do n = n - 1 end
        ```

        "Not equal" is `~=`. Logic uses the words `and`, `or`, `not`.
    '''),
    sread('Loops', [
        line('for i = 1, 3 do print("lap " .. i) end', ''),
        line('local n = 3', ''),
        line('while n > 0 do io.write(n, " ") n = n - 1 end print()', '`io.write` prints without a newline.', ('What prints last?', ['`3 2 1 `', '`1 2 3`'], 0, '')),
    ], output='lap 1\nlap 2\nlap 3\n3 2 1 '),
    teach('repeat and break', '''
        `repeat ... until cond` runs at least once. `break` leaves a loop. Lua has no `continue`; use `goto continue` with a `::continue::` label, or an `if`.
    '''),
    sread('repeat', [
        line('local tries = 0', ''),
        line('repeat tries = tries + 1 until tries >= 3', ''),
        line('print("tries", tries, 5 ~= 3)', '', ('What prints?', ['`tries\t3\ttrue`', '`tries\t2\tfalse`'], 0, '')),
    ], output='tries\t3\ttrue'),
    quiz(
        ('How does Lua write "not equal"?', ['`~=`', '`!=`'], 0, ''),
        ('What closes an if block?', ['`end`', '`}`'], 0, ''),
    ),
    typealong('Shift light', '''
        ```
        3000 ok
        6500 ok
        7600 SHIFT
        ```
    ''', ['lua.control', 'lua.vars'], [
        walk('Loop rpm from 3000 to 7600 in steps of 3500... use a list via three values in a numeric for: 3000, 6500, then handle 7600', 'Numeric for steps evenly: 3000, 6500 with step 3500.', '', 'for rpm = 3000, 6500, 3500 do\n  print(rpm .. " ok")\nend', '', [out('ok', '3000 ok\n6500 ok')]),
        walk('Check 7600 with an if', '', '', 'local rpm = 7600\nif rpm > 7000 then\n  print(rpm .. " SHIFT")\nelse\n  print(rpm .. " ok")\nend', '', [out('shift', '3000 ok\n6500 ok\n7600 SHIFT')]),
    ]),
    assignment('Countdown', '''
        Print 5, 4, 3, 2, 1 on separate lines and then `go!`, using a numeric for with step -1.
    ''', ['Prints 5 down to 1, then `go!`'],
        'for i = 5, 1, -1 do\n  print(i)\nend\nprint("go!")', ['lua.control'],
        [out('Prints 5 down to 1, then `go!`', '5\n4\n3\n2\n1\ngo!')], ['for i = 5, 1, -1 do.']),
], [('How do you count down in a Lua for loop?', 'for i = start, stop, -1 do ... end')])
