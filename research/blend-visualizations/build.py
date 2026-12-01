#!/usr/bin/env python3
"""Jung AI: blend visualizations. Draws every SVG in svg/, writes explorer.html and data-status.md.

Standard library only. Deterministic: the same input files give the same bytes.
Run:  python3 build.py

Reads (never writes) these project files:
  assignments/04-scale-and-intelligence/outputs/handoffs/*.json   (12 texts read three times)
  assignments/04-scale-and-intelligence/inputs/requests.jsonl     (brand and source of each run)
  assignments/06b-build-the-recipe/logs/handoffs/*.json           (4 texts, three readings each)
  research/brand-breakdowns/data/readings.jsonl                   (over-time and by-genre texts)
When readings.jsonl has no brand with enough dated texts, the over-time charts fall back to a
small built-in sample, watermarked on the chart itself.
"""
import glob
import json
import math
import os
import re
import xml.dom.minidom

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "svg")
A04 = os.path.join(REPO, "assignments", "04-scale-and-intelligence")
A06 = os.path.join(REPO, "assignments", "06b-build-the-recipe", "logs", "handoffs")
READINGS = os.path.join(REPO, "research", "brand-breakdowns", "data", "readings.jsonl")

# The project's fixed decision list (not changed here).
FIXED = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover",
         "Jester", "Caregiver", "Creator", "Ruler"]
# The recommended fixed order for charts: the same twelve, grouped by motivation.
GROUPS = [("Independence", ["Innocent", "Explorer", "Sage"]),
          ("Mastery", ["Hero", "Rebel", "Magician"]),
          ("Belonging", ["Everyman", "Lover", "Jester"]),
          ("Stability", ["Caregiver", "Creator", "Ruler"])]
ORDER = [a for _, g in GROUPS for a in g]
GROUP_OF = {a: g for g, members in GROUPS for a in members}
ABBR = {a: a[:3] for a in FIXED}
LEAD_FLOOR, GAP = 50, 15          # the pipeline's label rule (pipeline/jung.py)
MIN_TIME_POINTS = 3

# Assignment 8 identity.
INK, PAPER, RED, BLUE = "#1C1C1C", "#FAF7F2", "#8C1D18", "#1F4E79"
STONE, GRAPHITE, RULE, WHITE = "#5F5A54", "#8A877F", "#D9D6CF", "#FFFFFF"
SERIF = "'Source Serif 4', 'Source Serif Pro', Georgia, 'Times New Roman', serif"
SANS = "Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
WATERMARK = "ILLUSTRATIVE — not real data"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# ---------------------------------------------------------------- data

def label_for(scores):
    s = sorted(scores.values(), reverse=True)
    if s[0] >= LEAD_FLOOR and s[0] - s[1] >= GAP:
        return "Single"
    if s[0] >= LEAD_FLOOR and s[0] - s[1] < GAP and s[1] - s[2] >= GAP:
        return "Mixed"
    return "Confused"


def finish(rec):
    """Adds shares, ranking and signal strength to a record that has scores, score_min, score_max."""
    sc = rec["scores"]
    total = sum(sc[a] for a in FIXED) or 1
    rec["total"] = total
    rec["shares"] = {a: 100.0 * sc[a] / total for a in FIXED}
    # Range drawn on share charts: each score's min and max over the same divisor.
    rec["share_min"] = {a: 100.0 * rec["score_min"][a] / total for a in FIXED}
    rec["share_max"] = {a: 100.0 * rec["score_max"][a] / total for a in FIXED}
    rec["rank"] = sorted(FIXED, key=lambda a: (-sc[a], ORDER.index(a)))
    rec["top"] = max(sc.values())
    rec["label"] = label_for(sc)
    return rec


def from_three(readings):
    mid = {a: sorted(r[a] for r in readings)[1] for a in FIXED}
    lo = {a: min(r[a] for r in readings) for a in FIXED}
    hi = {a: max(r[a] for r in readings) for a in FIXED}
    return mid, lo, hi


def load_a04():
    meta = {}
    with open(os.path.join(A04, "inputs", "requests.jsonl")) as f:
        for line in f:
            if line.strip():
                d = json.loads(line)
                meta[d["body"]["run_id"]] = d
    by_copy = {}
    for path in sorted(glob.glob(os.path.join(A04, "outputs", "handoffs", "*.json"))):
        d = json.load(open(path))
        if d.get("status") != "ok":
            continue
        by_copy.setdefault(d["input"]["copy"], []).append(d)
    out = []
    for copy, runs in by_copy.items():
        if len(runs) != 3:
            continue
        runs.sort(key=lambda d: d["run_id"])
        m = meta.get(runs[0]["run_id"], {})
        mid, lo, hi = from_three([r["scorer"]["scores"] for r in runs])
        out.append(finish({
            "brand": m.get("brand", runs[0]["run_id"]), "kind": "single",
            "genre": m.get("source", "").replace("_", " "), "date": m.get("fetch_date", ""),
            "words": runs[0]["extractor"].get("word_count"),
            "scores": mid, "score_min": lo, "score_max": hi,
            "each": [r["scorer"]["scores"] for r in runs], "real": True,
            "origin": "Assignment 4 runs " + ", ".join(r["run_id"] for r in runs)}))
    out.sort(key=lambda r: r["brand"].lower())
    return out


def load_a06():
    out = []
    for path in sorted(glob.glob(os.path.join(A06, "*.json"))):
        d = json.load(open(path))
        rs = d["reply"].get("readings") or []
        if len(rs) != 3:
            continue
        mid, lo, hi = from_three([r["scores"] for r in rs])
        rec = d["record"]
        out.append(finish({
            "brand": rec["brand"], "kind": "single", "genre": rec["source"].replace("_", " "),
            "date": rec.get("fetch_date", ""), "words": rec.get("word_count"),
            "scores": mid, "score_min": lo, "score_max": hi,
            "each": [r["scores"] for r in rs], "real": True,
            "origin": "Assignment 6B run " + d["reply"]["run_id"]}))
    return out


def load_readings():
    out = []
    if not os.path.exists(READINGS):
        return out
    with open(READINGS) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
                sc = {a: float(d["scores"][a]) for a in FIXED}
            except (ValueError, KeyError, TypeError):
                continue
            lo = {a: float((d.get("score_min") or sc).get(a, sc[a])) for a in FIXED}
            hi = {a: float((d.get("score_max") or sc).get(a, sc[a])) for a in FIXED}
            out.append(finish({
                "brand": d.get("brand", "?"), "kind": d.get("kind", "genre"),
                "genre": d.get("genre") or "", "date": d.get("date") or "",
                "words": d.get("word_count"), "scores": sc, "score_min": lo, "score_max": hi,
                "each": None, "real": True, "readings": d.get("readings", 3),
                "published": d.get("published_archetype"),
                "origin": "research/brand-breakdowns/data/readings.jsonl"}))
    return out


def sample_records():
    """Made-up numbers. Used only when no brand has enough real dated texts."""
    rows = [("2021-03-01", "press release", [6, 20, 30, 8, 18, 74, 12, 6, 5, 10, 22, 14]),
            ("2022-01-15", "press release", [6, 24, 28, 8, 20, 70, 16, 6, 5, 10, 26, 14]),
            ("2022-11-01", "press release", [8, 30, 26, 10, 22, 62, 24, 8, 6, 10, 30, 12]),
            ("2023-09-10", "press release", [8, 38, 24, 10, 22, 54, 34, 8, 8, 12, 34, 12]),
            ("2024-06-20", "press release", [8, 46, 22, 12, 24, 46, 44, 8, 10, 12, 36, 10]),
            ("2025-04-05", "press release", [10, 52, 20, 12, 24, 38, 56, 10, 12, 12, 40, 10])]
    genres = [("2025-04-05", "about page", [8, 34, 22, 8, 20, 66, 30, 6, 6, 14, 30, 16]),
              ("2025-04-05", "product page", [10, 40, 26, 10, 22, 30, 62, 10, 8, 10, 48, 10]),
              ("2025-04-05", "careers page", [12, 30, 44, 8, 30, 36, 20, 6, 10, 40, 24, 12]),
              ("2025-04-05", "social post", [14, 26, 18, 16, 20, 20, 40, 14, 58, 10, 28, 6])]
    out = []
    for kind, block in (("time", rows), ("genre", genres)):
        for k, (date, genre, vals) in enumerate(block):
            sc = dict(zip(ORDER, vals))
            lo = {a: max(0, v - 3 - (i + k) % 4) for i, (a, v) in enumerate(sc.items())}
            hi = {a: min(100, v + 2 + (i + 2 * k) % 5) for i, (a, v) in enumerate(sc.items())}
            out.append(finish({"brand": "Sample brand", "kind": kind, "genre": genre, "date": date,
                               "words": None, "scores": sc, "score_min": lo, "score_max": hi,
                               "each": None, "real": False, "origin": "built-in sample (made up)"}))
    return out


# ---------------------------------------------------------------- svg helpers

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def n(v):
    s = "%.1f" % v
    return s[:-2] if s.endswith(".0") else s


def T(x, y, s, size=12, fill=INK, anchor="start", weight=400, font=SANS, halo=False, extra=""):
    h = f' stroke="{PAPER}" stroke-width="3.5" paint-order="stroke" stroke-linejoin="round"' if halo else ""
    return (f'<text x="{n(x)}" y="{n(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-family="{font}"{h}{extra}>{esc(s)}</text>\n')


