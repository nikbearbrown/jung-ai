"""Write what a person reads: the copy test report, one wheel per record, and the readable run log.
Colors and typefaces follow Assignment 8. Standard library only."""
import json, math, os

N = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester", "Caregiver", "Creator", "Ruler"]
INK, PAPER, RED, BLUE, STONE, GRAPH, RULE, WHITE = "#1C1C1C", "#FAF7F2", "#8C1D18", "#1F4E79", "#5F5A54", "#8A877F", "#D9D6CF", "#FFFFFF"
SANS = 'font-family="Inter, Helvetica, Arial, sans-serif"'
SERIF = 'font-family="Source Serif 4, Georgia, serif"'
MEANING = {"Single": "One archetype clearly leads.", "Mixed": "Two archetypes share the lead.", "Confused": "No archetype leads."}
MATCH = {"match": "Match", "partial": "Partial match", "mismatch": "No match", "not_checked": "Not compared"}


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def cell(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def slug(record_id):
    return record_id.replace("--", "-")


def wheel_svg(brand, o):
    sc, sp = o["result"]["scorer"], o["spread"]
    t1, t2 = sc["top_two"][0]["archetype"], sc["top_two"][1]["archetype"]
    intended = o["result"]["input"]["intended_archetype"]
    W, H, cx, cy, R = 640, 640, 320, 300, 190

    def pt(i, v, r=R):
        a = math.radians(i * 30 - 90)
        return cx + math.cos(a) * r * v / 100, cy + math.sin(a) * r * v / 100

    def poly(vals):
        return " ".join("%.1f,%.1f" % pt(i, v) for i, v in enumerate(vals))

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="Archetype wheel for {esc(brand)}. Top: {t1} {sc["scores"][t1]}. Second: {t2} {sc["scores"][t2]}. Label: {sc["label"]}.">',
         f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
         f'<text x="24" y="36" font-size="20" font-weight="600" fill="{INK}" {SERIF}>{esc(brand)}: {sc["label"]}</text>']
    for ring in (33, 66, 100):
        s.append(f'<polygon points="{poly([ring] * 12)}" fill="none" stroke="{RULE}" stroke-width="1"/>')
    for i, n in enumerate(N):
        x, y = pt(i, 100)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{RULE}" stroke-width="1"/>')
        lx, ly = pt(i, 100, R + 20)
        anchor = "end" if lx < cx - 10 else "start" if lx > cx + 10 else "middle"
        dy = 12 if ly > cy + 10 else -2 if ly < cy - 10 else 4
        label = f'{n} {sc["scores"][n]}' + (" (1st)" if n == t1 else " (2nd)" if n == t2 else "") + (" · reference" if n == intended else "")
        s.append(f'<text x="{lx:.1f}" y="{ly + dy:.1f}" text-anchor="{anchor}" font-size="13" font-weight="{700 if n in (t1, t2) else 400}" '
                 f'fill="{RED if n == t1 else BLUE if n == t2 else STONE}" {SANS}>{esc(label)}</text>')
    s.append(f'<polygon points="{poly([sc["scores"][n] for n in N])}" fill="{GRAPH}" fill-opacity="0.18" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    for i, n in enumerate(N):
        if sp[n]["max"] > sp[n]["min"]:
            (x1, y1), (x2, y2) = pt(i, sp[n]["min"]), pt(i, sp[n]["max"])
            s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="7" stroke-opacity="0.28"/>')
    ax, ay = pt(N.index(t1), sc["scores"][t1])
    bx, by = pt(N.index(t2), sc["scores"][t2])
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{RED}" stroke-width="4"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="6" fill="{RED}"/>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{BLUE}" stroke-width="4" stroke-dasharray="9 6"/>'
             f'<rect x="{bx - 6:.1f}" y="{by - 6:.1f}" width="12" height="12" fill="{BLUE}"/>')
    for i, n in enumerate(N):
        if n not in (t1, t2):
            x, y = pt(i, sc["scores"][n])
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{GRAPH}"/>')
    for k, line in enumerate(["Solid line and dot: 1st. Dashed line and square: 2nd.",
                              "Grey bar on a spoke: lowest to highest score across the three readings.",
                              f"Real run {o['run_id']}, middle of {o['readings_ok']} readings. Rings at 33, 66, 100. Not calibrated."]):
        s.append(f'<text x="24" y="{H - 50 + 17 * k}" font-size="12" fill="{STONE}" {SANS}>{esc(line)}</text>')
    s.append("</svg>")
    return "\n".join(s) + "\n"


