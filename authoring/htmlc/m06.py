# HTML Module 6: accessibility.
MOD[0] = 'html-m06'

CONCEPTS.update({
    'html.a11y': 'accessibility basics and screen readers',
    'html.keyboard': 'keyboard navigation and focus',
    'html.aria': 'ARIA: when and how',
})

lesson(1, 'Built for everyone', 12, ['html.a11y'], [
    teach('Accessibility first', '''
        Around 1 in 6 people has a disability. Screen readers read the DOM aloud and let people jump between headings, landmarks, links and form fields. Most accessibility comes from **correct HTML**:

        - real headings in order, landmarks, lists
        - alt text, labels, captions
        - real `<button>` and `<a>` instead of clickable `<div>`s
        - `lang` on `<html>`

        It also helps SEO, mobile users and everyone in bright sunlight.
    '''),
    sread('Screen-reader view', [
        line(page('<header><h1>TMS</h1></header>\n<main>\n  <h2>Parts</h2>\n  <ul><li><a href="/seals">Apex seals</a></li></ul>\n</main>'), 'The outline is close to what a screen reader user navigates.', ('Can they jump by headings?', ['Yes', 'No'], 0, '')),
    ], output='title: Page\nheader\n  h1: TMS\nmain\n  h2: Parts\n  ul\n    li: Apex seals (-> /seals)'),
    teach('Heading order', '''
        Don't skip levels (h1 → h3). People use headings like a table of contents.
    '''),
    sread('A skipped level', [
        line(page('<h1>Builds</h1>\n<h3>RX-7</h3>'), 'h2 is missing: fix the level, then style it with CSS.', ('What should the h3 be?', ['h2', 'h4'], 0, '')),
    ], output='title: Page\nh1: Builds\nh3: RX-7'),
    quiz(
        ('Where does most accessibility come from?', ['Correct semantic HTML', 'ARIA attributes'], 0, ''),
        ('Why use <button> instead of a clickable <div>?', ['Keyboard and screen-reader support for free', 'Looks'], 0, ''),
    ),
    typealong('Accessible card', '''
        ```
        title: Page
        article
          h2: Big brake kit
          img: Red six-piston caliper
          p: Fits S13 and S14.
          a: Add big brake kit to cart -> /cart/bbk
        ```
    ''', ['html.a11y', 'html.sections'], [
        walk('An article with a heading and an image with alt text', '', '', '<article>\n  <h2>Big brake kit</h2>\n  <img src="bbk.jpg" alt="Red six-piston caliper">', '', [out('card', 'title: Page\narticle\n  h2: Big brake kit\n  img: Red six-piston caliper')]),
        walk('Description and a link whose text makes sense alone', '', '', '  <p>Fits S13 and S14.</p>\n  <a href="/cart/bbk">Add big brake kit to cart</a>\n</article>', '', [out('link', 'title: Page\narticle\n  h2: Big brake kit\n  img: Red six-piston caliper\n  p: Fits S13 and S14.\n  a: Add big brake kit to cart -> /cart/bbk')]),
    ], start=hstart()),
    assignment('Fix the levels', '''
        Write `h1` `Garage`, then `h2` `Tools`, then `h3` `Torque wrenches` (no skipped levels).
    ''', ['Outline shows h1, h2, h3'],
        page('<h1>Garage</h1>\n<h2>Tools</h2>\n<h3>Torque wrenches</h3>'), ['html.a11y'],
        [out('Outline shows h1, h2, h3', 'title: Page\nh1: Garage\nh2: Tools\nh3: Torque wrenches')], ['One level at a time.'], start=hstart()),
], [('First rule of accessible HTML?', 'Use the correct semantic element.')])

