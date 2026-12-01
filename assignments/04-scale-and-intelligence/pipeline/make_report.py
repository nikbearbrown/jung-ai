"""Turn hand-off JSON into something a person can read: one markdown report and one wheel SVG
per piece of copy, plus an index page.

Usage: python3 pipeline/make_report.py            (reports for every s1 and s10 run and the s50 run with a coach)
Reads  outputs/handoffs/<run_id>.json, inputs/requests.jsonl
Writes outputs/reports/<run_id>.md, outputs/reports/<run_id>-wheel.svg, outputs/README.md

The wheel reuses the drawing idea from ../../visualizations/make_svgs.py (12 spokes, three rings,
one filled shape). Here every wheel is drawn from the scores of a real run.
"""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester",
     "Caregiver", "Creator", "Ruler"]
INK, MUTED, GRID, BLUE, ORANGE, PAPER = "#1c1c1c", "#6b6b6b", "#d9d6cf", "#2a78d6", "#eb6834", "#ffffff"
FONT = 'font-family="Inter, Helvetica, Arial, sans-serif"'
MEANING = {"Single": "One archetype clearly leads.",
           "Mixed": "Two archetypes share the lead.",
           "Confused": "No archetype leads."}
MATCH = {"match": "The copy reads as the intended archetype, and that archetype clearly leads.",
         "partial": "The intended archetype is in the top two, but it does not clearly lead alone.",
         "mismatch": "The intended archetype is not in the top two.",
         "not_checked": "No intended archetype was given, so nothing was compared."}


def pt(cx, cy, i, v, R):
    a = math.radians(i * 30 - 90)
    return cx + math.cos(a) * R * v / 100, cy + math.sin(a) * R * v / 100


def poly(cx, cy, vals, R):
    return " ".join("%.1f,%.1f" % pt(cx, cy, i, v, R) for i, v in enumerate(vals))


