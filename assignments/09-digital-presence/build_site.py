"""Writes the six HTML pages in site/ so the navigation and footer are identical on every page.

Run:  python3 build_site.py

The site itself has no build step: site/ is plain HTML, one CSS file and SVG images, and can be
opened or hosted as it is. This script only saves retyping the shared header and footer.

Page structure follows Nina's wireframes (docs/wireframes.md and Assignment 8). The words come
from the project documents. Square-bracket placeholders in her design stay visible placeholders.
"""
import os
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "site")
PROJECT = "https://www.humanitarians.ai/jung-ai"

NAV = [("index.html", "Home"), ("whats-an-archetype.html", "What's an Archetype?"),
       ("archetypes.html", "Archetypes"), ("mayas-story.html", "Maya's Story"),
       ("how-it-works.html", "How It Works"),
       ("not-built-yet.html#quiz", "Find your archetype"), ("not-built-yet.html#sample", "Sample result")]

# name, core motivation, motto, example brands (docs/archetype-system.md, the strategy board's own assignments)
A12 = [
    ("Innocent", "To experience paradise", "Keep it simple, keep it good", "Coca-Cola, Dove, The Honest Company, Method"),
    ("Everyman", "To connect and belong", "Made for everyone", "IKEA, Target, eBay, WhatsApp"),
    ("Hero", "To prove worth through courageous action", "Rise to the challenge", "Nike, FedEx, Under Armour, BMW"),
    ("Rebel", "To overturn what isn't working", "Break the rules that don't work", "Harley-Davidson, Virgin, Diesel, Liquid Death"),
    ("Explorer", "To experience freedom and find yourself", "Go further", "Patagonia, The North Face, Jeep, REI"),
    ("Sage", "To understand the world and share wisdom", "Seek the truth", "Google, Harvard, MIT, BBC"),
    ("Magician", "To make dreams come true", "Make the impossible real", "Disney, Apple, Tesla, Pixar"),
    ("Lover", "To find and give love", "Indulge the senses", "Chanel, Dior, Godiva, Lindt"),
    ("Jester", "To live in the moment with full enjoyment", "Life's too short to be serious", "Ben &amp; Jerry's, Old Spice, M&amp;M's, Skittles"),
    ("Caregiver", "To protect and care for others", "Protect and nurture", "Johnson &amp; Johnson, Salvation Army, UNICEF, GoFundMe"),
    ("Creator", "To create something of enduring value", "If you can imagine it, make it", "LEGO, Adobe, Figma, Canva"),
    ("Ruler", "To create prosperity and success", "Lead with authority", "Mercedes-Benz, Rolls-Royce, Rolex, Louis Vuitton"),
]


def ph(label, body="", box=False, tag="div"):
    """A visible placeholder."""
    inner = "<strong>Placeholder: %s</strong>%s" % (label, ("<p>%s</p>" % body) if body else "")
    return '<%s class="placeholder%s">%s</%s>' % (tag, " box" if box else "", inner, tag)