lesson(2, 'Keyboard and focus', 12, ['html.keyboard'], [
    teach('No mouse required', '''
        Many people navigate with **Tab**, **Shift+Tab**, **Enter** and **Space**. Links, buttons and form fields are focusable automatically; `<div onclick>` is not.

        - keep the visual **focus outline** (style it, never remove it)
        - add a **skip link** to jump past the navigation
        - `tabindex="0"` makes a custom widget focusable; never use positive tabindex values
    '''),
    sread('Skip link', [
        line(page('<a href="#main" class="skip">Skip to content</a>\n<nav><ul><li><a href="/">Home</a></li></ul></nav>\n<main id="main"><h1>Parts</h1></main>'), 'The first Tab press lands on the skip link.', ('Where does it jump?', ['To main', 'To the nav'], 0, '')),
    ], output='title: Page\na: Skip to content -> #main\nnav\n  ul\n    li: Home (-> /)\nmain#main\n  h1: Parts'),
    teach('Buttons vs links', '''
        A **link** goes somewhere (`href`). A **button** does something on the page (open a menu, submit). Picking right gives the correct keyboard behaviour.
    '''),
    sread('A real button', [
        line(page('<button type="button" aria-expanded="false" aria-controls="menu">Menu</button>\n<ul id="menu" hidden><li><a href="/parts">Parts</a></li></ul>'), '`hidden` items stay in the DOM but are not shown.', ('Link or button for opening a menu?', ['Button', 'Link'], 0, '')),
    ], output='title: Page\nbutton: Menu\nul#menu\n  li: Parts (-> /parts)'),
    quiz(
        ('Should you remove focus outlines?', ['No: restyle them', 'Yes, they look bad'], 0, ''),
        ('What does a skip link do?', ['Jumps keyboard users past repeated navigation', 'Skips the footer'], 0, ''),
    ),
    typealong('Skip to content', '''
        ```
        title: Page
        a: Skip to content -> #content
        header
          h1: TMS
        main#content
          h2: Welcome
        ```
    ''', ['html.keyboard', 'html.landmarks'], [
        walk('A skip link first, then the header', '', '', '<a href="#content" class="skip-link">Skip to content</a>\n<header><h1>TMS</h1></header>', '', [out('skip', 'title: Page\na: Skip to content -> #content\nheader\n  h1: TMS')]),
        walk('The main region with the matching id', '', '', '<main id="content">\n  <h2>Welcome</h2>\n</main>', '', [out('main', 'title: Page\na: Skip to content -> #content\nheader\n  h1: TMS\nmain#content\n  h2: Welcome')]),
    ], start=hstart()),
    assignment('Button, not div', '''
        Add a `button` with `type="button"` and text `Show specs`.
    ''', ['Outline shows the button'],
        page('<button type="button">Show specs</button>'), ['html.keyboard'],
        [out('Outline shows the button', 'title: Page\nbutton: Show specs')], ['A real button element.'], start=hstart()),
], [('Link or button?', 'Link to go somewhere; button to do something.')])

lesson(3, 'ARIA', 15, ['html.aria'], [
    teach('Use sparingly', '''
        ARIA attributes add meaning when HTML has no element for it. **First rule of ARIA: don't use ARIA if a native element exists.**

        Useful ones:
        - `aria-label="Close"` names an icon-only button
        - `aria-expanded`, `aria-controls` for disclosure widgets
        - `aria-live="polite"` announces dynamic updates (cart count, form errors)
        - `aria-describedby` links help text
        - `aria-hidden="true"` hides decorative icons
    '''),
    sread('Icon buttons', [
        line(page('<button type="button" aria-label="Close dialog"><svg aria-hidden="true"></svg></button>'), 'Without the label a screen reader just says "button".', ('What names the button?', ['aria-label', 'The svg'], 0, '')),
    ], output='title: Page\nbutton: '),
    teach('Live regions', '''
        Content that changes without a page load (status messages) should be in an `aria-live` region so it's announced.
    '''),
    sread('Status message', [
        line(page('<p role="status" aria-live="polite">Added to cart</p>'), '', ('When is it announced?', ['When its text changes', 'Never'], 0, '')),
    ], output='title: Page\np: Added to cart'),
    quiz(
        ('First rule of ARIA?', ['Prefer native HTML elements', 'Add ARIA everywhere'], 0, ''),
        ('How do you name an icon-only button?', ['aria-label', 'title only'], 0, ''),
    ),
    typealong('Cart badge', '''
        ```
        title: Page
        button:
        p: 3 items in cart
        ```
    ''', ['html.aria'], [
        walk('An icon-only cart button with an accessible name', '', '', '<button type="button" aria-label="Open cart"><svg aria-hidden="true"></svg></button>', '', [out('btn', 'title: Page\nbutton: '), pattern('label', r'aria-label="Open cart"', 'Name the button.')]),
        walk('A polite live region for the item count', '', '', '<p aria-live="polite">3 items in cart</p>', '', [out('live', 'title: Page\nbutton: \np: 3 items in cart'), pattern('live', r'aria-live="polite"', 'Use aria-live.')]),
    ], start=hstart()),
    assignment('Disclosure', '''
        Add a `button` with `aria-expanded="false"` and `aria-controls="faq"` reading `FAQ`, and a `section` with `id="faq"` containing a paragraph `Ask us anything.`
    ''', ['Outline shows the button and section', 'Button has aria-expanded and aria-controls'],
        page('<button type="button" aria-expanded="false" aria-controls="faq">FAQ</button>\n<section id="faq"><p>Ask us anything.</p></section>'), ['html.aria'],
        [out('Outline shows the button and section', 'title: Page\nbutton: FAQ\nsection#faq\n  p: Ask us anything.'), pattern('Button has aria-expanded and aria-controls', r'aria-expanded="false"\s+aria-controls="faq"', 'Add both attributes.')], ['aria-controls points to the id.'], start=hstart()),
], [('When should you use ARIA?', 'Only when no native HTML element provides the meaning.')])
