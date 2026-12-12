# JavaScript Module 6: browser programming (DOM via jsdom so it runs in Node).
MOD[0] = 'js-m06'
JSDOM = ('jsdom',)

CONCEPTS.update({
    'js.dom-select': 'selecting elements: querySelector',
    'js.dom-change': 'changing text, attributes and classes',
    'js.dom-create': 'creating and adding elements',
    'js.events': 'events: addEventListener',
    'js.forms': 'forms and input values',
    'js.storage': 'localStorage',
})

def page(html, extra=''):
    return ('// --- provided: a browser page, simulated with jsdom so it runs here ---\n'
            'const { JSDOM } = require("jsdom");\n'
            f'const dom = new JSDOM(`{html}`, {{ url: "https://garage.local/" }});\n'
            'const document = dom.window.document;\n'
            f'{extra}'
            '// --- your code below ---\n')

GARAGE = page('<h1 id="title">Garage</h1><p class="note">2 cars</p><ul id="cars"><li>RX-7</li><li>S13</li></ul><button id="add">Add</button>')
FORM = page('<form id="lap"><input id="driver" value="Ava"><input id="secs" value="58"><button>Save</button></form><p id="out"></p>')
STORE = page('<p id="theme"></p>', 'const localStorage = dom.window.localStorage;\n')

def dtype(title, goal, uses, steps, start):
    return {'type': 'type', 'title': title, 'goal': d(goal), 'file': 'main.js', 'start': start, 'uses': uses, 'steps': steps}

def dassign(title, prompt, reqs, body, uses, checks, hints, start):
    a = assignment(title, prompt, reqs, start + body, uses, checks, hints)
    a['start'] = start
    return a

