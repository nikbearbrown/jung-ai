"""Jung AI copy test: three agents, one hand-off object (contract v1.0 from Assignment 2).

  Pattern Extractor -> Archetype Scorer -> (fixed rule) -> Voice Coach

Two ways to run the same code:
  n8n     each Execute Command node runs one step:   echo <base64 hand-off> | python3 jung.py step extractor
  Python  the whole chain in one process:            python3 jung.py run request.json

Model calls go through Claude Code headless (`claude -p`). No API key. Every call is written to
model-calls.jsonl with its seconds and outcome, and a hard budget stops calls past the limit.

Error handling:
  too little copy, too much copy, bad input fields   stopped before any model call
  model output that is not the JSON asked for        one retry, then status "error" naming the agent
  model call that times out or exits non-zero        one retry after a pause, then status "error"
  a quoted phrase that is not in the copy            dropped; if every phrase is invented, "error"
"""
import base64
import fcntl
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEDGER = os.environ.get("JUNG_LEDGER", os.path.join(ROOT, "model-calls.jsonl"))
MODEL = os.environ.get("JUNG_MODEL", "claude-haiku-5-5")
CALL_TIMEOUT = int(os.environ.get("JUNG_CALL_TIMEOUT", "120"))
CALL_BUDGET = int(os.environ.get("JUNG_CALL_BUDGET", "160"))   # real model calls, both assignments
FAKE = os.environ.get("JUNG_FAKE_MODEL")   # path to a stand-in script, used only by tests/

ARCHETYPES = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage",
              "Magician", "Lover", "Jester", "Caregiver", "Creator", "Ruler"]
COPY_TYPES = {
    "me": {"linkedin_headline", "linkedin_about", "resume_summary", "portfolio_bio",
           "cover_letter", "social_post"},
    "organization": {"website", "ad", "social_post", "mission_statement", "email"},
}
MIN_WORDS = 20      # starting value from Assignment 2, not calibrated
MAX_CHARS = 5000    # starting value from Assignment 2, not calibrated
LEAD_FLOOR = 50     # label thresholds: starting rules from Assignment 2, not calibrated
GAP = 15


# ---------- the fixed rules (no model involved) ----------

def rank(scores):
    return sorted(scores.items(), key=lambda kv: (-kv[1], ARCHETYPES.index(kv[0])))


def label_for(scores):
    s = sorted(scores.values(), reverse=True)
    if s[0] >= LEAD_FLOOR and s[0] - s[1] >= GAP:
        return "Single"
    if s[0] >= LEAD_FLOOR and s[0] - s[1] < GAP and s[1] - s[2] >= GAP:
        return "Mixed"
    return "Confused"


def confidence_for(score, evidence_count):
    if score >= 70 and evidence_count >= 3:
        return "high"
    if score >= 50 and evidence_count >= 1:
        return "medium"
    return "low"


def label_reason(scores):
    (a, s1), (b, s2), (c, s3) = rank(scores)[:3]
    label = label_for(scores)
    if label == "Single":
        return f"{a} leads at {s1}, {s1 - s2} points ahead of {b}."
    if label == "Mixed":
        return (f"{a} ({s1}) and {b} ({s2}) are {s1 - s2} points apart and both are well ahead "
                f"of {c} ({s3}).")
    if s1 < LEAD_FLOOR:
        return f"No archetype reaches {LEAD_FLOOR}. The highest is {a} at {s1}."
    return (f"{a} ({s1}) leads {b} ({s2}) by {s1 - s2} and {b} leads {c} ({s3}) by {s2 - s3}, "
            f"so neither one nor two archetypes clearly lead.")


def match_for(intended, top_names, label):
    if intended is None:
        return "not_checked"
    if top_names[0] == intended and label == "Single":
        return "match"
    if intended in top_names:
        return "partial"
    return "mismatch"


# ---------- the model call ----------

