"""Reads the Assignment 4 batch run and prints the few counts the article quotes.

Run:  python3 measured_results.py > measured-results.txt

Source: ../04-scale-and-intelligence/runs/s50.jsonl and s50.summary.json (read only; that folder
belongs to Assignment 4). If that run is redone, run this again and update the article's numbers.
These are counts from one run. They are not an accuracy figure: the "reference" archetype is the
strategy board's own assignment for the brand, which is an interpretation.
"""
import collections, json, os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "04-scale-and-intelligence", "runs")
rows = [json.loads(l) for l in open(os.path.join(SRC, "s50.jsonl")) if l.strip()]
summ = json.load(open(os.path.join(SRC, "s50.summary.json")))
labels = collections.Counter(r["label"] for r in rows)
by = collections.defaultdict(list)
for r in rows:
    by[r["record_id"]].append(r)
rep = {k: v for k, v in by.items() if len(v) > 1}
same_top = sum(len(set(x["top"] for x in v)) == 1 for v in rep.values())
same_label = sum(len(set(x["label"] for x in v)) == 1 for v in rep.values())
print("Source: assignments/04-scale-and-intelligence/runs/s50.jsonl")
print("Run finished: %s, via %s" % (summ["finished"], summ["via"]))
print("Requests: %d, status ok: %d, output contract pass: %d" % (len(rows), summ["status_counts"].get("ok", 0), summ["contract_pass"]))
print("Distinct pieces of copy: %d, from %d brands" % (len(by), len(set(r["brand"] for r in rows))))
print("Labels: Single %d, Mixed %d, Confused %d" % (labels["Single"], labels["Mixed"], labels["Confused"]))
print("Board's reference archetype was the top score: %d of %d" % (sum(r["top"] == r["archetype_reference"] for r in rows), len(rows)))
print("Board's reference archetype was in the top two: %d of %d" % (sum(r["archetype_reference"] in (r["top"], r["second"]) for r in rows), len(rows)))
print("Pieces of copy scored more than once: %d" % len(rep))
print("  same top archetype every time: %d of %d" % (same_top, len(rep)))
print("  same label every time: %d of %d" % (same_label, len(rep)))
for k, v in sorted(rep.items()):
    print("  %-34s %s" % (k, "; ".join("%s/%s %s" % (x["top"], x["second"], x["label"]) for x in v)))
