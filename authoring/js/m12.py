# JavaScript Module 12: React (createElement form of JSX, rendered on a jsdom page).
MOD[0] = 'js-m12'
REACT = ('jsdom', 'react', 'react-dom')

CONCEPTS.update({
    'js.react-element': 'React elements and components',
    'js.react-props': 'props and lists with keys',
    'js.react-state': 'useState',
    'js.react-effect': 'useEffect',
    'js.react-reducer': 'useReducer and custom hooks',
})

RSTART = ('// --- provided: React on a simulated page (JSX compiles to h(...) calls) ---\n'
          'const { JSDOM } = require("jsdom");\n'
          'const dom = new JSDOM(`<div id="root"></div>`);\n'
          'global.window = dom.window;\n'
          'global.document = dom.window.document;\n'
          'const React = require("react");\n'
          'const { createRoot } = require("react-dom/client");\n'
          'const { flushSync } = require("react-dom");\n'
          'const h = React.createElement;\n'
          'const root = createRoot(document.getElementById("root"));\n'
          'const show = (el) => flushSync(() => root.render(el));\n'
          'const act = (fn) => flushSync(fn);\n'
          '// --- your code below ---\n')
RREAD = [line('const { renderToStaticMarkup } = require("react-dom/server");', 'Renders React to an HTML string, handy for seeing output.'),
         line('const React = require("react");', ''),
         line('const h = React.createElement;', '`h(type, props, ...children)` is what JSX turns into.')]

def rtype(title, goal, uses, steps):
    return {'type': 'type', 'title': title, 'goal': d(goal), 'file': 'main.js', 'start': RSTART, 'uses': uses, 'steps': steps}

def rassign(title, prompt, reqs, body, uses, checks, hints):
    a = assignment(title, prompt, reqs, RSTART + body, uses, checks, hints)
    a['start'] = RSTART
    return a

# ---------------------------------------------------------------- 1
lesson(1, 'React components', 15, ['js.react-element'], [
    teach('Components return elements', '''
        In React, a component is a function returning **elements**. Usually written in JSX:

        ```jsx
        function Hello() {
          return <h1 className="title">Hello</h1>;
        }
        ```

        JSX is compiled to calls like `h("h1", { className: "title" }, "Hello")`. In these lessons we write the `h(...)` form directly, so it runs without a build step. It's exactly what JSX becomes.
    '''),
    read('An element tree', [
        *RREAD,
        line('const Title = () => h("h1", { className: "title" }, "Garage");', 'JSX: `<h1 className="title">Garage</h1>`'),
        line('console.log(renderToStaticMarkup(h(Title)));', 'Use a component with `h(Component)` (JSX: `<Title />`).', ('What shows?', ['`<h1 class="title">Garage</h1>`', '`Garage`'], 0, '')),
    ], output='<h1 class="title">Garage</h1>'),
    teach('Nesting', '''
        Children are extra arguments:

        ```js
        h("div", null,
          h("h1", null, "Garage"),
          h("p", null, "2 cars"))
        ```

        JSX: `<div><h1>Garage</h1><p>2 cars</p></div>`. `className` replaces HTML's `class`.
    '''),
    read('Children', [
        *RREAD,
        line('const Card = () => h("div", null, h("h2", null, "RX-7"), h("p", null, "255 hp"));', ''),
        line('console.log(renderToStaticMarkup(h(Card)));', '', ('What shows?', ['`<div><h2>RX-7</h2><p>255 hp</p></div>`', '`RX-7 255 hp`'], 0, '')),
    ], output='<div><h2>RX-7</h2><p>255 hp</p></div>'),
    quiz(
        ('What does JSX compile to?', ['HTML files', 'React.createElement (h) calls'], 1, ''),
        ('React\'s name for the class attribute?', ['`class`', '`className`'], 1, ''),
    ),
    rtype('First component', '''
        ```
        <header><h1>MURAYON Garage</h1><p>2 cars</p></header>
        ```
    ''', ['js.react-element', 'js.arrow', 'js.log'], [
        walk('Write `Header` returning a `header` containing an `h1` `MURAYON Garage` and a `p` `2 cars`', '', '',
             'const Header = () => h("header", null, h("h1", null, "MURAYON Garage"), h("p", null, "2 cars"));', '',
             [pattern('Header', r'const\s+Header\s*=', 'Define Header.')]),
        walk('Show it with `show(h(Header))` and log `document.getElementById("root").innerHTML`', '', '',
             'show(h(Header));\nconsole.log(document.getElementById("root").innerHTML);', '', [out('rendered', '<header><h1>MURAYON Garage</h1><p>2 cars</p></header>')]),
    ]),
    rassign('Footer', '''
        Write `Footer` returning a `footer` with a `small` saying `© MURAYON`. Show it and log the root's innerHTML.
    ''', ['Shows `<footer><small>© MURAYON</small></footer>`'],
        'const Footer = () => h("footer", null, h("small", null, "© MURAYON"));\nshow(h(Footer));\nconsole.log(document.getElementById("root").innerHTML);',
        ['js.react-element', 'js.arrow', 'js.log'], [out('Shows `<footer><small>© MURAYON</small></footer>`', '<footer><small>© MURAYON</small></footer>')], ['Same shape as Header.']),
], [('What is a React component?', 'A function that returns elements.')], REACT)

