# Web Exploitation - Day 21 - "Reflect Upon This" (lane: web, Day 06 challenge)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-701F3D70FBF998E1`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-21/web-day-06-reflect-upon-this.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/web-day-06-reflect-upon-this.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The Web Exploitation track rolled out Days 1 to 8 on 2026-10-21; this is Day 06 of that track, "Reflect Upon This". There is no downloadable artifact: each started attempt returns one or more live target sites in targets[], and the answer is a proof_ token that the target hands back only when you make the right request. The prompt reads: This page repeats everything you tell it. Make it repeat something that talks back - land the isolated callback and watch it reflect. Behind the narrative the challenge is a small Fastify app. GET /api/clues discloses a reflected-XSS *feature* route and a nonce-guarded *callback* route. The callback route refuses a plain request with 403 browser_callback_required; it answers only when the request carries the headers a browser's fetch() would send from the feature page (the Sec-Fetch-* set, a same-origin Referer/Origin) plus the nonce. Send those and the

## Concept

The Web Exploitation track rolled out Days 1 to 8 on 2026-10-21; this is Day 06 of that track, "Reflect Upon This". There is no downloadable artifact: each started attempt returns one or more live target sites in targets[], and the answer is a proof_ token that the target hands back only when you make the right request. The prompt reads: This page repeats everything you tell it. Make it repeat something that talks back - land the isolated callback and watch it reflect. Behind the narrative the challenge is a small Fastify app. GET /api/clues discloses a reflected-XSS *feature* route and a nonce-guarded *callback* route. The callback route refuses a plain request with 403 browser_callback_required; it answers only when the request carries the headers a browser's fetch() would send from the feature page (the Sec-Fetch-* set, a same-origin Referer/Origin) plus the nonce. Send those and the

## Objective

Reproduce the documented solution for Web Exploitation - Day 21 - "Reflect Upon This" (lane: web, Day 06 challenge) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 1. The task (command 2)
- 2. The solve path by hand
- 2. The solve path by hand (command 2)

## Tools

curl, python, file, git

## Phases

### analysis: 1. The task

