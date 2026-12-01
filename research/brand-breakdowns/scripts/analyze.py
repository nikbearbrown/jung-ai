"""Part C analysis: turns data/readings.jsonl and data/readings-detail.jsonl into the numbers the README quotes.

Writes data/summary.json, data/genre-profiles.csv, data/timeseries.csv, data/brand-average-profiles.csv.
No model calls. Standard library only.
"""
import csv, json, os, statistics, collections, difflib
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(BASE, "data")
A = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester", "Caregiver", "Creator", "Ruler"]
rows = [json.loads(l) for l in open(os.path.join(D, "readings.jsonl"), encoding="utf-8") if l.strip()]
detail = [json.loads(l) for l in open(os.path.join(D, "readings-detail.jsonl"), encoding="utf-8") if l.strip()]
calls = [json.loads(l) for l in open(os.path.join(D, "model-calls.jsonl"), encoding="utf-8") if l.strip()]
excerpts = {(e["brand"], e["kind"], e["date"], e["source_url"]): e for e in
            (json.loads(l) for l in open(os.path.join(D, "excerpts.jsonl"), encoding="utf-8") if l.strip())}

def rank_of(scores, a):
    order = sorted(A, key=lambda x: (-scores[x], A.index(x)))
    return order.index(a) + 1

def place(r):
    k = rank_of(r["scores"], r["published_archetype"])
    return "first" if k == 1 else "top two" if k == 2 else "neither"

def top3(profile):
    return sorted(A, key=lambda x: (-profile[x], A.index(x)))[:3]

scored = [r for r in rows if not r.get("note")]          # rows that cost model calls
S = {"texts_scored": len(scored), "rows_in_readings_jsonl": len(rows),
     "rows_copied_as_2026_time_points": sum(1 for r in rows if r.get("note")),
     "model_calls": {"real_calls": sum(1 for c in calls if c.get("kind") == "call"),
                     "ok": sum(1 for c in calls if c.get("kind") == "call" and c.get("outcome") == "ok"),
                     "not_ok": sum(1 for c in calls if c.get("kind") == "call" and c.get("outcome") != "ok"),
                     "second_attempts": sum(1 for c in calls if c.get("kind") == "call" and c.get("attempt") == 2),
                     "notes": sum(1 for c in calls if c.get("kind") == "note"), "budget": 240,
                     "models_reported": sorted({m for c in calls for m in (c.get("model_reported") or [])})},
     "texts_with_fewer_than_3_readings": [d["id"] for d in detail if d.get("status") == "ok" and d["readings_ok"] < 3],
     "texts_failed": [d["id"] for d in detail if d.get("status") != "ok"]}

# stability of the three readings
ok = [d for d in detail if d.get("status") == "ok"]
swings = [d["stability"]["largest_swing"] for d in ok]
S["three_reading_stability"] = {
    "texts": len(ok), "same_top_all_3": sum(1 for d in ok if d["stability"]["same_top"]),
    "same_label_all_3": sum(1 for d in ok if d["stability"]["same_label"]),
    "median_largest_swing": statistics.median(swings), "max_largest_swing": max(swings), "min_largest_swing": min(swings),
    "assignment_4_median_largest_swing_for_comparison": 22.5}

S["three_reading_stability_by_brand"] = {
    b: {"texts": len(x), "same_top_all_3": sum(1 for d in x if d["stability"]["same_top"]),
        "same_label_all_3": sum(1 for d in x if d["stability"]["same_label"]),
        "median_largest_swing": statistics.median(d["stability"]["largest_swing"] for d in x)}
    for b in ["Nike", "NASA", "Apple", "Dove"] for x in [[d for d in ok if d["brand"] == b]]}
S["texts_where_brand_name_did_not_occur"] = [d["id"] for d in ok if not d["name_masked"]]
S["cost_usd_reported_by_cli_sum"] = round(sum(c.get("cost_usd_reported") or 0 for c in calls), 4)

# which archetype comes first, over all scored texts (skew check)
S["top_archetype_counts_middle_scores"] = dict(collections.Counter(r["top_two"][0] for r in scored).most_common())
S["top_archetype_counts_single_readings"] = dict(collections.Counter(p["top"] for d in ok for p in d["per_reading"]).most_common())
S["label_counts"] = dict(collections.Counter(r["label"] for r in scored))
S["mean_middle_score_by_archetype_all_texts"] = {a: round(statistics.mean(r["scores"][a] for r in scored), 1) for a in A}

