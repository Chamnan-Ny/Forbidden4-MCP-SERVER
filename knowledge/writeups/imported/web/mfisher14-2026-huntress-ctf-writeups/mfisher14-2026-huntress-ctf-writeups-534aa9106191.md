# Permission to Slip — web-exploitation, Day 19 (web track day 02, IDOR)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C26192D8D44E3C08`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/web-day-02-idor.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/web-day-02-idor.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (identical in all three modes; it is the challenge's own text, not an instruction to the solver): Your neighbor's records are none of your business. Pity the object API never got that memo — see if you can slip into somebody else's row. What is delivered. Nothing to download. The start response for a web challenge has no artifacts/downloads/download field at all; instead it carries: targets[] — one or more live sites to attack, e.g. the base's https://106fe61a…2026.huntress.ctf.games/ (a public Cloudflare-fronted subdomain; no VPN). routes[] — a per-attempt opaque path token (e.g. /4f5ca118…/) that the platform issues but that played no role in this solve. deadline: null, run_for_time: false, hall_of_fame_eligible: false — every attempt we were handed was a *regular untimed* attempt (see §5). The questions. One question per target, all of one shape: The base and the Time Trial ask

## Concept

Prompt (identical in all three modes; it is the challenge's own text, not an instruction to the solver): Your neighbor's records are none of your business. Pity the object API never got that memo — see if you can slip into somebody else's row. What is delivered. Nothing to download. The start response for a web challenge has no artifacts/downloads/download field at all; instead it carries: targets[] — one or more live sites to attack, e.g. the base's https://106fe61a…2026.huntress.ctf.games/ (a public Cloudflare-fronted subdomain; no VPN). routes[] — a per-attempt opaque path token (e.g. /4f5ca118…/) that the platform issues but that played no role in this solve. deadline: null, run_for_time: false, hall_of_fame_eligible: false — every attempt we were handed was a *regular untimed* attempt (see §5). The questions. One question per target, all of one shape: The base and the Time Trial ask

## Objective

Played on the first web day, 2026-10-19 (the web lane rolled out on release Day 19, but its challenge ids carry the *web track* day, so this one is web-exploitation-day-02-idor and its folders live under challenges/day-02/). A live-target challenge: no artifact to download, only a URL to attack. CORRECT times are the Game Master's own (result.json → solved_by.at), confirmed against docs/team-solves.md and docs/retro/day-19/review.md §1. There is no docs/retro/day-19/first-bloods.md, so the public scoreboard first-blood times for this challenge were never captured; the review's "Behind the day's first" column is measured against *our own* lanes, not the scoreboard. All three modes were banked

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path, by hand
- 2. The solve path, by hand (command 2)
- 2. The solve path, by hand (command 3)
- 7. Reproduce offline

## Tools

curl, python, file

## Phases

### exploitation: 2. The solve path, by hand

Every step is a plain GET. Set your target once (it is the first entry of targets[] in the saved start.json); the base variant is used below. The targets are decommissioned — these commands are shown for method; replaying is done from the saved response bodies in §8. Step 1 — read the dashboard and its links. GET / returns an HTML app (this variant is branded "Pocket SOC", "Signed in as Morgan"). It shows three case cards, all owned by Morgan — cases 1787, 5389, 8510 — each linking to /briefs/,

```bash
T='https://106fe61a7918fce32c7eeef61450724d4c9bda680472c4db.2026.huntress.ctf.games'
curl -s "$T/"              # the dashboard
curl -s "$T/api/history"   # the activity feed it links to
```

**Expected:** {"current_user": "Morgan",
 "events": [
   {"case_id": 1787,  "owner": "Morgan",    "action": "Analyst opened the case",               "visibility": "workspace"},
   {"case_id": 17089, "owner": "executive", "action": "Case reassigned outside your workspace", "visibility": "reference_only"},
   {"case_id": 5389,  "owner": "Morgan",    "action": "Follow-up note added",                   "visibility": "workspace"}
 ]}

### exploitation: 2. The solve path, by hand (command 2)

Every step is a plain GET. Set your target once (it is the first entry of targets[] in the saved start.json); the base variant is used below. The targets are decommissioned — these commands are shown for method; replaying is done from the saved response bodies in §8. Step 1 — read the dashboard and its links. GET / returns an HTML app (this variant is branded "Pocket SOC", "Signed in as Morgan"). It shows three case cards, all owned by Morgan — cases 1787, 5389, 8510 — each linking to /briefs/,

Documented artifact:
// GET /api/briefs/1787
{"id": 1787, "owner": "Morgan", "title": "Browser extension alert",
 "status": "triage", "note": "Confirm the sender and preserve the headers."}

**Expected:** {"current_user": "Morgan",
 "events": [
   {"case_id": 1787,  "owner": "Morgan",    "action": "Analyst opened the case",               "visibility": "workspace"},
   {"case_id": 17089, "owner": "executive", "action": "Case reassigned outside your workspace", "visibility": "reference_only"},
   {"case_id": 5389,  "owner": "Morgan",    "action": "Follow-up note added",                   "visibility": "workspace"}
 ]}

### exploitation: 2. The solve path, by hand (command 3)

Every step is a plain GET. Set your target once (it is the first entry of targets[] in the saved start.json); the base variant is used below. The targets are decommissioned — these commands are shown for method; replaying is done from the saved response bodies in §8. Step 1 — read the dashboard and its links. GET / returns an HTML app (this variant is branded "Pocket SOC", "Signed in as Morgan"). It shows three case cards, all owned by Morgan — cases 1787, 5389, 8510 — each linking to /briefs/,

```bash
curl -s "$T/api/briefs/17089"
```

**Expected:** {"current_user": "Morgan",
 "events": [
   {"case_id": 1787,  "owner": "Morgan",    "action": "Analyst opened the case",               "visibility": "workspace"},
   {"case_id": 17089, "owner": "executive", "action": "Case reassigned outside your workspace", "visibility": "reference_only"},
   {"case_id": 5389,  "owner": "Morgan",    "action": "Follow-up note added",                   "visibility": "workspace"}
 ]}

### analysis: 7. Reproduce offline

The live targets are gone (they answer 410 {"state":"completed"}), so there is nothing to attack and proof_hunt.py cannot be re-run against them. Reproduce from the saved response bodies instead. The evidence lives in (absolute paths): Decode the saved base chain (landing → feed → own brief → foreign brief), with the proof masked: That prints the / → /api/history → /api/briefs/1787 → /api/briefs/17089 sequence and shows the foreign id leaking in the feed and the proof landing in the restricted b

Documented artifact:
~/huntress-ctf/challenges/day-02/web-exploitation-day-02-idor/
  start.json  weblog_000.json … weblog_003.json  answers.hand.json  verdicts.jsonl  result.json  notes.md
  time_trial/  (start.json, live_start.json, start.teammate.json, weblog_000..003.json, answers.hand.json, …)
  mastery/     (start.json, live_start.json, start.teammate.json, weblog_000..004.json, answers.hand.json, …)

**Expected:** shows the foreign id leaking in the feed and the proof landing in the restricted brief's note.

### analysis: 7. Reproduce offline (command 2)

The live targets are gone (they answer 410 {"state":"completed"}), so there is nothing to attack and proof_hunt.py cannot be re-run against them. Reproduce from the saved response bodies instead. The evidence lives in (absolute paths): Decode the saved base chain (landing → feed → own brief → foreign brief), with the proof masked: That prints the / → /api/history → /api/briefs/1787 → /api/briefs/17089 sequence and shows the foreign id leaking in the feed and the proof landing in the restricted b

```bash
cd ~/huntress-ctf
.venv/bin/python -I -  {r['status']}")
        if "/api/" in r["url"] and r.get("body"):
            t = base64.b64decode(r["body"]).decode("utf-8", "replace")
            print("   ", re.sub(r"proof_[0-9a-f]{32}", "proof_", t))
PY
```

**Expected:** shows the foreign id leaking in the feed and the proof landing in the restricted brief's note.

## Lessons Learned

- The web lane was the day's whole loss. The LIVE TARGET web-exploitation alert fired at
- A lone teammate_attempt on a web regular start was a false sign. tools/run.py --start-only
- Don't reuse the base's route name. The Time Trial's GET /api/history 404'd; the feed had moved
- A family name is not the vulnerability. The "IDOR" Mastery's Target 1 was backup exposure, not
- Check first next time: read start.json (targets[], the prompt); GET / and harvest its

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/web-day-02-idor.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/web-day-02-idor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
