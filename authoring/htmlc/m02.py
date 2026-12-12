# HTML Module 2: text and content.
MOD[0] = 'html-m02'

CONCEPTS.update({
    'html.headings': 'headings and paragraphs',
    'html.lists': 'ordered, unordered and description lists',
    'html.links': 'links: absolute, relative, anchors',
})

lesson(1, 'Headings and paragraphs', 12, ['html.headings'], [
    teach('A document outline', '''
        Headings `<h1>`…`<h6>` form the page's outline, like a book's chapters and sections. Use **one** `h1` per page, then `h2` for sections, `h3` for subsections. Never pick a heading level for its size: that's CSS's job.

        Text formatting with meaning: `<strong>` (important), `<em>` (emphasis), `<code>`, `<br>` only for line breaks inside content like addresses.
    '''),
    sread('Outline levels', [
        line(page('<h1>RX-7 Rebuild</h1>\n<h2>Engine</h2>\n<p>Seals replaced.</p>\n<h3>Apex seals</h3>\n<h2>Suspension</h2>'), '', ('How many h2 sections?', ['2', '1'], 0, '')),
    ], output='title: Page\nh1: RX-7 Rebuild\nh2: Engine\np: Seals replaced.\nh3: Apex seals\nh2: Suspension'),
    teach('Quotes and preformatted text', '''
        `<blockquote>` for quotations, `<pre>` keeps spacing exactly (logs, ASCII diagrams).
    '''),
    sread('Blockquote', [
        line(page('<blockquote>Weight is the enemy.</blockquote>'), '', ('What element type is shown?', ['blockquote', 'p'], 0, '')),
    ], output='title: Page\nblockquote: Weight is the enemy.'),
    quiz(
        ('How many h1 elements per page?', ['One', 'As many as you like'], 0, ''),
        ('Should you pick h4 because it looks smaller?', ['No, sizes come from CSS', 'Yes'], 0, ''),
    ),
    typealong('Build log', '''
        ```
        title: Build log
        h1: S13 build log
        h2: Week 1
        p: Pulled the engine.
        h2: Week 2
        p: Installed the turbo.
        ```
    ''', ['html.headings'], [
        walk('The page heading', '', '', '<h1>S13 build log</h1>', '', [out('h1', 'title: Build log\nh1: S13 build log')]),
        walk('Two weekly sections', '', '', '<h2>Week 1</h2>\n<p>Pulled the engine.</p>\n<h2>Week 2</h2>\n<p>Installed the turbo.</p>', '', [out('weeks', 'title: Build log\nh1: S13 build log\nh2: Week 1\np: Pulled the engine.\nh2: Week 2\np: Installed the turbo.')]),
    ], start=hstart('Build log')),
    assignment('Spec sheet', '''
        Add an `h1` `FD3S`, an `h2` `Engine`, and a paragraph `13B-REW twin turbo.`
    ''', ['Outline shows the three elements'],
        page('<h1>FD3S</h1>\n<h2>Engine</h2>\n<p>13B-REW twin turbo.</p>'), ['html.headings'],
        [out('Outline shows the three elements', 'title: Page\nh1: FD3S\nh2: Engine\np: 13B-REW twin turbo.')], ['h1, h2, p.'], start=hstart()),
], [('What are headings for?', 'Building the document outline, not choosing font sizes.')])

