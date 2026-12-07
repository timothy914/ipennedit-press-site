#!/usr/bin/env python3
"""Builds every page in site/ from the shared header, nav and footer below.

Run:  python3 src/build.py
Then commit and push. Cloudflare publishes the site/ folder.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import issue_signal

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://ipenneditpress.com"

KINDLE_FREQUENCY = "https://www.amazon.com/dp/B0H7NWJTVX"
KINDLE_BEGINNING = "https://www.amazon.com/dp/B0HFCYQGKM"
SP_SITE = "https://spigiproducts.com"

NAV = [
    ("/", "Home", "home"),
    ("/the-frequency/", "The Frequency", "frequency"),
    ("/#books", "Books", "books"),
    ("/#writers", "For Writers", "writers"),
    ("/about/", "About", "about"),
]

EXT = '<span class="sr-only"> (opens in a new tab)</span>'


def head(title, desc, path):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/img/cover-the-frequency.jpg">
<meta name="theme-color" content="#0F1E2D">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/EBGaramond-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(active):
    cur = ' aria-current="page"'
    items = "".join(
        f'<li><a href="{href}"{cur if key == active else ""}>{label}</a></li>'
        for href, label, key in NAV
    )
    return f"""<header class="site-head">
  <div class="wrap">
    <a class="mark" href="/"><img src="/img/ipennedit-logo-ink.svg" alt="iPennedIt Publishing home" width="580" height="161"></a>
    <nav class="nav" aria-label="Main">
      <button class="nav-toggle" aria-expanded="false" aria-controls="nav-list">Menu</button>
      <ul id="nav-list">{items}</ul>
    </nav>
  </div>
</header>
<main id="main">
"""


FOOTER = f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <div>
      <img class="foot-logo" src="/img/ipennedit-logo-ivory.svg" alt="iPennedIt Publishing" width="580" height="161" loading="lazy">
      <p>An independent press publishing writing that turns the reader inward first, and connecting writers ready to share their stories.</p>
    </div>
    <ul aria-label="Footer">
      <li><a href="/the-frequency/">The Frequency</a></li>
      <li><a href="/#books">Books</a></li>
      <li><a href="/about/">About</a></li>
      <li><a href="/#join">Join the mailing list</a></li>
      <li><a href="{SP_SITE}" target="_blank" rel="noopener">Spigelmeyer Productions{EXT}</a></li>
    </ul>
    <p class="legal">&copy; 2026 iPennedIt Publishing &middot; A Spigelmeyer Productions imprint</p>
  </div>
</footer>
<script src="/js/site.js" defer></script>
</body>
</html>
"""


def signup(heading, lede, dark=True, default="reader"):
    """The mailing-list form. Posts to the site Worker at /api/subscribe."""
    def radio(val, label):
        checked = " checked" if val == default else ""
        return f'<label class="choice"><input type="radio" name="interest" value="{val}"{checked}> <span>{label}</span></label>'
    return f"""
<section class="section {'dark' if dark else 'cream'} signup" id="join" aria-labelledby="join-h">
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker">The Mailing List</p>
      <h2 id="join-h">{heading}</h2>
      <p class="lede">{lede}</p>
    </div>
    <form class="form reveal" action="/api/subscribe" method="post" data-signup novalidate>
      <div class="field">
        <label for="su-name">First name <span class="opt">(optional)</span></label>
        <input id="su-name" name="name" type="text" autocomplete="given-name" maxlength="120">
      </div>
      <div class="field">
        <label for="su-email">Email address</label>
        <input id="su-email" name="email" type="email" autocomplete="email" required maxlength="200" aria-describedby="su-email-err">
        <p class="field-err" id="su-email-err" hidden></p>
      </div>
      <fieldset class="field">
        <legend>I'm interested as a</legend>
        <div class="choices">{radio("reader","Reader")}{radio("writer","Writer")}{radio("both","Both")}</div>
      </fieldset>
      <div class="hp" aria-hidden="true"><label for="su-website">Leave this empty</label><input id="su-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
      <input type="hidden" name="t" value="">
      <input type="hidden" name="page" value="">
      <button class="btn btn-brass" type="submit">Join the list</button>
      <p class="form-note">New issues, new books and publishing news. No spam, and you can ask to be removed any time.</p>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
"""


def page(path, title, desc, active, body):
    return head(title, desc, path) + header(active) + body + FOOTER


