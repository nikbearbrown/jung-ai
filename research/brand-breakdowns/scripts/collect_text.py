"""Part C collection: fetch one page politely, show its visible text blocks, save a short excerpt.

Follows the Assignment 3 rules (assignments/03-data-pipeline/scripts/collect.py): generic client
name, robots.txt read first and obeyed, one request per page, no logins, whole pages never saved in
the repository (the block cache lives in a temp folder given by JUNG_CACHE), only a short excerpt
plus URL and fetch date are kept. The get() and robots_for() functions are imported from that file.

  python3 collect_text.py show <url>                 fetch (or reuse cache) and print numbered blocks
  python3 collect_text.py wayback <url> <YYYYMMDD>   ask the Wayback availability API, fetch the
                                                     closest snapshot (raw, id_), print blocks
  python3 collect_text.py snap <url> <timestamp>     fetch one snapshot whose timestamp is already known
                                                     (from the CDX listing; used when the availability
                                                     API answered "no snapshot" for a capture that exists)
  python3 collect_text.py add <cache_key> <brand> <kind> <genre> <date> <blocks> [max_words]
                                                     blocks like "3-6,9": joins those blocks word for
                                                     word, clips at a sentence end, appends to
                                                     data/excerpts.jsonl

Which blocks make the excerpt is a human choice (navigation, cookie text and link lists are left
out). The words themselves are never edited.
"""
import datetime, hashlib, html, json, os, re, sys, time, urllib.parse
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
REPO = os.path.normpath(os.path.join(BASE, "..", ".."))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(REPO, "assignments", "03-data-pipeline", "scripts"))
import collect as a3                      # noqa: E402  Assignment 3 collector: get(), robots_for(), UA
a3.MAX_BYTES = 1_500_000

CACHE = os.environ["JUNG_CACHE"]
EXCERPTS = os.path.join(BASE, "data", "excerpts.jsonl")
LOG = os.path.join(BASE, "data", "fetch-log.jsonl")
TODAY = datetime.date.today().isoformat()
PAUSE = 3


class Blocks(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "select", "template", "iframe", "head", "option"}
    BLOCK = {"p", "h1", "h2", "h3", "h4", "li", "td", "div", "blockquote", "br", "tr", "dd", "dt",
             "font", "center", "table", "section", "article", "ul", "ol", "span"}
    HARD = BLOCK - {"font", "span", "br"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.buf, self.blocks, self.links = 0, [], [], []

    def flush(self):
        t = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        if t:
            self.blocks.append(t)
        self.buf = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            h = dict(attrs).get("href")
            if h:
                self.links.append(h)
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.HARD:
            self.flush()
        elif tag == "br":
            self.buf.append(" ")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        elif tag in self.HARD:
            self.flush()

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)


