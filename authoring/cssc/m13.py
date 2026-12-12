# CSS Module 13: interface performance.
MOD[0] = 'css-m13'

CONCEPTS.update({
    'css.pipeline': 'the rendering pipeline: style, layout, paint, composite',
    'css.cheap': 'cheap animations and will-change',
    'css.capstone': 'a complete, performant page stylesheet',
})

lesson(1, 'The rendering pipeline', 15, ['css.pipeline'], [
    teach('What the browser does each frame', '''
        1. **Style**: match selectors, compute values
        2. **Layout**: work out sizes and positions
        3. **Paint**: fill pixels (text, colours, shadows)
        4. **Composite**: combine layers on the GPU

        Changing `width`, `top` or `font-size` triggers layout → paint → composite. Changing `color` triggers paint. Changing `transform` or `opacity` can skip straight to composite. At 60 fps you have ~16 ms per frame.
    '''),
    cread('Expensive vs cheap', [
        line('.slow:hover { width: 320px; }', 'Layout + paint every frame of an animation.'),
        line('.fast:hover { transform: scale(1.05); }', 'Composite only.'),
        line('/* @test div.fast */', '', ('Which is cheaper to animate?', ['transform', 'width'], 0, '')),
    ]),
    teach('Containment', '''
        `contain: content` tells the browser a widget's layout doesn't affect the rest of the page; `content-visibility: auto` skips rendering off-screen sections.
    '''),
    cread('Skipping off-screen work', [
        line('.section { content-visibility: auto; contain-intrinsic-size: auto 800px; }', 'Reserve an estimated height.', ('What is skipped?', ['Rendering sections that are off screen', 'Downloading CSS'], 0, '')),
    ]),
    quiz(
        ('Which change avoids layout?', ['transform', 'height'], 0, ''),
        ('Time budget per frame at 60 fps?', ['About 16 ms', 'About 100 ms'], 0, ''),
    ),
    typealong('Long page', '''
        Lazy rendering for long sections.
    ''', ['css.pipeline'], cwalks('', [
        ('Skip rendering off-screen sections', '', '.feed-item { content-visibility: auto; contain-intrinsic-size: auto 400px; }', '', []),
        ('Contain a complex widget, then test', '', '.chart { contain: content; }\n/* @test div.chart */', '', []),
    ])),
    cassign('Contain the card', '''
        Give `.card` `contain: layout paint`; test `article.card`.
    ''', 'The card resolves to the containment', '.card { contain: layout paint; }\n/* @test article.card */', ['css.pipeline'], ['contain: layout paint.']),
], [('Four stages of rendering?', 'Style, layout, paint, composite.')])

lesson(2, 'Cheap animations', 12, ['css.cheap'], [
    teach('Animate transform and opacity', '''
        - Slide with `transform: translateX()`, not `left`
        - Fade with `opacity`, not `visibility` toggles in a loop
        - Grow with `scale`, not `width/height`
        - `will-change: transform` hints the browser to create a layer ahead of time: use on a few elements only, right before animating

        Measure with the DevTools Performance panel.
    '''),
    cread('Slide-in drawer', [
        line('.drawer { transform: translateX(-100%); transition: transform 250ms ease-out; }', ''),
        line('.drawer.open { transform: translateX(0); }', ''),
        line('/* @test aside.drawer */', '', ('Which property moves it?', ['transform', 'left'], 0, '')),
    ]),
    teach('will-change sparingly', '''
        Every promoted layer costs memory. Add `will-change` to the few things that truly animate often.
    '''),
    cread('Hinting', [
        line('.ticker { will-change: transform; }', '', ('Should every element get will-change?', ['No', 'Yes'], 0, '')),
    ]),
    quiz(
        ('Slide a panel with?', ['transform', 'left'], 0, ''),
        ('Cost of will-change everywhere?', ['Memory for many layers', 'None'], 0, ''),
    ),
    typealong('Toast animation', '''
        A toast that slides up and fades in using only cheap properties.
    ''', ['css.cheap', 'css.transitions'], cwalks('', [
        ('Hidden state below the screen', '', '.toast { opacity: 0; transform: translateY(16px); transition: opacity 200ms, transform 200ms; }', '', []),
        ('Shown state, then test the hidden one', '', '.toast.show { opacity: 1; transform: translateY(0); }\n/* @test div.toast */', '', []),
    ])),
    cassign('Scale, not size', '''
        Write `.thumb { transition: transform 150ms; }` and `.thumb:hover { transform: scale(1.05); }`; test `img.thumb`.
    ''', 'The thumbnail resolves to the transition', '.thumb { transition: transform 150ms; }\n.thumb:hover { transform: scale(1.05); }\n/* @test img.thumb */', ['css.cheap'], ['Animate transform.']),
], [('Which properties are cheapest to animate?', 'transform and opacity.')])

