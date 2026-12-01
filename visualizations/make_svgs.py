"""Draws the Jung AI blend visualizations as SVG files (editable when dragged into Figma).
All scores are illustrative. Run: python3 visualizations/make_svgs.py"""
import math, os
OUT = os.path.dirname(os.path.abspath(__file__))
N = ["Innocent","Everyman","Hero","Rebel","Explorer","Sage","Magician","Lover","Jester","Caregiver","Creator","Ruler"]
INK, MUTED, GRID, BLUE, ORANGE, PAPER = "#1c1c1c", "#6b6b6b", "#d9d6cf", "#2a78d6", "#eb6834", "#ffffff"
FONT = 'font-family="Inter, Helvetica, Arial, sans-serif"'
NOTE = "Illustrative scores, not output from real copy."

def pt(cx, cy, i, v, R):
    a = math.radians(i * 30 - 90)
    return cx + math.cos(a) * R * v / 100, cy + math.sin(a) * R * v / 100

def poly(cx, cy, vals, R):
    return " ".join("%.1f,%.1f" % pt(cx, cy, i, v, R) for i, v in enumerate(vals))

def wheel(cx, cy, R, series, label_size=13):
    s = []
    for ring in (33, 66, 100):
        s.append(f'<polygon points="{poly(cx, cy, [ring]*12, R)}" fill="none" stroke="{GRID}" stroke-width="1"/>')
    strong = set(i for vals, _, _ in series for i, v in enumerate(vals) if v >= 60)
    for i, n in enumerate(N):
        x, y = pt(cx, cy, i, 100, R)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        lx, ly = pt(cx, cy, i, 100, R + 16)
        anchor = "end" if lx < cx - 10 else "start" if lx > cx + 10 else "middle"
        w = "700" if i in strong else "400"
        s.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="{anchor}" font-size="{label_size}" font-weight="{w}" fill="{INK if i in strong else MUTED}" {FONT}>{n}</text>')
    for vals, color, dash in series:
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.append(f'<polygon points="{poly(cx, cy, vals, R)}" fill="{color}" fill-opacity="0.15" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"{d}/>')
    return "\n".join(s)

def doc(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
            f'<rect width="{w}" height="{h}" fill="{PAPER}"/>\n'
            f'<text x="32" y="44" font-size="22" font-weight="700" fill="{INK}" {FONT}>{title}</text>\n{body}\n'
            f'<text x="32" y="{h - 20}" font-size="12" fill="{MUTED}" {FONT}>{NOTE}</text>\n</svg>\n')

def save(name, svg):
    open(os.path.join(OUT, name), "w").write(svg)

SINGLE = [18,14,30,26,92,44,22,10,12,14,28,16]
MIXED = [12,16,20,18,24,22,84,26,78,14,30,12]
CONFUSED = [34,30,28,36,31,27,35,29,38,30,33,28]

# 1. Three label shapes
b = ""
for k, (name, sub, vals) in enumerate([("Single","One archetype clearly leads: one spike",SINGLE),("Mixed","Two archetypes share the lead: two points",MIXED),("Confused","No archetype leads: a small round blob",CONFUSED)]):
    cx = 220 + k * 420
    b += f'<text x="{cx}" y="92" text-anchor="middle" font-size="18" font-weight="700" fill="{INK}" {FONT}>{name}</text>\n'
    b += f'<text x="{cx}" y="114" text-anchor="middle" font-size="13" fill="{MUTED}" {FONT}>{sub}</text>\n'
    b += wheel(cx, 290, 120, [(vals, BLUE, None)], 12) + "\n"
save("01-archetype-wheel-three-labels.svg", doc(1280, 500, "The archetype wheel: three labels, three shapes", b))

# 2. Blend bar
shares = [("Magician",38,BLUE),("Jester",35,ORANGE),("Creator",9,"#8a877f"),("Other nine",18,"#cfccc4")]
b, x = "", 32
for n, v, c in shares:
    w = v * 9.36
    b += f'<rect x="{x:.1f}" y="90" width="{w - 3:.1f}" height="44" fill="{c}"/>\n'
    b += f'<text x="{x:.1f}" y="160" font-size="14" font-weight="700" fill="{INK}" {FONT}>{n}</text>\n<text x="{x:.1f}" y="180" font-size="14" fill="{MUTED}" {FONT}>{v}%</text>\n'
    x += w
