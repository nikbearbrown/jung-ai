# Scale test results: `jung-ai-copy-test`

Run on 30 November 2026, on one laptop, through the local n8n webhook (n8n 1.113.3, bound to 127.0.0.1). Model: `claude-haiku-5-5` through Claude Code headless (`claude -p`). No API key.

A **request** is one piece of copy sent to the webhook and one hand-off object returned. A request makes 3 model calls when an intended archetype is given (Extractor, Scorer, Coach) and 2 when it is not (the Coach has nothing to compare, so it makes no call).

Every figure below comes from a saved file: `runs/s1.summary.json`, `runs/s10.summary.json`, `runs/s50.summary.json`, the per-request rows in `runs/s1.jsonl`, `runs/s10.jsonl`, `runs/s50.jsonl`, the call log `model-calls.jsonl`, and the roll-up `runs/analysis.json`.

## Scale Testing Results

| Stage | Requests | At a time | Model calls | Total wall time | Per request: min / median / max | Failed | Passed the contract check |
|---|---|---|---|---|---|---|---|
| Single request | 1 | 1 | 3 | **21.29 s** | 21.29 s | 0 | 1 of 1 |
| 10 requests | 10 | 4 | 30 | **60.58 s** | 16.38 / 19.8 / 22.77 s | 0 | 10 of 10 |
| 50 requests | 50 | 4 | 101 | **169.98 s** | 8.29 / 13.14 / 20.27 s | 0 | 50 of 50 |

- Throughput in the 50-request stage: 17.6 requests a minute.
- The 50-request stage is faster per request because 49 of its 50 requests made 2 model calls, not 3.
- **Maximum capacity: not found.** All 61 requests succeeded. The test stopped at two limits set for this exercise, not at a failure: a budget of 160 model calls for the whole project (140 were used) and a cap of 4 requests at a time.

### Where the time goes

Median seconds per model call during the three stages (`runs/analysis.json`, `timing_by_agent_seconds`):

| Agent | Calls | Median | Slowest |
|---|---|---|---|
| Pattern Extractor | 61 | 8.63 s | 12.43 s |
| Archetype Scorer | 61 | 4.49 s | 5.67 s |
| Voice Coach | 12 | 6.84 s | 9.68 s |

Nearly all of a request's time is the model calls. Each call starts a new `claude` process, which adds start-up time to every call.

## What Breaks First

| The brief asks | What was measured |
|---|---|
| API rate limits hit at: X requests | Not hit. 140 model calls in about 12 minutes, at most 4 requests at a time, with no rate-limit error. Where the limit is was not found. |
| Memory issues at: X requests | Not measured. No memory figure was recorded, so none is claimed. |
| Timeout errors at: X seconds | None. The slowest model call took 12.43 s against a 120 s timeout. The slowest request took 22.77 s. |
| Cost per 100 requests: $X | See below. There is no bill to quote. |

**What did break was not speed. It was repeatability.** Twelve texts were each run three times. The top archetype stayed the same in 8 of 12, and the Single, Mixed or Confused label stayed the same in 5 of 12. Details are in the README, Part 3. A workflow that answers every request and gives a different label on the next run is not ready for people to rely on.

Smaller things that went wrong and were handled:

- 2 of 61 runs quoted one phrase that was not in the copy word for word. The workflow dropped each phrase and carried on (`model-calls.jsonl`, notes `phrases_dropped`). 307 phrases were kept.
- 0 malformed replies and 0 retries in 140 real calls. The retry path was exercised with a stand-in model instead (`tests/error-tests-output.txt`).

### Cost

These runs used Claude Code on a Claude plan, so there is no invoice per call. The `claude` command prints a `total_cost_usd` figure with each reply. Those figures are saved in `model-calls.jsonl` and add up to $0.0841 for the 140 calls. For a request with 3 calls the mean is $0.00187. I cannot confirm that this figure is what an API account would be charged, so treat the lines below as arithmetic on the printed figure, not as a price.

- Per 100 requests (3 calls each): 100 × $0.00187 = about $0.19
- At 1,000 requests a day for 30 days: 30,000 × $0.00187 = about $56

## Production Readiness

**Could this run 24/7? No, not as built.**

- It runs on one laptop. If the laptop sleeps, the webhook is gone.
- It depends on a personal Claude Code login. A service needs its own credentials and a known rate limit.
- Its ceiling is unknown. Nothing above 4 at a time and 50 requests was tried.
- The results are not repeatable enough yet (see above). That matters more than uptime.
- Nothing is queued. A burst of requests would all start `claude` processes at once.

**Time at 1,000 requests a day.** At the measured 17.6 requests a minute, 1,000 requests take about 57 minutes at 4 at a time. That is arithmetic from the 50-request stage, not a test of 1,000.

**Estimated monthly cost at 1,000 requests/day:** about $56 by the printed figure, with the caution above.

**Required monitoring:**

| Watch | Why | Where it is today |
|---|---|---|
| Share of requests ending `status: "error"`, by agent | The first sign of a model or network problem | `runs/*.jsonl`, field `status` |
| Share of hand-offs failing the contract check | Catches a broken rule or a changed model reply | `runs/contract-check-output.txt` |
| Seconds per model call, by agent | Catches slow-downs before they become timeouts | `model-calls.jsonl`, field `seconds` |
| Retries and dropped phrases | Rising numbers mean the model is drifting from the format | `model-calls.jsonl`, notes |
| Repeat-run agreement on a fixed set of texts | The quality measure that is weakest today | `runs/analysis.json`, `consistency` |
| Model calls made against the budget | Stops a runaway loop | `jung.py` refuses calls past the budget |

## How to repeat this

```bash
# from assignments/04-scale-and-intelligence, with the n8n server running (see README, Setup)
python3 pipeline/select_inputs.py        # builds inputs/requests.jsonl from the Assignment 3 data
python3 pipeline/run_batch.py s1 1 n8n   # 1 request
python3 pipeline/run_batch.py s10 4 n8n  # 10 requests, 4 at a time
python3 pipeline/run_batch.py s50 4 n8n  # 50 requests, 4 at a time
python3 pipeline/analyze.py              # writes runs/analysis.json
```

This spends 134 model calls. The timings will differ from run to run.
