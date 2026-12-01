"""Collect public brand copy for the Jung AI reference brands. Standard library only.

Usage: python3 scripts/collect.py home_page | app_store | rss_feed

Three sources, all keyed by the same brand list (brands.csv):
  home_page  one page from each brand's own site, only where robots.txt allows it
  app_store  the brand's own App Store listing text, from Apple's public iTunes Search API
  rss_feed   the feed each brand's own page advertises (found by home_page), where robots.txt allows

Each run writes data/raw/<source>.jsonl (one record per line) and logs/<source>.log, and prints
one JSON summary line on stdout for the n8n workflow. A source that fails does not raise: the
summary says "unavailable" and the other sources still run.

Polite reading: a generic client name, no logins, one page request per site (plus robots.txt),
whole pages are never saved, only a short excerpt and the URL.
"""
import csv
import datetime
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
LOGS = os.path.join(ROOT, "logs")
UA = "Mozilla/5.0 (compatible; generic-course-data-collector/1.0)"
TIMEOUT = 15
MAX_BYTES = 700_000
EXCERPT_WORDS = 120
TODAY = datetime.date.today().isoformat()

BOILERPLATE = re.compile(
    r"cookie|javascript|privacy policy|terms of (use|service)|all rights reserved|sign in|log in|"
    r"sign up for|subscribe to our|your browser|skip to (main )?content|accept all|©|"
    r"access denied|enable js|captcha|are you a robot|page not found|free shipping|"
    r"your (cart|bag|basket)|select (your )?(country|region|location)", re.I)


