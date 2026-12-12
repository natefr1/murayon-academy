# HTML Module 3: semantic structure.
MOD[0] = 'html-m03'

CONCEPTS.update({
    'html.landmarks': 'landmarks: header, nav, main, footer',
    'html.sections': 'section, article and aside',
    'html.tables': 'data tables',
})

lesson(1, 'Landmarks', 12, ['html.landmarks'], [
    teach('Meaningful regions', '''
        Semantic elements describe **what** a region is, which helps screen readers, search engines and other developers:

        | element | role |
        |---|---|
        | `<header>` | intro, logo, site title |
        | `<nav>` | main navigation |
        | `<main>` | the page's unique content (one per page) |
        | `<footer>` | contact, copyright |

        A page of only `<div>`s works but means nothing.
    '''),
    sread('A page frame', [
        line(page('<header><h1>Trinity Motorsport</h1></header>\n<main><p>New parts every week.</p></main>\n<footer><p>&copy; 2026 TMS</p></footer>'), '', ('How many main elements per page?', ['One', 'Any number'], 0, '')),
    ], output='title: Page\nheader\n  h1: Trinity Motorsport\nmain\n  p: New parts every week.\nfooter\n  p: © 2026 TMS'),
    teach('div and span', '''
        `<div>` (block) and `<span>` (inline) have no meaning: use them only for styling hooks when no semantic element fits.
    '''),
    sread('Generic containers', [
        line(page('<div class="card"><p>Generic box</p></div>'), 'The div adds nothing to the outline.', ('Does the div appear?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\np: Generic box'),
    quiz(
        ('Where does the page\'s unique content go?', ['<main>', '<div>'], 0, ''),
        ('When should you use <div>?', ['When no semantic element fits', 'Always'], 0, ''),
    ),
    typealong('Shop frame', '''
        ```
        title: TMS
        header
          h1: TMS
          nav
            ul
              li: Parts (-> /parts)
        main
          h2: This week
        footer
          p: Houston, TX
        ```
    ''', ['html.landmarks', 'html.links'], [
        walk('A header with the site name and a nav', '', '', '<header>\n  <h1>TMS</h1>\n  <nav>\n    <ul>\n      <li><a href="/parts">Parts</a></li>\n    </ul>\n  </nav>\n</header>', '', [out('header', 'title: TMS\nheader\n  h1: TMS\n  nav\n    ul\n      li: Parts (-> /parts)')]),
        walk('Main content and a footer', '', '', '<main>\n  <h2>This week</h2>\n</main>\n<footer>\n  <p>Houston, TX</p>\n</footer>', '', [out('frame', 'title: TMS\nheader\n  h1: TMS\n  nav\n    ul\n      li: Parts (-> /parts)\nmain\n  h2: This week\nfooter\n  p: Houston, TX')]),
    ], start=hstart('TMS')),
    assignment('Three regions', '''
        Make a page with a `header` containing an `h1` `Garage`, a `main` with a paragraph `Open Saturday.` and a `footer` with a paragraph `Call ahead.`
    ''', ['Outline shows header, main and footer'],
        page('<header><h1>Garage</h1></header>\n<main><p>Open Saturday.</p></main>\n<footer><p>Call ahead.</p></footer>'), ['html.landmarks'],
        [out('Outline shows header, main and footer', 'title: Page\nheader\n  h1: Garage\nmain\n  p: Open Saturday.\nfooter\n  p: Call ahead.')], ['header, main, footer.'], start=hstart()),
], [('Name four landmark elements.', 'header, nav, main, footer.')])

lesson(2, 'Sections and articles', 12, ['html.sections'], [
    teach('Grouping content', '''
        - `<article>`: self-contained, could be shared alone (blog post, product card, comment)
        - `<section>`: a themed part of the page, usually with a heading
        - `<aside>`: related but separate (sidebar, tips)
        - `<figure>` + `<figcaption>`: an image or diagram with its caption

        Each section/article should start with a heading.
    '''),
    sread('Articles', [
        line(page('<main>\n  <article>\n    <h2>FD rebuild, part 1</h2>\n    <p>Tear-down day.</p>\n  </article>\n  <aside><p>Tip: label every hose.</p></aside>\n</main>'), '', ('Is the tip part of the article?', ['No, it is an aside', 'Yes'], 0, '')),
    ], output='title: Page\nmain\n  article\n    h2: FD rebuild, part 1\n    p: Tear-down day.\n  aside\n    p: Tip: label every hose.'),
    teach('Figures', '''
        A figure groups media with its caption so they stay together.
    '''),
    sread('Figure', [
        line(page('<figure>\n  <img src="dyno.png" alt="Dyno chart peaking at 312 hp">\n  <figcaption>Dyno run 3</figcaption>\n</figure>'), '', ('What is the caption element?', ['figcaption', 'caption'], 0, '')),
    ], output='title: Page\nfigure\n  img: Dyno chart peaking at 312 hp\n  figcaption: Dyno run 3'),
    quiz(
        ('Which element fits a blog post?', ['<article>', '<aside>'], 0, ''),
        ('What should a section start with?', ['A heading', 'An image'], 0, ''),
    ),
    typealong('Product grid', '''
        ```
        title: Page
        section#featured
          h2: Featured
          article.product
            h3: Coilovers
          article.product
            h3: Big brake kit
        ```
    ''', ['html.sections'], [
        walk('A section with an id and a heading', '', '', '<section id="featured">\n  <h2>Featured</h2>', 'The runner shows ids with # and classes with a dot.', [out('section', 'title: Page\nsection#featured\n  h2: Featured')]),
        walk('Two product articles, then close the section', '', '', '  <article class="product"><h3>Coilovers</h3></article>\n  <article class="product"><h3>Big brake kit</h3></article>\n</section>', '', [out('grid', 'title: Page\nsection#featured\n  h2: Featured\n  article.product\n    h3: Coilovers\n  article.product\n    h3: Big brake kit')]),
    ], start=hstart()),
    assignment('Captioned photo', '''
        Add a `figure` with an image (alt `Red AE86 on track`) and a `figcaption` `Tsukuba, 2026`.
    ''', ['Outline shows the figure'],
        page('<figure>\n  <img src="ae86.jpg" alt="Red AE86 on track">\n  <figcaption>Tsukuba, 2026</figcaption>\n</figure>'), ['html.sections'],
        [out('Outline shows the figure', 'title: Page\nfigure\n  img: Red AE86 on track\n  figcaption: Tsukuba, 2026')], ['figure > img + figcaption.'], start=hstart()),
], [('article vs section?', 'An article stands alone; a section is a themed part of a page.')])

lesson(3, 'Tables', 15, ['html.tables'], [
    teach('Tables are for data', '''
        Use tables for tabular data (lap times, specs), never for page layout.

        ```html
        <table>
          <caption>Lap times</caption>
          <thead><tr><th>Driver</th><th>Best</th></tr></thead>
          <tbody><tr><td>Ava</td><td>59.8</td></tr></tbody>
        </table>
        ```

        `<th>` header cells tell screen readers what each column means; `<caption>` titles the table.
    '''),
    sread('Lap table', [
        line(page('<table>\n  <caption>Lap times</caption>\n  <tr><th>Driver</th><th>Best</th></tr>\n  <tr><td>Ava</td><td>59.8</td></tr>\n</table>'), '', ('How are header cells shown?', ['th', 'td'], 0, '')),
    ], output='title: Page\ntable\n  caption: Lap times\n  th: Driver\n  th: Best\n  td: Ava\n  td: 59.8'),
    teach('Scope', '''
        `<th scope="col">` and `<th scope="row">` make header relationships explicit in complex tables.
    '''),
    sread('Row headers', [
        line(page('<table>\n  <tr><th scope="row">Engine</th><td>13B</td></tr>\n</table>'), '', ('What kind of header is Engine?', ['A row header', 'A column header'], 0, '')),
    ], output='title: Page\ntable\n  th: Engine\n  td: 13B'),
    quiz(
        ('Should tables be used for page layout?', ['No', 'Yes'], 0, ''),
        ('What titles a table?', ['<caption>', '<title>'], 0, ''),
    ),
    typealong('Dyno results', '''
        ```
        title: Page
        table
          caption: Dyno
          th: Run
          th: hp
          td: 1
          td: 298
          td: 2
          td: 312
        ```
    ''', ['html.tables'], [
        walk('Open the table with a caption and header row', '', '', '<table>\n  <caption>Dyno</caption>\n  <tr><th>Run</th><th>hp</th></tr>', '', [out('head', 'title: Page\ntable\n  caption: Dyno\n  th: Run\n  th: hp')]),
        walk('Two data rows, then close the table', '', '', '  <tr><td>1</td><td>298</td></tr>\n  <tr><td>2</td><td>312</td></tr>\n</table>', '', [out('rows', 'title: Page\ntable\n  caption: Dyno\n  th: Run\n  th: hp\n  td: 1\n  td: 298\n  td: 2\n  td: 312')]),
    ], start=hstart()),
    assignment('Specs table', '''
        Make a table with caption `Specs` and one row: header cell `Weight`, data cell `1310 kg`.
    ''', ['Outline shows the specs table'],
        page('<table>\n  <caption>Specs</caption>\n  <tr><th>Weight</th><td>1310 kg</td></tr>\n</table>'), ['html.tables'],
        [out('Outline shows the specs table', 'title: Page\ntable\n  caption: Specs\n  th: Weight\n  td: 1310 kg')], ['caption, tr, th, td.'], start=hstart()),
], [('What are tables for?', 'Tabular data, never layout.')])
