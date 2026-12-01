"""Jung AI: three readings of one piece of copy, and the spread between them.

This file adds no prompt and no scoring rule of its own. It imports the Assignment 4 pipeline
(../../04-scale-and-intelligence/pipeline/jung.py) and calls its steps:

  input check            jung.new_handoff
  Pattern Extractor      jung.run_step("extractor", ...)      one model call per reading
  Archetype Scorer       jung.run_step("scorer", ...)         one model call per reading
  label, top two, etc.   jung.rank, jung.label_for, jung.label_reason, jung.confidence_for
  Voice Coach            jung.run_step("coach", ...)          one model call, only with an intent

What is new here, and only here:
  1. The copy is read three times (Extractor + Scorer each time), up to three at once.
  2. Each archetype's reported score is the MEDIAN of its three scores. The fixed label rule from
     jung.py is then applied to the twelve medians.
  3. A phrase counts as evidence when at least two readings quoted it (overlapping quotes count as
     the same phrase). Phrases quoted in one reading only are listed apart.
  4. The spread is reported: lowest and highest score per archetype, and the top archetype and
     label of each single reading.

Why: Assignment 4 measured that one reading is not stable (runs/analysis.json, "consistency").
Whether the median of three is itself stable has NOT been measured. This shows the movement; it
does not remove it.

Nothing pasted is written to disk by this file. The call log holds run ids, agents and timings.
Python standard library only.
"""
import copy as _copy
import json
import os
import re
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
A4 = os.path.normpath(os.path.join(HERE, "..", "..", "04-scale-and-intelligence"))
A4_PIPELINE = os.path.join(A4, "pipeline")

# The Assignment 4 code writes its call log where JUNG_LEDGER points and stops at JUNG_CALL_BUDGET.
# Both are set here BEFORE the import so this app never writes into the Assignment 4 folder.
os.environ.setdefault("JUNG_LEDGER", os.path.normpath(os.path.join(HERE, "..", "runs", "model-calls.jsonl")))
os.environ.setdefault("JUNG_CALL_BUDGET", "24")
sys.dont_write_bytecode = True          # no __pycache__ in the Assignment 4 folder either
sys.path.insert(0, A4_PIPELINE)
import jung                              # noqa: E402  the Assignment 4 pipeline, unchanged
import check_handoff                     # noqa: E402  the independent contract checker, unchanged

MAX_READINGS = 3
COPY_TYPE_LABELS = {
    "linkedin_headline": "LinkedIn headline", "linkedin_about": "LinkedIn About section",
    "resume_summary": "Résumé summary", "portfolio_bio": "Portfolio bio",
    "cover_letter": "Cover letter", "social_post": "Social media post",
    "website": "Website", "ad": "Ad", "mission_statement": "Mission statement", "email": "Email",
}
COPY_TYPE_ORDER = {
    "me": ["linkedin_about", "linkedin_headline", "resume_summary", "portfolio_bio", "cover_letter", "social_post"],
    "organization": ["website", "ad", "social_post", "mission_statement", "email"],
}
MEANING = {"Single": "One archetype clearly leads.",
           "Mixed": "Two archetypes share the lead.",
           "Confused": "No archetype leads."}
MATCH_TEXT = {"match": "The copy reads as the intended archetype, and that archetype clearly leads.",
              "partial": "The intended archetype is in the top two, but it does not clearly lead alone.",
              "mismatch": "The intended archetype is not in the top two.",
              "not_checked": "No intended archetype was given, so nothing was compared."}


def measured_facts():
    """The Assignment 4 consistency numbers, read from the file that holds them."""
    try:
        a = json.load(open(os.path.join(A4, "runs", "analysis.json"), encoding="utf-8"))
        c, g = a["consistency"], a["agreement_with_reference_labels"]
        return {"source_file": "assignments/04-scale-and-intelligence/runs/analysis.json",
                "texts_run_three_times": c["texts"], "same_label_all_3": c["same_label_all_3"],
                "same_top_archetype_all_3": c["same_top_archetype_all_3"],
                "median_largest_score_swing": c["median_largest_score_swing"],
                "max_largest_score_swing": c["max_largest_score_swing"],
                "brands_compared_with_reference": g["brands"],
                "top_matches_reference": g["top_matches_reference"]}
    except Exception:
        return None


def config():
    return {"archetypes": jung.ARCHETYPES,
            "copy_types": {w: [{"value": v, "label": COPY_TYPE_LABELS[v]} for v in COPY_TYPE_ORDER[w]
                               if v in jung.COPY_TYPES[w]] for w in ("me", "organization")},
            "min_words": jung.MIN_WORDS, "max_chars": jung.MAX_CHARS,
            "lead_floor": jung.LEAD_FLOOR, "gap": jung.GAP,
            "readings": MAX_READINGS, "model": jung.MODEL,
            "label_meaning": MEANING, "match_text": MATCH_TEXT,
            "measured": measured_facts()}


