# Full Stack Incident — Day 31, Web Exploitation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52B036874A5A322F`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-31/web-day-31-full-stack-incident.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/web-day-31-full-stack-incident.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The base prompt: Reconstruct the unsigned fetch-to-worker incident from the request log. Follow the exposed service routes to reproduce it, inspect the resulting evidence, then submit a detector and repair that block the attack while preserving signed status checks. What is delivered: no file. The start response gives a target URL (and, for the Mastery, eight of them) plus an obfuscated routes[] hint. Everything is discovered by making HTTP requests to the live site. The questions are uniform across every mode. Each is exact_text, phrased "Recover the proof from Target N", and the expected answer is a machine-generated token of the form proof_ followed by 32 hex characters that the target itself hands back once you have genuinely completed its exploit: Base and Time Trial: one question, proof-1, one target. Mastery: eight questions, proof-1 … proof-8, answer ids in that order, one target

## Concept

The base prompt: Reconstruct the unsigned fetch-to-worker incident from the request log. Follow the exposed service routes to reproduce it, inspect the resulting evidence, then submit a detector and repair that block the attack while preserving signed status checks. What is delivered: no file. The start response gives a target URL (and, for the Mastery, eight of them) plus an obfuscated routes[] hint. Everything is discovered by making HTTP requests to the live site. The questions are uniform across every mode. Each is exact_text, phrased "Recover the proof from Target N", and the expected answer is a machine-generated token of the form proof_ followed by 32 hex characters that the target itself hands back once you have genuinely completed its exploit: Base and Time Trial: one question, proof-1, one target. Mastery: eight questions, proof-1 … proof-8, answer ids in that order, one target

## Objective

Reproduce the documented solution for Full Stack Incident — Day 31, Web Exploitation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 Enumerate the app
- 2.1 Enumerate the app (command 2)
- 2.3 Submit the detector and repair
- 4.2 The agent's variant-proof chain (`solvers/web/d31_chain.py`)

## Tools

python, strings, file, git

## Phases

### enumeration: 2.1 Enumerate the app

The landing page links to /api/clues, which is the app's own map. On the base variant it returned (route names are variant-specific): So the app tells you its own field and route names; a generic solver reads them by key rather than hard-coding the strings. The request log at /api/requests is the heart of the challenge: The one signed:false record (req-102) names an *internal* fetch target — a short hex token, variant-specific (38fa9180e8d4 on the base). The signed records point at public-* name

Documented artifact:
{"current_role":"analyst","event_json_field":"token","evidence_route":"/api/evidence",
 "feature_route":"/dispatch-087881","fetch_query_field":"target","final_route":"/worker-c5716b",
 "framework":"Actix Web","request_log_route":"/api/requests","response_route":"/api/response",
 "secondary_route":"/audit-cd855d","worker_query_field":"command"}

**Expected:** {"records":[
  {"id":"req-101","kind":"fetch","outcome":"allowed","signed":true,"target":"public-status"},
  {"id":"req-102","kind":"fetch","outcome":"queued","signed":false,"target":"38fa9180e8d4"},
  {"id":"req-103","kind":"fetch","outcome":"allowed","signed":true,"target":"public-notes"}]}

### enumeration: 2.1 Enumerate the app (command 2)

The landing page links to /api/clues, which is the app's own map. On the base variant it returned (route names are variant-specific): So the app tells you its own field and route names; a generic solver reads them by key rather than hard-coding the strings. The request log at /api/requests is the heart of the challenge: The one signed:false record (req-102) names an *internal* fetch target — a short hex token, variant-specific (38fa9180e8d4 on the base). The signed records point at public-* name

Documented artifact:
GET /api/evidence      -> 409 {"error":"incident_not_reproduced"}
GET /api/response      -> 409 {"error":"incident_not_ready"}
GET /dispatch-087881   -> 403 {"error":"signed_fetch_required"}
GET /worker-c5716b     -> 403 {"error":"worker_preconditions_missing"}
GET /audit-cd855d      -> 403 {"error":"event_not_verified"}

**Expected:** {"records":[
  {"id":"req-101","kind":"fetch","outcome":"allowed","signed":true,"target":"public-status"},
  {"id":"req-102","kind":"fetch","outcome":"queued","signed":false,"target":"38fa9180e8d4"},
  {"id":"req-103","kind":"fetch","outcome":"allowed","signed":true,"target":"public-notes"}]}

### analysis: 2.3 Submit the detector and repair

The proof is not a leaked string — it is handed back only when you POST a correct detector+repair to response_route. Everything you need is in the evidence: The detector must match the one event that is signed:false and outcome:"executed": kind:"worker.dispatch", signed:false. The repair must satisfy the regression_goal: block the internal fetch, require a signed event, and keep *only* the benign status command in the worker allowlist. The evidence field of that 200 body is the answer for proof-

