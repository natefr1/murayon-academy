# CSS Module 4: typography.
MOD[0] = 'css-m04'

CONCEPTS.update({
    'css.fonts': 'font families, stacks and web fonts',
    'css.typescale': 'type scales and hierarchy',
    'css.readability': 'line length, line height and spacing',
})

lesson(1, 'Fonts', 12, ['css.fonts'], [
    teach('Font stacks', '''
        `font-family` lists fonts in order of preference, ending with a generic family:

        ```css
        body { font-family: Inter, "Segoe UI", system-ui, sans-serif; }
        ```

        Web fonts load with `@font-face` (or a service like Google Fonts). Use `font-display: swap` so text shows immediately in a fallback font, and load only the weights you use.
    '''),
    cread('A system stack', [
        line('body { font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }', 'Fast: no download.'),
        line('code { font-family: ui-monospace, Consolas, monospace; }', ''),
        line('/* @test body p code */', '', ('Which family applies to code?', ['The monospace stack', 'system-ui'], 0, '')),
    ]),
    teach('@font-face', '''
        Self-hosting a font: name it, point to the file, describe its weight.
    '''),
    cread('Self-hosted font', [
        line('@font-face { font-family: "Rotary"; src: url(rotary.woff2) format("woff2"); font-weight: 700; font-display: swap; }', 'The runner lists at-rules by name.'),
        line('h1 { font-family: Rotary, sans-serif; }', '', ('What shows while the font loads?', ['The fallback font', 'Nothing'], 0, 'font-display: swap.')),
    ]),
    quiz(
        ('Why end a stack with a generic family?', ['There is always a fallback', 'It is required syntax'], 0, ''),
        ('What does font-display: swap do?', ['Shows fallback text until the font loads', 'Swaps fonts on hover'], 0, ''),
    ),
    typealong('Type setup', '''
        A body font stack and a heading font.
    ''', ['css.fonts'], cwalks('', [
        ('Body stack', '', 'body { font-family: Inter, system-ui, sans-serif; }', '', []),
        ('Headings use a display font with a fallback', '', 'h1, h2, h3 { font-family: "Archivo Black", Impact, sans-serif; }', '', []),
        ('Test an h2', '', '/* @test body h2 */', '', []),
    ])),
    cassign('Mono numbers', '''
        Style `.lap-time` with `font-family: ui-monospace, monospace` and `font-variant-numeric: tabular-nums`; test `span.lap-time`.
    ''', 'The lap time resolves to both properties', '.lap-time { font-family: ui-monospace, monospace; font-variant-numeric: tabular-nums; }\n/* @test span.lap-time */', ['css.fonts'], ['tabular-nums aligns digits.']),
], [('What is a font stack?', 'A prioritised list of fonts ending in a generic family.')])

lesson(2, 'Type scale', 12, ['css.typescale'], [
    teach('Consistent sizes', '''
        Pick a **scale**: each step multiplies by a ratio (1.25 is common). With a 1rem base: 1, 1.25, 1.563, 1.953, 2.441rem. Store them as custom properties (Module 8) and reuse.

        Hierarchy also comes from **weight**, **colour** and **spacing**, not only size.
    '''),
    cread('A 1.25 scale', [
        line('h1 { font-size: 2.441rem; }', ''),
        line('h2 { font-size: 1.953rem; }', ''),
        line('h3 { font-size: 1.563rem; }', ''),
        line('small { font-size: 0.8rem; }', '', ('Ratio between steps?', ['1.25', '2'], 0, '')),
    ]),
    teach('Weight and colour', '''
        A secondary line can be the same size but lighter and greyer: `color: #999; font-weight: 400`.
    '''),
    cread('Secondary text', [
        line('.subtitle { font-size: 1rem; font-weight: 400; color: #999; letter-spacing: 0.02em; }', '', ('How is hierarchy shown?', ['Colour and weight', 'Size only'], 0, '')),
    ]),
    quiz(
        ('What is a type scale?', ['Sizes related by a fixed ratio', 'A font file'], 0, ''),
        ('Other hierarchy tools besides size?', ['Weight, colour, spacing', 'None'], 0, ''),
    ),
    typealong('Heading scale', '''
        h1 and h2 on a 1.333 scale with tight line height.
    ''', ['css.typescale', 'css.fonts'], cwalks('', [
        ('h1 at 2.369rem', '', 'h1 { font-size: 2.369rem; line-height: 1.1; }', '', []),
        ('h2 at 1.777rem', '', 'h2 { font-size: 1.777rem; line-height: 1.2; }', '', []),
        ('Test an h2', '', '/* @test h2 */', '', []),
    ])),
    cassign('Caption style', '''
        Style `figcaption` with `font-size: 0.875rem` and `color: #888`; test `figure figcaption`.
    ''', 'The caption resolves to both values', 'figcaption { font-size: 0.875rem; color: #888; }\n/* @test figure figcaption */', ['css.typescale'], ['Smaller and greyer.']),
], [('How do you build a type scale?', 'Multiply a base size by a fixed ratio for each step.')])

lesson(3, 'Readability', 12, ['css.readability'], [
    teach('Comfortable reading', '''
        - **line length**: 45-75 characters (`max-width: 65ch`)
        - **line height**: ~1.5 for body text, tighter for headings
        - **paragraph spacing**: `margin-block` between paragraphs
        - **contrast**: dark grey on white or light grey on dark (Module 11)
        - don't justify text on the web; ragged right reads better
    '''),
    cread('Article text', [
        line('.prose { max-width: 65ch; line-height: 1.6; }', ''),
        line('.prose p { margin-block: 0 1em; }', 'Space after each paragraph.'),
        line('/* @test article.prose p */', '', ('Does p get line-height from .prose?', ['Not in the test (inheritance is not simulated), but in a browser yes', 'No'], 0, 'line-height is inherited by children.')),
    ]),
    teach('Long words', '''
        `overflow-wrap: anywhere` stops long URLs from breaking layouts; `hyphens: auto` helps narrow columns.
    '''),
    cread('Wrapping', [
        line('.prose { overflow-wrap: anywhere; hyphens: auto; }', '', ('What problem does it solve?', ['Long words breaking the layout', 'Font loading'], 0, '')),
    ]),
    quiz(
        ('Comfortable line length?', ['45-75 characters', '150 characters'], 0, ''),
        ('Body line height?', ['About 1.5', '1.0'], 0, ''),
    ),
    typealong('Blog post typography', '''
        A readable article column with spaced paragraphs.
    ''', ['css.readability', 'css.units'], cwalks('', [
        ('Column width and line height', '', '.post { max-width: 68ch; margin: 0 auto; line-height: 1.65; }', '', []),
        ('Paragraph spacing and wrapping', '', '.post p { margin: 0 0 1.25em; overflow-wrap: anywhere; }', '', []),
        ('Test a paragraph in a post', '', '/* @test article.post p */', '', []),
    ])),
    cassign('Comfortable notes', '''
        Style `.notes` with `max-width: 60ch` and `line-height: 1.5`; test `div.notes`.
    ''', 'The notes resolve to both values', '.notes { max-width: 60ch; line-height: 1.5; }\n/* @test div.notes */', ['css.readability'], ['ch units for line length.']),
], [('How wide should a text column be?', 'About 45-75 characters.')])
