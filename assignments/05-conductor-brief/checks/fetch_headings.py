"""Read what three competitor home pages say about themselves, once each.

Usage: python3 fetch_headings.py
Writes competitor-headings.json: for each site the HTTP status, the page title, the description
tag and the h1 to h3 headings, as served on the day. Nothing is rendered, no account is made and
no tool is tried. So this file is evidence of what each site SAYS, not of what each tool DOES.
Python standard library only. One GET per site, generic browser user agent, no cookies kept.
"""
import datetime, html, json, re, urllib.request

SITES = [("Markup AI", "https://markup.ai/"),
         ("Jasper", "https://www.jasper.ai/"),
         ("Branding5", "https://www.branding5.com/")]
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


out = {"fetched": datetime.date.today().isoformat(),
       "method": "one GET per home page; title, description tag and h1-h3 read from the HTML as served; nothing rendered or tried",
       "sites": []}
for name, url in SITES:
    row = {"name": name, "url": url}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=25) as r:
            row["status"], row["final_url"] = r.status, r.geturl()
            page = r.read(3_000_000).decode("utf-8", "replace")
        page = re.sub(r"<(script|style|noscript)\b.*?</\1>", " ", page, flags=re.S | re.I)
        t = re.search(r"<title[^>]*>(.*?)</title>", page, re.S | re.I)
        d = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', page, re.S | re.I) or \
            re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', page, re.S | re.I)
        row["title"] = clean(t.group(1)) if t else None
        row["description"] = clean(d.group(1)) if d else None
        heads, seen = [], set()
        for lvl, body in re.findall(r"<(h[1-3])\b[^>]*>(.*?)</\1>", page, re.S | re.I):
            txt = clean(body)
            if txt and txt.lower() not in seen and len(txt) < 200:
                seen.add(txt.lower())
                heads.append({"level": lvl.lower(), "text": txt})
        row["headings"] = heads[:60]
        low = page.lower()
        row["word_checks_in_served_html"] = {w: (w in low) for w in ("archetype", "brand voice", "guardrail", "on-brand", "brand alignment")}
    except Exception as e:
        row["error"] = f"{type(e).__name__}: {e}"
    out["sites"].append(row)
json.dump(out, open("competitor-headings.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for s in out["sites"]:
    print(s["name"], s.get("status"), s.get("title"), len(s.get("headings", [])), s.get("word_checks_in_served_html"), s.get("error"))
