# CSS Module 2: cascade.
MOD[0] = 'css-m02'

CONCEPTS.update({
    'css.specificity': 'specificity',
    'css.order': 'source order and !important',
    'css.layers': 'cascade layers and inheritance',
})

lesson(1, 'Specificity', 15, ['css.specificity'], [
    teach('Who wins?', '''
        When rules conflict, the more **specific** selector wins. Specificity is three counts `(ids, classes, elements)`, compared left to right:

        | selector | specificity |
        |---|---|
        | `p` | (0,0,1) |
        | `.note` | (0,1,0) |
        | `p.note` | (0,1,1) |
        | `#main .note` | (1,1,0) |

        Classes include attributes `[type]` and pseudo-classes `:hover`. The runner prints each rule's specificity.
    '''),
    cread('Comparing', [
        line('p { color: black; }', ''),
        line('.note { color: blue; }', ''),
        line('#main .note { color: red; }', ''),
        line('/* @test div#main p.note */', '', ('Which colour wins?', ['red', 'blue'], 0, '(1,1,0) beats (0,1,0).')),
    ]),
    teach('Keep it low', '''
        High specificity (ids, long chains) makes styles hard to override later. Prefer single classes: `.card-title` instead of `#page .main .card h3`.
    '''),
    cread('Class beats any number of elements', [
        line('body main section article p { color: gray; }', '(0,0,5)'),
        line('.lead { color: black; }', '(0,1,0)'),
        line('/* @test body main section article p.lead */', '', ('Who wins?', ['.lead', 'the long chain'], 0, 'One class outranks any number of elements.')),
    ]),
    quiz(
        ('Specificity of `.btn.primary`?', ['(0,2,0)', '(0,1,1)'], 0, ''),
        ('Does one id beat ten classes?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Override a button', '''
        A base button style and a more specific danger variant.
    ''', ['css.specificity'], cwalks('', [
        ('Base button', '', '.btn { background: #333; color: #fff; }', '', []),
        ('Danger variant with two classes', '', '.btn.danger { background: #c00; }', '', []),
        ('Test a danger button', '', '/* @test button.btn.danger */', '', []),
    ])),
    cassign('Who wins', '''
        Write `a { color: blue; }`, `.nav-link { color: white; }`, and test `a.nav-link`.
    ''', 'The link resolves to white', 'a { color: blue; }\n.nav-link { color: white; }\n/* @test a.nav-link */', ['css.specificity'], ['Class beats element.']),
], [('How is specificity compared?', 'As (ids, classes, elements), left to right.')])

lesson(2, 'Source order and !important', 12, ['css.order'], [
    teach('Ties go to the last rule', '''
        With equal specificity, the rule that appears **later** wins. That's why a theme file loaded after a base file overrides it.

        `!important` jumps ahead of normal declarations regardless of specificity. It's a last resort: once you use it, the only way to override is another `!important`.
    '''),
    cread('Last one wins', [
        line('.price { color: green; }', ''),
        line('.price { color: gold; }', 'Same specificity, later.'),
        line('/* @test span.price */', '', ('Colour?', ['gold', 'green'], 0, '')),
    ]),
    teach('!important', '''
        Legitimate uses are rare: utility classes like `.hidden { display: none !important; }` or overriding third-party styles you can't edit.
    '''),
    cread('Important beats specific', [
        line('#cart .total { color: black; }', ''),
        line('.highlight { color: orange !important; }', ''),
        line('/* @test div#cart span.total.highlight */', '', ('Colour?', ['orange', 'black'], 0, '')),
    ]),
    quiz(
        ('Equal specificity: which rule wins?', ['The later one', 'The first one'], 0, ''),
        ('When is !important reasonable?', ['Rarely: utilities or third-party overrides', 'Whenever a style does not apply'], 0, ''),
    ),
    typealong('Theme override', '''
        A base colour, a theme override later in the file, and a utility that must always win.
    ''', ['css.order', 'css.specificity'], cwalks('', [
        ('Base text colour', '', '.text { color: #222; }', '', []),
        ('Dark theme override later in the file', '', '.text { color: #eee; }', '', []),
        ('An important muted utility, then test', '', '.muted { color: #888 !important; }\n/* @test p.text.muted */', '', []),
    ])),
    cassign('Hidden utility', '''
        Write `.panel { display: block; }` and `.hidden { display: none !important; }`, then test `div.panel.hidden`.
    ''', 'The panel resolves to display: none', '.panel { display: block; }\n.hidden { display: none !important; }\n/* @test div.panel.hidden */', ['css.order'], ['!important wins.']),
], [('What does !important do?', 'Makes a declaration win over normal ones regardless of specificity.')])

lesson(3, 'Layers and inheritance', 15, ['css.layers'], [
    teach('Cascade layers', '''
        `@layer` groups styles into ordered layers; **later layers win** regardless of specificity, and **unlayered** styles beat all layers:

        ```css
        @layer reset, base, components;
        @layer base { a { color: blue; } }
        @layer components { .btn { color: white; } }
        ```

        This tames specificity wars in big codebases.

        **Inheritance**: some properties (`color`, `font-*`, `line-height`) pass down to children automatically; box properties (`margin`, `border`) don't.
    '''),
    cread('Layer order', [
        line('@layer base, theme;', 'Declare the order first.'),
        line('@layer theme { a { color: blue; } }', ''),
        line('@layer base { #nav a { color: black; } }', 'Higher specificity, but an earlier layer.'),
        line('/* @test nav#nav a */', '', ('Who wins?', ['theme (blue)', 'base (black)'], 0, 'Layer order beats specificity.')),
    ]),
    teach('Unlayered wins', '''
        Styles outside any layer override all layered styles, handy for quick page-specific tweaks.
    '''),
    cread('Unlayered', [
        line('@layer components { .btn { padding: 8px; } }', ''),
        line('.btn { padding: 12px; }', 'Not in a layer.'),
        line('/* @test button.btn */', '', ('Padding?', ['12px', '8px'], 0, '')),
    ]),
    quiz(
        ('Later layer vs more specific selector in an earlier layer?', ['Later layer wins', 'Specificity wins'], 0, ''),
        ('Is `color` inherited?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Layered design system', '''
        Reset, base and components layers, with a test showing the component wins.
    ''', ['css.layers', 'css.specificity'], cwalks('', [
        ('Declare the layer order', '', '@layer reset, base, components;', '', []),
        ('Base link styles and a component button', '', '@layer base { a { color: #0a58ca; text-decoration: underline; } }\n@layer components { .btn { color: #fff; text-decoration: none; } }', '', []),
        ('Test a link styled as a button', '', '/* @test a.btn */', '', []),
    ])),
    cassign('Override a layer', '''
        Put `.card { border: 1px solid gray; }` in `@layer base`, then write an unlayered `.card { border: 2px solid orange; }` and test `div.card`.
    ''', 'The card resolves to the orange border', '@layer base { .card { border: 1px solid gray; } }\n.card { border: 2px solid orange; }\n/* @test div.card */', ['css.layers'], ['Unlayered beats layered.']),
], [('How do cascade layers decide conflicts?', 'Later layers win, and unlayered styles beat all layers.')])