def page(fname, title, desc, current, main):
    nav = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ""
        nav.append('<li><a href="%s"%s>%s</a></li>' % (href, cur, e(label)))
    nav.append('<li><a class="btn" href="not-built-yet.html#tool">Try JungAI</a></li>')
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&amp;family=Source+Serif+4:opsz,wght@8..60,600&amp;display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to the main content</a>
<header class="site-header">
<div class="wrap">
<a class="brand" href="index.html" aria-label="Jung AI, home">
<img src="assets/jung-ai-icon.svg" alt="" width="40" height="40">
<span class="wordmark">Jung<span>AI</span></span>
</a>
<nav aria-label="Main">
<ul>
%(nav)s
</ul>
</nav>
</div>
</header>
<main id="main">
%(main)s
</main>
<footer>
<div class="wrap">
<div class="cols">
<div>
<div class="brand-row">
<img src="assets/jung-ai-icon-reversed.svg" alt="" width="40" height="40">
<span class="wordmark">Jung<span>AI</span></span>
</div>
<p>Archetype detection for brand copy.</p>
<p>A Humanitarians AI marketing project. Strategy and wireframes by Nina. Project lead: Nik Bear Brown.</p>
<div class="placeholder"><strong>Placeholder: Humanitarians AI / Northeastern credit</strong> The wording of this credit is not written yet.</div>
</div>
<div>
<h2>Explore</h2>
<ul>
<li><a href="whats-an-archetype.html">What's an Archetype?</a></li>
<li><a href="archetypes.html">The 12 Archetypes</a></li>
<li><a href="mayas-story.html">Maya's Story</a></li>
<li><a href="how-it-works.html">How It Works</a></li>
</ul>
</div>
<div>
<h2>Tool</h2>
<ul>
<li><a href="not-built-yet.html#tool">Try JungAI (not built yet)</a></li>
<li><a href="not-built-yet.html#quiz">Find your archetype (not built yet)</a></li>
<li><a href="not-built-yet.html#sample">Sample result (not designed yet)</a></li>
</ul>
</div>
<div>
<h2>About and contact</h2>
<ul>
<li><a href="how-it-works.html#who">Who made Jung AI?</a></li>
<li><a href="%(project)s">Project page and contact, at humanitarians.ai</a></li>
</ul>
</div>
</div>
<p class="fine">The twelve brand archetypes follow Margaret Mark and Carol Pearson, <cite>The Hero and the Outlaw</cite> (2001). This is a first version of the site. The tool it describes is designed and not built yet.</p>
</div>
</footer>
</body>
</html>
""" % {"title": e(title), "desc": e(desc), "nav": "\n".join(nav), "main": main.strip(), "project": PROJECT}
    with open(os.path.join(SITE, fname), "w") as f:
        f.write(html)


def slug(n):
    return n.lower()


# ---------------------------------------------------------------- Home
cards = "\n".join(
    '<li><a class="card" href="archetypes.html#%s"><img class="icon" src="assets/position-%s.svg" alt="" width="56" height="56">'
    '<h3>%s</h3><p class="muted">%s</p></a></li>' % (slug(n), slug(n), n, motto) for n, _, motto, _ in A12)

page("index.html", "Jung AI: know who your brand sounds like",
     "Jung AI reads a piece of brand copy and shows which of the 12 brand archetypes it sounds like, how sure it is, and whether the voice is single, mixed or confused.",
     "index.html", """
<section class="first">
<div class="wrap hero">
<div>
<h1>Know who your brand sounds like.</h1>
<p class="lede">A fast, objective way to see whether your copy, human or AI, expresses the archetype you've chosen.</p>
<ul class="actions">
<li><a class="btn btn-primary" href="not-built-yet.html#tool">Try JungAI</a></li>
<li><a class="btn" href="not-built-yet.html#quiz">Find your archetype</a></li>
<li><a class="btn" href="archetypes.html">Explore the archetypes</a></li>
</ul>
</div>
<div>
<div class="placeholder box">
<strong>Placeholder: video</strong>
<p>"What is an archetype?" 1:30. The video is not recorded yet. When it is: captions on, no autoplay.</p>
<p><a href="not-built-yet.html#video">Read the transcript</a> (not written yet)</p>
</div>
</div>
</div>
</section>

<section aria-labelledby="status">
<div class="wrap">
<div class="notice measure">
<h2 id="status" class="eyebrow">Where things stand</h2>
<p>A first version of Jung AI runs today as an automation with no screen: copy goes in, a language model scores it against all 12 archetypes, and the result comes back in Slack. The web tool this site describes is designed and not built yet. <a href="how-it-works.html">How it works, and what is still open</a>.</p>
</div>
<h2>Three steps to a clearer brand voice.</h2>
<ol class="grid three">
<li class="card"><p class="step-n" aria-hidden="true">1</p><h3>Paste your copy</h3><p>A web page, an ad, an email, a LinkedIn About section. Real, published copy works best. Very short copy may not carry enough signal.</p></li>
<li class="card"><p class="step-n" aria-hidden="true">2</p><h3>See your top two archetypes</h3><p>Jung AI scores the copy against all 12, shows the top two and how sure it is, and labels the result Single, Mixed or Confused.</p></li>
<li class="card"><p class="step-n" aria-hidden="true">3</p><h3>Check it against your intent</h3><p>Say which archetype you meant. You see whether the copy matches, and which phrases point somewhere else.</p></li>
</ol>
</div>
</section>

<section aria-labelledby="twelve">
<div class="wrap">
<h2 id="twelve">Twelve archetypes. Which lead in your copy?</h2>
<p class="measure">Nobody's copy is all one archetype. Jung AI scores all twelve every time and shows the whole blend. Each one below has a fixed place on the wheel.</p>
<ul class="grid four tight">
%s
</ul>
</div>
</section>
""" % cards)

# ---------------------------------------------------------------- What's an Archetype?
page("whats-an-archetype.html", "What's an archetype? | Jung AI",
     "What a brand archetype is, where the idea comes from, and why AI-written copy drifts away from the one a brand has chosen.",
     "whats-an-archetype.html", """
