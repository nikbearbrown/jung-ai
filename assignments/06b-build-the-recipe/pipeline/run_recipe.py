"""Run the Jung AI recipe (../recipe_jung-ai.md) end to end: four layers, four phase gates.

Usage: python3 pipeline/run_recipe.py               (from assignments/06b-build-the-recipe)
       python3 pipeline/run_recipe.py --data-only   layers 1 and 2 only, no model call

  Layer 1  external sources -> data/raw/            the Assignment 3 captures, as received. NOT fetched again.
  Layer 2  data/raw/ -> data/verified/              the Assignment 3 quality gate, one folder per source
  Layer 3  tool                                     four verified records, each read three times
  Layer 4  logs/reports/                            one report a brand manager can read, plus wheels

Code is reused, not copied: the gate rules come from ../03-data-pipeline/scripts/clean.py, the three
agents and the label rule from ../04-scale-and-intelligence/pipeline/jung.py, and the three-readings
step from ../06a-wrap-your-tool/app/engine.py. This file only moves data between layers, checks the
gates and writes the log.

Gates: the automatic checks run here and are logged. A gate's HUMAN decision is not made by this
script. It is logged as "not given: needs a person". A gate that fails its hard-stop check stops the run.
Python standard library only. Model calls: at most JUNG_CALL_BUDGET (set below).
"""
import csv, datetime, hashlib, json, os, random, re, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSIGN = os.path.dirname(ROOT)
A3 = os.path.join(ASSIGN, "03-data-pipeline")
RAW, VER, LOGS = os.path.join(ROOT, "data", "raw"), os.path.join(ROOT, "data", "verified"), os.path.join(ROOT, "logs")
REPORTS, HANDOFFS = os.path.join(LOGS, "reports"), os.path.join(LOGS, "handoffs")
os.environ["JUNG_LEDGER"] = os.path.join(LOGS, "model-calls.jsonl")
os.environ["JUNG_CALL_BUDGET"] = "34"
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(A3, "scripts"))
sys.path.insert(0, os.path.join(ASSIGN, "06a-wrap-your-tool", "app"))
sys.path.insert(0, HERE)
import clean as a3        # noqa: E402  Assignment 3 gate rules (importing it runs nothing)
import engine             # noqa: E402  three readings; imports the Assignment 4 pipeline
import report             # noqa: E402  this folder: writes the readable report

SOURCES = ["home_page", "app_store", "rss_feed"]
CONFIG = json.load(open(os.path.join(ROOT, "brand_config.json"), encoding="utf-8"))
RUN = CONFIG["run_settings"]
TODAY = datetime.date.today().isoformat()
EVENTS = []
DATA_ONLY = "--data-only" in sys.argv
LOGBASE = "run-log-data-only" if DATA_ONLY else "run-log"      # a data-only check never overwrites the full run's log


