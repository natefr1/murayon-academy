# HTML Module 4: media.
MOD[0] = 'html-m04'

CONCEPTS.update({
    'html.images': 'images and alt text',
    'html.responsive': 'responsive images: srcset, sizes, picture',
    'html.av': 'audio and video',
})

lesson(1, 'Images and alt text', 12, ['html.images'], [
    teach('Every image needs alt', '''
        ```html
        <img src="fd.jpg" alt="Yellow RX-7 FD at night" width="800" height="533">
        ```

        - `alt` describes the image for screen readers and when it fails to load. Describe what matters in context, not "image of".
        - Decorative images get an **empty** `alt=""` so screen readers skip them.
        - `width`/`height` reserve space so the page doesn't jump while loading.
        - `loading="lazy"` delays off-screen images.
    '''),
    sread('Alt in practice', [
        line(page('<img src="logo.svg" alt="Trinity Motorsport">\n<img src="divider.png" alt="">\n<img src="broken.png">'), 'The runner flags a missing alt.', ('Which is a problem?', ['The one with no alt attribute', 'The empty alt'], 0, 'Empty alt is correct for decoration.')),
    ], output='title: Page\nimg: Trinity Motorsport\nimg: \nimg: (missing alt!)'),
    teach('Image formats', '''
        JPEG for photos, PNG for screenshots/transparency, SVG for logos and icons (sharp at any size), WebP/AVIF for smaller modern files.
    '''),
    sread('Lazy loading', [
        line(page('<img src="gallery-9.webp" alt="Engine bay after detailing" loading="lazy" width="1200" height="800">'), '', ('What does loading="lazy" do?', ['Loads it when near the viewport', 'Loads it first'], 0, '')),
    ], output='title: Page\nimg: Engine bay after detailing'),
    quiz(
        ('Alt for a purely decorative image?', ['alt=""', 'alt="decoration"'], 0, ''),
        ('Why set width and height?', ['Reserve space and avoid layout jumps', 'Required for display'], 0, ''),
    ),
    typealong('Gallery', '''
        ```
        title: Page
        h2: Gallery
        img: RX-7 FC on jack stands
        img: Finished engine bay
        ```
    ''', ['html.images'], [
        walk('A heading', '', '', '<h2>Gallery</h2>', '', [out('h2', 'title: Page\nh2: Gallery')]),
        walk('Two images with useful alt text, size and lazy loading', '', '', '<img src="fc-1.jpg" alt="RX-7 FC on jack stands" width="800" height="600" loading="lazy">\n<img src="fc-2.jpg" alt="Finished engine bay" width="800" height="600" loading="lazy">', '', [out('gallery', 'title: Page\nh2: Gallery\nimg: RX-7 FC on jack stands\nimg: Finished engine bay')]),
    ], start=hstart()),
    assignment('Logo', '''
        Add an image `logo.svg` with alt `MURAYON` and a decorative `stripe.png` with empty alt.
    ''', ['Outline shows both images'],
        page('<img src="logo.svg" alt="MURAYON">\n<img src="stripe.png" alt="">'), ['html.images'],
        [out('Outline shows both images', 'title: Page\nimg: MURAYON\nimg: ')], ['Empty alt for decoration.'], start=hstart()),
], [('What is alt text for?', 'Describing an image to people who cannot see it.')])