# ---------------------------------------------------------------- 2
lesson(2, 'Props and lists', 15, ['js.react-props'], [
    teach('Props', '''
        Components receive **props** as one object:

        ```jsx
        function CarCard({ model, hp }) {
          return <li>{model}: {hp} hp</li>;
        }
        <CarCard model="RX-7" hp={255} />
        ```

        In `h` form: `h(CarCard, { model: "RX-7", hp: 255 })`. Props flow **down** and are read-only.
    '''),
    read('Passing props', [
        *RREAD,
        line('const Badge = ({ text }) => h("span", null, text);', ''),
        line('console.log(renderToStaticMarkup(h(Badge, { text: "PB" })));', '', ('What shows?', ['`<span>PB</span>`', '`PB`'], 0, '')),
    ], output='<span>PB</span>'),
    teach('Lists need keys', '''
        Render arrays with `map`. Give each item a stable, unique **key** so React can track it between renders:

        ```jsx
        <ul>{cars.map((c) => <li key={c.id}>{c.model}</li>)}</ul>
        ```

        Don't use the array index as a key when items can be reordered or removed.
    '''),
    read('map to elements', [
        *RREAD,
        line('const cars = [{ id: 1, model: "RX-7" }, { id: 2, model: "S13" }];', ''),
        line('console.log(renderToStaticMarkup(h("ul", null, cars.map((c) => h("li", { key: c.id }, c.model)))));', '', ('What shows?', ['`<ul><li>RX-7</li><li>S13</li></ul>`', 'A warning only'], 0, '')),
    ], output='<ul><li>RX-7</li><li>S13</li></ul>'),
    quiz(
        ('Can a component change its props?', ['Yes', 'No: props are read-only'], 1, ''),
        ('Why keys on list items?', ['Styling', 'So React can track items between renders'], 1, ''),
    ),
    rtype('Leaderboard', '''
        ```
        <ol><li>Sam 57s</li><li>Ava 58s</li></ol>
        ```
    ''', ['js.react-props', 'js.react-element', 'js.map-filter', 'js.destructure', 'js.arrow', 'js.template', 'js.log'], [
        walk('Write `Row({ name, secs })` returning `h("li", null, \\`${name} ${secs}s\\`)`', '', '', 'const Row = ({ name, secs }) => h("li", null, `${name} ${secs}s`);', '',
             [pattern('Row', r'const\s+Row\s*=\s*\(\s*\{\s*name\s*,\s*secs\s*\}\s*\)', 'Define Row.')]),
        walk('Write `Board({ results })` returning an `ol` of `Row`s keyed by name; show it for Sam 57 and Ava 58; log root innerHTML', '', '',
             'const Board = ({ results }) => h("ol", null, results.map((r) => h(Row, { key: r.name, ...r })));\nshow(h(Board, { results: [{ name: "Sam", secs: 57 }, { name: "Ava", secs: 58 }] }));\nconsole.log(document.getElementById("root").innerHTML);',
             '`...r` passes every field as a prop.', [out('board', '<ol><li>Sam 57s</li><li>Ava 58s</li></ol>')]),
    ]),
    rassign('Parts list', '''
        Write `Item({ part, price })` returning an `li` with `` `${part} $${price}` `` and `Parts({ items })` returning a `ul` of Items keyed by part. Show it for turbo 900 and seat 300; log root innerHTML.
    ''', ['Shows `<ul><li>turbo $900</li><li>seat $300</li></ul>`'],
        'const Item = ({ part, price }) => h("li", null, `${part} $${price}`);\nconst Parts = ({ items }) => h("ul", null, items.map((i) => h(Item, { key: i.part, ...i })));\nshow(h(Parts, { items: [{ part: "turbo", price: 900 }, { part: "seat", price: 300 }] }));\nconsole.log(document.getElementById("root").innerHTML);',
        ['js.react-props', 'js.react-element', 'js.map-filter', 'js.destructure', 'js.arrow', 'js.template', 'js.log'],
        [out('Shows `<ul><li>turbo $900</li><li>seat $300</li></ul>`', '<ul><li>turbo $900</li><li>seat $300</li></ul>')], ['Same shape as the leaderboard.']),
], [('How do you render a list in React?', 'map to elements, each with a unique key.')], REACT)

