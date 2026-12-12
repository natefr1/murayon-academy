# CSS Module 3: box model.
MOD[0] = 'css-m03'

CONCEPTS.update({
    'css.box': 'content, padding, border, margin',
    'css.sizing': 'box-sizing, width and overflow',
    'css.position': 'positioning: relative, absolute, fixed, sticky',
})

lesson(1, 'The box model', 15, ['css.box'], [
    teach('Every element is a box', '''
        From inside out: **content** → **padding** (space inside the border) → **border** → **margin** (space outside).

        Shorthands go clockwise from the top: `padding: 8px 16px` (top/bottom, left/right), `margin: 0 auto` (centres a block with a width).

        Vertical margins between blocks **collapse**: 20px and 30px margins make a 30px gap, not 50px.
    '''),
    cread('Shorthands', [
        line('.card { padding: 16px 24px; border: 2px solid #333; margin: 0 auto 32px; }', 'Margin: top 0, sides auto, bottom 32px.'),
        line('/* @test div.card */', '', ('Horizontal padding?', ['24px', '16px'], 0, '')),
    ]),
    teach('Total width', '''
        With the default `box-sizing: content-box`, `width: 300px; padding: 20px; border: 2px` takes **344px** of space. Next lesson fixes that.
    '''),
    cread('Margin auto centring', [
        line('.page { width: 960px; margin-left: auto; margin-right: auto; }', '', ('What does auto do here?', ['Centres the block', 'Removes the margin'], 0, '')),
    ]),
    quiz(
        ('Which is inside the border?', ['Padding', 'Margin'], 0, ''),
        ('`padding: 4px 8px` sets left padding to?', ['8px', '4px'], 0, ''),
    ),
    typealong('Product card box', '''
        A card with padding, a border, rounded corners and spacing below.
    ''', ['css.box'], cwalks('', [
        ('Padding and border', '', '.product { padding: 1rem; border: 1px solid #444; }', '', []),
        ('Rounded corners and a bottom margin', '', '.product { border-radius: 8px; margin-bottom: 1.5rem; }', 'A second rule for the same selector adds to the first.', []),
        ('Test a product card', '', '/* @test article.product */', '', []),
    ])),
    cassign('Centred container', '''
        Give `.container` a `max-width` of `1100px`, `margin: 0 auto` and `padding: 0 1rem`; test `div.container`.
    ''', 'The container resolves to those values', '.container { max-width: 1100px; margin: 0 auto; padding: 0 1rem; }\n/* @test div.container */', ['css.box'], ['margin: 0 auto centres it.']),
], [('Order of the box model from inside?', 'Content, padding, border, margin.')])

lesson(2, 'Sizing', 12, ['css.sizing'], [
    teach('border-box', '''
        `box-sizing: border-box` makes `width` include padding and border, so a 300px box stays 300px. Almost every project starts with:

        ```css
        *, *::before, *::after { box-sizing: border-box; }
        ```

        `max-width: 100%` keeps images inside their containers. `overflow: auto` adds scrollbars when content is too big; `hidden` clips it.
    '''),
    cread('A reset', [
        line('*, *::before, *::after { box-sizing: border-box; }', 'Specificity (0,0,0) for *.'),
        line('img { max-width: 100%; height: auto; }', ''),
        line('/* @test img */', '', ('Does img get box-sizing from the * rule?', ['Yes', 'No'], 0, '* matches every element.')),
    ]),
    teach('min and max', '''
        `min-height`, `max-width` set limits instead of fixed sizes, so layouts flex with content and screens.
    '''),
    cread('Overflow', [
        line('.code { max-height: 20rem; overflow: auto; white-space: pre; }', '', ('What happens to long code?', ['It scrolls', 'It overflows the page'], 0, '')),
    ]),
    quiz(
        ('What does border-box change?', ['width includes padding and border', 'Adds a border'], 0, ''),
        ('Keep images inside their container with?', ['max-width: 100%', 'width: 100vw'], 0, ''),
    ),
    typealong('Base reset', '''
        A small reset used at the top of every stylesheet.
    ''', ['css.sizing', 'css.box'], cwalks('', [
        ('border-box everywhere', '', '*, *::before, *::after { box-sizing: border-box; }', '', []),
        ('Remove default body margin and make media responsive', '', 'body { margin: 0; }\nimg, video { max-width: 100%; height: auto; }', '', []),
        ('Test a video', '', '/* @test video */', '', []),
    ])),
    cassign('Scrolling panel', '''
        Give `.log` a `height` of `12rem`, `overflow-y: auto`, and test `pre.log`.
    ''', 'The log resolves to the height and overflow', '.log { height: 12rem; overflow-y: auto; }\n/* @test pre.log */', ['css.sizing'], ['overflow-y for vertical scrolling.']),
], [('Why use box-sizing: border-box?', 'So width and height include padding and border.')])

lesson(3, 'Positioning', 15, ['css.position'], [
    teach('Taking elements out of flow', '''
        | position | behaviour |
        |---|---|
        | `static` | normal flow (default) |
        | `relative` | normal flow, nudged by top/left; becomes a positioning parent |
        | `absolute` | removed from flow, placed relative to nearest positioned ancestor |
        | `fixed` | relative to the viewport (stays when scrolling) |
        | `sticky` | normal until a scroll threshold, then sticks |

        `z-index` orders overlapping positioned elements. `inset: 0` is shorthand for all four offsets.
    '''),
    cread('A badge on a card', [
        line('.card { position: relative; }', 'Anchor for the badge.'),
        line('.badge { position: absolute; top: 8px; right: 8px; }', ''),
        line('/* @test div.card span.badge */', '', ('Relative to what is the badge placed?', ['The card', 'The page'], 0, '')),
    ]),
    teach('Sticky headers', '''
        `position: sticky; top: 0;` keeps a header visible while scrolling its container.
    '''),
    cread('Sticky', [
        line('.site-header { position: sticky; top: 0; z-index: 10; background: #111; }', '', ('Does it stay at the top while scrolling?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('What does an absolute element position against?', ['The nearest positioned ancestor', 'Always the page'], 0, ''),
        ('Which stays on screen while scrolling the page?', ['fixed', 'relative'], 0, ''),
    ),
    typealong('Hero overlay', '''
        A hero with a dark overlay stretched over it.
    ''', ['css.position', 'css.box'], cwalks('', [
        ('Make the hero a positioning parent', '', '.hero { position: relative; min-height: 60vh; }', '', []),
        ('An overlay covering it', '', '.hero .overlay { position: absolute; inset: 0; background: rgb(0 0 0 / 0.5); }', '', []),
        ('Test the overlay', '', '/* @test section.hero div.overlay */', '', []),
    ])),
    cassign('Floating button', '''
        Make `.fab` `position: fixed` with `bottom: 1rem` and `right: 1rem`; test `button.fab`.
    ''', 'The button resolves to fixed bottom-right', '.fab { position: fixed; bottom: 1rem; right: 1rem; }\n/* @test button.fab */', ['css.position'], ['fixed relative to the viewport.']),
], [('What makes an element the anchor for absolute children?', 'Any position other than static (usually relative).')])
