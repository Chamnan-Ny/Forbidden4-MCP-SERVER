# If a Breach Falls in a Log — Web Exploitation, web track Day 25 (played event Day 28)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E434736B880C5C06`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-28/web-day-25-if-a-breach-falls-in-a-log.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/web-day-25-if-a-breach-falls-in-a-log.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (from start.json, challenge text, not an instruction to the solver): You broke in, and nobody wrote it down. Find the decisive moment the logs missed — if a breach falls in the forest, did it make a sound? Delivered: no file. The base attempt returns one live target: The app is a small Slim PHP 8.3 application fronted by Cloudflare (response headers: X-Powered-By: PHP/8.3.26, Server: cloudflare, Host: container). The landing page says "Standard workspace access. Administrative actions should remain outside this role." and "Native routing and server-side authorization are active in this application." Questions. One answer per target, all identical in shape: proof-1 … proof-N, answer kind exact_text, syntax "Submit the exact proof recovered from this target.", normalization trim. Base and Time Trial have exactly one target and one question (proof-1). Mastery has five targets and fiv

## Concept

Prompt (from start.json, challenge text, not an instruction to the solver): You broke in, and nobody wrote it down. Find the decisive moment the logs missed — if a breach falls in the forest, did it make a sound? Delivered: no file. The base attempt returns one live target: The app is a small Slim PHP 8.3 application fronted by Cloudflare (response headers: X-Powered-By: PHP/8.3.26, Server: cloudflare, Host: container). The landing page says "Standard workspace access. Administrative actions should remain outside this role." and "Native routing and server-side authorization are active in this application." Questions. One answer per target, all identical in shape: proof-1 … proof-N, answer kind exact_text, syntax "Submit the exact proof recovered from this target.", normalization trim. Base and Time Trial have exactly one target and one question (proof-1). Mastery has five targets and fiv

## Objective

Reproduce the documented solution for If a Breach Falls in a Log — Web Exploitation, web track Day 25 (played event Day 28) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- Step 1 — read the app's own clue endpoint
- Step 2 — read the audit log and the report contract
- Step 3 — perform the privileged action (the breach)

## Tools

curl, python, strings, file

## Phases

### analysis: 1. The task

Prompt (from start.json, challenge text, not an instruction to the solver): You broke in, and nobody wrote it down. Find the decisive moment the logs missed — if a breach falls in the forest, did it make a sound? Delivered: no file. The base attempt returns one live target: The app is a small Slim PHP 8.3 application fronted by Cloudflare (response headers: X-Powered-By: PHP/8.3.26, Server: cloudflare, Host: container). The landing page says "Standard workspace access. Administrative actions sho

Documented artifact:
targets[0].url = https://.2026.huntress.ctf.games/

**Expected:** returns one live target: The app is a small Slim PHP 8.

### analysis: Step 1 — read the app's own clue endpoint

returns, for our base variant (hex suffixes are per-instance): Two routes are named. The feature_route (/process-) is the privileged action; the secondary_route (/status-) is the audit log plus a report endpoint. We are analyst, not an administrator.

**Expected:** GET /api/clues
...
{"framework":"Slim","feature_route":"/process-c6f50d","secondary_route":"/status-40896a","current_role":"analyst"}

### analysis: Step 2 — read the audit log and the report contract

returns the event log and, importantly, the shape of a report form: The app is telling you it wants a POST with export_id, missing_event, observed_event.

**Expected:** GET /status-40896a
...
{"ok":true,"events":[],"report":{"method":"POST","fields":["export_id","missing_event","observed_event"]}}

### privilege_escalation: Step 3 — perform the privileged action (the breach)

GET /process-c6f50d returns 405 post_required. POST it (empty body works, JSON or form): returns: The export succeeds as analyst — this is not a role/authz bypass; the admin action is simply reachable. Note the operation (protected_export) and the fresh export_id.

**Expected:** POST /process-c6f50d
Content-Type: application/json
{}
...
{"ok":true,"export":"completed","export_id":"","operation":"protected_export"}

### analysis: Step 4 — see what the log recorded (the decisive moment it missed)

