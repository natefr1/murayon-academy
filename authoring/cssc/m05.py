# CSS Module 5: flexbox.
MOD[0] = 'css-m05'

CONCEPTS.update({
    'css.flex': 'flex containers, direction and gap',
    'css.align': 'justify-content and align-items',
    'css.flexitems': 'flex-grow, flex-shrink, flex-basis and wrap',
})

lesson(1, 'Flex containers', 12, ['css.flex'], [
    teach('One-dimensional layout', '''
        `display: flex` lays children out in a **row** (or a **column** with `flex-direction: column`). `gap` spaces them without margins.

        ```css
        .toolbar { display: flex; gap: 0.5rem; }
        ```

        Flexbox is for one direction at a time: nav bars, button groups, card rows, centring.
    '''),
    cread('A row of buttons', [
        line('.toolbar { display: flex; gap: 0.5rem; }', ''),
        line('.stack { display: flex; flex-direction: column; gap: 1rem; }', 'A vertical stack.'),
        line('/* @test div.stack */', '', ('Direction of .stack?', ['column', 'row'], 0, '')),
    ]),
    teach('Main and cross axis', '''
        The **main axis** follows `flex-direction`; the **cross axis** is perpendicular. Alignment properties refer to these axes, not "horizontal/vertical".
    '''),
    cread('Reversing', [
        line('.chat { display: flex; flex-direction: column-reverse; }', 'Newest message at the bottom.', ('Main axis?', ['Vertical, bottom to top', 'Horizontal'], 0, '')),
    ]),
    quiz(
        ('What does gap do?', ['Spaces flex items', 'Adds padding to the container'], 0, ''),
        ('Flexbox lays out in how many dimensions?', ['One at a time', 'Two'], 0, ''),
    ),
    typealong('Nav bar', '''
        A horizontal nav with spaced links.
    ''', ['css.flex'], cwalks('', [
        ('Flex row with a gap', '', '.nav { display: flex; gap: 1.5rem; }', '', []),
        ('Remove list bullets on the nav list, then test', '', '.nav { list-style: none; padding: 0; }\n/* @test ul.nav */', '', []),
    ])),
    cassign('Vertical form', '''
        Make `.form` a flex column with `gap: 0.75rem`; test `form.form`.
    ''', 'The form resolves to a flex column with a gap', '.form { display: flex; flex-direction: column; gap: 0.75rem; }\n/* @test form.form */', ['css.flex'], ['flex-direction: column.']),
], [('What does display: flex do?', 'Lays out children along one axis with flexible sizing.')])

lesson(2, 'Alignment', 12, ['css.align'], [
    teach('justify and align', '''
        - `justify-content`: along the **main** axis (`flex-start`, `center`, `space-between`, `space-around`, `flex-end`)
        - `align-items`: along the **cross** axis (`stretch` default, `center`, `flex-start`, `baseline`)
        - `align-self` on one item overrides it

        The famous centring trick: `display: flex; justify-content: center; align-items: center;`.
    '''),
    cread('Header layout', [
        line('.header { display: flex; justify-content: space-between; align-items: center; }', 'Logo left, menu right, vertically centred.'),
        line('/* @test header.header */', '', ('What pushes items to the edges?', ['space-between', 'center'], 0, '')),
    ]),
    teach('margin-left: auto', '''
        An `auto` margin on a flex item eats the free space: `margin-left: auto` pushes that item (and those after it) to the far end.
    '''),
    cread('Push one item right', [
        line('.nav { display: flex; }', ''),
        line('.nav .cart { margin-left: auto; }', '', ('Where does the cart go?', ['Far right', 'Centre'], 0, '')),
    ]),
    quiz(
        ('Which property aligns along the main axis?', ['justify-content', 'align-items'], 0, ''),
        ('Centre a child both ways?', ['justify-content: center; align-items: center', 'text-align: center'], 0, ''),
    ),
    typealong('Centred hero', '''
        A hero that centres its content both ways.
    ''', ['css.align', 'css.flex'], cwalks('', [
        ('Flex container filling the screen height', '', '.hero { display: flex; min-height: 100vh; }', '', []),
        ('Centre on both axes', '', '.hero { justify-content: center; align-items: center; }', '', []),
        ('Test the hero', '', '/* @test section.hero */', '', []),
    ])),
    cassign('Footer row', '''
        Make `.footer` a flex row with `justify-content: space-between` and `align-items: baseline`; test `footer.footer`.
    ''', 'The footer resolves to those alignment values', '.footer { display: flex; justify-content: space-between; align-items: baseline; }\n/* @test footer.footer */', ['css.align'], ['Both alignment properties.']),
], [('justify-content vs align-items?', 'justify works along the main axis; align along the cross axis.')])

lesson(3, 'Flexible items', 15, ['css.flexitems'], [
    teach('Grow, shrink, basis', '''
        `flex: grow shrink basis` controls how items share space:

        - `flex: 1` → grow to fill equally
        - `flex: 0 0 200px` → exactly 200px, no growing or shrinking
        - `flex: 1 1 250px` + `flex-wrap: wrap` → responsive cards that wrap when narrower than 250px

        `min-width: 0` lets long content shrink inside flex items.
    '''),
    cread('Sidebar layout', [
        line('.layout { display: flex; gap: 1rem; }', ''),
        line('.sidebar { flex: 0 0 250px; }', 'Fixed width.'),
        line('.content { flex: 1; min-width: 0; }', 'Takes the rest.'),
        line('/* @test div.layout main.content */', '', ('Does content grow?', ['Yes', 'No'], 0, '')),
    ]),
    teach('Wrapping', '''
        With `flex-wrap: wrap`, items move to new lines instead of squeezing: a simple responsive grid without media queries.
    '''),
    cread('Wrapping cards', [
        line('.cards { display: flex; flex-wrap: wrap; gap: 1rem; }', ''),
        line('.cards > .card { flex: 1 1 250px; }', '', ('What happens on a phone?', ['Cards stack one per line', 'They shrink to 50px'], 0, '')),
    ]),
    quiz(
        ('What does flex: 1 mean?', ['Grow to share free space', 'Width 1px'], 0, ''),
        ('How do items move to a new line?', ['flex-wrap: wrap', 'flex-direction: column'], 0, ''),
    ),
    typealong('Responsive part grid', '''
        Wrapping part cards that are at least 220px wide.
    ''', ['css.flexitems', 'css.flex'], cwalks('', [
        ('Wrapping flex container', '', '.parts { display: flex; flex-wrap: wrap; gap: 1rem; }', '', []),
        ('Flexible cards with a 220px basis', '', '.parts > .part { flex: 1 1 220px; }', '', []),
        ('Test a part card', '', '/* @test section.parts article.part */', '', []),
    ])),
    cassign('Fixed icon', '''
        Give `.icon` `flex: 0 0 24px` and `.label` `flex: 1`; test `span.label`.
    ''', 'The label resolves to flex: 1', '.icon { flex: 0 0 24px; }\n.label { flex: 1; }\n/* @test span.label */', ['css.flexitems'], ['flex shorthand.']),
], [('How do you make wrapping responsive cards with flexbox?', 'flex-wrap: wrap and flex: 1 1 <min width> on the items.')])