brands = {}
with open(os.path.join(D, "genre-profiles.csv"), "w", newline="", encoding="utf-8") as f, \
     open(os.path.join(D, "brand-average-profiles.csv"), "w", newline="", encoding="utf-8") as g:
    w = csv.writer(f); w.writerow(["brand", "published_archetype", "genre", "date", "word_count", "label", "top", "second",
                                   "published_rank", "published_place"] + [a + "_mid" for a in A] + [a + "_min" for a in A] + [a + "_max" for a in A] + [a + "_share" for a in A] + ["source_url"])
    w2 = csv.writer(g); w2.writerow(["brand", "published_archetype", "texts", "archetype", "mean_middle_score", "lowest_middle_score_across_genres",
                                     "highest_middle_score_across_genres", "lowest_single_reading", "highest_single_reading", "mean_share_percent", "rank"])
    for b in ["Nike", "NASA", "Apple", "Dove"]:
        gr = [r for r in rows if r["brand"] == b and r["kind"] == "genre"]
        if not gr:
            continue
        pub = gr[0]["published_archetype"]
        for r in gr:
            w.writerow([b, pub, r["genre"], r["date"], r["word_count"], r["label"], r["top_two"][0], r["top_two"][1],
                        rank_of(r["scores"], pub), place(r)] + [r["scores"][a] for a in A] + [r["score_min"][a] for a in A] +
                       [r["score_max"][a] for a in A] + [r["shares"][a] for a in A] + [r["source_url"]])
        mean = {a: round(statistics.mean(r["scores"][a] for r in gr), 1) for a in A}
        share = {a: round(statistics.mean(r["shares"][a] for r in gr), 1) for a in A}
        prof = {a: {"mean_middle": mean[a], "genre_low": min(r["scores"][a] for r in gr), "genre_high": max(r["scores"][a] for r in gr),
                    "reading_low": min(r["score_min"][a] for r in gr), "reading_high": max(r["score_max"][a] for r in gr),
                    "mean_share": share[a]} for a in A}
        order = sorted(A, key=lambda x: (-mean[x], A.index(x)))
        for a in A:
            p = prof[a]
            w2.writerow([b, pub, len(gr), a, p["mean_middle"], p["genre_low"], p["genre_high"], p["reading_low"], p["reading_high"], p["mean_share"], order.index(a) + 1])
        brands[b] = {
            "published_archetype": pub, "genre_texts": len(gr), "average_profile": prof,
            "top_three_by_mean_middle": [{"archetype": a, **prof[a]} for a in order[:3]],
            "published_rank_in_average_profile": order.index(pub) + 1,
            "published_mean_middle": mean[pub],
            "by_genre": [{"genre": r["genre"], "label": r["label"], "top_two": r["top_two"], "top_scores": [r["scores"][x] for x in r["top_two"]],
                          "published_score": r["scores"][pub], "published_range": [r["score_min"][pub], r["score_max"][pub]],
                          "published_rank": rank_of(r["scores"], pub), "published_place": place(r)} for r in gr],
            "published_place_counts_by_genre": dict(collections.Counter(place(r) for r in gr)),
            "distinct_top_archetypes_across_genres": sorted({r["top_two"][0] for r in gr}),
            "largest_change_across_genres": max(({"archetype": a, "low": prof[a]["genre_low"], "high": prof[a]["genre_high"],
                                                  "points": prof[a]["genre_high"] - prof[a]["genre_low"]} for a in A), key=lambda x: x["points"]),
            "median_change_across_genres_over_12": statistics.median(prof[a]["genre_high"] - prof[a]["genre_low"] for a in A),
        }
        tr = sorted([r for r in rows if r["brand"] == b and r["kind"] == "time"], key=lambda r: r["date"])
        if tr:
            brands[b]["time"] = {
                "points": len(tr), "first": tr[0]["date"], "last": tr[-1]["date"],
                "published_place_counts": dict(collections.Counter(place(r) for r in tr)),
                "series": [{"date": r["date"], "genre": r["genre"], "label": r["label"], "top_two": r["top_two"],
                            "top_scores": [r["scores"][x] for x in r["top_two"]], "published_score": r["scores"][pub],
                            "published_range": [r["score_min"][pub], r["score_max"][pub]],
                            "published_rank": rank_of(r["scores"], pub), "published_place": place(r),
                            "copied_from_genre_row": bool(r.get("note"))} for r in tr]}
S["brands"] = brands

with open(os.path.join(D, "timeseries.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["brand", "published_archetype", "date", "page_type", "word_count", "label", "top", "second", "published_rank",
                                   "published_place", "copied_from_genre_row"] + [a + "_mid" for a in A] + [a + "_min" for a in A] + [a + "_max" for a in A] + [a + "_share" for a in A] + ["source_url"])
    for r in sorted([r for r in rows if r["kind"] == "time"], key=lambda r: (r["brand"], r["date"])):
        pub = r["published_archetype"]
        w.writerow([r["brand"], pub, r["date"], r["genre"], r["word_count"], r["label"], r["top_two"][0], r["top_two"][1], rank_of(r["scores"], pub),
                    place(r), "yes" if r.get("note") else "no"] + [r["scores"][a] for a in A] + [r["score_min"][a] for a in A] + [r["score_max"][a] for a in A] + [r["shares"][a] for a in A] + [r["source_url"]])

# near-duplicate texts: how far do scores move when the words barely change?
ex = [e for e in excerpts.values()]
pairs = []
for i in range(len(ex)):
    for j in range(i + 1, len(ex)):
        if ex[i]["brand"] != ex[j]["brand"]:
            continue
        sim = difflib.SequenceMatcher(None, ex[i]["text"].split(), ex[j]["text"].split()).ratio()
        if sim >= 0.6:
            ri = next((r for r in scored if r["source_url"] == ex[i]["source_url"] and r["date"] == ex[i]["date"]), None)
            rj = next((r for r in scored if r["source_url"] == ex[j]["source_url"] and r["date"] == ex[j]["date"]), None)
            if ri and rj:
                diffs = {a: abs(ri["scores"][a] - rj["scores"][a]) for a in A}
                pairs.append({"a": ex[i]["id"], "b": ex[j]["id"], "word_overlap_ratio": round(sim, 2),
                              "largest_middle_score_difference": max(diffs.values()), "on": max(diffs, key=diffs.get),
                              "top_a": ri["top_two"][0], "top_b": rj["top_two"][0], "label_a": ri["label"], "label_b": rj["label"]})
S["near_duplicate_texts"] = pairs
allr = [r for r in rows if not r.get("note")]
S["published_place_all_scored_texts"] = {b: dict(collections.Counter(place(r) for r in allr if r["brand"] == b)) for b in brands}
json.dump(S, open(os.path.join(D, "summary.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("ok", S["texts_scored"], S["model_calls"])