def brands():
    with open(os.path.join(ROOT, "brands.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def get(url, accept="text/html,application/xhtml+xml"):
    """One GET. Returns (status, final_url, text). Never raises."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept,
                                               "Accept-Language": "en-US,en;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            raw = r.read(MAX_BYTES)
            charset = r.headers.get_content_charset() or "utf-8"
            return r.status, r.geturl(), raw.decode(charset, errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:  # timeout, DNS, TLS, reset
        return 0, url, "ERR " + type(e).__name__


def robots_for(url):
    """Returns (parser or None, note). None means: do not fetch."""
    p = urllib.parse.urlsplit(url)
    status, _, text = get(f"{p.scheme}://{p.netloc}/robots.txt", accept="text/plain")
    rp = urllib.robotparser.RobotFileParser()
    if status == 200:
        rp.parse(text.splitlines())
        return rp, "robots.txt read"
    if status in (404, 410):
        rp.parse([])
        return rp, "no robots.txt (404), nothing disallowed"
    return None, f"robots.txt could not be read (status {status}), site skipped"


def words(text):
    return len(text.split())


def clip(text, limit=EXCERPT_WORDS):
    """Cut to the word limit, at a sentence end where one exists in the last third."""
    w = text.split()
    if len(w) <= limit:
        return text.strip()
    cut = " ".join(w[:limit])
    m = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
    return (cut[:m + 1] if m > len(cut) * 0.66 else cut).strip()


class Page(HTMLParser):
    SKIP = {"script", "style", "noscript", "nav", "footer", "form", "button", "svg", "select",
            "template", "iframe"}
    TEXT = {"h1", "h2", "p"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.cur = None
        self.buf = []
        self.blocks = []
        self.title = ""
        self.in_title = False
        self.meta = {}
        self.feeds = []
        self.lang = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = (a.get("lang") or "").lower()
        if tag in self.SKIP:
            self.skip += 1
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key in ("description", "og:description") and a.get("content"):
                self.meta.setdefault(key, a["content"].strip())
        elif tag == "link":
            if "alternate" in (a.get("rel") or "").lower() and \
                    (a.get("type") or "").lower() in ("application/rss+xml", "application/atom+xml") \
                    and a.get("href"):
                self.feeds.append(a["href"])
        elif tag in self.TEXT and not self.skip:
            self.cur, self.buf = tag, []

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        elif tag == "title":
            self.in_title = False
        elif tag == self.cur:
            t = re.sub(r"\s+", " ", "".join(self.buf)).strip()
            if t:
                self.blocks.append((tag, t))
            self.cur = None

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        elif self.cur and not self.skip:
            self.buf.append(data)


def page_copy(page):
    """Meta description first, then headings and paragraphs. Drops boilerplate and repeats."""
    parts, seen = [], set()
    candidates = [page.meta.get("description", ""), page.meta.get("og:description", "")]
    candidates += [t for tag, t in page.blocks if tag == "h1" and words(t) >= 3]
    candidates += [t for tag, t in page.blocks if tag == "p" and words(t) >= 8]
    dropped = 0
    for c in candidates:
        c = re.sub(r"\s+", " ", html.unescape(c)).strip()
        key = c.lower()[:80]
        if not c or key in seen:
            continue
        if BOILERPLATE.search(c):
            dropped += 1
            continue
        seen.add(key)
        parts.append(c if c[-1] in ".!?" else c + ".")
    return clip(" ".join(parts)), dropped


def collect_home(b):
    url = b["page_url"]
    log = {"brand": b["brand"], "url": url, "source": "home_page"}
    rp, note = robots_for(url)
    log["robots"] = note
    if rp is None:
        return None, {**log, "result": "skipped", "why": note}
    if not rp.can_fetch("*", url):
        return None, {**log, "result": "skipped", "why": "robots.txt disallows this path"}
    status, final, text = get(url)
    if status != 200:
        return None, {**log, "result": "failed", "why": f"status {status} {text[:40]}".strip()}
    same_host = urllib.parse.urlsplit(final).netloc == urllib.parse.urlsplit(url).netloc
    if same_host and not rp.can_fetch("*", final):
        return None, {**log, "result": "skipped",
                      "why": "redirected to a path robots.txt disallows, page discarded"}
    page = Page()
    try:
        page.feed(text)
    except Exception as e:
        return None, {**log, "result": "failed", "why": "could not parse page: " + type(e).__name__}
    copy, dropped = page_copy(page)
    feeds = [urllib.parse.urljoin(final, f) for f in page.feeds][:1]
    rec = {"brand": b["brand"], "archetype_reference": b["archetype_reference"],
           "source": "home_page", "source_url": final,
           "title": re.sub(r"\s+", " ", page.title).strip()[:200],
           "published_date": None, "fetch_date": TODAY, "text": copy,
           "word_count": words(copy), "page_lang": page.lang}
    return rec, {**log, "result": "ok", "final_url": final, "words": words(copy),
                 "boilerplate_blocks_dropped": dropped, "feed": feeds[0] if feeds else None}


def run_home():
    recs, logs = [], []
    with ThreadPoolExecutor(max_workers=8) as ex:  # different sites in parallel, one page each
        for rec, log in ex.map(collect_home, brands()):
            logs.append(log)
            if rec:
                recs.append(rec)
    feeds = [{"brand": l["brand"], "feed": l["feed"]} for l in logs if l.get("feed")]
    json.dump(feeds, open(os.path.join(RAW, "feeds_found.json"), "w"), indent=1)
    return recs, logs


def run_app():
    recs, logs = [], []
    for b in brands():
        url = "https://itunes.apple.com/search?" + urllib.parse.urlencode(
            {"term": b["app_term"], "entity": "software", "country": "us", "limit": 5})
        log = {"brand": b["brand"], "url": url, "source": "app_store"}
        status, _, text = get(url, accept="application/json")
        if status == 403 or status == 429:  # rate limit: wait once, try once more
            time.sleep(30)
            status, _, text = get(url, accept="application/json")
        if status != 200:
            logs.append({**log, "result": "failed", "why": f"status {status}"})
            time.sleep(3.2)
            continue
        try:
            results = json.loads(text).get("results", [])
        except ValueError:
            logs.append({**log, "result": "failed", "why": "response was not JSON"})
            time.sleep(3.2)
            continue
        hints = [h.strip().lower() for h in b["seller_hints"].split("|")]
        hit = next((r for r in results if any(
            h in (r.get("sellerName", "") + " " + r.get("artistName", "")).lower() for h in hints)), None)
        if not hit:
            logs.append({**log, "result": "skipped",
                         "why": "no app whose seller matches the brand in the first 5 results"})
        else:
            copy = clip(re.sub(r"\s+", " ", hit.get("description", "")).strip())
            recs.append({"brand": b["brand"], "archetype_reference": b["archetype_reference"],
                         "source": "app_store", "source_url": hit.get("trackViewUrl", "").split("?")[0],
                         "title": hit.get("trackName", "")[:200],
                         "published_date": (hit.get("currentVersionReleaseDate") or "")[:10] or None,
                         "fetch_date": TODAY, "text": copy, "word_count": words(copy),
                         "page_lang": "", "seller": hit.get("sellerName", "")})
            logs.append({**log, "result": "ok", "seller": hit.get("sellerName", ""),
                         "words": words(copy)})
        time.sleep(3.2)  # stay under about 20 calls a minute
    return recs, logs


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def iso_date(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        return parsedate_to_datetime(s).date().isoformat()
    except Exception:
        m = re.match(r"\d{4}-\d{2}-\d{2}", s)
        return m.group(0) if m else None


def artist_is_brand(artist, brand):
    """Strict match for podcasts: the publisher name must be the brand name itself."""
    n = lambda x: re.sub(r"[^a-z0-9]+", " ", x.lower()).strip()
    a, br = n(artist), n(brand)
    if br.startswith("the "):
        br = br[4:]
    if a.startswith("the "):
        a = a[4:]
    tails = ("", " inc", " llc", " corporation", " company", " university", " podcasts", " studios")
    return any(a == br + t for t in tails) or (br == "bbc" and a.startswith("bbc "))


def find_podcast_feeds():
    """Ask Apple's public podcast directory for each brand's own show. Returns feed list + logs."""
    feeds, logs = [], []
    for b in brands():
        url = "https://itunes.apple.com/search?" + urllib.parse.urlencode(
            {"term": b["brand"], "entity": "podcast", "country": "us", "limit": 5})
        log = {"brand": b["brand"], "url": url, "source": "rss_feed", "step": "podcast directory lookup"}
        status, _, text = get(url, accept="application/json")
        if status in (403, 429):
            time.sleep(30)
            status, _, text = get(url, accept="application/json")
        try:
            results = json.loads(text).get("results", []) if status == 200 else None
        except ValueError:
            results = None
        if results is None:
            logs.append({**log, "result": "failed", "why": f"status {status} or not JSON"})
        else:
            hit = next((r for r in results if r.get("feedUrl") and
                        artist_is_brand(r.get("artistName", ""), b["brand"])), None)
            if hit:
                feeds.append({"brand": b["brand"], "feed": hit["feedUrl"], "kind": "podcast",
                              "publisher": hit.get("artistName", "")})
                logs.append({**log, "result": "ok", "publisher": hit.get("artistName", ""),
                             "feed": hit["feedUrl"]})
            else:
                logs.append({**log, "result": "skipped",
                             "why": "no show published under the brand's own name in the first 5 results"})
        time.sleep(3.2)
    return feeds, logs


def feed_parts(text):
    """Returns (channel dict, list of item dicts). Works on feeds cut off at the size limit."""
    def tag(block, names):
        for nm in names:
            m = re.search(r"<(?:\w+:)?%s\b[^>]*>(.*?)</(?:\w+:)?%s>" % (nm, nm), block, re.S)
            if m and m.group(1).strip():
                return re.sub(r"^<!\[CDATA\[|\]\]>$", "", m.group(1).strip())
        return ""
    first = re.search(r"<(item|entry)\b", text)
    head = text[:first.start()] if first else text
    chan = {"title": tag(head, ["title"]), "body": tag(head, ["description", "summary", "subtitle"]),
            "date": tag(head, ["lastBuildDate", "pubDate", "updated"])}
    items = []
    for m in re.finditer(r"<(item|entry)\b.*?</\1>", text, re.S):
        blk = m.group(0)
        link = tag(blk, ["link"])
        if not link:
            lm = re.search(r"<link\b[^>]*href=[\"']([^\"']+)", blk)
            link = lm.group(1) if lm else ""
        items.append({"title": tag(blk, ["title"]), "link": link,
                      "body": tag(blk, ["description", "summary", "content", "encoded"]),
                      "date": tag(blk, ["pubDate", "published", "updated", "date"])})
        if len(items) == 2:
            break
    return chan, items


def run_rss():
    """Feeds come from two places: the feed a brand's own page advertises (found by home_page),
    and the brand's own podcast feed listed in Apple's public podcast directory."""
    by_brand = {b["brand"]: b for b in brands()}
    recs, logs, feeds = [], [], []
    path = os.path.join(RAW, "feeds_found.json")
    if os.path.exists(path):
        feeds += [{**f, "kind": "site"} for f in json.load(open(path))]
    else:
        logs.append({"source": "rss_feed", "result": "failed", "brand": None,
                     "why": "feeds_found.json missing: home_page did not run, site feeds skipped"})
    pod, pod_logs = find_podcast_feeds()
    feeds += pod
    logs += pod_logs
    robots_cache = {}
    for f in feeds:
        b, url = by_brand[f["brand"]], f["feed"]
        log = {"brand": b["brand"], "url": url, "source": "rss_feed", "step": "feed fetch",
               "kind": f["kind"]}
        host = urllib.parse.urlsplit(url).netloc
        if host not in robots_cache:
            robots_cache[host] = robots_for(url)
        rp, note = robots_cache[host]
        if rp is None or not rp.can_fetch("*", url):
            logs.append({**log, "result": "skipped", "why": note if rp is None else
                         "robots.txt disallows the feed path"})
            continue
        status, final, text = get(url, accept="application/rss+xml,application/atom+xml,application/xml")
        if status != 200:
            logs.append({**log, "result": "failed", "why": f"status {status}"})
            continue
        chan, items = feed_parts(text)
        first_date = iso_date(items[0]["date"]) if items else None
        out = []
        if f["kind"] == "podcast":      # the show description is the brand's own copy
            out.append((strip_tags(chan["title"]), strip_tags(chan["body"]), final,
                        iso_date(chan["date"]) or first_date))
        else:                           # a site feed: the two newest posts
            for it in items:
                out.append((strip_tags(it["title"]), strip_tags(it["body"]),
                            strip_tags(it["link"]) or final, iso_date(it["date"])))
        n = 0
        for title, body, link, date in out:
            copy = clip(body if f["kind"] == "podcast" else (title + ". " + body).strip(". ").strip())
            recs.append({"brand": b["brand"], "archetype_reference": b["archetype_reference"],
                         "source": "rss_feed", "source_url": link, "title": title[:200],
                         "published_date": date, "fetch_date": TODAY, "text": copy,
                         "word_count": words(copy), "page_lang": "", "feed_url": final,
                         "feed_kind": f["kind"], "publisher": f.get("publisher", "")})
            n += 1
        logs.append({**log, "result": "ok" if n else "skipped", "items": n,
                     **({} if n else {"why": "feed had no items"})})
    return recs, logs


def main(source):
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(LOGS, exist_ok=True)
    t0 = time.time()
    raw_path = os.path.join(RAW, source + ".jsonl")
    old = os.path.join(LOGS, source + ".summary.json")
    if os.path.exists(raw_path) and os.path.exists(old) and os.environ.get("JUNG_REFRESH") != "1":
        # Collect once, reuse: saved data is kept. Set JUNG_REFRESH=1 to fetch again.
        prev = json.load(open(old))
        n = sum(1 for _ in open(raw_path, encoding="utf-8"))
        print(json.dumps({"source": source, "status": "ok" if n else "unavailable", "reused": True,
                          "message": f"Reused data saved on {prev.get('fetch_date')}; nothing was fetched.",
                          "records": n, "seconds": 0.0, "fetch_date": prev.get("fetch_date")}))
        return
    try:
        recs, logs = {"home_page": run_home, "app_store": run_app, "rss_feed": run_rss}[source]()
        crash = None
    except Exception as e:  # the source as a whole is down: say so, do not stop the workflow
        recs, logs, crash = [], [], f"{type(e).__name__}: {e}"
    with open(os.path.join(RAW, source + ".jsonl"), "w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(LOGS, source + ".log"), "w", encoding="utf-8") as f:
        for l in logs:
            f.write(json.dumps(l, ensure_ascii=False) + "\n")
    count = {}
    for l in logs:
        count[l["result"]] = count.get(l["result"], 0) + 1
    summary = {"source": source, "status": "ok" if recs else "unavailable",
               "message": None if recs else "Source unavailable: " + (crash or "no records returned"),
               "records": len(recs), "attempts": len(logs), "results": count,
               "seconds": round(time.time() - t0, 1), "fetch_date": TODAY}
    json.dump(summary, open(os.path.join(LOGS, source + ".summary.json"), "w"), indent=1)
    print(json.dumps(summary))


if __name__ == "__main__":
    main(sys.argv[1])
