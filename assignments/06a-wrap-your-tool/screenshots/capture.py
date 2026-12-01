"""Take the screenshots of the running app with headless Chrome. Standard library only.

Usage: python3 screenshots/capture.py            (the app must already be running on 127.0.0.1:5707)

It drives the real page the way a person would: it loads the page, types too little copy and
presses Analyze (the error state), then presses "Try a sample" and Analyze and waits for the real
result (the completed run: this spends model calls). It saves PNG files next to this script and
the reply the page received in ../runs/.

       python3 screenshots/capture.py --rerender runs/resp-06-browser-sample.json
       draws a saved reply again in the real page and retakes only the result screenshots.
       No request is sent and no model call is made. Chrome's debugging port is opened on 127.0.0.1 only and
Chrome is closed at the end. Chrome's profile goes to a temporary folder that is deleted.
"""
import base64, json, os, shutil, socket, struct, subprocess, sys, tempfile, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.normpath(os.path.join(HERE, "..", "runs"))
APP = os.environ.get("JUNG_UI_URL", "http://127.0.0.1:5707/")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9333


class WS:
    """A very small WebSocket client: enough to talk to Chrome's DevTools on this machine."""

    def __init__(self, url):
        host, path = url[5:].split("/", 1)
        h, p = host.split(":")
        self.s = socket.create_connection((h, int(p)), timeout=200)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f"GET /{path} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.s.recv(4096)
        if b" 101 " not in buf.split(b"\r\n", 1)[0]:
            raise RuntimeError("WebSocket handshake refused")
        self.n = 0

    def _read(self, n):
        out = b""
        while len(out) < n:
            chunk = self.s.recv(min(65536, n - len(out)))
            if not chunk:
                raise RuntimeError("socket closed")
            out += chunk
        return out

    def send(self, text):
        data = text.encode()
        head = bytes([0x81])
        if len(data) < 126:
            head += bytes([0x80 | len(data)])
        elif len(data) < 65536:
            head += bytes([0x80 | 126]) + struct.pack(">H", len(data))
        else:
            head += bytes([0x80 | 127]) + struct.pack(">Q", len(data))
        mask = os.urandom(4)
        self.s.sendall(head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def recv(self):
        msg = b""
        while True:
            b1, b2 = self._read(2)
            op, n = b1 & 0x0F, b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._read(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._read(8))[0]
            data = self._read(n)
            if op == 8:
                raise RuntimeError("closed by Chrome")
            if op in (9, 10):
                continue
            msg += data
            if b1 & 0x80:
                return msg.decode()

    def call(self, method, **params):
        self.n += 1
        self.send(json.dumps({"id": self.n, "method": method, "params": params}))
        while True:
            m = json.loads(self.recv())
            if m.get("id") == self.n:
                if "error" in m:
                    raise RuntimeError(f"{method}: {m['error']}")
                return m["result"]


def js(ws, expr):
    r = ws.call("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
    if "exceptionDetails" in r:
        raise RuntimeError("page script failed: " + json.dumps(r["exceptionDetails"])[:300])
    return r["result"].get("value")


def wait_for(ws, expr, seconds, what):
    t0 = time.time()
    while time.time() - t0 < seconds:
        if js(ws, expr):
            return round(time.time() - t0, 1)
        time.sleep(0.5)
    raise RuntimeError("timed out waiting for " + what)


def shot(ws, name, full=True):
    m = ws.call("Page.getLayoutMetrics")["cssContentSize"]
    params = {"format": "png", "captureBeyondViewport": True}
    if full:
        params["clip"] = {"x": 0, "y": 0, "width": m["width"], "height": m["height"], "scale": 1}
    data = ws.call("Page.captureScreenshot", **params)["data"]
    path = os.path.join(HERE, name)
    open(path, "wb").write(base64.b64decode(data))
    print("saved", name, f"{int(m['width'])}x{int(m['height'])}" if full else "viewport")


def main():
    profile = tempfile.mkdtemp(prefix="jung-chrome-")
    chrome = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={PORT}",
                               "--remote-debugging-address=127.0.0.1", f"--user-data-dir={profile}",
                               "--no-first-run", "--no-default-browser-check", "--disable-extensions",
                               "--disable-background-networking", "--window-size=1280,900", "about:blank"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        target = None
        for _ in range(60):
            try:
                pages = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json/list", timeout=2))
                target = next(p for p in pages if p.get("type") == "page")
                break
            except Exception:
                time.sleep(0.5)
        if not target:
            raise RuntimeError("Chrome did not start")
        ws = WS(target["webSocketDebuggerUrl"])
        ws.call("Page.enable")
        ws.call("Runtime.enable")
        ws.call("Emulation.setDeviceMetricsOverride", width=1280, height=900, deviceScaleFactor=1, mobile=False)
        ws.call("Page.navigate", url=APP)
        wait_for(ws, "document.readyState==='complete' && document.getElementById('intended') && document.getElementById('intended').options.length>12", 20, "the page")
        fonts = js(ws, "JSON.stringify({serif: document.fonts.check('600 36px \"Source Serif 4\"'), sans: document.fonts.check('16px Inter')})")
        print("typefaces installed on this machine:", fonts)
        shot(ws, "01-empty-state.png")

        if len(sys.argv) > 2 and sys.argv[1] == "--rerender":
            # Draw a SAVED reply again in the real page. No request is sent and no model call is made.
            saved = json.load(open(sys.argv[2], encoding="utf-8"))
            js(ws, "lastResponse = " + json.dumps(saved) + "; render(lastResponse); show('result'); true")
            time.sleep(0.5)
            shot(ws, "02-completed-run.png")
            ws.call("Emulation.setDeviceMetricsOverride", width=390, height=844, deviceScaleFactor=2, mobile=True)
            time.sleep(0.8)
            shot(ws, "04-result-phone-width.png")
            ws.call("Browser.close")
            return

        # error state: four words of copy
        js(ws, """(()=>{const r=document.querySelector('input[name="whose"][value="organization"]');r.checked=true;
              r.dispatchEvent(new Event('change',{bubbles:true}));document.getElementById('copytype').value='website';
              const c=document.getElementById('copy');c.value='We make great shoes.';c.dispatchEvent(new Event('input',{bubbles:true}));
              document.getElementById('go').click();return true})()""")
        wait_for(ws, "!document.getElementById('alert').hidden && !document.getElementById('screen-paste').hidden", 20, "the error message")
        print("error message shown:", js(ws, "document.getElementById('alert').innerText"))
        shot(ws, "03-error-state.png")

        # completed run: the sample button, then Analyze. This is a real request with real model calls.
        js(ws, "document.getElementById('sample').click()")
        sent = js(ws, """JSON.stringify({copy:document.getElementById('copy').value,
              whose_brand:document.querySelector('input[name="whose"]:checked').value,
              copy_type:document.getElementById('copytype').value,
              intended_archetype:document.getElementById('intended').value||null,
              name:document.getElementById('name').value})""")
        json.dump(json.loads(sent), open(os.path.join(RUNS, "req-06-browser-sample.json"), "w", encoding="utf-8"),
                  indent=1, ensure_ascii=False)
        js(ws, "document.getElementById('go').click()")
        wait_for(ws, "!document.getElementById('screen-analyzing').hidden", 10, "the analyzing screen")
        time.sleep(2.5)
        shot(ws, "02a-analyzing.png")
        secs = wait_for(ws, "!document.getElementById('screen-result').hidden || !document.getElementById('alert').hidden", 240, "the result")
        reply = json.loads(js(ws, "JSON.stringify(window.__jung.last)"))
        json.dump(reply, open(os.path.join(RUNS, "resp-06-browser-sample.json"), "w", encoding="utf-8"),
                  indent=1, ensure_ascii=False)
        print("result after", secs, "s:", reply.get("status"), reply.get("message"))
        if reply.get("status") != "ok":
            shot(ws, "02-completed-run-FAILED.png")
            raise RuntimeError("the sample run did not finish: " + str(reply.get("message")))
        time.sleep(0.5)
        shot(ws, "02-completed-run.png")
        ws.call("Emulation.setDeviceMetricsOverride", width=390, height=844, deviceScaleFactor=2, mobile=True)
        time.sleep(0.8)
        shot(ws, "04-result-phone-width.png")
        try:
            ws.call("Browser.close")
        except Exception:
            pass
    finally:
        try:
            chrome.terminate()
            chrome.wait(timeout=10)
        except Exception:
            chrome.kill()
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == "__main__":
    main()
