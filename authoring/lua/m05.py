# Lua Module 5: modules.
MOD[0] = 'lua-m05'

CONCEPTS.update({
    'lua.modules': 'modules with require and return tables',
    'lua.stdlib': 'the string library and patterns',
    'lua.errors': 'errors with error, pcall and assert',
})

lesson(1, 'Modules and require', 12, ['lua.modules'], [
    teach('One file, one table', '''
        A Lua module is a file that **returns a table**:

        ```lua
        -- physics.lua
        local M = {}
        function M.speed(d, t) return d / t end
        return M
        ```

        ```lua
        local physics = require("physics")
        print(physics.speed(100, 4))
        ```

        `require` runs the file once and caches the result in `package.loaded`. Lessons stay in one file, so we register modules with `package.preload`, which works exactly the same way.
    '''),
    sread('A preloaded module', [
        line('package.preload["units"] = function() local M = {} function M.kmh(mph) return mph * 1.609 end return M end', 'What units.lua would contain.'),
        line('local units = require("units")', ''),
        line('print(string.format("%.0f km/h", units.kmh(100)))', '', ('What prints?', ['`161 km/h`', '`100 km/h`'], 0, '')),
        line('print(require("units") == units)', 'Cached: the same table.'),
    ], output='161 km/h\ntrue'),
    teach('Private by default', '''
        Locals in a module file are private. Only what you put in the returned table is public: that's encapsulation without classes.
    '''),
    sread('Private helper', [
        line('package.preload["fmt"] = function() local function pad(s) return "[" .. s .. "]" end return {label = function(s) return pad(s:upper()) end} end', ''),
        line('local fmt = require("fmt")', ''),
        line('print(fmt.label("rx7"), fmt.pad)', '', ('What prints?', ['`[RX7]\tnil`', 'An error'], 0, '')),
    ], output='[RX7]\tnil'),
    quiz(
        ('What does a module file return?', ['A table of its public functions', 'Nothing'], 0, ''),
        ('Does require load a module twice?', ['No, it caches it', 'Yes'], 0, ''),
    ),
    typealong('Gearbox module', '''
        ```
        gear 3 ratio 1.33
        ```
    ''', ['lua.modules', 'lua.functions'], [
        walk('Register a `gearbox` module with a private ratio table and a `ratio(g)` function', '', '', 'package.preload["gearbox"] = function()\n  local ratios = {3.48, 2.01, 1.33, 1.00, 0.76}\n  local M = {}\n  function M.ratio(g)\n    return ratios[g]\n  end\n  return M\nend', '', [pattern('preload', r'package\.preload\["gearbox"\]', 'Register gearbox.')]),
        walk('Require it and print gear 3', '', '', 'local gearbox = require("gearbox")\nprint(string.format("gear 3 ratio %.2f", gearbox.ratio(3)))', '', [out('gear', 'gear 3 ratio 1.33')]),
    ]),
    assignment('Math helpers', '''
        Register a module `mathx` with `clamp(v, lo, hi)`, require it, and print `clamp(120, 0, 100)`: `100`.
    ''', ['Prints `100`'],
        'package.preload["mathx"] = function()\n  local M = {}\n  function M.clamp(v, lo, hi)\n    return math.max(lo, math.min(hi, v))\n  end\n  return M\nend\nlocal mathx = require("mathx")\nprint(mathx.clamp(120, 0, 100))', ['lua.modules'],
        [out('Prints `100`', '100')], ['max(lo, min(hi, v)).']),
], [('How does a Lua module expose functions?', 'By returning a table that contains them.')])

