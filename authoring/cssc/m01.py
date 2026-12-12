# CSS Module 1: styling fundamentals.
MOD[0] = 'css-m01'

CONCEPTS.update({
    'css.rules': 'rules: selectors and declarations',
    'css.selectors': 'type, class, id and combinator selectors',
    'css.units': 'values and units: px, rem, %, vw, colours',
})

lesson(1, 'Rules', 10, ['css.rules'], [
    teach('Selector + declarations', '''
        A CSS **rule** picks elements with a **selector** and sets **properties**:

        ```css
        h1 {
          color: #c00;
          font-size: 2rem;
        }
        ```

        Each declaration is `property: value;`. Link a stylesheet from HTML with `<link rel="stylesheet" href="style.css">`. In the Academy, running a CSS file prints every rule it understood (with its **specificity**, covered in Module 2) and reports syntax errors.
    '''),
    cread('A first stylesheet', [
        line('h1 {', 'Select every h1.'),
        line('  color: #c00;', 'Text colour: a dark red.'),
        line('  font-size: 2rem;', 'Twice the root font size.'),
        line('}', ''),
        line('p { line-height: 1.6; }', 'One-line rules are fine too.'),
    ]),
    teach('Syntax errors', '''
        A missing `;` or `}` can silently break the rules after it in a browser. The runner points at the problem instead.
    '''),
    cread('Comments', [
        line('/* Brand colours */', 'Comments use /* */.'),
        line('a { color: #0a58ca; text-decoration: none; }', '', ('How many declarations?', ['2', '1'], 0, '')),
    ]),
    quiz(
        ('What separates a property from its value?', ['A colon', 'An equals sign'], 0, ''),
        ('What ends each declaration?', ['A semicolon', 'A comma'], 0, ''),
    ),
    typealong('Brand basics', '''
        Two rules: a dark page background and a white h1.
    ''', ['css.rules'], cwalks('', [
        ('Give the body a dark background', '', 'body { background: #111; }', '', []),
        ('Make h1 white and bold', '', 'h1 { color: #fff; font-weight: 700; }', '', []),
    ])),
    cassign('Link style', '''
        Write a rule for `a` setting `color: orange` and `text-decoration: underline`.
    ''', 'The rule is printed with both declarations', 'a { color: orange; text-decoration: underline; }', ['css.rules'], ['Two declarations, each ending in ;']),
], [('What is a CSS rule?', 'A selector plus a block of property: value declarations.')])

lesson(2, 'Selectors', 15, ['css.selectors'], [
    teach('Picking elements', '''
        | selector | matches |
        |---|---|
        | `p` | every `<p>` |
        | `.card` | elements with `class="card"` |
        | `#hero` | the element with `id="hero"` |
        | `nav a` | `a` anywhere inside `nav` (descendant) |
        | `ul > li` | `li` that are direct children of `ul` |
        | `h1, h2` | both (a group) |
        | `a:hover` | a link under the pointer (pseudo-class) |

        Prefer classes for styling; keep ids for links and scripts.
    '''),
    cread('Selector kinds', [
        line('.card { padding: 16px; }', ''),
        line('#hero { min-height: 60vh; }', ''),
        line('nav a { color: white; }', ''),
        line('h1, h2 { font-family: Inter, sans-serif; }', 'Groups expand into one rule per selector.', ('How many rules does the group print?', ['2', '1'], 0, '')),
    ]),
    teach('Testing a match', '''
        Add a comment like `/* @test nav a.active */` and the runner prints which values an element with that path gets. Paths use tag, `.class` and `#id`, with spaces for ancestors.
    '''),
    cread('What a link inside nav gets', [
        line('a { color: blue; }', ''),
        line('nav a { color: white; }', 'More specific, so it wins inside nav.'),
        line('/* @test nav a */', '', ('Colour of a link in nav?', ['white', 'blue'], 0, '')),
    ]),
    quiz(
        ('Which selects class="price"?', ['`.price`', '`#price`'], 0, ''),
        ('`ul > li` matches?', ['Direct children only', 'Any descendant'], 0, ''),
    ),
    typealong('Card styles', '''
        Style cards and the titles inside them, then test a card title.
    ''', ['css.selectors', 'css.rules'], cwalks('', [
        ('A card class with padding and a border', '', '.card { padding: 16px; border: 1px solid #333; }', '', []),
        ('Titles inside cards', '', '.card h3 { margin: 0; color: #f60; }', '', []),
        ('Test an h3 inside a card', 'The test prints the winning value for each property.', '/* @test div.card h3 */', '', []),
    ])),
    cassign('Active link', '''
        Style `nav a` with `color: #ccc` and `nav a.active` with `color: #fff`, then add `/* @test nav a.active */`.
    ''', 'The active link resolves to #fff', 'nav a { color: #ccc; }\nnav a.active { color: #fff; }\n/* @test nav a.active */', ['css.selectors'], ['The more specific rule wins.']),
], [('Class vs id selector?', '.name matches a class (reusable); #name matches one id.')])

lesson(3, 'Values and units', 15, ['css.units'], [
    teach('Lengths and colours', '''
        | unit | relative to |
        |---|---|
        | `px` | screen pixels |
        | `rem` | the root font size (usually 16px) |
        | `em` | the element's font size |
        | `%` | the parent |
        | `vw` / `vh` | 1% of the viewport width/height |

        Use `rem` for type and spacing so everything scales with the user's settings. Colours: `#ff6600`, `rgb(255 102 0)`, `hsl(24 100% 50%)`, `transparent`.
    '''),
    cread('Units in use', [
        line('html { font-size: 100%; }', 'Respect the user\'s default (16px).'),
        line('h1 { font-size: 2.5rem; }', '40px at default size.'),
        line('.hero { height: 60vh; }', ''),
        line('.sidebar { width: 25%; }', '', ('25% of what?', ['The parent\'s width', 'The screen'], 0, '')),
    ]),
    teach('Calculations', '''
        `calc()` mixes units: `width: calc(100% - 2rem)`. `clamp(min, preferred, max)` keeps a value within limits (fluid type in Module 7).
    '''),
    cread('calc and clamp', [
        line('.content { width: calc(100% - 2rem); }', ''),
        line('h1 { font-size: clamp(1.5rem, 4vw, 3rem); }', '', ('Smallest possible h1 size?', ['1.5rem', '4vw'], 0, '')),
    ]),
    quiz(
        ('Which unit scales with the user\'s font settings?', ['rem', 'px'], 0, ''),
        ('What does 50vw mean?', ['Half the viewport width', '50 pixels'], 0, ''),
    ),
    typealong('Hero sizing', '''
        A hero section sized with viewport units and rem padding, with a fluid heading.
    ''', ['css.units', 'css.selectors'], cwalks('', [
        ('Hero height and padding', '', '.hero { min-height: 70vh; padding: 2rem; }', '', []),
        ('Fluid hero heading', '', '.hero h1 { font-size: clamp(2rem, 6vw, 4rem); color: hsl(24 100% 50%); }', '', []),
        ('Test the heading', '', '/* @test section.hero h1 */', '', []),
    ])),
    cassign('Readable width', '''
        Give `.article` a `max-width` of `65ch` (65 characters) and `padding` of `1rem`.
    ''', 'The rule prints with both values', '.article { max-width: 65ch; padding: 1rem; }', ['css.units'], ['ch is the width of the character 0.']),
], [('px vs rem?', 'px is fixed; rem scales with the root font size.')])
