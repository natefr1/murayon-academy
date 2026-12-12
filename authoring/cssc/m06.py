# CSS Module 6: grid.
MOD[0] = 'css-m06'

CONCEPTS.update({
    'css.grid': 'grid tracks and fr units',
    'css.areas': 'grid-template-areas and placement',
    'css.autogrid': 'auto-fit, minmax and implicit grids',
})

lesson(1, 'Grid tracks', 15, ['css.grid'], [
    teach('Two-dimensional layout', '''
        Grid lays out rows **and** columns:

        ```css
        .layout {
          display: grid;
          grid-template-columns: 250px 1fr;
          gap: 1rem;
        }
        ```

        `fr` is a fraction of the free space. `repeat(3, 1fr)` makes three equal columns. Use grid for page layouts and galleries; flexbox for rows of things.
    '''),
    cread('Three columns', [
        line('.gallery { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.5rem; }', ''),
        line('/* @test div.gallery */', '', ('How many columns?', ['3', '1'], 0, '')),
    ]),
    teach('Spanning', '''
        `grid-column: span 2` stretches an item over two columns; `grid-column: 1 / -1` spans the whole row.
    '''),
    cread('A wide item', [
        line('.gallery .featured { grid-column: span 2; grid-row: span 2; }', '', ('How many cells does it cover?', ['4', '2'], 0, '2 × 2.')),
    ]),
    quiz(
        ('What is 1fr?', ['A share of free space', '1 pixel'], 0, ''),
        ('Grid vs flexbox?', ['Grid: rows and columns; flex: one direction', 'Same thing'], 0, ''),
    ),
    typealong('Dashboard grid', '''
        A four-column dashboard with a wide chart.
    ''', ['css.grid'], cwalks('', [
        ('Four equal columns with a gap', '', '.dash { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; }', '', []),
        ('A chart spanning all columns', '', '.dash .chart { grid-column: 1 / -1; }', '', []),
        ('Test the chart', '', '/* @test div.dash div.chart */', '', []),
    ])),
    cassign('Sidebar grid', '''
        Make `.page` a grid with columns `200px 1fr` and `gap: 2rem`; test `div.page`.
    ''', 'The page resolves to the grid values', '.page { display: grid; grid-template-columns: 200px 1fr; gap: 2rem; }\n/* @test div.page */', ['css.grid'], ['grid-template-columns.']),
], [('What does repeat(3, 1fr) make?', 'Three equal columns.')])

lesson(2, 'Template areas', 15, ['css.areas'], [
    teach('Draw the layout', '''
        Name regions and draw them with strings:

        ```css
        .app {
          display: grid;
          grid-template-columns: 220px 1fr;
          grid-template-areas:
            "header header"
            "side   main"
            "footer footer";
        }
        .app > header { grid-area: header; }
        ```

        Change the strings in a media query to rearrange the whole page.
    '''),
    cread('Areas', [
        line('.app { display: grid; grid-template-areas: "header header" "side main"; }', ''),
        line('.app > header { grid-area: header; }', ''),
        line('.app > main { grid-area: main; }', ''),
        line('/* @test div.app main */', '', ('Which area does main use?', ['main', 'side'], 0, '')),
    ]),
    teach('Line numbers', '''
        Without names you can place by lines: `grid-column: 2 / 4` starts at line 2, ends at line 4.
    '''),
    cread('Placing by lines', [
        line('.board .title { grid-column: 2 / 4; grid-row: 1; }', '', ('How many columns does it span?', ['2', '4'], 0, 'Lines 2 to 4.')),
    ]),
    quiz(
        ('What names a grid item\'s region?', ['grid-area', 'grid-name'], 0, ''),
        ('`grid-column: 1 / 3` spans?', ['2 columns', '3 columns'], 0, ''),
    ),
    typealong('Holy grail layout', '''
        Header, sidebar, main and footer with template areas.
    ''', ['css.areas', 'css.grid'], cwalks('', [
        ('Columns and named areas', '', '.app { display: grid; grid-template-columns: 220px 1fr; grid-template-areas: "header header" "side main" "footer footer"; }', '', []),
        ('Assign each region', '', '.app > header { grid-area: header; }\n.app > aside { grid-area: side; }\n.app > main { grid-area: main; }\n.app > footer { grid-area: footer; }', '', []),
        ('Test the aside', '', '/* @test div.app aside */', '', []),
    ])),
    cassign('Footer area', '''
        Write `.layout > footer { grid-area: footer; }` and test `div.layout footer`.
    ''', 'The footer resolves to the footer area', '.layout > footer { grid-area: footer; }\n/* @test div.layout footer */', ['css.areas'], ['grid-area.']),
], [('Why use grid-template-areas?', 'The layout is readable and easy to rearrange.')])

lesson(3, 'Auto grids', 12, ['css.autogrid'], [
    teach('Responsive without media queries', '''
        ```css
        .cards {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
          gap: 1rem;
        }
        ```

        "As many columns as fit, each at least 240px, sharing the rest." `auto-fill` keeps empty tracks; `auto-fit` collapses them. Extra items create **implicit rows**, sized with `grid-auto-rows`.
    '''),
    cread('Auto-fit cards', [
        line('.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem; }', ''),
        line('.cards { grid-auto-rows: minmax(180px, auto); }', 'Rows at least 180px tall.'),
        line('/* @test section.cards */', '', ('Columns on a 1000px screen?', ['About 4', '1'], 0, '1000 / 240 ≈ 4.')),
    ]),
    teach('Dense packing', '''
        `grid-auto-flow: dense` back-fills holes left by spanning items (great for photo walls).
    '''),
    cread('Dense', [
        line('.wall { display: grid; grid-auto-flow: dense; }', '', ('What does dense fill?', ['Gaps left by bigger items', 'Margins'], 0, '')),
    ]),
    quiz(
        ('What does minmax(240px, 1fr) mean?', ['At least 240px, at most a share', 'Exactly 240px'], 0, ''),
        ('auto-fit vs auto-fill?', ['auto-fit collapses empty tracks', 'Identical'], 0, ''),
    ),
    typealong('Build gallery', '''
        An auto-fitting gallery of build photos.
    ''', ['css.autogrid', 'css.grid'], cwalks('', [
        ('Auto-fit columns of at least 200px', '', '.builds { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 0.75rem; }', '', []),
        ('Square rows and dense packing, then test', '', '.builds { grid-auto-rows: 200px; grid-auto-flow: dense; }\n/* @test div.builds */', '', []),
    ])),
    cassign('Product grid', '''
        Make `.products` a grid with `repeat(auto-fill, minmax(180px, 1fr))` columns; test `div.products`.
    ''', 'The products grid resolves', '.products { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); }\n/* @test div.products */', ['css.autogrid'], ['repeat with auto-fill.']),
], [('How do you make a responsive grid without media queries?', 'repeat(auto-fit, minmax(min, 1fr)).')])
