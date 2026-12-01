"""Give each time series a 2026 point without spending model calls.

The current about/mission page (NASA, Nike) and the current news release (Apple) were already scored
as kind=genre rows. This copies those three rows into data/readings.jsonl as kind=time rows with a
"note" field saying so. Same text, same three readings, nothing scored again. Safe to re-run.
"""
import json, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(BASE, "data", "readings.jsonl")
rows = [json.loads(l) for l in open(P, encoding="utf-8") if l.strip()]
PICK = {("NASA", "about page"): "about page", ("Nike", "mission page"): "about page", ("Apple", "news release"): "news release"}
have = {(r["brand"], r["date"]) for r in rows if r["kind"] == "time"}
with open(P, "a", encoding="utf-8") as f:
    for r in rows:
        k = (r["brand"], r["genre"])
        if r["kind"] == "genre" and k in PICK and (r["brand"], r["date"]) not in have:
            t = dict(r, kind="time", genre=PICK[k],
                     note="same text and same three readings as the kind=genre row for this URL; not scored again")
            f.write(json.dumps(t, ensure_ascii=False) + "\n"); print("added", r["brand"], r["date"])