def ledger_write(row):
    with open(LEDGER, "a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def real_calls_so_far():
    if not os.path.exists(LEDGER):
        return 0
    rows = [json.loads(l) for l in open(LEDGER, encoding="utf-8") if l.strip()]
    return sum(1 for r in rows if r.get("kind") == "call" and r.get("model") != "stub")


class ModelError(Exception):
    pass


def call_model(system, user, run_id, agent, attempt):
    """One model call. Returns the reply text. Raises ModelError on timeout or a failed call."""
    if FAKE:
        cmd, model = [sys.executable, FAKE, agent, str(attempt)], "stub"
    else:
        if real_calls_so_far() >= CALL_BUDGET:
            raise ModelError(f"model-call budget of {CALL_BUDGET} is used up")
        model = MODEL
        cmd = ["claude", "-p", "--model", MODEL, "--output-format", "json", "--tools", "",
               "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
               "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence",
               "--system-prompt", system]
    t0 = time.time()
    row = {"kind": "call", "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "run_id": run_id, "agent": agent,
           "attempt": attempt, "model": model}
    try:
        p = subprocess.run(cmd, input=user, capture_output=True, text=True, timeout=CALL_TIMEOUT,
                           cwd=os.path.join(HERE, "empty-cwd"))
    except subprocess.TimeoutExpired:
        ledger_write({**row, "seconds": round(time.time() - t0, 2), "outcome": "timeout"})
        raise ModelError(f"timed out after {CALL_TIMEOUT} seconds")
    secs = round(time.time() - t0, 2)
    if FAKE:
        ledger_write({**row, "seconds": secs, "outcome": "ok" if p.returncode == 0 else "exit"})
        if p.returncode != 0:
            raise ModelError(f"exit code {p.returncode}")
        return p.stdout
    try:
        out = json.loads(p.stdout)
    except ValueError:
        ledger_write({**row, "seconds": secs, "outcome": "cli_error",
                      "detail": (p.stderr or p.stdout)[:200]})
        raise ModelError(f"claude exited {p.returncode} without a JSON reply")
    used = sorted((out.get("modelUsage") or {}).keys())
    row.update({"seconds": secs, "api_seconds": round(out.get("duration_api_ms", 0) / 1000, 2),
                "cost_usd_reported": out.get("total_cost_usd"), "model_reported": used,
                "input_tokens": (out.get("usage") or {}).get("input_tokens"),
                "output_tokens": (out.get("usage") or {}).get("output_tokens")})
    if p.returncode != 0 or out.get("is_error"):
        ledger_write({**row, "outcome": "model_error", "detail": str(out.get("result"))[:200]})
        raise ModelError("the model call failed: " + str(out.get("result"))[:120])
    ledger_write({**row, "outcome": "ok"})
    return out.get("result") or ""


def parse_json_block(text):
    """The agents are told to return one JSON object. Accept it with or without a code fence."""
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    a, b = t.find("{"), t.rfind("}")
    if a < 0 or b <= a:
        raise ValueError("no JSON object in the reply")
    return json.loads(t[a:b + 1])


def ask(agent, user, run_id, validate):
    """Call an agent, check its reply, retry once. Returns the checked reply or raises ModelError."""
    system = open(os.path.join(HERE, "prompts", agent + ".md"), encoding="utf-8").read().replace(
        "{{ARCHETYPES}}", open(os.path.join(HERE, "prompts", "_archetypes.md"), encoding="utf-8").read())
    problem = None
    for attempt in (1, 2):
        prompt = user if attempt == 1 else (
            user + f"\n\nYour last reply could not be used ({problem}). "
                   "Return only the one JSON object, exactly in the format asked for.")
        try:
            reply = call_model(system, prompt, run_id, agent, attempt)
            return validate(parse_json_block(reply))
        except ModelError as e:
            problem = str(e)
            if "budget" in problem:
                break
            if attempt == 1:
                time.sleep(3)          # pause before the one retry of a failed call
        except (ValueError, KeyError, TypeError) as e:
            problem = "malformed reply: " + str(e)[:120]
            ledger_write({"kind": "note", "note": "malformed", "run_id": run_id, "agent": agent,
                          "attempt": attempt, "detail": problem})
    raise ModelError(problem)


# ---------- the steps ----------

def new_handoff(body):
    """Check the request and build the hand-off. Mirrors the first Code node in the n8n workflow."""
    copy = body.get("copy")
    who = body.get("whose_brand")
    intended = body.get("intended_archetype")
    h = {"schema_version": "1.0",
         "run_id": str(body.get("run_id") or f"run-{int(time.time() * 1000)}-{os.getpid()}"),
         "status": "ok", "error": None,
         "input": {"copy": copy if isinstance(copy, str) else "", "whose_brand": who,
                   "copy_type": body.get("copy_type"), "intended_archetype": intended},
         "extractor": None, "scorer": None, "coach": None}
    problem = None
    if not isinstance(copy, str) or not copy.strip():
        problem = "Input check: the request has no copy."
    elif who not in COPY_TYPES:
        problem = "Input check: whose_brand must be me or organization."
    elif body.get("copy_type") not in COPY_TYPES[who]:
        problem = "Input check: copy_type does not belong to this whose_brand."
    elif intended is not None and intended not in ARCHETYPES:
        problem = "Input check: intended_archetype must be one of the 12 names or null."
    elif len(copy) > MAX_CHARS:
        problem = f"Input check: the copy is over the {MAX_CHARS}-character limit."
    if problem:
        h["status"], h["error"] = "error", problem
        return h
    n = len(copy.split())
    h["extractor"] = {"word_count": n, "enough_signal": n >= MIN_WORDS, "evidence": []}
    if n < MIN_WORDS:
        h["status"] = "too_short"
        h["error"] = f"Input check: the copy has {n} words and the minimum is {MIN_WORDS}."
    return h


def find_in_copy(phrase, copy):
    """Word-for-word check. Allows only trimming of quote marks and end punctuation."""
    if not isinstance(phrase, str):
        return None
    for cand in (phrase, phrase.strip(), phrase.strip().strip("\"'“”‘’"),
                 phrase.strip().strip("\"'“”‘’").rstrip(".,;:!?…")):
        if cand and len(cand.split()) >= 2 and cand in copy:
            return cand
    return None


def step_extractor(h):
    copy = h["input"]["copy"]

    def validate(reply):
        ev = reply["evidence"]
        if not isinstance(ev, list):
            raise ValueError("evidence is not a list")
        for e in ev:
            if e["archetype"] not in ARCHETYPES:
                raise ValueError("unknown archetype " + str(e.get("archetype")))
            if e["strength"] not in (1, 2, 3):
                raise ValueError("strength must be 1, 2 or 3")
            if not isinstance(e["marker"], str) or not e["marker"].strip():
                raise ValueError("marker missing")
        return ev

    ev = ask("extractor", "COPY:\n<<<\n" + copy + "\n>>>", h["run_id"], validate)
    kept, seen = [], set()
    for e in ev:
        phrase = find_in_copy(e["phrase"], copy)
        if phrase and phrase not in seen:
            seen.add(phrase)
            kept.append({"id": f"e{len(kept) + 1}", "phrase": phrase, "archetype": e["archetype"],
                         "marker": e["marker"].strip(), "strength": e["strength"]})
    dropped = len(ev) - len(kept)
    if dropped:
        ledger_write({"kind": "note", "note": "phrases_dropped", "run_id": h["run_id"],
                      "agent": "extractor", "returned": len(ev), "dropped": dropped})
    if ev and not kept:
        raise ModelError("every phrase it quoted was missing from the copy")
    h["extractor"]["evidence"] = kept
    return h


def step_scorer(h):
    def validate(reply):
        sc = reply["scores"]
        if set(sc.keys()) != set(ARCHETYPES):
            raise ValueError("scores must hold exactly the 12 archetypes")
        out = {}
        for a in ARCHETYPES:
            v = sc[a]
            if isinstance(v, bool) or not isinstance(v, (int, float)) or v != int(v) or not 0 <= v <= 100:
                raise ValueError(f"score for {a} is not a whole number from 0 to 100")
            out[a] = int(v)
        return out

    user = ("COPY:\n<<<\n" + h["input"]["copy"] + "\n>>>\n\nEVIDENCE PHRASES:\n" +
            json.dumps(h["extractor"]["evidence"], ensure_ascii=False, indent=1))
    scores = ask("scorer", user, h["run_id"], validate)
    per = {}
    for e in h["extractor"]["evidence"]:
        per[e["archetype"]] = per.get(e["archetype"], 0) + 1
    top = rank(scores)[:2]
    h["scorer"] = {
        "scores": scores,
        "top_two": [{"archetype": a, "score": s, "confidence": confidence_for(s, per.get(a, 0))}
                    for a, s in top],
        "label": label_for(scores),
        "label_reason": label_reason(scores),
    }
    return h


def step_coach(h):
    intended = h["input"]["intended_archetype"]
    sc = h["scorer"]
    names = [t["archetype"] for t in sc["top_two"]]
    match = match_for(intended, names, sc["label"])
    if intended is None:      # nothing to compare with: no model call
        h["coach"] = {"intended_archetype": None, "match": "not_checked", "flagged_phrases": [],
                      "summary": "No intended archetype was given, so nothing was compared."}
        return h
    by_id = {e["id"]: e for e in h["extractor"]["evidence"]}

    def validate(reply):
        if not isinstance(reply["flagged"], list):
            raise ValueError("flagged is not a list")
        if not isinstance(reply["summary"], str) or not reply["summary"].strip():
            raise ValueError("summary missing")
        for f in reply["flagged"]:
            if not isinstance(f.get("reason"), str) or not f["reason"].strip():
                raise ValueError("a flag has no reason")
        return reply

    user = ("COPY:\n<<<\n" + h["input"]["copy"] + "\n>>>\n\nINTENDED ARCHETYPE: " + intended +
            "\n\nEVIDENCE PHRASES:\n" + json.dumps(h["extractor"]["evidence"], ensure_ascii=False, indent=1) +
            "\n\nSCORES:\n" + json.dumps(sc["scores"]) + "\n\nTOP TWO: " + json.dumps(sc["top_two"]) +
            "\nLABEL: " + sc["label"] + "\nMATCH WITH INTENDED (set by rule): " + match)
    reply = ask("coach", user, h["run_id"], validate)
    flags, used = [], set()
    for f in reply["flagged"]:
        e = by_id.get(f.get("evidence_id"))
        if e and e["archetype"] != intended and e["id"] not in used:   # contract: never the intended one
            used.add(e["id"])
            flags.append({"evidence_id": e["id"], "phrase": e["phrase"],
                          "pulls_toward": e["archetype"], "reason": f["reason"].strip()})
    h["coach"] = {"intended_archetype": intended, "match": match, "flagged_phrases": flags,
                  "summary": reply["summary"].strip()}
    return h


STEPS = {"extractor": (step_extractor, "Pattern Extractor"),
         "scorer": (step_scorer, "Archetype Scorer"),
         "coach": (step_coach, "Voice Coach")}


def run_step(name, h):
    """Run one step. A hand-off that already failed passes through untouched."""
    if h.get("status") != "ok":
        return h
    fn, title = STEPS[name]
    try:
        return fn(h)
    except ModelError as e:
        h["status"], h["error"] = "error", f"{title} failed: {e}."
    except Exception as e:     # a bug must still give the sender a clear answer
        h["status"], h["error"] = "error", f"{title} failed: {type(e).__name__}: {e}."
    if name in ("extractor", "scorer"):
        h["scorer"], h["coach"] = None, None
    else:
        h["coach"] = None
    return h


def run_all(body):
    h = new_handoff(body)
    for name in ("extractor", "scorer", "coach"):
        h = run_step(name, h)
    return h


def b64(h):
    return base64.b64encode(json.dumps(h, ensure_ascii=False).encode("utf-8")).decode("ascii")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "step":          # n8n: base64 hand-off on stdin, base64 hand-off on stdout
        raw = sys.stdin.read().strip()
        try:
            handoff = json.loads(base64.b64decode(raw).decode("utf-8"))
        except Exception:
            sys.stderr.write("step input was not a base64 hand-off\n")
            sys.exit(2)
        print(b64(run_step(sys.argv[2], handoff)))
    elif mode == "run":         # Python: request JSON file in, hand-off JSON out
        print(json.dumps(run_all(json.load(open(sys.argv[2], encoding="utf-8"))),
                         ensure_ascii=False, indent=2))
