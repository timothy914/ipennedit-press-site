"""The Frequency, Issue 1: Signal. Public preview page.

The Root is published in full. Every other piece shows its opening only;
the full issue is reserved for the members' Reading Room.
Text is taken from the Fall 2026 print/digital edition.
"""

KINDLE = "https://www.amazon.com/dp/B0H7NWJTVX"
EXT = '<span class="sr-only"> (opens in a new tab)</span>'
IMG = "/img/signal/"


def para(*ps):
    return "".join(f"<p>{p}</p>" for p in ps)


def preview(anchor, dept, title, sub, img, alt, paragraphs, page):
    """The opening of a piece, ending in a soft fade and an invitation."""
    return f"""
<article class="opening reveal" id="{anchor}" aria-labelledby="{anchor}-h">
  <figure class="opening-media"><img src="{IMG}{img}" alt="{alt}" loading="lazy"></figure>
  <div class="opening-text">
    <p class="kicker">{dept} <span class="pg">&middot; p. {page}</span></p>
    <h3 id="{anchor}-h">{title}</h3>
    <p class="sub">{sub}</p>
    <div class="fade">{para(*paragraphs)}</div>
    <p class="continue"><span>Continue reading in the Reading Room</span><a href="#reading-room-cta">How to read the full issue</a></p>
  </div>
</article>"""


CONTENTS = [
    ("note", "A Note Before We Begin", "From the founding editor", "Preview", "01"),
    ("threshold", "The Threshold", "On [re]orientation and intention", "Preview", "06"),
    ("the-root", "The Root", "Etymology and language", "Read in full", "12"),
    ("the-body", "The Body", "Physiology, somatic science and the emotional instrument", "Preview", "18"),
    ("deep-field-one", "The Deep Field, Essay One", "The mental dimension of the instrument", "Preview", "26"),
    ("deep-field-two", "The Deep Field, Essay Two", "The spiritual dimension of the instrument", "Preview", "32"),
    ("shadow-side", "The Shadow Side", "Depth psychology and the distorted instrument", "Preview", "42"),
    ("the-lens", "The Lens", "The prepared receiver across civilizations", "Preview", "48"),
    ("the-library", "The Library", "Eight texts spanning the fourfold instrument", "Preview", "54"),
    ("the-return", "The Return", "Integration across all four dimensions", "Preview", "64"),
]


def contents():
    rows = "".join(
        f'<li><a href="#{a}"><span class="no">{p}</span><span class="t"><strong>{t}</strong><em>{s}</em></span>'
        f'<span class="tag{" full" if tag == "Read in full" else ""}">{tag}</span></a></li>'
        for a, t, s, tag, p in CONTENTS)
    return f"""
<section class="section cream" id="contents" aria-labelledby="contents-h">
  <div class="wrap">
    <p class="kicker">In this issue</p>
    <h2 id="contents-h">Contents</h2>
    <ol class="toc">{rows}</ol>
  </div>
</section>"""


HERO = f"""
<div class="progress" aria-hidden="true"><span></span></div>
<section class="hero issue-hero">
  <div class="wrap split">
    <div class="split-media"><img class="cover" src="/img/cover-the-frequency.jpg" alt="Cover of The Frequency, Issue 1: Signal" width="600" height="795"></div>
    <div>
      <p class="kicker">The Frequency &middot; Volume 1 &middot; Issue 1 &middot; Fall 2026</p>
      <h1>Signal</h1>
      <p class="sub">What condition is the instrument in?</p>
      <p class="lede">The founding issue. Read <em>The Root</em> in full, and step into the opening of every piece in the issue.</p>
      <div class="ctas">
        <a class="btn btn-brass" href="#the-root">Read The Root</a>
        <a class="btn" href="#contents">See the contents</a>
      </div>
      <p class="note">Free preview &middot; The full issue is coming to members in the Reading Room.</p>
    </div>
  </div>
</section>"""