lesson(2, 'Strings and patterns', 15, ['lua.stdlib'], [
    teach('Lua patterns', '''
        Lua has its own lightweight patterns (not full regex):

        | pattern | matches |
        |---|---|
        | `%d` | digit |
        | `%a` | letter |
        | `%s` | space |
        | `%w` | letter or digit |
        | `+ * - ?` | repetition |
        | `( )` | capture |

        `s:match(p)` returns captures, `s:gmatch(p)` iterates, `s:gsub(p, r)` replaces, `s:find(p)` gives positions. `%` escapes special characters (`%.`).
    '''),
    sread('Parsing a line', [
        line('local line = "lap 3 61.42"', ''),
        line('local n, t = line:match("lap (%d+) ([%d%.]+)")', ''),
        line('print(tonumber(n) + 1, tonumber(t))', '', ('What prints?', ['`4\t61.42`', '`lap 3\t61.42`'], 0, '')),
    ], output='4\t61.42'),
    teach('gmatch and gsub', '''
        `for w in s:gmatch("%a+") do` loops over words. `s:gsub("%s+", " ")` collapses whitespace and also returns the number of replacements.
    '''),
    sread('Iterate and replace', [
        line('local count = 0 for _ in ("turbo intake exhaust"):gmatch("%a+") do count = count + 1 end', ''),
        line('print(count, (("a  b   c"):gsub("%s+", "-")))', 'Extra parentheses keep only the first return.', ('What prints?', ['`3\ta-b-c`', '`3\ta  b   c`'], 0, '')),
    ], output='3\ta-b-c'),
    quiz(
        ('What does `%d+` match?', ['One or more digits', 'The letter d'], 0, ''),
        ('How do you match a literal dot?', ['`%.`', '`\\.`'], 0, ''),
    ),
    typealong('Telemetry parser', '''
        ```
        rpm=7200 boost=14.5
        ```
    ''', ['lua.stdlib', 'lua.dicts'], [
        walk('Parse `key=value` pairs from a line into a table with gmatch', '', '', 'local raw = "rpm=7200;boost=14.5"\nlocal data = {}\nfor k, v in raw:gmatch("(%a+)=([%d%.]+)") do\n  data[k] = tonumber(v)\nend', '', [pattern('gmatch', r':gmatch\(', 'Use gmatch.')]),
        walk('Print rpm and boost', '', '', 'print("rpm=" .. data.rpm .. " boost=" .. data.boost)', '', [out('parse', 'rpm=7200 boost=14.5')]),
    ]),
    assignment('Extract a year', '''
        From `"1989 Mazda RX-7"`, print the 4-digit year plus 1 using `match("%d%d%d%d")` and tonumber: `1990`.
    ''', ['Prints `1990`'],
        'local s = "1989 Mazda RX-7"\nprint(tonumber(s:match("%d%d%d%d")) + 1)', ['lua.stdlib'],
        [out('Prints `1990`', '1990')], ['match returns the text; tonumber converts.']),
], [('Are Lua patterns full regex?', 'No: a simpler syntax with % classes and no alternation.')])

lesson(3, 'Errors', 12, ['lua.errors'], [
    teach('error, pcall, assert', '''
        - `error("message")` raises an error.
        - `pcall(f, ...)` calls f safely and returns `true, results...` or `false, message`.
        - `assert(v, msg)` raises msg if v is false or nil, otherwise returns v.

        Libraries often return `nil, "reason"` instead of raising: check with `local x, err = f()`.
    '''),
    sread('pcall', [
        line('local function div(a, b) if b == 0 then error("divide by zero", 0) end return a / b end', 'Level 0 means no file:line prefix.'),
        line('print(pcall(div, 10, 4))', ''),
        line('print(pcall(div, 1, 0))', '', ('What prints?', ['`false\tdivide by zero`', 'A crash'], 0, '')),
    ], output='true\t2.5\nfalse\tdivide by zero'),
    teach('nil, err', '''
        `tonumber("abc")` returns nil instead of raising. Many APIs (like `io.open`) return `nil, err`, so pair them with `assert` or an `if`.
    '''),
    sread('Returning errors', [
        line('local function parse_gear(s) local g = tonumber(s) if not g then return nil, "not a number: " .. s end return g end', ''),
        line('local g, err = parse_gear("x")', ''),
        line('print(g, err)', '', ('What prints?', ['`nil\tnot a number: x`', '`x\tnil`'], 0, '')),
    ], output='nil\tnot a number: x'),
    quiz(
        ('What does pcall return on success?', ['true and the results', 'Only the results'], 0, ''),
        ('When does assert raise?', ['When its first argument is false or nil', 'Always'], 0, ''),
    ),
    typealong('Safe config load', '''
        ```
        loaded port 8080
        error: missing port
        ```
    ''', ['lua.errors', 'lua.functions'], [
        walk('Write `load_config(t)` that raises if `port` is missing', '', '', 'local function load_config(t)\n  if not t.port then error("missing port", 0) end\n  return t.port\nend', '', [pattern('err', r'error\("missing port"', 'Raise an error.')]),
        walk('Call it safely twice with pcall', '', '', 'for _, cfg in ipairs({{port = 8080}, {}}) do\n  local ok, res = pcall(load_config, cfg)\n  if ok then print("loaded port " .. res) else print("error: " .. res) end\nend', '', [out('cfg', 'loaded port 8080\nerror: missing port')]),
    ]),
    assignment('Checked number', '''
        Write `num(s)` that returns `assert(tonumber(s), "bad number")`. Print `num("42") + 1` and the message from `pcall(num, "x")`: `43` then `false` and an error containing `bad number`. Print just `select(2, pcall(num, "x")):match("bad number")`.
    ''', ['Prints `43` then `bad number`'],
        'local function num(s)\n  return assert(tonumber(s), "bad number")\nend\nprint(num("42") + 1)\nprint(select(2, pcall(num, "x")):match("bad number"))', ['lua.errors'],
        [out('Prints `43` then `bad number`', '43\nbad number')], ['select(2, ...) takes the second return.']),
], [('pcall vs nil, err?', 'pcall catches raised errors; nil, err is a return convention for expected failures.')])
