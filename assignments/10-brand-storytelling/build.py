"""Assignment 10, Jung AI. Draws the SVGs, counts the words, and writes paste-ready drafts.

Run:  python3 build.py

Writes:
  visuals/article-visual-one-label-or-the-blend.svg   the article's custom visual (real scores, see below)
  visuals/substack-logo.svg, substack-banner.svg      publication logo and header
  visuals/brand-family.svg                            Substack header, LinkedIn header and site hero side by side (drawn, not screenshots)
  drafts/*.md                                         each marked section of README.md as a paste-ready file
  word-counts.md                                      the word count of each marked section

The article visual uses REAL scores: the first reading of the Four Seasons home-page copy in
../04-scale-and-intelligence/outputs/handoffs/s50-four-seasons.json (read only). It is one
uncalibrated run. If Assignment 4 is run again, run this again and check the article's numbers
against measured-results.txt.

Drawing helpers, palette and logo geometry are imported from ../09-digital-presence/build.py.
"""
import glob, json, os, re, sys, xml.dom.minidom

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "09-digital-presence"))
import build as b9  # noqa: E402
from build import T, para, line, svg, INK, PAPER, RED, BLUE, STONE, GRAPH, RULE, WHITE, SERIF, SANS, N12  # noqa: E402

A4 = os.path.join(HERE, "..", "04-scale-and-intelligence", "outputs", "handoffs")


def write(rel, text):
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def reading(run_id):
    d = json.load(open(os.path.join(A4, run_id + ".json")))
    sc = d["scorer"]
    return [sc["scores"][n] for n in N12], sc["scores"], sc["label"], len(d["input"]["copy"].split())


# ---------------------------------------------------------------- the article visual
def build_article_visual():
    vals, scores, label, words = reading("s50-four-seasons")
    order = sorted(scores.items(), key=lambda kv: -kv[1])
    (t1, s1), (t2, s2) = order[0], order[1]
    others = []
    for rid in ("s50-four-seasons-rep2", "s50-four-seasons-rep3"):
        _, sc, lab, _ = reading(rid)
        o = sorted(sc.items(), key=lambda kv: -kv[1])
        others.append("%s %d, %s %d (%s)" % (o[0][0], o[0][1], o[1][0], o[1][1], lab))
    W, H = 1200, 675
    b = T(48, 62, "One label, or the blend", 34, INK, 600, SERIF)
    b += "\n" + T(48, 92, "The same brand, read two ways.", 16, STONE)
    # before
    b += '\n<rect x="48" y="124" width="380" height="430" fill="%s" stroke="%s"/>' % (WHITE, RULE)
    b += "\n" + T(72, 160, "BEFORE: THE REFERENCE SHEET", 12, STONE, 700, SANS, extra='letter-spacing="1.2"')
    b += "\n" + T(72, 250, "Four Seasons", 20, STONE)
    b += "\n" + T(72, 306, "Ruler", 56, INK, 600, SERIF)
    b += "\n" + line(72, 326, 168, 326, INK, 3)
    p, _ = para(72, 366, "One brand, one word. Easy to remember. It says nothing about what any one page sounds like.", 40, 15, STONE)
    b += "\n" + p
    # after
    b += '\n<rect x="452" y="124" width="700" height="430" fill="%s" stroke="%s"/>' % (WHITE, RULE)
    b += "\n" + T(476, 160, "AFTER: %d WORDS OF ITS HOME PAGE, ALL TWELVE SCORED" % words, 12, STONE, 700, SANS, extra='letter-spacing="1.2"')
    b += "\n" + b9.brand_wheel(668, 356, 132, vals, 2, 12)
    x = 900
    b += "\n" + T(x, 236, label, 34, INK, 600, SERIF)
    b += "\n" + T(x, 260, "Two archetypes share the lead.", 14, STONE)
    for k, (n, v, col, tag) in enumerate([(t1, s1, RED, "1st"), (t2, s2, BLUE, "2nd")]):
        y = 296 + k * 46
        b += "\n" + T(x, y, "%s · %s" % (n, tag), 15, col, 700)
        b += '\n<rect x="%d" y="%d" width="200" height="12" fill="none" stroke="%s"/>' % (x, y + 10, RULE)
        b += '\n<rect x="%d" y="%d" width="%.1f" height="12" fill="%s"/>' % (x, y + 10, 2.0 * v, col)
        b += "\n" + T(x + 212, y + 21, str(v), 15, INK, 700)
    p, _ = para(x, 412, "The sheet's word, Ruler, is there. It is second. Care language leads.", 30, 14, INK)
    b += "\n" + p
    b += "\n" + T(48, 592, "Real scores from one run on 30 November 2026: public home-page copy, brand name masked, read by the Jung AI pipeline. Not calibrated", 12.5, STONE)
    b += "\n" + T(48, 611, "against expert judgment. The same copy read twice more gave: %s; %s." % (others[0], others[1]), 12.5, STONE)
    b += "\n" + T(48, 630, "A reading is evidence about a piece of writing. It is not a verdict on the brand.", 12.5, STONE)
    b += '\n<g transform="translate(%d %d) scale(0.3)">\n%s\n%s\n</g>' % (W - 190, 36, b9.wheel_mark(), b9.wordmark(140, 82, 64))
    write("visuals/article-visual-one-label-or-the-blend.svg", svg(W, H, b, bg=PAPER,
          title="Before: the reference sheet gives Four Seasons one word, Ruler. After: scoring %d words of its home page against all twelve archetypes gives %s %d first and %s %d second, a %s reading."
          % (words, t1, s1, t2, s2, label)))
    return "%s %d, %s %d, %s, %d words" % (t1, s1, t2, s2, label, words)