# ---------------------------------------------------------------- 1
lesson(1, 'The DOM: finding elements', 15, ['js.dom-select'], [
    teach('Web pages are trees of objects', '''
        In a browser, the page's HTML becomes the **DOM** (Document Object Model): a tree of objects JavaScript can read and change. `document` is the root.

        ```js
        const title = document.querySelector("#title");
        console.log(title.textContent);
        ```

        `querySelector` takes a **CSS selector**: `#id`, `.class`, or a tag name like `li`. It returns the first match.
    '''),
    read('Selecting', [
        line('// page: <h1 id="title">Garage</h1> <ul><li>RX-7</li><li>S13</li></ul>', 'The HTML we are working with (in lessons it is provided at the top of the file).'),
        line('const { JSDOM } = require("jsdom");', 'Simulates a browser page in Node.'),
        line('const document = new JSDOM(`<h1 id="title">Garage</h1><ul><li>RX-7</li><li>S13</li></ul>`).window.document;', ''),
        line('console.log(document.querySelector("#title").textContent);', ''),
        line('console.log(document.querySelectorAll("li").length);', '`querySelectorAll` returns every match.', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='Garage\n2'),
    teach('Many matches', '''
        `querySelectorAll` returns a list you can loop with `for...of`:

        ```js
        for (const li of document.querySelectorAll("li")) {
          console.log(li.textContent);
        }
        ```

        A selector that matches nothing returns `null` (from `querySelector`), so check before using it.
    '''),
    read('Looping matches', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<li>RX-7</li><li>S13</li>`).window.document;', ''),
        line('for (const li of document.querySelectorAll("li")) {', ''),
        line('  console.log(li.textContent);', ''),
        line('}', ''),
        line('console.log(document.querySelector("#nope"));', '', ('What shows last?', ['`null`', 'An error'], 0, '')),
    ], output='RX-7\nS13\nnull'),
    quiz(
        ('Which selector matches `id="cars"`?', ['`.cars`', '`#cars`'], 1, ''),
        ('What does `querySelector` return with no match?', ['`null`', '`[]`'], 0, ''),
    ),
    dtype('Read the garage page', '''
        The page (provided at the top) has a title, a note and a list of cars. Read them:

        ```
        Garage
        2 cars
        RX-7
        S13
        ```
    ''', ['js.dom-select', 'js.for-of', 'js.log'], [
        walk('Log the text of `#title` and of `.note`', '', '', 'console.log(document.querySelector("#title").textContent);\nconsole.log(document.querySelector(".note").textContent);', '',
             [out('title and note', 'Garage\n2 cars')]),
        walk('Log the text of every `#cars li`', '', '', 'for (const li of document.querySelectorAll("#cars li")) {\n  console.log(li.textContent);\n}', '',
             [out('all', 'Garage\n2 cars\nRX-7\nS13')]),
    ], GARAGE),
    dassign('Count the cars', '''
        Using the provided page, log the number of `li` items inside `#cars`, then the text of the button `#add`.
    ''', ['Shows `2` then `Add`'],
        'console.log(document.querySelectorAll("#cars li").length);\nconsole.log(document.querySelector("#add").textContent);',
        ['js.dom-select', 'js.log'], [out('Shows `2` then `Add`', '2\nAdd')], ['`querySelectorAll(...).length`'], GARAGE),
], [('What is the DOM?', 'The page as a tree of objects JavaScript can read and change.')], JSDOM)

# ---------------------------------------------------------------- 2
lesson(2, 'Changing the page', 15, ['js.dom-change'], [
    teach('Text and attributes', '''
        - `el.textContent = "..."` replaces an element's text.
        - `el.setAttribute("href", "/garage")` sets an attribute; `getAttribute` reads one.

        Use `textContent` (not `innerHTML`) for text from users: it can't inject HTML. More on that in the security module.
    '''),
    read('Changing text', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<h1 id="t">Garage</h1>`).window.document;', ''),
        line('const t = document.querySelector("#t");', ''),
        line('t.textContent = "Nathan\'s Garage";', ''),
        line('t.setAttribute("title", "home");', ''),
        line('console.log(t.textContent, t.getAttribute("title"));', '', ('What shows?', ["`Nathan's Garage home`", '`Garage home`'], 0, '')),
    ], output="Nathan's Garage home"),
    teach('Classes control styling', '''
        CSS styles elements by class. `classList` adds and removes classes:

        ```js
        el.classList.add("active");
        el.classList.remove("hidden");
        el.classList.toggle("dark");
        el.classList.contains("active");   // true
        ```
    '''),
    read('classList', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<p id="p" class="hidden">hi</p>`).window.document;', ''),
        line('const p = document.querySelector("#p");', ''),
        line('p.classList.remove("hidden");', ''),
        line('p.classList.add("warning");', ''),
        line('console.log(p.className);', '`className` is all classes as text.', ('What shows?', ['`warning`', '`hidden warning`'], 0, '')),
    ], output='warning'),
    quiz(
        ('Safest way to put user text on the page?', ['`innerHTML`', '`textContent`'], 1, ''),
        ('`classList.toggle("x")` does...', ['Always adds', 'Adds if missing, removes if present'], 1, ''),
    ),
    dtype('Update the header', '''
        ```
        Nathan's Garage
        3 cars
        true
        ```
    ''', ['js.dom-change', 'js.dom-select', 'js.const', 'js.log'], [
        walk('Set `#title` text to `Nathan\'s Garage` and `.note` text to `3 cars`; log both', '', '',
             'const title = document.querySelector("#title");\nconst note = document.querySelector(".note");\ntitle.textContent = "Nathan\'s Garage";\nnote.textContent = "3 cars";\nconsole.log(title.textContent);\nconsole.log(note.textContent);', '',
             [out('text', "Nathan's Garage\n3 cars")]),
        walk('Add class `highlight` to `.note` and log whether it has it', '', '', 'note.classList.add("highlight");\nconsole.log(note.classList.contains("highlight"));', '',
             [out('all', "Nathan's Garage\n3 cars\ntrue")]),
    ], GARAGE),
    dassign('Disable the button', '''
        Using the provided page, set the button `#add`'s text to `Full`, set its attribute `disabled` to `"true"`, add class `muted`, then log its text, `getAttribute("disabled")`, and `className`.
    ''', ['Shows `Full`, `true`, `muted`'],
        'const btn = document.querySelector("#add");\nbtn.textContent = "Full";\nbtn.setAttribute("disabled", "true");\nbtn.classList.add("muted");\nconsole.log(btn.textContent);\nconsole.log(btn.getAttribute("disabled"));\nconsole.log(btn.className);',
        ['js.dom-change', 'js.dom-select', 'js.const', 'js.log'], [out('Shows `Full`, `true`, `muted`', 'Full\ntrue\nmuted')], ['textContent, setAttribute, classList.add.'], GARAGE),
], [('How do you change an element\'s classes?', '`el.classList.add/remove/toggle`')], JSDOM)

