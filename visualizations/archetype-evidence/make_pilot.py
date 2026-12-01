"""Rebuild the pilot figure and counts from the two source tables; stdlib only."""
from collections import Counter, defaultdict
from datetime import date
from html import escape
from math import cos, sin, pi, sqrt
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
COLORS = {
    "Hero": "#a53b54", "Explorer": "#087e76", "Sage": "#346193",
    "Creator": "#7551a3", "Lover": "#ae630d", "Rebel": "#994420",
    "Everyman": "#52712b", "Caregiver": "#577803", "Unclear": "#64748b",
}
WHEEL_ORDER = (
    "Innocent", "Explorer", "Sage", "Hero", "Rebel", "Magician",
    "Everyman", "Lover", "Jester", "Caregiver", "Creator", "Ruler", "Unclear",
)
ALLOWED = set(WHEEL_ORDER)
INK, MUTED = "#192524", "#4e605d"
GROUPS = [("Nike", "2024"), ("Nike", "2025"), ("NASA", "2024"), ("NASA", "2025")]

def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t"))

sources = read("sources.tsv")
rows = read("evidence.tsv")
by_source = {s["source_id"]: s for s in sources}
assert len(by_source) == len(sources) == 12
assert len({s["url"] for s in sources}) == len(sources)
assert all(s["url"].startswith("https://") and date.fromisoformat(s["date"]) for s in sources)
assert len({(r["source_id"], r["passage"]) for r in rows}) == len(rows) == 36
assert Counter(r["source_id"] for r in rows) == Counter({s: 3 for s in by_source})
assert all(r["primary"] in ALLOWED and r["primary"] in COLORS and r["alternate"] in ALLOWED | {""}
           and r["locator"] and r["evidence_paraphrase"] for r in rows)
counts = defaultdict(Counter)
for row in rows:
    src = by_source[row["source_id"]]
    counts[src["organization"], src["date"][:4]][row["primary"]] += 1
assert set(counts) == set(GROUPS) and all(sum(counts[g].values()) == 9 for g in GROUPS)

def share(group, name):
    return counts[group][name] / sum(counts[group].values())

with (ROOT / "mix-by-period.tsv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file, delimiter="\t", lineterminator="\n")
    writer.writerow(["organization", "year", "archetype", "passages", "denominator", "percent"])
    for group in GROUPS:
        for name in [*COLORS, *sorted(ALLOWED - set(COLORS))]:
            writer.writerow([*group, name, counts[group][name], sum(counts[group].values()),
                             f"{100 * share(group, name):.1f}"])

out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 791" role="img" aria-labelledby="title desc">']
out += ['<title id="title">Nike and NASA: brand archetype evidence in 36 selected passages</title>',
        '<desc id="desc">The same data in composition bars, a numeric heatmap and area-scaled rose charts. Each organization and year has nine selected excerpts. The comparison does not establish brand proportions or a trend. The companion TSV contains all values.</desc>']

def rect(x,y,w,h,fill,rx=0):
    out.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" rx="{rx}" fill="{fill}"/>')

def label(x,y,s,size=15,weight=400,fill=INK,anchor="start"):
    out.append(f'<text x="{x:.3f}" y="{y:.3f}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>')

def pct(g,name):
    return f"{share(g,name):.0%}"

rect(0,0,1000,791,"#f1f2ec",18)
label(36,37,"JUNG AI  /  VISUALIZATION STUDY 01",14,700,MUTED)
label(36,73,"One brand can tell more than one story",32,700)
label(36,101,"36 selected passages from 12 official pages  ·  Nine per organization and year  ·  No population or trend estimate",15,400,MUTED)
rect(30,120,940,198,"#ffffff",12)
label(50,150,"01  /  Composition bars",20,700)
label(50,173,"Read across each bar to see the mix. Segment widths are shares of all selected passages.",14,400,MUTED)
for i,g in enumerate(GROUPS):
    y = 186+i*30
    label(50,y+16," ".join(g),15,700)
    x=173
    for name,col in COLORS.items():
        p=share(g,name)
        if p:
            w=758*p
            rect(x,y,w-1,24,col)
            short = {"Caregiver":"Care","Everyman":"Everyman"}.get(name,name)
            label(x+w/2,y+16,f"{short} {pct(g,name)}",12,700,"#ffffff","middle")
            x+=w
rect(30,332,940,222,"#ffffff",12)
label(50,362,"02  /  Evidence heatmap",20,700)
label(50,385,"Find the same archetype across periods. Zero means no primary label in these excerpts.",14,400,MUTED)
max_share = max(share(g,n) for g in GROUPS for n in COLORS)
for j,name in enumerate(COLORS):
    x=180+j*83
    label(x+39,414,name,12,700,MUTED,"middle")
    for i,g in enumerate(GROUPS):
        y=421+i*29
        p=share(g,name)
        if not j: label(50,y+18," ".join(g),14,700)
        c=tuple(int(COLORS[name][k:k+2],16) for k in (1,3,5))
        t=sqrt(p/max_share) if p else 0
        bg="#"+"".join(f"{round(242*(1-t)+v*t):02x}" for v in c)
        rect(x,y,78,25,bg,3)
        label(x+39,y+17,pct(g,name),13,700,"#ffffff" if p>=3/9 else INK,"middle")
rect(30,568,940,201,"#ffffff",12)
label(50,598,"03  /  Nightingale-style roses",20,700)
label(50,620,"Same angle per archetype. Wedge area is proportional to share; all circles use the same scale.",14,400,MUTED)
for i,g in enumerate(GROUPS):
    cx,cy,R=160+225*i,688,84
    for share_grid in (.25,.50):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*sqrt(share_grid):.3f}" fill="none" stroke="#dce5e1"/>')
    for j,name in enumerate(WHEEL_ORDER):
        p=share(g,name)
        if not p: continue
        # A fixed wedge angle makes area linear in the share when radius is sqrt(share).
        col=COLORS[name]
        width=2*pi/len(WHEEL_ORDER)
        a=-pi/2+j*width-width*.45
        b=-pi/2+j*width+width*.45
        r=R*sqrt(p)
        dx1,dy1=r*cos(a),r*sin(a)
        dx2,dy2=r*cos(b),r*sin(b)
        out.append(f'<path d="M {cx} {cy} L {cx+dx1:.3f} {cy+dy1:.3f} '
                   f'A {r:.3f} {r:.3f} 0 0 1 {cx+dx2:.3f} {cy+dy2:.3f} Z" fill="{col}">'
                   f'<title>{g[0]} {g[1]}: {name} {counts[g][name]}/9</title></path>')
    label(cx,754," ".join(g),14,700,INK,"middle")
out.append('</svg>')
(ROOT / "pilot-views.svg").write_text("\n".join(out)+"\n", encoding="utf-8")
