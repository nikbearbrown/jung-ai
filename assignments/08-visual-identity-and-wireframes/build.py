"""Builds every SVG and the contrast report for Assignment 8 (Jung AI visual identity and wireframes).

Run:  python3 build.py
Writes: logos/*.svg, moodboard/*.svg, wireframes/*.svg, style-guide/*.svg, style-guide/contrast-report.md
Then parses every SVG as XML and prints the result.

Wireframes are drawn from the written description in ../../docs/wireframes.md of Nina's Figma file.
The section order and the wording come from that description. Exact sizes and positions are this
script's reading of it, not a trace of the Figma frames.
"""
import math, os, glob
import xml.dom.minidom
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- palette
PALETTE = [  # name, hex, role
    ("Ink", "#1C1C1C", "Body text, headings, logo, default data marks"),
    ("Paper", "#FAF7F2", "Page background"),
    ("Deep Red", "#8C1D18", "The one accent: primary button, the top archetype"),
    ("Ink Blue", "#1F4E79", "Links, the second archetype"),
    ("Stone", "#5F5A54", "Secondary text, captions"),
    ("Graphite", "#8A877F", "Data marks for the other ten archetypes (shapes only, not text)"),
    ("Rule", "#D9D6CF", "Hairlines, chart grid, card borders (decoration only)"),
    ("White", "#FFFFFF", "Cards and form fields"),
]
C = {n: h for n, h, _ in PALETTE}
INK, PAPER, RED, BLUE, STONE, GRAPH, RULE, WHITE = (C[k] for k in
    ("Ink", "Paper", "Deep Red", "Ink Blue", "Stone", "Graphite", "Rule", "White"))
SERIF = 'font-family="Source Serif 4, Georgia, serif"'
SANS = 'font-family="Inter, Helvetica, Arial, sans-serif"'
N12 = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester",
       "Caregiver", "Creator", "Ruler"]
SAGE, CARE = N12.index("Sage"), N12.index("Caregiver")


def lin(c8):
    c = c8 / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hexcode):
    h = hexcode.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# foreground, background, use, kind ("text" needs 4.5, "large" 3.0, "graphic" 3.0, "avoid" = shown as a warning)
PAIRS = [
    ("Ink", "Paper", "Body text on the page", "text"),
    ("Ink", "White", "Body text on cards", "text"),
    ("Stone", "Paper", "Captions and secondary text on the page", "text"),
    ("Stone", "White", "Captions on cards", "text"),
    ("Deep Red", "Paper", "Accent text and the top-archetype label on the page", "text"),
    ("Deep Red", "White", "Accent text on cards", "text"),
    ("White", "Deep Red", "Primary button label", "text"),
    ("Paper", "Deep Red", "Primary button label (off-white)", "text"),
    ("Ink Blue", "Paper", "Links on the page", "text"),
    ("Ink Blue", "White", "Links on cards", "text"),
    ("White", "Ink Blue", "Label on an Ink Blue fill", "text"),
    ("Paper", "Ink", "Reversed text (footer, dark panels)", "text"),
    ("White", "Ink", "Reversed text on Ink", "text"),
    ("Graphite", "Paper", "Data shapes for the other ten archetypes", "graphic"),
    ("Graphite", "White", "Data shapes on cards", "graphic"),
    ("Deep Red", "Ink Blue", "Top and second archetype marks next to each other", "hue-only"),
    ("Graphite", "Paper", "Graphite used as TEXT (do not)", "avoid"),
    ("Deep Red", "Ink", "Red on Ink (do not: use the one-color Paper logo on dark)", "avoid"),
    ("Ink Blue", "Ink", "Ink Blue on Ink (do not)", "avoid"),
    ("Rule", "Paper", "Rule as anything that must be seen to understand the page (do not)", "avoid"),
]


def contrast_report():
    need = {"text": 4.5, "graphic": 3.0}
    rows, bad = [], []
    for fg, bg, use, kind in PAIRS:
        r = contrast(C[fg], C[bg])
        if kind == "hue-only":
            verdict = "Same lightness: they differ by hue only. Never let color alone tell them apart"
        elif kind == "avoid":
            verdict = "Not recommended (%.2f is below 4.5)" % r if r < 4.5 else "CHECK: this passes"
        else:
            ok = r >= need[kind]
            verdict = ("Pass AA (needs %.1f)" % need[kind]) if ok else "FAIL"
            if not ok:
                bad.append((fg, bg, r))
        rows.append("| %s `%s` | %s `%s` | %.2f : 1 | %s | %s |" % (fg, C[fg], bg, C[bg], r, verdict, use))
    out = ["# Contrast report", "",
           "Written by `build.py`. Do not edit by hand; change the palette in the script and run it again.",
           "", "Formula: WCAG 2.x relative luminance. Each channel c (0 to 1) becomes c / 12.92 when",
           "c is 0.04045 or less, otherwise ((c + 0.055) / 1.055) ^ 2.4. Luminance L = 0.2126 R + 0.7152 G",
           "+ 0.0722 B. Contrast = (L lighter + 0.05) / (L darker + 0.05).", "",
           "AA needs 4.5 : 1 for normal text (success criterion 1.4.3) and 3 : 1 for shapes that carry",
           "meaning (1.4.11).", "",
           "| Color | Luminance |", "|---|---|"]
    out += ["| %s `%s` | %.4f |" % (n, h, luminance(h)) for n, h, _ in PALETTE]
    out += ["", "| Foreground | Background | Ratio | Result | Use |", "|---|---|---|---|---|"] + rows
    out += ["", "Recommended pairs that fail: %s" % (", ".join("%s on %s" % (f, b) for f, b, _ in bad) or "none")]
    write("style-guide/contrast-report.md", "\n".join(out) + "\n")
    return bad


# ---------------------------------------------------------------- helpers
def write(rel, text):
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def svg(w, h, body, bg=None):
    r = '<rect width="%d" height="%d" fill="%s"/>\n' % (w, h, bg) if bg else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">\n%s%s\n</svg>\n'
            % (w, h, w, h, r, body))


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