def get(url, accept="text/html,application/xhtml+xml"):
    """Same request as Assignment 3's get(), but an unknown charset on an old page falls back to latin-1."""
    import urllib.request, urllib.error
    req = urllib.request.Request(url, headers={"User-Agent": a3.UA, "Accept": accept,
                                               "Accept-Language": "en-US,en;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            raw = r.read(a3.MAX_BYTES)
            try:
                return r.status, r.geturl(), raw.decode(r.headers.get_content_charset() or "utf-8", errors="replace")
            except LookupError:
                return r.status, r.geturl(), raw.decode("latin-1", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:
        return 0, url, "ERR " + type(e).__name__


def log(row):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def fetch(url, key_url=None, extra=None):
    key = hashlib.sha1((key_url or url).encode()).hexdigest()[:10]
    path = os.path.join(CACHE, key + ".json")
    if os.path.exists(path):
        return key, json.load(open(path, encoding="utf-8"))
    rp, note = a3.robots_for(url)
    row = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "url": url, "robots": note}
    if rp is None or not rp.can_fetch(a3.UA, url):
        row["outcome"] = "skipped: robots.txt " + ("unreadable" if rp is None else "disallows this path")
        log(row); print(row["outcome"]); sys.exit(3)
    time.sleep(PAUSE)
    status, final, text = get(url)
    row.update({"status": status, "final_url": final, "bytes": len(text)})
    if status != 200 or not text or text.startswith("ERR "):
        row["outcome"] = "failed: " + (text[:40] if text.startswith("ERR ") else f"status {status}")
        log(row); print(row["outcome"]); sys.exit(4)
    p = Blocks(); p.feed(text); p.flush()
    rec = {"url": url, "final_url": final, "fetched": TODAY, "robots": note, "blocks": p.blocks,
           "links": sorted(set(p.links))}
    rec.update(extra or {})
    json.dump(rec, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    row.update({"outcome": "ok", "blocks": len(p.blocks), "cache_key": key})
    log(row)
    return key, rec


def show(key, rec, minw=1):
    print("CACHE_KEY", key, "| final:", rec["final_url"], "| snapshot:", rec.get("snapshot_ts", "-"))
    for i, b in enumerate(rec["blocks"]):
        if len(b.split()) >= minw:
            print(f"[{i}] ({len(b.split())}w) {b[:600]}")


def main():
    cmd = sys.argv[1]
    minw = int(os.environ.get("MINW", "6"))
    if cmd == "show":
        show(*fetch(sys.argv[2]), minw=minw)
    elif cmd == "links":            # print the links of a page (to find one article to read)
        _, rec = fetch(sys.argv[2])
        print("\n".join(l for l in rec.get("links", []) if re.search(sys.argv[3], l)))
    elif cmd == "wayback":
        url, ts = sys.argv[2], sys.argv[3]
        api = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="") + "&timestamp=" + ts
        time.sleep(PAUSE)
        status, _, text = a3.get(api, accept="application/json")
        snap = (json.loads(text).get("archived_snapshots") or {}).get("closest") if status == 200 else None
        if not snap or not snap.get("available"):
            log({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "url": api, "outcome": "no snapshot", "status": status})
            print("no snapshot"); sys.exit(5)
        sts = snap["timestamp"]
        raw = f"https://web.archive.org/web/{sts}id_/{url}"
        key, rec = fetch(raw, extra={"snapshot_ts": sts, "original_url": url,
                                     "view_url": f"https://web.archive.org/web/{sts}/{url}"})
        show(key, rec, minw=minw)
    elif cmd == "snap":             # a snapshot timestamp already known from the CDX listing
        url, sts = sys.argv[2], sys.argv[3]
        key, rec = fetch(f"https://web.archive.org/web/{sts}id_/{url}",
                         extra={"snapshot_ts": sts, "original_url": url,
                                "view_url": f"https://web.archive.org/web/{sts}/{url}"})
        show(key, rec, minw=minw)
    elif cmd == "add":
        key, brand, kind, genre, date, spec = sys.argv[2:8]
        limit = int(sys.argv[8]) if len(sys.argv) > 8 else 150
        rec = json.load(open(os.path.join(CACHE, key + ".json"), encoding="utf-8"))
        idx = []
        for part in spec.split(","):
            a, _, b = part.partition("-")
            idx += list(range(int(a), int(b or a) + 1))
        text = a3.clip(" ".join(rec["blocks"][i] for i in idx), limit)
        if date == "snapshot":
            s = rec["snapshot_ts"]; date = f"{s[:4]}-{s[4:6]}-{s[6:8]}"
        elif date == "today":
            date = rec["fetched"]
        row = {"id": f"{brand.lower()}-{kind}-{re.sub(r'[^a-z0-9]+', '-', genre.lower())}-{date}",
               "brand": brand, "kind": kind, "genre": genre, "date": date,
               "source_url": rec.get("view_url") or rec["final_url"], "fetched": rec["fetched"],
               "robots": rec["robots"], "blocks_used": spec, "word_count": len(text.split()), "text": text}
        with open(EXCERPTS, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(row["id"], row["word_count"], "words\n", text)


if __name__ == "__main__":
    main()