def log(kind, **row):
    row = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "event": kind, **row}
    EVENTS.append(row)
    with open(os.path.join(LOGS, LOGBASE + ".jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(json.dumps(row, ensure_ascii=False)[:260], flush=True)


def gate(number, jtype, name, checks, flags, hard_stop):
    """checks: {text: bool} must all hold. flags: list of things for a person to look at."""
    failed = [k for k, v in checks.items() if not v]
    outcome = "stopped" if (failed and hard_stop) else "flagged" if (failed or flags) else "passed"
    log("phase_gate", gate=number, judgment_type=jtype, name=name, outcome=outcome,
        checks=checks, flags=flags,
        conductor_decision=("stop the run" if outcome == "stopped" else "continue" + (", flags carried into the report" if flags or failed else "")),
        decided_by="conductor (Claude Code), from the automatic checks only",
        human_decision="not given: needs a person")
    if outcome == "stopped":
        finish("stopped at gate %d" % number)
        sys.exit(2)
    return outcome


def finish(status):
    log("run_end", status=status, model_calls_logged=0 if DATA_ONLY else sum(1 for l in open(os.environ["JUNG_LEDGER"], encoding="utf-8") if '"kind": "call"' in l) if os.path.exists(os.environ["JUNG_LEDGER"]) else 0)
    report.write_run_log(os.path.join(LOGS, LOGBASE + ".md"), EVENTS)


def read_jsonl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def write_jsonl(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main():
    for d in (LOGS, REPORTS, HANDOFFS):
        os.makedirs(d, exist_ok=True)
    for old in ((LOGBASE + ".jsonl",) if DATA_ONLY else (LOGBASE + ".jsonl", "model-calls.jsonl")):
        if os.path.exists(os.path.join(LOGS, old)):
            os.remove(os.path.join(LOGS, old))
    log("run_start", recipe="recipe_jung-ai.md", config="brand_config.json", run_date=TODAY,
        conductor="Claude Code running pipeline/run_recipe.py", model=engine.jung.MODEL,
        model_call_budget=int(os.environ["JUNG_CALL_BUDGET"]))

    # ---- Gate 0: Pipeline Approval -------------------------------------------------------
    planned = RUN["records_to_score"] * (RUN["readings_per_record"] * 2 + 1)
    gate(0, "PA", "Pipeline approval before the run",
         {"planned model calls (%d) fit the budget (%s)" % (planned, os.environ["JUNG_CALL_BUDGET"]): planned <= int(os.environ["JUNG_CALL_BUDGET"]),
          "nothing is fetched from outside in this run": RUN["fetch_fresh_data"] is False,
          "nothing is published, posted or sent by this run": True},
         [], hard_stop=True)
    EVENTS[-1]["human_decision"] = ("given before the run: the project owner asked for this run, on the saved data, "
                                    "inside a shared budget of 60 model calls")
    write_jsonl(os.path.join(LOGS, LOGBASE + ".jsonl"), EVENTS)

    # ---- Layer 1: external sources -> data/raw/ ------------------------------------------
    raw, counts = {}, {}
    for s in SOURCES:
        src = os.path.join(A3, "data", "raw", s + ".jsonl")
        dst = os.path.join(RAW, s, f"{s}-as-received-2026-11-30.jsonl")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(src):
            shutil.copyfile(src, dst)
        raw[s] = read_jsonl(dst) if os.path.exists(dst) else []
        counts[s] = len(raw[s])
        summary = json.load(open(os.path.join(A3, "logs", s + ".summary.json"), encoding="utf-8"))
        log("step", step="1.%d" % (SOURCES.index(s) + 1), layer=1, source=s, action="copied the saved capture; no network request made",
            output=os.path.relpath(dst, ROOT), records=counts[s], collected_on=summary["fetch_date"],
            collector_status=summary["status"], sha1=hashlib.sha1(open(dst, "rb").read()).hexdigest()[:12])
    json.dump(list(csv.DictReader(open(os.path.join(A3, "data", "manual-exclusions.csv"), newline="", encoding="utf-8"))),
              open(os.path.join(RAW, "manual-exclusions.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    need = RUN["min_raw_records_per_source"]
    basics = all(r.get("brand") and r.get("source_url") and r.get("fetch_date") for s in SOURCES for r in raw[s])
    gate(1, "IJ", "Ingest: did we get what we expected?",
         {**{f"{s}: {counts[s]} raw records, at least {need} expected": counts[s] >= need for s in SOURCES},
          "every raw record names its brand, its source URL and its fetch date": basics},
         ["The captures are from one day (2026-11-30, a sale weekend). Several home pages lead with offers."],
         hard_stop=True)

    # ---- Layer 2: data/raw/ -> data/verified/ --------------------------------------------
    excluded = {(r["brand"], r["source"]): r["reason"] for r in
                json.load(open(os.path.join(RAW, "manual-exclusions.json"), encoding="utf-8"))}
    seen, verified, rejected = {}, {s: [] for s in SOURCES}, {s: [] for s in SOURCES}
    for s in SOURCES:
        for r in raw[s]:
            text = re.sub(r"\s+", " ", r.get("text") or "").strip()
            r = {**r, "text": text, "word_count": len(text.split())}
            why = None
            if (r.get("brand"), r.get("source")) in excluded:
                why = "reviewed by hand: not the brand's own text"
            elif not text:
                why = "empty: no copy could be read from the page"
            elif not r.get("brand") or not r.get("source_url") or not a3.valid_date(r.get("fetch_date")):
                why = "missing brand, source URL or fetch date"
            elif r.get("archetype_reference") not in a3.ARCHETYPES:
                why = "reference archetype is not one of the 12"
            elif r["word_count"] < a3.MIN_WORDS:
                why = f"too short: under {a3.MIN_WORDS} words"
            elif r["word_count"] > a3.MAX_WORDS:
                why = f"too long: over the {a3.MAX_WORDS}-word excerpt cap"
            elif a3.BOILER.search(text):
                why = "boilerplate: cookie, JavaScript or block-page wording in the copy"
            elif not a3.looks_english(text):
                why = "language: does not look like English"
            else:
                key = hashlib.sha1(a3.norm(text).encode()).hexdigest()
                if key in seen:
                    why = "duplicate text"
                seen.setdefault(key, True)
            if why:
                rejected[s].append({"brand": r.get("brand"), "source": s, "source_url": r.get("source_url"),
                                    "word_count": r["word_count"], "reason": why})
            else:
                if r.get("published_date") and not a3.valid_date(r["published_date"]):
                    r["published_date"] = None
                r["language"] = "en"
                verified[s].append(r)
    reference = {r["record_id"]: r for r in read_jsonl(os.path.join(A3, "data", "brand_copy.jsonl"))}
    by_key = {(r["brand"], r["source"], r["source_url"], r["text"]): r["record_id"] for r in reference.values()}
    same = True
    for s in SOURCES:
        for r in verified[s]:
            r["record_id"] = by_key.get((r["brand"], r["source"], r["source_url"], r["text"]))
            same = same and r["record_id"] is not None
        verified[s].sort(key=lambda r: r["record_id"] or "")
        write_jsonl(os.path.join(VER, s, "records.jsonl"), [{k: r.get(k) for k in a3.FIELDS} for r in verified[s]])
        write_jsonl(os.path.join(RAW, "rejected", s, "rejected.jsonl"), rejected[s])
        log("step", step="2.%d" % (SOURCES.index(s) + 1), layer=2, source=s, action="applied the quality gate to every raw record",
            output=f"data/verified/{s}/records.jsonl", verified=len(verified[s]),
            rejects=f"data/raw/rejected/{s}/rejected.jsonl", rejected=len(rejected[s]),
            rejected_by_reason={w: sum(1 for x in rejected[s] if x["reason"] == w) for w in sorted({x["reason"] for x in rejected[s]})})
    allv = [r for s in SOURCES for r in verified[s]]
    minv, maxshare = RUN["min_verified_records_per_source"], RUN["flag_if_source_reject_share_above"]
    flags = [f"{s}: {len(rejected[s])} of {counts[s]} raw records rejected ({round(100 * len(rejected[s]) / counts[s])}%), above the {round(maxshare * 100)}% line"
             for s in SOURCES if counts[s] and len(rejected[s]) / counts[s] > maxshare]
    flags.append("9 records were ruled out by a person reading publisher names (data/raw/manual-exclusions.json). "
                 "The other publishers were not checked beyond the name.")
    json.dump({"generated": time.strftime("%Y-%m-%dT%H:%M:%S"), "run_date": TODAY, "data_collected_on": "2026-11-30",
               "per_source": {s: {"raw": counts[s], "verified": len(verified[s]), "rejected": len(rejected[s]),
                                  "rejected_by_reason": {w: sum(1 for x in rejected[s] if x["reason"] == w) for w in sorted({x["reason"] for x in rejected[s]})}}
                              for s in SOURCES},
               "total": {"raw": sum(counts.values()), "verified": len(allv), "rejected": sum(len(v) for v in rejected.values())},
               "matches_assignment_3_clean_set": same and len(allv) == len(reference)},
              open(os.path.join(VER, "verification-summary.json"), "w", encoding="utf-8"), indent=1)
    gate(2, "IJ", "GIGO gate: does the data meet the quality standard?",
         {**{f"{s}: {len(verified[s])} verified records, at least {minv} needed": len(verified[s]) >= minv for s in SOURCES},
          "every verified record has brand, reference archetype, https source URL, fetch date and text":
              all(r.get("brand") and r.get("archetype_reference") in a3.ARCHETYPES and str(r.get("source_url", "")).startswith("https://")
                  and a3.valid_date(r.get("fetch_date")) and r.get("text") for r in allv),
          f"every verified text is {a3.MIN_WORDS} to {a3.MAX_WORDS} words": all(a3.MIN_WORDS <= r["word_count"] <= a3.MAX_WORDS for r in allv),
          "no two verified records share the same text": len({a3.norm(r["text"]) for r in allv}) == len(allv),
          "the verified set is the same %d records Assignment 3 produced" % len(reference): same and len(allv) == len(reference)},
         flags, hard_stop=True)

    if DATA_ONLY:                          # layers 1 and 2 only: no model call
        finish("stopped on request after gate 2 (--data-only)")
        return

    # ---- Layer 3: tool / AI processing ---------------------------------------------------
    rng = random.Random(RUN["selection_seed"])
    picks, used_arch, used_brand = [], set(), set()
    for s, n in RUN["records_per_source"].items():
        pool = [r for r in verified[s] if r["word_count"] >= RUN["min_words_to_score"]]
        rng.shuffle(pool)
        for r in pool:
            if n and r["archetype_reference"] not in used_arch and r["brand"] not in used_brand:
                picks.append(r); used_arch.add(r["archetype_reference"]); used_brand.add(r["brand"]); n -= 1
    log("step", step="3.0", layer=3, action="picked the records to score", seed=RUN["selection_seed"],
        picked=[{"record_id": r["record_id"], "reference_archetype": r["archetype_reference"], "words": r["word_count"]} for r in picks])
    results = []
    for i, r in enumerate(picks, 1):
        body = {"run_id": "recipe-" + r["record_id"], "copy": r["text"], "name": r["brand"], "whose_brand": "organization",
                "copy_type": "website" if r["source"] != "rss_feed" else "social_post",
                "intended_archetype": r["archetype_reference"]}
        out = engine.analyze(body, readings=RUN["readings_per_record"])
        json.dump({"record": {k: r.get(k) for k in a3.FIELDS if k != "text"}, "reply": out},
                  open(os.path.join(HANDOFFS, r["record_id"] + ".json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        results.append((r, out))
        ok = out["status"] == "ok"
        log("step", step="3.%d" % i, layer=3, record_id=r["record_id"], action="read three times, combined, coached",
            output=f"logs/handoffs/{r['record_id']}.json", status=out["status"], seconds=out.get("seconds"),
            readings_ok=out.get("readings_ok"), label=out["result"]["scorer"]["label"] if ok else None,
            top_two=[(t["archetype"], t["score"]) for t in out["result"]["scorer"]["top_two"]] if ok else None,
            per_reading=[(x["top"], x["top_score"], x["label"]) for x in out["readings"]] if ok else None,
            stability=out["stability"]["verdict"] if ok else None, largest_swing=out["stability"]["largest_swing"] if ok else None,
            contract_check_passed=out["contract_check"]["passed"] if ok else None, error=None if ok else out.get("message"))
    good = [(r, o) for r, o in results if o["status"] == "ok"]
    unsteady = [r["record_id"] for r, o in good if o["stability"]["verdict"] != "steady"]
    flags = []
    if unsteady:
        flags.append(f"{len(unsteady)} of {len(good)} results are not steady across the three readings: " + ", ".join(unsteady)
                     + ". Each is reported as a leaning, with its spread.")
    tops = [o["result"]["scorer"]["top_two"][0]["archetype"] for _, o in good]
    flags.append("Top archetypes in this batch: " + ", ".join(f"{a} {tops.count(a)}" for a in sorted(set(tops)))
                 + ". Too few records to judge a lean toward one archetype.")
    gate(3, "TO", "Tool output review: can the AI output be used?",
         {"every picked record finished (status ok)": len(good) == len(results) and bool(results),
          "every result passes the independent contract check": all(o["contract_check"]["passed"] for _, o in good),
          "every quoted phrase is in the copy word for word": all(e["phrase"] in o["result"]["input"]["copy"] for _, o in good for e in o["result"]["extractor"]["evidence"]),
          "all three readings finished for every record": all(o["readings_ok"] == RUN["readings_per_record"] for _, o in good)},
         flags, hard_stop=True)

    # ---- Layer 4: logs/reports/ -> user --------------------------------------------------
    name = f"jung-ai-copy-test-report-{TODAY}.md"
    written = report.write_report(os.path.join(REPORTS, name), good, TODAY, engine.config()["measured"])
    log("step", step="4.1", layer=4, action="wrote the report and one wheel per record", output="logs/reports/" + name, files=written)
    text = open(os.path.join(REPORTS, name), encoding="utf-8").read()
    gate(4, "TO", "Report review before it reaches the user",
         {"the report has a section for every scored record": all(("## " + r["brand"]) in text for r, _ in good),
          "every score in the summary table equals the saved result": report.summary_matches(text, good),
          "every result that is not steady says so in the report": all((o["stability"]["verdict"] == "steady") or ("Not steady" in text.split("## " + r["brand"])[1].split("\n## ")[0]) for r, o in good),
          "the report holds no raw JSON": "{\"" not in text},
         ["A person has not read the report. It must not go to a brand team until someone has.",
          "The intended archetype in each section is the reference label from Nina's board, not the brand's own stated intent."],
         hard_stop=False)
    finish("finished: all four layers ran")
    listing = ["# Listing of `logs/reports/` after the run", "",
               f"Written by `pipeline/run_recipe.py` on {TODAY}. This stands in for the folder screenshot the brief asks for.", "",
               "| File | Bytes | Modified |", "|---|---|---|"]
    for f in sorted(os.listdir(REPORTS)):
        st = os.stat(os.path.join(REPORTS, f))
        listing.append(f"| `{f}` | {st.st_size:,} | {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(st.st_mtime))} |")
    open(os.path.join(LOGS, "reports-listing.md"), "w", encoding="utf-8").write("\n".join(listing) + "\n")


if __name__ == "__main__":
    main()
