"""Builds every SVG and both contrast reports for Assignment 11 (Jung AI, Make It Yours).

Run:  python3 build.py
Writes: audit/*.svg, directions/*.svg, directions/contrast.md, revised/*.svg,
        revised/contrast-report.md, rollout/*.svg
Then parses every SVG in this folder as XML and prints the result.

The scores drawn on every result card are REAL output: run s50-lonely-planet-rep2 from
../04-scale-and-intelligence/outputs/handoffs/. They are read from that file when it is present and
fall back to the copy typed below (the same numbers) when it is not. They are not calibrated.
"""
import glob
import json
import math
import os
import xml.dom.minidom
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
N12 = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester",
       "Caregiver", "Creator", "Ruler"]
CODE = dict(zip(N12, ["In", "Ev", "He", "Re", "Ex", "Sa", "Ma", "Lo", "Je", "Ca", "Cr", "Ru"]))
SAGE, CARE = N12.index("Sage"), N12.index("Caregiver")

# ---------------------------------------------------------------- the real run
RUN_ID = "s50-lonely-planet-rep2"
SCORES = {"Innocent": 12, "Everyman": 42, "Hero": 5, "Rebel": 2, "Explorer": 68, "Sage": 62,
          "Magician": 30, "Lover": 18, "Jester": 6, "Caregiver": 10, "Creator": 8, "Ruler": 8}
WORDS = 44
# evidence phrases: archetype, first word (0-based), length in words. Counted from the run's copy.
NOTES = [("Explorer", 2, 9), ("Everyman", 18, 6), ("Sage", 33, 9), ("Magician", 26, 7)]
_src = os.path.join(HERE, "..", "04-scale-and-intelligence", "outputs", "handoffs", RUN_ID + ".json")
if os.path.exists(_src):
    _d = json.load(open(_src))
    SCORES = _d["scorer"]["scores"]
    _w = _d["input"]["copy"].split()
    WORDS = len(_w)
    NOTES = []
    for e in _d["extractor"]["evidence"]:
        pw = e["phrase"].split()
        for i in range(len(_w)):
            if [w.strip(".,?!") for w in _w[i:i + len(pw)]] == [w.strip(".,?!") for w in pw]:
                NOTES.append((e["archetype"], i, len(pw)))
                break
TOP, SECOND = sorted(SCORES, key=SCORES.get, reverse=True)[:2]
LABEL = "Mixed"
REAL = f"Real output, run {RUN_ID} (Assignment 4). Not calibrated."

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
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# ---------------------------------------------------------------- palettes
A8 = {"Ink": "#1C1C1C", "Paper": "#FAF7F2", "Deep Red": "#8C1D18", "Ink Blue": "#1F4E79",
      "Stone": "#5F5A54", "Graphite": "#8A877F", "Rule": "#D9D6CF", "White": "#FFFFFF"}

D1 = {"Ink": "#1B1B1B", "Galley": "#F4F2EC", "Proof Red": "#B0241C", "Margin Blue": "#1D5A72",
      "Non-photo Blue": "#A4DDED", "Pencil": "#5A5A58", "White": "#FFFFFF"}
D2 = {"Obsidian": "#1B1B1B", "Bone": "#F1ECE2", "Vermilion": "#E8654F", "Warm Clay": "#A89068",
      "Staff": "#8C8F92", "Stave Line": "#3A3A3A"}
D3 = {"Obsidian": "#1B1B1B", "White": "#FFFFFF", "Blood Red": "#7A0000", "Warm Clay": "#A89068",
      "Walnut": "#5C4520", "Dim Gray": "#4A4D4F", "Mist": "#797C7F", "Clay Wash": "#F3EDE2",
      "Rule": "#D8D0C2"}

# fg, bg, use, kind: text 4.5 | graphic 3.0 | avoid (listed as a warning) | pair (two marks side by side)
PAIRS = {
    "Direction 1: Proof marks": (D1, [
        ("Ink", "Galley", "Body text on the page", "text"),
        ("Ink", "White", "Body text on a card", "text"),
        ("Pencil", "Galley", "Captions", "text"),
        ("Pencil", "White", "Captions on a card", "text"),
        ("Proof Red", "Galley", "1st archetype label, marks", "text"),
        ("Proof Red", "White", "1st archetype label on a card", "text"),
        ("Margin Blue", "Galley", "2nd archetype label, links", "text"),
        ("Margin Blue", "White", "2nd archetype label on a card", "text"),
        ("Ink", "Non-photo Blue", "Text on a highlight", "text"),
        ("White", "Proof Red", "Button label", "text"),
        ("Non-photo Blue", "White", "Highlight as the only signal (do not)", "avoid"),
    ]),
    "Direction 2: The score": (D2, [
        ("Bone", "Obsidian", "Body text on the dark page", "text"),
        ("Vermilion", "Obsidian", "1st archetype label and note", "text"),
        ("Warm Clay", "Obsidian", "2nd archetype label and note", "text"),
        ("Staff", "Obsidian", "Row labels, captions", "text"),
        ("Obsidian", "Bone", "Text on a light panel", "text"),
        ("Obsidian", "Vermilion", "Button label", "text"),
        ("Stave Line", "Obsidian", "Stave lines as anything that must be read (do not)", "avoid"),
        ("Vermilion", "Warm Clay", "1st and 2nd notes side by side", "pair"),
    ]),
    "Direction 3: Twelve cells": (D3, [
        ("Obsidian", "White", "Body text on the page", "text"),
        ("Obsidian", "Clay Wash", "Body text on a card", "text"),
        ("Dim Gray", "White", "Captions", "text"),
        ("Dim Gray", "Clay Wash", "Captions on a card", "text"),
        ("Blood Red", "White", "1st archetype label", "text"),
        ("Blood Red", "Clay Wash", "1st archetype label on a card", "text"),
        ("Walnut", "White", "2nd archetype label", "text"),
        ("Walnut", "Clay Wash", "2nd archetype label on a card", "text"),
        ("White", "Blood Red", "Primary button label", "text"),
        ("White", "Obsidian", "Reversed text", "text"),
        ("Warm Clay", "Obsidian", "Clay text on a dark panel", "text"),
        ("Warm Clay", "White", "2nd archetype fill (shape)", "graphic"),
        ("Mist", "White", "Fill for the other ten (shape)", "graphic"),
        ("Mist", "Clay Wash", "Fill for the other ten on a card (shape)", "graphic"),
        ("Warm Clay", "White", "Clay as TEXT on White (do not: use Walnut)", "avoid"),
        ("Mist", "White", "Mist as TEXT (do not: use Dim Gray)", "avoid"),
        ("Blood Red", "Obsidian", "Red on Obsidian (do not: on dark the 1st cell is White)", "avoid"),
        ("Rule", "White", "Rule as anything that must be read (do not)", "avoid"),
        ("Blood Red", "Warm Clay", "1st and 2nd fills side by side", "pair"),
    ]),
}
NEED = {"text": 4.5, "graphic": 3.0}


def verdict(kind, r):
    if kind in NEED:
        return ("Pass" if r >= NEED[kind] else "FAIL") + (" AA" if kind == "text" else " for shapes (3 : 1)")
    if kind == "avoid":
        return "Not allowed"
    return "Same-lightness check" if r < 1.5 else "Differ in lightness too"


def contrast_tables(names):
    out, lows = [], {}
    for name in names:
        pal, pairs = PAIRS[name]
        out += [f"## {name}", "", "| Foreground | Background | Use | Ratio | Result |", "|---|---|---|---|---|"]
        low = None
        for fg, bg, use, kind in pairs:
            r = contrast(pal[fg], pal[bg])
            out.append(f"| {fg} `{pal[fg]}` | {bg} `{pal[bg]}` | {use} | {r:.2f} : 1 | {verdict(kind, r)} |")
            if kind == "text" and (low is None or r < low[0]):
                low = (r, fg, bg)
            assert kind not in NEED or r >= NEED[kind], (name, fg, bg, r)
        lows[name] = low
        out += ["", f"Lowest text pair: **{low[1]} on {low[2]}, {low[0]:.2f} : 1**.", ""]
    return out, lows


HEAD = ["Computed by `build.py` with the WCAG 2 relative-luminance formula:",
        "`L = 0.2126 R + 0.7152 G + 0.0722 B` on linearized sRGB, ratio `(L1 + 0.05) / (L2 + 0.05)`.",
        "AA needs 4.5 : 1 for normal text and 3 : 1 for shapes that carry meaning.",
        "WebAIM's checker was not opened; the formula is the same one it uses.", ""]

