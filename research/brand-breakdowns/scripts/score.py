"""Part C scoring: three readings of every excerpt, through the existing Jung AI scorer.

No new prompt and no new scoring rule. This imports assignments/06a-wrap-your-tool/app/engine.py
(the three-readings wrapper), which imports assignments/04-scale-and-intelligence/pipeline/jung.py
(Pattern Extractor + Archetype Scorer prompts, `claude -p --model claude-haiku-5-5`).

  per text: 3 readings x 2 model calls (Extractor, Scorer) = 6 calls. No Voice Coach call (no intent given).
  the brand name is masked as [brand] before scoring (engine.mask), as in Assignment 6A.
  middle score = median of the three readings; range = lowest and highest reading.
  label = the fixed rule in jung.py applied to the twelve middle scores.
  shares = each middle score / sum of the twelve middle scores x 100. A display convenience only.

Texts are scored one after another, so at most 3 model calls run at once.
The call log is data/model-calls.jsonl; the hard budget is 240 real calls and jung.py enforces it.
Reads data/excerpts.jsonl; appends to data/readings.jsonl and data/readings-detail.jsonl.
Already-scored ids are skipped, so the script can be re-run as new excerpts arrive.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE)
REPO = os.path.normpath(os.path.join(BASE, "..", ".."))
os.environ["JUNG_LEDGER"] = os.path.join(BASE, "data", "model-calls.jsonl")
os.environ["JUNG_CALL_BUDGET"] = "240"
os.environ.setdefault("JUNG_MODEL", "claude-haiku-5-5")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(REPO, "assignments", "06a-wrap-your-tool", "app"))
import engine                                   # noqa: E402
jung = engine.jung

PUBLISHED = {"Nike": "Hero", "NASA": "Explorer", "Apple": "Creator", "Dove": "Innocent"}   # the wheels' assignment
OUT = os.path.join(BASE, "data", "readings.jsonl")
DETAIL = os.path.join(BASE, "data", "readings-detail.jsonl")
A = jung.ARCHETYPES


def shares(mid):
    tot = sum(mid.values())
    if tot == 0:
        return {a: 0.0 for a in A}
    s = {a: round(100 * mid[a] / tot, 1) for a in A}
    top = max(A, key=lambda a: s[a])                 # put the rounding remainder on the largest share
    s[top] = round(s[top] + (100 - sum(s.values())), 1)
    return s


def main():
    done = set()
    if os.path.exists(DETAIL):
        done = {json.loads(l)["id"] for l in open(DETAIL, encoding="utf-8") if l.strip()}
    only = sys.argv[1:] or None
    for line in open(os.path.join(BASE, "data", "excerpts.jsonl"), encoding="utf-8"):
        e = json.loads(line)
        if e["id"] in done or (only and not any(o in e["id"] for o in only)):
            continue
        if jung.real_calls_so_far() + 6 > int(os.environ["JUNG_CALL_BUDGET"]):
            print("STOP: not enough budget left for", e["id"]); break
        r = engine.analyze({"copy": e["text"], "whose_brand": "organization", "copy_type": "website",
                            "name": e["brand"], "run_id": e["id"][:56], "intended_archetype": None})
        if r.get("status") != "ok":
            print("FAILED", e["id"], r.get("message"), r.get("detail"))
            with open(DETAIL, "a", encoding="utf-8") as f:
                f.write(json.dumps({"id": e["id"], "status": "failed", "detail": r.get("detail") or r.get("message")}) + "\n")
            continue
        mid = r["result"]["scorer"]["scores"]
        row = {"brand": e["brand"], "published_archetype": PUBLISHED[e["brand"]], "kind": e["kind"],
               "genre": e["genre"], "date": e["date"], "source_url": e["source_url"],
               "word_count": e["word_count"], "scores": mid,
               "score_min": {a: r["spread"][a]["min"] for a in A},
               "score_max": {a: r["spread"][a]["max"] for a in A},
               "shares": shares(mid), "top_two": [t["archetype"] for t in r["result"]["scorer"]["top_two"]],
               "label": r["result"]["scorer"]["label"], "readings": r["readings_ok"],
               "excerpt": " ".join(e["text"].split()[:40])}
        with open(OUT, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        with open(DETAIL, "a", encoding="utf-8") as f:
            f.write(json.dumps({"id": e["id"], "status": "ok", "brand": e["brand"], "kind": e["kind"],
                                "genre": e["genre"], "date": e["date"], "name_masked": r["name_masked"],
                                "readings_ok": r["readings_ok"], "seconds": r["seconds"],
                                "stability": r["stability"],
                                "per_reading": [{"reading": x["reading"], "top": x["top"], "label": x["label"],
                                                 "scores": x["scores"]} for x in r["readings"]],
                                "warnings": r["warnings"]}, ensure_ascii=False) + "\n")
        print(e["id"], row["label"], row["top_two"], {a: mid[a] for a in row["top_two"]},
              "calls so far", jung.real_calls_so_far(), flush=True)


if __name__ == "__main__":
    main()
