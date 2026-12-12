# HTML Module 8: advanced structure.
MOD[0] = 'html-m08'

CONCEPTS.update({
    'html.template': 'template, details and dialog',
    'html.custom': 'custom elements and web components',
    'html.embeds': 'iframes and embeds safely',
})

lesson(1, 'Built-in widgets', 12, ['html.template'], [
    teach('Interactive HTML without JavaScript', '''
        - `<details>` + `<summary>`: an accordion that opens and closes by itself (FAQs, spec sheets)
        - `<dialog>`: a modal; `showModal()` handles focus and Escape
        - `<template>`: HTML that isn't rendered until JavaScript clones it (rows, cards)
    '''),
    sread('Details', [
        line(page('<details>\n  <summary>Is the 13B reliable?</summary>\n  <p>With good apex seals and premix, yes.</p>\n</details>'), '', ('What is visible before opening?', ['The summary', 'Everything'], 0, '')),
    ], output='title: Page\ndetails\n  summary: Is the 13B reliable?\n  p: With good apex seals and premix, yes.'),
    teach('Templates', '''
        A template's content is inert: images don't load and scripts don't run until it's cloned into the page.
    '''),
    sread('A row template', [
        line(page('<template id="row"><p>Part name</p></template>\n<p>Visible text</p>'), 'The outline shows the template content too, but browsers do not render it.', ('Does the template show on the page?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\np: Part name\np: Visible text'),
    quiz(
        ('Which element makes a native accordion?', ['<details>', '<accordion>'], 0, ''),
        ('Is <template> content rendered?', ['No, until cloned by script', 'Yes'], 0, ''),
    ),
    typealong('FAQ', '''
        ```
        title: Page
        h2: FAQ
        details
          summary: Do you ship?
          p: Yes, across the US.
        details
          summary: Do you install?
          p: In Houston, yes.
        ```
    ''', ['html.template'], [
        walk('A heading and the first question', '', '', '<h2>FAQ</h2>\n<details>\n  <summary>Do you ship?</summary>\n  <p>Yes, across the US.</p>\n</details>', '', [out('q1', 'title: Page\nh2: FAQ\ndetails\n  summary: Do you ship?\n  p: Yes, across the US.')]),
        walk('A second question', '', '', '<details>\n  <summary>Do you install?</summary>\n  <p>In Houston, yes.</p>\n</details>', '', [out('q2', 'title: Page\nh2: FAQ\ndetails\n  summary: Do you ship?\n  p: Yes, across the US.\ndetails\n  summary: Do you install?\n  p: In Houston, yes.')]),
    ], start=hstart()),
    assignment('Spec sheet', '''
        Add a `details` whose `summary` is `Specs` containing a paragraph `255 hp, 1310 kg.`
    ''', ['Outline shows the details'],
        page('<details>\n  <summary>Specs</summary>\n  <p>255 hp, 1310 kg.</p>\n</details>'), ['html.template'],
        [out('Outline shows the details', 'title: Page\ndetails\n  summary: Specs\n  p: 255 hp, 1310 kg.')], ['details > summary + p.'], start=hstart()),
], [('What does <details> give you?', 'A built-in open/close widget with a summary.')])

lesson(2, 'Custom elements', 15, ['html.custom'], [
    teach('Your own tags', '''
        Web components let you define new elements with JavaScript: `customElements.define('lap-timer', LapTimer)`. Names must contain a **hyphen**. In HTML they're used like any tag:

        ```html
        <lap-timer laps="3"></lap-timer>
        ```

        Until the script runs, the browser treats unknown tags as inline containers and shows their children, so put sensible fallback content inside.
    '''),
    sread('Fallback content', [
        line(page('<lap-timer laps="3">\n  <p>Enable JavaScript to see the timer.</p>\n</lap-timer>'), '', ('Why the paragraph?', ['Fallback before the script runs', 'Required syntax'], 0, '')),
    ], output='title: Page\np: Enable JavaScript to see the timer.'),
    teach('Slots', '''
        Components accept content through `<slot>`s in their shadow DOM: `<car-card><h3 slot="title">FD</h3></car-card>`.
    '''),
    sread('Slotted content', [
        line(page('<car-card>\n  <h3 slot="title">RX-7 FD</h3>\n  <p slot="body">Twin turbo 13B.</p>\n</car-card>'), '', ('Which attribute routes content into a slot?', ['slot', 'name'], 0, '')),
    ], output='title: Page\nh3: RX-7 FD\np: Twin turbo 13B.'),
    quiz(
        ('Custom element names must contain?', ['A hyphen', 'A number'], 0, ''),
        ('What shows before the component is defined?', ['Its child content', 'Nothing'], 0, ''),
    ),
    typealong('Gauge component markup', '''
        ```
        title: Page
        h2: Dashboard
        p: Boost: 14 psi
        p: Oil: 82 °C
        ```
    ''', ['html.custom'], [
        walk('A heading and the first gauge with fallback text', '', '', '<h2>Dashboard</h2>\n<boost-gauge value="14" max="25">\n  <p>Boost: 14 psi</p>\n</boost-gauge>', '', [out('g1', 'title: Page\nh2: Dashboard\np: Boost: 14 psi'), pattern('name', r'<boost-gauge\s+value="14"', 'Use the hyphenated tag with attributes.')]),
        walk('A second gauge', '', '', '<oil-gauge value="82">\n  <p>Oil: 82 °C</p>\n</oil-gauge>', '', [out('g2', 'title: Page\nh2: Dashboard\np: Boost: 14 psi\np: Oil: 82 °C')]),
    ], start=hstart()),
    assignment('Rating widget', '''
        Use a custom element `star-rating` with `value="4"` containing the fallback paragraph `Rated 4 out of 5.`
    ''', ['Outline shows the fallback text', 'Uses the star-rating element'],
        page('<star-rating value="4">\n  <p>Rated 4 out of 5.</p>\n</star-rating>'), ['html.custom'],
        [out('Outline shows the fallback text', 'title: Page\np: Rated 4 out of 5.'), pattern('Uses the star-rating element', r'<star-rating\s+value="4">', 'Use <star-rating value="4">.')], ['Fallback inside.'], start=hstart()),
], [('What is a custom element?', 'A hyphen-named tag whose behaviour is defined in JavaScript.')])

lesson(3, 'Embeds', 12, ['html.embeds'], [
    teach('Other sites inside yours', '''
        `<iframe>` embeds maps, videos and widgets. Be careful:

        - give every iframe a `title` (screen readers announce it)
        - `loading="lazy"` for below-the-fold embeds
        - `sandbox` limits what untrusted content can do; `allow` grants specific features
        - `referrerpolicy="strict-origin-when-cross-origin"`

        Each embed adds weight and third-party tracking: use a thumbnail-plus-link when you can.
    '''),
    sread('A map embed', [
        line(page('<iframe src="https://maps.example.com/embed?q=Houston" title="Map of the Houston shop" loading="lazy" width="600" height="400"></iframe>\n<p>Open in maps for directions.</p>'), '', ('Why the title?', ['Screen readers announce it', 'It sets the size'], 0, '')),
    ], output='title: Page\np: Open in maps for directions.'),
    teach('Sandbox', '''
        `sandbox` with no value blocks scripts, forms and popups; add back only what's needed: `sandbox="allow-scripts"`.
    '''),
    sread('Locked-down embed', [
        line(page('<iframe src="widget.html" title="Lap chart" sandbox="allow-scripts"></iframe>'), '', ('Can the widget submit forms?', ['No', 'Yes'], 0, '')),
    ], output='title: Page'),
    quiz(
        ('What attribute names an iframe for screen readers?', ['title', 'name'], 0, ''),
        ('What does sandbox do?', ['Restricts what embedded content can do', 'Adds a border'], 0, ''),
    ),
    typealong('Video embed', '''
        ```
        title: Page
        h2: Track day
        p: Watch on YouTube (-> https://youtube.com/watch?v=abc123)
        ```
    ''', ['html.embeds'], [
        walk('A heading and a titled, lazy iframe', '', '', '<h2>Track day</h2>\n<iframe src="https://www.youtube-nocookie.com/embed/abc123" title="Track day onboard video" loading="lazy" width="560" height="315" allow="fullscreen"></iframe>', '', [out('embed', 'title: Page\nh2: Track day'), pattern('title', r'<iframe[^>]+title="Track day onboard video"', 'Give the iframe a title.')]),
        walk('A plain link as a fallback', '', '', '<p><a href="https://youtube.com/watch?v=abc123">Watch on YouTube</a></p>', '', [out('link', 'title: Page\nh2: Track day\np: Watch on YouTube (-> https://youtube.com/watch?v=abc123)')]),
    ], start=hstart()),
    assignment('Sandboxed widget', '''
        Embed `chart.html` in an iframe with `title="Dyno chart"`, `sandbox="allow-scripts"` and `loading="lazy"`, followed by a paragraph `Peak: 312 hp.`
    ''', ['Outline shows the paragraph', 'iframe has title, sandbox and lazy loading'],
        page('<iframe src="chart.html" title="Dyno chart" sandbox="allow-scripts" loading="lazy"></iframe>\n<p>Peak: 312 hp.</p>'), ['html.embeds'],
        [out('Outline shows the paragraph', 'title: Page\np: Peak: 312 hp.'), pattern('iframe has title, sandbox and lazy loading', r'<iframe[^>]*title="Dyno chart"[^>]*sandbox="allow-scripts"[^>]*loading="lazy"', 'Add title, then sandbox, then loading.')], ['Add title, sandbox and loading, in that order.'], start=hstart()),
], [('Three things every iframe should have?', 'A title, lazy loading where possible, and a sandbox for untrusted content.')])
