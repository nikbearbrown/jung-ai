"""Add texts that are already saved elsewhere to data/excerpts.jsonl without a new page request.

1. Assignment 3 records (assignments/03-data-pipeline/data/brand_copy.jsonl): the brand's home page
   and App Store listing text, collected 2026-11-30 under the same rules. Reused word for word.
2. The NASA app's App Store description, from Apple's public iTunes Search API (one request),
   the same source Assignment 3 used. NASA is not one of the 96 brands in Assignment 3.
"""
import json, os, sys, time, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE)
REPO = os.path.normpath(os.path.join(BASE, "..", ".."))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(REPO, "assignments", "03-data-pipeline", "scripts"))
import collect as a3
OUT = os.path.join(BASE, "data", "excerpts.jsonl")
GENRE = {"home_page": "home page", "app_store": "app store listing", "rss_feed": "podcast description"}
WANT = {("Nike", "home_page"), ("Nike", "app_store"), ("Nike", "rss_feed"), ("Apple", "home_page"), ("Apple", "app_store")}
rows = []
for l in open(os.path.join(REPO, "assignments/03-data-pipeline/data/brand_copy.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    if (r["brand"], r["source"]) in WANT:
        g = GENRE[r["source"]]
        rows.append({"id": f"{r['brand'].lower()}-genre-{g.replace(' ', '-')}-{r['fetch_date']}", "brand": r["brand"],
                     "kind": "genre", "genre": g, "date": r["fetch_date"], "source_url": r["source_url"],
                     "fetched": r["fetch_date"], "robots": "reused from Assignment 3 record " + r["record_id"],
                     "blocks_used": "", "word_count": len(r["text"].split()), "text": r["text"]})
api = "https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": "NASA", "entity": "software", "country": "us", "limit": 5})
status, _, text = a3.get(api, accept="application/json")
app = next(x for x in json.loads(text)["results"] if x["sellerName"] == "NASA" and x["trackName"] == "NASA")
t = a3.clip(" ".join(app["description"].split()), 150)
rows.append({"id": f"nasa-genre-app-store-listing-{a3.TODAY}", "brand": "NASA", "kind": "genre", "genre": "app store listing",
             "date": a3.TODAY, "source_url": app["trackViewUrl"].split("?")[0], "fetched": a3.TODAY,
             "robots": "public iTunes Search API", "blocks_used": "", "word_count": len(t.split()), "text": t})
with open(OUT, "a", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n"); print(r["id"], r["word_count"])