def para(x, y, s, n, size=13, fill=INK, weight=400, font=SANS, lh=1.45, anchor="start"):
    """Wrapped text. Returns (svg, height)."""
    lines = wrap(s, n)
    out = [T(x, y + i * size * lh, ln, size, fill, weight, font, anchor) for i, ln in enumerate(lines)]
    return "\n".join(out), len(lines) * size * lh


def polar(cx, cy, i, r):
    a = math.radians(i * 30 - 90)
    return cx + math.cos(a) * r, cy + math.sin(a) * r


# ---------------------------------------------------------------- logos
def wheel_mark(cx=60, cy=60, k=1.0, ink=INK, top=RED, second=BLUE):
    """Concept 1. Twelve spokes in the project's fixed order, Innocent at 12 o'clock, clockwise.
    The Sage spoke is longest (the brand's primary archetype) and the Caregiver spoke second."""
    s = []
    for i in range(12):
        r1 = 16 * k
        r2, col = (54 * k, top) if i == SAGE else (46 * k, second) if i == CARE else (36 * k, ink)
        x1, y1 = polar(cx, cy, i, r1)
        x2, y2 = polar(cx, cy, i, r2)
        s.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.2f" stroke-linecap="round"/>'
                 % (x1, y1, x2, y2, col, 7 * k))
    return "\n".join(s)


def dots_mark(cx=60, cy=60):
    """Concept 2. Two of twelve: twelve dots, the top two picked out."""
    s = []
    for i in range(12):
        x, y = polar(cx, cy, i, 42)
        r, col = (11, RED) if i == SAGE else (9, BLUE) if i == CARE else (6, INK)
        s.append('<circle cx="%.2f" cy="%.2f" r="%s" fill="%s"/>' % (x, y, r, col))
    return "\n".join(s)


def wordmark(x=0, y=78, size=64, ink=INK, accent=RED):
    """Concept 3. Live text: needs Source Serif 4 installed, or it falls back to Georgia.
    Convert to outlines in Figma before it is used anywhere real."""
    return ('<text x="%s" y="%s" font-size="%s" font-weight="600" fill="%s" letter-spacing="-0.5" %s>'
            'Jung<tspan dx="%s" fill="%s">AI</tspan></text>' % (x, y, size, ink, SERIF, size * 0.22, accent))


def j_dial_mark(cx=60, cy=60):
    """Concept 4. A geometric J inside a dial of twelve ticks."""
    s = []
    for i in range(12):
        x1, y1 = polar(cx, cy, i, 46)
        x2, y2 = polar(cx, cy, i, 55)
        s.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
                 % (x1, y1, x2, y2, RED if i == SAGE else INK))
    s.append('<path d="M70 32 V66 a13 13 0 0 1 -26 0" fill="none" stroke="%s" stroke-width="11" stroke-linecap="round"/>' % INK)
    return "\n".join(s)


BLEND = [22, 26, 24, 14, 30, 96, 34, 20, 16, 70, 40, 28]  # illustrative shape: Sage leads, Caregiver second