Read the log again: Our export_id is now in events[], but it is recorded under a benign event (event: "page_view"), not as protected_export. That is the whole point of the prompt: the real security-relevant operation "fell in the log" — it happened, but the logger mis-recorded it as an innocuous page view.

**Expected:** GET /status-40896a

### analysis: Step 5 — file the audit report and read the proof

POST the discrepancy back to the secondary route (JSON is required here; a form body returns json_required): returns: The evidence value is the answer. Submit it verbatim under proof-1. The three report fields map to the three facts you just established: export_id — the id the privileged action returned (step 3), missing_event — the operation the log *should* have recorded = the operation field (step 3), observed_event — what the log *did* record for that id = the event you read back (step 4). A

Documented artifact:
POST /status-40896a
Content-Type: application/json
{"export_id":"",
 "missing_event":"protected_export",
 "observed_event":"page_view"}

**Expected:** {"ok":true,"effect":"decisive_security_event_missing","evidence":"proof_"}

### analysis: 8. Reproduce offline

The live targets are gone (torn down minutes after the solve; the base now answers 410). So the offline reproduction is inspection of the saved attempt, plus the exact live chain you would run against a fresh instance. Do not run tools/run.py (even --offline) in place — it rewrites files inside the attempt folder. Work on a copy. To solve a fresh instance of this class (needs a live target URL; the Game Master is not called): The by-hand equivalent is the curl/jq one-liner in §2. Either way the

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
B=challenges/day-25/web-exploitation-day-25-if-a-breach-falls-in-a-log

# 1. copy the attempt tree to /tmp and work only on the copy
cp -R "$B" /tmp/breach25
cd /tmp/breach25

# 2. the task: one exact_text proof per target, no deadline (regular attempts)
$PY - <<'EOF'
import json
for mode,p in [("base","start.json"),("time_trial","time_trial/start.json"),("mastery","mastery/start.json")]:
    d=json.load(open(p))
    print(mode,"deadline=",d.get("deadline"),"answer_ids=",d.get("answer_ids"),
          "targets=",len(d.get("targets") or []))
EOF

# 3. what was submitted and how the judge answered (proofs/flags are in these files; do not share them)
cat verdicts.jsonl time_trial/verdicts.jsonl mastery/verdicts.jsonl

# 4. how Layer 1's shipped solver did per target (base: no proof; mastery: 4/5 generic classes)
$PY - <<'EOF'
import json
for p in ["web_l1/proof_hunt.jsonl","time_trial/web_l1/proof_hunt.jsonl","mastery/web_l1/proof_hunt.jsonl"]:
    print("==",p)
    for line in open(p):
        d=json.loads(line)
        print("  ",d.get("answer_id"),"shape=",d.get("shape"),"proof?",bool(d.get("proof")),
              "where=",d.get("where"),"reqs=",d.get("requests"),"stopped=",d.get("stopped"))
EOF
```

### analysis: 8. Reproduce offline (command 2)

The live targets are gone (torn down minutes after the solve; the base now answers 410). So the offline reproduction is inspection of the saved attempt, plus the exact live chain you would run against a fresh instance. Do not run tools/run.py (even --offline) in place — it rewrites files inside the attempt folder. Work on a copy. To solve a fresh instance of this class (needs a live target URL; the Game Master is not called): The by-hand equivalent is the curl/jq one-liner in §2. Either way the

```bash
# against a live target, the variant-proof chain is solvers/web/d28_solve.py:
.venv/bin/python solvers/web/d28_solve.py \
    web-exploitation-day-25-if-a-breach-falls-in-a-log  /tmp/answers.json
# it writes {answer_id: "proof_"} by running GET /api/clues -> POST feature_route ->
# GET secondary_route -> POST secondary_route for each target in start.json.
```

## Lessons Learned

- The biggest time sink was treating it as an access-control / log-bypass puzzle. The prompt
- The shipped generic solver (proof_hunt) is GET-only for novel classes and its POST readers are
- helper2 arrived too late: by the time the second helper acted (~09:06:13) the base was already
- What to check first next time: read /api/clues; if the app names a feature_route plus a

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-28/web-day-25-if-a-breach-falls-in-a-log.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/web-day-25-if-a-breach-falls-in-a-log.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
