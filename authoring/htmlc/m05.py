# HTML Module 5: forms.
MOD[0] = 'html-m05'

CONCEPTS.update({
    'html.inputs': 'form, input types and labels',
    'html.validation': 'built-in validation attributes',
    'html.controls': 'select, textarea, radio, checkbox and fieldset',
})

lesson(1, 'Inputs and labels', 15, ['html.inputs'], [
    teach('Collecting data', '''
        ```html
        <form action="/subscribe" method="post">
          <label for="email">Email</label>
          <input id="email" name="email" type="email">
          <button type="submit">Subscribe</button>
        </form>
        ```

        - `name` is the key sent to the server.
        - Every input needs a `<label>` linked by `for`/`id`: clicking the label focuses the input, and screen readers announce it.
        - `type` picks the keyboard and validation: `email`, `tel`, `number`, `date`, `password`, `search`.
    '''),
    sread('A subscribe form', [
        line(page('<form action="/subscribe" method="post">\n  <label for="email">Email</label>\n  <input id="email" name="email" type="email">\n  <button type="submit">Subscribe</button>\n</form>'), '', ('Where is the data sent?', ['/subscribe', 'email'], 0, '')),
    ], output='title: Page\nform -> /subscribe\n  label: Email\n  input: email email\n  button: Subscribe'),
    teach('GET vs POST', '''
        `method="get"` puts data in the URL (searches, filters); `method="post"` sends it in the body (anything that changes data or is private).
    '''),
    sread('A search form', [
        line(page('<form action="/search" method="get" role="search">\n  <label for="q">Search parts</label>\n  <input id="q" name="q" type="search">\n</form>'), '', ('Which method suits search?', ['GET', 'POST'], 0, '')),
    ], output='title: Page\nform -> /search\n  label: Search parts\n  input: search q'),
    quiz(
        ('What links a label to an input?', ['for matching the input\'s id', 'Putting them next to each other'], 0, ''),
        ('Which attribute names the value sent to the server?', ['name', 'id'], 0, ''),
    ),
    typealong('Booking form', '''
        ```
        title: Page
        form -> /book
          label: Your name
          input: text name
          label: Phone
          input: tel phone
          button: Book service
        ```
    ''', ['html.inputs'], [
        walk('Open the form and add a labelled name field', '', '', '<form action="/book" method="post">\n  <label for="name">Your name</label>\n  <input id="name" name="name" type="text">', '', [out('name', 'title: Page\nform -> /book\n  label: Your name\n  input: text name')]),
        walk('A phone field, a submit button, and close the form', '', '', '  <label for="phone">Phone</label>\n  <input id="phone" name="phone" type="tel">\n  <button type="submit">Book service</button>\n</form>', '', [out('form', 'title: Page\nform -> /book\n  label: Your name\n  input: text name\n  label: Phone\n  input: tel phone\n  button: Book service')]),
    ], start=hstart()),
    assignment('Login form', '''
        Build a form posting to `/login` with labelled `email` (type email) and `password` (type password) inputs and a `Log in` button.
    ''', ['Outline shows the login form'],
        page('<form action="/login" method="post">\n  <label for="email">Email</label>\n  <input id="email" name="email" type="email">\n  <label for="password">Password</label>\n  <input id="password" name="password" type="password">\n  <button type="submit">Log in</button>\n</form>'), ['html.inputs'],
        [out('Outline shows the login form', 'title: Page\nform -> /login\n  label: Email\n  input: email email\n  label: Password\n  input: password password\n  button: Log in')], ['Two label/input pairs and a button.'], start=hstart()),
], [('Why must inputs have labels?', 'Screen readers announce them and clicking the label focuses the input.')])