HOME = f"""
<section class="hero">
  <div class="wrap">
    <p class="kicker">An independent press</p>
    <h1>Publishing that turns the reader inward first.</h1>
    <p class="lede read">iPennedIt publishes books and journals that begin within, and connects aspiring writers ready to share their own stories.</p>
    <div class="ctas">
      <a class="btn btn-brass" href="/the-frequency/">Enter The Frequency</a>
      <a class="btn" href="#writers">Share your story</a>
    </div>
  </div>
</section>

<section class="section dark" aria-labelledby="freq-h">
  <div class="wrap split">
    <div class="split-media reveal"><img class="cover" src="/img/cover-the-frequency.jpg" alt="Cover of The Frequency, Issue 1: Signal" width="600" height="795"></div>
    <div class="reveal">
      <p class="kicker">The Journal</p>
      <h2 id="freq-h">The Frequency</h2>
      <p class="sub">A Quarterly Journal of Depth &amp; Resonance</p>
      <p>Each issue pairs long-form articles with personal testimony, tracing where the world's wisdom traditions meet, and naming honestly where they part.</p>
      <p>Issue 1, <em>Signal</em>, is available now. Issue 2, <em>Liminal</em>, arrives Winter 2026.</p>
      <div class="ctas">
        <a class="btn btn-brass" href="/the-frequency/">Explore the journal</a>
        <a class="btn" href="/the-frequency/signal/">Read the free preview</a>
      </div>
    </div>
  </div>
</section>

<section class="section cream" id="books" aria-labelledby="books-h">
  <div class="wrap">
    <p class="kicker">The List</p>
    <h2 id="books-h">Books &amp; Issues</h2>
    <div class="cards">
      <article class="card reveal">
        <img class="cover" src="/img/cover-in-the-beginning.jpg" alt="Cover of In The Beginning: A Return to Center by Timothy Lee Spigelmeyer Jr." loading="lazy">
        <span class="status">Available now</span>
        <h3>In The Beginning</h3>
        <p class="sub">A Return to Center</p>
        <p>A memoir by Timothy Lee Spigelmeyer Jr.</p>
        <div class="ctas"><a class="btn" href="{KINDLE_BEGINNING}" target="_blank" rel="noopener">Get it on Kindle{EXT}</a></div>
      </article>
      <article class="card reveal">
        <img class="cover" src="/img/cover-the-frequency.jpg" alt="Cover of The Frequency, Issue 1: Signal" loading="lazy">
        <span class="status">Available now</span>
        <h3>The Frequency</h3>
        <p class="sub">Issue 1: Signal</p>
        <p>The opening issue of the journal's first season.</p>
        <div class="ctas"><a class="btn" href="/the-frequency/signal/">Read the preview</a><a class="btn" href="{KINDLE_FREQUENCY}" target="_blank" rel="noopener">Kindle{EXT}</a></div>
      </article>
      <article class="card reveal">
        <span class="status soon">Winter 2026</span>
        <h3>The Frequency</h3>
        <p class="sub">Issue 2: Liminal</p>
        <p>An issue on thresholds and transformation.</p>
        <div class="ctas"><a class="btn" href="#join">Get notified</a></div>
      </article>
    </div>
  </div>
</section>

<section class="section dark" id="writers" aria-labelledby="writers-h">
  <div class="wrap">
    <div class="read reveal">
      <p class="kicker">For Writers &middot; Coming soon</p>
      <h2 id="writers-h">Your story belongs in the world.</h2>
      <p class="lede">iPennedIt is building a place for aspiring writers: guidance on writing, design and publishing, from first draft to finished book, a community of fellow writers, and a path to share your story alongside ours.</p>
      <div class="ctas"><a class="btn btn-brass" href="#join">Get notified</a></div>
    </div>
  </div>
</section>

<section class="section" id="coming" aria-labelledby="coming-h">
  <div class="wrap">
    <div class="read reveal">
      <p class="kicker">On the horizon</p>
      <h2 id="coming-h">Coming to iPennedIt</h2>
      <p class="lede">The press is growing. Here is what's on the way.</p>
    </div>
    <ul class="horizon">
      <li class="reveal">
        <span class="status">Winter 2026</span>
        <h3>The Frequency, Issue 2: <em>Liminal</em></h3>
        <p>An issue on thresholds and transformation.</p>
      </li>
      <li class="reveal">
        <span class="status soon">Coming soon</span>
        <h3>The Reading Room</h3>
        <p>The Frequency as an interactive journal, read in full by members, with narration, video and the complete archive. A free preview of every issue for all readers.</p>
        <a href="/the-frequency/#reading-room">About membership</a>
      </li>
      <li class="reveal">
        <span class="status soon">Coming soon</span>
        <h3>Resources for writers</h3>
        <p>Guidance on writing, design and publishing, from first draft to finished book.</p>
      </li>
      <li class="reveal">
        <span class="status soon">Coming soon</span>
        <h3>A community for writers</h3>
        <p>A place for aspiring writers, authors and publishers to meet, share their work and support one another.</p>
      </li>
    </ul>
    <div class="ctas reveal"><a class="btn btn-brass" href="#join">Get notified as each one opens</a></div>
  </div>
</section>
""" + signup("Stay close to the work.",
             "Be the first to hear when a new issue of The Frequency is published, when a new book arrives, and when our resources for writers open.")

