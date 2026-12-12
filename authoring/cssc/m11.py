# CSS Module 11: accessibility.
MOD[0] = 'css-m11'

CONCEPTS.update({
    'css.contrast': 'colour contrast',
    'css.motion': 'reduced motion',
    'css.focus': 'focus styles and hidden content',
})

lesson(1, 'Contrast', 12, ['css.contrast'], [
    teach('Readable for everyone', '''
        WCAG asks for a contrast ratio of at least **4.5:1** for body text and **3:1** for large text and UI parts. Grey-on-grey and orange-on-white often fail. Check with DevTools or a contrast checker.

        Never use colour alone to convey meaning (error states need an icon or text too).
    '''),
    cread('Good pairs', [
        line(':root { --bg: #111; --fg: #eaeaea; --muted: #a0a0a0; }', 'Light grey on near-black passes comfortably.'),
        line('body { background: var(--bg); color: var(--fg); }', ''),
        line('/* @test body */', '', ('Minimum ratio for body text?', ['4.5:1', '2:1'], 0, '')),
    ]),
    teach('Errors with more than colour', '''
        Pair a red border with an icon and a message so colour-blind users get it.
    '''),
    cread('Error state', [
        line('.field--error input { border-color: #ff6b6b; }', ''),
        line('.field--error .msg::before { content: "⚠ "; }', 'An icon as well as colour.', ('Why the icon?', ['Colour alone is not enough', 'Decoration'], 0, '')),
    ]),
    quiz(
        ('WCAG minimum for normal text?', ['4.5:1', '3:1'], 0, ''),
        ('Is red alone enough to mark an error?', ['No', 'Yes'], 0, ''),
    ),
    typealong('Accessible palette', '''
        Text tokens that pass contrast on a dark background.
    ''', ['css.contrast', 'css.vars'], cwalks('', [
        ('Background and text tokens', '', ':root { --bg: #0f0f0f; --text: #f2f2f2; --text-muted: #b3b3b3; }', '', []),
        ('Use them, then test a muted caption', '', 'body { background: var(--bg); color: var(--text); }\n.caption { color: var(--text-muted); }\n/* @test p.caption */', '', []),
    ])),
    cassign('Link colour', '''
        On a dark page, make `a` `color: #8ab4ff` (passes 4.5:1) and test `p a`.
    ''', 'The link resolves to #8ab4ff', 'a { color: #8ab4ff; }\n/* @test p a */', ['css.contrast'], ['A light blue.']),
], [('What contrast ratio does body text need?', 'At least 4.5:1.')])

lesson(2, 'Reduced motion', 12, ['css.motion'], [
    teach('Respect user settings', '''
        Some people get dizzy or ill from motion. They can turn on "reduce motion" in their OS, and CSS can respond:

        ```css
        @media (prefers-reduced-motion: reduce) {
          *, *::before, *::after {
            animation-duration: 0.01ms !important;
            transition-duration: 0.01ms !important;
            scroll-behavior: auto !important;
          }
        }
        ```

        Or the reverse: only add motion inside `(prefers-reduced-motion: no-preference)`.
    '''),
    cread('Motion only when OK', [
        line('.card { transition: none; }', ''),
        line('@media (prefers-reduced-motion: no-preference) { .card { transition: transform 200ms; } }', ''),
        line('/* @test div.card */', 'Base styles have no motion.', ('Default transition?', ['none', '200ms'], 0, '')),
    ]),
    teach('Parallax and autoplay', '''
        Large movement, parallax, and auto-playing carousels are the worst offenders: make them opt-in.
    '''),
    cread('Smooth scroll only if allowed', [
        line('@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }', '', ('When is scrolling smooth?', ['Only when the user has not asked to reduce motion', 'Always'], 0, '')),
    ]),
    quiz(
        ('Which media feature detects the setting?', ['prefers-reduced-motion', 'prefers-motion'], 0, ''),
        ('Safest default?', ['Little or no motion, more when allowed', 'Lots of motion'], 0, ''),
    ),
    typealong('Safe loader', '''
        A spinner that becomes a calm pulse for reduced-motion users.
    ''', ['css.motion', 'css.keyframes'], cwalks('', [
        ('Spinner by default', '', '@keyframes spin { to { transform: rotate(360deg); } }\n.loader { animation: spin 1s linear infinite; }', '', []),
        ('Slower, gentler version for reduced motion, then test', '', '@media (prefers-reduced-motion: reduce) { .loader { animation-duration: 3s; } }\n/* @test div.loader */', '', []),
    ])),
    cassign('No smooth scroll', '''
        Write `html { scroll-behavior: auto; }` and, inside `@media (prefers-reduced-motion: no-preference)`, `html { scroll-behavior: smooth; }`; test `html`.
    ''', 'html resolves to auto', 'html { scroll-behavior: auto; }\n@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }\n/* @test html */', ['css.motion'], ['Base is auto.']),
], [('How do you respect reduced-motion users?', 'Use the prefers-reduced-motion media query to reduce or remove animation.')])

lesson(3, 'Focus and hidden content', 12, ['css.focus'], [
    teach('Visible focus, clever hiding', '''
        - Always show focus: `:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }`
        - `display: none` / `visibility: hidden` hide from **everyone**, including screen readers
        - a **visually-hidden** class hides text on screen but keeps it for screen readers (icon button labels, skip links)
    '''),
    cread('Visually hidden', [
        line('.sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }', 'The standard pattern.'),
        line('/* @test span.sr-only */', '', ('Can screen readers read it?', ['Yes', 'No'], 0, '')),
    ]),
    teach('Skip link reveal', '''
        Skip links are visually hidden until focused, then slide into view.
    '''),
    cread('Skip link', [
        line('.skip { position: absolute; left: -999px; }', ''),
        line('.skip:focus { left: 1rem; top: 1rem; }', '', ('When is it visible?', ['When focused', 'Always'], 0, '')),
    ]),
    quiz(
        ('Does display: none hide from screen readers?', ['Yes', 'No'], 0, ''),
        ('How do you hide text visually but keep it for screen readers?', ['A visually-hidden (sr-only) class', 'display: none'], 0, ''),
    ),
    typealong('Focus ring system', '''
        A consistent, high-contrast focus ring.
    ''', ['css.focus', 'css.states'], cwalks('', [
        ('A focus token', '', ':root { --focus: #ffb000; }', '', []),
        ('Focus-visible ring on everything, then test', '', ':focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }\n/* @test a */', 'The test shows the resting state, so outline does not appear.', []),
    ])),
    cassign('Hidden label', '''
        Write the `.visually-hidden` class with `position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0);` and test `span.visually-hidden`.
    ''', 'The class resolves to those values', '.visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }\n/* @test span.visually-hidden */', ['css.focus'], ['The sr-only pattern.']),
], [('display:none vs visually hidden?', 'display:none hides from everyone; visually hidden keeps it for screen readers.')])