def mask(text, name, token):
    """Replace the given name with a neutral token so the wording is read, not the reputation."""
    name = (name or "").strip()
    if len(name) < 2:
        return text
    pat = re.escape(name).replace("'", "['’]").replace("\\ ", r"\s+")
    return re.sub(r"(?<![A-Za-z0-9])" + pat + r"(?:['’]s)?(?:[®™])?(?![A-Za-z0-9])", token, text, flags=re.I)


def friendly(handoff, copy_text):
    """Turn an input-check stop from jung.new_handoff into one plain sentence the user can act on."""
    err = handoff.get("error") or ""
    if handoff["status"] == "too_short":
        n = len(copy_text.split())
        return "too_short", (f"This is too short to read with confidence. You pasted {n} word{'s' if n != 1 else ''} "
                             f"and Jung AI needs at least {jung.MIN_WORDS}. Paste a longer piece and try again.")
    if "no copy" in err:
        return "no_copy", "There is no copy to read yet. Paste a piece of writing into the box and try again."
    if "copy_type" in err:
        return "bad_field", "Please choose what kind of copy this is from the list. The list changes with whose brand it is."
    if "whose_brand" in err:
        return "bad_field", "Please choose whose brand this is: Me or My organization."
    if "intended_archetype" in err:
        return "bad_field", "The intended archetype has to be one of the 12 on the list, or left empty."
    if "character limit" in err:
        return "too_long", (f"This is {len(copy_text):,} characters and the limit is {jung.MAX_CHARS:,}. "
                            "Paste a shorter piece, for example one page or one section, and try again.")
    return "bad_field", "Something in the form could not be read. Check each field and try again."


def _spans(evidence, text):
    out = []
    for e in evidence:
        i = text.find(e["phrase"])
        if i >= 0:
            out.append((i, i + len(e["phrase"]), e))
    return out


def consensus_evidence(readings, text):
    """Group quotes that overlap in the copy. Keep a group as evidence if two or more readings quoted it."""
    groups = []                      # each: {"start","end","members":[(reading_no, evidence)]}
    for no, h in readings:
        for s, t, e in _spans(h["extractor"]["evidence"], text):
            for g in groups:
                overlap = min(t, g["end"]) - max(s, g["start"])
                if overlap > 0 and overlap >= 0.5 * min(t - s, g["end"] - g["start"]):
                    g["members"].append((no, e))
                    break
            else:
                groups.append({"start": s, "end": t, "members": [(no, e)]})
    need = 2 if len(readings) >= 2 else 1
    groups.sort(key=lambda g: g["start"])
    kept, single, info = [], [], {}
    for g in groups:
        support = sorted({no for no, _ in g["members"]})
        tags = [e["archetype"] for _, e in g["members"]]
        first = g["members"][0][1]
        tag = max(dict.fromkeys(tags), key=tags.count)      # most common tag; a tie keeps the first seen
        rep = next(e for _, e in g["members"] if e["archetype"] == tag)
        if len(support) >= need:
            eid = f"e{len(kept) + 1}"
            kept.append({"id": eid, "phrase": rep["phrase"], "archetype": tag, "marker": rep["marker"],
                         "strength": rep["strength"]})
            info[eid] = {"readings": support, "tags_seen": sorted(set(tags))}
        else:
            single.append({"phrase": first["phrase"], "archetype": first["archetype"], "marker": first["marker"],
                           "strength": first["strength"], "reading": support[0]})
    return kept, single, info


