"""Pick the copy to score from the Assignment 3 data set and lay out the three test stages.

Usage: python3 pipeline/select_inputs.py
Reads  ../03-data-pipeline/data/brand_copy.jsonl
Writes inputs/requests.jsonl   one request per line, with its stage and the record it came from
       inputs/selection.json   how the brands were picked

One record per brand: the home page excerpt if it has 40 words or more, else the App Store text,
else the RSS text, else the longest record. The brand's own name is replaced with "[brand]" before
scoring, so the model has to read the wording and cannot simply recognise the name. Product names
are not masked, which is a known limit.

Stages (a request = one piece of copy through the whole workflow):
  s1    1 request,  one at a time, intended archetype given (3 model calls)
  s10   10 requests, 4 at a time,  intended archetype given (3 model calls each)
  s50   50 requests, 4 at a time:  1 with intended archetype, 25 new brands without (2 calls each),
        and 24 repeats: the 12 texts from s1, s10 and the first s50 request, run two more times
The intended archetype is the reference label on Nina's board. Only the Voice Coach sees it.
"""
import json, os, random, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "..", "03-data-pipeline", "data", "brand_copy.jsonl")
ARCH = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester",
        "Caregiver", "Creator", "Ruler"]
ALIASES = {"U.S. Army": ["US Army", "Army"], "Tiffany & Co.": ["Tiffany"], "The Honest Company": ["Honest"],
           "innocent drinks": ["innocent"], "Mercedes-Benz": ["Mercedes"], "Johnson & Johnson": ["J&J"],
           "Coca-Cola": ["Coke"], "M&M's": ["M&M"], "Häagen-Dazs": ["Haagen-Dazs"],
           "Salvation Army": ["The Salvation Army"], "The Home Depot": ["Home Depot"],
           "The North Face": ["North Face"], "The Economist": ["Economist"], "REI": ["REI Co-op"],
           "Harvard": ["Harvard University"], "Mayo Clinic": ["Mayo"], "Ben & Jerry's": ["Ben and Jerry's"]}
ORDER = {"home_page": 0, "app_store": 1, "rss_feed": 2}


def mask(text, brand):
    names = sorted([brand] + ALIASES.get(brand, []), key=len, reverse=True)
    for n in names:
        pat = re.escape(n).replace("'", "['’]").replace("\\ ", r"\s+")
        text = re.sub(r"(?<![A-Za-z0-9])" + pat + r"(?:['’]s)?(?:[®™])?(?![A-Za-z0-9])", "[brand]", text, flags=re.I)
    return text


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("ä", "a")).strip("-")


recs = [json.loads(l) for l in open(DATA, encoding="utf-8")]
by_brand = {}
for r in recs:
    by_brand.setdefault(r["brand"], []).append(r)
chosen = {}
for brand, rs in by_brand.items():
    good = sorted([r for r in rs if r["word_count"] >= 40], key=lambda r: (ORDER[r["source"]], r["record_id"]))
    chosen[brand] = good[0] if good else max(rs, key=lambda r: r["word_count"])

rng = random.Random(7375)          # fixed seed: the same pick every time
per = {a: sorted(b for b, r in chosen.items() if r["archetype_reference"] == a) for a in ARCH}
for a in ARCH:
    rng.shuffle(per[a])
coach = [per[a][0] for a in ARCH if per[a]]                 # one brand per archetype
others = [b for a in ARCH for b in per[a][1:3]]             # two more per archetype
left = [b for a in ARCH for b in per[a][3:]]
rng.shuffle(left)
others = (others + left)[:25]


def request(brand, run_id, stage, with_intent, repeat=0):
    r = chosen[brand]
    return {"stage": stage, "brand": brand, "record_id": r["record_id"], "source": r["source"],
            "source_url": r["source_url"], "fetch_date": r["fetch_date"],
            "archetype_reference": r["archetype_reference"], "repeat": repeat,
            "body": {"run_id": run_id, "copy": mask(r["text"], brand), "whose_brand": "organization",
                     "copy_type": "website" if r["source"] != "rss_feed" else "social_post",
                     "intended_archetype": r["archetype_reference"] if with_intent else None}}


reqs = [request(coach[0], f"s1-{slug(coach[0])}", "s1", True)]
reqs += [request(b, f"s10-{slug(b)}", "s10", True) for b in coach[1:11]]
s50 = [request(b, f"s50-{slug(b)}", "s50", True) for b in coach[11:12]]
s50 += [request(b, f"s50-{slug(b)}", "s50", False) for b in others]
s50 += [request(b, f"s50-{slug(b)}-rep{k}", "s50", False, k) for k in (2, 3) for b in coach]
rng.shuffle(s50)                    # repeats and new brands arrive mixed, as real traffic would
reqs += s50
with open(os.path.join(ROOT, "inputs", "requests.jsonl"), "w", encoding="utf-8") as f:
    for q in reqs:
        f.write(json.dumps(q, ensure_ascii=False) + "\n")
calls = sum(3 if q["body"]["intended_archetype"] else 2 for q in reqs)
json.dump({"seed": 7375, "brands_with_clean_copy": len(chosen), "coach_brands": coach, "other_brands": others,
           "distinct_brands": len(set(coach + others)), "requests": len(reqs),
           "requests_per_stage": {s: sum(1 for q in reqs if q["stage"] == s) for s in ("s1", "s10", "s50")},
           "planned_model_calls_without_retries": calls,
           "source_of_chosen_record": {s: sum(1 for b in set(coach + others) if chosen[b]["source"] == s) for s in ORDER},
           "masked_copies": sum(1 for b in set(coach + others) if "[brand]" in mask(chosen[b]["text"], b))},
          open(os.path.join(ROOT, "inputs", "selection.json"), "w"), indent=1, ensure_ascii=False)
print(len(reqs), "requests,", calls, "planned model calls")
