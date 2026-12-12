# JavaScript Module 11: frontend architecture (plain JS components on a jsdom page).
MOD[0] = 'js-m11'

CONCEPTS.update({
    'js.component': 'components: functions that return UI',
    'js.state': 'state and re-rendering',
    'js.store': 'a central store with subscribers',
    'js.router': 'client-side routing',
})

APP = ('// --- provided: a browser page, simulated with jsdom ---\n'
       'const { JSDOM } = require("jsdom");\n'
       'const dom = new JSDOM(`<div id="app"></div>`, { url: "https://garage.local/" });\n'
       'const document = dom.window.document;\n'
       'const app = document.querySelector("#app");\n'
       '// --- your code below ---\n')
JSDOM_PKG = ('jsdom',)

def atype(title, goal, uses, steps):
    return {'type': 'type', 'title': title, 'goal': d(goal), 'file': 'main.js', 'start': APP, 'uses': uses, 'steps': steps}

def aassign(title, prompt, reqs, body, uses, checks, hints):
    a = assignment(title, prompt, reqs, APP + body, uses, checks, hints)
    a['start'] = APP
    return a

# ---------------------------------------------------------------- 1
lesson(1, 'Components', 15, ['js.component'], [
    teach('UI as functions', '''
        Big interfaces are built from **components**: small functions that take data (**props**) and return a piece of UI.

        ```js
        function CarCard({ model, hp }) {
          const div = document.createElement("div");
          div.textContent = `${model}: ${hp} hp`;
          return div;
        }
        ```

        Compose them: a `CarList` calls `CarCard` for each car. React works the same way.
    '''),
    read('Composing components', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM(`<div id="app"></div>`).window.document;', ''),
        line('const Card = ({ model }) => { const li = document.createElement("li"); li.textContent = model; return li; };', ''),
        line('const List = ({ cars }) => { const ul = document.createElement("ul"); ul.append(...cars.map((m) => Card({ model: m }))); return ul; };', '`...` spreads the array into append.'),
        line('document.querySelector("#app").append(List({ cars: ["RX-7", "S13"] }));', ''),
        line('console.log(document.querySelectorAll("li").length);', '', ('What shows?', ['`2`', '`1`'], 0, '')),
    ], output='2'),
    teach('Why components', '''
        - **Reuse**: one `Card` for every car.
        - **Isolation**: each piece is small enough to understand and test.
        - **Data down**: parents pass props to children; children don't reach up.
    '''),
    read('Props in, element out', [
        line('const { JSDOM } = require("jsdom");', ''),
        line('const document = new JSDOM("").window.document;', ''),
        line('function Badge({ text, kind }) {', ''),
        line('  const span = document.createElement("span");', ''),
        line('  span.textContent = text;', ''),
        line('  span.className = `badge ${kind}`;', ''),
        line('  return span;', ''),
        line('}', ''),
        line('console.log(Badge({ text: "PB", kind: "gold" }).outerHTML);', '`outerHTML` shows the element as HTML.', ('What shows?', ['`<span class="badge gold">PB</span>`', '`PB`'], 0, '')),
    ], output='<span class="badge gold">PB</span>'),
    quiz(
        ('What are props?', ['CSS styles', 'Data passed into a component'], 1, ''),
        ('Which way does data flow?', ['Parent to child', 'Child to parent'], 0, ''),
    ),
    atype('Leaderboard components', '''
        ```
        <ol><li>Sam: 57s</li><li>Ava: 58s</li></ol>
        ```
    ''', ['js.component', 'js.dom-create', 'js.destructure', 'js.map-filter', 'js.arrow', 'js.template', 'js.log'], [
        walk('Write `Row({ name, secs })` returning an `li` with text `` `${name}: ${secs}s` ``', '', '',
             'function Row({ name, secs }) {\n  const li = document.createElement("li");\n  li.textContent = `${name}: ${secs}s`;\n  return li;\n}', '',
             [pattern('Row', r'function\s+Row\s*\(\s*\{\s*name\s*,\s*secs\s*\}\s*\)', 'Define Row with destructured props.')]),
        walk('Write `Board({ results })` returning an `ol` with a `Row` per result; append `Board` for Sam 57 and Ava 58 to `app`; log `app.innerHTML`', '', '',
             'function Board({ results }) {\n  const ol = document.createElement("ol");\n  ol.append(...results.map(Row));\n  return ol;\n}\napp.append(Board({ results: [{ name: "Sam", secs: 57 }, { name: "Ava", secs: 58 }] }));\nconsole.log(app.innerHTML);', '',
             [out('html', '<ol><li>Sam: 57s</li><li>Ava: 58s</li></ol>')]),
    ]),
    aassign('Parts list', '''
        Write `Item({ part, price })` returning an `li` with `` `${part} $${price}` `` and `Parts({ items })` returning a `ul` of Items. Append Parts for turbo 900 and seat 300 to `app` and log `app.innerHTML`.
    ''', ['Shows `<ul><li>turbo $900</li><li>seat $300</li></ul>`'],
        'function Item({ part, price }) {\n  const li = document.createElement("li");\n  li.textContent = `${part} $${price}`;\n  return li;\n}\nfunction Parts({ items }) {\n  const ul = document.createElement("ul");\n  ul.append(...items.map(Item));\n  return ul;\n}\napp.append(Parts({ items: [{ part: "turbo", price: 900 }, { part: "seat", price: 300 }] }));\nconsole.log(app.innerHTML);',
        ['js.component', 'js.dom-create', 'js.destructure', 'js.map-filter', 'js.template', 'js.log'],
        [out('Shows `<ul><li>turbo $900</li><li>seat $300</li></ul>`', '<ul><li>turbo $900</li><li>seat $300</li></ul>')], ['Same shape as the leaderboard.']),
], [('What is a component?', 'A function that takes props and returns UI.')], JSDOM_PKG)

