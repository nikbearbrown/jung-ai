"""Count everything the README quotes. Reads the saved runs, writes runs/analysis.json.

Usage: python3 pipeline/analyze.py
Nothing here calls a model. Every figure comes from runs/*.jsonl, outputs/handoffs/*.json and
model-calls.jsonl.
"""
import collections, json, os, statistics
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCH = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester",
        "Caregiver", "Creator", "Ruler"]
rows = []
for s in ("s1", "s10", "s50"):
    rows += [json.loads(l) for l in open(os.path.join(ROOT, "runs", s + ".jsonl"), encoding="utf-8")]
H = {r["run_id"]: json.load(open(os.path.join(ROOT, "outputs", "handoffs", r["run_id"] + ".json"), encoding="utf-8"))
     for r in rows}
first = [r for r in rows if r["repeat"] == 0]
pct = lambda a, b: round(100 * a / b, 1) if b else None

# (a) agreement with the reference labels: a description, not accuracy
agree_top = [r for r in first if r["top"] == r["archetype_reference"]]
agree_top2 = [r for r in first if r["archetype_reference"] in (r["top"], r["second"])]
per_arch = {a: {"brands": 0, "top_matches_reference": 0, "reference_in_top_two": 0, "tool_top": []} for a in ARCH}
for r in first:
    d = per_arch[r["archetype_reference"]]
    d["brands"] += 1
    d["top_matches_reference"] += r["top"] == r["archetype_reference"]
    d["reference_in_top_two"] += r["archetype_reference"] in (r["top"], r["second"])
    d["tool_top"].append(f'{r["brand"]}: {r["top"]}')
tool_top_counts = collections.Counter(r["top"] for r in first)

# label distribution and what sits near the thresholds
def gaps(h):
    s = sorted(h["scorer"]["scores"].values(), reverse=True)
    return s[0], s[0] - s[1], s[1] - s[2]
g = [gaps(H[r["run_id"]]) for r in first]
labels_first = collections.Counter(r["label"] for r in first)
labels_all = collections.Counter(r["label"] for r in rows)
confused = [gaps(H[r["run_id"]]) for r in first if r["label"] == "Confused"]
thresholds = {
    "top_score": {"min": min(x[0] for x in g), "median": statistics.median(x[0] for x in g), "max": max(x[0] for x in g)},
    "lead_over_second": {"min": min(x[1] for x in g), "median": statistics.median(x[1] for x in g), "max": max(x[1] for x in g)},
    "second_over_third": {"min": min(x[2] for x in g), "median": statistics.median(x[2] for x in g), "max": max(x[2] for x in g)},
    "top_score_under_50": sum(1 for x in g if x[0] < 50),
    "top_score_50_or_more": sum(1 for x in g if x[0] >= 50),
    "lead_within_5_points_of_the_15_point_line": sum(1 for x in g if 10 <= x[1] <= 19),
    "confused_because_top_under_50": sum(1 for x in confused if x[0] < 50),
    "confused_with_top_50_or_more_and_two_close_gaps": sum(1 for x in confused if x[0] >= 50),
    "confidence_of_top_archetype": dict(collections.Counter(H[r["run_id"]]["scorer"]["top_two"][0]["confidence"] for r in first)),
}

# (b) consistency: the 12 texts that were run three times
by_brand = collections.defaultdict(list)
for r in rows:
    by_brand[r["brand"]].append(r)
rep = {b: sorted(rs, key=lambda r: r["repeat"]) for b, rs in by_brand.items() if len(rs) == 3}
cons = []
for b, rs in rep.items():
    tops, labs = [r["top"] for r in rs], [r["label"] for r in rs]
    top_scores = [H[r["run_id"]]["scorer"]["top_two"][0]["score"] for r in rs]
    spread = [max(H[r["run_id"]]["scorer"]["scores"][a] for r in rs) - min(H[r["run_id"]]["scorer"]["scores"][a] for r in rs) for a in ARCH]
    cons.append({"brand": b, "top_by_run": tops, "label_by_run": labs, "top_score_by_run": top_scores,
                 "lead_over_second_by_run": [gaps(H[r["run_id"]])[1] for r in rs],
                 "same_top": len(set(tops)) == 1, "same_label": len(set(labs)) == 1,
                 "largest_score_swing_any_archetype": max(spread),
                 "mean_score_swing_across_12": round(statistics.mean(spread), 1),
                 "evidence_count_by_run": [r["evidence"] for r in rs]})
consistency = {"texts": len(cons), "runs_each": 3,
               "same_top_archetype_all_3": sum(c["same_top"] for c in cons),
               "same_label_all_3": sum(c["same_label"] for c in cons),
               "same_top_and_label_all_3": sum(c["same_top"] and c["same_label"] for c in cons),
               "median_largest_score_swing": statistics.median(c["largest_score_swing_any_archetype"] for c in cons),
               "max_largest_score_swing": max(c["largest_score_swing_any_archetype"] for c in cons),
               "per_text": cons}