# ---------------------------------------------------------------- 3
lesson(3, 'Creating elements', 15, ['js.dom-create'], [
    teach('Building new HTML from code', '''
        ```js
        const li = document.createElement("li");
        li.textContent = "AE86";
        document.querySelector("#cars").append(li);
        ```

        `createElement` makes it, you fill it, `append` puts it on the page (at the end of the parent). `el.remove()` takes an element off.
    '''),
    read('Append', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<ul id="c"><li>RX-7</li></ul>`).window.document;', ''),
        line('const li = document.createElement("li");', ''),
        line('li.textContent = "S13";', ''),
        line('document.querySelector("#c").append(li);', ''),
        line('console.log(document.querySelectorAll("#c li").length);', '', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    teach('Rendering a list from data', '''
        The core pattern of every web app: **data → elements**.

        ```js
        for (const car of cars) {
          const li = document.createElement("li");
          li.textContent = car;
          list.append(li);
        }
        ```

        `list.replaceChildren()` clears it first when re-rendering.
    '''),
    read('Data to elements', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<ul id="c"><li>old</li></ul>`).window.document;', ''),
        line('const list = document.querySelector("#c");', ''),
        line('list.replaceChildren();', 'Empties the list.'),
        line('for (const name of ["Ava", "Sam"]) {', ''),
        line('  const li = document.createElement("li");', ''),
        line('  li.textContent = name;', ''),
        line('  list.append(li);', ''),
        line('}', ''),
        line('console.log(list.textContent);', '', ('What shows?', ['`AvaSam`', '`oldAvaSam`'], 0, '')),
    ], output='AvaSam'),
    quiz(
        ('What does `createElement` do on its own?', ['Adds to the page', 'Makes an element that is not on the page yet'], 1, ''),
        ('How do you empty an element?', ['`el.replaceChildren()`', '`el = ""`'], 0, ''),
    ),
    dtype('Render the garage', '''
        ```
        3
        RX-7,S13,AE86
        ```
    ''', ['js.dom-create', 'js.dom-select', 'js.for-of', 'js.array', 'js.const', 'js.log'], [
        walk('Get `#cars` as `list`; `replaceChildren()`; for each of `["RX-7", "S13", "AE86"]` append an `li` with that text', '', '',
             'const list = document.querySelector("#cars");\nlist.replaceChildren();\nfor (const car of ["RX-7", "S13", "AE86"]) {\n  const li = document.createElement("li");\n  li.textContent = car;\n  list.append(li);\n}', '',
             [probe('rendered', 'list.children.length', '3', 'Render the three items.')]),
        walk('Log the number of `li`s, then their texts joined with commas', '`[...nodeList]` turns it into an array.', '',
             'const items = [...list.querySelectorAll("li")];\nconsole.log(items.length);\nconsole.log(items.map((li) => li.textContent).join(","));', '', [out('rendered', '3\nRX-7,S13,AE86')]),
    ], GARAGE),
    dassign('Add a car', '''
        Using the provided page, append a new `li` with text `GT-R` to `#cars` (keep the existing ones). Log the count, then the last `li`'s text.
    ''', ['Shows `3` then `GT-R`'],
        'const li = document.createElement("li");\nli.textContent = "GT-R";\ndocument.querySelector("#cars").append(li);\nconst items = document.querySelectorAll("#cars li");\nconsole.log(items.length);\nconsole.log(items[items.length - 1].textContent);',
        ['js.dom-create', 'js.dom-select', 'js.const', 'js.log'], [out('Shows `3` then `GT-R`', '3\nGT-R')], ['createElement, textContent, append.'], GARAGE),
], [('Data → page pattern?', 'Clear the container, create an element per item, append.')])