# ---------------------------------------------------------------- 2
lesson(2, 'State and rendering', 15, ['js.state'], [
    teach('UI = f(state)', '''
        **State** is the data that changes while the app runs: the cart, the current lap, whether a menu is open. The rule of modern UIs:

        **Change the state, then re-render from it.** Never patch the page in ten places by hand.

        ```js
        let state = { count: 0 };
        function render() { app.textContent = `Count: ${state.count}`; }
        ```
    '''),
    read('setState pattern', [
        line('let state = { count: 0 };', ''),
        line('const view = (s) => `Count: ${s.count}`;', 'Pure: same state, same output.'),
        line('function setState(changes) { state = { ...state, ...changes }; console.log(view(state)); }', 'New state, then re-render.'),
        line('setState({ count: 1 });', ''),
        line('setState({ count: state.count + 1 });', '', ('Last line shown?', ['`Count: 2`', '`Count: 1`'], 0, '')),
    ], output='Count: 1\nCount: 2'),
    teach('Events update state', '''
        Event handlers shouldn't touch the DOM directly; they call `setState`, and `render` does the rest. One path for every change makes bugs rare.
    '''),
    read('Immutable updates', [
        line('let state = { cart: [] };', ''),
        line('const add = (item) => { state = { ...state, cart: [...state.cart, item] }; };', 'A new array, not push.'),
        line('add("oil"); add("filter");', ''),
        line('console.log(state.cart.length);', '', ('What shows?', ['`2`', '`0`'], 0, '')),
    ], output='2'),
    quiz(
        ('After changing state you should...', ['Edit the DOM by hand', 'Re-render from the state'], 1, ''),
        ('`[...arr, x]` does what?', ['Mutates arr', 'Makes a new array with x added'], 1, ''),
    ),
    atype('Counter app', '''
        ```
        <p>Laps: 0</p><button>+1</button>
        <p>Laps: 2</p><button>+1</button>
        ```
    ''', ['js.state', 'js.events', 'js.dom-create', 'js.function', 'js.let', 'js.template', 'js.log'], [
        walk('Create `let state = { laps: 0 }` and `render()` that rebuilds `app` with a `p` showing laps and a `+1` button whose click calls `setState({ laps: state.laps + 1 })`', '', '',
             'let state = { laps: 0 };\nfunction render() {\n  const p = document.createElement("p");\n  p.textContent = `Laps: ${state.laps}`;\n  const b = document.createElement("button");\n  b.textContent = "+1";\n  b.addEventListener("click", () => setState({ laps: state.laps + 1 }));\n  app.replaceChildren(p, b);\n}', '',
             [pattern('render', r'function\s+render\s*\(\s*\)[\s\S]*replaceChildren\(', 'Rebuild the app in render.')]),
        walk('Define `setState(changes)` that merges into `state` and calls `render()`; render once and log `app.innerHTML`', '', '',
             'function setState(changes) {\n  state = { ...state, ...changes };\n  render();\n}\nrender();\nconsole.log(app.innerHTML);', '', [out('first', '<p>Laps: 0</p><button>+1</button>')]),
        walk('Click the button twice (re-select it each time) and log `app.innerHTML`', 'Each render makes a new button.', '',
             'app.querySelector("button").click();\napp.querySelector("button").click();\nconsole.log(app.innerHTML);', '',
             [out('both', '<p>Laps: 0</p><button>+1</button>\n<p>Laps: 2</p><button>+1</button>')]),
    ]),
    aassign('Toggle app', '''
        `let state = { on: false }`. `render()` rebuilds `app` with a `p` showing `` `Engine ${state.on ? "on" : "off"}` `` and a `Toggle` button that calls `setState({ on: !state.on })`. Render, click once, log `app.querySelector("p").textContent`.
    ''', ['Shows `Engine on`'],
        'let state = { on: false };\nfunction render() {\n  const p = document.createElement("p");\n  p.textContent = `Engine ${state.on ? "on" : "off"}`;\n  const b = document.createElement("button");\n  b.textContent = "Toggle";\n  b.addEventListener("click", () => setState({ on: !state.on }));\n  app.replaceChildren(p, b);\n}\nfunction setState(changes) {\n  state = { ...state, ...changes };\n  render();\n}\nrender();\napp.querySelector("button").click();\nconsole.log(app.querySelector("p").textContent);',
        ['js.state', 'js.events', 'js.dom-create', 'js.function', 'js.let', 'js.template', 'js.log'], [out('Shows `Engine on`', 'Engine on')], ['Same shape as the counter.']),
], [('Core rule of UI state?', 'Change state, then re-render from it.')], JSDOM_PKG)

