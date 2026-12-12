# HTML Module 7: web metadata.
MOD[0] = 'html-m07'

CONCEPTS.update({
    'html.meta': 'title and meta description',
    'html.social': 'Open Graph social previews',
    'html.seo': 'SEO basics: canonical, robots, structured data',
})

lesson(1, 'Titles and descriptions', 12, ['html.meta'], [
    teach('What search results show', '''
        - `<title>`: the tab text and the clickable headline in search results. Unique per page, about 50-60 characters, most important words first.
        - `<meta name="description" content="…">`: the snippet under it (about 150 characters).
        - `<meta name="viewport" …>`: mobile rendering.

        These live in `<head>`.
    '''),
    sread('Head metadata', [
        line(page('<h1>Apex seals</h1>', title='Apex Seals for 13B Rotary | Trinity Motorsport', head='\n  <meta name="description" content="3 mm apex seals for 13B engines, in stock in Houston.">'), '', ('Which part shows in the tab?', ['title', 'description'], 0, '')),
    ], output='title: Apex Seals for 13B Rotary | Trinity Motorsport\nmeta: description = 3 mm apex seals for 13B engines, in stock in Houston.\nh1: Apex seals'),
    teach('Unique titles', '''
        Every page gets its own title and description: duplicates confuse search engines and users with many tabs open.
    '''),
    sread('Length check', [
        line(page('', title='Coilovers | TMS'), 'Short and specific.', ('Good title?', ['Yes', 'No: too short to matter'], 0, '')),
    ], output='title: Coilovers | TMS'),
    quiz(
        ('Where does the meta description show?', ['Under the title in search results', 'On the page'], 0, ''),
        ('Should pages share a title?', ['No, each should be unique', 'Yes'], 0, ''),
    ),
    typealong('Product page head', '''
        ```
        title: S13 Turbo Kit | TMS
        meta: description = Bolt-on turbo kit for the Nissan S13 SR20DET.
        meta: viewport = width=device-width, initial-scale=1
        h1: S13 turbo kit
        ```
    ''', ['html.meta'], [
        walk('A head with charset, title, description and viewport', '', '', '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title>S13 Turbo Kit | TMS</title>\n  <meta name="description" content="Bolt-on turbo kit for the Nissan S13 SR20DET.">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n</head>', '', [out('head', 'title: S13 Turbo Kit | TMS\nmeta: description = Bolt-on turbo kit for the Nissan S13 SR20DET.\nmeta: viewport = width=device-width, initial-scale=1')]),
        walk('The body heading', '', '', '<body>\n  <h1>S13 turbo kit</h1>\n</body>\n</html>', '', [out('body', 'title: S13 Turbo Kit | TMS\nmeta: description = Bolt-on turbo kit for the Nissan S13 SR20DET.\nmeta: viewport = width=device-width, initial-scale=1\nh1: S13 turbo kit')]),
    ]),
    assignment('About page head', '''
        Write a complete page titled `About | MURAYON` with description `Software and engineering from Houston.` and an `h1` `About`.
    ''', ['Outline shows the title, description and heading'],
        page('<h1>About</h1>', title='About | MURAYON', head='\n  <meta name="description" content="Software and engineering from Houston.">'), ['html.meta'],
        [out('Outline shows the title, description and heading', 'title: About | MURAYON\nmeta: description = Software and engineering from Houston.\nh1: About')], ['meta name="description".']),
], [('What does the <title> do?', 'Names the tab and is the headline in search results.')])