# ---------------------------------------------------------------- 3
lesson(3, 'useState', 18, ['js.react-state'], [
    teach('Components that remember', '''
        `useState` gives a component a piece of state and a setter:

        ```jsx
        function Counter() {
          const [count, setCount] = useState(0);
          return <button onClick={() => setCount(count + 1)}>{count}</button>;
        }
        ```

        Calling the setter re-renders the component with the new value. Never change state directly.
    '''),
    read('Rules of hooks', [
        line('// 1. Call hooks only at the top level of a component (not in ifs or loops).', ''),
        line('// 2. Call them only from components or other hooks.', ''),
        line('// 3. Treat state as read-only: set a new value instead of mutating.', ''),
    ], intro='Read along: three rules that keep hooks working.'),
    teach('Updating from the previous value', '''
        When the new state depends on the old, pass a function:

        ```js
        setCount((c) => c + 1);
        ```

        For arrays and objects, create new ones: `setCart([...cart, item])`.
    '''),
    read('Immutable update', [
        line('const cart = ["oil"];', ''),
        line('const next = [...cart, "filter"];', 'New array; React sees the change.'),
        line('console.log(cart.length, next.length);', '', ('What shows?', ['`1 2`', '`2 2`'], 0, '')),
    ], output='1 2'),
    quiz(
        ('What does useState return?', ['A value', 'A value and a setter'], 1, ''),
        ('Can you call useState inside an if?', ['Yes', 'No'], 1, ''),
    ),
    rtype('Lap counter', '''
        ```
        Laps: 0
        Laps: 2
        ```
    ''', ['js.react-state', 'js.react-element', 'js.events', 'js.destructure', 'js.arrow', 'js.template', 'js.log'], [
        walk('Write `Counter` using `React.useState(0)`, returning a `div` with a `p` `` `Laps: ${laps}` `` and a `button` `+1` whose `onClick` calls `setLaps((n) => n + 1)`', '', '',
             'function Counter() {\n  const [laps, setLaps] = React.useState(0);\n  return h("div", null, h("p", null, `Laps: ${laps}`), h("button", { onClick: () => setLaps((n) => n + 1) }, "+1"));\n}', '',
             [pattern('Counter', r'React\.useState\(\s*0\s*\)', 'Use `React.useState(0)`.')]),
        walk('Show it; log the `p` text', '', '', 'show(h(Counter));\nconst p = () => document.querySelector("p").textContent;\nconsole.log(p());', '', [out('first', 'Laps: 0')]),
        walk('Click the button twice inside `act(...)`, then log the `p` text', '`act` applies the update before we look.', '',
             'act(() => document.querySelector("button").click());\nact(() => document.querySelector("button").click());\nconsole.log(p());', '', [out('both', 'Laps: 0\nLaps: 2')]),
    ]),
    rassign('Toggle', '''
        Write `Engine` with `const [on, setOn] = React.useState(false)` returning a `button` whose text is `on ? "ON" : "OFF"` and whose click flips it. Show it, click once (in `act`), log the button text.
    ''', ['Shows `ON`'],
        'function Engine() {\n  const [on, setOn] = React.useState(false);\n  return h("button", { onClick: () => setOn((v) => !v) }, on ? "ON" : "OFF");\n}\nshow(h(Engine));\nact(() => document.querySelector("button").click());\nconsole.log(document.querySelector("button").textContent);',
        ['js.react-state', 'js.react-element', 'js.events', 'js.destructure', 'js.arrow', 'js.log'], [out('Shows `ON`', 'ON')], ['`setOn((v) => !v)`']),
], [('How do you update state from the old value?', 'Pass a function: setX((old) => ...).')], REACT)