# ---------------------------------------------------------------- 3
lesson(3, 'A store', 15, ['js.store'], [
    teach('Shared state for many components', '''
        When many components need the same data, keep it in one **store**: it holds state, applies **actions**, and notifies **subscribers**:

        ```js
        function createStore(reducer, initial) {
          let state = initial;
          const subs = [];
          return {
            get: () => state,
            dispatch(action) { state = reducer(state, action); subs.forEach((f) => f(state)); },
            subscribe(f) { subs.push(f); },
          };
        }
        ```
    '''),
    read('A reducer', [
        line('function cart(state, action) {', 'Old state + action → new state.'),
        line('  if (action.type === "add") return [...state, action.item];', ''),
        line('  if (action.type === "clear") return [];', ''),
        line('  return state;', ''),
        line('}', ''),
        line('let s = [];', ''),
        line('s = cart(s, { type: "add", item: "oil" });', ''),
        line('s = cart(s, { type: "add", item: "filter" });', ''),
        line('console.log(s);', '', ('What shows?', ["`[ 'oil', 'filter' ]`", '`[]`'], 0, '')),
    ], output="[ 'oil', 'filter' ]"),
    teach('Why reducers', '''
        A **reducer** is a pure function: easy to test, and every change goes through one place, so you can log or replay it. Redux, Zustand and React's `useReducer` all build on this idea.
    '''),
    read('Subscribers', [
        line('const subs = [];', ''),
        line('subs.push((s) => console.log("header sees", s));', ''),
        line('subs.push((s) => console.log("footer sees", s));', ''),
        line('subs.forEach((f) => f(3));', 'Notify everyone.', ('How many lines?', ['2', '1'], 0, '')),
    ], output='header sees 3\nfooter sees 3'),
    quiz(
        ('What does a reducer take?', ['Old state and an action', 'A DOM element'], 0, ''),
        ('Who gets notified on dispatch?', ['Subscribers', 'Nobody'], 0, ''),
    ),
    atype('Cart store', '''
        ```
        badge 1
        badge 2
        badge 0
        ```
    ''', ['js.store', 'js.closure', 'js.state', 'js.if', 'js.arrow', 'js.template', 'js.log'], [
        walk('Write `createStore(reducer, initial)` as in the lesson', '', '',
             'function createStore(reducer, initial) {\n  let state = initial;\n  const subs = [];\n  return {\n    get: () => state,\n    dispatch(action) {\n      state = reducer(state, action);\n      subs.forEach((f) => f(state));\n    },\n    subscribe(f) {\n      subs.push(f);\n    },\n  };\n}', '',
             [pattern('store', r'function\s+createStore[\s\S]*dispatch\s*\(\s*action\s*\)', 'Define createStore.')]),
        walk('Write reducer `cart` (add → new array with item, clear → `[]`); create the store; subscribe a logger of `` `badge ${s.length}` ``', '', '',
             'function cart(state, action) {\n  if (action.type === "add") return [...state, action.item];\n  if (action.type === "clear") return [];\n  return state;\n}\nconst store = createStore(cart, []);\nstore.subscribe((s) => console.log(`badge ${s.length}`));', '',
             [pattern('subscribed', r'store\.subscribe\(', 'Subscribe the logger.')]),
        walk('Dispatch add oil, add filter, clear', '', '', 'store.dispatch({ type: "add", item: "oil" });\nstore.dispatch({ type: "add", item: "filter" });\nstore.dispatch({ type: "clear" });', '',
             [out('badges', 'badge 1\nbadge 2\nbadge 0')]),
    ]),
    aassign('Lap store', '''
        Using the same `createStore`, write reducer `laps` (`"record"` adds `action.secs`, `"reset"` empties). Subscribe a logger of `` `best ${Math.min(...s)}` `` (only when `s.length > 0`, else `no laps`). Dispatch record 61, record 58, reset.
    ''', ['Shows `best 61`, `best 58`, `no laps`'],
        'function createStore(reducer, initial) {\n  let state = initial;\n  const subs = [];\n  return {\n    get: () => state,\n    dispatch(action) {\n      state = reducer(state, action);\n      subs.forEach((f) => f(state));\n    },\n    subscribe(f) {\n      subs.push(f);\n    },\n  };\n}\nfunction laps(state, action) {\n  if (action.type === "record") return [...state, action.secs];\n  if (action.type === "reset") return [];\n  return state;\n}\nconst store = createStore(laps, []);\nstore.subscribe((s) => console.log(s.length > 0 ? `best ${Math.min(...s)}` : "no laps"));\nstore.dispatch({ type: "record", secs: 61 });\nstore.dispatch({ type: "record", secs: 58 });\nstore.dispatch({ type: "reset" });',
        ['js.store', 'js.closure', 'js.state', 'js.if', 'js.arrow', 'js.template', 'js.log'], [out('Shows `best 61`, `best 58`, `no laps`', 'best 61\nbest 58\nno laps')], ['Same createStore as the walkthrough.']),
], [('What is a reducer?', 'A pure function: (state, action) → new state.')], JSDOM_PKG)

