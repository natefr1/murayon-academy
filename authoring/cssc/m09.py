# CSS Module 9: animation.
MOD[0] = 'css-m09'

CONCEPTS.update({
    'css.states': 'interaction states: hover, focus-visible, active',
    'css.transitions': 'transitions',
    'css.keyframes': 'keyframe animations',
})

lesson(1, 'Interaction states', 12, ['css.states'], [
    teach('Feedback', '''
        Pseudo-classes style elements by state:

        - `:hover` (pointer over), `:active` (being pressed)
        - `:focus-visible` (keyboard focus: always style it)
        - `:disabled`, `:checked`, `:invalid` for forms

        Every interactive element needs visible hover and focus states. (The runner's @test shows the resting state; the state rules are listed with their specificity.)
    '''),
    cread('Button states', [
        line('.btn { background: #333; }', ''),
        line('.btn:hover { background: #444; }', ''),
        line('.btn:focus-visible { outline: 3px solid #ff6a00; outline-offset: 2px; }', ''),
        line('.btn:active { transform: translateY(1px); }', '', ('Specificity of .btn:hover?', ['(0,2,0)', '(0,1,0)'], 0, 'Pseudo-classes count as classes.')),
    ]),
    teach('Form states', '''
        `input:invalid` and `:user-invalid` highlight errors; `:checked` styles toggles.
    '''),
    cread('Invalid input', [
        line('input:user-invalid { border-color: #c00; }', 'Only after the user interacted.', ('Why :user-invalid instead of :invalid?', ['It waits for interaction', 'Older browsers'], 0, '')),
    ]),
    quiz(
        ('Which state shows keyboard focus?', [':focus-visible', ':hover'], 0, ''),
        ('Should you remove focus outlines?', ['No: style them', 'Yes'], 0, ''),
    ),
    typealong('Link states', '''
        Links with hover and focus styles.
    ''', ['css.states'], cwalks('', [
        ('Resting link', '', 'a { color: #6cb6ff; text-decoration: none; }', '', []),
        ('Hover and focus states', '', 'a:hover { text-decoration: underline; }\na:focus-visible { outline: 2px solid currentColor; outline-offset: 2px; }', '', []),
        ('Test the resting link', '', '/* @test nav a */', '', []),
    ])),
    cassign('Disabled', '''
        Write `.btn { opacity: 1; }` and `.btn:disabled { opacity: 0.5; cursor: not-allowed; }`, then test `button.btn`.
    ''', 'The resting button resolves to opacity 1', '.btn { opacity: 1; }\n.btn:disabled { opacity: 0.5; cursor: not-allowed; }\n/* @test button.btn */', ['css.states'], ['@test shows the resting state.']),
], [('Which state must every interactive element style?', 'Focus (:focus-visible).')])

lesson(2, 'Transitions', 12, ['css.transitions'], [
    teach('Smooth changes', '''
        A transition animates a property when it changes:

        ```css
        .btn { transition: background-color 150ms ease, transform 150ms ease; }
        ```

        Keep UI transitions short (100-300ms). Animate `transform` and `opacity` where possible: they're cheap for the browser (Module 13).
    '''),
    cread('Transition', [
        line('.card { transition: transform 200ms ease-out, box-shadow 200ms ease-out; }', ''),
        line('.card:hover { transform: translateY(-4px); }', ''),
        line('/* @test div.card */', '', ('Duration?', ['200ms', '2s'], 0, '')),
    ]),
    teach('Easing', '''
        `ease-out` starts fast and settles (good for things appearing); `ease-in` for leaving; `cubic-bezier()` for custom curves.
    '''),
    cread('Custom easing', [
        line('.menu { transition: opacity 180ms cubic-bezier(0.2, 0.8, 0.2, 1); }', '', ('Which property animates?', ['opacity', 'all'], 0, '')),
    ]),
    quiz(
        ('Good duration for UI transitions?', ['100-300ms', '2-3s'], 0, ''),
        ('Cheapest properties to animate?', ['transform and opacity', 'width and height'], 0, ''),
    ),
    typealong('Hover lift', '''
        A card that lifts on hover.
    ''', ['css.transitions', 'css.states'], cwalks('', [
        ('Transition on transform', '', '.tile { transition: transform 150ms ease-out; }', '', []),
        ('Lift on hover, then test the resting tile', '', '.tile:hover { transform: translateY(-3px) scale(1.02); }\n/* @test div.tile */', '', []),
    ])),
    cassign('Fade', '''
        Give `.toast` `opacity: 0` and `transition: opacity 250ms ease`; test `div.toast`.
    ''', 'The toast resolves to both values', '.toast { opacity: 0; transition: opacity 250ms ease; }\n/* @test div.toast */', ['css.transitions'], ['transition: property duration easing.']),
], [('What does a CSS transition do?', 'Animates a property smoothly when its value changes.')])

lesson(3, 'Keyframes', 15, ['css.keyframes'], [
    teach('Multi-step animations', '''
        ```css
        @keyframes spin { to { transform: rotate(360deg); } }
        .loader { animation: spin 1s linear infinite; }
        ```

        `animation` = name, duration, timing, iteration count (plus delay, direction, fill-mode). Use sparingly: loaders, attention cues, playful details.
    '''),
    cread('A loader', [
        line('@keyframes spin { to { transform: rotate(360deg); } }', 'Listed as an at-rule.'),
        line('.loader { animation: spin 1s linear infinite; }', ''),
        line('/* @test div.loader */', '', ('How many times does it run?', ['Forever', 'Once'], 0, '')),
    ]),
    teach('Pulse', '''
        Percent keyframes give several steps: `0%, 100% { opacity: 1 } 50% { opacity: 0.4 }`.
    '''),
    cread('Pulse', [
        line('@keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.4; } }', ''),
        line('.live-dot { animation: pulse 1.5s ease-in-out infinite; }', '', ('Lowest opacity?', ['0.4', '0'], 0, '')),
    ]),
    quiz(
        ('What does infinite mean in an animation?', ['It repeats forever', 'It runs fast'], 0, ''),
        ('Where are animation steps defined?', ['@keyframes', '@media'], 0, ''),
    ),
    typealong('Rev counter needle', '''
        A needle that sweeps up and back.
    ''', ['css.keyframes', 'css.transitions'], cwalks('', [
        ('Keyframes for the sweep', '', '@keyframes rev { 0% { transform: rotate(-120deg); } 60% { transform: rotate(90deg); } 100% { transform: rotate(-120deg); } }', '', []),
        ('Apply it, then test', '', '.needle { transform-origin: bottom center; animation: rev 2s ease-in-out infinite; }\n/* @test div.needle */', '', []),
    ])),
    cassign('Bounce once', '''
        Write `@keyframes pop { from { transform: scale(0.8); } to { transform: scale(1); } }` and `.badge { animation: pop 300ms ease-out 1; }`; test `span.badge`.
    ''', 'The badge resolves to the animation', '@keyframes pop { from { transform: scale(0.8); } to { transform: scale(1); } }\n.badge { animation: pop 300ms ease-out 1; }\n/* @test span.badge */', ['css.keyframes'], ['Iteration count 1.']),
], [('Transition vs keyframe animation?', 'Transitions animate between two states; keyframes define multi-step animations that can loop.')])