def line(x1, y1, x2, y2, stroke=RULE, w=1, dash=None, extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{stroke}" stroke-width="{w}"{d}{extra}/>\n'


def rect(x, y, w, h, fill, stroke=None, sw=1, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(max(w, 0))}" height="{n(max(h, 0))}" fill="{fill}"{s}{extra}/>\n'


def P(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def wedge(cx, cy, r0, r1, a0, a1):
    x1, y1 = P(cx, cy, r1, a0)
    x2, y2 = P(cx, cy, r1, a1)
    if r0 <= 0:
        return f"M{n(cx)},{n(cy)} L{n(x1)},{n(y1)} A{n(r1)},{n(r1)} 0 0 1 {n(x2)},{n(y2)} Z"
    x3, y3 = P(cx, cy, r0, a1)
    x4, y4 = P(cx, cy, r0, a0)
    return (f"M{n(x4)},{n(y4)} L{n(x1)},{n(y1)} A{n(r1)},{n(r1)} 0 0 1 {n(x2)},{n(y2)} "
            f"L{n(x3)},{n(y3)} A{n(r0)},{n(r0)} 0 0 0 {n(x4)},{n(y4)} Z")


def mix(c1, c2, t):
    t = max(0.0, min(1.0, t))
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def nice_max(v):
    for m in (20, 25, 30, 40, 50, 60, 80, 100):
        if v <= m:
            return m
    return 100


def fmt_date(d):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", d or "")
    if not m:
        return d or "no date"
    return f"{int(m.group(3))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}"


def day_number(d):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", d or "")
    if not m:
        return 0
    y, mo, da = int(m.group(1)), int(m.group(2)), int(m.group(3))
    return y * 365.25 + (mo - 1) * 30.44 + da


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def text_name(rec):
    bits = [rec["brand"]]
    if rec.get("genre"):
        bits.append(rec["genre"])
    return ", ".join(bits)


def doc(w, h, title, sub, body, caption, illustrative=False):
    wm = ""
    if illustrative:
        size = max(26, int(w / 24))
        wm = (f'<text x="{w / 2:.0f}" y="{h / 2:.0f}" font-size="{size}" font-weight="700" fill="{RED}" '
              f'fill-opacity="0.22" text-anchor="middle" font-family="{SANS}" '
              f'transform="rotate(-14 {w / 2:.0f} {h / 2:.0f})">{WATERMARK}</text>\n')
        caption = WATERMARK + ". " + caption
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">\n'
            f'<title>{esc(title)}</title>\n<desc>{esc(sub + " " + caption)}</desc>\n'
            + rect(0, 0, w, h, PAPER)
            + T(32, 46, title, 24, INK, weight=700, font=SERIF)
            + T(32, 70, sub, 13.5, STONE)
            + body + wm
            + line(32, h - 40, w - 32, h - 40, RULE)
            + T(32, h - 18, caption, 12, STONE)
            + "</svg>\n")


WRITTEN = []


def save(name, svg, data_note, real):
    xml.dom.minidom.parseString(svg)          # raises if the SVG is not well-formed XML
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    WRITTEN.append((name, "real" if real else "ILLUSTRATIVE", data_note))


# ---------------------------------------------------------------- the rose (polar area)

def rose(cx, cy, R, rec, smax, mode="full", order=ORDER, ranges=True, quadrants=True, skip=()):
    """Polar area chart. Sector AREA is the share: radius = R * sqrt(share / smax)."""
    s = ""
    rr = lambda share: R * math.sqrt(max(share, 0) / smax)
    rings = [v for v in (5, 10, 20, 40, 60, 80) if v < smax] + [smax]
    for v in rings:
        s += f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(rr(v))}" fill="none" stroke="{RULE}" stroke-width="1"/>\n'
    for i in range(12):
        x, y = P(cx, cy, R, i * 30)
        strong = quadrants and i % 3 == 0
        s += line(cx, cy, x, y, GRAPHITE if strong else RULE, 1)
    first, second = rec["rank"][0], rec["rank"][1]
    for i, a in enumerate(order):
        share = rec["shares"][a]
        color = RED if a == first else BLUE if a == second else GRAPHITE
        if share > 0:
            s += (f'<path d="{wedge(cx, cy, 0, rr(share), i * 30, i * 30 + 30)}" fill="{color}" '
                  f'stroke="{PAPER}" stroke-width="1.2"/>\n')
    if ranges:
        for i, a in enumerate(order):
            lo, hi = rr(rec["share_min"][a]), rr(min(rec["share_max"][a], smax))
            if hi - lo < 0.6:
                continue
            mid = i * 30 + 15
            x1, y1 = P(cx, cy, lo, mid)
            x2, y2 = P(cx, cy, hi, mid)
            cap = 4 if mode == "full" else 2.2
            for stroke, w in ((PAPER, 4 if mode == "full" else 2.6), (INK, 1.6 if mode == "full" else 1)):
                s += line(x1, y1, x2, y2, stroke, w)
                for r in (lo, hi):
                    ax, ay = P(cx, cy, r, mid)
                    dx, dy = math.cos(math.radians(mid)) * cap, math.sin(math.radians(mid)) * cap
                    s += line(ax - dx, ay - dy, ax + dx, ay + dy, stroke, w)
    if mode == "full":
        for v in rings:
            s += T(cx + 3, cy - rr(v) - 3, f"{v}%", 10.5, STONE, halo=True)
        for i, a in enumerate(order):
            mid = i * 30 + 15
            lx, ly = P(cx, cy, R + 16, mid)
            anchor = "start" if math.sin(math.radians(mid)) > 0 else "end"
            ly += 4 if abs(math.cos(math.radians(mid))) < 0.5 else (-6 if ly < cy else 12)
            pct = f"{rec['shares'][a]:.0f}%"
            if a == first:
                s += T(lx, ly, f"1st  {a}", 14, RED, anchor, 700) + T(lx, ly + 16, pct, 13, RED, anchor, 700)
            elif a == second:
                s += T(lx, ly, f"2nd  {a}", 14, BLUE, anchor, 700) + T(lx, ly + 16, pct, 13, BLUE, anchor, 700)
            else:
                s += T(lx, ly, a, 13, INK, anchor) + T(lx, ly + 15, pct, 12, STONE, anchor)
        if quadrants and order == ORDER:
            for k, (g, _) in enumerate(GROUPS):
                mid = k * 90 + 45
                gx = cx + (R + 118) * (1 if math.sin(math.radians(mid)) > 0 else -1)
                gy = cy - (R + 34) * (1 if math.cos(math.radians(mid)) > 0 else -1)
                anchor = "end" if gx > cx else "start"
                s += T(gx, gy, g.upper(), 11, STONE, anchor, 600, extra=' letter-spacing="1.2"')
    elif mode == "key":
        for i, a in enumerate(order):
            mid = i * 30 + 15
            lx, ly = P(cx, cy, R + 12, mid)
            if a not in skip:
                s += T(lx, ly + 4, ABBR[a], 10.5, STONE, "middle")
    return s


def signal_bar(x, y, w, rec, size=12):
    """Overall signal strength: the top independent score, 0 to 100, with the floor of 50 marked."""
    s = rect(x, y, w, 8, WHITE, RULE)
    s += rect(x, y, w * rec["top"] / 100.0, 8, INK)
    fx = x + w * LEAD_FLOOR / 100.0
    s += line(fx, y - 3, fx, y + 11, STONE, 1.2)
    return s


def chart_a(rec):
    w, h = 1200, 800
    cx, cy, R = 400, 420, 230
    smax = nice_max(max(max(rec["shares"].values()), max(rec["share_max"].values())))
    b = rose(cx, cy, R, rec, smax)
    x = 800
    first, second = rec["rank"][0], rec["rank"][1]
    b += T(x, 150, text_name(rec), 20, INK, weight=700, font=SERIF)
    words = f", {rec['words']} words" if rec.get("words") else ""
    b += T(x, 172, f"Captured {fmt_date(rec['date'])}{words}. Label: {rec['label']}.", 13, STONE)
    b += T(x, 222, "The blend, as shares of 100", 14, INK, weight=700)
    b += T(x, 248, f"1st  {first}  {rec['shares'][first]:.0f}%", 15, RED, weight=700)
    b += T(x, 270, f"2nd  {second}  {rec['shares'][second]:.0f}%", 15, BLUE, weight=700)
    rest = 100 - rec["shares"][first] - rec["shares"][second]
    b += T(x, 292, f"The other ten together  {rest:.0f}%", 14, INK)
    pair = rec["scores"][first] + rec["scores"][second]
    b += T(x, 318, f"Of the top two alone: {100 * rec['scores'][first] / pair:.0f} to "
                   f"{100 * rec['scores'][second] / pair:.0f}.", 13, STONE)
    b += T(x, 372, "Signal strength (what shares hide)", 14, INK, weight=700)
    b += signal_bar(x, 388, 300, rec)
    b += T(x, 418, f"Top score {rec['scores'][first]:.0f} of 100. The mark is 50, the floor for", 13, STONE)
    b += T(x, 436, "a lead. Twelve scores add to "
                   f"{rec['total']:.0f} of a possible 1,200.", 13, STONE)
    b += T(x, 490, "How to read it", 14, INK, weight=700)
    for k, t in enumerate(["Each archetype keeps its place. Nothing is re-sorted.",
                           "Sector area is the share. Radius is its square root,",
                           "so a share twice as big covers twice the ink.",
                           "The black bar in a sector is the range across",
                           "three readings of the same text.",
                           "Rings mark shares; they are not evenly spaced."]):
        b += T(x, 514 + k * 19, t, 13, STONE)
    cap = (f"Data: {rec['origin']}. Middle of three readings; range bar = lowest to highest reading, "
           "each divided by the sum of the twelve middle scores.")
    return doc(w, h, "One text as a blend: the polar area (Nightingale) chart",
               "Twelve fixed sectors. Area shows each archetype's share of the blend.", b, cap,
               not rec["real"])


def chart_a2(recs):
    w, h = 1280, 620
    smax = nice_max(max(max(r["shares"].values()) for r in recs))
    b = ""
    for k, rec in enumerate(recs):
        cx = 215 + k * 425
        b += T(cx, 112, f"{rec['label']}: {rec['brand']}", 17, INK, "middle", 700, SERIF)
        f, s2 = rec["rank"][0], rec["rank"][1]
        b += T(cx, 132, f"1st {f} {rec['shares'][f]:.0f}%, 2nd {s2} {rec['shares'][s2]:.0f}%, "
                        f"top score {rec['top']:.0f}", 12.5, STONE, "middle")
        b += rose(cx, 345, 140, rec, smax, mode="key", skip=(f, s2))
        for a, col, tag in ((f, RED, "1st"), (s2, BLUE, "2nd")):
            mid = ORDER.index(a) * 30 + 15
            lx, ly = P(cx, 345, 140 + 8, mid)
            anchor = "start" if math.sin(math.radians(mid)) > 0 else "end"
            ly += 4 if abs(math.cos(math.radians(mid))) < 0.5 else (-2 if ly < 345 else 12)
            b += T(lx, ly, f"{tag} {a}", 12.5, col, anchor, 700)
        b += signal_bar(cx - 90, 548, 180, rec)
        b += T(cx, 574, f"signal: top score {rec['top']:.0f} of 100", 11.5, STONE, "middle")
    cap = ("Data: Assignment 4 handoffs for " + ", ".join(r["brand"] for r in recs) +
           ", each text read three times. Middle reading; bar = range. Same scale in all three.")
    return doc(w, h, "Single, Mixed and Confused as three roses",
               "Real results. One big petal, two big petals, many small ones. Share scale to "
               f"{smax}% in every panel.", b, cap)