FREQUENCY = f"""
<section class="hero">
  <div class="wrap split">
    <div class="split-media"><img class="cover" src="/img/cover-the-frequency.jpg" alt="Cover of The Frequency, Issue 1: Signal" width="600" height="795"></div>
    <div>
      <p class="kicker">iPennedIt Publishing</p>
      <h1>The Frequency</h1>
      <p class="sub">A Quarterly Journal of Depth &amp; Resonance</p>
      <p class="lede">Long-form articles and personal testimony, woven together across seasons, on what it means to return to center.</p>
      <p class="note">ISSN registered with the Library of Congress.</p>
      <div class="ctas">
        <a class="btn btn-brass" href="#issues">See the issues</a>
        <a class="btn" href="#reading-room">The Reading Room</a>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="about-h">
  <div class="wrap">
    <div class="read reveal">
      <p class="kicker">About the journal</p>
      <h2 id="about-h">Where the traditions meet</h2>
      <p>The Frequency follows a single question through the world's wisdom traditions, issue by issue. Each article is paired with testimony, so ideas are always met by lived experience.</p>
      <p>The journal holds itself to a simple standard: where traditions truly converge, show it; where they differ, say so plainly; and honor every practitioner, whatever their path.</p>
    </div>
  </div>
</section>

<section class="section cream" id="issues" aria-labelledby="issues-h">
  <div class="wrap">
    <p class="kicker">Season One</p>
    <h2 id="issues-h">The Issues</h2>
    <ol class="issues">
      <li class="reveal">
        <span class="no">Issue 1</span>
        <div><h3>Signal</h3><p>The founding issue. Read <em>The Root</em> in full and the opening of every piece, free.</p></div>
        <div class="ctas" style="margin-top:0">
          <a class="btn" href="/the-frequency/signal/">Free preview</a>
          <a class="btn btn-brass" href="{KINDLE_FREQUENCY}" target="_blank" rel="noopener">Kindle{EXT}</a>
        </div>
      </li>
      <li class="reveal">
        <span class="no">Issue 2</span>
        <div><h3>Liminal</h3><p>Thresholds and transformation. Arriving Winter 2026.</p></div>
        <div class="ctas" style="margin-top:0"><a class="btn" href="#join">Get notified</a></div>
      </li>
    </ol>
  </div>
</section>

<section class="section" aria-label="Inside the journal">
  <div class="wrap">
    <figure class="spread reveal">
      <img src="/img/frequency-spread.jpg" alt="Inside The Frequency, Issue 1: Signal" width="1400" height="1076" loading="lazy">
      <figcaption>Inside Issue 1 &middot; Signal</figcaption>
    </figure>
  </div>
</section>

<section class="section dark" id="reading-room" aria-labelledby="room-h">
  <div class="wrap">
    <div class="read reveal">
      <p class="kicker">Membership &middot; Coming soon</p>
      <h2 id="room-h">The Reading Room</h2>
      <p class="lede">The Frequency is becoming an interactive journal, read in full by members here at iPennedIt Publishing.</p>
    </div>
    <ul class="perks reveal">
      <li><strong>Every issue in full</strong><span>Articles and testimonies, designed to be read on any screen.</span></li>
      <li><strong>Narration</strong><span>Listen to each piece read aloud.</span></li>
      <li><strong>The Inner Thread</strong><span>Video episodes paired with each issue's themes.</span></li>
      <li><strong>The archive</strong><span>Every past issue, always available to members.</span></li>
    </ul>
    <div class="read reveal" style="margin-top:2.5rem">
      <p>Not a member? Every issue will open with a free preview for all readers.</p>
      <div class="ctas"><a class="btn btn-brass" href="#join">Be first to join</a></div>
    </div>
  </div>
</section>
""" + signup("Never miss an issue.",
             "Get word the moment each new issue of The Frequency is published, and be first in line when the Reading Room opens.", dark=False)

