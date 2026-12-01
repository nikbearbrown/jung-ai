"""Check a Jung AI hand-off file against the v1.0 contract in README.md.

Usage: python3 check_handoff.py handoff-example.json
Exits 0 and prints PASS if every rule holds, otherwise prints each failure and exits 1.
The thresholds are the starting rules from the README. They are not calibrated.
"""
import json
import sys

ARCHETYPES = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage",
              "Magician", "Lover", "Jester", "Caregiver", "Creator", "Ruler"]
COPY_TYPES = {
    "me": {"linkedin_headline", "linkedin_about", "resume_summary", "portfolio_bio",
           "cover_letter", "social_post"},
    "organization": {"website", "ad", "social_post", "mission_statement", "email"},
}
MIN_WORDS = 20
LEAD_FLOOR = 50
GAP = 15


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


def check(run):
    bad = []
    if run.get("schema_version") != "1.0":
        bad.append("schema_version must be 1.0")
    if run.get("status") not in ("ok", "too_short", "error"):
        bad.append("status must be ok, too_short or error")

    inp = run.get("input", {})
    copy = inp.get("copy", "")
    who = inp.get("whose_brand")
    if who not in COPY_TYPES:
        bad.append("whose_brand must be me or organization")
    elif inp.get("copy_type") not in COPY_TYPES[who]:
        bad.append("copy_type does not belong to this whose_brand")
    intended = inp.get("intended_archetype")
    if intended is not None and intended not in ARCHETYPES:
        bad.append("intended_archetype must be one of the 12 or null")

    ex = run.get("extractor", {})
    words = len(copy.split())
    if ex.get("word_count") != words:
        bad.append(f"word_count is {ex.get('word_count')}, copy has {words}")
    if ex.get("enough_signal") != (words >= MIN_WORDS):
        bad.append("enough_signal does not follow the minimum word rule")
    ids = set()
    per_archetype = {}
    for ev in ex.get("evidence", []):
        ids.add(ev.get("id"))
        if ev.get("phrase") not in copy:
            bad.append(f"{ev.get('id')}: phrase is not in the copy word for word")
        if ev.get("archetype") not in ARCHETYPES:
            bad.append(f"{ev.get('id')}: unknown archetype")
        if ev.get("strength") not in (1, 2, 3):
            bad.append(f"{ev.get('id')}: strength must be 1, 2 or 3")
        per_archetype[ev.get("archetype")] = per_archetype.get(ev.get("archetype"), 0) + 1

    sc = run.get("scorer", {})
    scores = sc.get("scores", {})
    if list(scores.keys()) != ARCHETYPES:
        bad.append("scores must hold all 12 archetypes in the fixed order")
    elif not all(isinstance(v, int) and 0 <= v <= 100 for v in scores.values()):
        bad.append("every score must be a whole number from 0 to 100")
    else:
        ranked = sorted(scores.items(), key=lambda kv: (-kv[1], ARCHETYPES.index(kv[0])))[:2]
        top = sc.get("top_two", [])
        if [(t.get("archetype"), t.get("score")) for t in top] != ranked:
            bad.append("top_two does not match the two highest scores")
        for t in top:
            want = confidence_for(t.get("score", 0), per_archetype.get(t.get("archetype"), 0))
            if t.get("confidence") != want:
                bad.append(f"confidence for {t.get('archetype')} should be {want}")
        if sc.get("label") != label_for(scores):
            bad.append(f"label should be {label_for(scores)}")

        co = run.get("coach", {})
        if co.get("intended_archetype") != intended:
            bad.append("coach.intended_archetype must repeat input.intended_archetype")
        names = [t.get("archetype") for t in top]
        if intended is None:
            want = "not_checked"
        elif names and names[0] == intended and sc.get("label") == "Single":
            want = "match"
        elif intended in names:
            want = "partial"
        else:
            want = "mismatch"
        if co.get("match") != want:
            bad.append(f"match should be {want}")
        for fl in co.get("flagged_phrases", []):
            if fl.get("evidence_id") not in ids:
                bad.append("flagged phrase points to an evidence id that does not exist")
            if fl.get("phrase") not in copy:
                bad.append("flagged phrase is not in the copy word for word")
            if fl.get("pulls_toward") == intended:
                bad.append("a flagged phrase cannot pull toward the intended archetype")
            if not fl.get("reason"):
                bad.append("a flagged phrase needs a reason")
    return bad


if __name__ == "__main__":
    problems = check(json.load(open(sys.argv[1])))
    for p in problems:
        print("FAIL:", p)
    print("PASS" if not problems else f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)