def summary_row(r, o):
    sc, sp, co = o["result"]["scorer"], o["spread"], o["result"]["coach"]
    a, b = sc["top_two"]
    steady = "Steady" if o["stability"]["verdict"] == "steady" else "Not steady"
    return (f"| {cell(r['brand'])} | {r['source'].replace('_', ' ')} | {sc['label']} | {a['archetype']} {a['score']} ({sp[a['archetype']]['min']} to {sp[a['archetype']]['max']}) | "
            f"{b['archetype']} {b['score']} ({sp[b['archetype']]['min']} to {sp[b['archetype']]['max']}) | {steady} | {r['archetype_reference']} | {MATCH[co['match']]} | {len(co['flagged_phrases'])} |")


def summary_matches(text, good):
    return all(summary_row(r, o) in text for r, o in good)


def write_report(path, good, today, measured):
    files = [os.path.basename(path)]
    steady_n = sum(1 for _, o in good if o["stability"]["verdict"] == "steady")
    L = [f"# Jung AI copy test report, {today}", "",
         "**For:** a brand manager or a strategist. **Decision it supports:** which pieces of copy to read again before they go out, and which lines to look at first.", "",
         f"- {len(good)} pieces of real brand copy were each read three times against all 12 archetypes.",
         f"- {steady_n} of {len(good)} results were steady: all three readings gave the same top archetype and the same label. The rest are leanings, not results.",
         "- Each label below comes from the middle score of the three readings. The range beside a score is its lowest and highest reading.",
         "- The \"reference\" archetype is the one Nina's board gives the brand as a whole. It is one strategist's reading, not a fact about a 100-word excerpt, and it is not the brand's own stated intent.",
         "- A result is evidence, not a verdict. A person has not yet reviewed this report (see the run log, gate 4).", "",
         "## Summary", "",
         "| Brand | Copy from | Label | Top archetype (range) | Second (range) | Three readings | Reference archetype | Match with reference | Lines flagged |",
         "|---|---|---|---|---|---|---|---|---|"]
    L += [summary_row(r, o) for r, o in good]
    L += ["", "**Labels.** Single: one archetype clearly leads. Mixed: two share the lead. Confused: none leads. "
          "The rule (50 to lead, a 15-point lead to lead clearly) is a starting rule and has not been calibrated against strategists.", ""]
    for r, o in good:
        h = o["result"]
        sc, sp, co, ex = h["scorer"], o["spread"], h["coach"], h["extractor"]
        a, b = sc["top_two"]
        svg = slug(r["record_id"]) + "-wheel.svg"
        open(os.path.join(os.path.dirname(path), svg), "w", encoding="utf-8").write(wheel_svg(r["brand"], o))
        files.append(svg)
        steady = o["stability"]["verdict"] == "steady"
        L += [f"## {r['brand']}", "",
              f"**Label: {sc['label']}.** {MEANING[sc['label']]} {sc['label_reason']}", "",
              f"**{'Steady' if steady else 'Not steady'}.** {o['stability']['note']}", "",
              "| | Archetype | Score (0 to 100) | Lowest to highest reading | Confidence |", "|---|---|---|---|---|",
              f"| 1st | **{a['archetype']}** | {a['score']} | {sp[a['archetype']]['min']} to {sp[a['archetype']]['max']} | {a['confidence']} |",
              f"| 2nd | **{b['archetype']}** | {b['score']} | {sp[b['archetype']]['min']} to {sp[b['archetype']]['max']} | {b['confidence']} |", "",
              f"![Archetype wheel for {r['brand']}]({svg})", "",
              "### The three readings", "",
              "| Reading | Top archetype | Second | Lead | Label | Phrases quoted |", "|---|---|---|---|---|---|"]
        L += [f"| {x['reading']} | {x['top']} {x['top_score']} | {x['second']} {x['second_score']} | {x['lead']} | {x['label']} | {x['phrases_quoted']} |" for x in o["readings"]]
        L += ["", "### The copy that was read", "", "> " + h["input"]["copy"], "",
              f"- Source: {r['source_url']} ({r['source'].replace('_', ' ')}), read {r['fetch_date']}. Record `{r['record_id']}`.",
              f"- {ex['word_count']} words. A short excerpt, not the whole page."
              + (" The brand's name was replaced with `[brand]` before reading." if o["name_masked"] else " The brand's name does not appear in the excerpt, so nothing was masked."), "",
              "### The whole blend", "", "Twelve separate scores. They do not add up to 100.", "",
              "| Archetype | Score | Lowest to highest | |", "|---|---|---|---|"]
        for n in sorted(N, key=lambda n: (-sc["scores"][n], N.index(n))):
            L.append(f"| {n} | {sc['scores'][n]} | {sp[n]['min']} to {sp[n]['max']} | `{'█' * round(sc['scores'][n] / 5)}` |")
        L += ["", "### The phrases behind the result", ""]
        if ex["evidence"]:
            L += ["Each phrase is quoted word for word from the copy, and at least two of the three readings quoted it.", "",
                  "| Phrase | Signals | Why | Strength (1 to 3) | Quoted in |", "|---|---|---|---|---|"]
            L += [f"| \"{cell(e['phrase'])}\" | {e['archetype']} | {cell(e['marker'])} | {e['strength']} | {len(o['evidence_support'][e['id']]['readings'])} of {o['readings_ok']} readings |" for e in ex["evidence"]]
        else:
            L.append("No phrase was quoted by at least two readings. The scores rest on the tone of the whole text, so treat them with extra care.")
        if o["single_reading_phrases"]:
            L += ["", f"{len(o['single_reading_phrases'])} more phrase(s) were quoted in one reading only and are not counted as evidence here. They are in the saved result."]
        L += ["", "### Against the reference archetype", "",
              f"**{MATCH[co['match']]} with {co['intended_archetype']}.** {o['match_text']}", "", co["summary"], ""]
        if co["flagged_phrases"]:
            L += ["Lines pulling away:", "", "| Line | Pulls toward | Why |", "|---|---|---|"]
            L += [f"| \"{cell(f['phrase'])}\" | {f['pulls_toward']} | {cell(f['reason'])} |" for f in co["flagged_phrases"]]
        else:
            L.append("No line was flagged as pulling away.")
        L += ["", "The Voice Coach flags and explains. It does not rewrite. What to change is the writer's call.", "",
              f"Saved result: [`../handoffs/{r['record_id']}.json`](../handoffs/{r['record_id']}.json). {o['seconds']} seconds.", ""]
    L += ["## How to read this report", "",
          "- Read the phrases first and decide whether you agree. The label is a summary of them, not a ruling.",
          "- A result marked Not steady changed between readings of the same text. Do not act on its label alone."]
    if measured:
        L.append(f"- In the Assignment 4 test, the label stayed the same on three runs for {measured['same_label_all_3']} of {measured['texts_run_three_times']} texts, "
                 f"scores moved by a median of {measured['median_largest_score_swing']} points, and the top archetype matched Nina's label for the brand for "
                 f"{measured['top_matches_reference']} of {measured['brands_compared_with_reference']} brands (`{measured['source_file']}`). That is agreement with one strategist, not accuracy.")
    L += ["- Whether the middle of three readings is itself steady has not been measured.",
          "- The copy was collected on 30 November 2026, a sale weekend. Several pages led with offers that day.",
          "- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype.",
          "", "---", f"Written by `pipeline/run_recipe.py` on {today}. Model `claude-haiku-5-5` through Claude Code headless. Run log: [`../run-log.md`](../run-log.md).", ""]
    open(path, "w", encoding="utf-8").write("\n".join(L))
    return files


