"""Serves site/ on a spare localhost port, fetches every page, and checks it. Then stops the server.

Run:  python3 check_site.py            (prints the report; README keeps a copy in site-check-output.txt)

Checks, per page: HTTP 200, lang attribute, exactly one h1, heading levels never skip, every img has
an alt attribute, every local link and #anchor resolves, every local asset loads, no <script>, no
inline style, a viewport meta tag, and a skip link. External links are listed, not fetched.
"""
import os, socket, subprocess, sys, time, urllib.request, urllib.error
from html.parser import HTMLParser
from urllib.parse import urljoin, urldefrag, urlparse

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None; self.h = []; self.imgs = []; self.links = []; self.assets = []; self.ids = set()
        self.scripts = 0; self.inline = 0; self.viewport = False; self.skip = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"): self.h.append(int(tag[1]))
        if tag == "img": self.imgs.append(a); self.assets.append(a.get("src"))
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
            if a.get("class") == "skip": self.skip = True
        if tag == "link" and a.get("rel") in ("stylesheet", "icon"): self.assets.append(a.get("href"))
        if tag == "script": self.scripts += 1
        if "style" in a: self.inline += 1
        if "id" in a: self.ids.add(a["id"])
        if tag == "meta" and a.get("name") == "viewport": self.viewport = True


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""


def main():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "--directory", SITE],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = "http://127.0.0.1:%d/" % port
    problems, external = [], set()
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(base, timeout=1); break
            except Exception:
                time.sleep(0.1)
        print("Serving %s at %s" % (SITE, base))
        pages = sorted(f for f in os.listdir(SITE) if f.endswith(".html"))
        parsed = {}
        for f in pages:
            code, body = get(base + f)
            p = P(); p.feed(body.decode("utf-8")); parsed[f] = p
            if code != 200: problems.append("%s: HTTP %s" % (f, code))
        fetched = {}
        for f, p in parsed.items():
            bad = []
            if p.lang != "en": bad.append("lang is %r" % p.lang)
            if p.h.count(1) != 1: bad.append("%d h1" % p.h.count(1))
            if any(b - a > 1 for a, b in zip(p.h, p.h[1:])): bad.append("heading level skipped")
            if any("alt" not in i for i in p.imgs): bad.append("img without alt")
            if p.scripts: bad.append("has script")
            if p.inline: bad.append("%d inline style" % p.inline)
            if not p.viewport: bad.append("no viewport meta")
            if not p.skip: bad.append("no skip link")
            n_local = 0
            for href in p.links + [a for a in p.assets if a]:
                if urlparse(href).scheme in ("http", "https"):
                    external.add(href); continue
                n_local += 1
                url, frag = urldefrag(urljoin(base + f, href))
                if url not in fetched: fetched[url] = get(url)[0]
                if fetched[url] != 200: bad.append("%s -> HTTP %s" % (href, fetched[url]))
                target = url[len(base):] or "index.html"
                if frag and target in parsed and frag not in parsed[target].ids: bad.append("%s -> no id #%s" % (href, frag))
            print("%-26s HTTP 200  lang=%s  h1=%d  headings=%d  images=%d (all with alt: %s)  local links and assets checked=%d  %s"
                  % (f, p.lang, p.h.count(1), len(p.h), len(p.imgs), all("alt" in i for i in p.imgs), n_local,
                     "OK" if not bad else "PROBLEMS: " + "; ".join(bad)))
            problems += ["%s: %s" % (f, b) for b in bad]
        print("Distinct local URLs fetched: %d, all HTTP 200: %s" % (len(fetched), all(v == 200 for v in fetched.values())))
        print("External links (listed, not fetched):")
        for x in sorted(external): print("  " + x)
    finally:
        srv.terminate(); srv.wait(timeout=5)
        print("Server stopped (exit code %s)." % srv.returncode)
    print("RESULT:", "all checks passed" if not problems else "%d problem(s)" % len(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