def chart_b(brand, series, real):
    per_row = 6
    rows = (len(series) + per_row - 1) // per_row
    w, h = 1280, 150 + rows * 290 + 60
    smax = nice_max(max(max(r["shares"].values()) for r in series))
    R, pitch = 68, 172
    # key
    b = T(118, 118, "Where each archetype sits", 12, INK, "middle", 700)
    key = dict(series[0])
    key["shares"] = {a: smax * 0.45 for a in FIXED}
    b_key = ""
    for i in range(12):
        b_key += (f'<path d="{wedge(118, 230, 0, R * math.sqrt(0.45), i * 30, i * 30 + 30)}" fill="{WHITE}" '
                  f'stroke="{GRAPHITE}" stroke-width="1"/>\n')
        lx, ly = P(118, 230, R + 6, i * 30 + 15)
        b_key += T(lx, ly + 4, ABBR[ORDER[i]], 11, INK, "middle")
    b += b_key
    b += T(118, 336, "Clockwise from the top:", 10.5, STONE, "middle")
    for k, (g, members) in enumerate(GROUPS):
        b += T(118, 352 + k * 14, f"{g}: " + ", ".join(ABBR[m] for m in members), 10.5, STONE, "middle")
    for k, rec in enumerate(series):
        cx = 322 + (k % per_row) * pitch
        cy = 230 + (k // per_row) * 290
        f, s2 = rec["rank"][0], rec["rank"][1]
        b += T(cx, cy - R - 30, fmt_date(rec["date"]), 13, INK, "middle", 700)
        if rec.get("genre"):
            b += T(cx, cy - R - 15, rec["genre"][:26], 10.5, STONE, "middle")
        b += rose(cx, cy, R, rec, smax, mode="mini", ranges=False)
        b += T(cx, cy + R + 22, f"1st {f} {rec['shares'][f]:.0f}%", 12, RED, "middle", 700)
        b += T(cx, cy + R + 38, f"2nd {s2} {rec['shares'][s2]:.0f}%", 12, BLUE, "middle", 700)
        b += signal_bar(cx - 50, cy + R + 48, 100, rec)
        b += T(cx, cy + R + 72, f"top score {rec['top']:.0f} ({rec['label']})", 10.5, STONE, "middle")
    cap = (f"Data: {series[0]['origin']}, {len(series)} dated texts for {brand}. Middle of three readings. "
           f"Outer ring = {smax}% share in every panel. Bar under each rose: top score, mark at 50.")
    return doc(w, h, f"{brand}: the blend over time, one rose per text",
               "Small multiples. Same sectors, same scale. Deep Red is that text's first archetype, "
               "Ink Blue its second.", b, cap, not real)


# ---------------------------------------------------------------- radial time + rectangular heatmap

def shade(v, vmax):
    return mix(PAPER, INK, 0.04 + 0.86 * (v / vmax if vmax else 0))


def chart_c(brand, series, real):
    T_n = len(series)
    vmax = max(max(r["shares"].values()) for r in series)
    cell_h = 30
    w, h = 1280, max(790, 250 + T_n * cell_h + 150)
    cx, cy, r0, R = 300, 400, 54, 224
    gap, span = 24.0, (360 - 24.0) / 12
    ring = (R - r0) / T_n
    b = T(cx, 112, "Radial: time runs outward", 15, INK, "middle", 700)
    for t, rec in enumerate(series):
        ra, rb = r0 + t * ring, r0 + (t + 1) * ring
        for i, a in enumerate(ORDER):
            a0 = gap / 2 + i * span
            b += (f'<path d="{wedge(cx, cy, ra, rb, a0, a0 + span)}" fill="{shade(rec["shares"][a], vmax)}" '
                  f'stroke="{PAPER}" stroke-width="1"/>\n')
        for a, col, dash in ((rec["rank"][0], RED, None), (rec["rank"][1], BLUE, "5 3")):
            i = ORDER.index(a)
            a0 = gap / 2 + i * span
            d = f' stroke-dasharray="{dash}"' if dash else ""
            b += (f'<path d="{wedge(cx, cy, ra + 1.5, rb - 1.5, a0 + 0.8, a0 + span - 0.8)}" fill="none" '
                  f'stroke="{PAPER}" stroke-width="4.5"/>\n'
                  f'<path d="{wedge(cx, cy, ra + 1.5, rb - 1.5, a0 + 0.8, a0 + span - 0.8)}" fill="none" '
                  f'stroke="{col}" stroke-width="2.5"{d}/>\n')
        b += T(cx, cy - (ra + rb) / 2 + 4, str(t + 1), 10.5, INK, "middle", 700)
    for i, a in enumerate(ORDER):
        mid = gap / 2 + (i + 0.5) * span
        lx, ly = P(cx, cy, R + 14, mid)
        anchor = "start" if math.sin(math.radians(mid)) > 0.2 else "end" if math.sin(math.radians(mid)) < -0.2 else "middle"
        b += T(lx, ly + 4, a, 12.5, INK, anchor)
    b += T(cx, cy + 4, "1 = first", 9.5, STONE, "middle")
    b += T(cx, cy + R + 60, "Ring numbers match the rows of the table at right.", 12, STONE, "middle")
    b += T(cx, cy + R + 78, "Outer rings are bigger, so later texts look heavier than they are.", 12, STONE, "middle")
    # rectangular heatmap
    x0, y0, cw = 700, 212, 40
    b += T(x0 + 6 * cw, 112, "The same numbers as a plain grid (share of blend, %)", 15, INK, "middle", 700)
    for k, (g, _) in enumerate(GROUPS):
        gx = x0 + k * 3 * cw
        b += line(gx + 3, y0 - 62, gx + 3 * cw - 3, y0 - 62, GRAPHITE, 1)
        b += T(gx + 1.5 * cw, y0 - 68, g, 11, STONE, "middle", 600)
    for i, a in enumerate(ORDER):
        tx, ty = x0 + i * cw + cw / 2 + 4, y0 - 8
        b += T(tx, ty, a, 11.5, INK, "start", extra=f' transform="rotate(-48 {n(tx)} {n(ty)})"')
    b += T(x0 + 12 * cw + 34, y0 - 8, "top score", 11, STONE, "middle")
    for t, rec in enumerate(series):
        y = y0 + t * cell_h
        b += T(x0 - 10, y + 19, f"{t + 1} · {fmt_date(rec['date'])}", 11.5, INK, "end")
        for i, a in enumerate(ORDER):
            v = rec["shares"][a]
            b += rect(x0 + i * cw, y, cw, cell_h, shade(v, vmax), PAPER, 1)
            dark = (0.04 + 0.86 * v / vmax) > 0.45
            b += T(x0 + i * cw + cw / 2, y + 19, f"{v:.0f}", 11.5, PAPER if dark else INK, "middle",
                   700 if a in rec["rank"][:2] else 400)
        for a, col, dash in ((rec["rank"][0], RED, None), (rec["rank"][1], BLUE, "5 3")):
            i = ORDER.index(a)
            d = f' stroke-dasharray="{dash}"' if dash else ""
            b += rect(x0 + i * cw + 2, y + 2, cw - 4, cell_h - 4, "none", PAPER, 4.5)
            b += rect(x0 + i * cw + 2, y + 2, cw - 4, cell_h - 4, "none", col, 2.5, d)
        b += T(x0 + 12 * cw + 34, y + 19, f"{rec['top']:.0f}", 11.5, INK, "middle")
    ly = y0 + T_n * cell_h + 34
    b += T(x0, ly, "Darker = larger share.", 12, STONE)
    for k in range(6):
        b += rect(x0 + 150 + k * 26, ly - 12, 26, 14, shade(vmax * k / 5.0, vmax), PAPER, 1)
    b += T(x0 + 150, ly + 16, "0%", 10.5, STONE) + T(x0 + 150 + 156, ly + 16, f"{vmax:.0f}%", 10.5, STONE, "end")
    b += rect(x0, ly + 30, 22, 14, "none", RED, 2.5) + T(x0 + 30, ly + 42, "solid outline: first archetype of that text", 12, INK)
    b += rect(x0, ly + 52, 22, 14, "none", BLUE, 2.5, ' stroke-dasharray="5 3"') + T(x0 + 30, ly + 64, "dashed outline: second", 12, INK)
    cap = (f"Data: {series[0]['origin']}, {T_n} dated texts for {brand}, oldest first. Shares = middle scores "
           "scaled to add to 100.")
    return doc(w, h, f"{brand}: archetype by time, radial and rectangular",
               "The same shares twice. Left: rings are texts in date order, sectors are archetypes. "
               "Right: rows are texts, columns are archetypes.", b, cap, not real)


# ---------------------------------------------------------------- stacked shares with signal strip

def top_by_mean(series, k=3):
    mean = {a: sum(r["shares"][a] for r in series) / len(series) for a in FIXED}
    return sorted(FIXED, key=lambda a: (-mean[a], ORDER.index(a)))[:k]


def x_positions(series, x0, x1):
    days = [day_number(r["date"]) for r in series]
    if max(days) - min(days) < 1:
        step = (x1 - x0) / max(len(series) - 1, 1)
        return [x0 + i * step for i in range(len(series))], False
    return [x0 + (d - min(days)) / (max(days) - min(days)) * (x1 - x0) for d in days], True


def date_labels(xs, series, y):
    s, last = "", -1e9
    for x, rec in zip(xs, series):
        if x - last < 30 and x != xs[-1]:
            continue
        if x == xs[-1] and x - last < 30:
            continue
        s += T(x, y, fmt_date(rec["date"]), 11, INK, "end", extra=f' transform="rotate(-40 {n(x)} {n(y)})"')
        last = x
    return s


def chart_d(brand, series, real):
    w, h = 1200, 720
    x0, x1, y0, y1 = 110, 930, 250, 560
    xs, by_date = x_positions(series, x0, x1)
    top = top_by_mean(series)
    bands = top + ["Other"]
    fills = {top[0]: RED, top[1]: BLUE, top[2]: STONE, "Other": RULE}
    val = lambda rec, a: rec["shares"][a] if a != "Other" else 100 - sum(rec["shares"][t] for t in top)
    yv = lambda v: y1 - (y1 - y0) * v / 100.0
    b = ""
    # signal strip
    sy0, sy1 = 120, 190
    b += T(x0 - 12, sy0 - 12, "Signal strength: top score of each text (0 to 100)", 12.5, INK, weight=700)
    b += line(x0 - 6, sy1, x1 + 6, sy1, GRAPHITE, 1)
    fy = sy1 - (sy1 - sy0) * LEAD_FLOOR / 100.0
    b += line(x0 - 6, fy, x1 + 6, fy, STONE, 1, "4 3")
    b += T(x1 + 14, fy + 4, "50: below this, nothing leads", 11.5, STONE)
    b += T(x0 - 12, sy1 + 4, "0", 10.5, STONE, "end") + T(x0 - 12, sy0 + 4, "100", 10.5, STONE, "end")
    for x, rec in zip(xs, series):
        bh = (sy1 - sy0) * rec["top"] / 100.0
        b += rect(x - 5, sy1 - bh, 10, bh, INK)
        b += T(x, sy1 - bh - 5, f"{rec['top']:.0f}", 10.5, INK, "middle", halo=True)
    # bands
    b += T(x0 - 12, y0 - 22, "Share of the blend (adds to 100%)", 12.5, INK, weight=700)
    cum = [[0.0] * len(series)]
    for a in bands:
        cum.append([cum[-1][i] + val(rec, a) for i, rec in enumerate(series)])
    for k, a in enumerate(bands):
        lower = [(xs[i], yv(cum[k][i])) for i in range(len(series))]
        upper = [(xs[i], yv(cum[k + 1][i])) for i in range(len(series))]
        pts = " ".join(f"{n(x)},{n(y)}" for x, y in upper + lower[::-1])
        b += f'<polygon points="{pts}" fill="{fills[a]}" stroke="{PAPER}" stroke-width="1.5"/>\n'
    for v in (0, 25, 50, 75, 100):
        b += T(x0 - 12, yv(v) + 4, f"{v}%", 10.5, STONE, "end")
        b += line(x0 - 6, yv(v), x0, yv(v), GRAPHITE, 1)
    for i, (x, rec) in enumerate(zip(xs, series)):
        b += line(x, y0, x, y1, PAPER, 1, "2 3")
        for k, a in enumerate(bands[:3]):
            v = val(rec, a)
            close = any(abs(x - xs[j]) < 26 for j in range(len(xs)) if j != i)
            if v >= 7 and not (close and i % 2):
                b += T(x + (4 if i == 0 else -4 if i == len(xs) - 1 else 0), yv(cum[k][i] + v / 2) + 4,
                       f"{v:.0f}", 11, PAPER, "start" if i == 0 else "end" if i == len(xs) - 1 else "middle", 700)
    last = series[-1]
    tags = ["1st", "2nd", "3rd", ""]
    cols = {top[0]: RED, top[1]: BLUE, top[2]: STONE, "Other": STONE}
    ys = []
    for k, a in enumerate(bands):
        y = yv(cum[k][-1] + val(last, a) / 2) + 4
        ys.append(y)
    for k in range(1, len(ys)):                       # keep right-hand labels apart
        if ys[k - 1] - ys[k] < 30:
            ys[k] = ys[k - 1] - 30
    for k, a in enumerate(bands):
        name = "Other nine together" if a == "Other" else f"{tags[k]}  {a}"
        b += T(x1 + 14, ys[k], name, 13.5, cols[a], weight=700)
        b += T(x1 + 14, ys[k] + 15, f"{val(last, a):.0f}% in the last text", 11.5, STONE)
    b += date_labels(xs, series, y1 + 18)
    b += T(x0, y1 + 92, ("Texts are placed by date. " if by_date else "Texts are evenly spaced. ") +
           "Dotted lines mark the texts; the bands between them are drawn, not measured.", 12, STONE)
    cap = (f"Data: {series[0]['origin']}, {len(series)} dated texts for {brand}. Top three by mean share "
           "are named; the rest are folded into Other.")
    return doc(w, h, f"{brand}: shares over time, with signal strength above",
               "100% stacked area. First, second and third are ranked by mean share across all texts.",
               b, cap, not real)


# ---------------------------------------------------------------- bump chart

def chart_e(brand, series, real):
    w, h = 1200, 640
    x0, x1, y0, step = 200, 1000, 130, 33
    m = len(series)
    xs = [x0 + i * (x1 - x0) / max(m - 1, 1) for i in range(m)]
    top = top_by_mean(series)
    style = {top[0]: (RED, 3.5, None), top[1]: (BLUE, 3.5, "9 4"), top[2]: (INK, 3, "2 4")}
    yr = lambda rank: y0 + rank * step
    b = ""
    for r in range(12):
        b += line(x0, yr(r), x1, yr(r), RULE, 1)
        b += T(32, yr(r) + 4, f"{r + 1}", 11, STONE)
    b += T(32, y0 - 24, "Rank", 11, STONE, weight=600)
    for pass_top in (False, True):
        for a in ORDER:
            if (a in top) != pass_top:
                continue
            col, sw, dash = style.get(a, (GRAPHITE, 1.3, None))
            pts = " ".join(f"{n(xs[i])},{n(yr(rec['rank'].index(a)))}" for i, rec in enumerate(series))
            d = f' stroke-dasharray="{dash}"' if dash else ""
            if pass_top:
                b += f'<polyline points="{pts}" fill="none" stroke="{PAPER}" stroke-width="{sw + 3}" stroke-linejoin="round"/>\n'
            b += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{d}/>\n'
            for i, rec in enumerate(series):
                yy = yr(rec["rank"].index(a))
                b += f'<circle cx="{n(xs[i])}" cy="{n(yy)}" r="{4.5 if pass_top else 3}" fill="{col}" stroke="{PAPER}" stroke-width="1.2"/>\n'
    for a in ORDER:
        col = style.get(a, (STONE,))[0]
        wgt = 700 if a in top else 400
        b += T(x0 - 14, yr(series[0]["rank"].index(a)) + 4, a, 12.5, col if a in top else INK, "end", wgt)
        last = series[-1]
        b += T(x1 + 14, yr(last["rank"].index(a)) + 4, f"{a}  {last['shares'][a]:.0f}%", 12.5,
               col if a in top else INK, "start", wgt)
    for x, rec in zip(xs, series):
        b += T(x, y0 - 24, fmt_date(rec["date"]), 11, INK, "middle")
    ky = yr(11) + 46
    for k, (a, name) in enumerate(zip(top, ("solid", "dashed", "dotted"))):
        col, sw, dash = style[a]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        kx = x0 + k * 250
        b += f'<line x1="{kx}" y1="{ky}" x2="{kx + 44}" y2="{ky}" stroke="{col}" stroke-width="{sw}"{d}/>\n'
        b += T(kx + 52, ky + 4, f"{a} ({name})", 12.5, col, weight=700)
    cap = (f"Data: {series[0]['origin']}, {len(series)} dated texts for {brand}. Rank by middle score; ties keep "
           "wheel order. Highlighted: three largest by mean share. Evenly spaced, not by date.")
    return doc(w, h, f"{brand}: archetype rank over time",
               "Bump chart. Rank 1 is the strongest archetype in that text. It shows order, not size.",
               b, cap, not real)


# ---------------------------------------------------------------- waffle and ternary

def round_to_100(values):
    """Largest-remainder rounding so the squares add to exactly 100."""
    total = sum(values) or 1
    raw = [100.0 * v / total for v in values]
    base = [int(math.floor(r)) for r in raw]
    order = sorted(range(len(raw)), key=lambda i: (-(raw[i] - base[i]), i))
    for i in order[:100 - sum(base)]:
        base[i] += 1
    return base


def waffle(x, y, counts, cell=24, gap=4):
    """counts: list of (kind, count). kind: first, second, other."""
    kinds = [k for k, c in counts for _ in range(c)]
    s = ""
    for i, k in enumerate(kinds[:100]):
        cx, cy = x + (i % 10) * (cell + gap), y + (i // 10) * (cell + gap)
        if k == "first":
            s += rect(cx, cy, cell, cell, RED)
        elif k == "second":
            s += rect(cx, cy, cell, cell, BLUE)
            s += line(cx + 4, cy + cell - 4, cx + cell - 4, cy + 4, PAPER, 2.2)
        else:
            s += rect(cx + 0.75, cy + 0.75, cell - 1.5, cell - 1.5, PAPER, GRAPHITE, 1.5)
    return s


def chart_f1(rec):
    w, h = 1200, 560
    f, s2 = rec["rank"][0], rec["rank"][1]
    others = sum(rec["scores"][a] for a in FIXED if a not in (f, s2))
    whole = round_to_100([rec["scores"][f], rec["scores"][s2], others])
    pair = round_to_100([rec["scores"][f], rec["scores"][s2]])
    b = ""
    for k, (title, sub, counts) in enumerate([
            ("The whole blend", "100 squares = all twelve archetypes",
             [("first", whole[0]), ("second", whole[1]), ("other", whole[2])]),
            ("The top two alone", "100 squares = only the first and second",
             [("first", pair[0]), ("second", pair[1])])]):
        x = 70 + k * 570
        b += T(x, 120, title, 17, INK, weight=700, font=SERIF) + T(x, 140, sub, 12.5, STONE)
        b += waffle(x, 160, counts)
        lx = x + 300
        b += rect(lx, 172, 18, 18, RED) + T(lx + 28, 186, f"1st  {f}", 14, RED, weight=700)
        b += T(lx + 28, 204, f"{counts[0][1]} squares", 12.5, INK)
        b += rect(lx, 232, 18, 18, BLUE) + line(lx + 3, 247, lx + 15, 235, PAPER, 2)
        b += T(lx + 28, 246, f"2nd  {s2}", 14, BLUE, weight=700)
        b += T(lx + 28, 264, f"{counts[1][1]} squares", 12.5, INK)
        if len(counts) == 3:
            b += rect(lx + 0.75, 292.75, 16.5, 16.5, PAPER, GRAPHITE, 1.5)
            b += T(lx + 28, 306, "The other ten", 14, INK, weight=700) + T(lx + 28, 324, f"{counts[2][1]} squares", 12.5, INK)
        else:
            b += T(lx, 306, f'"{counts[0][1]}% {f},', 15, INK, weight=700, font=SERIF)
            b += T(lx, 326, f'{counts[1][1]}% {s2}"', 15, INK, weight=700, font=SERIF)
    b += T(70, 470, f"{text_name(rec)}. Label: {rec['label']}. Top score {rec['top']:.0f} of 100. "
                    "One square is one point of share. Squares are counted, so no angle or area has to be judged.",
           12.5, STONE)
    cap = (f"Data: {rec['origin']}. Middle of three readings, scaled to 100 and rounded to whole squares "
           "(largest remainder).")
    return doc(w, h, "A blend you can count: the waffle chart",
               "The plain-words split. Left: this much of everything. Right: the two-way recipe.", b, cap,
               not rec["real"])


def chart_f2(brand, recs, real):
    w, h = 1200, 720
    mean = {a: sum(r["scores"][a] for r in recs) / len(recs) for a in FIXED}
    top = sorted(FIXED, key=lambda a: (-mean[a], ORDER.index(a)))[:3]
    side = 440
    ax, ay = 300, 150                                   # top corner
    bx, by = ax - side / 2, ay + side * math.sqrt(3) / 2   # left
    cx, cy = ax + side / 2, by                          # right
    corners = [(ax, ay), (bx, by), (cx, cy)]
    pos = lambda p: (sum(p[i] * corners[i][0] for i in range(3)), sum(p[i] * corners[i][1] for i in range(3)))
    b = f'<polygon points="{n(ax)},{n(ay)} {n(bx)},{n(by)} {n(cx)},{n(cy)}" fill="{WHITE}" stroke="{INK}" stroke-width="1.5"/>\n'
    for t in (0.2, 0.4, 0.6, 0.8):
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            p, q = [0, 0, 0], [0, 0, 0]
            p[i], p[j] = t, 1 - t
            q[i], q[k] = t, 1 - t
            (x1, y1), (x2, y2) = pos(p), pos(q)
            b += line(x1, y1, x2, y2, RULE, 1)
    centre = pos([1 / 3.0] * 3)
    b += line(centre[0] - 6, centre[1], centre[0] + 6, centre[1], GRAPHITE, 1.2)
    b += line(centre[0], centre[1] - 6, centre[0], centre[1] + 6, GRAPHITE, 1.2)
    b += T(ax, ay - 30, top[0], 15, INK, "middle", 700, SERIF) + T(ax, ay - 13, "100% here", 11, STONE, "middle")
    b += T(bx, by + 24, top[1], 15, INK, "middle", 700, SERIF) + T(bx, by + 40, "100% here", 11, STONE, "middle")
    b += T(cx, cy + 24, top[2], 15, INK, "middle", 700, SERIF) + T(cx, cy + 40, "100% here", 11, STONE, "middle")
    b += T(centre[0], by + 74, "The cross is an even three-way split. Grid lines are 20% steps.", 12, STONE, "middle")
    lx, ly = 640, 150
    b += T(lx, ly - 24, "Each numbered dot is one text", 14, INK, weight=700)
    b += T(lx, ly - 6, f"{top[0]} / {top[1]} / {top[2]}, as % of the three, then how much of the whole blend they cover",
           11.5, STONE)
    placed = []
    dated = all(r["kind"] == "time" for r in recs)
    if dated:
        path = []
        for rec in recs:
            three = [rec["scores"][a] for a in top]
            path.append(pos([v / (sum(three) or 1) for v in three]))
        b += (f'<polyline points="{" ".join(n(x) + "," + n(y) for x, y in path)}" fill="none" '
              f'stroke="{GRAPHITE}" stroke-width="1.5"/>\n')
        b += T(centre[0], by + 92, "The line joins the texts in date order, 1 first.", 12, STONE, "middle")
    for k, rec in enumerate(recs):
        three = [rec["scores"][a] for a in top]
        tot = sum(three) or 1
        p = [v / tot for v in three]
        x, y = pos(p)
        dx, dy = 10, -8
        for (qx, qy) in placed:                          # nudge labels of dots that sit close together
            if abs(qx - x) < 16 and abs(qy - y) < 14:
                dx, dy = -10 - 8 * (k > 9), 16
        placed.append((x, y))
        b += f'<circle cx="{n(x)}" cy="{n(y)}" r="5.5" fill="{INK}" stroke="{PAPER}" stroke-width="1.5"/>\n'
        b += T(x + dx, y + dy, str(k + 1), 12.5, INK, "start" if dx > 0 else "end", 700, halo=True)
        cover = 100.0 * tot / rec["total"]
        what = (fmt_date(rec["date"]) if rec["kind"] == "time" else rec["genre"]) or fmt_date(rec["date"])
        if rec["kind"] == "time" and rec.get("genre"):
            what += ", " + rec["genre"]
        yy = ly + 22 + k * 30
        b += T(lx, yy, f"{k + 1}", 12.5, INK, weight=700)
        b += T(lx + 26, yy, what[:44], 12.5, INK)
        b += T(lx + 26, yy + 14, f"{100 * p[0]:.0f} / {100 * p[1]:.0f} / {100 * p[2]:.0f}   "
                                 f"covers {cover:.0f}% of the blend, top score {rec['top']:.0f}", 11.5, STONE)
    cap = (f"Data: {recs[0]['origin']}, {len(recs)} texts for {brand}. Corners are the brand's three strongest "
           "archetypes by mean middle score. The other nine are left out, so read the cover figure.")
    return doc(w, h, f"{brand}: where each text sits among its top three",
               "Ternary plot. A dot near a corner is mostly that archetype. A dot in the middle is in thirds.",
               b, cap, not real)


# ---------------------------------------------------------------- by genre and dot-range

def chart_g(brand, recs, real):
    cw, rh = 78, 52
    x0, y0 = 220, 170
    w, h = x0 + 12 * cw + 40, y0 + len(recs) * rh + 110
    b = ""
    for k, (g, _) in enumerate(GROUPS):
        gx = x0 + k * 3 * cw
        b += line(gx + 4, y0 - 44, gx + 3 * cw - 8, y0 - 44, GRAPHITE, 1)
        b += T(gx + 4, y0 - 50, g.upper(), 10.5, STONE, weight=600, extra=' letter-spacing="1"')
    for i, a in enumerate(ORDER):
        b += T(x0 + i * cw + 2, y0 - 22, a, 12.5, INK, weight=600)
        b += T(x0 + i * cw + 2, y0 - 8, "0", 9, STONE) + T(x0 + i * cw + cw - 14, y0 - 8, "100", 9, STONE, "end")
    span = cw - 16
    for r, rec in enumerate(recs):
        y = y0 + r * rh
        b += line(32, y, w - 32, y, RULE, 1)
        name = rec["genre"] or fmt_date(rec["date"])
        b += T(32, y + 22, name[:28], 13, INK, weight=700)
        b += T(32, y + 38, f"{rec['label']}, {fmt_date(rec['date'])}", 10.5, STONE)
        for i, a in enumerate(ORDER):
            cx0 = x0 + i * cw + 2
            cy = y + 20
            b += line(cx0, cy, cx0 + span, cy, RULE, 1)
            b += line(cx0 + span / 2, cy - 4, cx0 + span / 2, cy + 4, RULE, 1)
            lo, hi, v = rec["score_min"][a], rec["score_max"][a], rec["scores"][a]
            b += line(cx0 + span * lo / 100, cy, cx0 + span * hi / 100, cy, INK, 2.2)
            pos_in = rec["rank"].index(a)
            col = RED if pos_in == 0 else BLUE if pos_in == 1 else GRAPHITE
            px = cx0 + span * v / 100
            if pos_in == 1:
                b += rect(px - 4.5, cy - 4.5, 9, 9, col, PAPER, 1)
            else:
                b += f'<circle cx="{n(px)}" cy="{n(cy)}" r="{5 if pos_in == 0 else 3.6}" fill="{col}" stroke="{PAPER}" stroke-width="1"/>\n'
            tag = "1st " if pos_in == 0 else "2nd " if pos_in == 1 else ""
            b += T(cx0, y + 40, f"{tag}{v:.0f}", 11, col if pos_in < 2 else STONE, weight=700 if pos_in < 2 else 400)
    yb = y0 + len(recs) * rh
    b += line(32, yb, w - 32, yb, RULE, 1)
    b += T(32, yb + 26, "Each cell: a 0 to 100 scale with a tick at 50. Dot = middle of three readings. "
                        "Black bar = lowest to highest reading. Round red dot = first, square blue = second.",
           12, STONE)
    cap = (f"Data: {recs[0]['origin']}, {len(recs)} texts for {brand}, one per kind of copy. "
           "Independent scores, not shares.")
    return doc(w, h, f"{brand}: the same brand in different kinds of copy",
               "One row per genre. Read across a row for that text's blend, down a column for one archetype.",
               b, cap, not real)


def chart_h(rec):
    w, h = 1200, 700
    x0, x1, y0, rh = 300, 900, 130, 38
    xv = lambda v: x0 + (x1 - x0) * v / 100.0
    b = ""
    for v in (0, 25, 50, 75, 100):
        b += line(xv(v), y0 - 8, xv(v), y0 + 12 * rh, STONE if v == 50 else RULE, 1, "4 3" if v == 50 else None)
        b += T(xv(v), y0 - 14, str(v), 11, STONE, "middle")
    b += T(xv(50), y0 - 30, "50: the floor for a lead", 11, STONE, "middle")
    for k, (g, members) in enumerate(GROUPS):
        ya, yb = y0 + k * 3 * rh + 6, y0 + (k + 1) * 3 * rh - 6
        b += line(48, ya, 48, yb, GRAPHITE, 1.5)
        b += T(58, (ya + yb) / 2 + 4, g, 12, STONE, weight=600)
    for i, a in enumerate(ORDER):
        y = y0 + i * rh + rh / 2
        if i % 3 == 0 and i:
            b += line(48, y0 + i * rh, x1 + 250, y0 + i * rh, RULE, 1)
        pos_in = rec["rank"].index(a)
        col = RED if pos_in == 0 else BLUE if pos_in == 1 else INK
        tag = "1st  " if pos_in == 0 else "2nd  " if pos_in == 1 else ""
        b += T(x0 - 16, y + 5, f"{tag}{a}", 14, col, "end", 700 if pos_in < 2 else 400)
        lo, hi, v = rec["score_min"][a], rec["score_max"][a], rec["scores"][a]
        b += rect(xv(lo), y - 4, max(xv(hi) - xv(lo), 1.5), 8, STONE)
        if rec.get("each"):
            for r in rec["each"]:
                b += line(xv(r[a]), y - 9, xv(r[a]), y + 9, INK, 1.4)
        if pos_in == 1:
            b += rect(xv(v) - 6, y - 6, 12, 12, BLUE, PAPER, 1.5)
        else:
            b += f'<circle cx="{n(xv(v))}" cy="{n(y)}" r="{7 if pos_in == 0 else 5.5}" fill="{RED if pos_in == 0 else INK}" stroke="{PAPER}" stroke-width="1.5"/>\n'
        b += T(x1 + 24, y + 5, f"{v:.0f}", 14, col, weight=700)
        b += T(x1 + 60, y + 5, f"range {lo:.0f} to {hi:.0f}" + ("  (wide)" if hi - lo >= GAP else ""), 12, STONE)
    yb = y0 + 12 * rh + 30
    firsts = sorted(set(max(ORDER, key=lambda a: (r[a], -ORDER.index(a))) for r in rec["each"])) if rec.get("each") else []
    note = (f"The three readings put {', '.join(firsts)} first in turn. " if len(firsts) > 1 else
            "All three readings agree on the first archetype. " if firsts else "")
    b += T(48, yb, note + "Dot = middle reading. Gray bar = lowest to highest. Thin ticks = each reading. "
                          "A range of 15 or more is marked wide.", 12.5, STONE)
    cap = (f"Data: {rec['origin']}. {text_name(rec)}, captured {fmt_date(rec['date'])}. "
           "Twelve independent scores, 0 to 100. Nothing is scaled to add to 100.")
    return doc(w, h, "The honest companion: twelve scores with their ranges",
               f"{text_name(rec)}. Label from the middle scores: {rec['label']}. Position on one shared scale, "
               "the easiest thing to judge.", b, cap, not rec["real"])


def chart_order(rec):
    w, h = 1280, 670
    smax = nice_max(max(rec["shares"].values()))
    b = ""
    for k, (title, order) in enumerate([("The fixed list order, drawn round a circle", FIXED),
                                        ("The recommended chart order: grouped by motivation", ORDER)]):
        cx = 330 + k * 620
        b += T(cx, 112, title, 15.5, INK, "middle", 700, SERIF)
        b += rose(cx, 360, 170, rec, smax, order=order, ranges=False, quadrants=(order == ORDER))
    f1, f2 = rec["rank"][0], rec["rank"][1]
    b += T(640, 606, f"Same text, same numbers. On the left {f1} and {f2} sit apart. On the right they share "
                     f"one quarter ({GROUP_OF[f1]}): a lean you can see.", 12.5, STONE, "middle")
    cap = f"Data: {rec['origin']}. {text_name(rec)}. Shares of the middle scores."
    return doc(w, h, "Why the order round the wheel matters",
               "Six archetypes keep their slot (Innocent, Lover, Jester, Caregiver, Creator, Ruler). Six move.",
               b, cap, not rec["real"])


# ---------------------------------------------------------------- explorer.html

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Jung AI blend explorer</title>
<style>
:root{--ink:#1C1C1C;--paper:#FAF7F2;--red:#8C1D18;--blue:#1F4E79;--stone:#5F5A54;--graphite:#8A877F;--rule:#D9D6CF}
*{box-sizing:border-box}
[hidden]{display:none!important}
body{margin:0;background:var(--paper);color:var(--ink);font-family:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:16px;line-height:1.5}
main{max-width:1100px;margin:0 auto;padding:24px 16px 64px}
h1,h2{font-family:"Source Serif 4","Source Serif Pro",Georgia,"Times New Roman",serif;line-height:1.2;margin:0 0 8px}
h1{font-size:28px}h2{font-size:20px;margin-top:28px}
p{margin:0 0 12px;max-width:70ch}
.note{color:var(--stone);font-size:14px}
form{display:flex;flex-wrap:wrap;gap:16px;margin:20px 0;padding:16px;background:#fff;border:1px solid var(--rule)}
label{display:flex;flex-direction:column;font-size:13px;font-weight:600;gap:4px}
select,button{font:inherit;padding:8px 10px;border:1px solid var(--stone);background:#fff;color:var(--ink);border-radius:2px;min-height:40px}
button{cursor:pointer;align-self:flex-end}
select:focus-visible,button:focus-visible,a:focus-visible,.scroll:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
figure{margin:0;background:#fff;border:1px solid var(--rule);padding:8px}
figure svg{display:block;width:100%;height:auto}
figcaption{font-size:14px;color:var(--stone);padding:8px}
.warn{border-left:4px solid var(--red);padding:8px 12px;background:#fff;font-weight:600}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px;font-variant-numeric:tabular-nums;background:#fff}
caption{text-align:left;font-weight:600;padding:8px 0}
th,td{border:1px solid var(--rule);padding:6px 8px;text-align:right;white-space:nowrap}
th:first-child,td:first-child{text-align:left}
thead th{background:var(--paper)}
a{color:var(--blue)}
</style>
</head>
<body>
<main>
<h1>Jung AI blend explorer</h1>
<p>Pick a brand and a chart. Every chart has the same numbers in a table under it. The twelve archetypes
always sit in the same order: Independence, Mastery, Belonging, Stability.</p>
<p class="note">Shares are the twelve independent scores scaled to add to 100. A share says how the blend
splits. It does not say how strong the signal is, so the top score is always shown too.</p>
<form id="controls" onsubmit="return false">
<label for="brand">Brand<select id="brand"></select></label>
<label for="chart">Chart<select id="chart">
<option value="rose">Rose (polar area), one text</option>
<option value="dots">Dots and ranges, one text</option>
<option value="radial">Radial time, all texts</option>
<option value="stack">Stacked shares, all texts</option>
<option value="bump">Bump chart of rank, all texts</option>
</select></label>
<label for="text" id="textlabel">Text<select id="text"></select></label>
<button type="button" id="prev">Previous text</button>
<button type="button" id="next">Next text</button>
</form>
<p id="status" role="status" aria-live="polite" class="note"></p>
<figure><div id="chartbox"></div><figcaption id="cap"></figcaption></figure>
<h2 id="tabletitle">The numbers</h2>
<div class="scroll" tabindex="0" role="region" aria-labelledby="tabletitle" id="tablebox"></div>
</main>
<script id="data" type="application/json">__DATA__</script>
<script>
(function(){
"use strict";
var D = JSON.parse(document.getElementById("data").textContent);
var O = D.order, C = {ink:"#1C1C1C",paper:"#FAF7F2",red:"#8C1D18",blue:"#1F4E79",stone:"#5F5A54",graphite:"#8A877F",rule:"#D9D6CF"};
var SANS = "Inter,'Helvetica Neue',Helvetica,Arial,sans-serif";
function $(id){return document.getElementById(id);}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function f(v){return (Math.round(v*10)/10).toString();}
function P(cx,cy,r,deg){var a=deg*Math.PI/180;return [cx+r*Math.sin(a),cy-r*Math.cos(a)];}
function T(x,y,s,o){o=o||{};return '<text x="'+f(x)+'" y="'+f(y)+'" font-size="'+(o.size||12)+'" fill="'+(o.fill||C.ink)+'" text-anchor="'+(o.anchor||"start")+'" font-weight="'+(o.weight||400)+'" font-family="'+SANS+'"'+(o.halo?' stroke="'+C.paper+'" stroke-width="3.5" paint-order="stroke"':'')+(o.extra||'')+'>'+esc(s)+'</text>';}
function L(x1,y1,x2,y2,st,w,dash){return '<line x1="'+f(x1)+'" y1="'+f(y1)+'" x2="'+f(x2)+'" y2="'+f(y2)+'" stroke="'+(st||C.rule)+'" stroke-width="'+(w||1)+'"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>';}
function R(x,y,w,h,fill,st,sw,extra){return '<rect x="'+f(x)+'" y="'+f(y)+'" width="'+f(Math.max(w,0))+'" height="'+f(Math.max(h,0))+'" fill="'+fill+'"'+(st?' stroke="'+st+'" stroke-width="'+(sw||1)+'"':'')+(extra||'')+'/>';}
function wedge(cx,cy,r0,r1,a0,a1){var p1=P(cx,cy,r1,a0),p2=P(cx,cy,r1,a1);
  if(r0<=0)return "M"+f(cx)+","+f(cy)+" L"+f(p1[0])+","+f(p1[1])+" A"+f(r1)+","+f(r1)+" 0 0 1 "+f(p2[0])+","+f(p2[1])+" Z";
  var p3=P(cx,cy,r0,a1),p4=P(cx,cy,r0,a0);
  return "M"+f(p4[0])+","+f(p4[1])+" L"+f(p1[0])+","+f(p1[1])+" A"+f(r1)+","+f(r1)+" 0 0 1 "+f(p2[0])+","+f(p2[1])+" L"+f(p3[0])+","+f(p3[1])+" A"+f(r0)+","+f(r0)+" 0 0 0 "+f(p4[0])+","+f(p4[1])+" Z";}
function mix(t){t=Math.max(0,Math.min(1,t));var a=[250,247,242],b=[28,28,28];return "rgb("+a.map(function(v,i){return Math.round(v+(b[i]-v)*t);}).join(",")+")";}
function niceMax(v){var m=[20,25,30,40,50,60,80,100];for(var i=0;i<m.length;i++)if(v<=m[i])return m[i];return 100;}
function rank(t){return O.map(function(a,i){return i;}).sort(function(a,b){return t.scores[b]-t.scores[a]||a-b;});}
function topScore(t){return Math.max.apply(null,t.scores);}
function sum(a){return a.reduce(function(x,y){return x+y;},0);}
function tname(t){return t.when+(t.genre?", "+t.genre:"");}
function series(b){var tm=b.texts.filter(function(t){return t.kind==="time";});
  if(tm.length>=2)return {items:tm,how:"in date order"};
  var g=b.texts.filter(function(t){return t.kind==="genre";});
  if(g.length>=2)return {items:g,how:"by kind of copy (not a time series)"};
  return {items:[],how:""};}
function topMean(items){var m=O.map(function(a,i){return sum(items.map(function(t){return t.shares[i];}))/items.length;});
  return O.map(function(a,i){return i;}).sort(function(a,b){return m[b]-m[a]||a-b;}).slice(0,3);}
function wrap(w,h,title,body,real){
  var wm=real?"":'<text x="'+w/2+'" y="'+h/2+'" font-size="'+Math.round(w/22)+'" font-weight="700" fill="'+C.red+'" fill-opacity="0.3" text-anchor="middle" font-family="'+SANS+'" transform="rotate(-14 '+w/2+' '+h/2+')">'+esc(D.watermark)+'</text>';
  return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+w+' '+h+'" role="img" aria-label="'+esc(title)+'. The table below has every number.">'+R(0,0,w,h,C.paper)+body+wm+'</svg>';}

function rose(b,t){
  var w=900,h=640,cx=450,cy=320,Rr=210,rk=rank(t),smax=niceMax(Math.max.apply(null,t.shares.concat(t.smax)));
  var rr=function(s){return Rr*Math.sqrt(Math.max(s,0)/smax);},s="";
  var rings=[5,10,20,40,60,80].filter(function(v){return v<smax;}).concat([smax]);
  rings.forEach(function(v){s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+f(rr(v))+'" fill="none" stroke="'+C.rule+'"/>';});
  for(var i=0;i<12;i++){var p=P(cx,cy,Rr,i*30);s+=L(cx,cy,p[0],p[1],i%3===0?C.graphite:C.rule,1);}
  O.forEach(function(a,i){var col=i===rk[0]?C.red:i===rk[1]?C.blue:C.graphite;
    if(t.shares[i]>0)s+='<path d="'+wedge(cx,cy,0,rr(t.shares[i]),i*30,i*30+30)+'" fill="'+col+'" stroke="'+C.paper+'" stroke-width="1.2"/>';});
  O.forEach(function(a,i){var lo=rr(t.smin[i]),hi=rr(Math.min(t.smax[i],smax)),mid=i*30+15;if(hi-lo<0.6)return;
    var p1=P(cx,cy,lo,mid),p2=P(cx,cy,hi,mid),dx=Math.cos(mid*Math.PI/180)*4,dy=Math.sin(mid*Math.PI/180)*4;
    [[C.paper,4],[C.ink,1.6]].forEach(function(z){s+=L(p1[0],p1[1],p2[0],p2[1],z[0],z[1]);
      [p1,p2].forEach(function(q){s+=L(q[0]-dx,q[1]-dy,q[0]+dx,q[1]+dy,z[0],z[1]);});});});
  rings.forEach(function(v){s+=T(cx+3,cy-rr(v)-3,v+"%",{size:10.5,fill:C.stone,halo:true});});
  O.forEach(function(a,i){var mid=i*30+15,p=P(cx,cy,Rr+16,mid),sn=Math.sin(mid*Math.PI/180),cs=Math.cos(mid*Math.PI/180);
    var an=sn>0?"start":"end",y=p[1]+(Math.abs(cs)<0.5?4:(p[1]<cy?-6:12)),pct=Math.round(t.shares[i])+"%";
    if(i===rk[0]){s+=T(p[0],y,"1st  "+a,{size:14,fill:C.red,anchor:an,weight:700})+T(p[0],y+16,pct,{size:13,fill:C.red,anchor:an,weight:700});}
    else if(i===rk[1]){s+=T(p[0],y,"2nd  "+a,{size:14,fill:C.blue,anchor:an,weight:700})+T(p[0],y+16,pct,{size:13,fill:C.blue,anchor:an,weight:700});}
    else{s+=T(p[0],y,a,{size:13,anchor:an})+T(p[0],y+15,pct,{size:12,fill:C.stone,anchor:an});}});
  s+=T(24,30,b.name+": "+tname(t),{size:15,weight:700})+T(24,50,"Label "+t.label+". Top score "+Math.round(topScore(t))+" of 100.",{size:12.5,fill:C.stone});
  s+=R(24,62,200,8,"#fff",C.rule)+R(24,62,2*topScore(t),8,C.ink)+L(124,59,124,73,C.stone,1.2);
  return {svg:wrap(w,h,"Rose chart of "+b.name+", "+tname(t),s,t.real),
    cap:"Sector area is the share of the blend (radius is its square root). The black bar in a sector is the range across three readings. The bar at top left is signal strength: the top score, with a mark at 50."};}

function dots(b,t){
  var w=900,h=560,x0=210,x1=700,y0=90,rh=36,rk=rank(t),s="";
  var xv=function(v){return x0+(x1-x0)*v/100;};
  [0,25,50,75,100].forEach(function(v){s+=L(xv(v),y0-8,xv(v),y0+12*rh,v===50?C.stone:C.rule,1,v===50?"4 3":null)+T(xv(v),y0-14,v,{size:11,fill:C.stone,anchor:"middle"});});
  O.forEach(function(a,i){var y=y0+i*rh+rh/2,pos=rk.indexOf(i),col=pos===0?C.red:pos===1?C.blue:C.ink;
    if(i%3===0&&i)s+=L(20,y0+i*rh,w-20,y0+i*rh,C.rule,1);
    s+=T(x0-14,y+5,(pos===0?"1st  ":pos===1?"2nd  ":"")+a,{size:14,fill:col,anchor:"end",weight:pos<2?700:400});
    s+=R(xv(t.min[i]),y-4,Math.max(xv(t.max[i])-xv(t.min[i]),1.5),8,C.stone);
    if(pos===1)s+=R(xv(t.scores[i])-6,y-6,12,12,C.blue,C.paper,1.5);
    else s+='<circle cx="'+f(xv(t.scores[i]))+'" cy="'+y+'" r="'+(pos===0?7:5.5)+'" fill="'+(pos===0?C.red:C.ink)+'" stroke="'+C.paper+'" stroke-width="1.5"/>';
    s+=T(x1+20,y+5,Math.round(t.scores[i]),{size:14,fill:col,weight:700})+T(x1+54,y+5,"range "+Math.round(t.min[i])+" to "+Math.round(t.max[i]),{size:12,fill:C.stone});});
  s+=T(24,30,b.name+": "+tname(t),{size:15,weight:700})+T(24,50,"Twelve independent scores, 0 to 100. Label "+t.label+".",{size:12.5,fill:C.stone});
  return {svg:wrap(w,h,"Dot and range chart of "+b.name+", "+tname(t),s,t.real),
    cap:"Dot = middle of three readings. Gray bar = lowest to highest reading. Round red = first, square blue = second. The dashed line at 50 is the floor for a lead."};}

function needSeries(b){return '<p class="warn">'+esc(b.name)+' has one scored text here, so there is nothing to compare across. Pick a brand marked "several texts", or use the rose or the dots.</p>';}

function radial(b){
  var se=series(b),it=se.items;if(!it.length)return {svg:needSeries(b),cap:""};
  var w=900,h=640,cx=450,cy=330,r0=54,Rr=230,gap=24,span=(360-gap)/12,ring=(Rr-r0)/it.length,s="";
  var vmax=Math.max.apply(null,it.map(function(t){return Math.max.apply(null,t.shares);}));
  it.forEach(function(t,k){var ra=r0+k*ring,rb=ra+ring,rk=rank(t);
    O.forEach(function(a,i){var a0=gap/2+i*span;s+='<path d="'+wedge(cx,cy,ra,rb,a0,a0+span)+'" fill="'+mix(0.04+0.86*t.shares[i]/vmax)+'" stroke="'+C.paper+'"/>';});
    [[rk[0],C.red,null],[rk[1],C.blue,"5 3"]].forEach(function(z){var a0=gap/2+z[0]*span,d=wedge(cx,cy,ra+1.5,rb-1.5,a0+0.8,a0+span-0.8);
      s+='<path d="'+d+'" fill="none" stroke="'+C.paper+'" stroke-width="4.5"/><path d="'+d+'" fill="none" stroke="'+z[1]+'" stroke-width="2.5"'+(z[2]?' stroke-dasharray="'+z[2]+'"':'')+'/>';});
    s+=T(cx,cy-(ra+rb)/2+4,k+1,{size:10.5,weight:700,anchor:"middle"});});
  O.forEach(function(a,i){var mid=gap/2+(i+0.5)*span,p=P(cx,cy,Rr+14,mid),sn=Math.sin(mid*Math.PI/180);
    s+=T(p[0],p[1]+4,a,{size:12.5,anchor:sn>0.2?"start":sn<-0.2?"end":"middle"});});
  s+=T(24,30,b.name+": radial heatmap, "+se.how,{size:15,weight:700})+T(24,50,"Ring 1 (inside) is the first row of the table. Darker = larger share.",{size:12.5,fill:C.stone});
  return {svg:wrap(w,h,"Radial heatmap for "+b.name,s,it[0].real),
    cap:"Rings are texts "+se.how+", sectors are archetypes, shade is share. Solid outline = first archetype of that text, dashed = second. Outer rings are larger, so they look heavier than they are; the table is the fair version."};}

function stack(b){
  var se=series(b),it=se.items;if(!it.length)return {svg:needSeries(b),cap:""};
  var w=900,h=600,x0=70,x1=660,y0=170,y1=470,tp=topMean(it),s="",m=it.length,step=(x1-x0)/m,bw=Math.min(54,step*0.7);
  var fills=[C.red,C.blue,C.stone,C.rule],yv=function(v){return y1-(y1-y0)*v/100;};
  s+=T(x0,74,"Signal strength: top score (mark at 50)",{size:12,weight:700});
  s+=L(x0,130,x1,130,C.graphite,1)+L(x0,105,x1,105,C.stone,1,"4 3");
  [0,25,50,75,100].forEach(function(v){s+=T(x0-8,yv(v)+4,v+"%",{size:10.5,fill:C.stone,anchor:"end"})+L(x0-4,yv(v),x1,yv(v),C.rule,1);});
  it.forEach(function(t,k){var x=x0+step*(k+0.5),vals=tp.map(function(i){return t.shares[i];});vals.push(100-sum(vals));
    var tv=topScore(t);s+=R(x-5,130-tv/2,10,tv/2,C.ink)+T(x,130-tv/2-4,Math.round(tv),{size:10.5,anchor:"middle"});
    var c=0;vals.forEach(function(v,j){s+=R(x-bw/2,yv(c+v),bw,(y1-y0)*v/100,fills[j],C.paper,1.5);
      if(j===1)s+=L(x-bw/2+3,yv(c)-3,x-bw/2+11,yv(c)-11,C.paper,1.6);
      if(j<3&&v>=7)s+=T(x,yv(c+v/2)+4,Math.round(v),{size:11,fill:C.paper,weight:700,anchor:"middle"});c+=v;});
    s+=T(x,y1+16,k+1,{size:11,weight:700,anchor:"middle"});
    s+=T(x+4,y1+30,t.when,{size:10.5,anchor:"end",extra:' transform="rotate(-40 '+f(x+4)+' '+(y1+30)+')"'});});
  ["1st  "+O[tp[0]],"2nd  "+O[tp[1]],"3rd  "+O[tp[2]],"Other nine together"].forEach(function(n,j){var y=200+j*34;
    s+=R(x1+30,y-13,16,16,fills[j],j===3?C.graphite:null)+(j===1?L(x1+33,y,x1+43,y-10,C.paper,1.6):"")+T(x1+54,y,n,{size:13,weight:700,fill:[C.red,C.blue,C.stone,C.stone][j]});});
  s+=T(24,30,b.name+": shares "+se.how,{size:15,weight:700})+T(24,50,"Each bar adds to 100%. First, second, third by mean share over all texts.",{size:12.5,fill:C.stone});
  return {svg:wrap(w,h,"Stacked shares for "+b.name,s,it[0].real),
    cap:"One bar per text "+se.how+". Only the three largest archetypes by mean share are named; the other nine are one pale band. Black bars above show the top score of each text. The second band also carries a small diagonal mark."};}

function bump(b){
  var se=series(b),it=se.items;if(!it.length)return {svg:needSeries(b),cap:""};
  var w=900,h=560,x0=160,x1=700,y0=90,step=33,m=it.length,tp=topMean(it),s="";
  var xs=it.map(function(t,k){return x0+k*(x1-x0)/Math.max(m-1,1);}),yr=function(r){return y0+r*step;};
  var rks=it.map(rank),st={};st[tp[0]]=[C.red,3.5,null];st[tp[1]]=[C.blue,3.5,"9 4"];st[tp[2]]=[C.ink,3,"2 4"];
  for(var r=0;r<12;r++)s+=L(x0,yr(r),x1,yr(r),C.rule,1)+T(20,yr(r)+4,r+1,{size:11,fill:C.stone});
  [false,true].forEach(function(pass){O.forEach(function(a,i){if((tp.indexOf(i)>=0)!==pass)return;
    var z=st[i]||[C.graphite,1.3,null],pts=it.map(function(t,k){return f(xs[k])+","+f(yr(rks[k].indexOf(i)));}).join(" ");
    if(pass)s+='<polyline points="'+pts+'" fill="none" stroke="'+C.paper+'" stroke-width="'+(z[1]+3)+'"/>';
    s+='<polyline points="'+pts+'" fill="none" stroke="'+z[0]+'" stroke-width="'+z[1]+'" stroke-linejoin="round"'+(z[2]?' stroke-dasharray="'+z[2]+'"':'')+'/>';
    it.forEach(function(t,k){s+='<circle cx="'+f(xs[k])+'" cy="'+f(yr(rks[k].indexOf(i)))+'" r="'+(pass?4.5:3)+'" fill="'+z[0]+'" stroke="'+C.paper+'" stroke-width="1.2"/>';});});});
  O.forEach(function(a,i){var hot=tp.indexOf(i)>=0,col=hot?st[i][0]:C.ink;
    s+=T(x0-12,yr(rks[0].indexOf(i))+4,a,{size:12.5,fill:col,anchor:"end",weight:hot?700:400});
    s+=T(x1+12,yr(rks[m-1].indexOf(i))+4,a+"  "+Math.round(it[m-1].shares[i])+"%",{size:12.5,fill:col,weight:hot?700:400});});
  it.forEach(function(t,k){s+=T(xs[k],y0-16,k+1,{size:11,weight:700,anchor:"middle"});});
  s+=T(24,30,b.name+": rank "+se.how,{size:15,weight:700})+T(24,50,"Rank 1 is the strongest archetype in that text. Column numbers match the table rows.",{size:12.5,fill:C.stone});
  return {svg:wrap(w,h,"Bump chart of rank for "+b.name,s,it[0].real),
    cap:"Lines show rank only, not size. Highlighted: the three largest by mean share (solid, dashed, dotted). Ties keep wheel order."};}

function table(head,rows,cap){var s='<table><caption>'+esc(cap)+'</caption><thead><tr>'+head.map(function(h){return '<th scope="col">'+esc(h)+'</th>';}).join("")+'</tr></thead><tbody>';
  rows.forEach(function(r){s+='<tr>'+r.map(function(c,i){return i?'<td>'+esc(c)+'</td>':'<th scope="row">'+esc(c)+'</th>';}).join("")+'</tr>';});return s+'</tbody></table>';}
function oneTable(b,t){var rk=rank(t);return table(["Archetype","Group","Rank","Middle score","Lowest","Highest","Share %"],
  O.map(function(a,i){return [a,D.groupOf[a],rk.indexOf(i)+1,Math.round(t.scores[i]),Math.round(t.min[i]),Math.round(t.max[i]),t.shares[i].toFixed(1)];}),
  b.name+", "+tname(t)+". Label "+t.label+". Source: "+t.origin);}
function manyTable(b,mode){var it=series(b).items;if(!it.length)return "";
  var rows=it.map(function(t,k){var rk=rank(t);return [(k+1)+". "+tname(t)].concat(O.map(function(a,i){return mode==="rank"?rk.indexOf(i)+1:t.shares[i].toFixed(0);})).concat([Math.round(topScore(t)),t.label]);});
  return table(["Text"].concat(O).concat(["Top score","Label"]),rows,b.name+": "+(mode==="rank"?"rank of each archetype (1 = strongest)":"share of the blend, %")+". Source: "+it[0].origin);}

function draw(){
  var b=D.brands[+$("brand").value],kind=$("chart").value,single=(kind==="rose"||kind==="dots");
  $("textlabel").hidden=$("prev").hidden=$("next").hidden=!single;
  var t=b.texts[+$("text").value]||b.texts[0],out;
  if(kind==="rose")out=rose(b,t);else if(kind==="dots")out=dots(b,t);else if(kind==="radial")out=radial(b);else if(kind==="stack")out=stack(b);else out=bump(b);
  $("chartbox").innerHTML=out.svg;$("cap").textContent=out.cap;
  $("tablebox").innerHTML=single?oneTable(b,t):manyTable(b,kind==="bump"?"rank":"share");
  $("status").textContent=(b.real?"Real data. ":D.watermark+". ")+"Showing "+$("chart").selectedOptions[0].textContent+" for "+b.name+(single?", "+tname(t):"")+".";
  try{history.replaceState(null,"","#"+[$("brand").value,kind,$("text").value].join(","));}catch(e){}
}
function fillTexts(){var b=D.brands[+$("brand").value];$("text").innerHTML=b.texts.map(function(t,i){return '<option value="'+i+'">'+esc(tname(t))+'</option>';}).join("");}
function stepText(d){var s=$("text"),n=s.options.length;s.selectedIndex=(s.selectedIndex+d+n)%n;draw();}
$("brand").innerHTML=D.brands.map(function(b,i){return '<option value="'+i+'">'+esc(b.name+(b.texts.length>1?" (several texts)":"")+(b.real?"":" (ILLUSTRATIVE)"))+'</option>';}).join("");
(function(){var h=location.hash.slice(1).split(",");if(h.length===3&&D.brands[+h[0]]){$("brand").value=h[0];fillTexts();$("chart").value=h[1];if(!$("chart").value)$("chart").value="rose";$("text").value=h[2];if($("text").selectedIndex<0)$("text").selectedIndex=0;}else{fillTexts();}})();
$("brand").addEventListener("change",function(){fillTexts();draw();});
$("chart").addEventListener("change",draw);$("text").addEventListener("change",draw);
$("prev").addEventListener("click",function(){stepText(-1);});$("next").addEventListener("click",function(){stepText(1);});
draw();
})();
</script>
</body>
</html>
"""


def explorer_data(brands):
    out = []
    for name, recs in brands:
        texts = []
        for r in recs:
            texts.append({
                "kind": r["kind"], "genre": r.get("genre") or "", "when": fmt_date(r["date"]),
                "label": r["label"], "real": r["real"], "origin": r["origin"],
                "scores": [round(r["scores"][a], 1) for a in ORDER],
                "min": [round(r["score_min"][a], 1) for a in ORDER],
                "max": [round(r["score_max"][a], 1) for a in ORDER],
                "shares": [round(r["shares"][a], 2) for a in ORDER],
                "smin": [round(r["share_min"][a], 2) for a in ORDER],
                "smax": [round(r["share_max"][a], 2) for a in ORDER]})
        out.append({"name": name, "real": all(r["real"] for r in recs), "texts": texts})
    return {"order": ORDER, "groupOf": GROUP_OF, "watermark": WATERMARK, "brands": out}


# ---------------------------------------------------------------- main

def main():
    if os.path.isdir(OUT):
        for old in glob.glob(os.path.join(OUT, "*.svg")):
            os.remove(old)
    a04, a06, rd = load_a04(), load_a06(), load_readings()
    singles = a06 + a04
    find = lambda pool, brand: next((r for r in pool if r["brand"].lower() == brand.lower()), None)

    # Brands from readings.jsonl, in first-seen order.
    by_brand = {}
    for r in rd:
        by_brand.setdefault(r["brand"], []).append(r)
    time_of = lambda recs: sorted([r for r in recs if r["kind"] == "time"], key=lambda r: (r["date"], r["genre"]))
    genre_of = lambda recs: [r for r in recs if r["kind"] == "genre"]
    time_brands = [(b, time_of(v)) for b, v in by_brand.items() if len(time_of(v)) >= MIN_TIME_POINTS]
    genre_brands = [(b, genre_of(v)) for b, v in by_brand.items() if len(genre_of(v)) >= 2]
    sample = sample_records()
    used_sample = False

    # a, a2, order, f1, h: real three-reading texts.
    hero = find(a06, "Four Seasons") or singles[0]
    save("a-rose-one-text.svg", chart_a(hero), hero["origin"], True)
    trio = []
    for want in ("Single", "Mixed", "Confused"):
        pick = next((r for r in a04 if r["label"] == want), None)
        if pick:
            trio.append(pick)
    if len(trio) == 3:
        save("a2-rose-three-labels.svg", chart_a2(trio), "Assignment 4, three texts read three times", True)
    def apart(r):
        i, j = FIXED.index(r["rank"][0]), FIXED.index(r["rank"][1])
        return GROUP_OF[r["rank"][0]] == GROUP_OF[r["rank"][1]] and min((i - j) % 12, (j - i) % 12) > 1
    lean = next((r for r in a04 if apart(r)), hero)
    save("i-order-comparison.svg", chart_order(lean), lean["origin"], True)
    mixed = next((r for r in a04 if r["label"] == "Mixed"), hero)
    save("f1-waffle.svg", chart_f1(mixed), mixed["origin"], True)
    save("h-dot-range.svg", chart_h(hero), hero["origin"], True)

    # b, c, d, e: over time.
    if not time_brands:
        used_sample = True
        time_brands = [("Sample brand", [r for r in sample if r["kind"] == "time"])]
    for brand, series in time_brands:
        real = series[0]["real"]
        sfx = slug(brand)
        note = f"{series[0]['origin']} ({len(series)} dated texts)"
        save(f"b-rose-over-time-{sfx}.svg", chart_b(brand, series, real), note, real)
        save(f"c-radial-time-{sfx}.svg", chart_c(brand, series, real), note, real)
        save(f"d-stacked-shares-{sfx}.svg", chart_d(brand, series, real), note, real)
        save(f"e-bump-rank-{sfx}.svg", chart_e(brand, series, real), note, real)

    # g: by genre.  f2: ternary.
    if not genre_brands:
        used_sample = True
        genre_brands = [("Sample brand", [r for r in sample if r["kind"] == "genre"])]
    for brand, recs in genre_brands:
        real = recs[0]["real"]
        save(f"g-by-genre-{slug(brand)}.svg", chart_g(brand, recs, real),
             f"{recs[0]['origin']} ({len(recs)} genre texts)", real)
    # Dated texts when a brand has enough of them (joined in date order), otherwise its genre texts.
    tern = [(b, time_of(v)[:14] if len(time_of(v)) >= MIN_TIME_POINTS else genre_of(v)[:14])
            for b, v in by_brand.items() if len(v) >= 3]
    if not tern:
        used_sample = True
        tern = [("Sample brand", sample)]
    for brand, recs in tern:
        real = recs[0]["real"]
        save(f"f2-ternary-{slug(brand)}.svg", chart_f2(brand, recs, real),
             f"{recs[0]['origin']} ({len(recs)} texts)", real)

    # explorer.html
    brands = [(b, time_of(v) + genre_of(v)) for b, v in by_brand.items()]
    if used_sample:
        brands.append(("Sample brand", sample))
    seen = {}
    for r in singles:
        seen.setdefault(r["brand"], []).append(r)
    known = {b.lower() for b, _ in brands}
    for b, recs in seen.items():
        name = b if b.lower() not in known else b + " (Assignments 4 and 6B)"
        brands.append((name, recs))
    payload = json.dumps(explorer_data(brands), sort_keys=True, separators=(",", ":")).replace("</", "<\\/")
    with open(os.path.join(HERE, "explorer.html"), "w", encoding="utf-8") as f:
        f.write(HTML.replace("__DATA__", payload))

    # data-status.md
    lines = ["# Data status", "",
             "Written by `build.py`. It says, for the last run, which data each chart used.", "",
             f"- `research/brand-breakdowns/data/readings.jsonl`: "
             + (f"found, {len(rd)} scored texts (" + ", ".join(
                 f"{b}: {len(time_of(v))} dated, {len(genre_of(v))} by genre" for b, v in by_brand.items()) + ")"
                if rd else "not found or empty"),
             f"- Assignment 4 texts read three times: {len(a04)}",
             f"- Assignment 6B texts read three times: {len(a06)}",
             f"- Built-in sample used: {'yes, for the charts marked ILLUSTRATIVE below' if used_sample else 'no'}",
             f"- A brand needs at least {MIN_TIME_POINTS} dated texts to get real over-time charts.", "",
             "| File | Data | Source |", "|---|---|---|"]
    for name, kind, note in WRITTEN:
        lines.append(f"| [svg/{name}](svg/{name}) | {kind} | {note} |")
    lines += ["", f"`explorer.html` holds {len(brands)} brands and {sum(len(r) for _, r in brands)} texts."]
    with open(os.path.join(HERE, "data-status.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