lesson(2, 'Lists', 12, ['html.lists'], [
    teach('Three kinds', '''
        - `<ul>` unordered (bullets): parts list
        - `<ol>` ordered (numbers): steps
        - `<dl>` description list: term `<dt>` + description `<dd>`

        Each item is an `<li>`. Lists can nest: put a whole `<ul>` inside an `<li>`.
    '''),
    sread('Steps', [
        line(page('<ol>\n  <li>Drain the oil</li>\n  <li>Replace the filter</li>\n  <li>Refill</li>\n</ol>'), '', ('How many items?', ['3', '1'], 0, '')),
    ], output='title: Page\nol\n  li: Drain the oil\n  li: Replace the filter\n  li: Refill'),
    teach('Description lists', '''
        Perfect for specs and glossaries: `<dt>Displacement</dt><dd>1.3 L</dd>`.
    '''),
    sread('Specs', [
        line(page('<dl>\n  <dt>Engine</dt><dd>13B</dd>\n  <dt>Weight</dt><dd>1310 kg</dd>\n</dl>'), '', ('What follows each dt?', ['dd', 'li'], 0, '')),
    ], output='title: Page\ndt: Engine\ndd: 13B\ndt: Weight\ndd: 1310 kg'),
    quiz(
        ('Which list for numbered steps?', ['<ol>', '<ul>'], 0, ''),
        ('Which element wraps each list item?', ['<li>', '<item>'], 0, ''),
    ),
    typealong('Shopping list', '''
        ```
        title: Parts
        h2: Order
        ul
          li: Apex seals
          li: Coolant
        ```
    ''', ['html.lists', 'html.headings'], [
        walk('A heading', '', '', '<h2>Order</h2>', '', [out('h2', 'title: Parts\nh2: Order')]),
        walk('An unordered list of two parts', '', '', '<ul>\n  <li>Apex seals</li>\n  <li>Coolant</li>\n</ul>', '', [out('list', 'title: Parts\nh2: Order\nul\n  li: Apex seals\n  li: Coolant')]),
    ], start=hstart('Parts')),
    assignment('Pit stop steps', '''
        Make an ordered list with `Jack up`, `Change tyres`, `Drop`.
    ''', ['Outline shows the ordered list'],
        page('<ol>\n  <li>Jack up</li>\n  <li>Change tyres</li>\n  <li>Drop</li>\n</ol>'), ['html.lists'],
        [out('Outline shows the ordered list', 'title: Page\nol\n  li: Jack up\n  li: Change tyres\n  li: Drop')], ['ol with three li.'], start=hstart()),
], [('ul vs ol?', 'ul is unordered (bullets); ol is ordered (numbers).')])

lesson(3, 'Links', 15, ['html.links'], [
    teach('The web is links', '''
        `<a href="…">text</a>`:

        - absolute: `https://tms.dev/parts`
        - relative: `parts.html`, `/parts` (from the site root)
        - section of a page: `#engine` jumps to the element with `id="engine"`
        - email/phone: `mailto:`, `tel:`

        Write link text that makes sense alone ("download the price list", not "click here"). Add `rel="noopener"` with `target="_blank"`.
    '''),
    sread('Kinds of links', [
        line(page('<p><a href="https://tms.dev">Home</a></p>\n<p><a href="/parts">Parts</a></p>\n<p><a href="#engine">Jump to engine</a></p>\n<p><a href="tel:+17135550142">Call us</a></p>'), '', ('Which one stays on the same page?', ['#engine', '/parts'], 0, '')),
    ], output='title: Page\np: Home (-> https://tms.dev)\np: Parts (-> /parts)\np: Jump to engine (-> #engine)\np: Call us (-> tel:+17135550142)'),
    teach('Navigation lists', '''
        Site menus are lists of links inside `<nav>`.
    '''),
    sread('A menu', [
        line(page('<nav>\n  <ul>\n    <li><a href="/">Home</a></li>\n    <li><a href="/builds">Builds</a></li>\n  </ul>\n</nav>'), '', ('Where are the links?', ['In list items inside nav', 'In paragraphs'], 0, '')),
    ], output='title: Page\nnav\n  ul\n    li: Home (-> /)\n    li: Builds (-> /builds)'),
    quiz(
        ('What does href="#faq" do?', ['Jumps to id="faq" on the page', 'Opens faq.html'], 0, ''),
        ('Good link text?', ['Describes the destination', '"Click here"'], 0, ''),
    ),
    typealong('Footer links', '''
        ```
        title: Page
        p: Email us (-> mailto:shop@tms.dev)
        p: Back to top (-> #top)
        ```
    ''', ['html.links'], [
        walk('An email link in a paragraph', '', '', '<p><a href="mailto:shop@tms.dev">Email us</a></p>', '', [out('mail', 'title: Page\np: Email us (-> mailto:shop@tms.dev)')]),
        walk('A link back to the top', '', '', '<p><a href="#top">Back to top</a></p>', '', [out('top', 'title: Page\np: Email us (-> mailto:shop@tms.dev)\np: Back to top (-> #top)')]),
    ], start=hstart()),
    assignment('Menu', '''
        Build a `nav` with a `ul` of two links: `Parts` → `/parts` and `About` → `/about`.
    ''', ['Outline shows the nav with both links'],
        page('<nav>\n  <ul>\n    <li><a href="/parts">Parts</a></li>\n    <li><a href="/about">About</a></li>\n  </ul>\n</nav>'), ['html.links'],
        [out('Outline shows the nav with both links', 'title: Page\nnav\n  ul\n    li: Parts (-> /parts)\n    li: About (-> /about)')], ['nav > ul > li > a.'], start=hstart()),
], [('Relative vs absolute link?', 'Relative is resolved from the current site/page; absolute includes the full https:// address.')])