# ---------------------------------------------------------------- 4
lesson(4, 'Events', 15, ['js.events'], [
    teach('Reacting to the user', '''
        Pages respond to **events**: clicks, typing, scrolling. Attach a callback with `addEventListener`:

        ```js
        button.addEventListener("click", () => {
          console.log("clicked");
        });
        ```

        Your function runs every time the event happens. (Here, `button.click()` simulates a click.)
    '''),
    read('A click handler', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<button id="b">Go</button>`).window.document;', ''),
        line('let clicks = 0;', ''),
        line('document.querySelector("#b").addEventListener("click", () => { clicks++; });', ''),
        line('document.querySelector("#b").click();', 'Simulated click.'),
        line('document.querySelector("#b").click();', ''),
        line('console.log(clicks);', '', ('What shows?', ['`2`', '`0`'], 0, '')),
    ], output='2'),
    teach('The event object', '''
        The callback receives an **event** object: `event.target` is the element that was clicked, `event.type` is `"click"`.

        **Delegation**: one listener on a parent handles clicks on all its children, even ones added later, by checking `event.target`.
    '''),
    read('Delegation', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<ul id="u"><li>RX-7</li><li>S13</li></ul>`).window.document;', ''),
        line('document.querySelector("#u").addEventListener("click", (e) => {', 'One listener on the list.'),
        line('  console.log("picked " + e.target.textContent);', ''),
        line('});', ''),
        line('document.querySelectorAll("li")[1].click();', '', ('What shows?', ['`picked S13`', '`picked RX-7`'], 0, '')),
    ], output='picked S13'),
    quiz(
        ('What does `addEventListener` take?', ['An event name and a callback', 'Only a callback'], 0, ''),
        ('What is `event.target`?', ['The listener', 'The element the event happened on'], 1, ''),
    ),
    dtype('Add button', '''
        Clicking **Add** should append a numbered car each time:

        ```
        Car 3
        Car 4
        4
        ```
    ''', ['js.events', 'js.dom-create', 'js.dom-select', 'js.const', 'js.template', 'js.log'], [
        walk('Get `#cars` as `list` and `#add` as `button`', '', '', 'const list = document.querySelector("#cars");\nconst button = document.querySelector("#add");', '',
             [probe('found', 'button.textContent', '"Add"', 'Select both elements.')]),
        walk('On click: append an `li` with `` `Car ${list.children.length + 1}` `` and log its text', '', '',
             'button.addEventListener("click", () => {\n  const li = document.createElement("li");\n  li.textContent = `Car ${list.children.length + 1}`;\n  list.append(li);\n  console.log(li.textContent);\n});', '',
             [pattern('listener', r'addEventListener\(\s*"click"', 'Use `addEventListener("click", ...)`.')]),
        walk('Click the button twice (`button.click()`), then log the number of children', '', '', 'button.click();\nbutton.click();\nconsole.log(list.children.length);', '',
             [out('clicks', 'Car 3\nCar 4\n4')]),
    ], GARAGE),
    dassign('Pick a car', '''
        Using the provided page, add one click listener to `#cars` that logs `` `selected ${e.target.textContent}` ``. Then click the first `li`.
    ''', ['Shows `selected RX-7`', 'Uses one listener on the list'],
        'document.querySelector("#cars").addEventListener("click", (e) => {\n  console.log(`selected ${e.target.textContent}`);\n});\ndocument.querySelector("#cars li").click();',
        ['js.events', 'js.dom-select', 'js.log'],
        [out('Shows `selected RX-7`', 'selected RX-7'), pattern('Uses one listener on the list', r'querySelector\(\s*"#cars"\s*\)\.addEventListener', 'Listen on `#cars` itself.')],
        ['`e.target` is the clicked li.'], GARAGE),
], [('What is event delegation?', 'One listener on a parent handling events from its children.')], JSDOM)