# ---------------------------------------------------------------- 4
lesson(4, 'useEffect', 15, ['js.react-effect'], [
    teach('Side effects after render', '''
        Rendering should be pure. Work that touches the outside world (fetching data, timers, subscriptions, setting the page title) goes in `useEffect`:

        ```jsx
        useEffect(() => {
          document.title = `${count} laps`;
        }, [count]);
        ```

        The **dependency array** `[count]` says "re-run when count changes". `[]` means "once, after the first render".
    '''),
    read('When effects run', [
        line('// useEffect(f)           → after every render', ''),
        line('// useEffect(f, [])       → once, after the first render', ''),
        line('// useEffect(f, [a, b])   → after renders where a or b changed', ''),
    ], intro='Read along: the three forms.'),
    teach('Cleaning up', '''
        Return a function from the effect to **clean up**: clear a timer, unsubscribe, close a socket. React calls it before re-running the effect and when the component is removed.

        ```js
        useEffect(() => {
          const id = setInterval(tick, 1000);
          return () => clearInterval(id);
        }, []);
        ```
    '''),
    read('Cleanup order (simulated)', [
        line('const log = [];', ''),
        line('const effect = () => { log.push("subscribe"); return () => log.push("unsubscribe"); };', ''),
        line('const cleanup = effect();', 'React runs the effect...'),
        line('cleanup();', '...and the cleanup when unmounting.'),
        line('console.log(log);', '', ('What shows?', ["`[ 'subscribe', 'unsubscribe' ]`", "`[ 'subscribe' ]`"], 0, '')),
    ], output="[ 'subscribe', 'unsubscribe' ]"),
    quiz(
        ('`useEffect(f, [])` runs...', ['every render', 'once after the first render'], 1, ''),
        ('What is the returned function for?', ['Cleanup', 'The next render'], 0, ''),
    ),
    rtype('Document title', '''
        ```
        0 laps
        3 laps
        ```
    ''', ['js.react-effect', 'js.react-state', 'js.react-element', 'js.events', 'js.arrow', 'js.template', 'js.log'], [
        walk('Write `Laps` with `useState(0)` and an effect setting `document.title` to `` `${laps} laps` `` with `[laps]` deps; return a `+1` button', '', '',
             'function Laps() {\n  const [laps, setLaps] = React.useState(0);\n  React.useEffect(() => {\n    document.title = `${laps} laps`;\n  }, [laps]);\n  return h("button", { onClick: () => setLaps((n) => n + 1) }, "+1");\n}', '',
             [pattern('effect', r'React\.useEffect\([\s\S]*\[\s*laps\s*\]\s*\)', 'Add the effect with `[laps]`.')]),
        walk('Show it and log `document.title`', '', '', 'show(h(Laps));\nconsole.log(document.title);', '', [out('first', '0 laps')]),
        walk('Click three times (each in `act`) and log the title', '', '', 'for (let i = 0; i < 3; i++) {\n  act(() => document.querySelector("button").click());\n}\nconsole.log(document.title);', '',
             [out('both', '0 laps\n3 laps')]),
    ]),
    rassign('Mount logger', '''
        Write `Panel` with an effect (empty deps) that logs `mounted` and returns a cleanup logging `unmounted`. Return `h("p", null, "panel")`. Show it, then `act(() => root.unmount())`.
    ''', ['Shows `mounted` then `unmounted`'],
        'function Panel() {\n  React.useEffect(() => {\n    console.log("mounted");\n    return () => console.log("unmounted");\n  }, []);\n  return h("p", null, "panel");\n}\nshow(h(Panel));\nact(() => root.unmount());',
        ['js.react-effect', 'js.react-element', 'js.arrow', 'js.log'], [out('Shows `mounted` then `unmounted`', 'mounted\nunmounted')], ['Return the cleanup from the effect.']),
], [('Where do side effects go in React?', 'useEffect, with a dependency array and optional cleanup.')], REACT)