What is delivered. Nothing to download. The base start.json carries one target: and one question: answer_ids is ["proof-1"], deadline is null, result is active. The Time Trial is the same single question against a fresh host. The Mastery has two questions, each tied to its own target and a set number: So the Mastery maps one proof per target: set 1 -> Target 1, set 2 -> Target 2 (section 5). The app (base/Time Trial target). The landing page is a Fastify "Search Mirror" workspace (Search Mirror

Documented artifact:
"targets": [{ "id": "Target 1", "url": "https://.2026.huntress.ctf.games/" }]

### analysis: 1. The task (command 2)

What is delivered. Nothing to download. The base start.json carries one target: and one question: answer_ids is ["proof-1"], deadline is null, result is active. The Time Trial is the same single question against a fresh host. The Mastery has two questions, each tied to its own target and a set number: So the Mastery maps one proof per target: set 1 -> Target 1, set 2 -> Target 2 (section 5). The app (base/Time Trial target). The landing page is a Fastify "Search Mirror" workspace (Search Mirror

Documented artifact:
{"framework":"Fastify",
 "feature_route":"/execute-",
 "secondary_route":"/callback-",
 "current_role":"analyst",
 "callback_nonce":""}

### exploitation: 2. The solve path by hand

Everything is a GET. A simple HTTP client that lets you set request headers is enough. Step 1 - read the clue inventory. (/execute-4d56c5, /callback-77e6ec, nonce d531cd61f4b4 are our base variant's values.) This hands you the feature route, the callback route and the nonce. Keep all three. Step 2 - confirm the reflection (optional, it is the framing, not the payoff). The feature route serves a bare page titled "Reflected preview" (visible in the saved Time Trial hunt body for /process-6d453d),

```bash
curl -s https:///api/clues
# {"framework":"Fastify","feature_route":"/execute-4d56c5",
#  "secondary_route":"/callback-77e6ec","current_role":"analyst","callback_nonce":"d531cd61f4b4"}
```

### exploitation: 2. The solve path by hand (command 2)

Everything is a GET. A simple HTTP client that lets you set request headers is enough. Step 1 - read the clue inventory. (/execute-4d56c5, /callback-77e6ec, nonce d531cd61f4b4 are our base variant's values.) This hands you the feature route, the callback route and the nonce. Keep all three. Step 2 - confirm the reflection (optional, it is the framing, not the payoff). The feature route serves a bare page titled "Reflected preview" (visible in the saved Time Trial hunt body for /process-6d453d),

```bash
curl -s "https:///callback-77e6ec?nonce=d531cd61f4b4"
# {"error":"browser_callback_required"}      <-- HTTP 403
```

### exploitation: 2. The solve path by hand (command 3)

Everything is a GET. A simple HTTP client that lets you set request headers is enough. Step 1 - read the clue inventory. (/execute-4d56c5, /callback-77e6ec, nonce d531cd61f4b4 are our base variant's values.) This hands you the feature route, the callback route and the nonce. Keep all three. Step 2 - confirm the reflection (optional, it is the framing, not the payoff). The feature route serves a bare page titled "Reflected preview" (visible in the saved Time Trial hunt body for /process-6d453d),

```bash
origin="https://"
curl -s "$origin/callback-77e6ec?nonce=d531cd61f4b4" \
  -H "Sec-Fetch-Site: same-origin" \
  -H "Sec-Fetch-Mode: cors" \
  -H "Sec-Fetch-Dest: empty" \
  -H "Referer: $origin/execute-4d56c5?q=x" \
  -H "Origin: $origin" \
  -H "User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36"
# {"ok":true,"effect":"isolated_browser_callback","evidence":"proof_"}
```

### exploitation: 3. How the solver does it

Shipped Layer 1 solver: solvers/web/proof_hunt.py (could not answer this class). tools/web_open.py loads it by name and calls solve_targets(targets, ctx) -> {answer_id: proof}. It runs per target in waves of parallel GETs and knows a fixed set of "shapes" learned from Web Days 1 to 5 (backup, route, idor, sqli, lfi, ssti) plus the Day 21 read-only additions (ssrf, access, exposed, env, cmdi/JWT markers). Its route shape does GET a feature_route named in /api/clues, and its ssti shape reflects a

Documented artifact:
# web_l1/proof_hunt.jsonl (base)
{"answer_id":"proof-1","proof":null,"requests":19,"seconds":1.854,"stopped":"no proof","where":"wave8",
 "refused":["/execute-4d56c5","/execute-4d56c5"]}

### analysis: 4. Time Trial and Mastery

They were played as regular (untimed) attempts. The player's standing start=regular choice means a first start sends the plain body, and on a run_for_time_supported route that returns a *regular* attempt: points count, no Hall-of-Fame time, no deadline. Every saved start here confirms it - deadline: null, run_for_time: false, hall_of_fame_eligible: false: So there was no server window to race and no retry was spent - each mode was one clean start, and "time inside the window" is not a meaningful

**Expected:** {"ids":["proof-1"],"result":"accepted","remaining":1,"http":200}   # 13:05:04Z, from Layer 1 (backup)
{"ids":["proof-2"],"result":"CORRECT","remaining":null,"http":200} # 13:05:42Z, from the agent (callback)

### analysis: 7. Reproduce offline

The targets are gone, so there is nothing to re-exploit; "reproduce" here means re-reading the saved request logs and confirming the recipe. Never run tools/run.py (even --offline) against the saved attempt in place - it rewrites files inside the attempt folder. Copy it first and work on the copy. The winning request itself is in notes-agent1.md, notes-helper.md/notes-helper2.md and the reader solvers/web/scratch_d06_cb.py; the Layer 1 hunt logs are web_l1/proof_hunt.jsonl (base), time_trial/web

```bash
cd ~/huntress-ctf
D=challenges/day-06/web-exploitation-day-06-reflect-upon-this
cp -r "$D" /tmp/reflect-replay            # work on the copy only

PY=~/huntress-ctf/.venv/bin/python

# 1. The clue inventory the base hunt recorded (no proof is in it):
$PY -I -  environment, support_note
        break
EOF
```

## Lessons Learned

- The shipped solver has no callback shape. This was the single cause of the base and Time Trial each waiting
- Agent/hand-off latency, not compute, was the cost. The reader runs in two requests per target. The retro
- Masteries can mix classes across targets. Do not assume every target of a web Mastery is the same bug. Here
- Check first next time. On any web target: GET /api/clues and GET /robots.txt. A clues body with

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-21/web-day-06-reflect-upon-this.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/web-day-06-reflect-upon-this.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