# ---------------------------------------------------------------- 5
lesson(5, 'Forms', 15, ['js.forms'], [
    teach('Reading inputs', '''
        An `<input>`'s current text is `input.value`, always a **string**:

        ```js
        const secs = Number(document.querySelector("#secs").value);
        ```

        Validate it before using it: `Number.isNaN`, empty checks, ranges.
    '''),
    read('Input values', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<input id="a" value="58">`).window.document;', ''),
        line('const input = document.querySelector("#a");', ''),
        line('console.log(typeof input.value, Number(input.value) + 1);', '', ('What shows?', ['`string 59`', '`number 59`'], 0, '')),
    ], output='string 59'),
    teach('Handling submit', '''
        Listen for the form's `submit` event. Call `event.preventDefault()` so the browser doesn't reload the page, then read and validate:

        ```js
        form.addEventListener("submit", (e) => {
          e.preventDefault();
          ...
        });
        ```

        `form.requestSubmit()` simulates pressing the submit button.
    '''),
    read('A submit handler', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<form id="f"><input id="n" value="Sam"></form>`).window.document;', ''),
        line('const form = document.querySelector("#f");', ''),
        line('form.addEventListener("submit", (e) => {', ''),
        line('  e.preventDefault();', 'No page reload.'),
        line('  console.log("hi " + document.querySelector("#n").value);', ''),
        line('});', ''),
        line('form.requestSubmit();', '', ('What shows?', ['`hi Sam`', 'Nothing'], 0, '')),
    ], output='hi Sam'),
    quiz(
        ('What type is `input.value`?', ['number', 'string'], 1, ''),
        ('Why `preventDefault()` on submit?', ['To stop the page reloading', 'To clear the form'], 0, ''),
    ),
    dtype('Lap entry form', '''
        The provided form has inputs `#driver` and `#secs`. On submit, show a message in `#out` (or an error):

        ```
        Saved Ava: 58s
        Seconds must be a number
        ```
    ''', ['js.forms', 'js.events', 'js.dom-change', 'js.dom-select', 'js.convert', 'js.if', 'js.else', 'js.const', 'js.template', 'js.log'], [
        walk('Get `#lap` as `form` and `#out` as `out`', '', '', 'const form = document.querySelector("#lap");\nconst out = document.querySelector("#out");', '',
             [probe('found', 'form.id', '"lap"', 'Select the form and output.')]),
        walk('On submit: prevent default; read driver and Number(secs); if NaN set out text to `Seconds must be a number`, else `` `Saved ${driver}: ${secs}s` ``; log out\'s text', '', '',
             'form.addEventListener("submit", (e) => {\n  e.preventDefault();\n  const driver = document.querySelector("#driver").value;\n  const secs = Number(document.querySelector("#secs").value);\n  if (Number.isNaN(secs)) {\n    out.textContent = "Seconds must be a number";\n  } else {\n    out.textContent = `Saved ${driver}: ${secs}s`;\n  }\n  console.log(out.textContent);\n});', '',
             [pattern('submit', r'addEventListener\(\s*"submit"[\s\S]*preventDefault\(\s*\)', 'Listen for submit and prevent default.')]),
        walk('Submit once; then set `#secs` value to `"fast"` and submit again', '', '', 'form.requestSubmit();\ndocument.querySelector("#secs").value = "fast";\nform.requestSubmit();', '',
             [out('both', 'Saved Ava: 58s\nSeconds must be a number')]),
    ], FORM),
    dassign('Greeting form', '''
        Using the provided form, on submit (prevent default) set `#out` text to `` `Welcome, ${driver}` `` using `#driver`'s value, and log it. Set `#driver` to `"Sam"` and submit.
    ''', ['Shows `Welcome, Sam`'],
        'const form = document.querySelector("#lap");\nconst out = document.querySelector("#out");\nform.addEventListener("submit", (e) => {\n  e.preventDefault();\n  out.textContent = `Welcome, ${document.querySelector("#driver").value}`;\n  console.log(out.textContent);\n});\ndocument.querySelector("#driver").value = "Sam";\nform.requestSubmit();',
        ['js.forms', 'js.events', 'js.dom-change', 'js.dom-select', 'js.const', 'js.template', 'js.log'],
        [out('Shows `Welcome, Sam`', 'Welcome, Sam')], ['Same shape as the lap form.'], FORM),
], [('How do you handle a form in JS?', 'Listen for submit, preventDefault, read .value, validate.')], JSDOM)

