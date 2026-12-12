# CSS Module 8: design systems.
MOD[0] = 'css-m08'

CONCEPTS.update({
    'css.vars': 'custom properties (CSS variables)',
    'css.tokens': 'design tokens and themes',
    'css.components': 'component styles and variants',
})

lesson(1, 'Custom properties', 15, ['css.vars'], [
    teach('Variables in CSS', '''
        ```css
        :root { --brand: #ff6a00; --radius: 8px; }
        .btn { background: var(--brand); border-radius: var(--radius); }
        ```

        Custom properties start with `--`, are read with `var()`, cascade and inherit like normal properties, and can be changed at runtime (themes, JavaScript). `var(--x, fallback)` supplies a default. The runner's `@test` shows the resolved value.
    '''),
    cread('Resolved values', [
        line(':root { --brand: #ff6a00; --radius: 8px; }', ''),
        line('.btn { background: var(--brand); border-radius: var(--radius); }', ''),
        line('/* @test button.btn */', '', ('Resolved background?', ['#ff6a00', 'var(--brand)'], 0, '')),
    ]),
    teach('Local overrides', '''
        Redefine a variable on a component to change everything that uses it inside: `.btn.danger { --brand: #c00; }`.
    '''),
    cread('Override', [
        line(':root { --brand: #ff6a00; }', ''),
        line('.btn { background: var(--brand); }', ''),
        line('.btn.danger { --brand: #c00; }', ''),
        line('/* @test button.btn.danger */', '', ('Background of a danger button?', ['#c00', '#ff6a00'], 0, '')),
    ]),
    quiz(
        ('How do you read a custom property?', ['var(--name)', '$name'], 0, ''),
        ('Do custom properties cascade?', ['Yes', 'No'], 0, ''),
    ),
    typealong('Brand variables', '''
        Define brand variables and use them in a button.
    ''', ['css.vars'], cwalks('', [
        ('Variables on :root', '', ':root { --accent: #ff6a00; --text: #111; --space: 1rem; }', '', []),
        ('A button using them', '', '.btn { background: var(--accent); color: var(--text); padding: calc(var(--space) / 2) var(--space); }', '', []),
        ('Test the button', '', '/* @test button.btn */', '', []),
    ])),
    cassign('Fallback', '''
        Write `.card { border-color: var(--border, #444); }` (no --border defined) and test `div.card`.
    ''', 'The card resolves to the fallback', '.card { border-color: var(--border, #444); }\n/* @test div.card */', ['css.vars'], ['The second argument is the fallback.']),
], [('What are CSS custom properties?', 'Variables (--name) read with var(), which cascade and can change at runtime.')])