# ---------------------------------------------------------------- publication assets
NAME, TAGLINE = "Who It Sounds Like", "Evidence-first notes on brand voice and the twelve archetypes, from the Jung AI project."


def banner(w, h, k_mark, name_size):
    b = b9.wheel_mark(40 + 60 * k_mark, h / 2.0, k_mark)
    x = 40 + 120 * k_mark + 28
    b += "\n" + T(x, h / 2.0 + name_size * 0.1, NAME, name_size, INK, 600, SERIF)
    b += "\n" + line(x, h / 2.0 + name_size * 0.42, x + 96, h / 2.0 + name_size * 0.42, RED, 4)
    b += "\n" + T(x, h / 2.0 + name_size * 0.42 + 34, "A Jung AI publication. Brand voice, read with evidence.", 18, STONE)
    return b


def build_publication():
    write("visuals/substack-logo.svg", svg(256, 256, b9.wheel_mark(128, 128, 1.9), bg=PAPER, title="Jung AI"))
    write("visuals/substack-banner.svg", svg(1100, 220, banner(1100, 220, 1.3, 52), bg=PAPER, title=NAME + ". A Jung AI publication."))
    # brand family: three headers side by side, drawn (not screenshots)
    W, H = 1200, 1020
    b = T(40, 50, "One brand family", 28, INK, 600, SERIF)
    b += "\n" + T(40, 76, "Drawn previews, not screenshots. The real side-by-side screenshot needs the three live pages.", 13, STONE)
    y = 104
    for label, inner_w, inner_h, art in [
        ("1. Substack header", 1100, 220, banner(1100, 220, 1.3, 52)),
        ("2. LinkedIn header (1584 x 396, shown smaller)", 1584, 396, b9.header_art(1584, 396, 0.5, 46, 500, 186, 22, 2.2, 1436)),
    ]:
        k = 1120.0 / inner_w
        b += "\n" + T(40, y + 14, label, 13, STONE, 700)
        b += '\n<g transform="translate(40 %d) scale(%.4f)">\n<rect width="%d" height="%d" fill="%s" stroke="%s" stroke-width="%.1f"/>\n%s\n</g>' % (
            y + 26, k, inner_w, inner_h, PAPER, RULE, 1 / k, art)
        y += 26 + inner_h * k + 28
    b += "\n" + T(40, y + 14, "3. Website hero", 13, STONE, 700)
    y += 26
    b += '\n<rect x="40" y="%d" width="1120" height="%d" fill="%s" stroke="%s"/>' % (y, H - y - 30, PAPER, RULE)
    b += '\n<g transform="translate(64 %d) scale(0.34)">\n%s\n%s\n</g>' % (y + 14, b9.wheel_mark(), b9.wordmark(140, 82, 64))
    b += "\n" + T(64, y + 128, "Know who your brand sounds like.", 44, INK, 600, SERIF)
    b += "\n" + T(64, y + 166, "A fast, objective way to see whether your copy, human or AI, expresses the archetype you've chosen.", 16, INK)
    b += '\n<rect x="64" y="%d" width="130" height="44" rx="4" fill="%s"/>' % (y + 190, RED)
    b += "\n" + T(129, y + 217, "Try JungAI", 14, WHITE, 700, SANS, "middle")
    b += '\n<rect x="210" y="%d" width="190" height="44" rx="4" fill="%s" stroke="%s" stroke-width="2"/>' % (y + 190, WHITE, INK)
    b += "\n" + T(305, y + 217, "Find your archetype", 14, INK, 700, SANS, "middle")
    write("visuals/brand-family.svg", svg(W, H, b, bg=WHITE,
          title="The Substack header, the LinkedIn header and the website hero drawn one above the other: same wheel mark, same serif, same off-white, one deep red accent."))
    return y + 234 < H - 30


