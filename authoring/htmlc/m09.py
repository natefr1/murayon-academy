# HTML Module 9: professional auditing.
MOD[0] = 'html-m09'

CONCEPTS.update({
    'html.validate': 'validating markup',
    'html.audit': 'accessibility and quality audits',
    'html.capstone': 'a complete, audited page',
})

lesson(1, 'Validation', 12, ['html.validate'], [
    teach('Catch structural mistakes', '''
        Browsers silently "fix" broken HTML, often differently. Validate with the W3C validator or editor tooling. Common problems:

        - mismatched or unclosed tags
        - duplicate `id`s
        - block elements inside `<p>` (a `<div>` closes the paragraph)
        - missing `alt`, missing `lang`, missing `<title>`

        The Academy runner reports mismatched tags as errors.
    '''),
    sread('A mismatch the runner catches', [
        line(page('<p>Clean markup.</p>'), 'Valid: no errors.', ('Any errors?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\np: Clean markup.'),
    teach('Duplicate ids', '''
        `id` must be unique: labels, skip links and scripts all rely on it. Use classes for repeated styling hooks.
    '''),
    sread('Unique ids', [
        line(page('<section id="engine"><h2>Engine</h2></section>\n<section id="chassis"><h2>Chassis</h2></section>'), '', ('Could both sections use id="spec"?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\nsection#engine\n  h2: Engine\nsection#chassis\n  h2: Chassis'),
    quiz(
        ('Can two elements share an id?', ['No', 'Yes'], 0, ''),
        ('Why validate if browsers fix errors?', ['Different browsers fix them differently', 'They do not'], 0, ''),
    ),
    typealong('Fix the markup', '''
        ```
        title: Page
        ul
          li: Intake
          li: Exhaust
        ```
    ''', ['html.validate'], [
        walk('A correctly nested list (each li closed before the ul)', '', '', '<ul>\n  <li>Intake</li>\n  <li>Exhaust</li>\n</ul>', '', [out('list', 'title: Page\nul\n  li: Intake\n  li: Exhaust'), pattern('closed', r'</li>\s*</ul>', 'Close the list items and the list.')]),
    ], start=hstart()),
    assignment('Two sections', '''
        Add two `section`s with unique ids `parts` and `labor`, each with an `h2` (`Parts`, `Labor`).
    ''', ['Outline shows both sections'],
        page('<section id="parts"><h2>Parts</h2></section>\n<section id="labor"><h2>Labor</h2></section>'), ['html.validate'],
        [out('Outline shows both sections', 'title: Page\nsection#parts\n  h2: Parts\nsection#labor\n  h2: Labor')], ['Unique ids.'], start=hstart()),
], [('Name three common HTML validation errors.', 'Unclosed/mismatched tags, duplicate ids, missing alt.')])

lesson(2, 'Audits', 15, ['html.audit'], [
    teach('Check like a pro', '''
        Before shipping, audit:

        1. **Lighthouse** (in Chrome DevTools): performance, accessibility, SEO, best practices
        2. **axe** or WAVE for accessibility issues
        3. **keyboard pass**: Tab through everything, check focus is visible and order makes sense
        4. **screen reader pass**: NVDA (Windows) or VoiceOver (Mac)
        5. **zoom to 200%** and a narrow phone width

        Automated tools catch about 30-40% of accessibility issues; the manual passes find the rest.
    '''),
    sread('Outline review', [
        line(page('<header><h1>TMS</h1></header>\n<main>\n  <h2>Parts</h2>\n  <img src="x.jpg">\n</main>'), 'Reading the outline reveals the missing alt immediately.', ('What needs fixing?', ['The image alt', 'The header'], 0, '')),
    ], output='title: Page\nheader\n  h1: TMS\nmain\n  h2: Parts\n  img: (missing alt!)'),
    teach('Writing it up', '''
        A useful audit lists each issue with its location, impact, and a concrete fix, most severe first.
    '''),
    sread('Fixed', [
        line(page('<main>\n  <h2>Parts</h2>\n  <img src="x.jpg" alt="Apex seal set">\n</main>'), '', ('Any outline issues now?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\nmain\n  h2: Parts\n  img: Apex seal set'),
    quiz(
        ('How much do automated accessibility tools catch?', ['Roughly a third', 'Everything'], 0, ''),
        ('Which manual check finds focus problems?', ['A keyboard pass', 'Reading the source'], 0, ''),
    ),
    typealong('Audit fixes', '''
        ```
        title: Shop | TMS
        main
          h1: Shop
          img: Set of four forged wheels
          a: View wheel sizes -> /wheels
        ```
    ''', ['html.audit', 'html.a11y'], [
        walk('A titled page with main and a single h1', '', '', '<main>\n  <h1>Shop</h1>', '', [out('main', 'title: Shop | TMS\nmain\n  h1: Shop')]),
        walk('An image with alt and a descriptive link, then close main', '', '', '  <img src="wheels.jpg" alt="Set of four forged wheels" width="800" height="600">\n  <a href="/wheels">View wheel sizes</a>\n</main>', '', [out('fixed', 'title: Shop | TMS\nmain\n  h1: Shop\n  img: Set of four forged wheels\n  a: View wheel sizes -> /wheels')]),
    ], start=hstart('Shop | TMS')),
    assignment('Accessible link', '''
        Replace a "click here" link with an `a` to `/price-list.pdf` whose text is `Download the 2027 price list (PDF)`.
    ''', ['Outline shows the descriptive link'],
        page('<a href="/price-list.pdf">Download the 2027 price list (PDF)</a>'), ['html.audit'],
        [out('Outline shows the descriptive link', 'title: Page\na: Download the 2027 price list (PDF) -> /price-list.pdf')], ['Text that makes sense alone.'], start=hstart()),
], [('Name three audit tools or passes.', 'Lighthouse, axe, keyboard and screen-reader passes.')])

lesson(3, 'Capstone: shop landing page', 20, ['html.capstone'], [
    teach('Everything together', '''
        Build a complete, audit-ready landing page for Trinity Motorsport: proper head metadata, a skip link, landmarks, a heading outline, a product list with images, a contact form with labels and validation, and a footer.
    '''),
    sread('Checklist as data', [
        line(page('<ul>\n  <li>lang, charset, title, description</li>\n  <li>skip link and landmarks</li>\n  <li>alt text and labels</li>\n</ul>'), '', ('How many checklist items?', ['3', '1'], 0, '')),
    ], output='title: Page\nul\n  li: lang, charset, title, description\n  li: skip link and landmarks\n  li: alt text and labels'),
    teach('Review the outline', '''
        When the outline reads like a clear table of contents, the structure is right. Styling comes next (the CSS course).
    '''),
    sread('Outline reads well', [
        line(page('<header><h1>TMS</h1></header>\n<main><h2>Featured</h2><h2>Contact</h2></main>'), '', ('Is there one h1?', ['Yes', 'No'], 0, '')),
    ], output='title: Page\nheader\n  h1: TMS\nmain\n  h2: Featured\n  h2: Contact'),
    quiz(
        ('What should be done before styling?', ['Get the HTML structure right', 'Pick colours'], 0, ''),
        ('How many h1 on the landing page?', ['One', 'One per section'], 0, ''),
    ),
    typealong('Landing page', '''
        ```
        title: Trinity Motorsport | Houston rotary specialists
        meta: description = Parts, builds and service for rotary and JDM cars in Houston.
        a: Skip to content -> #main
        header
          h1: Trinity Motorsport
          nav
            ul
              li: Parts (-> /parts)
              li: Builds (-> /builds)
        main#main
          section#featured
            h2: Featured parts
            article
              h3: Apex seal set
              img: Set of three 3 mm apex seals
          section#contact
            h2: Book a service
            form -> /book
              label: Email
              input: email email (required)
              button: Book
        footer
          p: Houston, TX
        ```
    ''', ['html.capstone', 'html.meta', 'html.keyboard', 'html.landmarks', 'html.sections', 'html.inputs', 'html.validation'], [
        walk('Head with metadata', '', '', '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>Trinity Motorsport | Houston rotary specialists</title>\n  <meta name="description" content="Parts, builds and service for rotary and JDM cars in Houston.">\n</head>\n<body>', '', [out('head', 'meta: viewport = width=device-width, initial-scale=1\ntitle: Trinity Motorsport | Houston rotary specialists\nmeta: description = Parts, builds and service for rotary and JDM cars in Houston.')]),
        walk('Skip link and header with navigation', '', '', '<a href="#main" class="skip-link">Skip to content</a>\n<header>\n  <h1>Trinity Motorsport</h1>\n  <nav>\n    <ul>\n      <li><a href="/parts">Parts</a></li>\n      <li><a href="/builds">Builds</a></li>\n    </ul>\n  </nav>\n</header>', '', [pattern('nav', r'<nav>[\s\S]*</nav>\s*</header>', 'Add the header and nav.')]),
        walk('Main with a featured section and a booking form, then the footer', '', '', '<main id="main">\n  <section id="featured">\n    <h2>Featured parts</h2>\n    <article>\n      <h3>Apex seal set</h3>\n      <img src="seals.jpg" alt="Set of three 3 mm apex seals" width="600" height="400">\n    </article>\n  </section>\n  <section id="contact">\n    <h2>Book a service</h2>\n    <form action="/book" method="post">\n      <label for="email">Email</label>\n      <input id="email" name="email" type="email" required>\n      <button type="submit">Book</button>\n    </form>\n  </section>\n</main>\n<footer>\n  <p>Houston, TX</p>\n</footer>\n</body>\n</html>', '', [out('page', 'meta: viewport = width=device-width, initial-scale=1\ntitle: Trinity Motorsport | Houston rotary specialists\nmeta: description = Parts, builds and service for rotary and JDM cars in Houston.\na: Skip to content -> #main\nheader\n  h1: Trinity Motorsport\n  nav\n    ul\n      li: Parts (-> /parts)\n      li: Builds (-> /builds)\nmain#main\n  section#featured\n    h2: Featured parts\n    article\n      h3: Apex seal set\n      img: Set of three 3 mm apex seals\n  section#contact\n    h2: Book a service\n    form -> /book\n      label: Email\n      input: email email (required)\n      button: Book\nfooter\n  p: Houston, TX')]),
    ]),
    assignment('Portfolio page', '''
        Write a complete page titled `Nathan Muraya` with a `header` containing `h1` `Nathan Muraya`, a `main` with a `section` `id="projects"` holding `h2` `Projects` and a list of two items (`MURAYON Academy`, `SpinTech`), and a `footer` paragraph `Houston, TX`.
    ''', ['Outline shows the full portfolio structure'],
        page('<header><h1>Nathan Muraya</h1></header>\n<main>\n  <section id="projects">\n    <h2>Projects</h2>\n    <ul>\n      <li>MURAYON Academy</li>\n      <li>SpinTech</li>\n    </ul>\n  </section>\n</main>\n<footer><p>Houston, TX</p></footer>', title='Nathan Muraya'), ['html.capstone'],
        [out('Outline shows the full portfolio structure', 'title: Nathan Muraya\nheader\n  h1: Nathan Muraya\nmain\n  section#projects\n    h2: Projects\n    ul\n      li: MURAYON Academy\n      li: SpinTech\nfooter\n  p: Houston, TX')], ['header, main > section > ul, footer.']),
], [('What makes HTML audit-ready?', 'Correct metadata, landmarks, heading outline, alt text, labels and validation.')])