# ---------------------------------------------------------------- 6
lesson(6, 'localStorage', 12, ['js.storage'], [
    teach('Remembering between visits', '''
        `localStorage` saves small strings in the browser, kept after the page closes:

        ```js
        localStorage.setItem("theme", "dark");
        localStorage.getItem("theme");   // "dark"
        localStorage.removeItem("theme");
        ```

        Missing keys give `null`. It only stores **strings**, so use JSON for objects.
    '''),
    read('Saving and loading', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const localStorage = new JSDOM("", { url: "https://a.local/" }).window.localStorage;', ''),
        line('localStorage.setItem("laps", JSON.stringify([58, 61]));', 'Objects go in as JSON.'),
        line('const laps = JSON.parse(localStorage.getItem("laps"));', ''),
        line('console.log(laps[1], localStorage.getItem("missing"));', '', ('What shows?', ['`61 null`', '`61 undefined`'], 0, '')),
    ], output='61 null'),
    teach('Defaults when empty', '''
        On a first visit nothing is saved. Fall back with `??`:

        ```js
        const theme = localStorage.getItem("theme") ?? "light";
        ```

        Never store secrets (passwords, tokens) in localStorage: any script on the page can read it.
    '''),
    read('Fallback', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const localStorage = new JSDOM("", { url: "https://a.local/" }).window.localStorage;', ''),
        line('console.log(localStorage.getItem("theme") ?? "light");', '', ('What shows?', ['`light`', '`null`'], 0, '')),
    ], output='light'),
    quiz(
        ('What does localStorage store?', ['Any value', 'Strings only'], 1, ''),
        ('Safe for a login token?', ['Yes', 'No'], 1, ''),
    ),
    dtype('Theme preference', '''
        ```
        light
        dark
        ```
    ''', ['js.storage', 'js.dom-change', 'js.dom-select', 'js.function', 'js.const', 'js.log'], [
        walk('Define `render()` that sets `#theme` text to the saved `"theme"` or `"light"`, then logs it', '', '',
             'function render() {\n  const el = document.querySelector("#theme");\n  el.textContent = localStorage.getItem("theme") ?? "light";\n  console.log(el.textContent);\n}', '',
             [pattern('render', r'getItem\(\s*"theme"\s*\)\s*\?\?\s*"light"', 'Read with a `?? "light"` fallback.')]),
        walk('Call `render()`, save `"dark"` with `setItem`, call `render()` again', '', '', 'render();\nlocalStorage.setItem("theme", "dark");\nrender();', '',
             [out('themes', 'light\ndark')]),
    ], STORE),
    dassign('Units preference', '''
        Using the provided page, define `render()` that sets `#theme` text to the saved `"units"` value or `"metric"` and logs it. Call `render()`, save `"imperial"`, call `render()` again.
    ''', ['Shows `metric` then `imperial`'],
        'function render() {\n  const el = document.querySelector("#theme");\n  el.textContent = localStorage.getItem("units") ?? "metric";\n  console.log(el.textContent);\n}\nrender();\nlocalStorage.setItem("units", "imperial");\nrender();',
        ['js.storage', 'js.dom-change', 'js.dom-select', 'js.function', 'js.const', 'js.log'], [out('Shows `metric` then `imperial`', 'metric\nimperial')], ['Same shape as the theme walkthrough.'], STORE),
], [('How do you store an object in localStorage?', 'JSON.stringify it; JSON.parse when reading.')], JSDOM)