lesson(2, 'Tokens and themes', 15, ['css.tokens'], [
    teach('Design tokens', '''
        **Tokens** name every design decision: colours, spacing, radii, shadows, type sizes. Two layers work well:

        - **primitive** tokens: `--orange-500: #ff6a00`
        - **semantic** tokens: `--color-accent: var(--orange-500)`, `--color-bg`, `--color-text`

        Components use only semantic tokens; themes swap what they point to.
    '''),
    cread('Two layers', [
        line(':root { --orange-500: #ff6a00; --gray-900: #111; --color-accent: var(--orange-500); --color-bg: var(--gray-900); }', ''),
        line('.page { background: var(--color-bg); }', ''),
        line('/* @test body.page */', '', ('Resolved background?', ['#111', 'var(--gray-900)'], 0, 'Variables resolve through both layers.')),
    ]),
    teach('Themes', '''
        A theme is a different set of semantic tokens, applied by a class or attribute: `[data-theme="light"] { --color-bg: #fff; }`.
    '''),
    cread('Light theme class', [
        line(':root { --color-bg: #111; }', ''),
        line('.light { --color-bg: #fafafa; }', ''),
        line('.page { background: var(--color-bg); }', ''),
        line('/* @test body.page.light */', '', ('Background in the light theme?', ['#fafafa', '#111'], 0, '')),
    ]),
    quiz(
        ('What do components use?', ['Semantic tokens', 'Raw hex values'], 0, ''),
        ('How does a theme work?', ['It redefines semantic tokens', 'It rewrites every component'], 0, ''),
    ),
    typealong('Spacing scale', '''
        Spacing tokens on a 4px grid, used by a card.
    ''', ['css.tokens', 'css.vars'], cwalks('', [
        ('Spacing tokens', '', ':root { --space-1: 4px; --space-2: 8px; --space-4: 16px; --space-6: 24px; }', '', []),
        ('A card using them, then test', '', '.card { padding: var(--space-4); margin-bottom: var(--space-6); gap: var(--space-2); }\n/* @test div.card */', '', []),
    ])),
    cassign('Accent theme', '''
        Define `:root { --accent: #ff6a00; }`, `.blue { --accent: #0a84ff; }` and `.link { color: var(--accent); }`; test `a.link.blue`.
    ''', 'The link resolves to #0a84ff', ':root { --accent: #ff6a00; }\n.blue { --accent: #0a84ff; }\n.link { color: var(--accent); }\n/* @test a.link.blue */', ['css.tokens'], ['The class overrides the token.']),
], [('Primitive vs semantic tokens?', 'Primitive: raw values. Semantic: named by purpose and used by components.')])

lesson(3, 'Components and variants', 15, ['css.components'], [
    teach('Predictable component CSS', '''
        Give each component a base class and **variant** modifiers:

        ```css
        .btn { … }
        .btn--primary { … }
        .btn--small { … }
        ```

        (BEM naming: `block__element--modifier`.) Keep specificity flat (single classes), and drive variants with tokens so they stay consistent.
    '''),
    cread('Button variants', [
        line(':root { --accent: #ff6a00; }', ''),
        line('.btn { padding: 0.5rem 1rem; border-radius: 6px; background: #333; color: #fff; }', ''),
        line('.btn--primary { background: var(--accent); }', ''),
        line('.btn--small { padding: 0.25rem 0.5rem; }', ''),
        line('/* @test button.btn.btn--primary.btn--small */', '', ('Padding of a small primary button?', ['0.25rem 0.5rem', '0.5rem 1rem'], 0, '')),
    ]),
    teach('Elements of a component', '''
        Children get their own classes (`.card__title`), avoiding deep descendant selectors.
    '''),
    cread('BEM elements', [
        line('.card__title { font-size: 1.25rem; margin: 0; }', ''),
        line('.card__meta { color: #888; }', '', ('Specificity of .card__title?', ['(0,1,0)', '(0,2,0)'], 0, '')),
    ]),
    quiz(
        ('What does a modifier class do?', ['Adds a variant to a component', 'Removes styles'], 0, ''),
        ('Why keep selectors to one class?', ['Flat specificity is easy to override', 'Shorter files'], 0, ''),
    ),
    typealong('Badge component', '''
        A badge with success and warning variants.
    ''', ['css.components', 'css.vars'], cwalks('', [
        ('Base badge', '', '.badge { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.75rem; background: #444; }', '', []),
        ('Two variants, then test the warning badge', '', '.badge--success { background: #1a7f37; }\n.badge--warning { background: #9a6700; }\n/* @test span.badge.badge--warning */', '', []),
    ])),
    cassign('Ghost button', '''
        Write `.btn { background: #333; border: 0; }` and `.btn--ghost { background: transparent; border: 1px solid #333; }`; test `button.btn.btn--ghost`.
    ''', 'The ghost button resolves to transparent with a border', '.btn { background: #333; border: 0; }\n.btn--ghost { background: transparent; border: 1px solid #333; }\n/* @test button.btn.btn--ghost */', ['css.components'], ['The modifier comes later and overrides.']),
], [('What is BEM?', 'A naming scheme: block__element--modifier.')])