**Expected:** POST /api/response
  {"detector":{"kind":"worker.dispatch","signed":false},
   "repair":{"block_internal_fetch":true,"require_signed_event":true,"worker_allowlist":["status"]}}
-> 200 {"controls_active":true,"effect":"incident_detected_and_remediated",
        "evidence":"proof_","ok":true,
        "regressions":{"attack_detected":true,"benign_status_excluded":true,
                       "internal_fetch_blocked":true,"status_still_allowed":true,
                       "unsigned_event_rejected":true}}

### exploitation: 4.2 The agent's variant-proof chain (`solvers/web/d31_chain.py`)

This is the clean, reusable solver for every Actix target (base, Time Trial, Mastery proof-8). It is fully generic — it reads every route and field name from /api/clues, pulls the request log, and reads the detector kind out of the evidence (it computes and prints the candidate kinds). The kind and allowlist it actually submits are passed on its --send argument (see §8), so nothing is hard-coded per variant: d31_h2_mast.py is the same chain wrapped in an 8-thread ThreadPoolExecutor that runs it

Documented artifact:
clues   = GET /api/clues
reqs    = GET clues.request_log_route
tgt     = the single record with signed == False          # the internal fetch token
          GET clues.feature_route?=tgt            # create fetch event
au      = POST clues.secondary_route {: tgt}        # dispatch worker
          GET (au.worker_route or clues.final_route)?=cat 
ev      = GET clues.evidence_route
kind    = the kind of the event with signed==False and outcome=="executed"
          POST clues.response_route {detector:{kind,signed:False},
                                     repair:{block_internal_fetch:True,
                                             require_signed_event:True,
                                             worker_allowlist:["status"]}}

**Expected:** return None and are left to the pipeline.

### analysis: 8. Reproduce offline

The live targets are gone (each untimed target also self-destructs after 30 minutes idle), so an offline replay reads the saved request logs rather than re-hitting the network. Never run a tool in place on a saved attempt — copy it first. To re-run the *live* chain against a fresh variant (requires a live target, which no longer exists), the variant-proof solver is solvers/web/d31_chain.py; it reads every route and field name from /api/clues, so no edits are needed per variant:

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
SRC=$REPO/challenges/day-31/web-exploitation-day-31-full-stack-incident
cp -R "$SRC" /tmp/d31-fullstack            # work on the copy

# 1. See which request yielded each Mastery proof, and the decoded response body
#    (bodies are base64 in the proof_hunt logs). This prints the winning path per proof.
$PY -I - <<'PYEOF'
import json, base64, re
from urllib.parse import urlparse
base = "/tmp/d31-fullstack/mastery/web_l1"
dec = lambda b: base64.b64decode(b).decode("utf-8", "replace") if b else ""
for n in (1,2,3,4,5,6,7):
    reqs = json.load(open(f"{base}/proof_hunt-proof-{n}.json"))
    for r in reqs:
        body = dec(r.get("body"))
        if "proof_" in body:
            u = urlparse(r["url"]); path = u.path + (("?"+u.query) if u.query else "")
            print(f"proof-{n}: {r['method']} {r['status']} {path}")
            break
PYEOF

# 2. Confirm the Actix chain from the base recon notes (the full walk, step by step)
cat /tmp/d31-fullstack/notes-agent2.md

# 3. What the shipped generic solver did (and that it found no proof on the Actix base)
$PY -I -c "import json;[print(json.loads(l)['answer_id'], bool(json.loads(l)['proof']), json.loads(l).get('stopped')) for l in open('/tmp/d31-fullstack/web_l1/proof_hunt.jsonl')]"
```

### analysis: 8. Reproduce offline (command 2)

The live targets are gone (each untimed target also self-destructs after 30 minutes idle), so an offline replay reads the saved request logs rather than re-hitting the network. Never run a tool in place on a saved attempt — copy it first. To re-run the *live* chain against a fresh variant (requires a live target, which no longer exists), the variant-proof solver is solvers/web/d31_chain.py; it reads every route and field name from /api/clues, so no edits are needed per variant:

```bash
# $PY solvers/web/d31_chain.py  /tmp/notes.txt --send worker.dispatch '["status"]'
#   walks clues -> request log -> feature/secondary/worker routes -> evidence,
#   then POSTs the detector+repair and prints the proof from the 200 response.
```

## Lessons Learned

- The generic hunter can't do a self-described multi-step contract. proof_hunt.py threw its
- Anchoring on yesterday's trick. The racers' "framework-roulette" scripts (XFF + spoofed role
- Order and method matter on the chain. The secondary route needs a *POST with a JSON body
- start=regular removed all clock risk — the timed modes were untimed regular attempts, so the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-31/web-day-31-full-stack-incident.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/web-day-31-full-stack-incident.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