NOTE = f"""
<section class="section" id="note" aria-labelledby="note-h">
  <div class="wrap split rev">
    <figure class="split-media reveal"><img class="photo" src="{IMG}note.jpg" alt="Sunlight falling through clear water onto a stone seabed" loading="lazy"></figure>
    <div class="reveal">
      <p class="kicker">From the founding editor</p>
      <h2 id="note-h">A Note Before We Begin</h2>
      <div class="prose">
        {para(
          "There is a moment just before a drop of water reaches the surface — suspended, still in descent, not yet arrived — when it is neither where it came from or where it is going.",
          "Most of us live there. In the in-between. Not because we chose it. Because we were never told that the surface was closer than we originally thought, or that the contact we have been waiting for requires something of us before it can happen.",
          "<em>The Frequency</em> exists because that gap — between the signal that is always present and the receiver that is rarely prepared — is the most important and least addressed territory in serious human inquiry.",
        )}
      </div>
      <p class="continue"><span>The full note continues in the issue</span><a href="#reading-room-cta">How to read the full issue</a></p>
    </div>
  </div>
</section>"""

ROOT = f"""
<article class="feature" id="the-root" aria-labelledby="root-h">
  <header class="feature-head">
    <div class="wrap">
      <p class="kicker">The Root &middot; Etymology &amp; Language &middot; Read in full</p>
      <h2 id="root-h" class="word-title">Signal&thinsp;&mdash;</h2>
      <p class="etym">from Latin <em>signum</em>, from Proto-Indo-European root <em>*sekw&mdash;</em>, to follow</p>
      <div class="feature-tools">
        <span class="read-time">About 7 minutes</span>
        <button class="share" type="button" data-share data-title="The Root: Signal, from The Frequency" data-text="We did not lose the signal. We stopped preparing to receive it.">Share this article</button>
      </div>
    </div>
  </header>

  <div class="wrap feature-body">
    <div class="feature-grid">
      <div class="prose dropcap">
        {para(
          "We have forgotten what the word contains.",
          "Signal, in its current use, means transmission. Data moving from one point to another. The bars on a device. The notification arriving. The broadcast going out. We understand it entirely in terms of what is sent and almost never in terms of what is required to receive it. The sender is everything. The receiver is assumed.",
          "That assumption is the central failure this publication exists to address. And it is worth noting, before we go any further back in time, that the word itself never made that assumption. Every layer of its history tells a different story than the one we have inherited. The word remembers what we have forgotten. Our work in this department is simply to listen to it.",
        )}
      </div>
      <figure class="feature-photo reveal"><img src="{IMG}root-tree.jpg" alt="An ancient tree with roots spreading across the ground at sunset" loading="lazy"></figure>
    </div>

    <section class="word reveal" aria-labelledby="w-signum">
      <h3 id="w-signum" class="word-name"><em>signum</em>&thinsp;&mdash;</h3>
      <p class="word-def"><span>Latin</span> mark, token, seal, military standard, the thing by which something is known</p>
      <div class="prose">
        {para(
          "The Roman world used <em>signum</em> in two contexts that are rarely held together in modern usage. The first was military — the standard carried into battle, the physical object that told soldiers where to orient when visibility failed and noise overwhelmed direction. In conditions of chaos, the <em>signum</em> was the fixed point. Not a message to be decoded. A center to rally toward. The second context was juridical — the <em>signum</em> as seal, the impression made by a signet ring pressed into wax. The seal did not simply mark a document as authentic. It left its impression in the receiving material. The receiver was permanently changed by the contact. A document that had been sealed was not the same document it had been before. The signal had passed through it and left its mark.",
          "These two uses of <em>signum</em> reveal something the modern reduction to transmission entirely misses. A signal, in the Latin understanding, is not simply information moving outward. It is orientation in conditions of disorder. And it is an act that changes the receiver permanently at the point of genuine contact.",
          "Neither of those meanings survives in the word as we currently use it. We have kept the surface — something going from here to there — and lost the depth. The orientation. The mark left on the one who receives.",
          "This reframing has consequences that reach through the entire issue. If signal demands following rather than decoding, then the failure of modern reception is not primarily an intellectual failure. It is a failure of orientation and movement. We have become sophisticated decoders and poor followers. We analyze the signal at length. We discuss it, categorize it, share it. We do not follow it.",
          "The daily walk that every serious contemplative tradition prescribes is not metaphorical. It is the etymologically accurate response to signal. <em>Sekw&mdash;</em> — to follow — is a verb of sustained motion. Not a single act of reception but a continuous orientation toward what the signal is pointing at. The word, at its most ancient layer, already knew that the receiver must be in motion.",
        )}
      </div>
    </section>

    <section class="word reveal" aria-labelledby="w-sekw">
      <h3 id="w-sekw" class="word-name"><em>*sekw</em>&thinsp;&mdash;</h3>
      <p class="word-def"><span>Proto-Indo-European</span> to follow, to perceive, to see — the root of <em>seek</em>, <em>sequel</em>, <em>sequence</em>, <em>second</em></p>
      <div class="prose">
        {para(
          "The Proto-Indo-European root from which <em>signum</em> descends is <em>*sekw&mdash;</em>, meaning to follow. The same root gives English the words seek, sequel, sequence, and second — in the original sense of the one who follows. This is among the oldest recoverable layers of the word's history, and what it reveals changes the entire meaning of what signal is. A signal, at its etymological foundation, is not a transmission to be decoded. It is something that demands a following. The proper response to a genuine signal is not analysis. It is movement. Orientation and pursuit. The receiver is not a passive endpoint. The receiver is the one who follows.",
        )}
      </div>
    </section>

    <blockquote class="pull reveal"><p>&ldquo;A signal, at its etymological foundation, is not a transmission to be decoded. It is something that demands a following.&rdquo;</p></blockquote>

    <div class="prose narrow reveal">
      {para(
        "The Latin and Proto-Indo-European layers tell us what the Western linguistic tradition encoded in this word. But the understanding they encode — that genuine reception requires a prepared instrument in motion — did not belong to the Western tradition alone. It was arrived at independently, in different languages, through different disciplines, across centuries and continents that had no contact with each other.",
        "This is the kind of convergence <em>The Frequency</em> treats as the closest available thing to proof. When traditions that could not have borrowed from one another arrive at identical conclusions, the conclusion is not cultural. It is structural. It belongs to the nature of the thing being described.",
      )}
    </div>
  </div>

  <figure class="band reveal" aria-hidden="true"><img src="{IMG}root-grass.jpg" alt="" loading="lazy"></figure>

  <div class="wrap feature-body">
    <h3 class="section-label reveal">Three traditions, one understanding</h3>
    <div class="traditions">
      <section class="tradition reveal" aria-labelledby="t-hebrew">
        <p class="lang">Hebrew</p>
        <h4 id="t-hebrew"><em>shema</em></h4>
        <p class="gloss">to hear with the whole being</p>
        <p>The central declaration of Jewish faith opens with this word: <em>Shema Yisrael</em> — Hear, O Israel. But <em>shema</em> does not mean to hear as a passive act of sensory reception. It carries an imperative inside it. In Hebrew thought genuine hearing is inseparable from response. A person who heard but did not act had not truly heard. The receiver is defined by what the signal produces in them.</p>
      </section>
      <section class="tradition reveal" aria-labelledby="t-sanskrit">
        <p class="lang">Sanskrit</p>
        <h4 id="t-sanskrit"><em>shruti</em></h4>
        <p class="gloss">that which is heard — divine knowledge received</p>
        <p>The term for the Vedic scriptures themselves — the most sacred body of Hindu knowledge. The name encodes the epistemology: divine knowledge is not constructed by human intellect. It is received by human beings whose inner faculties have been sufficiently refined. The Vedic rishis were not philosophers. They were receivers. Their discipline was the preparation of the interior instrument.</p>
      </section>
      <section class="tradition reveal" aria-labelledby="t-sufi">
        <p class="lang">Sufi &middot; Arabic</p>
        <h4 id="t-sufi"><em>sama&#x02BF;</em></h4>
        <p class="gloss">spiritual listening — reception as a whole-body act</p>
        <p>The Sufi practice of <em>sama&#x02BF;</em> — literally hearing, from the Arabic root <em>sam&#x02BF;a</em> — describes the disciplined opening of the interior to divine signal through sound and presence. It is not passive listening. It is the deliberate preparation and orientation of the whole being toward what is being transmitted. The receiver does not merely attend. The receiver becomes available. Reception, in the Sufi understanding, is the highest act of which the prepared human instrument is capable.</p>
      </section>
    </div>

    <div class="prose narrow reveal">
      {para(
        "Three traditions. No shared lineage. Hebrew, Sanskrit, and Arabic-Sufi — developing independently across geography, theology, and centuries — all arriving at the same structural understanding: that signal is not a mechanical transmission but a relational event, and that the event requires something of the receiver — preparation, orientation, response — before genuine reception can occur.",
        "The Hebrew tradition encodes it as an imperative — genuine hearing demands response. The Sanskrit tradition encodes it as a prerequisite — the instrument must be refined before the transmission can be received. The Sufi tradition encodes it as a practice — the receiver must be deliberately opened, the whole being made available, before the signal can land. Three different formulations of the same irreducible claim.",
        "That claim is not cultural. It is structural. It belongs to the nature of the thing being described. And the nature of the thing being described is this: the signal has never been the problem. The instrument has always been the question.",
      )}
    </div>

    <figure class="inline-photo reveal"><img src="{IMG}root-ripple.jpg" alt="Concentric ripples spreading across still, dark water" loading="lazy"></figure>

    <section class="reveal" aria-labelledby="w-remembers">
      <h3 id="w-remembers" class="section-head">What the Word [Re]members</h3>
      <div class="prose narrow">
        {para(
          "Language is not innocent. Every word carries the sediment of every mind that has used it seriously — the accumulated understanding of people who thought carefully about the thing the word was pointing at, encoded in the word itself for anyone willing to look. Most words have been stripped of that sediment by casual use. The signal has been reduced to the bar count on a device.",
          "But the sediment is still there. <em>Signum</em> still carries the seal that marks the receiver permanently at the point of genuine contact. <em>*Sekw&mdash;</em> still carries the demand for following, for sustained motion toward what the signal is pointing at. <em>Shema</em> still carries the insistence that hearing and response are one act, not two. <em>Shruti</em> still carries the understanding that the instrument must be refined before the transmission can be received. <em>Sama&#x02BF;</em> still carries the Sufi understanding that the receiver must be wholly opened — not partially, not intellectually — before what is being transmitted can actually land.",
          "The word, at every layer of its history, has been trying to tell us the same thing. Signal is not something that happens to a passive receiver. It is an event that requires a prepared instrument in motion. An instrument oriented toward source. An instrument that has been maintained, tuned, and kept in the condition that genuine following requires.",
          "That is what The Root gives us before the biological, philosophical, and spiritual dimensions of the argument are developed in the departments that follow. Not a definition. A map encoded in the word itself — waiting, as it has always been waiting, for someone to read it.",
        )}
      </div>
    </section>
  </div>

  <figure class="closing-band reveal">
    <img src="{IMG}root-sky.jpg" alt="A bright star crossing a night sky above the horizon" loading="lazy">
    <figcaption><blockquote><p>We did not lose the signal. We stopped preparing to receive it.</p></blockquote></figcaption>
  </figure>
  <p class="wrap end-mark">The Root &middot; <em>The Frequency</em>, Issue 1: <em>Signal</em> &middot; pp. 12&ndash;17</p>
</article>"""