lesson(3, 'Capstone: shop stylesheet', 20, ['css.capstone'], [
    teach('Everything together', '''
        Style the Trinity Motorsport landing page from the HTML course: layered architecture, tokens with a theme, a responsive grid, accessible focus and contrast, cheap hover motion that respects reduced motion.
    '''),
    cread('Tokens', [
        line(':root { --bg: #0e0e0e; --text: #f2f2f2; --accent: #ff6a00; --radius: 10px; }', ''),
        line('.btn { background: var(--accent); border-radius: var(--radius); }', ''),
        line('/* @test a.btn */', '', ('Resolved radius?', ['10px', 'var(--radius)'], 0, '')),
    ]),
    teach('Review checklist', '''
        Low specificity, tokens instead of raw values, visible focus, contrast ≥ 4.5:1, mobile-first layout, motion only when allowed, transform/opacity animations.
    '''),
    cread('Mobile first', [
        line('.products { display: grid; gap: 1rem; }', ''),
        line('@media (min-width: 720px) { .products { grid-template-columns: repeat(3, 1fr); } }', '', ('Columns on a phone?', ['1', '3'], 0, '')),
    ]),
    quiz(
        ('Where do raw colour values belong?', ['In tokens', 'In every component'], 0, ''),
        ('First layout to write?', ['The mobile one', 'The desktop one'], 0, ''),
    ),
    typealong('TMS stylesheet', '''
        A complete small stylesheet: layers, tokens, base, layout, components and a test of the primary button.
    ''', ['css.capstone', 'css.layers', 'css.tokens', 'css.autogrid', 'css.focus', 'css.motion', 'css.cheap'], cwalks('', [
        ('Layers and tokens', '', '@layer reset, base, layout, components;\n:root { --bg: #0e0e0e; --text: #f2f2f2; --accent: #ff6a00; --radius: 10px; --space: 1rem; }', '', []),
        ('Reset and base', '', '@layer reset { *, *::before, *::after { box-sizing: border-box; } body { margin: 0; } }\n@layer base { body { background: var(--bg); color: var(--text); font-family: system-ui, sans-serif; line-height: 1.6; } :focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; } }', '', []),
        ('Layout: an auto-fit product grid', '', '@layer layout { .products { display: grid; gap: var(--space); grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); } }', '', []),
        ('Components: card and button with motion only when allowed', '', '@layer components { .card { background: #1a1a1a; border-radius: var(--radius); padding: var(--space); } .btn { background: var(--accent); color: #111; border-radius: var(--radius); padding: 0.5rem 1rem; } }\n@media (prefers-reduced-motion: no-preference) { .card { transition: transform 150ms ease-out; } }', '', []),
        ('Test the primary button', '', '/* @test main section a.btn */', '', []),
    ])),
    cassign('Card hover', '''
        Using tokens `--radius: 12px` and `--surface: #1a1a1a` on `:root`, write `.card { background: var(--surface); border-radius: var(--radius); }` and test `article.card`.
    ''', 'The card resolves to the token values', ':root { --radius: 12px; --surface: #1a1a1a; }\n.card { background: var(--surface); border-radius: var(--radius); }\n/* @test article.card */', ['css.capstone'], ['var() resolves through :root.']),
], [('What makes a production stylesheet maintainable?', 'Layers, tokens, flat specificity and accessible defaults.')])
