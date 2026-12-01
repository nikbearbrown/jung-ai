"""Clean the three raw source files into one data set, and count everything.

Usage: python3 scripts/clean.py
Reads  data/raw/home_page.jsonl, app_store.jsonl, rss_feed.jsonl (a missing file = source unavailable)
Writes data/brand_copy.jsonl, data/brand_copy.csv   clean records only
       data/rejected.jsonl                           every dropped record, with the reason
Reads  data/manual-exclusions.csv if present: records ruled out by a person, with the reason
       data/quality-report.json                      all counts quoted in the README
Prints one JSON summary line on stdout for the n8n workflow.
"""
import csv
import datetime
import hashlib
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
SOURCES = ["home_page", "app_store", "rss_feed"]
MIN_WORDS = 20          # the same minimum the copy test uses (Assignment 2, edge cases)
MAX_WORDS = 120         # excerpt cap: this is other people's text, so keep it short
FIELDS = ["record_id", "brand", "archetype_reference", "source", "source_url", "title",
          "published_date", "fetch_date", "language", "word_count", "text"]
ARCHETYPES = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover",
              "Jester", "Caregiver", "Creator", "Ruler"]
STOP = set("the and to of a in for is you your with our we that on it are this be as at from by "
           "or an all more can have will not".split())
BOILER = re.compile(r"cookie|javascript|privacy policy|all rights reserved|access denied|captcha|"
                    r"enable js|page not found|your browser|verify you are human|just a moment", re.I)
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def valid_date(s):
    if not s or not DATE.match(s):
        return False
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def looks_english(text):
    w = re.findall(r"[a-zA-Z']+", text.lower())
    if not w:
        return False
    ascii_share = sum(1 for c in text if ord(c) < 128) / max(len(text), 1)
    stop_share = sum(1 for x in w if x in STOP) / len(w)
    return ascii_share >= 0.9 and stop_share >= 0.12


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def main():
    raw, per_source, unavailable = [], {}, []
    for s in SOURCES:
        path = os.path.join(DATA, "raw", s + ".jsonl")
        rows = [json.loads(l) for l in open(path, encoding="utf-8")] if os.path.exists(path) else []
        if not rows:
            unavailable.append(s)
        per_source[s] = {"raw": len(rows), "clean": 0}
        raw += rows

    clean, rejected, seen = [], [], {}
    reasons = {}
    # records a person reviewed and ruled out (wrong publisher and so on), with the reason
    excl_path = os.path.join(DATA, "manual-exclusions.csv")
    excluded = {}
    if os.path.exists(excl_path):
        for row in csv.DictReader(open(excl_path, newline="", encoding="utf-8")):
            excluded[(row["brand"], row["source"])] = row["reason"]

    def reject(r, why):
        reasons[why] = reasons.get(why, 0) + 1
        rejected.append({"brand": r.get("brand"), "source": r.get("source"),
                         "source_url": r.get("source_url"), "word_count": r.get("word_count"),
                         "reason": why})

    for r in raw:
        text = re.sub(r"\s+", " ", r.get("text") or "").strip()
        r["text"], r["word_count"] = text, len(text.split())
        if (r.get("brand"), r.get("source")) in excluded:
            reject(r, "reviewed by hand: not the brand's own text")
        elif not text:
            reject(r, "empty: no copy could be read from the page")
        elif not r.get("brand") or not r.get("source_url") or not valid_date(r.get("fetch_date")):
            reject(r, "missing brand, source URL or fetch date")
        elif r.get("archetype_reference") not in ARCHETYPES:
            reject(r, "reference archetype is not one of the 12")
        elif r["word_count"] < MIN_WORDS:
            reject(r, f"too short: under {MIN_WORDS} words")
        elif r["word_count"] > MAX_WORDS:
            reject(r, f"too long: over the {MAX_WORDS}-word excerpt cap")
        elif BOILER.search(text):
            reject(r, "boilerplate: cookie, JavaScript or block-page wording in the copy")
        elif not looks_english(text):
            reject(r, "language: does not look like English")
        else:
            key = hashlib.sha1(norm(text).encode()).hexdigest()
            if key in seen:
                reject(r, "duplicate text: same copy as " + seen[key])
                continue
            if r.get("published_date") and not valid_date(r["published_date"]):
                r["published_date"] = None
            r["language"] = "en"
            clean.append(r)
            seen[key] = "pending"
            per_source[r["source"]]["clean"] += 1

    clean.sort(key=lambda r: (ARCHETYPES.index(r["archetype_reference"]), r["brand"].lower(),
                              SOURCES.index(r["source"]), r["source_url"]))
    counters = {}
    for r in clean:
        slug = re.sub(r"[^a-z0-9]+", "-", r["brand"].lower()).strip("-")
        k = (slug, r["source"])
        counters[k] = counters.get(k, 0) + 1
        r["record_id"] = f"{slug}--{r['source']}--{counters[k]}"

    with open(os.path.join(DATA, "brand_copy.jsonl"), "w", encoding="utf-8") as f:
        for r in clean:
            f.write(json.dumps({k: r.get(k) for k in FIELDS}, ensure_ascii=False) + "\n")
    with open(os.path.join(DATA, "brand_copy.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in clean:
            w.writerow({k: r.get(k) for k in FIELDS})
    with open(os.path.join(DATA, "rejected.jsonl"), "w", encoding="utf-8") as f:
        for r in rejected:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # checks on the finished file: these must all hold, or the report says which failed
    essential = ["record_id", "brand", "archetype_reference", "source", "source_url", "fetch_date",
                 "text", "word_count"]
    checks = {
        "every clean record has all essential fields": all(all(r.get(k) not in (None, "") for k in essential) for r in clean),
        "every fetch_date is a valid YYYY-MM-DD date": all(valid_date(r["fetch_date"]) for r in clean),
        "every published_date is empty or a valid YYYY-MM-DD date": all(r.get("published_date") is None or valid_date(r["published_date"]) for r in clean),
        "record_id is unique": len({r["record_id"] for r in clean}) == len(clean),
        "no two clean records share the same text": len({norm(r["text"]) for r in clean}) == len(clean),
        "word_count matches the text": all(r["word_count"] == len(r["text"].split()) for r in clean),
        f"every text is {MIN_WORDS} to {MAX_WORDS} words": all(MIN_WORDS <= r["word_count"] <= MAX_WORDS for r in clean),
        "every source_url starts with https://": all(r["source_url"].startswith("https://") for r in clean),
    }
    by_arch = {a: {"records": 0, "brands": set()} for a in ARCHETYPES}
    for r in clean:
        by_arch[r["archetype_reference"]]["records"] += 1
        by_arch[r["archetype_reference"]]["brands"].add(r["brand"])
    wc = sorted(r["word_count"] for r in clean)
    report = {
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "raw_records": len(raw), "clean_records": len(clean), "rejected_records": len(rejected),
        "quality_rate_percent": round(100 * len(clean) / len(raw), 1) if raw else 0,
        "sources_with_data": len(SOURCES) - len(unavailable), "sources_unavailable": unavailable,
        "per_source": per_source, "rejected_by_reason": reasons,
        "brands_in_reference_list": 96, "brands_with_at_least_one_clean_record": len({r["brand"] for r in clean}),
        "per_archetype": {a: {"records": v["records"], "brands": len(v["brands"])} for a, v in by_arch.items()},
        "with_published_date": sum(1 for r in clean if r.get("published_date")),
        "word_count": {"min": wc[0], "median": wc[len(wc) // 2], "max": wc[-1], "total": sum(wc)} if wc else {},
        "checks": checks, "all_checks_pass": all(checks.values()),
    }
    json.dump(report, open(os.path.join(DATA, "quality-report.json"), "w"), indent=1)
    print(json.dumps({"step": "clean", "raw": len(raw), "clean": len(clean),
                      "rejected": len(rejected), "sources_unavailable": unavailable,
                      "all_checks_pass": report["all_checks_pass"]}))


if __name__ == "__main__":
    main()