<section class="first">
<div class="wrap">
<h1>Archetypes are the oldest branding tool in the world.</h1>
<p class="lede measure">An archetype is a character people recognize without being told: the hero, the sage, the rebel. A brand archetype is the character a brand speaks as.</p>
</div>
</section>

<section aria-labelledby="jung">
<div class="wrap hero">
<div>
<h2 id="jung">Carl Jung built the framework. Brands borrowed it.</h2>
<p>Carl Jung described archetypes: characters and patterns that return again and again in the stories people tell.</p>
<p>Margaret Mark and Carol Pearson applied the idea to brands in <cite>The Hero and the Outlaw</cite> (2001). The twelve archetypes Jung AI scores against trace to that book. They call the Rebel the Outlaw.</p>
</div>
%s
</div>
</section>

<section aria-labelledby="stories">
<div class="wrap">
<h2 id="stories">Every culture tells the same stories.</h2>
<ul class="grid three">
<li class="card"><h3>The hero</h3><p>Someone proves their worth through courageous action.</p></li>
<li class="card"><h3>The sage</h3><p>Someone sets out to understand the world and shares what they learn.</p></li>
<li class="card"><h3>The rebel</h3><p>Someone overturns what isn't working.</p></li>
</ul>
</div>
</section>

<section aria-labelledby="levels">
<div class="wrap">
<h2 id="levels">Brands that use archetypes win on three levels.</h2>
<ul class="grid three">
<li class="card"><h3>Emotional connection</h3><p>The idea: people relate to a character more readily than to a list of features.</p></li>
<li class="card"><h3>Instant recognition</h3><p>The idea: the same character in every channel is easier to recognize than a new voice each time.</p></li>
<li class="card"><h3>Trust and credibility</h3><p>The idea: a brand that keeps sounding like itself keeps a promise about how it will speak.</p></li>
</ul>
<div class="placeholder measure mt"><strong>Placeholder: sources</strong><p>The three headings are from Nina's design. The supporting text and its sources are not written yet. The lines above state the idea only. They are not evidence.</p></div>
</div>
</section>

<section aria-labelledby="examples">
<div class="wrap">
<h2 id="examples">You've met these brands, and their archetypes.</h2>
<ul class="grid four">
<li class="card"><h3>Nike</h3><p class="eyebrow">Hero</p><p class="muted">Rise to the challenge</p></li>
<li class="card"><h3>Harvard</h3><p class="eyebrow">Sage</p><p class="muted">Seek the truth</p></li>
<li class="card"><h3>Harley-Davidson</h3><p class="eyebrow">Rebel</p><p class="muted">Break the rules that don't work</p></li>
<li class="card"><h3>Patagonia</h3><p class="eyebrow">Explorer</p><p class="muted">Go further</p></li>
</ul>
<p class="small muted measure mt">These are the strategy board's reference examples. An archetype assignment is an interpretation, not a fact about the company, and a brand's reading can change over the years.</p>
<p><a href="archetypes.html">See all 12 archetypes</a></p>
<figure>
<img src="assets/03-the-twelve.svg" width="1284" height="576" alt="The twelve brand archetypes in a grid, each with its fixed position on the wheel and its motto: Innocent, Everyman, Hero, Rebel, Explorer, Sage, Magician, Lover, Jester, Caregiver, Creator, Ruler.">
<figcaption>The twelve, in the fixed order Jung AI uses. Drawn by script, not AI-generated. <a href="assets/03-the-twelve.svg">Open the picture at full size</a>.</figcaption>
</figure>
</div>
</section>

<section aria-labelledby="drift">
<div class="wrap">
<h2 id="drift">AI writes more brand copy every day, and it drifts.</h2>
<p class="measure">Brands invest in defining a personality, then lose it one post at a time. The tools teams already have measure sentiment (positive, negative, neutral) or check style rules. None of them says who the copy sounds like, or warns when the personality splits.</p>
<ul class="actions"><li><a class="btn btn-primary" href="not-built-yet.html#tool">Try JungAI</a></li></ul>
<p class="small muted mt">Credit: Margaret Mark and Carol Pearson, <cite>The Hero and the Outlaw</cite> (2001).</p>
</div>
</section>
""" % ph("illustration", "Jung and the collective unconscious. Not drawn yet. The style guide asks for a diagram of the idea, not a likeness of Carl Jung.", box=True))

# ---------------------------------------------------------------- The 12 Archetypes
acards = "\n".join(
    '<li class="card" id="%s"><img class="icon" src="assets/position-%s.svg" width="56" height="56" alt="Position %d of 12 on the archetype wheel.">'
    '<h3>%s</h3><p>%s.</p><p class="muted">Motto: %s.</p><p class="small muted">Reference examples: %s.</p></li>'
    % (slug(n), slug(n), i + 1, n, mot, motto, brands) for i, (n, mot, motto, brands) in enumerate(A12))

page("archetypes.html", "The 12 archetypes | Jung AI",
     "The twelve brand archetypes Jung AI scores against, each with its core motivation and motto, and what Single, Mixed and Confused mean.",
     "archetypes.html", """