# ---------------------------------------------------------------- svg helpers
F_SERIF8 = "Source Serif 4, Georgia, serif"
F_INTER = "Inter, Helvetica, Arial, sans-serif"
F_OSW = "Oswald, 'Arial Narrow', sans-serif"
F_MONO = "JetBrains Mono, Menlo, monospace"
F_PTS = "PT Serif, Georgia, serif"
F_PTM = "PT Mono, Menlo, monospace"
F_MONT = "Montserrat, Helvetica, Arial, sans-serif"
F_GAR = "EB Garamond, Georgia, serif"


def T(x, y, s, font, size, fill, weight=400, anchor="start", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>')


def R(x, y, w, h, fill="none", stroke="none", sw=0, extra=""):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def L(x1, y1, x2, y2, stroke, sw, extra=""):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
            f'stroke-width="{sw}" {extra}/>')


def lines(x, y, rows, font, size, fill, lh=1.45, weight=400, anchor="start"):
    return "".join(T(x, y + i * size * lh, r, font, size, fill, weight, anchor) for i, r in enumerate(rows))


def svg(w, h, body, title, bg=None):
    back = R(0, 0, w, h, bg) if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{back}{body}</svg>\n')


WRITTEN = []


def save(rel, text):
    p = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(text)
    WRITTEN.append(rel)