save("02-blend-bar.svg", doc(1000, 240, "The blend bar: one result as shares of a whole", b))

# 3. Intended vs actual
INT = [10,12,22,16,20,28,90,22,18,12,34,14]
b = wheel(330, 330, 190, [(INT, "#8a877f", "7 5"), (MIXED, BLUE, None)], 14)
b += f'<line x1="640" y1="200" x2="690" y2="200" stroke="#8a877f" stroke-width="2.5" stroke-dasharray="7 5"/><text x="702" y="205" font-size="15" fill="{INK}" {FONT}>Intended (from the quiz): Magician</text>\n'
b += f'<line x1="640" y1="236" x2="690" y2="236" stroke="{BLUE}" stroke-width="2.5"/><text x="702" y="241" font-size="15" fill="{INK}" {FONT}>Actual (from the copy): Magician and Jester</text>\n'
b += f'<text x="640" y="296" font-size="15" font-weight="700" fill="{INK}" {FONT}>The gap</text>\n<text x="640" y="320" font-size="14" fill="{MUTED}" {FONT}>The Jester point is the part of the copy</text>\n<text x="640" y="340" font-size="14" fill="{MUTED}" {FONT}>pulling away from what was meant.</text>\n'
save("03-intended-vs-actual.svg", doc(1080, 640, "Intended against actual", b))

# 4. Drift over time (small wheels)
weeks = [("Week 1",[12,14,20,16,22,24,88,20,22,12,30,12]),("Week 4",[12,16,20,18,24,22,84,24,44,14,30,12]),("Week 8",[14,16,20,18,24,22,74,26,66,14,28,12]),("Week 12",MIXED)]
b = ""
for k, (wk, vals) in enumerate(weeks):
    cx = 180 + k * 310
    b += f'<text x="{cx}" y="92" text-anchor="middle" font-size="16" font-weight="700" fill="{INK}" {FONT}>{wk}</text>\n' + wheel(cx, 240, 90, [(vals, BLUE, None)], 10) + "\n"
    if k < 3: b += f'<text x="{cx + 155}" y="246" text-anchor="middle" font-size="22" fill="{MUTED}" {FONT}>&#8594;</text>\n'
save("04-drift-over-time.svg", doc(1300, 420, "Drift over time: a Magician brand picking up a Jester voice", b))

# 5. Channel grid
chan = [("Website",[10,14,18,12,20,30,86,18,14,12,34,16]),("Ads",[12,16,22,18,22,20,72,24,52,12,28,12]),("Social posts",[14,20,16,22,20,14,40,22,88,14,24,10]),("Email",[16,24,14,10,16,26,64,16,20,30,26,14]),("Mission statement",[14,12,20,10,18,34,90,12,8,22,36,18])]
b = ""
for i, n in enumerate(N):
    b += f'<text x="{222 + i * 78}" y="92" text-anchor="middle" font-size="12" fill="{MUTED}" {FONT}>{n}</text>\n'
for r, (c, vals) in enumerate(chan):
    y = 108 + r * 52
    b += f'<text x="32" y="{y + 29}" font-size="14" fill="{INK}" {FONT}>{c}</text>\n'
    for i, v in enumerate(vals):
        b += f'<rect x="{185 + i * 78}" y="{y}" width="74" height="48" fill="{BLUE}" fill-opacity="{max(0.05, v / 100):.2f}"/>\n'
        b += f'<text x="{222 + i * 78}" y="{y + 29}" text-anchor="middle" font-size="13" fill="{PAPER if v >= 60 else INK}" {FONT}>{v}</text>\n'
save("05-channel-grid.svg", doc(1150, 430, "Channel grid: the same brand, read channel by channel", b))
print(sorted(f for f in os.listdir(OUT) if f.endswith(".svg")))