def analyze(body, readings=MAX_READINGS):
    """Check the input, read the copy `readings` times, combine, coach. Returns one JSON-ready dict."""
    t0 = time.time()
    if not isinstance(body, dict):
        return {"status": "error", "kind": "bad_request",
                "message": "The request could not be read. Send the form again."}
    try:
        readings = max(1, min(MAX_READINGS, int(body.get("readings", readings))))
    except (TypeError, ValueError):
        readings = MAX_READINGS
    who = body.get("whose_brand")
    raw = body.get("copy")
    name = body.get("name") if isinstance(body.get("name"), str) else ""
    text = raw
    masked = False
    if isinstance(raw, str) and name.strip():
        text = mask(raw, name, "[name]" if who == "me" else "[brand]")
        masked = text != raw
    intended = body.get("intended_archetype") or None
    run_id = str(body.get("run_id") or f"ui-{int(time.time() * 1000)}")[:60]
    base = jung.new_handoff({"run_id": run_id, "copy": text, "whose_brand": who,
                             "copy_type": body.get("copy_type"), "intended_archetype": intended})
    if base["status"] != "ok":
        kind, message = friendly(base, text if isinstance(text, str) else "")
        return {"status": "too_short" if base["status"] == "too_short" else "error", "kind": kind,
                "message": message, "run_id": run_id, "model_calls": 0,
                "word_count": len(text.split()) if isinstance(text, str) else 0,
                "seconds": round(time.time() - t0, 2)}

    def one(no):
        h = _copy.deepcopy(base)
        h["run_id"] = f"{run_id}-r{no}"
        h = jung.run_step("extractor", h)
        h = jung.run_step("scorer", h)
        return no, h

    with ThreadPoolExecutor(max_workers=readings) as pool:
        done = list(pool.map(one, range(1, readings + 1)))
    ok = [(no, h) for no, h in done if h["status"] == "ok"]
    failed = [{"reading": no, "error": h["error"]} for no, h in done if h["status"] != "ok"]
    if not ok:
        return {"status": "error", "kind": "model",
                "message": ("Jung AI could not finish reading this just now. Nothing is wrong with your copy. "
                            "Wait a minute and try again."),
                "detail": failed[0]["error"] if failed else None, "run_id": run_id,
                "seconds": round(time.time() - t0, 2)}

    A = jung.ARCHETYPES
    med = {a: int(round(statistics.median([h["scorer"]["scores"][a] for _, h in ok]))) for a in A}
    spread = {a: {"min": min(h["scorer"]["scores"][a] for _, h in ok),
                  "max": max(h["scorer"]["scores"][a] for _, h in ok)} for a in A}
    for a in A:
        spread[a]["range"] = spread[a]["max"] - spread[a]["min"]
    kept, single, info = consensus_evidence(ok, base["input"]["copy"])
    per = {}
    for e in kept:
        per[e["archetype"]] = per.get(e["archetype"], 0) + 1
    top = jung.rank(med)[:2]
    combined = _copy.deepcopy(base)
    combined["extractor"]["evidence"] = kept
    combined["scorer"] = {
        "scores": med,
        "top_two": [{"archetype": a, "score": s, "confidence": jung.confidence_for(s, per.get(a, 0))} for a, s in top],
        "label": jung.label_for(med),
        "label_reason": jung.label_reason(med),
    }
    scorer_block = _copy.deepcopy(combined["scorer"])
    combined = jung.run_step("coach", combined)
    warnings = []
    if combined["status"] != "ok":           # the scores stand even if the coach step fails
        warnings.append("The Voice Coach step did not finish, so the result is shown without it.")
        combined["status"], combined["error"], combined["scorer"] = "ok", None, scorer_block
        combined["coach"] = {"intended_archetype": intended,
                             "match": jung.match_for(intended, [a for a, _ in top], scorer_block["label"]),
                             "flagged_phrases": [], "summary": "The Voice Coach did not finish on this run."}
    if failed:
        warnings.append(f"{len(failed)} of {readings} readings did not finish. The result uses the other {len(ok)}.")
    problems = check_handoff.check(combined)

    rows = []
    for no, h in ok:
        r = jung.rank(h["scorer"]["scores"])
        rows.append({"reading": no, "top": r[0][0], "top_score": r[0][1], "second": r[1][0],
                     "second_score": r[1][1], "lead": r[0][1] - r[1][1], "label": h["scorer"]["label"],
                     "phrases_quoted": len(h["extractor"]["evidence"]), "scores": h["scorer"]["scores"]})
    tops, labels = {r["top"] for r in rows}, {r["label"] for r in rows}
    swing = max(v["range"] for v in spread.values())
    swing_on = max(A, key=lambda a: spread[a]["range"])
    steady = len(ok) == readings and readings >= 2 and len(tops) == 1 and len(labels) == 1
    if len(ok) < 2:
        verdict = "one_reading"
        note = ("This is a single reading. In our tests a single reading often changed on a second run, "
                "so treat the label with care.")
    elif steady:
        verdict = "steady"
        note = (f"All {len(ok)} readings gave the same top archetype and the same label. "
                f"Scores still moved by up to {swing} points ({swing_on}).")
    else:
        verdict = "unsteady"
        parts = []
        if len(tops) > 1:
            parts.append("the top archetype changed between readings")
        if len(labels) > 1:
            parts.append("the label changed between readings")
        if len(ok) < readings:
            parts.append("not every reading finished")
        note = ("This reading is not steady: " + " and ".join(parts) + f". The largest movement was {swing} points "
                f"({swing_on}). The label shown comes from the middle score of each archetype. Read it as a "
                "leaning, not a result.")
    calls = sum(1 for _ in done) * 2 + (1 if intended else 0)
    return {"status": "ok", "kind": "result", "message": None, "run_id": run_id,
            "readings_requested": readings, "readings_ok": len(ok),
            "model": jung.MODEL, "model_calls_planned": calls, "seconds": round(time.time() - t0, 2),
            "name_masked": masked, "result": combined,
            "label_meaning": MEANING[combined["scorer"]["label"]],
            "match_text": MATCH_TEXT[combined["coach"]["match"]],
            "spread": spread, "evidence_support": info, "single_reading_phrases": single,
            "readings": rows,
            "stability": {"verdict": verdict, "note": note, "same_top": len(tops) == 1,
                          "same_label": len(labels) == 1, "largest_swing": swing,
                          "largest_swing_archetype": swing_on},
            "contract_check": {"checker": "assignments/04-scale-and-intelligence/pipeline/check_handoff.py",
                               "passed": not problems, "problems": problems},
            "warnings": warnings}
