# CSS Module 12: production architecture.
MOD[0] = 'css-m12'

CONCEPTS.update({
    'css.architecture': 'organising stylesheets',
    'css.utilities': 'utility classes',
    'css.scoping': 'scoping: modules, :where() and nesting',
})

lesson(1, 'Organising CSS', 15, ['css.architecture'], [
    teach('A structure that scales', '''
        Split styles by role and load them in order (or use `@layer`):

        1. **reset**: box-sizing, margins
        2. **tokens**: custom properties
        3. **base**: element defaults (body, a, h1)
        4. **layout**: page grids, containers
        5. **components**: buttons, cards
        6. **utilities**: single-purpose helpers

        Keep specificity flat and low; rules later in the list should win.
    '''),
    cread('Layered architecture', [
        line('@layer reset, tokens, base, layout, components, utilities;', 'Order set once, up front.'),
        line('@layer base { a { color: var(--link); } }', ''),
        line('@layer components { .btn { color: #fff; } }', ''),
        line('/* @test a.btn */', '', ('Which layer wins for a.btn?', ['components', 'base'], 0, '')),
    ]),
    teach('One file per component', '''
        In real projects each component has its own file; a build tool bundles them in layer order.
    '''),
    cread('Base element styles', [
        line('@layer base { body { margin: 0; font-family: system-ui, sans-serif; } }', ''),
        line('@layer base { img { display: block; max-width: 100%; } }', '', ('Which layer?', ['base', 'reset'], 0, '')),
    ]),
    quiz(
        ('Why order stylesheets by role?', ['Predictable overrides', 'Smaller files'], 0, ''),
        ('Where do one-purpose helpers go?', ['Utilities, last', 'Reset, first'], 0, ''),
    ),
    typealong('Starter architecture', '''
        Layers for a new project with one rule each.
    ''', ['css.architecture', 'css.layers'], cwalks('', [
        ('Declare the layers', '', '@layer reset, base, components, utilities;', '', []),
        ('One rule in each', '', '@layer reset { * { box-sizing: border-box; } }\n@layer base { body { line-height: 1.5; } }\n@layer components { .card { padding: 1rem; } }\n@layer utilities { .p-0 { padding: 0; } }', '', []),
        ('Test a card with the p-0 utility', '', '/* @test div.card.p-0 */', '', []),
    ])),
    cassign('Utilities win', '''
        In `@layer components` set `.btn { margin: 8px; }`; in `@layer utilities` set `.m-0 { margin: 0; }` (declare `@layer components, utilities;` first). Test `button.btn.m-0`.
    ''', 'The button resolves to margin 0', '@layer components, utilities;\n@layer components { .btn { margin: 8px; } }\n@layer utilities { .m-0 { margin: 0; } }\n/* @test button.btn.m-0 */', ['css.architecture'], ['Later layer wins.']),
], [('Typical order of CSS layers?', 'Reset, tokens, base, layout, components, utilities.')])

