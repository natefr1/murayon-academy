# HTML Module 1: web foundations.
MOD[0] = 'html-m01'

CONCEPTS.update({
    'html.web': 'how browsers load pages',
    'html.document': 'the HTML document skeleton',
    'html.elements': 'elements, tags, attributes and nesting',
})

lesson(1, 'How the web works', 10, ['html.web'], [
    teach('Request, response, render', '''
        Typing a URL makes the browser:

        1. look up the server's address (DNS)
        2. send an HTTP **request**
        3. receive an HTML **response**
        4. parse it into a tree of elements (the **DOM**) and draw it, fetching CSS, images and JavaScript as it goes

        **HTML** gives a page structure and meaning, **CSS** styles it, **JavaScript** makes it interactive. In the Academy, running an HTML file prints its **outline**: one line per heading, paragraph, link, image and section.
    '''),
    sread('Your first page', [
        line('<!DOCTYPE html>', 'Tells the browser this is modern HTML.'),
        line('<title>Trinity Motorsport</title>', 'Shown in the browser tab.'),
        line('<h1>Welcome to the shop</h1>', 'A top-level heading.'),
        line('<p>Rotary specialists in Houston.</p>', 'A paragraph.', ('How many lines in the outline?', ['3', '1'], 0, 'title, h1 and p.')),
    ], output='title: Trinity Motorsport\nh1: Welcome to the shop\np: Rotary specialists in Houston.'),
    teach('Whitespace collapses', '''
        Browsers collapse runs of spaces and newlines in text into one space. Line breaks in your source don't create line breaks on the page; elements do.
    '''),
    sread('Collapsed spaces', [
        line('<p>Apex      seals\n   and   rotors</p>', '', ('How is the text shown?', ['`Apex seals and rotors`', 'With the original spacing'], 0, '')),
    ], output='p: Apex seals and rotors'),
    quiz(
        ('Which language gives a page structure?', ['HTML', 'CSS'], 0, ''),
        ('What is the DOM?', ['The tree of elements the browser builds', 'A file format'], 0, ''),
    ),
    typealong('Hello, web', '''
        ```
        title: My first page
        h1: Hello, web
        ```
    ''', ['html.web'], [
        walk('Add the doctype and a title', '', '', '<!DOCTYPE html>\n<title>My first page</title>', '', [out('title', 'title: My first page')]),
        walk('Add a heading', '', '', '<h1>Hello, web</h1>', '', [out('h1', 'title: My first page\nh1: Hello, web')]),
    ]),
    assignment('About line', '''
        Make a page titled `About`, with an `h1` saying `Nathan Muraya` and a paragraph saying `Developer in Houston.`
    ''', ['Outline shows the title, heading and paragraph'],
        '<!DOCTYPE html>\n<title>About</title>\n<h1>Nathan Muraya</h1>\n<p>Developer in Houston.</p>', ['html.web'],
        [out('Outline shows the title, heading and paragraph', 'title: About\nh1: Nathan Muraya\np: Developer in Houston.')], ['title, h1, p.']),
], [('HTML, CSS, JavaScript?', 'Structure, style, behaviour.')])

lesson(2, 'The document skeleton', 12, ['html.document'], [
    teach('Every page has the same frame', '''
        ```html
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="utf-8">
          <meta name="viewport" content="width=device-width, initial-scale=1">
          <title>Page title</title>
        </head>
        <body>
          … visible content …
        </body>
        </html>
        ```

        `<head>` holds information **about** the page; `<body>` holds what's shown. `lang` helps screen readers and translation; the viewport meta makes phones render at the right width.
    '''),
    sread('Head vs body', [
        line(page('<h1>Parts</h1>', title='TMS Parts', head='\n  <meta name="viewport" content="width=device-width, initial-scale=1">'), 'A complete document.', ('Is the viewport meta visible on the page?', ['No, it is metadata', 'Yes'], 0, 'The outline lists it because it matters, but browsers don\'t display it.')),
    ], output='title: TMS Parts\nmeta: viewport = width=device-width, initial-scale=1\nh1: Parts'),
    teach('Character encoding', '''
        `<meta charset="utf-8">` must come first in `<head>` so text like `é`, `日本` and `°` display correctly.
    '''),
    sread('UTF-8 text', [
        line(page('<p>Coolant: 92 °C — 日本語 OK</p>'), '', ('Do the symbols survive?', ['Yes, with UTF-8', 'No'], 0, '')),
    ], output='title: Page\np: Coolant: 92 °C — 日本語 OK'),
    quiz(
        ('Where does the title go?', ['In <head>', 'In <body>'], 0, ''),
        ('What does lang="en" help?', ['Screen readers and translation', 'Page speed'], 0, ''),
    ),
    typealong('Full skeleton', '''
        ```
        title: Garage
        h1: Garage log
        p: Oil changed today.
        ```
    ''', ['html.document', 'html.web'], [
        walk('Doctype, html, head with charset and title', '', '', '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title>Garage</title>\n</head>', '', [out('head', 'title: Garage')]),
        walk('The body with a heading and paragraph, then close html', '', '', '<body>\n  <h1>Garage log</h1>\n  <p>Oil changed today.</p>\n</body>\n</html>', '', [out('body', 'title: Garage\nh1: Garage log\np: Oil changed today.')]),
    ]),
    assignment('Contact page', '''
        Write a complete document (doctype, html with lang, head with charset and title `Contact`, body) whose body has `h1` `Contact us` and a paragraph `Call 713-555-0142.`
    ''', ['Outline shows Contact, Contact us and the phone paragraph'],
        page('<h1>Contact us</h1>\n<p>Call 713-555-0142.</p>', title='Contact'), ['html.document'],
        [out('Outline shows Contact, Contact us and the phone paragraph', 'title: Contact\nh1: Contact us\np: Call 713-555-0142.')], ['Use the full skeleton.']),
], [('What goes in <head>?', 'Information about the page: charset, title, metadata, stylesheets.')])

