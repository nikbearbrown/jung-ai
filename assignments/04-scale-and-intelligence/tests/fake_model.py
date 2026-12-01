"""Stand-in for the model, used only to test error handling without spending model calls.

jung.py runs this when JUNG_FAKE_MODEL points here. Argument 1 is the agent, argument 2 the attempt.
FAKE_MODE picks the behaviour:
  garbage_once   attempt 1 returns text that is not JSON, attempt 2 returns a valid reply
  garbage_always every attempt returns text that is not JSON
  invented       the extractor quotes phrases that are not in the copy
  slow           sleeps past the call timeout
  crash          exits with code 1
"""
import json, os, sys, time
agent, attempt = sys.argv[1], int(sys.argv[2])
mode = os.environ.get("FAKE_MODE", "garbage_once")
GOOD = {
    "extractor": {"evidence": [{"phrase": "Tear up the playbook", "archetype": "Rebel",
                                "marker": "anti-authority positioning", "strength": 3},
                               {"phrase": "check the evidence with us", "archetype": "Sage",
                                "marker": "appeal to evidence", "strength": 2}]},
    "scorer": {"scores": {"Innocent": 5, "Everyman": 10, "Hero": 10, "Rebel": 70, "Explorer": 10,
                          "Sage": 60, "Magician": 5, "Lover": 0, "Jester": 10, "Caregiver": 5,
                          "Creator": 5, "Ruler": 5}},
    "coach": {"flagged": [{"evidence_id": "e1", "reason": "Stand-in reason for the test."}],
              "summary": "Stand-in summary for the test."},
}
if mode == "slow":
    time.sleep(30)
if mode == "crash":
    sys.exit(1)
if mode == "garbage_always" or (mode == "garbage_once" and attempt == 1):
    print("Sure! Here are my thoughts on the copy, in no particular format.")
elif mode == "invented" and agent == "extractor":
    print(json.dumps({"evidence": [{"phrase": "words that are not in the copy at all",
                                    "archetype": "Hero", "marker": "made up", "strength": 2}]}))
else:
    print(json.dumps(GOOD[agent]))
