"""Assignment 9, Jung AI. Draws every SVG in this folder and writes the contrast results.

Run:  python3 build.py

Writes:
  site/assets/*.svg                 icon, favicon, footer icon, 12 position icons, 3 visuals (copies)
  visuals/*.svg                     three brand visuals, drawn (NOT AI-generated)
  linkedin/*.svg                    profile header 1584 x 396, company cover 1512 x 256, safe-area guides
  fact-sheet/jung-ai-fact-sheet.svg the designed one-pager
  accessibility/contrast-results.md WCAG contrast for every text/background pair the site uses

Palette, typefaces, wheel order and the logo geometry are copied from Assignment 8
(../08-visual-identity-and-wireframes/build.py). The chart shapes are adapted from
../../visualizations/make_svgs.py, moved to the brand palette. All scores are illustrative.
"""
import glob, math, os, re, shutil, xml.dom.minidom
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))

PALETTE = [
    ("Ink", "#1C1C1C"), ("Paper", "#FAF7F2"), ("Deep Red", "#8C1D18"), ("Ink Blue", "#1F4E79"),
    ("Stone", "#5F5A54"), ("Graphite", "#8A877F"), ("Rule", "#D9D6CF"), ("White", "#FFFFFF"),
]
C = dict(PALETTE)
INK, PAPER, RED, BLUE, STONE, GRAPH, RULE, WHITE = (C[k] for k in
    ("Ink", "Paper", "Deep Red", "Ink Blue", "Stone", "Graphite", "Rule", "White"))
SERIF = 'font-family="Source Serif 4, Georgia, serif"'
SANS = 'font-family="Inter, Helvetica, Arial, sans-serif"'
N12 = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester",
       "Caregiver", "Creator", "Ruler"]
SAGE, CARE = N12.index("Sage"), N12.index("Caregiver")
MOTTO = {"Innocent": "Keep it simple, keep it good", "Everyman": "Made for everyone",
         "Hero": "Rise to the challenge", "Rebel": "Break the rules that don't work",
         "Explorer": "Go further", "Sage": "Seek the truth", "Magician": "Make the impossible real",
         "Lover": "Indulge the senses", "Jester": "Life's too short to be serious",
         "Caregiver": "Protect and nurture", "Creator": "If you can imagine it, make it",
         "Ruler": "Lead with authority"}
NOTE = "Illustrative scores, not output from real copy. Drawn by script, not AI-generated."


# ---------------------------------------------------------------- helpers
def write(rel, text):
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def svg(w, h, body, bg=None, title=None):
    r = '<rect width="%d" height="%d" fill="%s"/>\n' % (w, h, bg) if bg else ""
    t = "<title>%s</title>\n" % escape(title) if title else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">\n%s%s%s\n</svg>\n'
            % (w, h, w, h, t, r, body))


def T(x, y, s, size=14, fill=INK, weight=400, font=SANS, anchor="start", extra=""):
    return ('<text x="%.1f" y="%.1f" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s" %s %s>%s</text>'
            % (x, y, size, weight, fill, anchor, font, extra, escape(s)))


def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + ([cur] if cur else [])


def para(x, y, s, n, size=13, fill=INK, weight=400, font=SANS, lh=1.45):
    lines = wrap(s, n)
    out = [T(x, y + i * size * lh, ln, size, fill, weight, font) for i, ln in enumerate(lines)]
    return "\n".join(out), len(lines) * size * lh


def polar(cx, cy, i, r):
    a = math.radians(i * 30 - 90)
    return cx + math.cos(a) * r, cy + math.sin(a) * r


def line(x1, y1, x2, y2, col, w=1.0, extra=""):
    return '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.2f"%s/>' % (x1, y1, x2, y2, col, w, extra)


# ---------------------------------------------------------------- logo (geometry from Assignment 8)
def wheel_mark(cx=60, cy=60, k=1.0, ink=INK, top=RED, second=BLUE):
    s = []
    for i in range(12):
        r2, col = (54 * k, top) if i == SAGE else (46 * k, second) if i == CARE else (36 * k, ink)
        x1, y1 = polar(cx, cy, i, 16 * k)
        x2, y2 = polar(cx, cy, i, r2)
        s.append(line(x1, y1, x2, y2, col, 7 * k, ' stroke-linecap="round"'))
    return "\n".join(s)


