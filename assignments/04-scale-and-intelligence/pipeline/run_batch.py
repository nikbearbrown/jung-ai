"""Send one stage of requests through the workflow and time every one.

Usage: python3 pipeline/run_batch.py STAGE CONCURRENCY [n8n|python]
  n8n     POST each request to the local webhook  http://127.0.0.1:5699/webhook/jung-ai-copy-test
  python  run the same chain in-process (fallback if n8n is not running)

Writes outputs/handoffs/<run_id>.json   the hand-off for every request
       runs/<stage>.jsonl               one timing row per request
       runs/<stage>.summary.json        wall time, per-request times, failures, contract checks
"""
import json, os, statistics, subprocess, sys, tempfile, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
from check_handoff import check
URL = os.environ.get("JUNG_WEBHOOK", "http://127.0.0.1:5699/webhook/jung-ai-copy-test")
stage, conc = sys.argv[1], int(sys.argv[2])
via = sys.argv[3] if len(sys.argv) > 3 else "n8n"
reqs = [json.loads(l) for l in open(os.path.join(ROOT, "inputs", "requests.jsonl"), encoding="utf-8")]
reqs = [q for q in reqs if q["stage"] == stage]
T0 = time.time()


def one(q):
    start = time.time()
    row = {"run_id": q["body"]["run_id"], "stage": stage, "via": via, "brand": q["brand"],
           "record_id": q["record_id"], "archetype_reference": q["archetype_reference"],
           "repeat": q["repeat"], "started_at_s": round(start - T0, 2)}
    h, http = None, None
    try:
        if via == "n8n":
            req = urllib.request.Request(URL, data=json.dumps(q["body"]).encode("utf-8"),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=600) as r:
                http = r.status
                h = json.loads(r.read().decode("utf-8"))
        else:
            with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
                json.dump(q["body"], f)
            h = json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "pipeline", "jung.py"), "run", f.name],
                                          capture_output=True, text=True).stdout)
            os.unlink(f.name)
    except urllib.error.HTTPError as e:
        http, row["transport_error"] = e.code, f"HTTP {e.code}"
    except Exception as e:
        row["transport_error"] = f"{type(e).__name__}: {e}"[:200]
    row["seconds"] = round(time.time() - start, 2)
    row["http_status"] = http
    if h is None:
        row.update({"status": "no_response", "contract": "not checked"})
        return row
    json.dump(h, open(os.path.join(ROOT, "outputs", "handoffs", row["run_id"] + ".json"), "w"),
              ensure_ascii=False, indent=2)
    problems = check(h)
    row.update({"status": h.get("status"), "error": h.get("error"),
                "contract": "PASS" if not problems else "FAIL: " + "; ".join(problems)})
    if h.get("status") == "ok":
        row.update({"top": h["scorer"]["top_two"][0]["archetype"], "second": h["scorer"]["top_two"][1]["archetype"],
                    "label": h["scorer"]["label"], "evidence": len(h["extractor"]["evidence"]),
                    "match": h["coach"]["match"], "flags": len(h["coach"]["flagged_phrases"])})
    return row


with ThreadPoolExecutor(max_workers=conc) as ex:
    rows = list(ex.map(one, reqs))
wall = round(time.time() - T0, 2)
with open(os.path.join(ROOT, "runs", stage + ".jsonl"), "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
secs = sorted(r["seconds"] for r in rows)
summary = {"stage": stage, "via": via, "requests": len(rows), "concurrency": conc, "wall_seconds": wall,
           "requests_per_minute": round(60 * len(rows) / wall, 1),
           "per_request_seconds": {"min": secs[0], "median": statistics.median(secs), "max": secs[-1],
                                   "mean": round(statistics.mean(secs), 2)},
           "status_counts": {s: sum(1 for r in rows if r["status"] == s) for s in sorted({r["status"] for r in rows})},
           "contract_pass": sum(1 for r in rows if r["contract"] == "PASS"),
           "contract_fail": sum(1 for r in rows if r["contract"].startswith("FAIL")),
           "finished": time.strftime("%Y-%m-%dT%H:%M:%S")}
json.dump(summary, open(os.path.join(ROOT, "runs", stage + ".summary.json"), "w"), indent=1)
print(json.dumps(summary))