lesson(2, 'Responsive images', 15, ['html.responsive'], [
    teach('The right file for each screen', '''
        Phones shouldn't download desktop-sized photos.

        ```html
        <img src="fd-800.jpg"
             srcset="fd-400.jpg 400w, fd-800.jpg 800w, fd-1600.jpg 1600w"
             sizes="(max-width: 600px) 100vw, 50vw"
             alt="RX-7 FD">
        ```

        `srcset` lists files and their widths; `sizes` tells the browser how wide the image will display; the browser picks the best file. `<picture>` with `<source>` swaps formats (AVIF/WebP) or crops.
    '''),
    sread('picture element', [
        line(page('<picture>\n  <source srcset="fd.avif" type="image/avif">\n  <source srcset="fd.webp" type="image/webp">\n  <img src="fd.jpg" alt="RX-7 FD">\n</picture>'), 'The img is the fallback and carries the alt.', ('Which element holds alt?', ['img', 'source'], 0, '')),
    ], output='title: Page\nimg: RX-7 FD'),
    teach('Choosing by width', '''
        With `sizes="100vw"` on a 400 px-wide phone at 2× density, the browser wants an ~800 px image.
    '''),
    sread('srcset', [
        line(page('<img src="a-800.jpg" srcset="a-400.jpg 400w, a-800.jpg 800w" sizes="100vw" alt="Track map">'), '', ('Who chooses the file?', ['The browser', 'The server'], 0, '')),
    ], output='title: Page\nimg: Track map'),
    quiz(
        ('What does the `w` in srcset mean?', ['The file\'s width in pixels', 'Weight'], 0, ''),
        ('Fallback inside <picture>?', ['The <img>', 'The first <source>'], 0, ''),
    ),
    typealong('Hero image', '''
        ```
        title: Page
        img: S13 drifting through turn 1
        ```
    ''', ['html.responsive', 'html.images'], [
        walk('A picture with WebP and JPEG fallbacks and srcset widths', '', '', '<picture>\n  <source type="image/webp" srcset="hero-800.webp 800w, hero-1600.webp 1600w" sizes="100vw">\n  <img src="hero-800.jpg" srcset="hero-800.jpg 800w, hero-1600.jpg 1600w" sizes="100vw" alt="S13 drifting through turn 1" width="1600" height="900">\n</picture>', '', [out('hero', 'title: Page\nimg: S13 drifting through turn 1'), pattern('srcset', r'srcset="hero-800\.jpg 800w, hero-1600\.jpg 1600w"', 'Give the img a srcset.')]),
    ], start=hstart()),
    assignment('Two sizes', '''
        Add an `img` with `src="map-600.png"`, a `srcset` listing `map-600.png 600w` and `map-1200.png 1200w`, and alt `Circuit map`.
    ''', ['Outline shows the image', 'Has a srcset with both files'],
        page('<img src="map-600.png" srcset="map-600.png 600w, map-1200.png 1200w" alt="Circuit map">'), ['html.responsive'],
        [out('Outline shows the image', 'title: Page\nimg: Circuit map'), pattern('Has a srcset with both files', r'srcset="map-600\.png 600w,\s*map-1200\.png 1200w"', 'List both files with widths.')], ['srcset="file width, file width".'], start=hstart()),
], [('What does srcset do?', 'Offers several image files so the browser can pick the best size.')])

lesson(3, 'Audio and video', 12, ['html.av'], [
    teach('Native media', '''
        ```html
        <video controls width="640" poster="thumb.jpg">
          <source src="launch.webm" type="video/webm">
          <source src="launch.mp4" type="video/mp4">
          <track kind="captions" src="launch.en.vtt" srclang="en" label="English">
          Your browser doesn't support video.
        </video>
        ```

        Always offer `controls`, **captions** (`<track>`) for accessibility, and never autoplay with sound. `<audio controls>` works the same way. YouTube embeds use `<iframe>` (Module 8).
    '''),
    sread('Video with captions', [
        line(page('<figure>\n  <video controls src="dyno.mp4"><track kind="captions" src="dyno.vtt" srclang="en"></video>\n  <figcaption>Dyno pull, 312 hp</figcaption>\n</figure>'), '', ('What makes it accessible to deaf viewers?', ['The captions track', 'controls'], 0, '')),
    ], output='title: Page\nfigure\n  figcaption: Dyno pull, 312 hp'),
    teach('Audio', '''
        Podcasts and engine sound clips: `<audio controls src="13b.mp3"></audio>`, ideally with a transcript nearby.
    '''),
    sread('Audio with transcript', [
        line(page('<audio controls src="idle.mp3"></audio>\n<p>Transcript: brap brap brap.</p>'), '', ('Why the transcript?', ['Accessibility and search', 'It is required'], 0, '')),
    ], output='title: Page\np: Transcript: brap brap brap.'),
    quiz(
        ('What adds captions to a video?', ['<track kind="captions">', '<caption>'], 0, ''),
        ('Autoplay with sound?', ['Avoid it', 'Always'], 0, ''),
    ),
    typealong('Launch video', '''
        ```
        title: Page
        h2: Launch control test
        p: Video shows a 0-60 run in 4.9 s.
        ```
    ''', ['html.av'], [
        walk('A heading and a video with two sources and captions', '', '', '<h2>Launch control test</h2>\n<video controls width="640">\n  <source src="launch.webm" type="video/webm">\n  <source src="launch.mp4" type="video/mp4">\n  <track kind="captions" src="launch.vtt" srclang="en" label="English">\n</video>', '', [out('video', 'title: Page\nh2: Launch control test'), pattern('captions', r'<track\s+kind="captions"', 'Add a captions track.')]),
        walk('A text summary under it', '', '', '<p>Video shows a 0-60 run in 4.9 s.</p>', '', [out('summary', 'title: Page\nh2: Launch control test\np: Video shows a 0-60 run in 4.9 s.')]),
    ], start=hstart()),
    assignment('Engine sound', '''
        Add `<audio controls src="13b.mp3">` and a paragraph `Transcript: idle at 900 rpm.`
    ''', ['Outline shows the transcript', 'Has an audio element with controls'],
        page('<audio controls src="13b.mp3"></audio>\n<p>Transcript: idle at 900 rpm.</p>'), ['html.av'],
        [out('Outline shows the transcript', 'title: Page\np: Transcript: idle at 900 rpm.'), pattern('Has an audio element with controls', r'<audio\s+controls', 'Use <audio controls>.')], ['controls shows the player.'], start=hstart()),
], [('What should every video have?', 'Controls and captions.')])