<section class="first">
<div class="wrap">
<h1>The 12 Archetypes</h1>
<p class="lede measure">This is the fixed reference Jung AI scores against. All twelve are scored on every run.</p>
<div class="placeholder measure"><strong>Placeholder: lineage</strong><p>One line on the Jung, Mark and Pearson lineage goes here. It is not written yet. For now: the twelve follow Margaret Mark and Carol Pearson, <cite>The Hero and the Outlaw</cite> (2001), who call the Rebel the Outlaw.</p></div>
</div>
</section>

<section aria-labelledby="cards">
<div class="wrap">
<h2 id="cards">The twelve, with their core motivations</h2>
<p id="filter-label"><strong>Group by motivation</strong></p>
<ul class="chips" aria-labelledby="filter-label">
<li><button class="chip" type="button" aria-pressed="true">All</button></li>
<li><button class="chip" type="button" disabled>Independence</button></li>
<li><button class="chip" type="button" disabled>Mastery</button></li>
<li><button class="chip" type="button" disabled>Belonging</button></li>
<li><button class="chip" type="button" disabled>Stability</button></li>
</ul>
<div class="placeholder measure"><strong>Placeholder: the filter</strong><p>The four groups are in the design, but no archetype has been assigned to a group yet. The filter is switched off until that is decided.</p></div>
<ul class="grid three">
%s
</ul>
<p class="small muted measure mt">The example brands are the strategy board's own assignments. They are reference examples, and an archetype assignment is an interpretation, not a fact about the company. The full reference for each archetype (what it sounds like and doesn't) is designed and not built.</p>
</div>
</section>

<section aria-labelledby="labels">
<div class="wrap">
<h2 id="labels">Single, Mixed or Confused</h2>
<p class="measure">Every result carries one of three labels.</p>
<ul class="grid three">
<li class="card"><h3>Single</h3><p>One archetype clearly leads. Readers get a consistent impression.</p></li>
<li class="card"><h3>Mixed</h3><p>Two archetypes share the lead. The copy pulls in two directions.</p></li>
<li class="card"><h3>Confused</h3><p>No archetype leads.</p></li>
</ul>
<figure>
<img src="assets/01-three-labels-three-shapes.svg" width="1300" height="564" alt="The archetype wheel drawn three times. Single: one spike, at Explorer. Mixed: two points, at Magician and Jester. Confused: a small round shape with no point.">
<figcaption>Three labels, three shapes. Illustrative scores, not output from real copy. Drawn by script, not AI-generated. <a href="assets/01-three-labels-three-shapes.svg">Open the picture at full size</a>.</figcaption>
</figure>
<ul class="actions"><li><a class="btn btn-primary" href="not-built-yet.html#quiz">Find yours</a></li></ul>
</div>
</section>
""" % acards)

# ---------------------------------------------------------------- Maya's Story
STAGES = [
    ("The ordinary world", "Maya is an experienced brand consultant. She watches her clients struggle with AI-generated content. Chatbots sound cheerful when they should be wise. Social posts are playful when they should be rebellious. The AI measures sentiment and misses the personality.", None),
    ("The call to adventure", "At a client review she watches a team scroll a sentiment dashboard. Everything is green, and everything sounds wrong. Every tool measures how content feels. None measures who it sounds like. She sketches the 12 archetypes on a napkin.", "image"),
    ("Crossing the threshold", "In the story, Maya builds Jung AI: a tool that scores any copy against all 12 archetypes. She feeds it reference examples, a Hero brand, a Sage brand, a Rebel brand, and runs her first test.", None),
    ("The ordeal", "A startup says it is a Magician, but its AI-generated content swings between Innocent and Jester. The reading is Confused. The team goes back to its prompts with that reading in hand, and the content settles on Magician again.", "image"),
    ("The reward", "Word spreads. Brand teams begin running a personality check before content goes live.", None),
    ("The return", "Maya explains what changed. The tool does not only measure whether content is positive or negative. It measures whether it is brave like a Hero, wise like a Sage, or rebellious like a Rebel.", None),
]
stages = "\n".join(
    '<li><h2>%s</h2><p class="measure">%s</p>%s</li>'
    % (t, s, ph("image", "An image slot assumed in the wireframe redraw. Nothing is chosen yet.") if img else "")
    for t, s, img in STAGES)

page("mayas-story.html", "Maya's story (an illustrative story) | Jung AI",
     "An illustrative story, written by Nina, about a brand consultant and the question Jung AI answers. Maya is not a real customer and nothing in it is a result.",
     "mayas-story.html", """