ABOUT = f"""
<section class="hero">
  <div class="wrap read">
    <p class="kicker">About the press</p>
    <h1>Inward first.</h1>
    <p class="lede">iPennedIt is an independent press for writing that returns the reader to themselves before it turns them outward, and a home for writers who are ready to share their stories.</p>
  </div>
</section>

<section class="section" aria-labelledby="what-h">
  <div class="wrap">
    <div class="read reveal">
      <p class="kicker">What we publish</p>
      <h2 id="what-h">Books and journals that begin within</h2>
      <p>Our flagship is <a href="/the-frequency/"><em>The Frequency</em></a>, a quarterly journal of depth and resonance that pairs long-form articles with personal testimony. Alongside it, the press publishes books on memoir, reflection and personal development.</p>
      <hr class="rule">
      <p class="kicker">For writers</p>
      <h2>A path to publication</h2>
      <p>Every story carries something only its writer can give. iPennedIt is building resources and a community to help aspiring writers take theirs from first draft to finished book.</p>
    </div>
  </div>
</section>

<section class="section cream" aria-labelledby="founder-h">
  <div class="wrap">
    <div class="read reveal">
      <p class="kicker">From the founder</p>
      <h2 id="founder-h">Timothy Lee Spigelmeyer Jr.</h2>
      <p>iPennedIt was founded by Timothy Lee Spigelmeyer Jr., a U.S. Navy veteran, designer and author, and is part of <a href="{SP_SITE}" target="_blank" rel="noopener">Spigelmeyer Productions{EXT}</a>.</p>
    </div>
  </div>
</section>
"""

SUBSCRIBED = """
<section class="hero">
  <div class="wrap read">
    <p class="kicker">The Mailing List</p>
    <h1>You're on the list.</h1>
    <p class="lede">Thank you for joining. We'll write when there's a new issue, a new book or news for writers.</p>
    <div class="ctas"><a class="btn btn-brass" href="/the-frequency/">Explore The Frequency</a><a class="btn" href="/">Home</a></div>
  </div>
</section>
<script>
if (location.search.indexOf('error=1') > -1) {
  document.querySelector('h1').textContent = 'Something went wrong.';
  document.querySelector('.lede').innerHTML = 'We could not add you just now. Please <a href="/#join">try again</a> in a moment.';
}
</script>
"""

NOT_FOUND = """
<section class="hero">
  <div class="wrap read">
    <p class="kicker">Page not found</p>
    <h1>This page has drifted off the signal.</h1>
    <p class="lede">The page you were looking for isn't here. Return to the beginning, or visit the journal.</p>
    <div class="ctas"><a class="btn btn-brass" href="/">Home</a><a class="btn" href="/the-frequency/">The Frequency</a></div>
  </div>
</section>
"""

PAGES = {
    "index.html": page("/", "iPennedIt Publishing | Books & The Frequency",
                       "iPennedIt is an independent press publishing books and journals that turn the reader inward first, including The Frequency, and connecting aspiring writers ready to share their stories.",
                       "home", HOME),
    "the-frequency/index.html": page("/the-frequency/", "The Frequency | A Quarterly Journal of Depth & Resonance",
                                     "The Frequency pairs long-form articles with personal testimony, tracing where the world's wisdom traditions meet. Published by iPennedIt Publishing.",
                                     "frequency", FREQUENCY),
    "about/index.html": page("/about/", "About | iPennedIt Publishing",
                             "iPennedIt is an independent press for writing that turns the reader inward first, and a home for aspiring writers ready to share their stories.",
                             "about", ABOUT),
    "the-frequency/signal/index.html": page("/the-frequency/signal/", "Signal | The Frequency, Issue 1 | Free Preview",
        "Read The Root in full and the opening of every piece in Signal, the founding issue of The Frequency, a quarterly journal of depth and resonance.",
        "frequency", issue_signal.body(signup)),
    "subscribed/index.html": page("/subscribed/", "You're on the list | iPennedIt Publishing",
                                  "Thank you for joining the iPennedIt mailing list.", "", SUBSCRIBED),
    "404.html": page("/404.html", "Page not found | iPennedIt Publishing", "Page not found.", "", NOT_FOUND),
}

for name, html in PAGES.items():
    out = SITE / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in ["/", "/the-frequency/", "/the-frequency/signal/", "/about/"])
    + "</urlset>\n")
(SITE / "_headers").write_text(
    "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n"
    "/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n")
print("Built:", ", ".join(PAGES))