def blend_mark(cx=60, cy=60):
    """Concept 5. The result shape itself: a twelve-sided frame with a blend drawn inside it."""
    frame = " ".join("%.2f,%.2f" % polar(cx, cy, i, 55) for i in range(12))
    shape = " ".join("%.2f,%.2f" % polar(cx, cy, i, 55 * v / 100.0) for i, v in enumerate(BLEND))
    return ('<polygon points="%s" fill="none" stroke="%s" stroke-width="4" stroke-linejoin="round"/>\n'
            '<polygon points="%s" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (frame, INK, shape, RED, RED))


CONCEPTS = [
    ("concept-1", "Spoke wheel", "icon", wheel_mark, (120, 120)),
    ("concept-2", "Two of twelve", "icon", dots_mark, (120, 120)),
    ("concept-3", "Wordmark", "wordmark", lambda: wordmark(4, 78), (300, 120)),
    ("concept-4", "J dial", "lettermark", j_dial_mark, (120, 120)),
    ("concept-5", "Blend shape", "icon", blend_mark, (120, 120)),
]


def build_logos():
    for fn, _, _, draw, (w, h) in CONCEPTS:
        write("logos/%s.svg" % fn, svg(w, h, draw()))
    # final set, from concept 1
    write("logos/jung-ai-icon.svg", svg(120, 120, wheel_mark()))
    write("logos/jung-ai-icon-one-color.svg", svg(120, 120, wheel_mark(ink=INK, top=INK, second=INK)))
    write("logos/jung-ai-icon-reversed.svg", svg(120, 120, wheel_mark(ink=PAPER, top=PAPER, second=PAPER), bg=INK))
    write("logos/jung-ai-lockup-horizontal.svg", svg(430, 120, wheel_mark() + "\n" + wordmark(140, 82, 64)))
    write("logos/jung-ai-lockup-stacked.svg",
          svg(260, 230, wheel_mark(130, 70) + "\n" +
              '<text x="130" y="200" text-anchor="middle" font-size="56" font-weight="600" fill="%s" letter-spacing="-0.5" %s>'
              'Jung<tspan dx="12" fill="%s">AI</tspan></text>' % (INK, SERIF, RED)))
    # clear-space and minimum-size diagram
    b = wheel_mark(200, 150) + "\n" + wordmark(280, 172, 64)
    b += '\n<rect x="104" y="54" width="476" height="192" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="6 5"/>' % BLUE
    b += '\n<rect x="140" y="90" width="404" height="120" fill="none" stroke="%s" stroke-width="1"/>' % RULE
    b += "\n" + T(104, 44, "Clear space: one spoke length (x) on every side. Nothing else enters the dashed box.", 13, STONE)
    b += '\n<line x1="104" y1="270" x2="140" y2="270" stroke="%s" stroke-width="1.5"/>' % BLUE + T(146, 274, "x", 13, BLUE, 700)
    for k, (px, lab) in enumerate([(24, "24 px: smallest icon"), (32, "32 px: favicon, app tab"), (64, "64 px")]):
        x0 = 120 + k * 190
        b += '\n<g transform="translate(%d,%d) scale(%.4f)">%s</g>' % (x0, 310, px / 120.0, wheel_mark())
        b += "\n" + T(x0 + px + 10, 310 + px / 2.0 + 4, lab, 12, STONE)
    b += "\n" + T(104, 420, "Smallest lockup: 120 px wide on screen. Below that, use the icon alone.", 13, STONE)
    write("style-guide/logo-usage.svg", svg(680, 450, b, bg=PAPER))
    # the sheet: every concept at 120, 64 and 32 px
    b = T(32, 44, "Jung AI logo concepts at three sizes", 22, INK, 700, SERIF)
    b += "\n" + T(32, 68, "Each concept at 120, 64 and 32 px. A mark that blurs at 32 px cannot be the favicon.", 13, STONE)
    y = 100
    for idx, (fn, name, kind, draw, (w, h)) in enumerate(CONCEPTS):
        b += "\n" + T(32, y + 50, "%d. %s" % (idx + 1, name), 16, INK, 700)
        b += "\n" + T(32, y + 72, kind, 13, STONE)
        x = 220
        for px in (120, 64, 32):
            sc = px / 120.0
            b += '\n<g transform="translate(%d,%d) scale(%.4f)">%s</g>' % (x, y + (120 - px) / 2.0, sc, draw())
            x += int(w * sc) + 50
        b += '\n<line x1="32" y1="%d" x2="968" y2="%d" stroke="%s" stroke-width="1"/>' % (y + 134, y + 134, RULE)
        y += 148
    b += "\n" + T(32, y + 20, "Chosen: concept 1, the spoke wheel. Lockup below.", 16, INK, 700)
    b += '\n<g transform="translate(32,%d)">%s\n%s</g>' % (y + 40, wheel_mark(), wordmark(140, 82, 64))
    b += '\n<g transform="translate(560,%d)"><rect width="180" height="120" fill="%s"/><g transform="translate(30,0)">%s</g></g>' % (
        y + 40, INK, wheel_mark(ink=PAPER, top=PAPER, second=PAPER))
    b += "\n" + T(760, y + 104, "On dark: one color, Paper.", 13, STONE)
    write("logos/concepts-sheet.svg", svg(1000, y + 190, b, bg=PAPER))


# ---------------------------------------------------------------- data visualization sample
def brand_wheel(cx, cy, R, vals, label_size=12):
    s = []
    for ring in (33, 66, 100):
        pts = " ".join("%.1f,%.1f" % polar(cx, cy, i, R * ring / 100.0) for i in range(12))
        s.append('<polygon points="%s" fill="none" stroke="%s" stroke-width="1"/>' % (pts, RULE))
    order = sorted(range(12), key=lambda i: -vals[i])
    top, second = order[0], order[1]
    for i, n in enumerate(N12):
        x, y = polar(cx, cy, i, R)
        s.append('<line x1="%s" y1="%s" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (cx, cy, x, y, RULE))
        lx, ly = polar(cx, cy, i, R + 16)
        anchor = "end" if lx < cx - 10 else "start" if lx > cx + 10 else "middle"
        col, wt = (RED, 700) if i == top else (BLUE, 700) if i == second else (STONE, 400)
        lab = n + (" (1st)" if i == top else " (2nd)" if i == second else "")
        s.append(T(lx, ly + 4, lab, label_size, col, wt, SANS, anchor))
    pts = " ".join("%.1f,%.1f" % polar(cx, cy, i, R * v / 100.0) for i, v in enumerate(vals))
    s.append('<polygon points="%s" fill="%s" fill-opacity="0.18" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/>' % (pts, GRAPH, INK))
    for i, col, dash in ((top, RED, ""), (second, BLUE, ' stroke-dasharray="9 6"')):
        x, y = polar(cx, cy, i, R * vals[i] / 100.0)
        s.append('<line x1="%s" y1="%s" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="4"%s/>' % (cx, cy, x, y, col, dash))
        s.append('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (x, y, col))
    return "\n".join(s)


def build_viz():
    mixed = [12, 16, 20, 18, 24, 22, 84, 26, 78, 14, 30, 12]
    b = T(32, 44, "A result in the brand palette", 22, INK, 700, SERIF)
    b += "\n" + T(32, 68, "Position and a text label say which archetype. Color only marks the top two.", 13, STONE)
    b += "\n" + brand_wheel(300, 300, 170, mixed)
    x = 590
    b += "\n" + T(x, 150, "Mixed", 28, INK, 700, SERIF)
    b += "\n" + T(x, 176, "Two archetypes share the lead.", 14, STONE)
    rows = [("Magician", 84, RED, "1st"), ("Jester", 78, BLUE, "2nd"), ("Creator", 30, GRAPH, ""), ("Lover", 26, GRAPH, "")]
    for k, (n, v, col, tag) in enumerate(rows):
        y = 220 + k * 44
        b += "\n" + T(x, y + 15, n + ((" · " + tag) if tag else ""), 14, INK, 700 if tag else 400)
        b += '\n<rect x="%d" y="%d" width="240" height="14" fill="%s"/>' % (x + 130, y + 3, WHITE)
        b += '\n<rect x="%d" y="%d" width="240" height="14" fill="none" stroke="%s"/>' % (x + 130, y + 3, RULE)
        b += '\n<rect x="%d" y="%d" width="%.1f" height="14" fill="%s"/>' % (x + 130, y + 3, 2.4 * v, col)
        b += "\n" + T(x + 382, y + 15, str(v), 14, INK, 700)
    b += "\n" + T(x, 420, "Never twelve colors. Three at most: Deep Red, Ink Blue,", 13, STONE)
    b += "\n" + T(x, 439, "and Graphite for everything else.", 13, STONE)
    b += "\n" + T(32, 540, "Illustrative scores, not output from real copy.", 12, STONE)
    write("style-guide/data-viz-sample.svg", svg(1040, 560, b, bg=PAPER))


# ---------------------------------------------------------------- mood board
def build_moodboard():
    W = 1600
    b = T(40, 56, "Jung AI mood board", 30, INK, 700, SERIF)
    b += "\n" + T(40, 84, "A specification, not a collage. The Sage: restrained, evidence-forward, patient. With a Caregiver's warmth.", 15, STONE)
    # palette
    b += "\n" + T(40, 136, "COLOR", 12, STONE, 700, SANS, extra='letter-spacing="1.5"')
    x = 40
    for n, h, role in PALETTE:
        w = 180
        b += '\n<rect x="%d" y="150" width="%d" height="110" fill="%s" stroke="%s"/>' % (x, w, h, RULE)
        b += "\n" + T(x, 282, n, 15, INK, 700)
        b += "\n" + T(x, 302, h, 13, STONE)
        p, _ = para(x, 322, role, 27, 11, STONE)
        b += "\n" + p
        x += w + 12
    # type
    b += "\n" + T(40, 420, "TYPE", 12, STONE, 700, SANS, extra='letter-spacing="1.5"')
    b += "\n" + T(40, 478, "Know who your brand sounds like.", 46, INK, 600, SERIF)
    b += "\n" + T(40, 508, "Headings: Source Serif 4, weight 600. Open license (SIL OFL).", 13, STONE)
    p, _ = para(40, 548, "Your copy reads as Magician and Jester, close together. That is a Mixed result: two voices share the lead. "
                         "Here are the phrases behind each one.", 78, 18, INK, 400, SANS, 1.55)
    b += "\n" + p
    b += "\n" + T(40, 640, "Body and interface: Inter, weights 400 and 700. Open license (SIL OFL). Numbers use tabular figures.", 13, STONE)
    # logo and data picture
    b += "\n" + T(900, 420, "MARK", 12, STONE, 700, SANS, extra='letter-spacing="1.5"')
    b += '\n<g transform="translate(900,440)">%s\n%s</g>' % (wheel_mark(), wordmark(140, 82, 64))
    b += '\n<g transform="translate(1360,440)"><rect width="200" height="120" fill="%s"/><g transform="translate(40,0)">%s</g></g>' % (
        INK, wheel_mark(ink=PAPER, top=PAPER, second=PAPER))
    b += "\n" + T(900, 600, "Twelve spokes in a fixed order. The two long ones are Jung AI's own blend: Sage first, Caregiver second.", 13, STONE)
    # textures and rules
    b += "\n" + T(40, 712, "TEXTURE AND LINE", 12, STONE, 700, SANS, extra='letter-spacing="1.5"')
    tiles = [("Hairline grid", "Thin rules and chart rings, like graph paper in a notebook."),
             ("Margin note", "A marked phrase with a letter tag and an underline. Evidence shown, not asserted."),
             ("Flat paper", "Off-white ground. No gradients, no glow, no glass.")]
    for k, (t, d) in enumerate(tiles):
        x0 = 40 + k * 300
        b += '\n<rect x="%d" y="728" width="280" height="150" fill="%s" stroke="%s"/>' % (x0, WHITE if k < 2 else PAPER, RULE)
        if k == 0:
            for g in range(1, 14):
                b += '\n<line x1="%d" y1="728" x2="%d" y2="878" stroke="%s" stroke-width="1"/>' % (x0 + g * 20, x0 + g * 20, RULE)
            for g in range(1, 8):
                b += '\n<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (x0, 728 + g * 20, x0 + 280, 728 + g * 20, RULE)
        if k == 1:
            b += "\n" + T(x0 + 20, 790, "make the impossible", 17, INK, 400, SERIF)
            b += '\n<line x1="%d" y1="797" x2="%d" y2="797" stroke="%s" stroke-width="2.5"/>' % (x0 + 20, x0 + 168, RED)
            b += '\n<rect x="%d" y="774" width="22" height="22" fill="%s"/>' % (x0 + 178, RED) + T(x0 + 189, 790, "A", 13, WHITE, 700, SANS, "middle")
            b += "\n" + T(x0 + 20, 835, "life is too short", 17, INK, 400, SERIF)
            b += '\n<line x1="%d" y1="842" x2="%d" y2="842" stroke="%s" stroke-width="2.5" stroke-dasharray="6 4"/>' % (x0 + 20, x0 + 138, BLUE)
            b += '\n<rect x="%d" y="819" width="22" height="22" fill="%s"/>' % (x0 + 148, BLUE) + T(x0 + 159, 835, "B", 13, WHITE, 700, SANS, "middle")
        b += "\n" + T(x0, 900, t, 14, INK, 700)
        p, _ = para(x0, 920, d, 44, 12, STONE)
        b += "\n" + p
    # image directions
    b += "\n" + T(960, 712, "INSPIRATION GRID: TEN IMAGES TO FIND (placeholders, no third-party images embedded)", 12, STONE, 700, SANS, extra='letter-spacing="1.2"')
    slots = ["Reference-book page with margin notes", "Printed star chart or compass rose", "Editor's proof with pencil marks",
             "Library card catalog drawer", "Hand-set type in a tray", "Plain desk, one notebook, daylight",
             "Field guide plate with labels", "Clock or instrument dial, twelve marks", "Two people reading one page",
             "Chalkboard diagram, half erased"]
    for k, s in enumerate(slots):
        x0 = 960 + (k % 5) * 124
        y0 = 728 + (k // 5) * 130
        b += '\n<rect x="%d" y="%d" width="112" height="84" fill="none" stroke="%s" stroke-dasharray="5 4"/>' % (x0, y0, STONE)
        b += "\n" + T(x0 + 56, y0 + 48, str(k + 1), 20, STONE, 700, SANS, "middle")
        p, _ = para(x0, y0 + 100, s, 20, 10.5, STONE, 400, SANS, 1.3)
        b += "\n" + p
    write("moodboard/moodboard.svg", svg(W, 1010, b, bg=PAPER))
    # separate swatch strip
    b, x = "", 0
    for n, h, role in PALETTE:
        b += '\n<rect x="%d" y="0" width="150" height="120" fill="%s" stroke="%s"/>' % (x, h, RULE)
        dark = luminance(h) < 0.3
        b += "\n" + T(x + 12, 96, n, 14, WHITE if dark else INK, 700)
        b += "\n" + T(x + 12, 112, h, 12, WHITE if dark else INK)
        x += 150
    write("moodboard/palette-swatches.svg", svg(x, 120, b))


# ---------------------------------------------------------------- wireframes (grayscale, low fidelity)
WF_INK, WF_MID, WF_LINE, WF_FILL, WF_BG = "#222222", "#555555", "#9A9A9A", "#EDEDED", "#FFFFFF"
NAV = ["Home", "What's an Archetype?", "Archetypes", "Maya's Story", "How It Works", "Find your archetype", "Sample result"]
MOTTO = {"Innocent": "Keep it simple, keep it good", "Everyman": "Made for everyone", "Hero": "Rise to the challenge",
         "Rebel": "Break the rules that don't work", "Explorer": "Go further", "Sage": "Seek the truth",
         "Magician": "Make the impossible real", "Lover": "Indulge the senses", "Jester": "Life's too short to be serious",
         "Caregiver": "Protect and nurture", "Creator": "If you can imagine it, make it", "Ruler": "Lead with authority"}
MOTIVE = {"Innocent": "To experience paradise", "Everyman": "To connect and belong",
          "Hero": "To prove worth through courageous action", "Rebel": "To overturn what isn't working",
          "Explorer": "To experience freedom and find yourself", "Sage": "To understand the world and share wisdom",
          "Magician": "To make dreams come true", "Lover": "To find and give love",
          "Jester": "To live in the moment with full enjoyment", "Caregiver": "To protect and care for others",
          "Creator": "To create something of enduring value", "Ruler": "To create prosperity and success"}


class Page:
    def __init__(self, title, w=1200, margin=60):
        self.w, self.m, self.y, self.b, self.title = w, margin, 0, [], title

    def add(self, s):
        self.b.append(s)

    def box(self, x, y, w, h, fill="none", dash=False, stroke=WF_LINE):
        d = ' stroke-dasharray="6 5"' if dash else ""
        self.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="1.5"%s/>' % (x, y, w, h, fill, stroke, d))

    def image(self, x, y, w, h, label):
        self.box(x, y, w, h, WF_FILL)
        self.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (x, y, x + w, y + h, WF_LINE))
        self.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (x + w, y, x, y + h, WF_LINE))
        n = max(10, int(w / 7.2))
        lines = wrap(label, n)
        bh = len(lines) * 17 + 10
        self.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (x + 8, y + h / 2 - bh / 2, w - 16, bh, WF_BG))
        for i, ln in enumerate(lines):
            self.add(T(x + w / 2, y + h / 2 - bh / 2 + 19 + i * 17, ln, 12, WF_MID, 400, SANS, "middle"))

    def button(self, x, y, label, primary=False, w=None):
        w = w or (len(label) * 7.6 + 36)
        self.add('<rect x="%.1f" y="%.1f" width="%.1f" height="38" rx="4" fill="%s" stroke="%s" stroke-width="1.5"/>' % (
            x, y, w, WF_INK if primary else WF_BG, WF_INK))
        self.add(T(x + w / 2, y + 24, label, 13, WF_BG if primary else WF_INK, 700, SANS, "middle"))
        return w

    def lines(self, x, y, w, n, gap=14):
        for i in range(n):
            ww = w if i < n - 1 else w * 0.6
            self.add('<rect x="%.1f" y="%.1f" width="%.1f" height="6" fill="%s"/>' % (x, y + i * gap, ww, "#CFCFCF"))
        return n * gap

    def note(self, x, y, k):
        self.add('<circle cx="%.1f" cy="%.1f" r="11" fill="%s"/>' % (x, y, WF_INK))
        self.add(T(x, y + 4, str(k), 12, WF_BG, 700, SANS, "middle"))

    def h(self, x, y, s, size=26, n=70, anchor="start"):
        p, hh = para(x, y, s, n, size, WF_INK, 700, SERIF, 1.25, anchor)
        self.add(p)
        return hh

    def p(self, x, y, s, n=80, size=13, fill=WF_MID, anchor="start", weight=400):
        p, hh = para(x, y, s, n, size, fill, weight, SANS, 1.5, anchor)
        self.add(p)
        return hh

    def label(self, y, s):
        self.add(T(self.m, y, s.upper(), 10.5, WF_LINE, 700, SANS, extra='letter-spacing="1.2"'))

    def rule(self, y):
        self.add('<line x1="0" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-dasharray="2 4"/>' % (y, self.w, y, WF_LINE))

    def nav(self, current):
        self.box(0, 0, self.w, 64, WF_BG)
        self.add('<g transform="translate(%d,14) scale(0.3)">%s</g>' % (self.m, wheel_mark(ink=WF_INK, top=WF_INK, second=WF_INK)))
        self.add(T(self.m + 44, 38, "JungAI", 16, WF_INK, 700, SERIF))
        x = 190
        for n in NAV:
            cur = n == current
            self.add(T(x, 38, n, 12.5, WF_INK if cur else WF_MID, 700 if cur else 400))
            if cur:
                self.add('<line x1="%.1f" y1="46" x2="%.1f" y2="46" stroke="%s" stroke-width="2"/>' % (x, x + len(n) * 6.6, WF_INK))
            x += len(n) * 6.7 + 22
        self.button(self.w - self.m - 104, 13, "Try JungAI", True, 104)
        self.note(self.w - self.m - 118, 20, 1)
        self.y = 64

    def footer(self):
        y = self.y
        self.box(0, y, self.w, 150, WF_FILL)
        self.add(T(self.m, y + 40, "JungAI", 15, WF_INK, 700, SERIF))
        self.add(T(self.m, y + 62, "Archetype detection for brand copy", 12, WF_MID))
        self.box(self.m, y + 78, 250, 30, "none", True)
        self.add(T(self.m + 10, y + 98, "[Humanitarians AI / Northeastern credit]", 11, WF_MID))
        for k, col in enumerate(["Explore", "Tool", "About"]):
            x = 640 + k * 170
            self.add(T(x, y + 40, col, 12.5, WF_INK, 700))
            self.lines(x, y + 56, 90, 3, 16)
        self.y = y + 150

    def done(self, rel, caption):
        H = self.y + 46
        self.add(T(self.m, self.y + 28, caption, 11, WF_MID))
        body = '<rect width="%d" height="%d" fill="%s"/>\n' % (self.w, H, WF_BG) + "\n".join(self.b)
        write(rel, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">\n<title>%s</title>\n%s\n</svg>\n'
              % (self.w, H, self.w, H, escape(self.title), body))


CREDIT = "Low-fidelity wireframe. Design: Nina (Figma file). Redrawn from the written description in docs/wireframes.md. [ ] = placeholder in the design."


def grid12(pg, y, text_of, cols=4, card_h=92, wrap_n=30, note_k=None):
    m, gap = pg.m, 18
    cw = (pg.w - 2 * m - (cols - 1) * gap) / cols
    for i, n in enumerate(N12):
        x = m + (i % cols) * (cw + gap)
        yy = y + (i // cols) * (card_h + gap)
        pg.box(x, yy, cw, card_h, WF_BG)
        pg.add(T(x + 14, yy + 28, n, 15, WF_INK, 700, SERIF))
        pg.p(x + 14, yy + 50, text_of[n], wrap_n, 11.5)
    if note_k:
        pg.note(m + cw - 4, y + 4, note_k)
    rows = (12 + cols - 1) // cols
    return rows * (card_h + gap) - gap


def wf_home():
    pg = Page("Jung AI wireframe: Home")
    pg.nav("Home")
    y = pg.y + 30
    pg.label(y, "1 Hero")
    pg.h(pg.m, y + 56, "Know who your brand sounds like.", 40, 30)
    pg.p(pg.m, y + 138, "A fast, objective way to see whether your copy, human or AI, expresses the archetype you've chosen.", 62, 16)
    x = pg.m
    x += pg.button(x, y + 198, "Try JungAI", True) + 12
    pg.note(pg.m - 2, y + 198, 1)
    x2 = x
    x += pg.button(x, y + 198, "Find your archetype") + 12
    pg.note(x2 + 2, y + 198, 2)
    pg.button(x, y + 198, "Explore the archetypes")
    pg.image(640, y + 20, 500, 280, "Video slot: What is an archetype? 1:30. Captions on, no autoplay.")
    pg.add(T(640, y + 322, "Read the transcript", 12.5, WF_INK, 400, SANS, extra='text-decoration="underline"'))
    pg.note(1140, y + 20, 3)
    y += 370
    pg.rule(y)
    pg.label(y + 30, "2 Three steps")
    pg.h(pg.m, y + 70, "Three steps to a clearer brand voice.", 26)
    cw = (pg.w - 2 * pg.m - 2 * 24) / 3
    for k, s in enumerate(["Paste your copy", "See your top two archetypes", "Check it against your intent"]):
        x = pg.m + k * (cw + 24)
        pg.box(x, y + 100, cw, 130, WF_BG)
        pg.add('<circle cx="%.1f" cy="%.1f" r="16" fill="none" stroke="%s" stroke-width="1.5"/>' % (x + 34, y + 136, WF_INK))
        pg.add(T(x + 34, y + 141, str(k + 1), 14, WF_INK, 700, SANS, "middle"))
        pg.add(T(x + 62, y + 141, s, 15, WF_INK, 700))
        pg.lines(x + 20, y + 174, cw - 40, 3)
    y += 270
    pg.rule(y)
    pg.label(y + 30, "3 The twelve")
    pg.h(pg.m, y + 70, "Twelve archetypes. Which lead in your copy?", 26)
    gh = grid12(pg, y + 100, MOTTO, note_k=4)
    pg.y = y + 100 + gh + 40
    pg.footer()
    pg.done("wireframes/home.svg", CREDIT)


def wf_what():
    pg = Page("Jung AI wireframe: What's an Archetype?")
    pg.nav("What's an Archetype?")
    y = pg.y + 30
    pg.label(y, "1 Opening")
    pg.h(pg.m, y + 56, "Archetypes are the oldest branding tool in the world.", 34, 60)
    pg.lines(pg.m, y + 84, 620, 3)
    y += 150
    pg.rule(y)
    pg.label(y + 30, "2 Where it comes from")
    pg.h(pg.m, y + 70, "Carl Jung built the framework. Brands borrowed it.", 26, 34)
    pg.lines(pg.m, y + 130, 480, 5)
    pg.box(640, y + 30, 500, 190, "none", True)
    pg.p(890, y + 118, "[Illustration: Jung and the collective unconscious]", 44, 12.5, WF_MID, "middle")
    y += 250
    pg.rule(y)
    pg.label(y + 30, "3 The same stories")
    pg.h(pg.m, y + 70, "Every culture tells the same stories.", 26)
    cw = (pg.w - 2 * pg.m - 2 * 24) / 3
    for k, s in enumerate(["The hero", "The sage", "The rebel"]):
        x = pg.m + k * (cw + 24)
        pg.box(x, y + 100, cw, 120, WF_BG)
        pg.add(T(x + 20, y + 136, s, 17, WF_INK, 700, SERIF))
        pg.lines(x + 20, y + 158, cw - 40, 3)
    y += 260
    pg.rule(y)
    pg.label(y + 30, "4 Why brands use them")
    pg.h(pg.m, y + 70, "Brands that use archetypes win on three levels.", 26)
    for k, s in enumerate(["Emotional connection", "Instant recognition", "Trust and credibility"]):
        x = pg.m + k * (cw + 24)
        pg.add(T(x, y + 122, s, 15, WF_INK, 700))
        pg.lines(x, y + 142, cw - 30, 3)
    y += 210
    pg.rule(y)
    pg.label(y + 30, "5 Examples")
    pg.h(pg.m, y + 70, "You've met these brands, and their archetypes.", 26)
    cw4 = (pg.w - 2 * pg.m - 3 * 18) / 4
    for k in range(4):
        x = pg.m + k * (cw4 + 18)
        pg.box(x, y + 100, cw4, 100, WF_BG)
        pg.add(T(x + 14, y + 130, "Example brand %d" % (k + 1), 13, WF_INK, 700))
        pg.add(T(x + 14, y + 150, "its archetype", 12, WF_MID))
        pg.lines(x + 14, y + 166, cw4 - 28, 2)
    pg.add(T(pg.m, y + 232, "See all 12 archetypes", 13, WF_INK, 400, SANS, extra='text-decoration="underline"'))
    y += 262
    pg.rule(y)
    pg.label(y + 30, "6 Why now")
    pg.box(pg.m, y + 46, pg.w - 2 * pg.m, 150, WF_FILL)
    pg.h(pg.m + 30, y + 92, "AI writes more brand copy every day, and it drifts.", 24)
    pg.button(pg.m + 30, y + 118, "Try JungAI", True)
    pg.note(pg.m + 28, y + 118, 1)
    pg.add(T(pg.m + 30, y + 182, "Credit: Margaret Mark and Carol Pearson, The Hero and the Outlaw (2001)", 11.5, WF_MID))
    pg.y = y + 230
    pg.footer()
    pg.done("wireframes/whats-an-archetype.svg", CREDIT)


def wf_twelve():
    pg = Page("Jung AI wireframe: The 12 Archetypes")
    pg.nav("Archetypes")
    y = pg.y + 30
    pg.label(y, "1 Intro")
    pg.h(pg.m, y + 56, "The 12 Archetypes", 34)
    pg.lines(pg.m, y + 80, 560, 2)
    pg.box(660, y + 30, 480, 44, "none", True)
    pg.add(T(676, y + 57, "[Add one line on the Jung, Mark and Pearson lineage]", 12, WF_MID))
    y += 130
    pg.rule(y)
    pg.label(y + 30, "2 Filter and cards")
    pg.add(T(pg.m, y + 66, "Group by motivation:", 13, WF_INK, 700))
    x = pg.m + 150
    for k, s in enumerate(["All", "Independence", "Mastery", "Belonging", "Stability"]):
        w = len(s) * 7.4 + 28
        pg.add('<rect x="%.1f" y="%.1f" width="%.1f" height="30" rx="15" fill="%s" stroke="%s" stroke-width="1.5"/>' % (
            x, y + 46, w, WF_INK if k == 0 else WF_BG, WF_INK))
        pg.add(T(x + w / 2, y + 66, s, 12.5, WF_BG if k == 0 else WF_INK, 700, SANS, "middle"))
        x += w + 10
    pg.note(pg.m + 142, y + 46, 5)
    gh = grid12(pg, y + 100, MOTIVE, card_h=100, wrap_n=30, note_k=4)
    y = y + 100 + gh + 40
    pg.rule(y)
    pg.label(y + 30, "3 The three labels")
    pg.h(pg.m, y + 70, "Single, Mixed or Confused", 26)
    cw = (pg.w - 2 * pg.m - 2 * 24) / 3
    for k, (s, d) in enumerate([("Single", "One archetype clearly leads."), ("Mixed", "Two archetypes share the lead."),
                                ("Confused", "No archetype leads.")]):
        x = pg.m + k * (cw + 24)
        pg.box(x, y + 100, cw, 96, WF_BG)
        pg.add(T(x + 20, y + 134, s, 17, WF_INK, 700, SERIF))
        pg.add(T(x + 20, y + 160, d, 12.5, WF_MID))
    pg.button(pg.m, y + 220, "Find yours", True)
    pg.note(pg.m - 2, y + 220, 2)
    pg.y = y + 290
    pg.footer()
    pg.done("wireframes/the-12-archetypes.svg", CREDIT)


def wf_maya():
    pg = Page("Jung AI wireframe: Maya's Story")
    pg.nav("Maya's Story")
    y = pg.y + 30
    pg.label(y, "Long-form page: the customer journey")
    pg.h(pg.m, y + 60, "Maya's Story", 36)
    pg.p(pg.m, y + 92, "The Brand Whisperer's Quest. The birth of JungAI, a hero's journey.", 80, 15)
    y += 130
    stages = [("The ordinary world", "A brand consultant watches clients struggle with AI-written content."),
              ("The call to adventure", "A sentiment dashboard is all green, and everything sounds wrong."),
              ("Crossing the threshold", "She builds a tool that scores copy against all 12 archetypes."),
              ("The ordeal", "A team's content reads as Confused. They work back to the archetype they meant."),
              ("The reward", "Teams begin running a personality check before content goes live."),
              ("The return", "Maya explains what changed: it measures who the copy sounds like.")]
    for k, (s, d) in enumerate(stages):
        pg.rule(y)
        col = 300
        pg.add(T(pg.m, y + 44, "%d" % (k + 1), 30, WF_LINE, 700, SERIF))
        pg.add(T(pg.m + 44, y + 42, s, 19, WF_INK, 700, SERIF))
        pg.p(pg.m + col, y + 38, d, 82, 13.5, WF_INK)
        pg.lines(pg.m + col, y + 66, 640, 4)
        if k in (1, 3):
            pg.image(pg.m + col + 660, y + 20, 120, 100, "[Image: assumed]")
        y += 140
    pg.rule(y)
    pg.box(pg.m, y + 30, pg.w - 2 * pg.m, 90, "none", True)
    pg.add(T(pg.m + 30, y + 82, "[Closing call to action: assumed here, not in the description]", 14, WF_MID))
    pg.button(pg.w - pg.m - 160, y + 56, "Try JungAI", True, 130)
    pg.note(pg.w - pg.m - 162, y + 56, 1)
    pg.y = y + 150
    pg.footer()
    pg.done("wireframes/mayas-story.svg",
            CREDIT + " Stage text is shortened from docs/customer-story.md; the story is illustrative. The description says only 'long-form page', so the row layout is this drawing's reading.")


def wf_how():
    pg = Page("Jung AI wireframe: How It Works")
    pg.nav("How It Works")
    y = pg.y + 30
    pg.label(y, "1 Four steps")
    pg.h(pg.m, y + 56, "From copy to archetype", 34)
    cw = (pg.w - 2 * pg.m - 3 * 18) / 4
    steps = [("You paste copy", ""),
             ("It's scored against all 12", "A language model compares your copy with reference data for each archetype. The reference data is the product; the model can change."),
             ("You get the top two", ""), ("You compare it to your intent", "")]
    for k, (s, d) in enumerate(steps):
        x = pg.m + k * (cw + 18)
        pg.box(x, y + 84, cw, 190, WF_BG)
        pg.add(T(x + 16, y + 116, "Step %d" % (k + 1), 11.5, WF_MID, 700))
        hh = pg.p(x + 16, y + 140, s, 24, 15, WF_INK, "start", 700)
        if d:
            pg.p(x + 16, y + 146 + hh, d, 36, 11, WF_MID)
        else:
            pg.lines(x + 16, y + 150 + hh, cw - 32, 3)
    y += 310
    pg.rule(y)
    pg.label(y + 30, "2 What it is, what it isn't")
    cw2 = (pg.w - 2 * pg.m - 24) / 2
    pg.box(pg.m, y + 46, cw2, 170, WF_BG)
    pg.add(T(pg.m + 20, y + 80, "What JungAI is", 18, WF_INK, 700, SERIF))
    pg.p(pg.m + 20, y + 108, "An archetype detector for brand copy. It tells you who your copy sounds like, human or AI.", 62, 13)
    x = pg.m + cw2 + 24
    pg.box(x, y + 46, cw2, 170, WF_BG)
    pg.add(T(x + 20, y + 80, "What it isn't", 18, WF_INK, 700, SERIF))
    pg.p(x + 20, y + 108, "Not a sentiment tool, not a style checker and not a copy rewriter. Archetypes are interpretive, "
                          "so treat a result as evidence, not a verdict.", 62, 13)
    y += 250
    pg.rule(y)
    pg.label(y + 30, "3 Your copy")
    pg.h(pg.m, y + 70, "What happens to your copy", 26)
    pg.box(pg.m, y + 90, pg.w - 2 * pg.m, 60, "none", True)
    pg.add(T(pg.m + 20, y + 126, "[Privacy: is pasted text saved? Decide with developer help before launch.]", 13, WF_MID))
    y += 190
    pg.rule(y)
    pg.label(y + 30, "4 Questions")
    pg.h(pg.m, y + 70, "Questions", 26)
    qs = ["What do Single, Mixed and Confused mean?", "How much copy do I need?", "How accurate is it?", "Who made JungAI?"]
    for k, q in enumerate(qs):
        yy = y + 92 + k * 52
        pg.box(pg.m, yy, pg.w - 2 * pg.m, 42, WF_BG)
        pg.add(T(pg.m + 18, yy + 27, q, 14, WF_INK, 700))
        pg.add(T(pg.w - pg.m - 26, yy + 28, "+", 18, WF_INK, 400, SANS, "middle"))
    pg.note(pg.w - pg.m - 4, y + 92, 6)
    pg.y = y + 92 + 4 * 52 + 30
    pg.footer()
    pg.done("wireframes/how-it-works.svg", CREDIT)


def wf_home_mobile():
    pg = Page("Jung AI wireframe: Home at phone width (proposal)", w=375, margin=20)
    m, W = 20, 375
    pg.box(0, 0, W, 56, WF_BG)
    pg.add('<g transform="translate(%d,12) scale(0.27)">%s</g>' % (m, wheel_mark(ink=WF_INK, top=WF_INK, second=WF_INK)))
    pg.add(T(m + 40, 34, "JungAI", 15, WF_INK, 700, SERIF))
    for k in range(3):
        pg.add('<rect x="%d" y="%d" width="22" height="2.5" fill="%s"/>' % (W - m - 22, 20 + k * 7, WF_INK))
    pg.note(W - m - 34, 28, 8)
    y = 56 + 26
    hh = pg.h(m, y + 30, "Know who your brand sounds like.", 30, 18)
    y += 30 + hh
    hh = pg.p(m, y + 6, "A fast, objective way to see whether your copy, human or AI, expresses the archetype you've chosen.", 44, 14)
    y += hh + 22
    for k, (s, prim) in enumerate([("Try JungAI", True), ("Find your archetype", False), ("Explore the archetypes", False)]):
        pg.button(m, y + k * 48, s, prim, W - 2 * m)
    pg.note(m, y, 1)
    pg.note(m, y + 48, 2)
    y += 3 * 48 + 14
    pg.image(m, y, W - 2 * m, 190, "Video: What is an archetype? 1:30. Captions on, no autoplay.")
    pg.note(W - m, y, 3)
    pg.add(T(m, y + 212, "Read the transcript", 12.5, WF_INK, 400, SANS, extra='text-decoration="underline"'))
    y += 240
    pg.rule(y)
    hh = pg.h(m, y + 44, "Three steps to a clearer brand voice.", 21, 28)
    y += 44 + hh
    for k, s in enumerate(["Paste your copy", "See your top two archetypes", "Check it against your intent"]):
        pg.box(m, y, W - 2 * m, 62, WF_BG)
        pg.add('<circle cx="%d" cy="%.1f" r="14" fill="none" stroke="%s" stroke-width="1.5"/>' % (m + 28, y + 31, WF_INK))
        pg.add(T(m + 28, y + 36, str(k + 1), 13, WF_INK, 700, SANS, "middle"))
        pg.add(T(m + 54, y + 36, s, 14, WF_INK, 700))
        y += 72
    y += 10
    pg.rule(y)
    hh = pg.h(m, y + 44, "Twelve archetypes. Which lead in your copy?", 21, 26)
    y += 44 + hh
    cw = (W - 2 * m - 12) / 2
    for i, n in enumerate(N12):
        x = m + (i % 2) * (cw + 12)
        yy = y + (i // 2) * 86
        pg.box(x, yy, cw, 76, WF_BG)
        pg.add(T(x + 10, yy + 24, n, 14, WF_INK, 700, SERIF))
        pg.p(x + 10, yy + 43, MOTTO[n], 23, 10.5)
    pg.note(m + cw, y, 4)
    y += 6 * 86 + 14
    pg.box(0, y, W, 170, WF_FILL)
    pg.add(T(m, y + 34, "JungAI", 15, WF_INK, 700, SERIF))
    pg.add(T(m, y + 54, "Archetype detection for brand copy", 12, WF_MID))
    for k, col in enumerate(["Explore", "Tool", "About"]):
        pg.add(T(m + k * 112, y + 86, col, 12.5, WF_INK, 700))
        pg.lines(m + k * 112, y + 100, 70, 3, 14)
    pg.y = y + 170
    pg.done("wireframes/home-mobile.svg", "Proposal drawn for this assignment. Not in Nina's Figma file.")
    # the caption is long for 375 px; nothing else to fix


def build_wireframes():
    wf_home(); wf_what(); wf_twelve(); wf_maya(); wf_how(); wf_home_mobile()


# ---------------------------------------------------------------- run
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
    bad = contrast_report()
    build_logos(); build_viz(); build_moodboard(); build_wireframes()
    ok = validate()
    print("Recommended pairs failing AA:", bad or "none")
    print("All SVGs parse as XML:", ok)
