"""Error-handling tests. They use the stand-in model (tests/fake_model.py), so they spend no
model calls. Each case runs the whole chain in Python and checks the result with check_handoff.py.

Usage: python3 tests/run_error_tests.py > tests/error-tests-output.txt
"""
import json, os, subprocess, sys, tempfile, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
from check_handoff import check

GOOD = ("Rules were made by people who never had to follow them. Tear up the playbook, question "
        "every expert, and then come back and check the evidence with us before you decide.")
BASE = {"whose_brand": "organization", "copy_type": "website", "intended_archetype": "Sage"}
CASES = [
    ("too short (7 words)", {**BASE, "copy": "Just do it. Think different. Got milk?"}, None, "too_short", 0),
    ("empty copy", {**BASE, "copy": "   "}, None, "error", 0),
    ("copy field missing", dict(BASE), None, "error", 0),
    ("copy over 5,000 characters", {**BASE, "copy": "word " * 1200}, None, "error", 0),
    ("copy_type from the wrong track", {**BASE, "copy": GOOD, "copy_type": "linkedin_about"}, None, "error", 0),
    ("intended archetype 'Outlaw' (not one of the 12 names)", {**BASE, "copy": GOOD, "intended_archetype": "Outlaw"}, None, "error", 0),
    ("malformed reply once, then a good one (retry works)", {**BASE, "copy": GOOD}, "garbage_once", "ok", 6),
    ("malformed reply every time", {**BASE, "copy": GOOD}, "garbage_always", "error", 2),
    ("extractor invents its phrases", {**BASE, "copy": GOOD}, "invented", "error", 1),
    ("model call slower than the timeout (timeout set to 2 s for the test)", {**BASE, "copy": GOOD}, "slow", "error", 2),
    ("model process exits with an error", {**BASE, "copy": GOOD}, "crash", "error", 2),
    ("no intended archetype (coach makes no call)", {**BASE, "copy": GOOD, "intended_archetype": None}, "plain", "ok", 2),
]
print("| # | Case | Expected status | Got | Stand-in calls (expected) | Contract check | error field |")
print("|---|---|---|---|---|---|---|")
fails = 0
for i, (name, body, mode, want, want_calls) in enumerate(CASES, 1):
    with tempfile.TemporaryDirectory() as d:
        req, led = os.path.join(d, "req.json"), os.path.join(d, "ledger.jsonl")
        json.dump({**body, "run_id": f"errtest-{i:02d}"}, open(req, "w"))
        env = {**os.environ, "JUNG_LEDGER": led, "JUNG_FAKE_MODEL": os.path.join(ROOT, "tests", "fake_model.py"),
               "FAKE_MODE": mode or "plain", "JUNG_CALL_TIMEOUT": "2"}
        t0 = time.time()
        out = subprocess.run([sys.executable, os.path.join(ROOT, "pipeline", "jung.py"), "run", req],
                             capture_output=True, text=True, env=env).stdout
        h = json.loads(out)
        calls = sum(1 for l in open(led) if '"kind": "call"' in l) if os.path.exists(led) else 0
        problems = check(h)
        ok = h["status"] == want and calls == want_calls and not problems
        fails += not ok
        print(f"| {i} | {name} | {want} | {h['status']} | {calls} ({want_calls}) | "
              f"{'PASS' if not problems else 'FAIL: ' + '; '.join(problems)} | {h['error'] or ''} |")
print()
print(f"{len(CASES) - fails} of {len(CASES)} cases behaved as expected.")
sys.exit(1 if fails else 0)