def wheel_svg(h, title, note):
    scores = [h["scorer"]["scores"][n] for n in N]
    top = [t["archetype"] for t in h["scorer"]["top_two"]]
    intended = h["input"]["intended_archetype"]
    cx, cy, R = 330, 330, 190
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 640" width="660" height="640" role="img" '
         f'aria-label="Archetype wheel. Top two: {top[0]} {scores[N.index(top[0])]}, {top[1]} {scores[N.index(top[1])]}. Label: {h["scorer"]["label"]}.">',
         f'<rect width="660" height="640" fill="{PAPER}"/>',
         f'<text x="32" y="40" font-size="20" font-weight="700" fill="{INK}" {FONT}>{esc(title)}</text>',
         f'<text x="32" y="64" font-size="14" fill="{MUTED}" {FONT}>Label: {h["scorer"]["label"]}. {MEANING[h["scorer"]["label"]]}</text>']
    for ring in (33, 66, 100):
        s.append(f'<polygon points="{poly(cx, cy, [ring] * 12, R)}" fill="none" stroke="{GRID}" stroke-width="1"/>')
    for i, n in enumerate(N):
        x, y = pt(cx, cy, i, 100, R)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        lx, ly = pt(cx, cy, i, 100, R + 18)
        anchor = "end" if lx < cx - 10 else "start" if lx > cx + 10 else "middle"
        strong = n in top
        label = f"{n} {scores[i]}" + (" (intended)" if n == intended else "")
        s.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="{anchor}" font-size="13" '
                 f'font-weight="{"700" if strong else "400"}" fill="{INK if strong else MUTED}" {FONT}>{label}</text>')
    s.append(f'<polygon points="{poly(cx, cy, scores, R)}" fill="{BLUE}" fill-opacity="0.15" stroke="{BLUE}" '
             f'stroke-width="2.5" stroke-linejoin="round"/>')
    for i, v in enumerate(scores):
        x, y = pt(cx, cy, i, v, R)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 if N[i] in top else 2.5}" fill="{BLUE}"/>')
    if intended:
        x, y = pt(cx, cy, N.index(intended), 100, R)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>')
    s.append(f'<text x="32" y="620" font-size="12" fill="{MUTED}" {FONT}>{esc(note)}</text>')
    s.append("</svg>")
    return "\n".join(s) + "\n"


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cell(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def report_md(h, q, model, seconds):
    sc, ex, co = h["scorer"], h["extractor"], h["coach"]
    t1, t2 = sc["top_two"]
    lines = [f"# Copy test result: {q['brand']}", "",
             f"**Label: {sc['label']}.** {MEANING[sc['label']]} {sc['label_reason']}", "",
             f"| | Archetype | Score (0 to 100) | Confidence |", "|---|---|---|---|",
             f"| Top | **{t1['archetype']}** | {t1['score']} | {t1['confidence']} |",
             f"| Second | **{t2['archetype']}** | {t2['score']} | {t2['confidence']} |", "",
             f"![Archetype wheel for this copy]({h['run_id']}-wheel.svg)", "",
             "## The copy that was tested", "",
             "> " + h["input"]["copy"], "",
             f"- Source: {q['source_url']} ({q['source'].replace('_', ' ')}), read {q['fetch_date']}",
             f"- Length: {ex['word_count']} words. This is a short excerpt, not the whole page.",
             "- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.", "",
             "## The whole blend", "",
             "Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.", "",
             "| Archetype | Score | |", "|---|---|---|"]
    for name, v in sorted(sc["scores"].items(), key=lambda kv: (-kv[1], N.index(kv[0]))):
        lines.append(f"| {name} | {v} | `{'█' * round(v / 5)}` |")
    lines += ["", "## The phrases behind the result", ""]
    if ex["evidence"]:
        lines += ["Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.", "",
                  "| # | Phrase | Signals | Why | Strength (1 to 3) |", "|---|---|---|---|---|"]
        for e in ex["evidence"]:
            lines.append(f"| {e['id']} | \"{cell(e['phrase'])}\" | {e['archetype']} | {cell(e['marker'])} | {e['strength']} |")
    else:
        lines.append("The Pattern Extractor found no phrase that signals an archetype.")
    lines += ["", "## Voice Coach", ""]
    if co["intended_archetype"]:
        lines += [f"- Intended archetype: **{co['intended_archetype']}**. This is the reference label for this brand on "
                  "Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.",
                  f"- Match: **{co['match']}**. {MATCH[co['match']]}", "", co["summary"], ""]
        if co["flagged_phrases"]:
            lines += ["Lines pulling away from the intended archetype:", "",
                      "| Phrase | Pulls toward | Why |", "|---|---|---|"]
            for f in co["flagged_phrases"]:
                lines.append(f"| \"{cell(f['phrase'])}\" | {f['pulls_toward']} | {cell(f['reason'])} |")
        else:
            lines.append("No line was flagged as pulling away.")
        lines += ["", "The coach flags and explains. It does not rewrite the copy. What to change is the writer's call."]
    else:
        lines.append(MATCH["not_checked"])
    lines += ["", "## How to read this", "",
              "- A result is evidence, not a verdict. Read the phrases and decide whether you agree.",
              "- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers "
              "and how it acts in a crisis also carry the archetype. This reads the copy only.",
              "- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been "
              "calibrated against strategists.",
              "- The same copy can score differently on a second run. See the consistency check in the main README.",
              "", "---",
              f"Run `{h['run_id']}`, {seconds} seconds through the n8n workflow `jung-ai-copy-test`, model `{model}` "
              f"through Claude Code headless. Full data: [`../handoffs/{h['run_id']}.json`](../handoffs/{h['run_id']}.json).", ""]
    return "\n".join(lines)


def main():
    reqs = {json.loads(l)["body"]["run_id"]: json.loads(l)
            for l in open(os.path.join(ROOT, "inputs", "requests.jsonl"), encoding="utf-8")}
    timing = {}
    for stage in ("s1", "s10", "s50"):
        p = os.path.join(ROOT, "runs", stage + ".jsonl")
        if os.path.exists(p):
            for l in open(p, encoding="utf-8"):
                r = json.loads(l)
                timing[r["run_id"]] = r
    model = os.environ.get("JUNG_MODEL", "claude-haiku-5-5")
    index = []
    for run_id, q in reqs.items():
        if not q["body"]["intended_archetype"]:
            continue
        p = os.path.join(ROOT, "outputs", "handoffs", run_id + ".json")
        if not os.path.exists(p):
            continue
        h = json.load(open(p, encoding="utf-8"))
        if h["status"] != "ok":
            continue
        secs = timing.get(run_id, {}).get("seconds", "?")
        open(os.path.join(ROOT, "outputs", "reports", run_id + "-wheel.svg"), "w", encoding="utf-8").write(
            wheel_svg(h, f"Archetype wheel: {q['brand']}",
                      f"Scores from a real run ({run_id}). Orange ring: the intended archetype. Not calibrated."))
        open(os.path.join(ROOT, "outputs", "reports", run_id + ".md"), "w", encoding="utf-8").write(
            report_md(h, q, model, secs))
        t = h["scorer"]["top_two"]
        index.append((q["brand"], run_id, h["scorer"]["label"], t[0], t[1], h["coach"], q["archetype_reference"], secs))
    out = ["# Output gallery: copy test reports", "",
           "Each row is one real run through the n8n workflow. Open the report to see the wheel, the whole blend, "
           "the phrases and the Voice Coach's flags.", "",
           "| # | Brand | Report | Wheel | Label | Top | Second | Reference label (Nina's board) | Match | Lines flagged | Seconds |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, (brand, run_id, label, a, b, co, ref, secs) in enumerate(index, 1):
        out.append(f"| {i} | {brand} | [report](reports/{run_id}.md) | [svg](reports/{run_id}-wheel.svg) | {label} | "
                   f"{a['archetype']} {a['score']} | {b['archetype']} {b['score']} | {ref} | {co['match']} | "
                   f"{len(co['flagged_phrases'])} | {secs} |")
    out += ["", "The reference label is one strategist's reading of the brand as a whole. A short excerpt of one page can "
            "honestly read as something else.", ""]
    open(os.path.join(ROOT, "outputs", "README.md"), "w", encoding="utf-8").write("\n".join(out))
    print(len(index), "reports written")


if __name__ == "__main__":
    main()
