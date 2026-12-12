# CSS Module 7: responsive design.
MOD[0] = 'css-m07'

CONCEPTS.update({
    'css.media': 'media queries and mobile-first',
    'css.container': 'container queries',
    'css.fluid': 'fluid sizing with clamp',
})

lesson(1, 'Media queries', 15, ['css.media'], [
    teach('Mobile first', '''
        Write the base styles for small screens, then add `min-width` queries as space grows:

        ```css
        .grid { display: grid; gap: 1rem; }
        @media (min-width: 700px) {
          .grid { grid-template-columns: 1fr 1fr; }
        }
        ```

        Other useful features: `(prefers-color-scheme: dark)`, `(prefers-reduced-motion: reduce)`, `(hover: hover)`, `print`. The runner shows each rule with its media condition; `@test` shows base styles only.
    '''),
    cread('Breakpoints', [
        line('.nav { flex-direction: column; }', 'Phones: stacked.'),
        line('@media (min-width: 768px) { .nav { flex-direction: row; } }', 'Tablets and up: a row.'),
        line('/* @test ul.nav */', 'Base (phone) value.', ('Value on a phone?', ['column', 'row'], 0, '')),
    ]),
    teach('Choose breakpoints by content', '''
        Add a breakpoint where **your** layout breaks, not at specific device widths.
    '''),
    cread('Dark mode', [
        line(':root { --bg: #fff; --fg: #111; }', ''),
        line('@media (prefers-color-scheme: dark) { :root { --bg: #111; --fg: #eee; } }', '', ('Who decides dark mode?', ['The user\'s OS setting', 'The website only'], 0, '')),
    ]),
    quiz(
        ('Mobile-first queries use?', ['min-width', 'max-width'], 0, ''),
        ('Where should breakpoints go?', ['Where the layout breaks', 'At iPhone widths'], 0, ''),
    ),
    typealong('Responsive cards', '''
        One column on phones, two on tablets, three on desktops.
    ''', ['css.media', 'css.grid'], cwalks('', [
        ('Base: one column', '', '.cards { display: grid; gap: 1rem; grid-template-columns: 1fr; }', '', []),
        ('Two columns from 640px', '', '@media (min-width: 640px) { .cards { grid-template-columns: 1fr 1fr; } }', '', []),
        ('Three from 1024px, then test the base', '', '@media (min-width: 1024px) { .cards { grid-template-columns: repeat(3, 1fr); } }\n/* @test div.cards */', '', []),
    ])),
    cassign('Hide on print', '''
        Inside `@media print`, set `.nav { display: none; }`. Also write a base `.nav { display: flex; }` and test `nav.nav`.
    ''', 'The base nav resolves to flex', '.nav { display: flex; }\n@media print { .nav { display: none; } }\n/* @test nav.nav */', ['css.media'], ['The test shows base styles.']),
], [('What is mobile-first CSS?', 'Base styles for small screens, then min-width queries for larger ones.')])

lesson(2, 'Container queries', 15, ['css.container'], [
    teach('Respond to the container, not the screen', '''
        A card might sit in a wide main column or a narrow sidebar. **Container queries** style it by its container's size:

        ```css
        .card-wrap { container-type: inline-size; }
        @container (min-width: 400px) {
          .card { display: flex; }
        }
        ```

        Components become truly reusable.
    '''),
    cread('A container', [
        line('.sidebar, .main { container-type: inline-size; }', ''),
        line('@container (min-width: 500px) { .card { grid-template-columns: 120px 1fr; } }', ''),
        line('/* @test aside.sidebar */', '', ('What decides the card layout?', ['The container\'s width', 'The screen width'], 0, '')),
    ]),
    teach('Container units', '''
        `cqi` is 1% of the container's inline size: `font-size: clamp(1rem, 4cqi, 1.5rem)` scales titles with their card.
    '''),
    cread('Container-relative type', [
        line('.card h3 { font-size: clamp(1rem, 5cqi, 1.75rem); }', '', ('What does cqi refer to?', ['The container width', 'The viewport'], 0, '')),
    ]),
    quiz(
        ('What enables container queries on an element?', ['container-type', 'display: container'], 0, ''),
        ('Why prefer container queries for components?', ['They adapt to where they are placed', 'They are faster'], 0, ''),
    ),
    typealong('Adaptive product card', '''
        A card that switches to a horizontal layout in wide containers.
    ''', ['css.container', 'css.media'], cwalks('', [
        ('Make the wrapper a container', '', '.product-wrap { container-type: inline-size; }', '', []),
        ('Stacked by default, side by side when the container is 480px+', '', '.product { display: grid; gap: 0.75rem; }\n@container (min-width: 480px) { .product { grid-template-columns: 160px 1fr; } }', '', []),
        ('Test the base card', '', '/* @test div.product-wrap article.product */', '', []),
    ])),
    cassign('Named container', '''
        Write `.panel { container-type: inline-size; container-name: panel; }` and test `div.panel`.
    ''', 'The panel resolves to both container properties', '.panel { container-type: inline-size; container-name: panel; }\n/* @test div.panel */', ['css.container'], ['Two properties.']),
], [('Container query vs media query?', 'Container queries respond to the parent element\'s size, not the screen.')])

lesson(3, 'Fluid sizing', 12, ['css.fluid'], [
    teach('Smooth instead of steps', '''
        `clamp(min, preferred, max)` scales between limits:

        ```css
        h1 { font-size: clamp(2rem, 1rem + 4vw, 4rem); }
        .section { padding-block: clamp(2rem, 6vw, 6rem); }
        ```

        Mixing `rem` with `vw` in the middle keeps text zoomable. Fluid values reduce the number of breakpoints you need.
    '''),
    cread('Fluid heading', [
        line('h1 { font-size: clamp(2rem, 1rem + 4vw, 4rem); }', ''),
        line('/* @test h1 */', '', ('Largest size?', ['4rem', '4vw'], 0, '')),
    ]),
    teach('min() and max()', '''
        `width: min(100%, 70ch)` = full width on phones, capped on desktops, in one line.
    '''),
    cread('min()', [
        line('.wrap { width: min(100% - 2rem, 1100px); margin-inline: auto; }', '', ('Width on a huge screen?', ['1100px', '100%'], 0, '')),
    ]),
    quiz(
        ('What do clamp\'s three values mean?', ['min, preferred, max', 'top, middle, bottom'], 0, ''),
        ('Why add rem to vw in fluid type?', ['Keeps text zoomable', 'Required syntax'], 0, ''),
    ),
    typealong('Fluid section', '''
        Fluid padding and a capped content width.
    ''', ['css.fluid', 'css.units'], cwalks('', [
        ('Fluid vertical padding', '', '.section { padding-block: clamp(2rem, 8vw, 6rem); }', '', []),
        ('Capped inner width, then test', '', '.section .inner { width: min(100% - 2rem, 960px); margin-inline: auto; }\n/* @test section.section div.inner */', '', []),
    ])),
    cassign('Fluid gap', '''
        Give `.grid` a `gap` of `clamp(0.5rem, 2vw, 1.5rem)`; test `div.grid`.
    ''', 'The grid resolves to the fluid gap', '.grid { gap: clamp(0.5rem, 2vw, 1.5rem); }\n/* @test div.grid */', ['css.fluid'], ['clamp(min, preferred, max).']),
], [('What does clamp() do?', 'Keeps a value between a minimum and a maximum while it scales.')])