def wordmark(x, y, size, ink=INK, accent=RED):
    return ('<text x="%s" y="%s" font-size="%s" font-weight="600" fill="%s" letter-spacing="-0.5" %s>'
            'Jung<tspan dx="%s" fill="%s">AI</tspan></text>' % (x, y, size, ink, SERIF, size * 0.22, accent))


def lockup(x, y, k):
    """Icon plus wordmark, top-left at (x, y); k=1 is 120 px tall."""
    return ('<g transform="translate(%s %s) scale(%s)">\n%s\n%s\n</g>' % (x, y, k, wheel_mark(), wordmark(140, 82, 64)))


def position_icon(i, size=64):
    """Not the logo. A dial: twelve tick marks, one pointer to this archetype's fixed position."""
    c = size / 2.0
    s = ['<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.5"/>' % (c, c, c - 6, GRAPH)]
    for j in range(12):
        x1, y1 = polar(c, c, j, c - 12)
        x2, y2 = polar(c, c, j, c - 6)
        s.append(line(x1, y1, x2, y2, GRAPH, 1.5))
    x, y = polar(c, c, i, c - 6)
    s.append(line(c, c, x, y, RED, 3, ' stroke-linecap="round"'))
    s.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (x, y, RED))
    s.append('<circle cx="%.1f" cy="%.1f" r="2.5" fill="%s"/>' % (c, c, INK))
    return "\n".join(s)


def build_site_assets():
    write("site/assets/jung-ai-icon.svg", svg(120, 120, wheel_mark(), title="Jung AI"))
    write("site/assets/jung-ai-icon-reversed.svg", svg(120, 120, wheel_mark(ink=PAPER, top=PAPER, second=PAPER), title="Jung AI"))
    write("site/assets/favicon.svg", svg(120, 120, wheel_mark(), bg=PAPER, title="Jung AI"))
    for i, n in enumerate(N12):
        write("site/assets/position-%s.svg" % n.lower(),
              svg(64, 64, position_icon(i), title="%s: position %d of 12 on the archetype wheel" % (n, i + 1)))


# ---------------------------------------------------------------- charts (adapted from visualizations/make_svgs.py)
SINGLE = [18, 14, 30, 26, 92, 44, 22, 10, 12, 14, 28, 16]
MIXED = [12, 16, 20, 18, 24, 22, 84, 26, 78, 14, 30, 12]
CONFUSED = [34, 30, 28, 36, 31, 27, 35, 29, 38, 30, 33, 28]
INTENDED = [10, 12, 22, 16, 20, 28, 90, 22, 18, 12, 34, 14]


def poly(cx, cy, vals, R):
    return " ".join("%.1f,%.1f" % polar(cx, cy, i, R * v / 100.0) for i, v in enumerate(vals))