def write_run_log(path, events):
    L = ["# Run log: Jung AI recipe", "",
         "Written by `pipeline/run_recipe.py`. The same events, one JSON object per line, are in `run-log.jsonl`.", ""]
    for e in events:
        k = e["event"]
        if k == "run_start":
            L += [f"**Run started** {e['ts']}. Recipe `{e['recipe']}`, config `{e['config']}`. Conductor: {e['conductor']}. Model: `{e['model']}`. Model-call budget: {e['model_call_budget']}.", ""]
        elif k == "step":
            rest = {a: b for a, b in e.items() if a not in ("ts", "event", "step", "layer", "action")}
            L += [f"- `{e['ts'][11:]}` **Step {e['step']}** (layer {e['layer']}): {e['action']}.", "  `" + json.dumps(rest, ensure_ascii=False) + "`"]
        elif k == "phase_gate":
            L += ["", f"### PHASE GATE {e['gate']} | Judgment type: {e['judgment_type']} | {e['outcome'].upper()}", "", f"{e['name']} ({e['ts']})", "",
                  "| Automatic check | Result |", "|---|---|"]
            L += [f"| {cell(c)} | {'pass' if v else 'FAIL'} |" for c, v in e["checks"].items()]
            if e["flags"]:
                L += ["", "Flags for a person:"] + [f"- {f}" for f in e["flags"]]
            L += ["", f"- Conductor decision: **{e['conductor_decision']}** ({e['decided_by']}).", f"- Human decision: **{e['human_decision']}**.", ""]
        elif k == "run_end":
            L += ["", f"**Run ended** {e['ts']}: {e['status']}. Model calls logged: {e['model_calls_logged']} (`logs/model-calls.jsonl`).", ""]
    open(path, "w", encoding="utf-8").write("\n".join(L))