def swatches(x, y, pal, names, font, text_fill, sw=64, gap=10, cols=4, rule="#999999", label_font=None):
    out = []
    for i, n in enumerate(names):
        cx = x + (i % cols) * (sw + gap + 54)
        cy = y + (i // cols) * (sw + 46)
        out.append(R(cx, cy, sw, sw, pal[n], rule, 1))
        out.append(T(cx, cy + sw + 16, n, font, 12, text_fill, 600))
        out.append(T(cx, cy + sw + 31, pal[n], label_font or font, 11, text_fill))
    return "".join(out)


# ---------------------------------------------------------------- marks
def wheel_mark(cx, cy, r, ink, red, blue):
    """The Assignment 8 mark, redrawn: twelve spokes, Sage and Caregiver long."""
    out = []
    for i in range(12):
        a = math.radians(i * 30 - 90)
        r2 = r if i in (SAGE, CARE) else r * 0.66
        col = red if i == SAGE else blue if i == CARE else ink
        out.append(f'<line x1="{cx + math.cos(a) * r * 0.27:.2f}" y1="{cy + math.sin(a) * r * 0.27:.2f}" '
                   f'x2="{cx + math.cos(a) * r2:.2f}" y2="{cy + math.sin(a) * r2:.2f}" stroke="{col}" '
                   f'stroke-width="{r * 0.115:.2f}" stroke-linecap="round"/>')
    return "".join(out)


def grid_geom(w):
    g = w * 0.07
    c = (w - 3 * g) / 4
    return g, c, 3 * c + 2 * g


def grid_mark(x, y, w, line, first, second, first_i=SAGE, second_i=CARE):
    """Twelve cells, four across and three down, in the fixed order. The 1st archetype's cell is
    solid. The 2nd's holds a smaller solid square. The other ten are outlines. Reads in one color."""
    g, c, _ = grid_geom(w)
    s = c * 0.17
    out = []
    if w <= 28:  # small-size drawing: no outlines. Ten smaller squares, the 1st a full cell, the 2nd between the two.
        for i in range(12):
            cx, cy = x + (i % 4) * (c + g), y + (i // 4) * (c + g)
            k = 0 if i == first_i else c * 0.08 if i == second_i else c * 0.2
            out.append(R(cx + k, cy + k, c - 2 * k, c - 2 * k, first if i == first_i else second if i == second_i else line))
        return "".join(out)
    for i in range(12):
        cx, cy = x + (i % 4) * (c + g), y + (i // 4) * (c + g)
        if i == first_i:
            out.append(R(cx, cy, c, c, first))
        else:
            out.append(R(cx + s / 2, cy + s / 2, c - s, c - s, "none", line, f"{s:.2f}"))
            if i == second_i:
                k = c * 0.3
                out.append(R(cx + k, cy + k, c - 2 * k, c - 2 * k, second))
    return "".join(out)


def proof_mark(x, y, w, ink, red, blue):
    """Direction 1: two lines of copy, one phrase underlined solid, one dashed."""
    u = w / 10
    return (R(x, y + u * 1.6, w, u * 1.5, ink) + L(x, y + u * 4.3, x + w * 0.62, y + u * 4.3, red, u * 0.9)
            + R(x, y + u * 6.2, w * 0.8, u * 1.5, ink)
            + L(x + w * 0.2, y + u * 8.9, x + w * 0.8, y + u * 8.9, blue, u * 0.9,
                f'stroke-dasharray="{u * 1.3:.1f} {u * 0.8:.1f}"'))


def score_mark(x, y, w, line, first, second):
    """Direction 2: a register of twelve pitches, one long note and one shorter, broken one."""
    u = w / 12
    out = [L(x + u * 0.5, y, x + u * 0.5, y + w, line, u * 0.35)]
    for i in range(12):
        yy = y + (i + 0.5) * u
        out.append(L(x + u * 0.5, yy, x + u * 1.8, yy, line, u * 0.3))
    ys, yc = y + (11 - SAGE + 0.5) * u, y + (11 - CARE + 0.5) * u
    out.append(L(x + u * 3, ys, x + w, ys, first, u * 1.5))
    out.append(L(x + u * 5, yc, x + w * 0.86, yc, second, u * 1.5, f'stroke-dasharray="{u * 1.6:.1f} {u * 0.7:.1f}"'))
    return "".join(out)


# ---------------------------------------------------------------- result drawings
def tile_chart(x, y, w, pal, first_fill, second_fill, other_fill, text, sub, first_text, second_text,
               ground, rule, gap=8, small=False, cap=None, aspect=0.62):
    """The whole blend as twelve cells in the fixed order. A name and a number say which archetype
    and how much. The fill rises with the score. Color marks only 1st and 2nd; 2nd also has a
    dashed cap and both carry a written tag."""
    cap = cap or text
    cw = (w - 3 * gap) / 4
    ch = cw * aspect
    hh = ch * 0.34
    out = []
    for i, n in enumerate(N12):
        cx, cy = x + (i % 4) * (cw + gap), y + (i // 4) * (ch + gap)
        s = SCORES[n]
        is1, is2 = n == TOP, n == SECOND
        out.append(R(cx, cy, cw, ch, ground, rule, 1))
        fs = max(10, cw * (0.14 if small else 0.105 if cw > 140 else 0.092))
        name = CODE[n] if small else n.upper()
        tag = " · 1ST" if is1 else " · 2ND" if is2 else ""
        out.append(T(cx + cw * 0.06, cy + hh * 0.72, name + ("" if small else tag), F_OSW, fs,
                     first_text if is1 else second_text if is2 else text, 600 if (is1 or is2) else 500,
                     extra='letter-spacing="0.6"'))
        out.append(T(cx + cw * 0.94, cy + hh * 0.72, s, F_MONO, fs * 0.95, text, 700 if (is1 or is2) else 400, "end"))
        wy, wh = cy + hh, ch - hh
        fh = wh * s / 100.0
        out.append(L(cx, wy, cx + cw, wy, rule, 1))
        out.append(R(cx, wy + wh - fh, cw, fh, first_fill if is1 else second_fill if is2 else other_fill))
        if is1:
            out.append(L(cx, wy + wh - fh, cx + cw, wy + wh - fh, cap, 3))
        if is2:
            out.append(L(cx, wy + wh - fh, cx + cw, wy + wh - fh, cap, 3, 'stroke-dasharray="9 6"'))
    return "".join(out), 3 * ch + 2 * gap


def radar(cx, cy, r, ink, red, blue, rule, stone, font):
    """The Assignment 8 result drawing, with the same real scores."""
    out = []
    for ring in (0.33, 0.66, 1.0):
        pts = " ".join(f"{cx + math.cos(math.radians(i * 30 - 90)) * r * ring:.1f},"
                       f"{cy + math.sin(math.radians(i * 30 - 90)) * r * ring:.1f}" for i in range(12))
        out.append(f'<polygon points="{pts}" fill="none" stroke="{rule}" stroke-width="1"/>')
    pts = []
    for i, n in enumerate(N12):
        a = math.radians(i * 30 - 90)
        out.append(L(cx, cy, cx + math.cos(a) * r, cy + math.sin(a) * r, rule, 1))
        pts.append(f"{cx + math.cos(a) * r * SCORES[n] / 100:.1f},{cy + math.sin(a) * r * SCORES[n] / 100:.1f}")
        lx, ly = cx + math.cos(a) * (r + 16), cy + math.sin(a) * (r + 16) + 4
        anchor = "middle" if abs(math.cos(a)) < 0.3 else "start" if math.cos(a) > 0 else "end"
        col = red if n == TOP else blue if n == SECOND else stone
        lab = n + (" (1st)" if n == TOP else " (2nd)" if n == SECOND else "")
        out.append(T(lx, ly, lab, font, 11, col, 700 if n in (TOP, SECOND) else 400, anchor))
    out.append(f'<polygon points="{" ".join(pts)}" fill="{rule}" fill-opacity="0.6" stroke="{ink}" stroke-width="2"/>')
    for n, col, dash in ((TOP, red, ""), (SECOND, blue, 'stroke-dasharray="7 5"')):
        a = math.radians(N12.index(n) * 30 - 90)
        out.append(L(cx, cy, cx + math.cos(a) * r * SCORES[n] / 100, cy + math.sin(a) * r * SCORES[n] / 100, col, 3, dash))
    return "".join(out)


# ---------------------------------------------------------------- audit
SITES = [  # name, ground, headline color, button fill, headline face, body face — read off each page 30 Nov 2026
    ("Jung AI (Assignment 8)", "#FAF7F2", "#1C1C1C", "#8C1D18", "Source Serif 4 (serif)", "Inter"),
    ("Markup AI", "#F8F8F2", "#333332", "#EF4540", "Martina Plantijn (serif)", "National 2"),
    ("Jasper", "#CFE5FB", "#00063D", "#00063D", "Feature (serif)", "ABC ROM"),
    ("Writer", "#0A0A0A", "#FFFFFF", "#5551FF", "Poppins", "Poppins"),
    ("Branding5", "#FFFFFF", "#0A0A0A", "#0A0A0A", "Mona Sans", "Mona Sans"),
    ("Storywell (PMAI)", "#FFFFFF", "#FFFFFF", "#0275D8", "Georgia (serif)", "Calibri"),
    ("Crystal", "#0B1219", "#FFFFFF", "#3B82F6", "Plus Jakarta Sans", "Plus Jakarta Sans"),
    ("16Personalities", "#F0F6F9", "#343C4B", "#88619A", "Red Hat Display", "Inter"),
    ("Humanitarians AI (parent)", "#FFFFFF", "#1C1C1C", "#7A0000", "Inter", "Inter"),
]
# which of (ground, headline, button) were judged from the screenshot, not computed
EYE = {"Jasper": (0,), "Writer": (0,), "Crystal": (2,), "16Personalities": (0, 2)}


def audit_category():
    w, rowh = 1200, 62
    h = 150 + rowh * len(SITES) + 70
    b = [T(40, 56, "Category test: what the home pages look like", F_INTER, 26, "#1B1B1B", 700),
         T(40, 84, "Top of each home page, opened 30 November 2026 at 800 px wide. Colors and typefaces read from the page's computed styles.",
           F_INTER, 13, "#4A4D4F"),
         T(40, 124, "SITE", F_INTER, 11, "#4A4D4F", 700), T(330, 124, "GROUND · HEADLINE · BUTTON", F_INTER, 11, "#4A4D4F", 700),
         T(640, 124, "HEADLINE FACE", F_INTER, 11, "#4A4D4F", 700), T(900, 124, "BODY FACE", F_INTER, 11, "#4A4D4F", 700),
         L(40, 134, w - 40, 134, "#1B1B1B", 2)]
    for i, (n, g, hd, bt, hf, bf) in enumerate(SITES):
        y = 150 + i * rowh
        if i == 0:
            b.append(R(40, y - 6, w - 80, rowh - 6, "#F3EDE2"))
        b.append(T(52, y + 30, n, F_INTER, 15, "#1B1B1B", 700 if i in (0, len(SITES) - 1) else 400))
        for k, c in enumerate((g, hd, bt)):
            b.append(R(330 + k * 96, y + 2, 84, 26, c, "#797C7F", 1))
            b.append(T(330 + k * 96, y + 44, c + ("*" if k in EYE.get(n, ()) else ""), F_MONO, 10, "#4A4D4F"))
        b.append(T(640, y + 30, hf, F_INTER, 14, "#1B1B1B", 700 if "serif" in hf else 400))
        b.append(T(900, y + 30, bf, F_INTER, 14, "#1B1B1B", 700 if bf == "Inter" else 400))
        b.append(L(40, y + rowh - 8, w - 40, y + rowh - 8, "#D8D0C2", 1))
    y = 150 + rowh * len(SITES) + 14
    b.append(T(40, y, "Bold = a choice Jung AI's Assignment 8 identity shares. * = judged by eye from the screenshot (gradient, photo or illustration behind it).",
               F_INTER, 12, "#4A4D4F"))
    b.append(T(40, y + 20, "Storywell: the white headline sits on a photograph, and the only filled button at the top of the page was the cookie notice's.",
               F_INTER, 12, "#4A4D4F"))
    y += 20
    b.append(T(40, y + 20, "Closest match: Markup AI. Off-white ground, a serif headline, one red. A direct competitor already wears the Assignment 8 scheme.",
               F_INTER, 12, "#1B1B1B", 700))
    save("audit/category-test.svg", svg(w, h, "".join(b), "Category test: nine home pages compared", "#FFFFFF"))


def audit_spinner():
    w, h = 1200, 330
    b = [T(40, 54, "Cover test: the mark alone, at the sizes it is really seen", F_INTER, 24, A8["Ink"], 700),
         T(40, 80, "The Assignment 8 wheel with its name hidden. Sizes in px.", F_INTER, 13, A8["Stone"])]
    x = 80
    for s in (160, 96, 48, 32, 16):
        b.append(wheel_mark(x + s / 2, 190, s / 2, A8["Ink"], A8["Deep Red"], A8["Ink Blue"]))
        b.append(T(x + s / 2, 300, s, F_MONO, 12, A8["Stone"], 400, "middle"))
        x += s + 70
    bx = x + 20
    b.append(R(bx, 110, w - bx - 40, 180, "#FFFFFF", A8["Rule"], 1))
    b.append(lines(bx + 20, 142, ["What it reads as, looking at the render:",
                                  "160: a burst of strokes, two of them long.",
                                  "48 and under: twelve even strokes with round ends.",
                                  "That is the shape of a loading indicator.",
                                  "16: the two long spokes are 2 px longer. The claim is gone.",
                                  "Not tested with people. This is one reader's eye."],
                   F_INTER, 13, A8["Ink"], 1.7))
    save("audit/cover-test-wheel-sizes.svg", svg(w, h, "".join(b), "Cover test: the wheel mark at five sizes", A8["Paper"]))


# ---------------------------------------------------------------- direction sheets
def sheet_frame(w, h, n, name, idea, pal_bg, text, sub, font_h, font_b, weight=700):
    b = [T(48, 62, f"DIRECTION {n}", font_b, 13, sub, 700, extra='letter-spacing="2"'),
         T(48, 104, name, font_h, 38, text, weight)]
    b.append(lines(48, 134, idea, font_b, 14, sub, 1.5))
    return b


def direction_1():
    w, h, p = 1500, 860, D1
    b = sheet_frame(w, h, 1, "Proof marks", ["Borrowed from copy editing: the marks an editor leaves on a proof.",
                                             "A solid underline is the 1st archetype. A dashed one is the 2nd."],
                    p["Galley"], p["Ink"], p["Pencil"], F_PTS, F_PTM)
    # mark
    b.append(T(48, 214, "MARK", F_PTM, 12, p["Pencil"], 700, extra='letter-spacing="2"'))
    b.append(proof_mark(48, 232, 170, p["Ink"], p["Proof Red"], p["Margin Blue"]))
    x = 260
    for s in (64, 32, 16):
        b.append(proof_mark(x, 232 + (170 - s), s, p["Ink"], p["Proof Red"], p["Margin Blue"]))
        b.append(T(x, 422, s, F_PTM, 11, p["Pencil"]))
        x += s + 28
    b.append(proof_mark(48, 462, 44, p["Ink"], p["Proof Red"], p["Margin Blue"]))
    b.append(T(108, 496, "Jung AI", F_PTS, 36, p["Ink"], 700))
    # palette + type
    b.append(T(48, 566, "PALETTE", F_PTM, 12, p["Pencil"], 700, extra='letter-spacing="2"'))
    b.append(swatches(48, 582, p, ["Ink", "Galley", "Proof Red", "Margin Blue", "Non-photo Blue", "Pencil"], F_PTM,
                      p["Ink"], sw=52, cols=3, gap=6))
    b.append(T(480, 214, "TYPE", F_PTM, 12, p["Pencil"], 700, extra='letter-spacing="2"'))
    b.append(T(480, 262, "PT Serif Bold", F_PTS, 34, p["Ink"], 700))
    b.append(T(480, 296, "Headings and running text. PT Serif Regular.", F_PTS, 17, p["Ink"]))
    b.append(T(480, 336, "PT Mono: tags, scores, A 68 · B 62", F_PTM, 16, p["Ink"]))
    b.append(lines(480, 386, ["Why it is, and is not, true to the brand.",
                              "True: it is the product's own evidence screen. Nina's",
                              "wireframes already tag phrases A and B with two",
                              "underline styles.",
                              "Not true enough: a serif on a pale page with a red",
                              "mark is what Markup AI looks like, and the idea is",
                              "its name. The small mark is a paragraph icon."], F_PTS, 15, p["Ink"], 1.5))
    # applied
    ax, ay, aw, ah = 880, 60, 572, 740
    b.append(R(ax, ay, aw, ah, p["White"], p["Ink"], 1.5))
    b.append(T(ax + 28, ay + 44, "RESULT · MIXED", F_PTM, 13, p["Pencil"], 700, extra='letter-spacing="2"'))
    b.append(T(ax + 28, ay + 92, "Two archetypes share", F_PTS, 30, p["Ink"], 700))
    b.append(T(ax + 28, ay + 128, "the lead.", F_PTS, 30, p["Ink"], 700))
    yy = ay + 178
    for tag, n, col, dash in (("A", TOP, p["Proof Red"], ""), ("B", SECOND, p["Margin Blue"], 'stroke-dasharray="10 6"')):
        b.append(R(ax + 28, yy - 20, 26, 26, "none", col, 2))
        b.append(T(ax + 41, yy - 1, tag, F_PTM, 15, col, 700, "middle"))
        b.append(T(ax + 68, yy, f"{n}", F_PTS, 22, p["Ink"], 700))
        b.append(T(ax + aw - 28, yy, SCORES[n], F_PTM, 22, p["Ink"], 700, "end"))
        b.append(L(ax + 68, yy + 12, ax + 68 + (aw - 140) * SCORES[n] / 100, yy + 12, col, 5, dash))
        yy += 62
    b.append(T(ax + 28, yy + 6, "THE PHRASES BEHIND IT", F_PTM, 12, p["Pencil"], 700, extra='letter-spacing="2"'))
    b.append(R(ax + 28, yy + 22, aw - 56, 138, p["Galley"]))
    b.append(T(ax + 44, yy + 56, "[brand] has", F_PTS, 17, p["Ink"]))
    b.append(T(ax + 150, yy + 56, "helped people explore the world", F_PTS, 17, p["Ink"]))
    b.append(L(ax + 150, yy + 64, ax + 404, yy + 64, p["Proof Red"], 3))
    b.append(T(ax + 412, yy + 50, "A", F_PTM, 12, p["Proof Red"], 700))
    b.append(T(ax + 44, yy + 92, "[ ... the rest of the 44 words, each signal phrase", F_PTS, 15, p["Pencil"]))
    b.append(T(ax + 44, yy + 114, "underlined and tagged in the margin ... ]", F_PTS, 15, p["Pencil"]))
    b.append(L(ax + 44, yy + 138, ax + 250, yy + 138, p["Margin Blue"], 3, 'stroke-dasharray="10 6"'))
    b.append(T(ax + 258, yy + 142, "B  marker: expert knowledge authority", F_PTM, 12, p["Margin Blue"], 700))
    yy += 196
    b.append(T(ax + 28, yy, "THE OTHER TEN", F_PTM, 12, p["Pencil"], 700, extra='letter-spacing="2"'))
    rest = [n for n in N12 if n not in (TOP, SECOND)]
    for i, n in enumerate(rest):
        cx, cy = ax + 28 + (i % 2) * 264, yy + 30 + (i // 2) * 28
        b.append(T(cx, cy, n, F_PTS, 15, p["Ink"]))
        b.append(T(cx + 232, cy, SCORES[n], F_PTM, 14, p["Ink"], 400, "end"))
        b.append(L(cx + 96, cy - 5, cx + 96 + 100 * SCORES[n] / 100, cy - 5, p["Pencil"], 4))
    b.append(T(ax + 28, ay + ah - 22, REAL, F_PTM, 11, p["Pencil"]))
    save("directions/direction-1-proof-marks.svg", svg(w, h, "".join(b), "Direction 1: Proof marks", p["Galley"]))


def direction_2():
    w, h, p = 1500, 860, D2
    b = sheet_frame(w, h, 2, "The score", ["Borrowed from music notation. The key thought is about sound:",
                                           "twelve archetypes as twelve pitches, and copy read as a score."],
                    p["Obsidian"], p["Bone"], p["Staff"], F_MONT, F_MONT, 700)
    b.append(T(48, 214, "MARK", F_MONT, 12, p["Staff"], 700, extra='letter-spacing="2"'))
    b.append(score_mark(48, 232, 170, p["Bone"], p["Vermilion"], p["Warm Clay"]))
    x = 260
    for s in (64, 32, 16):
        b.append(score_mark(x, 232 + (170 - s), s, p["Bone"], p["Vermilion"], p["Warm Clay"]))
        b.append(T(x, 422, s, F_MONT, 11, p["Staff"]))
        x += s + 28
    b.append(score_mark(48, 458, 46, p["Bone"], p["Vermilion"], p["Warm Clay"]))
    b.append(T(112, 496, "Jung AI", F_MONT, 34, p["Bone"], 700))
    b.append(T(48, 566, "PALETTE", F_MONT, 12, p["Staff"], 700, extra='letter-spacing="2"'))
    b.append(swatches(48, 582, p, ["Obsidian", "Bone", "Vermilion", "Warm Clay", "Staff", "Stave Line"], F_MONT,
                      p["Bone"], sw=52, cols=3, gap=6, rule=p["Staff"]))
    b.append(T(480, 214, "TYPE", F_MONT, 12, p["Staff"], 700, extra='letter-spacing="2"'))
    b.append(T(480, 262, "Montserrat Bold", F_MONT, 32, p["Bone"], 700))
    b.append(T(480, 294, "Headings, interface and numbers.", F_MONT, 16, p["Bone"]))
    b.append(T(480, 336, "EB Garamond Italic, for labels,", F_GAR, 24, p["Bone"], 400, extra='font-style="italic"'))
    b.append(T(480, 364, "the way a score marks tempo.", F_GAR, 24, p["Bone"], 400, extra='font-style="italic"'))
    b.append(lines(480, 410, ["Why it is, and is not, true to the brand.",
                              "True: \"who your brand sounds like\" is a claim",
                              "about sound, and the roll below is real evidence:",
                              "where in the copy each archetype speaks.",
                              "Not true enough: it promises an audio product,",
                              "which Jung AI is not. A dark page leans to the",
                              "Magician, the look the brief warns against.",
                              "At 16 px the mark is two bars."], F_MONT, 14, p["Bone"], 1.55))
    # applied: the roll
    ax, ay, aw, ah = 880, 60, 572, 740
    b.append(R(ax, ay, aw, ah, "none", p["Staff"], 1.5))
    b.append(T(ax + 28, ay + 44, "RESULT", F_MONT, 12, p["Staff"], 700, extra='letter-spacing="2"'))
    b.append(T(ax + 28, ay + 88, "Mixed", F_MONT, 34, p["Bone"], 700))
    b.append(T(ax + 150, ay + 88, "two voices, six points apart", F_GAR, 24, p["Bone"], 400, extra='font-style="italic"'))
    gx, gy, gw, rh = ax + 150, ay + 132, aw - 150 - 70, 38
    b.append(T(gx, gy - 10, "word 1", F_MONT, 10, p["Staff"]))
    b.append(T(gx + gw, gy - 10, f"word {WORDS}", F_MONT, 10, p["Staff"], 400, "end"))
    for i, n in enumerate(N12):
        yy = gy + i * rh + rh / 2
        is1, is2 = n == TOP, n == SECOND
        col = p["Vermilion"] if is1 else p["Warm Clay"] if is2 else p["Staff"]
        b.append(L(gx, yy, gx + gw, yy, p["Stave Line"], 1))
        b.append(T(ax + 28, yy + 5, n + (" · 1st" if is1 else " · 2nd" if is2 else ""), F_MONT, 13,
                   col if (is1 or is2) else p["Bone"], 700 if (is1 or is2) else 400))
        b.append(T(ax + aw - 24, yy + 5, SCORES[n], F_MONT, 14, p["Bone"], 700 if (is1 or is2) else 400, "end"))
        for a, start, ln in NOTES:
            if a == n:
                x1, x2 = gx + gw * start / WORDS, gx + gw * (start + ln) / WORDS
                b.append(L(x1, yy, x2, yy, col, 12, 'stroke-dasharray="14 5"' if is2 else ""))
    yb = gy + 12 * rh + 26
    b.append(lines(ax + 28, yb, ["Each bar is one signal phrase, placed where it falls in the",
                                 "copy and on its archetype's line. Four phrases were found.",
                                 "The numbers at right are the twelve scores."], F_MONT, 13, p["Bone"], 1.55))
    b.append(T(ax + 28, ay + ah - 22, REAL, F_MONT, 11, p["Staff"]))
    save("directions/direction-2-the-score.svg", svg(w, h, "".join(b), "Direction 2: The score", p["Obsidian"]))


def direction_3():
    w, h, p = 1500, 860, D3
    b = sheet_frame(w, h, 3, "TWELVE CELLS", ["Twelve fixed cells, four across and three down, in the order of Nina's home-page grid.",
                                              "The mark, the result and the page are one drawing at three sizes."],
                    p["White"], p["Obsidian"], p["Dim Gray"], F_OSW, F_MONO, 600)
    b.append(T(48, 214, "MARK", F_MONO, 12, p["Dim Gray"], 700, extra='letter-spacing="2"'))
    b.append(grid_mark(48, 236, 190, p["Obsidian"], p["Blood Red"], p["Warm Clay"]))
    x = 280
    for s in (64, 32, 16):
        _, _, gh = grid_geom(s)
        b.append(grid_mark(x, 236 + grid_geom(190)[2] - gh, s, p["Obsidian"], p["Blood Red"], p["Warm Clay"]))
        b.append(T(x, 406, s, F_MONO, 11, p["Dim Gray"]))
        x += s + 28
    b.append(grid_mark(48, 452, 62, p["Obsidian"], p["Blood Red"], p["Warm Clay"]))
    b.append(T(128, 496, "JUNG AI", F_OSW, 44, p["Obsidian"], 600, extra='letter-spacing="3"'))
    b.append(T(48, 566, "PALETTE", F_MONO, 12, p["Dim Gray"], 700, extra='letter-spacing="2"'))
    b.append(swatches(48, 582, p, ["Obsidian", "White", "Blood Red", "Warm Clay", "Walnut", "Dim Gray", "Mist", "Clay Wash"],
                      F_MONO, p["Obsidian"], sw=46, cols=4, gap=0, rule=p["Mist"]))
    b.append(T(480, 214, "TYPE", F_MONO, 12, p["Dim Gray"], 700, extra='letter-spacing="2"'))
    b.append(T(480, 266, "OSWALD SEMIBOLD", F_OSW, 38, p["Obsidian"], 600, extra='letter-spacing="1.5"'))
    b.append(T(480, 298, "Names, labels and short headings.", F_OSW, 20, p["Obsidian"], 400))
    b.append(T(480, 340, "JetBrains Mono: 68 62 42 30 18", F_MONO, 17, p["Obsidian"]))
    b.append(T(480, 364, "Scores, tags and captions.", F_MONO, 14, p["Dim Gray"]))
    b.append(lines(480, 410, ["Why it is, and is not, true to the brand.",
                              "True: position says which archetype, in the mark",
                              "and in the result. Four columns can hold the four",
                              "motivation groups when they are assigned. The",
                              "colors are the parent site's own.",
                              "Risk: heavy capitals can sound like a Ruler, not",
                              "a Sage. A grid can read as a calendar. Long text",
                              "in a monospace face is tiring to read."], F_INTER, 14, p["Obsidian"], 1.55))
    ax, ay, aw, ah = 880, 60, 572, 740
    b.append(R(ax, ay, aw, ah, p["Clay Wash"], p["Obsidian"], 2))
    b.append(T(ax + 28, ay + 44, "RESULT", F_MONO, 12, p["Dim Gray"], 700, extra='letter-spacing="2"'))
    b.append(T(ax + 28, ay + 104, "MIXED", F_OSW, 56, p["Obsidian"], 600, extra='letter-spacing="2"'))
    b.append(T(ax + 200, ay + 80, "Two archetypes share the lead.", F_INTER, 16, p["Obsidian"]))
    b.append(T(ax + 200, ay + 104, f"{TOP} {SCORES[TOP]}, {SECOND} {SCORES[SECOND]}: six points apart.", F_INTER, 16, p["Obsidian"]))
    chart, chh = tile_chart(ax + 28, ay + 140, aw - 56, p, p["Blood Red"], p["Warm Clay"], p["Mist"], p["Obsidian"],
                            p["Dim Gray"], p["Blood Red"], p["Walnut"], p["White"], p["Rule"], aspect=0.98)
    b.append(chart)
    yb = ay + 140 + chh + 40
    b.append(lines(ax + 28, yb, ["Each cell is one archetype, always in the same place.",
                                 "The fill rises with the score. Red and a solid cap mark the",
                                 "1st. Clay and a dashed cap mark the 2nd."], F_INTER, 14, p["Obsidian"], 1.55))
    b.append(T(ax + 28, ay + ah - 22, REAL, F_MONO, 11, p["Dim Gray"]))
    save("directions/direction-3-twelve-cells.svg", svg(w, h, "".join(b), "Direction 3: Twelve cells", p["White"]))


# ---------------------------------------------------------------- revised identity
P = D3
F_HEAD, F_BODY, F_DATA = F_OSW, F_INTER, F_MONO


def lockup_h(x, y, mw, ink, first, second, size=None):
    _, _, gh = grid_geom(mw)
    size = size or gh * 0.98
    return (grid_mark(x, y, mw, ink, first, second)
            + T(x + mw * 1.22, y + gh - (gh - size * 0.72) / 2, "JUNG AI", F_HEAD, f"{size:.1f}", ink, 600,
                extra=f'letter-spacing="{size * 0.06:.1f}"'))


def revised_logos():
    for name, line, first, second, bg in (("jung-ai-icon", P["Obsidian"], P["Blood Red"], P["Warm Clay"], None),
                                          ("jung-ai-icon-one-color", P["Obsidian"], P["Obsidian"], P["Obsidian"], None),
                                          ("jung-ai-icon-reversed", P["White"], P["White"], P["Warm Clay"], P["Obsidian"])):
        _, _, gh = grid_geom(200)
        save(f"revised/logos/{name}.svg", svg(240, 240, grid_mark(20, (240 - gh) / 2, 200, line, first, second),
                                             "Jung AI icon: twelve cells, Sage solid, Caregiver inset", bg))
    _, _, gh = grid_geom(120)
    save("revised/logos/jung-ai-lockup-horizontal.svg",
         svg(520, 130, lockup_h(20, (130 - gh) / 2, 120, P["Obsidian"], P["Blood Red"], P["Warm Clay"]),
             "Jung AI lockup, horizontal"))
    _, _, gh = grid_geom(200)
    save("revised/logos/jung-ai-lockup-stacked.svg",
         svg(280, 300, grid_mark(40, 30, 200, P["Obsidian"], P["Blood Red"], P["Warm Clay"])
             + T(140, 30 + gh + 78, "JUNG AI", F_HEAD, 62, P["Obsidian"], 600, "middle", 'letter-spacing="5"'),
             "Jung AI lockup, stacked"))
    # size sheet
    w, h = 1200, 420
    b = [T(40, 54, "REVISED MARK: VARIATIONS AND SIZES", F_HEAD, 28, P["Obsidian"], 600, extra='letter-spacing="1.5"'),
         T(40, 82, "Sage is the solid cell. Caregiver holds the inset square. The other ten are outlines. At 24 px wide and under, a second drawing with no outlines is used. Sizes in px (width).",
           F_BODY, 13, P["Dim Gray"])]
    x = 40
    for s in (200, 96, 48, 32, 24, 16):
        _, _, gh = grid_geom(s)
        b.append(grid_mark(x, 270 - gh, s, P["Obsidian"], P["Blood Red"], P["Warm Clay"]))
        b.append(T(x, 294, s, F_DATA, 12, P["Dim Gray"]))
        x += s + 44
    _, _, gh = grid_geom(96)
    b.append(grid_mark(x + 10, 270 - gh, 96, P["Obsidian"], P["Obsidian"], P["Obsidian"]))
    b.append(T(x + 10, 294, "one color", F_DATA, 12, P["Dim Gray"]))
    b.append(R(x + 150, 270 - gh - 24, 144, gh + 48, P["Obsidian"]))
    b.append(grid_mark(x + 174, 270 - gh, 96, P["White"], P["White"], P["Warm Clay"]))
    b.append(T(x + 150, 318, "reversed", F_DATA, 12, P["Dim Gray"]))
    b.append(lockup_h(40, 330, 72, P["Obsidian"], P["Blood Red"], P["Warm Clay"]))
    b.append(T(330, 372, "Horizontal lockup. The wordmark is live text in Oswald SemiBold: convert it to outlines before real use.",
               F_BODY, 13, P["Dim Gray"]))
    save("revised/logo-variations.svg", svg(w, h, "".join(b), "Revised mark: variations and sizes", P["White"]))


def revised_palette():
    w, h = 1200, 400
    rows = [("Obsidian", "Text, the mark, dark panels", "Parent site"), ("White", "Page ground", "Parent site"),
            ("Blood Red", "1st archetype, the one primary button", "Parent site"),
            ("Warm Clay", "2nd archetype, as a fill only", "Parent site"),
            ("Walnut", "2nd archetype, as text", "New: clay, darkened until it passes AA"),
            ("Dim Gray", "Captions, secondary text", "Parent site"),
            ("Mist", "Fill for the other ten, shapes only", "Parent site"),
            ("Clay Wash", "Cards and panels", "New: clay, lightened")]
    b = [T(40, 54, "REVISED PALETTE", F_HEAD, 28, P["Obsidian"], 600, extra='letter-spacing="1.5"'),
         T(40, 82, "Six of the eight are the Humanitarians AI site's own named colors, read from its stylesheet on 30 November 2026.",
           F_BODY, 13, P["Dim Gray"])]
    for i, (n, role, src) in enumerate(rows):
        x = 40 + i * 142
        b.append(R(x, 112, 126, 126, P[n], P["Mist"], 1))
        b.append(T(x, 264, n.upper(), F_HEAD, 17, P["Obsidian"], 600, extra='letter-spacing="1"'))
        b.append(T(x, 284, P[n], F_DATA, 13, P["Obsidian"]))
        words, row, rr = role.split(), "", []
        for wd in words:
            if len(row) + len(wd) > 19:
                rr.append(row.strip()); row = ""
            row += wd + " "
        rr.append(row.strip())
        b.append(lines(x, 306, rr, F_BODY, 11.5, P["Dim Gray"], 1.4))
        b.append(T(x, 372, "PARENT" if src.startswith("Parent") else "NEW", F_DATA, 10, P["Blood Red"] if src.startswith("New") else P["Dim Gray"], 700))
    save("revised/palette.svg", svg(w, h, "".join(b), "Revised palette with hex codes", P["White"]))


def revised_type():
    w, h = 1200, 580
    b = [T(40, 54, "REVISED TYPE SYSTEM", F_HEAD, 28, P["Obsidian"], 600, extra='letter-spacing="1.5"'),
         T(40, 82, "Three faces, each with one job. All three are SIL Open Font License.", F_BODY, 13, P["Dim Gray"]),
         L(40, 104, w - 40, 104, P["Obsidian"], 2)]
    b.append(T(40, 130, "LABEL · OSWALD 600, CAPITALS, TRACKED", F_DATA, 11, P["Dim Gray"], 700))
    b.append(T(40, 186, "MIXED · EXPLORER · SAGE", F_HEAD, 48, P["Obsidian"], 600, extra='letter-spacing="2"'))
    b.append(T(40, 216, "Result labels, archetype names, the wordmark. Never a full sentence.", F_BODY, 13, P["Dim Gray"]))
    b.append(L(40, 238, w - 40, 238, P["Rule"], 1))
    b.append(T(40, 264, "HEADLINE · OSWALD 500, SENTENCE CASE", F_DATA, 11, P["Dim Gray"], 700))
    b.append(T(40, 322, "Know who your brand sounds like.", F_HEAD, 50, P["Obsidian"], 500))
    b.append(T(40, 352, "Sentences are set in sentence case so the page talks; it does not shout. 56 / 1.1 on desktop, 36 on phones.",
               F_BODY, 13, P["Dim Gray"]))
    b.append(L(40, 374, w - 40, 374, P["Rule"], 1))
    b.append(T(40, 400, "BODY · INTER 400", F_DATA, 11, P["Dim Gray"], 700))
    b.append(lines(40, 430, ["Your copy is pulling in two directions: Explorer and Sage. Readers may get two impressions.",
                             "Kept from Assignment 8 on purpose. It is the parent site's face, and it reads well at 16 px."],
                   F_BODY, 17, P["Obsidian"], 1.6))
    b.append(L(40, 478, w - 40, 478, P["Rule"], 1))
    b.append(T(40, 504, "DATA · JETBRAINS MONO 400 / 700", F_DATA, 11, P["Dim Gray"], 700))
    b.append(T(40, 536, "Ex 68  Sa 62  Ev 42  Ma 30  Lo 18  In 12  Ca 10  Cr 8  Ru 8  Je 6  He 5  Re 2", F_DATA, 19, P["Obsidian"]))
    save("revised/type-system.svg", svg(w, h, "".join(b), "Revised type system", P["White"]))


def result_card(w=1000, h=880):
    b = [R(1, 1, w - 2, h - 2, P["White"], P["Obsidian"], 2)]
    b.append(grid_mark(40, 36, 44, P["Obsidian"], P["Blood Red"], P["Warm Clay"]))
    b.append(T(96, 62, "JUNG AI", F_HEAD, 24, P["Obsidian"], 600, extra='letter-spacing="2"'))
    b.append(T(w - 40, 60, "RESULT · WEBSITE COPY · 44 WORDS", F_DATA, 12, P["Dim Gray"], 700, "end"))
    b.append(L(40, 88, w - 40, 88, P["Obsidian"], 2))
    b.append(T(40, 170, "MIXED", F_HEAD, 76, P["Obsidian"], 600, extra='letter-spacing="3"'))
    b.append(lines(280, 132, ["Your copy is pulling in two directions:", f"{TOP} and {SECOND}. Readers may get two impressions."],
                   F_BODY, 19, P["Obsidian"], 1.5))
    b.append(T(280, 192, f"{TOP} {SCORES[TOP]}. {SECOND} {SCORES[SECOND]}. Six points apart. Confidence: medium for both.",
               F_DATA, 13, P["Dim Gray"]))
    chart, chh = tile_chart(40, 222, w - 80, P, P["Blood Red"], P["Warm Clay"], P["Mist"], P["Obsidian"], P["Dim Gray"],
                            P["Blood Red"], P["Walnut"], P["White"], P["Rule"], gap=10)
    b.append(chart)
    y = 222 + chh + 44
    b.append(T(40, y, "THE PHRASES BEHIND IT", F_HEAD, 18, P["Obsidian"], 600, extra='letter-spacing="1.5"'))
    b.append(R(40, y + 16, w - 80, 62, P["Clay Wash"]))
    b.append(T(56, y + 42, "1ST", F_DATA, 12, P["Blood Red"], 700))
    b.append(T(100, y + 42, "“helped people explore the world for over 50 years”", F_BODY, 15, P["Obsidian"]))
    b.append(L(100, y + 49, 468, y + 49, P["Blood Red"], 2.5))
    b.append(T(56, y + 66, "2ND", F_DATA, 12, P["Walnut"], 700))
    b.append(T(100, y + 66, "a phrase the extractor marked “expert knowledge authority”", F_BODY, 15, P["Obsidian"]))
    b.append(L(100, y + 73, 505, y + 73, P["Walnut"], 2.5, 'stroke-dasharray="8 5"'))
    b.append(T(40, h - 52, "Each cell is one archetype, always in the same place. The fill rises with the score. Color marks only the 1st and 2nd.",
               F_BODY, 13, P["Dim Gray"]))
    b.append(T(40, h - 28, REAL + " Evidence, not a verdict.", F_DATA, 12, P["Dim Gray"]))
    return svg(w, h, "".join(b), "Revised result card: a Mixed result shown as twelve cells")


def linkedin_header(safe=False):
    w, h = 1584, 396
    b = [R(0, 0, w, h, P["White"]), R(0, 0, w, 14, P["Obsidian"])]
    b.append(lockup_h(64, 52, 66, P["Obsidian"], P["Blood Red"], P["Warm Clay"]))
    b.append(T(540, 172, "Know who your brand sounds like.", F_HEAD, 52, P["Obsidian"], 500))
    b.append(L(542, 200, 680, 200, P["Blood Red"], 6))
    b.append(T(540, 248, "Archetype detection for brand copy. All twelve, every time.", F_BODY, 24, P["Dim Gray"]))
    # the twelve at right, as the mark at page scale, with codes
    gx, gw = 1290, 236
    g, c, gh = grid_geom(gw)
    gy = (h - gh) / 2 + 8
    b.append(grid_mark(gx, gy, gw, P["Obsidian"], P["Blood Red"], P["Warm Clay"]))
    for i, n in enumerate(N12):
        cx, cy = gx + (i % 4) * (c + g), gy + (i // 4) * (c + g)
        if i == SAGE:
            b.append(T(cx + c / 2, cy + c / 2 + 7, CODE[n], F_DATA, 16, P["White"], 700, "middle"))
        elif i != CARE:
            b.append(T(cx + c / 2, cy + c / 2 + 5, CODE[n], F_DATA, 14, P["Dim Gray"], 400, "middle"))
    if safe:
        b.append(R(0, h - 246, 460, 246, P["Blood Red"], extra='fill-opacity="0.12"'))
        b.append(R(1, h - 245, 458, 244, "none", P["Blood Red"], 2, 'stroke-dasharray="8 6"'))
        b.append(T(20, h - 120, "Kept clear: the profile photo sits here.", F_BODY, 16, P["Blood Red"], 700))
        b.append(T(20, h - 96, "460 x 246 px is an estimate (Assignment 9). Check the live preview.", F_BODY, 14, P["Blood Red"]))
    return svg(w, h, "".join(b), "LinkedIn header in the revised identity, 1584 by 396")


def social_post():
    w = h = 1200
    b = [R(0, 0, w, h, P["Obsidian"])]
    b.append(grid_mark(72, 72, 64, P["White"], P["White"], P["Warm Clay"]))
    b.append(T(154, 112, "JUNG AI", F_HEAD, 36, P["White"], 600, extra='letter-spacing="3"'))
    b.append(T(72, 262, "One home page.", F_HEAD, 84, P["White"], 500))
    b.append(T(72, 362, "Two voices.", F_HEAD, 84, P["Warm Clay"], 500))
    b.append(lines(72, 428, ["We scored 44 words of a travel guide's home page against all twelve",
                             f"archetypes. {TOP} {SCORES[TOP]}. {SECOND} {SCORES[SECOND]}. Six points apart: Mixed."],
                   F_BODY, 28, P["White"], 1.5))
    b.append(R(72, 530, w - 144, 520, P["White"]))
    chart, chh = tile_chart(96, 554, w - 192, P, P["Blood Red"], P["Warm Clay"], P["Mist"], P["Obsidian"], P["Dim Gray"],
                            P["Blood Red"], P["Walnut"], P["White"], P["Rule"], gap=10)
    b.append(chart)
    b.append(T(72, 1100, "Nobody's copy is one archetype. See the whole blend.", F_BODY, 26, P["White"], 600))
    b.append(T(72, 1146, REAL, F_DATA, 16, P["Warm Clay"]))
    return svg(w, h, "".join(b), "Social post in the revised identity: a Mixed result as twelve cells")


def homepage():
    """Nina's Home page (sections and words from docs/wireframes.md) with the revised identity applied."""
    w, h = 1440, 1650
    b = [R(0, 0, w, h, P["White"])]
    # nav
    b.append(lockup_h(64, 26, 46, P["Obsidian"], P["Blood Red"], P["Warm Clay"]))
    x = 300
    for i, n in enumerate(["Home", "What's an Archetype?", "Archetypes", "Maya's Story", "How It Works", "Find your archetype", "Sample result"]):
        b.append(T(x, 52, n, F_BODY, 14, P["Obsidian"], 700 if i == 0 else 400))
        if i == 0:
            b.append(L(x, 60, x + 42, 60, P["Obsidian"], 2))
        x += len(n) * 7.3 + 24
    b.append(R(w - 64 - 150, 26, 150, 44, P["Blood Red"]))
    b.append(T(w - 64 - 75, 54, "Try JungAI", F_BODY, 15, P["White"], 700, "middle"))
    b.append(L(0, 92, w, 92, P["Obsidian"], 2))
    # hero
    b.append(T(64, 148, "ARCHETYPE DETECTION FOR BRAND COPY", F_DATA, 13, P["Dim Gray"], 700, extra='letter-spacing="2"'))
    b.append(T(64, 236, "Know who your brand", F_HEAD, 78, P["Obsidian"], 500))
    b.append(T(64, 322, "sounds like.", F_HEAD, 78, P["Obsidian"], 500))
    b.append(lines(64, 376, ["A fast, objective way to see whether your copy, human or AI,", "expresses the archetype you've chosen."],
                   F_BODY, 21, P["Dim Gray"], 1.5))
    bx = 64
    for i, (lab, bw) in enumerate((("Try JungAI", 150), ("Find your archetype", 222), ("Explore the archetypes", 244))):
        b.append(R(bx, 448, bw, 52, P["Blood Red"] if i == 0 else P["White"], P["Blood Red"] if i == 0 else P["Obsidian"], 2))
        b.append(T(bx + bw / 2, 481, lab, F_BODY, 16, P["White"] if i == 0 else P["Obsidian"], 700, "middle"))
        bx += bw + 14
    vx, vy, vw, vh = 820, 132, 556, 330
    b.append(R(vx, vy, vw, vh, P["Clay Wash"], P["Obsidian"], 2))
    b.append(f'<polygon points="{vx + vw / 2 - 22},{vy + vh / 2 - 30} {vx + vw / 2 - 22},{vy + vh / 2 + 30} {vx + vw / 2 + 30},{vy + vh / 2}" fill="{P["Obsidian"]}"/>')
    b.append(T(vx + 20, vy + vh - 20, "[Video slot] What is an archetype? 1:30. Captions on, no autoplay.", F_BODY, 14, P["Obsidian"]))
    b.append(T(vx, vy + vh + 28, "Read the transcript", F_BODY, 15, P["Obsidian"], 400, extra='text-decoration="underline"'))
    # three steps
    y = 580
    b.append(L(64, y - 40, w - 64, y - 40, P["Rule"], 1))
    b.append(T(64, y + 10, "Three steps to a clearer brand voice.", F_HEAD, 40, P["Obsidian"], 500))
    for i, (t, s) in enumerate((("PASTE YOUR COPY", "Real, published copy works best."),
                                ("SEE YOUR TOP TWO ARCHETYPES", "With all twelve scores behind them."),
                                ("CHECK IT AGAINST YOUR INTENT", "Evidence, not a verdict."))):
        cx = 64 + i * 444
        b.append(R(cx, y + 44, 424, 130, P["Clay Wash"]))
        b.append(T(cx + 24, y + 96, str(i + 1), F_DATA, 34, P["Blood Red"], 700))
        b.append(T(cx + 66, y + 92, t, F_HEAD, 21, P["Obsidian"], 600, extra='letter-spacing="1"'))
        b.append(T(cx + 66, y + 124, s, F_BODY, 15, P["Dim Gray"]))
    # the twelve
    y = 860
    b.append(L(64, y - 40, w - 64, y - 40, P["Rule"], 1))
    b.append(T(64, y + 10, "Twelve archetypes. Which lead in your copy?", F_HEAD, 40, P["Obsidian"], 500))
    b.append(T(64, y + 42, "The grid below is the logo at page size: the same twelve cells in the same order.", F_BODY, 15, P["Dim Gray"]))
    mottos = ["Keep it simple, keep it good", "Made for everyone", "Rise to the challenge", "Break the rules that don't work",
              "Go further", "Seek the truth", "Make the impossible real", "Indulge the senses",
              "Life's too short to be serious", "Protect and nurture", "If you can imagine it, make it", "Lead with authority"]
    cw, ch, gap = 313, 150, 20
    for i, n in enumerate(N12):
        cx, cy = 64 + (i % 4) * (cw + gap), y + 72 + (i // 4) * (ch + gap)
        b.append(R(cx + 2, cy + 2, cw - 4, ch - 4, P["White"], P["Obsidian"], 4))
        b.append(grid_mark(cx + cw - 70, cy + 22, 46, P["Mist"], P["Obsidian"], P["Obsidian"], first_i=i, second_i=-1))
        b.append(T(cx + 24, cy + 58, n.upper(), F_HEAD, 28, P["Obsidian"], 600, extra='letter-spacing="1.5"'))
        b.append(T(cx + 24, cy + 90, mottos[i], F_BODY, 15, P["Dim Gray"]))
        b.append(T(cx + 24, cy + 124, CODE[n], F_DATA, 13, P["Dim Gray"], 700))
    # footer
    fy = h - 150
    b.append(R(0, fy, w, 150, P["Obsidian"]))
    b.append(grid_mark(64, fy + 44, 54, P["White"], P["White"], P["Warm Clay"]))
    b.append(T(136, fy + 78, "JUNG AI", F_HEAD, 30, P["White"], 600, extra='letter-spacing="2.5"'))
    b.append(T(300, fy + 66, "Archetype detection for brand copy.", F_BODY, 16, P["White"]))
    b.append(T(300, fy + 92, "[Humanitarians AI / Northeastern credit]  The twelve archetypes follow Mark and Pearson.", F_BODY, 14, P["Warm Clay"]))
    return svg(w, h, "".join(b), "Home page with the revised identity applied (Nina's sections and words)")


def before_after():
    w, h = 1600, 980
    b = [R(0, 0, w / 2, h, A8["Paper"]), R(w / 2, 0, w / 2, h, P["White"]), L(w / 2, 0, w / 2, h, P["Obsidian"], 2)]
    # before
    b.append(T(56, 60, "BEFORE · ASSIGNMENT 8", F_INTER, 13, A8["Stone"], 700, extra='letter-spacing="2"'))
    b.append(wheel_mark(110, 150, 54, A8["Ink"], A8["Deep Red"], A8["Ink Blue"]))
    b.append(f'<text x="196" y="172" font-family="{F_SERIF8}" font-size="64" font-weight="700" fill="{A8["Ink"]}">Jung '
             f'<tspan fill="{A8["Deep Red"]}">AI</tspan></text>')
    x = 56
    for n in ("Ink", "Paper", "Deep Red", "Ink Blue", "Stone", "Graphite"):
        b.append(R(x, 240, 96, 56, A8[n], A8["Graphite"], 1))
        b.append(T(x, 314, n, F_INTER, 12, A8["Ink"], 600))
        b.append(T(x, 330, A8[n], F_INTER, 11, A8["Stone"]))
        x += 112
    b.append(T(56, 400, "Know who your brand sounds like.", F_SERIF8, 38, A8["Ink"], 600))
    b.append(T(56, 432, "Source Serif 4 headings, Inter body. One red accent, one blue.", F_INTER, 15, A8["Stone"]))
    b.append(T(56, 492, "Mixed", F_SERIF8, 34, A8["Ink"], 600))
    b.append(T(56, 520, "Two archetypes share the lead.", F_INTER, 15, A8["Stone"]))
    b.append(radar(400, 720, 170, A8["Ink"], A8["Deep Red"], A8["Ink Blue"], A8["Rule"], A8["Stone"], F_INTER))
    b.append(T(56, h - 28, "Same real scores on both sides. " + REAL, F_INTER, 11, A8["Stone"]))
    # after
    ox = w / 2
    b.append(T(ox + 56, 60, "AFTER · REVISION (A RECOMMENDATION; THE TEAM DECIDES)", F_DATA, 13, P["Dim Gray"], 700, extra='letter-spacing="1.5"'))
    b.append(lockup_h(ox + 56, 104, 110, P["Obsidian"], P["Blood Red"], P["Warm Clay"]))
    x = ox + 56
    for n in ("Obsidian", "White", "Blood Red", "Warm Clay", "Walnut", "Mist"):
        b.append(R(x, 240, 96, 56, P[n], P["Mist"], 1))
        b.append(T(x, 314, n.upper(), F_HEAD, 14, P["Obsidian"], 600, extra='letter-spacing="0.8"'))
        b.append(T(x, 330, P[n], F_DATA, 11, P["Dim Gray"]))
        x += 112
    b.append(T(ox + 56, 400, "Know who your brand sounds like.", F_HEAD, 42, P["Obsidian"], 500))
    b.append(T(ox + 56, 432, "Oswald labels and headlines, Inter body, JetBrains Mono for data.", F_BODY, 15, P["Dim Gray"]))
    b.append(T(ox + 56, 494, "MIXED", F_HEAD, 38, P["Obsidian"], 600, extra='letter-spacing="2"'))
    b.append(T(ox + 170, 490, "Two archetypes share the lead.", F_BODY, 15, P["Dim Gray"]))
    chart, chh = tile_chart(ox + 56, 530, w / 2 - 112, P, P["Blood Red"], P["Warm Clay"], P["Mist"], P["Obsidian"], P["Dim Gray"],
                            P["Blood Red"], P["Walnut"], P["White"], P["Rule"], gap=8, aspect=0.72)
    b.append(chart)
    b.append(T(ox + 56, h - 28, "Kept: the name (working, pending attorney review), the Sage voice, position-and-label chart rule.",
               F_BODY, 11, P["Dim Gray"]))
    return svg(w, h, "".join(b), "Before and after: the Assignment 8 identity beside the revision")


def directions_overview():
    w, h = 1500, 300
    b = [R(0, 0, w, h, "#FFFFFF")]
    b.append(T(48, 48, "The baseline and the three directions, marks only", F_INTER, 22, "#1B1B1B", 700))
    cols = [("AI BASELINE (not drawn by its author; sketched from its words)", "#F7F6F2"), ("1 PROOF MARKS", D1["Galley"]),
            ("2 THE SCORE", D2["Obsidian"]), ("3 TWELVE CELLS", "#FFFFFF")]
    for i, (lab, bg) in enumerate(cols):
        x = 48 + i * 356
        b.append(R(x, 72, 336, 200, bg, "#797C7F", 1))
        b.append(T(x + 14, 96, lab, F_INTER, 10.5, "#F1ECE2" if i == 2 else "#4A4D4F", 700))
    # baseline: hairline circle with 12 ruled marks
    cx, cy = 48 + 168, 186
    b.append(f'<circle cx="{cx}" cy="{cy}" r="56" fill="none" stroke="#1E2628" stroke-width="1.5"/>')
    for i in range(12):
        a = math.radians(i * 30 - 90)
        b.append(L(cx + math.cos(a) * 44, cy + math.sin(a) * 44, cx + math.cos(a) * 56, cy + math.sin(a) * 56, "#3A6B7E", 1.5))
    b.append(proof_mark(48 + 356 + 112, 122, 112, D1["Ink"], D1["Proof Red"], D1["Margin Blue"]))
    b.append(score_mark(48 + 712 + 112, 122, 112, D2["Bone"], D2["Vermilion"], D2["Warm Clay"]))
    _, _, gh = grid_geom(150)
    b.append(grid_mark(48 + 1068 + 93, 186 - gh / 2 + 4, 150, D3["Obsidian"], D3["Blood Red"], D3["Warm Clay"]))
    save("directions/overview.svg", svg(w, h, "".join(b), "The AI baseline and the three directions, marks side by side"))


# ---------------------------------------------------------------- run
def main():
    audit_category()
    audit_spinner()
    directions_overview()
    direction_1()
    direction_2()
    direction_3()
    revised_logos()
    revised_palette()
    revised_type()
    save("revised/result-card.svg", result_card())
    save("revised/before-and-after.svg", before_after())
    save("rollout/linkedin-header-1584x396.svg", linkedin_header())
    save("rollout/linkedin-header-1584x396-safe-area.svg", linkedin_header(True))
    save("rollout/social-post-1200x1200.svg", social_post())
    save("rollout/homepage-revised.svg", homepage())

    t, lows = contrast_tables(list(PAIRS))
    with open(os.path.join(HERE, "directions", "contrast.md"), "w") as f:
        f.write("\n".join(["# Contrast: the three directions", ""] + HEAD + t))
    t3, low3 = contrast_tables(["Direction 3: Twelve cells"])
    with open(os.path.join(HERE, "revised", "contrast-report.md"), "w") as f:
        f.write("\n".join(["# Contrast: the revised identity (Direction 3, Twelve cells)", ""] + HEAD + t3))

    bad = 0
    files = sorted(glob.glob(os.path.join(HERE, "**", "*.svg"), recursive=True))
    for p in files:
        try:
            xml.dom.minidom.parse(p)
        except Exception as e:  # noqa
            bad += 1
            print("XML FAIL", os.path.relpath(p, HERE), e)
    print(f"{len(files)} SVG files, {len(files) - bad} parse as XML, {bad} fail")
    for name, low in lows.items():
        print(f"{name}: lowest text pair {low[1]} on {low[2]} = {low[0]:.2f} : 1")
    print(f"1st/2nd fill contrast, Assignment 8 (Deep Red vs Ink Blue): {contrast(A8['Deep Red'], A8['Ink Blue']):.2f} : 1")
    print(f"1st/2nd fill contrast, revision (Blood Red vs Warm Clay): {contrast(D3['Blood Red'], D3['Warm Clay']):.2f} : 1")
    print(f"real run: {RUN_ID}  top {TOP} {SCORES[TOP]}  second {SECOND} {SCORES[SECOND]}  words {WORDS}  notes {NOTES}")


if __name__ == "__main__":
    main()