# timings and model calls
led = [json.loads(l) for l in open(os.path.join(ROOT, "model-calls.jsonl"), encoding="utf-8") if l.strip()]
calls = [x for x in led if x.get("kind") == "call" and x.get("model") != "stub"]
notes = [x for x in led if x.get("kind") == "note"]
stage_of = lambda rid: rid.split("-")[0]
by_agent = {}
for a in ("extractor", "scorer", "coach"):
    secs = [c["seconds"] for c in calls if c["agent"] == a and stage_of(c["run_id"]) in ("s1", "s10", "s50")]
    by_agent[a] = {"calls": len(secs), "median_seconds": statistics.median(secs), "max_seconds": max(secs)}
stage_calls = collections.Counter(stage_of(c["run_id"]) for c in calls)
cost = [c.get("cost_usd_reported") or 0 for c in calls]
with3 = [r["seconds"] for r in rows if r["stage"] == "s50" and r["match"] != "not_checked"]
with2 = [r["seconds"] for r in rows if r["stage"] == "s50" and r["match"] == "not_checked"]
timing = {s: json.load(open(os.path.join(ROOT, "runs", s + ".summary.json"))) for s in ("s1", "s10", "s50")}
analysis = {
    "model": sorted({m for c in calls for m in (c.get("model_reported") or [])}),
    "model_calls": {"total_real_calls": len(calls), "budget": 160, "by_run_prefix": dict(stage_calls),
                    "outcomes": dict(collections.Counter(c["outcome"] for c in calls)),
                    "second_attempts": sum(1 for c in calls if c["attempt"] == 2),
                    "malformed_reply_notes": sum(1 for n in notes if n["note"] == "malformed"),
                    "runs_with_a_dropped_phrase": sum(1 for n in notes if n["note"] == "phrases_dropped"),
                    "phrases_dropped": sum(n.get("dropped", 0) for n in notes if n["note"] == "phrases_dropped"),
                    "cost_usd_reported_by_cli_sum": round(sum(cost), 4),
                    "cost_usd_reported_by_cli_per_request_3_calls_mean": None},
    "requests": {"total": len(rows), "status": dict(collections.Counter(r["status"] for r in rows)),
                 "contract_pass": sum(r["contract"] == "PASS" for r in rows), "distinct_brands": len(first),
                 "evidence_phrases_per_run": {"min": min(r["evidence"] for r in rows), "median": statistics.median(r["evidence"] for r in rows), "max": max(r["evidence"] for r in rows)}},
    "timing_by_stage": timing,
    "timing_by_agent_seconds": by_agent,
    "s50_requests_2_calls_median_seconds": statistics.median(with2) if with2 else None,
    "agreement_with_reference_labels": {
        "note": "Agreement with one strategist's labels for the brand as a whole. Not accuracy.",
        "brands": len(first), "top_matches_reference": len(agree_top), "top_matches_reference_percent": pct(len(agree_top), len(first)),
        "reference_in_top_two": len(agree_top2), "reference_in_top_two_percent": pct(len(agree_top2), len(first)),
        "per_reference_archetype": per_arch, "tool_top_archetype_counts": dict(tool_top_counts)},
    "label_distribution": {"first_runs_37_brands": dict(labels_first), "all_61_requests": dict(labels_all)},
    "threshold_facts_first_runs": thresholds,
    "coach": {"runs_with_intent": sum(1 for r in rows if r["match"] != "not_checked"),
              "match": dict(collections.Counter(r["match"] for r in rows if r["match"] != "not_checked")),
              "flags_total": sum(r["flags"] for r in rows), },
    "consistency": consistency,
}
src = {json.loads(l)["body"]["run_id"]: json.loads(l)["source"]
       for l in open(os.path.join(ROOT, "inputs", "requests.jsonl"), encoding="utf-8")}
by_src = {}
for r in first:
    d = by_src.setdefault(src[r["run_id"]], {"brands": 0, "top_matches_reference": 0, "reference_in_top_two": 0})
    d["brands"] += 1
    d["top_matches_reference"] += r["top"] == r["archetype_reference"]
    d["reference_in_top_two"] += r["archetype_reference"] in (r["top"], r["second"])
analysis["agreement_with_reference_labels"]["by_source_of_copy"] = by_src
analysis["requests"]["evidence_phrases_kept_total"] = sum(r["evidence"] for r in rows)
analysis["consistency"]["texts_that_changed_label"] = [c["brand"] for c in cons if not c["same_label"]]
analysis["consistency"]["texts_that_changed_top"] = [c["brand"] for c in cons if not c["same_top"]]
analysis["consistency"]["labels_seen_in_36_runs"] = dict(collections.Counter(l for c in cons for l in c["label_by_run"]))
per3 = collections.defaultdict(float)
for c in calls:
    per3[c["run_id"]] += c.get("cost_usd_reported") or 0
three = [v for k, v in per3.items() if sum(1 for c in calls if c["run_id"] == k) == 3 and stage_of(k) in ("s1", "s10", "s50")]
analysis["model_calls"]["cost_usd_reported_by_cli_per_request_3_calls_mean"] = round(statistics.mean(three), 5)
json.dump(analysis, open(os.path.join(ROOT, "runs", "analysis.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in analysis.items() if k not in ("consistency", "agreement_with_reference_labels", "timing_by_stage")}, indent=1))
a = analysis["agreement_with_reference_labels"]
print({k: a[k] for k in a if k != "per_reference_archetype"})
for k, v in a["per_reference_archetype"].items(): print(k, v)
c = analysis["consistency"]
print({k: c[k] for k in c if k != "per_text"})
for t in c["per_text"]: print(t)