<section class="first">
<div class="wrap">
<div class="notice measure" role="note">
<p><strong>An illustrative story, not a case study.</strong> Maya is a character Nina wrote to explain the product. Maya, her clients and the events below are not real. Nothing here is a measured result, and none of it should be quoted as one.</p>
<p>This is also not how Jung AI began. The real account is under <a href="how-it-works.html#who">Who made Jung AI?</a></p>
</div>
<h1>Maya's Story</h1>
<p class="lede measure">The Brand Whisperer's Quest. The birth of JungAI, a hero's journey.</p>
<ol class="stages">
%s
</ol>
</div>
</section>

<section aria-labelledby="next">
<div class="wrap">
<h2 id="next">The question in the story is a real one.</h2>
<p class="measure">Who does this copy sound like? That is what Jung AI is being built to answer, with the evidence shown.</p>
<ul class="actions"><li><a class="btn btn-primary" href="not-built-yet.html#tool">Try JungAI</a></li></ul>
<p class="small muted mt">The closing section and the two image slots are assumptions made when the wireframe was redrawn. They are not in Nina's description.</p>
</div>
</section>
""" % stages)

# ---------------------------------------------------------------- How It Works
page("how-it-works.html", "How it works | Jung AI",
     "How Jung AI goes from a piece of copy to an archetype reading, what it is and is not, what is still undecided, and who made it.",
     "how-it-works.html", """
<section class="first">
<div class="wrap">
<h1>How It Works</h1>
<h2>From copy to archetype</h2>
<ol class="grid four">
<li class="card"><p class="step-n" aria-hidden="true">1</p><h3>You paste copy</h3><p>You say whose brand it is, yours or your organization's, and what kind of copy it is.</p></li>
<li class="card"><p class="step-n" aria-hidden="true">2</p><h3>It's scored against all 12</h3><p>A language model compares your copy with reference data for each archetype. The reference data is the product; the model can change.</p></li>
<li class="card"><p class="step-n" aria-hidden="true">3</p><h3>You get the top two</h3><p>The top two archetypes, how sure Jung AI is of each, and a label: Single, Mixed or Confused.</p></li>
<li class="card"><p class="step-n" aria-hidden="true">4</p><h3>You compare it to your intent</h3><p>If you said which archetype you meant, you see whether the copy matches it.</p></li>
</ol>
<figure>
<img src="assets/02-intended-against-actual.svg" width="1100" height="660" alt="One wheel with two shapes. A dotted outline shows the intended archetype, Magician. A solid shape shows what the copy expresses: Magician first and Jester second. The Jester point is the gap.">
<figcaption>Step 4 as a picture. Illustrative scores, not output from real copy. Drawn by script, not AI-generated. <a href="assets/02-intended-against-actual.svg">Open the picture at full size</a>.</figcaption>
</figure>
</div>
</section>

<section aria-labelledby="is">
<div class="wrap">
<h2 id="is">What it is, and what it isn't</h2>
<ul class="grid two">
<li class="card"><h3>What JungAI is</h3><p>An archetype detector for brand copy. It tells you who your copy sounds like, human or AI.</p></li>
<li class="card"><h3>What it isn't</h3><p>Not a sentiment tool, not a style checker and not a copy rewriter. It is not a personality test either: a result describes the writing, not the person. Archetypes are interpretive, so treat a result as evidence, not a verdict.</p></li>
</ul>
</div>
</section>

<section aria-labelledby="privacy">
<div class="wrap">
<h2 id="privacy">What happens to your copy</h2>
<div class="placeholder measure"><strong>Placeholder: privacy answer, to be decided</strong><p>Is pasted text saved? This has not been decided. It will be decided with developer help before launch. The requirements say one thing already: personal copy is not saved by default.</p></div>
</div>
</section>