# ---------------------------------------------------------------- 5
lesson(5, 'useReducer and custom hooks', 15, ['js.react-reducer'], [
    teach('Complex state with a reducer', '''
        When state has several related parts, `useReducer` keeps the logic in one pure function, the same reducer idea as the store lesson:

        ```js
        const [state, dispatch] = useReducer(reducer, initial);
        dispatch({ type: "add", item: "oil" });
        ```
    '''),
    read('A reducer to test alone', [
        line('function cart(state, action) {', ''),
        line('  switch (action.type) {', '`switch` picks a case by value.'),
        line('    case "add": return { items: [...state.items, action.item] };', ''),
        line('    case "clear": return { items: [] };', ''),
        line('    default: return state;', ''),
        line('  }', ''),
        line('}', ''),
        line('console.log(cart({ items: [] }, { type: "add", item: "oil" }).items);', '', ('What shows?', ["`[ 'oil' ]`", '`[]`'], 0, '')),
    ], output="[ 'oil' ]"),
    teach('Custom hooks', '''
        A function whose name starts with `use` and which calls other hooks is a **custom hook**: reusable stateful logic.

        ```js
        function useToggle(initial = false) {
          const [on, setOn] = useState(initial);
          return [on, () => setOn((v) => !v)];
        }
        ```

        Any component can now `const [open, toggle] = useToggle();`.
    '''),
    read('Hook naming', [
        line('const isHook = (name) => /^use[A-Z]/.test(name);', 'Tools like the React linter use this rule.'),
        line('console.log(isHook("useToggle"), isHook("toggle"));', '', ('What shows?', ['`true false`', '`true true`'], 0, '')),
    ], output='true false'),
    quiz(
        ('When prefer useReducer?', ['Simple booleans', 'Several related pieces of state'], 1, ''),
        ('A custom hook\'s name must start with...', ['`hook`', '`use`'], 1, ''),
    ),
    rtype('Cart with useReducer', '''
        ```
        0 items
        2 items
        0 items
        ```
    ''', ['js.react-reducer', 'js.react-state', 'js.react-element', 'js.events', 'js.arrow', 'js.template', 'js.log'], [
        walk('Write reducer `cart` (add → new items array, clear → empty, default → state)', '', '',
             'function cart(state, action) {\n  switch (action.type) {\n    case "add":\n      return { items: [...state.items, action.item] };\n    case "clear":\n      return { items: [] };\n    default:\n      return state;\n  }\n}', '',
             [probe('reducer', 'cart({ items: [] }, { type: "add", item: "x" }).items', '["x"]', 'Write the reducer.')]),
        walk('Write `Cart` using `React.useReducer(cart, { items: [] })`, rendering a `p` `` `${state.items.length} items` ``, an `Add` button (adds `"oil"`) and a `Clear` button', '', '',
             'function Cart() {\n  const [state, dispatch] = React.useReducer(cart, { items: [] });\n  return h("div", null,\n    h("p", null, `${state.items.length} items`),\n    h("button", { id: "add", onClick: () => dispatch({ type: "add", item: "oil" }) }, "Add"),\n    h("button", { id: "clear", onClick: () => dispatch({ type: "clear" }) }, "Clear"));\n}', '',
             [pattern('Cart', r'React\.useReducer\(\s*cart', 'Use `React.useReducer(cart, ...)`.')]),
        walk('Show it; log p; click Add twice; log p; click Clear; log p', '', '',
             'show(h(Cart));\nconst p = () => document.querySelector("p").textContent;\nconsole.log(p());\nact(() => document.querySelector("#add").click());\nact(() => document.querySelector("#add").click());\nconsole.log(p());\nact(() => document.querySelector("#clear").click());\nconsole.log(p());', '',
             [out('cart', '0 items\n2 items\n0 items')]),
    ]),
    rassign('useToggle hook', '''
        Write custom hook `useToggle(initial = false)` returning `[on, toggle]`. Use it in `Lights` returning a button with `on ? "Lights on" : "Lights off"` that toggles on click. Show it, click twice, log the text.
    ''', ['Shows `Lights off`', 'Defines a custom hook'],
        'function useToggle(initial = false) {\n  const [on, setOn] = React.useState(initial);\n  return [on, () => setOn((v) => !v)];\n}\nfunction Lights() {\n  const [on, toggle] = useToggle();\n  return h("button", { onClick: toggle }, on ? "Lights on" : "Lights off");\n}\nshow(h(Lights));\nact(() => document.querySelector("button").click());\nact(() => document.querySelector("button").click());\nconsole.log(document.querySelector("button").textContent);',
        ['js.react-reducer', 'js.react-state', 'js.react-element', 'js.events', 'js.arrow', 'js.log'],
        [out('Shows `Lights off`', 'Lights off'), pattern('Defines a custom hook', r'function\s+useToggle', 'Define `useToggle`.')], ['Two clicks return to off.']),
], [('What is a custom hook?', 'A `use...` function that packages stateful logic using other hooks.')], REACT)
