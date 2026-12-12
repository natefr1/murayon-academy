# CSS Module 10: advanced visuals.
MOD[0] = 'css-m10'

CONCEPTS.update({
    'css.gradients': 'gradients and shadows',
    'css.transforms': '2D and 3D transforms',
    'css.filters': 'filters, blend modes and masks',
})

lesson(1, 'Gradients and shadows', 12, ['css.gradients'], [
    teach('Depth without images', '''
        - `linear-gradient(135deg, #ff6a00, #c00)`
        - `radial-gradient(circle at top, #333, #111)`
        - `box-shadow: 0 4px 12px rgb(0 0 0 / 0.3)` (x, y, blur, colour); several shadows separated by commas
        - `text-shadow` for glowing text

        Gradients are images, so they go in `background` / `background-image`.
    '''),
    cread('Hero background', [
        line('.hero { background: linear-gradient(135deg, #1a1a1a, #3a1500); }', ''),
        line('.card { box-shadow: 0 1px 2px rgb(0 0 0 / 0.2), 0 8px 24px rgb(0 0 0 / 0.25); }', 'Two layered shadows look natural.'),
        line('/* @test div.card */', '', ('How many shadows?', ['2', '1'], 0, '')),
    ]),
    teach('Gradient text', '''
        `background: linear-gradient(…); background-clip: text; color: transparent;` paints text with a gradient.
    '''),
    cread('Gradient text', [
        line('.logo { background: linear-gradient(90deg, #ff6a00, #ffd000); background-clip: text; color: transparent; }', '', ('Why color: transparent?', ['So the gradient behind shows through', 'To hide the logo'], 0, '')),
    ]),
    quiz(
        ('Which property holds a gradient?', ['background', 'color'], 0, ''),
        ('Order of box-shadow values?', ['x y blur colour', 'colour blur x y'], 0, ''),
    ),
    typealong('Glow button', '''
        A gradient button with a coloured glow.
    ''', ['css.gradients'], cwalks('', [
        ('Gradient background', '', '.cta { background: linear-gradient(90deg, #ff6a00, #ff2d55); color: #fff; }', '', []),
        ('Glow shadow, then test', '', '.cta { box-shadow: 0 0 24px rgb(255 106 0 / 0.5); }\n/* @test a.cta */', '', []),
    ])),
    cassign('Soft card', '''
        Give `.panel` `background: radial-gradient(circle at top, #2a2a2a, #111)` and `box-shadow: 0 10px 30px rgb(0 0 0 / 0.4)`; test `div.panel`.
    ''', 'The panel resolves to both values', '.panel { background: radial-gradient(circle at top, #2a2a2a, #111); box-shadow: 0 10px 30px rgb(0 0 0 / 0.4); }\n/* @test div.panel */', ['css.gradients'], ['Two declarations.']),
], [('How do you layer two shadows?', 'Separate them with a comma in box-shadow.')])

lesson(2, 'Transforms', 12, ['css.transforms'], [
    teach('Move, rotate, scale', '''
        `transform` changes how an element is drawn without affecting layout:

        - `translate(10px, -4px)`, `rotate(15deg)`, `scale(1.1)`, `skew(-10deg)`
        - order matters: they apply right to left
        - `transform-origin` sets the pivot
        - 3D: `perspective(800px) rotateY(20deg)`

        Individual properties also exist: `rotate: 15deg; scale: 1.1;`.
    '''),
    cread('Tilted card', [
        line('.card { transform: perspective(800px) rotateY(-12deg); transform-origin: left center; }', ''),
        line('/* @test div.card */', '', ('Does transform change the page layout?', ['No, only drawing', 'Yes'], 0, '')),
    ]),
    teach('Centring with translate', '''
        `position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);` centres an element of unknown size.
    '''),
    cread('Absolute centring', [
        line('.modal { position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); }', '', ('Why -50%?', ['Shift back by half its own size', 'Half the screen'], 0, '')),
    ]),
    quiz(
        ('Does transform affect surrounding layout?', ['No', 'Yes'], 0, ''),
        ('What sets the pivot point?', ['transform-origin', 'transform-pivot'], 0, ''),
    ),
    typealong('Speedometer dial', '''
        A dial needle rotated around its base.
    ''', ['css.transforms'], cwalks('', [
        ('Pivot at the bottom centre', '', '.needle { transform-origin: 50% 100%; }', '', []),
        ('Rotate to 120 km/h, then test', '', '.needle { transform: rotate(35deg); }\n/* @test div.needle */', '', []),
    ])),
    cassign('Skewed label', '''
        Give `.tag` `transform: skewX(-12deg)`; test `span.tag`.
    ''', 'The tag resolves to the skew', '.tag { transform: skewX(-12deg); }\n/* @test span.tag */', ['css.transforms'], ['skewX.']),
], [('How do you centre an element of unknown size absolutely?', 'top/left 50% plus transform: translate(-50%, -50%).')])

lesson(3, 'Filters and blending', 12, ['css.filters'], [
    teach('Photo-editing in CSS', '''
        - `filter: blur(4px) grayscale(1) brightness(0.8) drop-shadow(…)`
        - `backdrop-filter: blur(12px)` blurs what's **behind** an element (frosted glass)
        - `mix-blend-mode: multiply`
        - `mask-image: linear-gradient(black, transparent)` fades an element out

        Filters can be expensive on large areas; use them thoughtfully.
    '''),
    cread('Frosted header', [
        line('.glass { background: rgb(20 20 20 / 0.6); backdrop-filter: blur(12px); }', ''),
        line('.thumb:hover { filter: none; }', ''),
        line('.thumb { filter: grayscale(1); }', ''),
        line('/* @test img.thumb */', '', ('Resting filter?', ['grayscale(1)', 'none'], 0, '@test shows the resting state.')),
    ]),
    teach('Fade masks', '''
        A gradient mask fades the bottom of long text previews.
    '''),
    cread('Fade out', [
        line('.preview { mask-image: linear-gradient(to bottom, black 60%, transparent); }', '', ('What becomes transparent?', ['The bottom', 'The top'], 0, '')),
    ]),
    quiz(
        ('What does backdrop-filter blur?', ['What is behind the element', 'The element itself'], 0, ''),
        ('Concern with heavy filters?', ['Rendering cost', 'They are invalid CSS'], 0, ''),
    ),
    typealong('Gallery hover', '''
        Thumbnails that are muted until hovered.
    ''', ['css.filters', 'css.transitions'], cwalks('', [
        ('Muted thumbnails with a transition', '', '.gallery img { filter: grayscale(0.8) brightness(0.8); transition: filter 200ms; }', '', []),
        ('Full colour on hover, then test', '', '.gallery img:hover { filter: none; }\n/* @test div.gallery img */', '', []),
    ])),
    cassign('Glass card', '''
        Give `.overlay` `backdrop-filter: blur(8px)` and `background: rgb(0 0 0 / 0.4)`; test `div.overlay`.
    ''', 'The overlay resolves to both values', '.overlay { backdrop-filter: blur(8px); background: rgb(0 0 0 / 0.4); }\n/* @test div.overlay */', ['css.filters'], ['backdrop-filter.']),
], [('filter vs backdrop-filter?', 'filter affects the element; backdrop-filter affects what is behind it.')])