<section aria-labelledby="questions">
<div class="wrap">
<h2 id="questions">Questions</h2>
<details>
<summary>What do Single, Mixed and Confused mean?</summary>
<div><p>Single: one archetype clearly leads. Mixed: two archetypes share the lead, so readers may get two impressions of the brand. Confused: no archetype leads, and the personality is fractured.</p></div>
</details>
<details>
<summary>How much copy do I need?</summary>
<div><p>Enough to carry a voice. Very short copy may not carry enough signal for a confident result. The character limit is not set yet.</p></div>
</details>
<details>
<summary>How accurate is it?</summary>
<div><p>That has not been measured yet, so no number is given here. The plan names two measures: how often Jung AI agrees with expert brand strategists, and whether the same copy gets the same result when it is run again. The targets for both are still to be set.</p>
<p>Two limits are known already. Archetypes are interpretive, and experts don't always agree. And copy is one input of five when reading a brand: the others are its visual language, what it refuses to do, how it treats the customer, and what it does when things go wrong.</p></div>
</details>
<details id="who" open>
<summary>Who made JungAI?</summary>
<div><p>Jung AI is a Humanitarians AI marketing project. Nina wrote the strategy and drew the wireframes. Nik Bear Brown leads the project.</p>
<p>It began from one observation: brands define a personality, then lose it one post at a time, and nothing measures the loss. A first version works today as an automation with no screen. The web version on this site is designed and not built yet.</p>
<p>The project page is at <a href="%s">humanitarians.ai/jung-ai</a>. That is also the place to get in touch.</p></div>
</details>
</div>
</section>
""" % PROJECT)

# ---------------------------------------------------------------- Not built yet
page("not-built-yet.html", "Not built yet | Jung AI",
     "The Jung AI web tool and the Find your archetype quiz are designed and not built yet. This page says what exists today.",
     "", """
<section class="first">
<div class="wrap">
<h1>This part is not built yet.</h1>
<p class="lede measure">You followed a button to the tool, the quiz or the sample result. None of them exists on the web yet. Here is plainly where each one stands.</p>
<div class="notice measure">
<p><strong>What does exist:</strong> a first version that runs as an automation with no screen. Copy goes in through a webhook, a language model scores it against all 12 archetypes, and the top two, the confidence and the label come back in Slack. It runs locally and is not open to the public.</p>
</div>
<ul class="grid three">
<li class="card" id="tool"><img class="icon" src="assets/position-sage.svg" width="56" height="56" alt="A dial with one pointer.">
<p class="eyebrow">Designed, not built</p><h2>Try JungAI: the copy test</h2>
<p>Paste a piece of copy, say whose brand it is, and get the top two archetypes, the confidence and a Single, Mixed or Confused label, with the phrases behind each.</p>
<p class="muted">Nina's wireframes cover the paste screen, the wait, a Single result and a Mixed result. A Confused result screen is not designed yet.</p></li>
<li class="card" id="quiz"><img class="icon" src="assets/position-explorer.svg" width="56" height="56" alt="A dial with one pointer.">
<p class="eyebrow">Designed, not built</p><h2>Find your archetype: the quiz</h2>
<p>Five questions, worded for a person or for an organization. You get your top two archetypes, then you can test your copy against them.</p>
<p class="muted">It describes how you see your brand. It is not a personality test.</p></li>
<li class="card" id="sample"><img class="icon" src="assets/position-caregiver.svg" width="56" height="56" alt="A dial with one pointer.">
<p class="eyebrow">Not designed yet</p><h2>Sample result</h2>
<p>A page that shows one real result before you paste anything. The navigation links to it, but the page has not been designed.</p>
<p class="muted">The pictures of results elsewhere on this site use illustrative scores.</p></li>
</ul>
<div class="placeholder measure mt" id="video"><strong>Placeholder: video transcript</strong><p>The video "What is an archetype?" is not recorded, so there is no transcript yet.</p></div>
<ul class="actions">
<li><a class="btn" href="how-it-works.html">How it will work</a></li>
<li><a class="btn" href="archetypes.html">Explore the archetypes</a></li>
<li><a class="btn" href="%s">Project page, at humanitarians.ai</a></li>
</ul>
</div>
</section>
""" % PROJECT)

print("Wrote:", ", ".join(sorted(f for f in os.listdir(SITE) if f.endswith(".html"))))