lesson(3, 'Elements and attributes', 12, ['html.elements'], [
    teach('Tags, nesting, attributes', '''
        An **element** is an opening tag, content and a closing tag: `<p>text</p>`. Some are **void** (no closing tag): `<img>`, `<br>`, `<input>`, `<meta>`.

        **Attributes** add information inside the opening tag: `<a href="/parts">`, `<img src="rx7.jpg" alt="Red RX-7">`. Elements **nest** like boxes: close the inner one before the outer one.
    '''),
    sread('Attributes', [
        line(page('<p>See our <a href="/parts">parts catalogue</a>.</p>\n<img src="fd.jpg" alt="Yellow RX-7 FD">'), '', ('What does the outline show for the image?', ['Its alt text', 'Its file name'], 0, '')),
    ], output='title: Page\np: See our parts catalogue (-> /parts).\nimg: Yellow RX-7 FD'),
    teach('Nesting errors', '''
        `<p><strong>bold</p></strong>` closes in the wrong order. Browsers guess at a fix; the Academy runner reports it so you learn the right shape.
    '''),
    sread('Correct nesting', [
        line(page('<p>Torque is <strong>critical</strong> here.</p>'), '`strong` closes before `p`.', ('Is this nested correctly?', ['Yes', 'No'], 0, '')),
    ], output='title: Page\np: Torque is critical here.'),
    quiz(
        ('Which element is void?', ['<img>', '<p>'], 0, ''),
        ('Where do attributes go?', ['Inside the opening tag', 'Inside the closing tag'], 0, ''),
    ),
    typealong('Product card', '''
        ```
        title: Parts
        h2: Cold air intake
        img: Chrome cold air intake
        p: $249 (-> /parts/intake).
        ```
    ''', ['html.elements', 'html.document'], [
        walk('A heading for the product', '', '', '<h2>Cold air intake</h2>', '', [out('h2', 'title: Parts\nh2: Cold air intake')]),
        walk('An image with alt text', '', '', '<img src="intake.jpg" alt="Chrome cold air intake">', '', [out('img', 'title: Parts\nh2: Cold air intake\nimg: Chrome cold air intake')]),
        walk('A paragraph containing a link', '', '', '<p><a href="/parts/intake">$249</a>.</p>', '', [out('link', 'title: Parts\nh2: Cold air intake\nimg: Chrome cold air intake\np: $249 (-> /parts/intake).')]),
    ], start=hstart('Parts')),
    assignment('Emphasis', '''
        Add a paragraph `Never exceed 7500 rpm.` where `7500 rpm` is wrapped in `<strong>`, correctly nested.
    ''', ['Outline shows the paragraph', '`7500 rpm` is inside `<strong>`'],
        page('<p>Never exceed <strong>7500 rpm</strong>.</p>'), ['html.elements'],
        [out('Outline shows the paragraph', 'title: Page\np: Never exceed 7500 rpm.'), pattern('`7500 rpm` is inside `<strong>`', r'<p>Never exceed <strong>7500 rpm</strong>\.</p>', 'Wrap 7500 rpm in strong, inside the p.')], ['Close strong before p.'], start=hstart()),
], [('What is a void element?', 'One with no closing tag, like <img> or <br>.')])