# ---------------------------------------------------------------- 4
lesson(4, 'Client-side routing', 15, ['js.router'], [
    teach('Pages without page loads', '''
        Single-page apps show different "pages" by swapping components based on the URL, without reloading. A **router** maps paths to components:

        ```js
        const routes = { "/": Home, "/garage": Garage };
        function route(path) {
          const Page = routes[path] ?? NotFound;
          app.replaceChildren(Page());
        }
        ```

        `history.pushState(null, "", path)` changes the URL bar without a reload.
    '''),
    read('A route table', [
        line('const routes = { "/": () => "Home", "/garage": () => "Garage" };', ''),
        line('const view = (path) => (routes[path] ?? (() => "Not found"))();', ''),
        line('console.log(view("/garage"), view("/x"));', '', ('What shows?', ['`Garage Not found`', '`Garage Home`'], 0, '')),
    ], output='Garage Not found'),
    teach('Route parameters', '''
        Paths like `/cars/rx7` carry data. Match a pattern and pull out the part:

        ```js
        const m = path.match(/^\\/cars\\/(\\w+)$/);
        if (m) CarPage({ id: m[1] });
        ```

        Libraries like React Router do this matching for you.
    '''),
    read('Matching', [
        line('const m = "/cars/rx7".match(/^\\/cars\\/(\\w+)$/);', '`( )` captures the id.'),
        line('console.log(m[1]);', '', ('What shows?', ['`rx7`', '`/cars/rx7`'], 0, '')),
    ], output='rx7'),
    quiz(
        ('What does pushState do?', ['Reloads the page', 'Changes the URL without reloading'], 1, ''),
        ('Unknown path should show...', ['Nothing', 'A Not Found page'], 1, ''),
    ),
    atype('Garage router', '''
        ```
        <h1>Home</h1>
        <h1>Car: rx7</h1>
        <h1>404</h1>
        /cars/rx7
        ```
    ''', ['js.router', 'js.component', 'js.dom-create', 'js.if', 'js.function', 'js.template', 'js.log'], [
        walk('Write components `Home()`, `Car({ id })`, `NotFound()` each returning an `h1` (`Home`, `` `Car: ${id}` ``, `404`)', '', '',
             'function h1(text) {\n  const el = document.createElement("h1");\n  el.textContent = text;\n  return el;\n}\nconst Home = () => h1("Home");\nconst Car = ({ id }) => h1(`Car: ${id}`);\nconst NotFound = () => h1("404");', '',
             [probe('components', 'Car({ id: "a" }).textContent', '"Car: a"', 'Define the components.')]),
        walk('Write `navigate(path)`: `pushState`, then render Home for `/`, Car for `/cars/:id`, else NotFound; log `app.innerHTML`', '`dom.window.history.pushState(null, "", path)`', '',
             'function navigate(path) {\n  dom.window.history.pushState(null, "", path);\n  const m = path.match(/^\\/cars\\/(\\w+)$/);\n  if (path === "/") {\n    app.replaceChildren(Home());\n  } else if (m) {\n    app.replaceChildren(Car({ id: m[1] }));\n  } else {\n    app.replaceChildren(NotFound());\n  }\n  console.log(app.innerHTML);\n}', '',
             [pattern('navigate', r'function\s+navigate\s*\(\s*path\s*\)[\s\S]*pushState', 'Define navigate.')]),
        walk('Navigate to `/`, `/cars/rx7` and `/nope`; then `pushState` to `/cars/rx7` and log `dom.window.location.pathname`', 'The URL bar changes without a reload.', '',
             'navigate("/");\nnavigate("/cars/rx7");\nnavigate("/nope");\ndom.window.history.pushState(null, "", "/cars/rx7");\nconsole.log(dom.window.location.pathname);', '',
             [out('routes', '<h1>Home</h1>\n<h1>Car: rx7</h1>\n<h1>404</h1>\n/cars/rx7')]),
    ]),
    aassign('Two routes', '''
        Write `render(path)` that puts an `h1` with `Garage` for `/garage`, `` `Driver: ${name}` `` for `/drivers/:name`, else `404` into `app`, then logs `app.textContent`. Call it for `/garage`, `/drivers/ava`, `/zzz`.
    ''', ['Shows `Garage`, `Driver: ava`, `404`'],
        'function render(path) {\n  const h = document.createElement("h1");\n  const m = path.match(/^\\/drivers\\/(\\w+)$/);\n  if (path === "/garage") {\n    h.textContent = "Garage";\n  } else if (m) {\n    h.textContent = `Driver: ${m[1]}`;\n  } else {\n    h.textContent = "404";\n  }\n  app.replaceChildren(h);\n  console.log(app.textContent);\n}\nrender("/garage");\nrender("/drivers/ava");\nrender("/zzz");',
        ['js.router', 'js.dom-create', 'js.if', 'js.function', 'js.template', 'js.log'], [out('Shows `Garage`, `Driver: ava`, `404`', 'Garage\nDriver: ava\n404')], ['Match with a regex capture.']),
], [('What does a client router do?', 'Picks which component to show from the URL, without reloading.')], JSDOM_PKG)