lesson(2, 'Utility classes', 12, ['css.utilities'], [
    teach('Small, single-purpose classes', '''
        Utilities do one thing: `.flex`, `.gap-2`, `.text-center`, `.mt-4`. Frameworks like Tailwind generate thousands of them.

        Pros: fast to build, no naming, consistent spacing. Cons: long class lists, styles in HTML. Many teams mix: components for repeated patterns, utilities for one-off tweaks.
    '''),
    cread('A few utilities', [
        line(':root { --s-2: 0.5rem; --s-4: 1rem; }', ''),
        line('.flex { display: flex; }', ''),
        line('.gap-2 { gap: var(--s-2); }', ''),
        line('.p-4 { padding: var(--s-4); }', ''),
        line('/* @test div.flex.gap-2.p-4 */', '', ('Resolved gap?', ['0.5rem', '2px'], 0, '')),
    ]),
    teach('Tokens keep them consistent', '''
        Utilities that use tokens can't drift off the spacing scale.
    '''),
    cread('Text utilities', [
        line('.text-muted { color: #999; }', ''),
        line('.truncate { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }', '', ('What does truncate add?', ['An ellipsis for long text', 'Wrapping'], 0, '')),
    ]),
    quiz(
        ('What is a utility class?', ['A class that does one small thing', 'A JavaScript helper'], 0, ''),
        ('A downside of utilities?', ['Long class lists in HTML', 'Slower browsers'], 0, ''),
    ),
    typealong('Spacing utilities', '''
        Margin-top utilities on the spacing scale.
    ''', ['css.utilities', 'css.tokens'], cwalks('', [
        ('Spacing tokens', '', ':root { --s-1: 0.25rem; --s-2: 0.5rem; --s-4: 1rem; }', '', []),
        ('Three margin utilities, then test one', '', '.mt-1 { margin-top: var(--s-1); }\n.mt-2 { margin-top: var(--s-2); }\n.mt-4 { margin-top: var(--s-4); }\n/* @test p.mt-4 */', '', []),
    ])),
    cassign('Centre utility', '''
        Write `.center { display: grid; place-items: center; }` and test `div.center`.
    ''', 'The element resolves to the grid centring', '.center { display: grid; place-items: center; }\n/* @test div.center */', ['css.utilities'], ['place-items centres in grid.']),
], [('When are utilities a good fit?', 'For one-off tweaks and fast layout, alongside components for repeated patterns.')])

lesson(3, 'Scoping and nesting', 15, ['css.scoping'], [
    teach('Avoiding collisions', '''
        - **CSS Modules** / framework scoping rename classes per component so names never clash.
        - **Native nesting** groups related rules:

        ```css
        .card {
          padding: 1rem;
          & h3 { margin: 0; }
        }
        ```

        - `:where()` adds **zero** specificity, perfect for defaults that are easy to override: `:where(.prose) a { … }`.
    '''),
    cread('Zero-specificity defaults', [
        line(':where(.prose) p { margin-bottom: 1em; }', ':where() contributes nothing.'),
        line('.tight { margin-bottom: 0; }', ''),
        line('/* @test article.prose p.tight */', '', ('Who wins?', ['.tight', 'the :where rule'], 0, '(0,1,0) beats (0,0,1).')),
    ]),
    teach('Naming conventions', '''
        Without tooling, prefix component classes (`.tms-btn`) and follow BEM so names stay unique.
    '''),
    cread('Prefixed component', [
        line('.tms-card { border-radius: 12px; }', ''),
        line('.tms-card__title { font-weight: 700; }', '', ('Why the prefix?', ['Avoid clashes with other styles', 'Required by browsers'], 0, '')),
    ]),
    quiz(
        ('Specificity added by :where()?', ['Zero', 'Same as its argument'], 0, ''),
        ('What do CSS Modules solve?', ['Class name collisions', 'Slow selectors'], 0, ''),
    ),
    typealong('Overridable prose styles', '''
        Article defaults wrapped in :where() so components can override them easily.
    ''', ['css.scoping', 'css.specificity'], cwalks('', [
        ('Low-specificity prose defaults', '', ':where(.prose) a { color: #6cb6ff; text-decoration: underline; }\n:where(.prose) img { border-radius: 8px; }', '', []),
        ('A component class overrides, then test', '', '.btn { color: #fff; text-decoration: none; }\n/* @test article.prose a.btn */', '', []),
    ])),
    cassign('Where default', '''
        Write `:where(.list) li { padding: 4px; }` and `.compact { padding: 0; }`; test `ul.list li.compact`.
    ''', 'The item resolves to padding 0', ':where(.list) li { padding: 4px; }\n.compact { padding: 0; }\n/* @test ul.list li.compact */', ['css.scoping'], [':where adds no specificity.']),
], [('What is :where() useful for?', 'Writing defaults with zero specificity so they are easy to override.')])