OPENINGS = """
<section class="section" id="openings" aria-labelledby="openings-h">
  <div class="wrap">
    <p class="kicker">Across the issue</p>
    <h2 id="openings-h">The rest of <em>Signal</em></h2>
    <p class="lede read">Each department approaches the same question from a different dimension of the instrument: physical, mental, emotional and spiritual. Here is where each one begins.</p>
""" + preview("threshold", "The Threshold", "[Re]orientation and Intention", "The Frequency begins from a single premise. The human being is not a passive receiver of signal.",
              "threshold.jpg", "A compass resting on a rock as the sun sets over the hills", [
    "You already know what this is.",
    "Not this publication. Not these words. But the experience underneath them — the one that brought you to a journal like this in the first place. The moment when something arrived — a conversation, a line in a book, a silence that lasted a beat too long — and something in you shifted. Not because the information was new. Because it confirmed what you had been carrying without a name.",
    "That experience has a name. It is [re]cognition. And it is the only reason <em>The Frequency</em> exists.",
    ], "06") + preview("the-body", "The Body", "Physiology, Somatic Science &amp; the Emotional Instrument", "How the instrument is real, it is structured, and its condition directly determines what it is capable of receiving.",
              "body.jpg", "An illustrated human figure surrounded by rings of light", [
    "The instrument is not a metaphor.",
    "Everything the wisdom traditions have said about the prepared receiver — the refined faculty, the polished mirror, the emptied vessel — has a biological address. A precise location in the body where the claim becomes measurable, observable, and impossible to dismiss as spiritual aspiration. <em>The Frequency</em> does not ask you to take the contemplative traditions on faith. It asks you to look at what the body itself confirms.",
    ], "18") + preview("deep-field-one", "The Deep Field &middot; Essay One", "The Discipline of Attention", "On what it actually means to cultivate the mental instrument, and why the word attention has been carrying a heavier truth than we have given it credit for.",
              "deep-field-1.jpg", "A field of stars across the night sky", [
    "Attention is the most used and least understood word in the vocabulary of inner work.",
    "We speak of paying attention as if it were a simple act — a matter of looking in the right direction, of choosing to focus rather than drift. Self-help literature has built entire industries on this misunderstanding. Productivity systems promise to capture and direct it. Mindfulness applications claim to train it in minutes per day. The assumption beneath all of it is that attention is a resource we already possess and simply need to deploy more efficiently.",
    "That assumption is wrong.",
    ], "26") + preview("deep-field-two", "The Deep Field &middot; Essay Two", "The Instrument Across Traditions", "On how Zen, Sufism, and Hermeticism, independently and across centuries and continents, arrived at identical prescriptions for the preparation of the spiritual instrument.",
              "deep-field-2.jpg", "A figure seated in meditation beside a misty, rocky shore", [
    "There is a question that serious intellectual honesty requires us to ask before this essay begins.",
    "If the understanding developed in Essay One — that genuine attention is a cultivated faculty, that the instrument requires formation, that the daily walk is structurally necessary rather than optionally enriching — were simply a Western philosophical insight, we might hold it with interest but not with conviction.",
    "But what happens when three traditions that had no contact with each other during the periods of their most concentrated development arrive at the same conclusion?",
    ], "32") + preview("shadow-side", "The Shadow Side", "The Inversion", "Depth psychology and the distorted instrument.",
              "shadow.jpg", "A dark forest reflected in still water under fog", [
    "The signal is not the problem. We have established that.",
    "What the preceding departments have not yet said plainly is what happens when the instrument goes unmaintained — not in theory, but in the specific, mechanistic, unavoidable way that it actually happens in the life of a person who has the vocabulary of inner work without its practice. The shadow of <em>Signal</em> is not silence. It is not the simple absence of reception. It is something more consequential and more difficult to detect.",
    ], "42") + preview("the-lens", "The Lens", "The Prepared Receiver Across Civilizations", "Visual &amp; symbolic analysis.",
              "lens.jpg", "A close view into the glass elements of a camera lens", [
    "Before language, there was image.",
    "The arguments made in words across the preceding departments — etymological, biological, philosophical, psychological — rest on a foundation that precedes them all. Human beings encoded their deepest understanding of reality in visual form long before they encoded it in prose. The symbol came before the sentence. The image arrived before the explanation.",
    ], "48") + preview("the-library", "The Library", "Eight Texts Across the Fourfold Instrument", "Annotated reading.",
              "library.jpg", "An open book resting on a table in front of library shelves", [
    "The texts listed in this section are not a bibliography. They are a possible next stage of the reader's formation. Each one was selected against a single criterion: does it take the reader somewhere the issue itself could not go, at the depth the issue has established as its standard?",
    "<em>The Frequency</em> treats reading as a practice, not a pastime.",
    ], "54") + preview("the-return", "The Return", "Closing Reflection", "Integration across all four dimensions of the instrument.",
              "return.jpg", "A single drop of water falling into a calm surface", [
    "You are the instrument.",
    "Not a metaphor. Not an aspiration. The precise, structural, physiologically confirmed, cross-culturally documented fact that this issue has been building toward from its first page. The human being — in all four dimensions simultaneously, physical and mental and emotional and spiritual — is the instrument through which everything moves or fails to.",
    ], "64") + """
  </div>
</section>"""

READ_FULL = f"""
<section class="section dark" id="reading-room-cta" aria-labelledby="rr-h">
  <div class="wrap">
    <div class="read reveal">
      <p class="kicker">Read the full issue</p>
      <h2 id="rr-h">The rest of <em>Signal</em> is waiting.</h2>
      <p class="lede">The complete issue is coming to members in the Reading Room, with narration, video and the full archive. Until then, <em>Signal</em> is available on Kindle.</p>
      <div class="ctas">
        <a class="btn btn-brass" href="#join">Get notified when the Reading Room opens</a>
        <a class="btn" href="{KINDLE}" target="_blank" rel="noopener">Read it on Kindle{EXT}</a>
      </div>
    </div>
  </div>
</section>"""


def body(signup):
    return HERO + contents() + NOTE + ROOT + OPENINGS + READ_FULL + signup(
        "Follow the signal.",
        "Get word when the Reading Room opens with the full issue, and when <em>Liminal</em> arrives this winter.",
        dark=False)