lesson(2, 'Social previews', 12, ['html.social'], [
    teach('Open Graph', '''
        When a link is shared on LinkedIn, Discord or iMessage, the preview card comes from **Open Graph** tags:

        ```html
        <meta property="og:title" content="RX-7 FD build">
        <meta property="og:description" content="From shell to 400 hp.">
        <meta property="og:image" content="https://tms.dev/og/fd.jpg">
        <meta property="og:url" content="https://tms.dev/builds/fd">
        ```

        Images should be about 1200×630 and use absolute URLs. `twitter:card` tags do the same for X.
    '''),
    sread('Counting OG tags', [
        line(page('', head='\n  <meta property="og:title" content="FD build">\n  <meta property="og:image" content="https://tms.dev/fd.jpg">'), 'The outline ignores property= metas; the preview services read them.', ('Absolute or relative image URL?', ['Absolute', 'Relative'], 0, '')),
    ], output='title: Page'),
    teach('Test your cards', '''
        LinkedIn's Post Inspector and similar tools show exactly what a shared link will look like and refresh cached previews.
    '''),
    sread('Card text', [
        line(page('<h1>FD build</h1>', head='\n  <meta property="og:description" content="From bare shell to 400 hp.">'), '', ('Does og:description show on the page itself?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\nh1: FD build'),
    quiz(
        ('What controls link previews on social apps?', ['Open Graph meta tags', 'The h1'], 0, ''),
        ('Recommended OG image size?', ['About 1200×630', '100×100'], 0, ''),
    ),
    typealong('Shareable build page', '''
        ```
        title: FD build | TMS
        h1: FD build
        ```
    ''', ['html.social', 'html.meta'], [
        walk('Head with title and four Open Graph tags', '', '', '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title>FD build | TMS</title>\n  <meta property="og:title" content="FD build">\n  <meta property="og:description" content="From bare shell to 400 hp.">\n  <meta property="og:image" content="https://tms.dev/og/fd.jpg">\n  <meta property="og:url" content="https://tms.dev/builds/fd">\n</head>', '', [out('head', 'title: FD build | TMS'), pattern('og', r'og:image"\s+content="https://', 'Use an absolute og:image URL.')]),
        walk('The body', '', '', '<body>\n  <h1>FD build</h1>\n</body>\n</html>', '', [out('body', 'title: FD build | TMS\nh1: FD build')]),
    ]),
    assignment('OG title', '''
        Write a complete page whose head has an `og:title` of `Lap timer` and an `og:image` of `https://murayon.dev/lap.png`, with an `h1` `Lap timer`.
    ''', ['Outline shows the heading', 'Has og:title and og:image tags'],
        page('<h1>Lap timer</h1>', head='\n  <meta property="og:title" content="Lap timer">\n  <meta property="og:image" content="https://murayon.dev/lap.png">'), ['html.social'],
        [out('Outline shows the heading', 'title: Page\nh1: Lap timer'), pattern('Has og:title and og:image tags', r'og:title"\s+content="Lap timer"[\s\S]*og:image"\s+content="https://murayon\.dev/lap\.png"', 'Add both tags.')], ['property="og:..."']),
], [('What is Open Graph?', 'Meta tags that define how a link looks when shared.')])

lesson(3, 'SEO basics', 12, ['html.seo'], [
    teach('Help search engines understand', '''
        - one clear `h1`, logical headings, descriptive link text
        - `<link rel="canonical" href="…">` names the preferred URL when the same page has several
        - `<meta name="robots" content="noindex">` keeps pages (drafts, checkout) out of results
        - **structured data** (JSON-LD) describes products, events and organisations for rich results
        - fast, mobile-friendly, accessible pages rank better
    '''),
    sread('Robots meta', [
        line(page('<h1>Checkout</h1>', head='\n  <meta name="robots" content="noindex">'), '', ('Will this page appear in search?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\nmeta: robots = noindex\nh1: Checkout'),
    teach('JSON-LD', '''
        A `<script type="application/ld+json">` block describes the page in schema.org vocabulary: `{"@type": "Product", "name": "Coilovers", "offers": {"price": "1200"}}`.
    '''),
    sread('Structured data', [
        line(page('<h1>Coilovers</h1>\n<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Product", "name": "Coilovers"}</script>'), 'Scripts are not part of the visible outline.', ('Who reads JSON-LD?', ['Search engines', 'Visitors'], 0, '')),
    ], output='title: Page\nh1: Coilovers'),
    quiz(
        ('What does rel="canonical" do?', ['Names the preferred URL for duplicate pages', 'Speeds up loading'], 0, ''),
        ('How do you keep a page out of search results?', ['meta robots noindex', 'Remove the title'], 0, ''),
    ),
    typealong('Product SEO', '''
        ```
        title: Coilovers | TMS
        meta: description = Adjustable coilovers for the RX-7 FC.
        h1: Coilovers
        ```
    ''', ['html.seo', 'html.meta'], [
        walk('Head with title, description and a canonical link', '', '', '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title>Coilovers | TMS</title>\n  <meta name="description" content="Adjustable coilovers for the RX-7 FC.">\n  <link rel="canonical" href="https://tms.dev/parts/coilovers">\n</head>', '', [out('head', 'title: Coilovers | TMS\nmeta: description = Adjustable coilovers for the RX-7 FC.'), pattern('canonical', r'rel="canonical"', 'Add the canonical link.')]),
        walk('Body with the heading and product JSON-LD', '', '', '<body>\n  <h1>Coilovers</h1>\n  <script type="application/ld+json">{"@context": "https://schema.org", "@type": "Product", "name": "Coilovers"}</script>\n</body>\n</html>', '', [out('body', 'title: Coilovers | TMS\nmeta: description = Adjustable coilovers for the RX-7 FC.\nh1: Coilovers')]),
    ]),
    assignment('Hide a draft', '''
        Write a complete page with `<meta name="robots" content="noindex">` and an `h1` `Draft`.
    ''', ['Outline shows the robots meta and heading'],
        page('<h1>Draft</h1>', head='\n  <meta name="robots" content="noindex">'), ['html.seo'],
        [out('Outline shows the robots meta and heading', 'title: Page\nmeta: robots = noindex\nh1: Draft')], ['meta name="robots".']),
], [('What is structured data?', 'Machine-readable descriptions (JSON-LD) of what a page is about.')])