def brand_wheel(cx, cy, R, vals, marks=2, label_size=12, ghost=None):
    """marks = how many leaders to mark: 1 (Single), 2 (Mixed), 0 (Confused).
    Top is Deep Red, solid, labeled 1st. Second is Ink Blue, dashed, labeled 2nd.
    Position and the text label say which archetype; color only marks the leaders."""
    s = []
    for ring in (33, 66, 100):
        s.append('<polygon points="%s" fill="none" stroke="%s" stroke-width="1"/>' % (poly(cx, cy, [ring] * 12, R), RULE))
    order = sorted(range(12), key=lambda i: -vals[i])
    top = order[0] if marks >= 1 else None
    second = order[1] if marks >= 2 else None
    for i, n in enumerate(N12):
        x, y = polar(cx, cy, i, R)
        s.append(line(cx, cy, x, y, RULE, 1))
        lx, ly = polar(cx, cy, i, R + 16)
        anchor = "end" if lx < cx - 10 else "start" if lx > cx + 10 else "middle"
        col, wt = (RED, 700) if i == top else (BLUE, 700) if i == second else (STONE, 400)
        lab = n + (" (1st)" if i == top else " (2nd)" if i == second else "")
        s.append(T(lx, ly + 4, lab, label_size, col, wt, SANS, anchor))
    if ghost:
        s.append('<polygon points="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="3 5" stroke-linejoin="round"/>'
                 % (poly(cx, cy, ghost, R), STONE))
    s.append('<polygon points="%s" fill="%s" fill-opacity="0.18" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/>'
             % (poly(cx, cy, vals, R), GRAPH, INK))
    for i, col, dash in ((top, RED, ""), (second, BLUE, ' stroke-dasharray="9 6"')):
        if i is None:
            continue
        x, y = polar(cx, cy, i, R * vals[i] / 100.0)
        s.append(line(cx, cy, x, y, col, 4, dash))
        s.append('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (x, y, col))
    return "\n".join(s)


def build_visuals():
    # 1. Three labels, three shapes
    b = T(40, 56, "Three labels, three shapes", 30, INK, 600, SERIF)
    b += "\n" + T(40, 84, "The twelve positions never move, so the same shape always means the same thing.", 14, STONE)
    for k, (name, sub, vals, marks) in enumerate([
            ("Single", "One archetype clearly leads.", SINGLE, 1),
            ("Mixed", "Two archetypes share the lead.", MIXED, 2),
            ("Confused", "No archetype leads.", CONFUSED, 0)]):
        cx = 230 + k * 420
        b += "\n" + T(cx, 140, name, 24, INK, 600, SERIF, "middle")
        b += "\n" + T(cx, 164, sub, 14, STONE, 400, SANS, "middle")
        b += "\n" + brand_wheel(cx, 330, 118, vals, marks, 12)
    b += "\n" + T(40, 540, NOTE, 12, STONE)
    write("visuals/01-three-labels-three-shapes.svg", svg(1300, 564, b, bg=PAPER,
          title="The archetype wheel drawn three times: Single has one spike, Mixed has two points, Confused is a small round shape."))

    # 2. Intended against actual
    b = T(40, 56, "What you meant, and what the copy says", 30, INK, 600, SERIF)
    b += "\n" + T(40, 84, "Two shapes on one wheel. The space between them is the gap.", 14, STONE)
    b += "\n" + brand_wheel(330, 370, 190, MIXED, 2, 14, ghost=INTENDED)
    x = 660
    b += "\n" + line(x, 232, x + 50, 232, STONE, 2.5, ' stroke-dasharray="3 5"')
    b += "\n" + T(x + 64, 237, "Intended (from the quiz): Magician", 15, INK)
    b += "\n" + line(x, 268, x + 50, 268, INK, 2.5)
    b += "\n" + T(x + 64, 273, "Actual (from the copy): Magician and Jester", 15, INK)
    b += "\n" + T(x, 334, "The gap", 22, INK, 600, SERIF)
    p, _ = para(x, 362, "The Jester point is the part of the copy pulling away from what was meant. "
                "Jung AI flags the lines behind it and explains why. It does not rewrite them.", 46, 14, STONE)
    b += "\n" + p
    b += "\n" + T(40, 636, NOTE, 12, STONE)
    write("visuals/02-intended-against-actual.svg", svg(1100, 660, b, bg=PAPER,
          title="One wheel with two shapes: a dotted outline for the intended archetype, Magician, and a solid shape for the copy, which reads Magician and Jester."))

    # 3. The twelve
    b = T(40, 56, "Twelve archetypes, twelve fixed positions", 30, INK, 600, SERIF)
    b += "\n" + T(40, 84, "All twelve are scored on every run. Nobody's copy is all one archetype.", 14, STONE)
    cw, ch, gap = 290, 120, 16
    for i, n in enumerate(N12):
        cx, cy = 40 + (i % 4) * (cw + gap), 112 + (i // 4) * (ch + gap)
        b += '\n<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="%s"/>' % (cx, cy, cw, ch, WHITE, RULE)
        b += '\n<g transform="translate(%d %d)">\n%s\n</g>' % (cx + 16, cy + 28, position_icon(i))
        b += "\n" + T(cx + 96, cy + 52, n, 22, INK, 600, SERIF)
        p, _ = para(cx + 96, cy + 76, MOTTO[n], 24, 13, STONE)
        b += "\n" + p
    b += "\n" + T(40, 552, "Archetypes after Margaret Mark and Carol Pearson, The Hero and the Outlaw (2001). "
                  "They call the Rebel the Outlaw. Drawn by script, not AI-generated.", 12, STONE)
    write("visuals/03-the-twelve.svg", svg(1284, 576, b, bg=PAPER,
          title="A grid of the twelve brand archetypes, each with its fixed position on the wheel and its motto."))
    for f in ("01-three-labels-three-shapes.svg", "02-intended-against-actual.svg", "03-the-twelve.svg"):
        shutil.copyfile(os.path.join(HERE, "visuals", f), os.path.join(HERE, "site", "assets", f))


# ---------------------------------------------------------------- LinkedIn
def header_art(w, h, lock_k, head_size, x_text, y_head, sub_size, wheel_k, wheel_cx):
    b = line(40, h - 28, w - 40, h - 28, RULE, 1)
    b += "\n" + lockup(40, 28, lock_k)
    b += "\n" + T(x_text, y_head, "Know who your brand sounds like.", head_size, INK, 600, SERIF)
    b += "\n" + line(x_text, y_head + 22, x_text + 96, y_head + 22, RED, 4)
    b += "\n" + T(x_text, y_head + 22 + sub_size * 2.1, "Archetype detection for brand copy.", sub_size, STONE)
    b += "\n" + wheel_mark(wheel_cx, h / 2.0, wheel_k)
    return b


def build_linkedin():
    # Profile background, the size in the brief. The profile photo sits over the lower left.
    W, H = 1584, 396
    art = header_art(W, H, 0.5, 46, 500, 186, 22, 2.2, 1436)
    write("linkedin/linkedin-header-1584x396.svg", svg(W, H, art, bg=PAPER,
          title="Jung AI. Know who your brand sounds like. Archetype detection for brand copy."))
    guide = ('<rect x="0" y="150" width="460" height="246" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="2" stroke-dasharray="8 6"/>'
             % (INK, INK))
    guide += "\n" + T(20, 356, "Kept clear for the profile photo (estimate)", 13, INK, 700)
    write("linkedin/linkedin-header-1584x396-safe-area.svg", svg(W, H, art + "\n" + guide, bg=PAPER,
          title="The header with the corner the profile photo covers marked."))
    # Company Page cover. LinkedIn Help gives 1512 x 256 (page read 30 Nov 2026).
    W, H = 1512, 256
    art = header_art(W, H, 0.36, 42, 470, 124, 19, 1.7, 1390)
    write("linkedin/linkedin-company-cover-1512x256.svg", svg(W, H, art, bg=PAPER,
          title="Jung AI. Know who your brand sounds like. Archetype detection for brand copy."))
    guide = ('<rect x="0" y="100" width="420" height="156" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="2" stroke-dasharray="8 6"/>'
             % (INK, INK))
    guide += "\n" + T(16, 222, "Kept clear for the page logo (estimate)", 12, INK, 700)
    write("linkedin/linkedin-company-cover-1512x256-safe-area.svg", svg(W, H, art + "\n" + guide, bg=PAPER,
          title="The company cover with the corner the page logo covers marked."))


# ---------------------------------------------------------------- fact sheet (designed one-pager)
def build_fact_sheet():
    W, H, M = 816, 1056, 48
    b = lockup(M, 36, 0.5)
    b += "\n" + T(W - M, 62, "Fact sheet", 13, STONE, 700, SANS, "end")
    b += "\n" + T(W - M, 80, "30 November 2026", 13, STONE, 400, SANS, "end")
    b += "\n" + line(M, 112, W - M, 112, INK, 1.5)
    b += "\n" + T(M, 160, "Know who your brand sounds like.", 34, INK, 600, SERIF)
    p, hgt = para(M, 190, "Jung AI reads a piece of brand copy and tells you which of the 12 Jungian brand archetypes "
                  "it sounds like, how sure it is, and whether the personality is single, mixed or confused.", 92, 14.5, INK)
    b += "\n" + p
    y0 = 190 + hgt + 22

    def block(x, y, w_chars, title, items, accent=INK):
        out = [T(x, y, title.upper(), 11.5, accent, 700, SANS, extra='letter-spacing="1.2"'), line(x, y + 8, x + 340, y + 8, RULE, 1)]
        yy = y + 30
        for it in items:
            out.append('<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (x + 3, yy - 4.5, accent))
            pp, hh = para(x + 14, yy, it, w_chars, 12.5, INK, lh=1.42)
            out.append(pp)
            yy += hh + 6
        return "\n".join(out), yy

    L, R = M, 426
    s, yl = block(L, y0, 52, "What works today (version 1)", [
        "An automation workflow (n8n) receives brand copy through a webhook.",
        "A large language model scores the copy against all 12 archetypes.",
        "It returns the top archetype, the second, confidence levels, and a Single, Mixed or Confused label.",
        "Results post to Slack and return as data to the sender.",
        "Runs locally. Tested through PowerShell and Slack. No user interface yet.",
    ], RED)
    b += "\n" + s
    s, yl = block(L, yl + 18, 52, "Designed, not built (version 2)", [
        "A web interface that starts with the Find your archetype quiz: five questions, top two archetypes.",
        "The copy test: paste, analyzing, result, and a Mixed result shown side by side.",
        "Every test starts with one question: Whose brand? Me or My organization.",
        "Out of scope for version 2: accounts and saved history, languages other than English, rewriting copy.",
    ], RED)
    b += "\n" + s
    s, yl = block(L, yl + 18, 52, "Who it is for", [
        "Organizations: brand managers, agency creative teams, content teams using AI.",
        "People: students, job seekers, freelancers, consultants and executives.",
    ])
    b += "\n" + s
    s, yr = block(R, y0, 50, "Roadmap", [
        "Phase 1: copy, plus the Find your archetype quiz.",
        "Phase 2: images.",
        "Phase 3: visual identity: logo, colors, typefaces, layout.",
        "Phase 4: video and sound, including music.",
    ], BLUE)
    b += "\n" + s
    s, yr = block(R, yr + 18, 50, "Open questions", [
        "Accuracy is not measured. Agreement with expert strategists and run-to-run consistency are the measures; the targets are to be set.",
        "Archetypes are interpretive and experts do not always agree, so scoring needs calibration against human judgment.",
        "Very short copy may not carry enough signal.",
        "Whether pasted text is saved is undecided. Personal copy is not saved by default.",
        "The name needs a trademark attorney's review before any filing.",
        "Copy is one input of five when reading a brand's archetype.",
    ], BLUE)
    b += "\n" + s
    s, yr = block(R, yr + 18, 50, "What it is not", [
        "Not a sentiment tool, a style checker, a copy rewriter or a personality test. A result is evidence, not a verdict.",
    ])
    b += "\n" + s
    yb = H - 108
    b += "\n" + line(M, yb, W - M, yb, INK, 1.5)
    b += "\n" + T(M, yb + 26, "A Humanitarians AI marketing project. Strategy and wireframes: Nina. Project lead: Nik Bear Brown.", 12.5, INK)
    b += "\n" + T(M, yb + 46, "Jung AI is the first module of BrandMythos.ai. Model-neutral: the scoring prompt and the reference data are the product.", 12.5, INK)
    b += "\n" + T(M, yb + 66, "Project page: www.humanitarians.ai/jung-ai", 12.5, BLUE, 700)
    b += "\n" + T(M, yb + 88, "Archetypes after Margaret Mark and Carol Pearson, The Hero and the Outlaw (2001). Every line here comes from the project documents.", 11, STONE)
    write("fact-sheet/jung-ai-fact-sheet.svg", svg(W, H, b, bg=PAPER, title="Jung AI fact sheet, one page"))
    return max(yl, yr), yb


# ---------------------------------------------------------------- contrast
def lin(c8):
    c = c8 / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hexcode):
    h = hexcode.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


# foreground, background, kind, where the site uses it (selectors in site/style.css)
SITE_PAIRS = [
    ("Ink", "Paper", "text", "Body text and headings on the page (body, h1 to h3)"),
    ("Ink", "White", "text", "Text on cards, steps and question rows (.card, .step, details)"),
    ("Stone", "Paper", "text", "Secondary text, captions, placeholder notes on the page (.muted, .placeholder, figcaption)"),
    ("Stone", "White", "text", "Secondary text and mottos on cards; disabled filter chips (.card .muted, .chip[disabled])"),
    ("Deep Red", "Paper", "text", "Section labels, the wordmark's AI, the illustrative-story label (.eyebrow, .wordmark span, .notice strong)"),
    ("Deep Red", "White", "text", "Labels on cards (.card .eyebrow)"),
    ("White", "Deep Red", "text", "Primary button label (.btn-primary)"),
    ("Ink Blue", "Paper", "text", "Links on the page (a)"),
    ("Ink Blue", "White", "text", "Links on cards (.card a)"),
    ("Ink", "White", "text", "Secondary button and nav button label (.btn)"),
    ("White", "Ink", "text", "Buttons on hover and focus (.btn:hover); the pressed filter chip; the skip link"),
    ("Paper", "Ink", "text", "Footer text and footer links (footer, footer a)"),
    ("Ink", "Paper", "graphic", "Secondary button border; current-page underline in the nav"),
    ("Ink Blue", "Paper", "graphic", "Focus ring on the page (:focus-visible outline)"),
    ("Ink Blue", "White", "graphic", "Focus ring on cards"),
    ("Paper", "Ink", "graphic", "Focus ring and placeholder border in the footer"),
    ("Stone", "Paper", "graphic", "Dashed placeholder border on the page"),
    ("Stone", "White", "graphic", "Dashed placeholder border on cards"),
    ("Deep Red", "White", "graphic", "Pointer on the position icons"),
    ("Graphite", "White", "graphic", "Dial ring and tick marks on the position icons (shapes only)"),
    ("Graphite", "Paper", "graphic", "Chart shapes in the three visuals (shapes only)"),
    ("Rule", "Paper", "decoration", "Hairlines and card borders. Decoration only: nothing a reader needs depends on them"),
    ("Rule", "White", "decoration", "Card and table borders. Decoration only"),
]


def site_colors():
    """Every hex color that appears in the site's CSS and HTML, so the table cannot miss one."""
    found = set()
    for f in glob.glob(os.path.join(HERE, "site", "*.css")) + glob.glob(os.path.join(HERE, "site", "*.html")):
        found |= set(m.upper() for m in re.findall(r"#[0-9A-Fa-f]{6}\b", open(f).read()))
    return found


def contrast_results():
    need = {"text": 4.5, "graphic": 3.0}
    rows, fails, lowest = [], [], None
    for fg, bg, kind, use in SITE_PAIRS:
        r = contrast(C[fg], C[bg])
        if kind == "decoration":
            res = "Not required (decoration)"
        else:
            ok = r >= need[kind]
            res = ("Pass AA" if ok else "FAIL AA") + " (needs %.1f)" % need[kind]
            if not ok:
                fails.append("%s on %s" % (fg, bg))
            if kind == "text" and (lowest is None or r < lowest[0]):
                lowest = (r, fg, bg)
        rows.append("| %s `%s` | %s `%s` | %.2f : 1 | %s | %s |" % (fg, C[fg], bg, C[bg], r, res, use))
    used = site_colors()
    extra = sorted(used - set(v.upper() for v in C.values()))
    webaim, seen = [], set()
    for fg, bg, kind, use in SITE_PAIRS:
        if kind != "text" or (fg, bg) in seen:
            continue
        seen.add((fg, bg))
        webaim.append("| %d | `%s` (%s) | `%s` (%s) | %.2f : 1 | https://webaim.org/resources/contrastchecker/?fcolor=%s&bcolor=%s |"
                      % (len(webaim) + 1, C[fg].lstrip("#"), fg, C[bg].lstrip("#"), bg, contrast(C[fg], C[bg]),
                         C[fg].lstrip("#"), C[bg].lstrip("#")))
    md = """# Contrast results for the Jung AI site

Written by `build.py`. Do not edit by hand; change the script and run it again.

Formula: WCAG 2.x relative luminance. Each channel c (0 to 1) becomes c / 12.92 when c is 0.04045
or less, otherwise ((c + 0.055) / 1.055) ^ 2.4. Luminance L = 0.2126 R + 0.7152 G + 0.0722 B.
Contrast = (L lighter + 0.05) / (L darker + 0.05). AA needs 4.5 : 1 for normal text (1.4.3) and
3 : 1 for shapes and interface parts that carry meaning (1.4.11).

## Every pair the site uses

| Foreground | Background | Ratio | Result | Where |
|---|---|---|---|---|
%s

- **Lowest text pair:** %s on %s, %.2f : 1.
- **Failing pairs:** %s.
- **Colors found in `site/style.css` and the HTML pages:** %s.
- **Colors found that are not in the brand palette:** %s.

## The pairs to enter in WebAIM (NOT DONE: needs a person)

The brief asks for screenshots from the WebAIM Contrast Checker. A screenshot needs a person at a
browser. These are the text pairs to enter. The ratio is what this script computed; WebAIM should
show the same number. Each link opens the checker with the pair filled in.

| # | Foreground | Background | Computed here | WebAIM link |
|---|---|---|---|---|
%s
""" % ("\n".join(rows), lowest[1], lowest[2], lowest[0], ", ".join(fails) or "none",
       ", ".join("`%s`" % c for c in sorted(used)), ", ".join(extra) or "none", "\n".join(webaim))
    write("accessibility/contrast-results.md", md)
    return lowest, fails, extra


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
    build_site_assets(); build_visuals(); build_linkedin()
    used_to, footer_y = build_fact_sheet()
    print("Fact sheet: content ends at y=%.0f, footer rule at y=%d (%s)" % (used_to, footer_y, "fits" if used_to < footer_y else "OVERFLOWS"))
    lowest, fails, extra = contrast_results()
    ok = validate()
    print("Lowest text contrast: %s on %s, %.2f : 1" % (lowest[1], lowest[2], lowest[0]))
    print("Failing pairs:", ", ".join(fails) or "none")
    print("Colors outside the palette in site/:", ", ".join(extra) or "none")
    print("All SVGs parse as XML:", ok)