# ---------------------------------------------------------------- word counts and paste-ready drafts
def plain(md):
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md)            # images
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)          # links keep their text
    md = re.sub(r"<[^>]+>", " ", md)                          # html
    md = re.sub(r"^\s*(#+|>|[-*]|\d+\.)\s+", "", md, flags=re.M)  # heading, quote and list marks
    md = re.sub(r"[*_`]", "", md)
    return md


def count(md):
    return len([w for w in plain(md).split() if re.search(r"[A-Za-z0-9]", w)])


def build_counts():
    src = open(os.path.join(HERE, "README.md")).read()
    rows = []
    for m in re.finditer(r"<!-- count:([a-z0-9-]+)(?: target=([^ ]+))? -->\n(.*?)\n<!-- /count -->", src, flags=re.S):
        key, target, body = m.group(1), m.group(2) or "", m.group(3).strip()
        write("drafts/%s.md" % key, body + "\n")
        rows.append((key, count(body), target))
    md = ["# Word counts", "", "Written by `build.py` from the marked sections of `README.md`. Markdown marks, image lines and",
          "link addresses are not counted. Headings inside a section are counted.", "",
          "| Section | Words | The brief asks for | Paste-ready file |", "|---|---|---|---|"]
    for key, n, target in rows:
        md.append("| %s | %d | %s | [drafts/%s.md](drafts/%s.md) |" % (key, n, target.replace("_", " "), key, key))
    write("word-counts.md", "\n".join(md) + "\n")
    return rows


def validate():
    ok = True
    for f in sorted(glob.glob(os.path.join(HERE, "**", "*.svg"), recursive=True)):
        try:
            xml.dom.minidom.parse(f)
            print("XML ok   %s" % os.path.relpath(f, HERE))
        except Exception as e:
            ok = False
            print("XML FAIL %s: %s" % (os.path.relpath(f, HERE), e))
    return ok


if __name__ == "__main__":
    print("Article visual, real reading:", build_article_visual())
    print("Brand family sheet fits:", build_publication())
    if os.path.exists(os.path.join(HERE, "README.md")):
        for key, n, target in build_counts():
            print("%-28s %4d words   (brief: %s)" % (key, n, target.replace("_", " ") or "none"))
    print("All SVGs parse as XML:", validate())