lesson(2, 'Validation', 12, ['html.validation'], [
    teach('Checks before submit', '''
        Browsers validate for free:

        | attribute | rule |
        |---|---|
        | `required` | must be filled |
        | `minlength` / `maxlength` | text length |
        | `min` / `max` / `step` | numbers and dates |
        | `pattern="[A-Z0-9]{17}"` | regex (e.g. a VIN) |
        | `type="email"` | email shape |

        Always validate **again on the server**: browser checks are for convenience, not security.
    '''),
    sread('Required fields', [
        line(page('<form action="/vin">\n  <label for="vin">VIN</label>\n  <input id="vin" name="vin" required pattern="[A-HJ-NPR-Z0-9]{17}">\n</form>'), 'VINs are 17 characters without I, O or Q.', ('Is the server check still needed?', ['Yes', 'No'], 0, '')),
    ], output='title: Page\nform -> /vin\n  label: VIN\n  input: text vin (required)'),
    teach('Helpful hints', '''
        Tell people the rule up front with visible help text, linked by `aria-describedby`, instead of only showing errors after.
    '''),
    sread('Number limits', [
        line(page('<label for="boost">Boost (psi)</label>\n<input id="boost" name="boost" type="number" min="0" max="25" step="0.5">'), '', ('Is 30 allowed?', ['No', 'Yes'], 0, '')),
    ], output='title: Page\nlabel: Boost (psi)\ninput: number boost'),
    quiz(
        ('Is browser validation enough for security?', ['No, validate on the server too', 'Yes'], 0, ''),
        ('Which attribute makes a field mandatory?', ['required', 'needed'], 0, ''),
    ),
    typealong('Signup with rules', '''
        ```
        title: Page
        form -> /signup
          label: Username
          input: text username (required)
          label: Age
          input: number age (required)
        ```
    ''', ['html.validation', 'html.inputs'], [
        walk('A required username of 3-16 characters', '', '', '<form action="/signup" method="post">\n  <label for="username">Username</label>\n  <input id="username" name="username" required minlength="3" maxlength="16">', '', [out('user', 'title: Page\nform -> /signup\n  label: Username\n  input: text username (required)')]),
        walk('A required age between 16 and 99, then close', '', '', '  <label for="age">Age</label>\n  <input id="age" name="age" type="number" required min="16" max="99">\n</form>', '', [out('age', 'title: Page\nform -> /signup\n  label: Username\n  input: text username (required)\n  label: Age\n  input: number age (required)'), pattern('limits', r'min="16"\s+max="99"', 'Add min and max.')]),
    ], start=hstart()),
    assignment('Required email', '''
        Add a labelled email input named `email` that is `required`.
    ''', ['Outline shows a required email input'],
        page('<label for="email">Email</label>\n<input id="email" name="email" type="email" required>'), ['html.validation'],
        [out('Outline shows a required email input', 'title: Page\nlabel: Email\ninput: email email (required)')], ['type="email" required.'], start=hstart()),
], [('Where must validation always happen?', 'On the server (browser checks are a convenience).')])

lesson(3, 'More controls', 15, ['html.controls'], [
    teach('Choices and long text', '''
        - `<select>` + `<option>`: pick from a list
        - radio buttons (same `name`): pick exactly one
        - checkboxes: pick any
        - `<textarea>`: multi-line text
        - `<fieldset>` + `<legend>`: group related controls (required for radio groups)
    '''),
    sread('Select', [
        line(page('<label for="make">Make</label>\n<select id="make" name="make">\n  <option>Mazda</option>\n  <option>Nissan</option>\n</select>'), '', ('How many options?', ['2', '1'], 0, '')),
    ], output='title: Page\nlabel: Make\noption: Mazda\noption: Nissan'),
    teach('Radio groups', '''
        Radios sharing `name="drive"` are one group. Wrap them in a fieldset with a legend so the question is announced.
    '''),
    sread('Fieldset', [
        line(page('<fieldset>\n  <legend>Drivetrain</legend>\n  <input type="radio" id="rwd" name="drive" value="rwd"><label for="rwd">RWD</label>\n  <input type="radio" id="awd" name="drive" value="awd"><label for="awd">AWD</label>\n</fieldset>'), '', ('What groups the radios?', ['The shared name', 'The fieldset only'], 0, '')),
    ], output='title: Page\nfieldset\n  legend: Drivetrain\n  input: radio drive\n  label: RWD\n  input: radio drive\n  label: AWD'),
    quiz(
        ('How do radios form one group?', ['Same name attribute', 'Same id'], 0, ''),
        ('What labels a fieldset?', ['<legend>', '<caption>'], 0, ''),
    ),
    typealong('Service request', '''
        ```
        title: Page
        form -> /service
          label: Service
          option: Oil change
          option: Alignment
          label: Notes
          label: Notes are optional
          button: Send
        ```
    ''', ['html.controls', 'html.inputs'], [
        walk('A select of services', '', '', '<form action="/service" method="post">\n  <label for="svc">Service</label>\n  <select id="svc" name="service">\n    <option>Oil change</option>\n    <option>Alignment</option>\n  </select>', '', [out('select', 'title: Page\nform -> /service\n  label: Service\n  option: Oil change\n  option: Alignment')]),
        walk('A textarea for notes and a submit button', '', '', '  <label for="notes">Notes</label>\n  <textarea id="notes" name="notes" rows="4"></textarea>\n  <label>Notes are optional</label>\n  <button type="submit">Send</button>\n</form>', '', [out('rest', 'title: Page\nform -> /service\n  label: Service\n  option: Oil change\n  option: Alignment\n  label: Notes\n  label: Notes are optional\n  button: Send'), pattern('textarea', r'<textarea\s+id="notes"\s+name="notes"', 'Add the textarea.')]),
    ], start=hstart()),
    assignment('Extras', '''
        Make a `fieldset` with legend `Extras` and two checkboxes named `extras`: `Tint` and `Ceramic coat` (each with a label).
    ''', ['Outline shows the extras fieldset'],
        page('<fieldset>\n  <legend>Extras</legend>\n  <input type="checkbox" id="tint" name="extras" value="tint"><label for="tint">Tint</label>\n  <input type="checkbox" id="coat" name="extras" value="coat"><label for="coat">Ceramic coat</label>\n</fieldset>'), ['html.controls'],
        [out('Outline shows the extras fieldset', 'title: Page\nfieldset\n  legend: Extras\n  input: checkbox extras\n  label: Tint\n  input: checkbox extras\n  label: Ceramic coat')], ['type="checkbox".'], start=hstart()),
], [('Radio vs checkbox?', 'Radio: pick one of a group. Checkbox: pick any.')])
