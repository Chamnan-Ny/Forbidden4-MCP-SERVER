# Fetch Quest — Web Exploitation (lane folder day-15, played 2026-10-24)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A00FFCF4E0C34316`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-24/web-day-15-fetch-quest.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/web-day-15-fetch-quest.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (identical in all three modes): The server will fetch anything you point it at — including places you can't reach yourself. Send it on a quest to the internal service and collect what it brings back. Delivered. Nothing to download. The start response carries targets[], each a one-off HTTPS host (https://.2026.huntress.ctf.games/) fronted by Cloudflare. The base and the Time Trial each have one target; the Mastery has four. An untimed target idles out after 30 minutes; a fresh start gives a new one. Questions. Every question is the same shape — one per target: id proof-N ("Recover the proof from Target N"), artifact = "Target N". answer_format.kind = exact_text, syntax "Submit the exact proof recovered from this target", normalization: trim. The answer is a token of the form proof_ followed by 32 lowercase hex characters, read verbatim from the target's response. (The concrete valu

## Concept

Prompt (identical in all three modes): The server will fetch anything you point it at — including places you can't reach yourself. Send it on a quest to the internal service and collect what it brings back. Delivered. Nothing to download. The start response carries targets[], each a one-off HTTPS host (https://.2026.huntress.ctf.games/) fronted by Cloudflare. The base and the Time Trial each have one target; the Mastery has four. An untimed target idles out after 30 minutes; a fresh start gives a new one. Questions. Every question is the same shape — one per target: id proof-N ("Recover the proof from Target N"), artifact = "Target N". answer_format.kind = exact_text, syntax "Submit the exact proof recovered from this target", normalization: trim. The answer is a token of the form proof_ followed by 32 lowercase hex characters, read verbatim from the target's response. (The concrete valu

## Objective

Reproduce the documented solution for Fetch Quest — Web Exploitation (lane folder day-15, played 2026-10-24) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand (the SSRF target)
- 2. The solve path by hand (the SSRF target) (command 2)
- 2. The solve path by hand (the SSRF target) (command 3)
- 8. Reproduce offline

## Tools

curl, python, strings, file

## Phases

### exploitation: 2. The solve path by hand (the SSRF target)

Everything is a GET. The app is an ASP.NET Core Minimal API that returns JSON error envelopes ({"error":"..."}), which makes each wrong turn self-labelling. Step 1 — read the clue endpoint. The landing page is cosmetic; the useful map is at /api/clues: Two per-variant route names fall out (the - suffixes are variant-specific): a feature route — the fetcher (/action-, also seen as /inspect-); a secondary route — the thing you want but can't reach (/account-, also /internal-). Step 2 — characteris

```bash
curl -s https:///api/clues
# {"framework":"ASP.NET Core Minimal API",
#  "feature_route":"/action-66cfe3","secondary_route":"/account-e149c9",
#  "current_role":"analyst"}
```

**Expected:** returns JSON error envelopes ({"error":".

### exploitation: 2. The solve path by hand (the SSRF target) (command 2)

Everything is a GET. The app is an ASP.NET Core Minimal API that returns JSON error envelopes ({"error":"..."}), which makes each wrong turn self-labelling. Step 1 — read the clue endpoint. The landing page is cosmetic; the useful map is at /api/clues: Two per-variant route names fall out (the - suffixes are variant-specific): a feature route — the fetcher (/action-, also seen as /inspect-); a secondary route — the thing you want but can't reach (/account-, also /internal-). Step 2 — characteris

```bash
curl -s "https:///action-66cfe3"    # -> 400 {"error":"absolute_url_required"}
curl -s "https:///account-e149c9"    # -> 403 {"error":"internal_only"}
```

**Expected:** returns JSON error envelopes ({"error":".

### exploitation: 2. The solve path by hand (the SSRF target) (command 3)

Everything is a GET. The app is an ASP.NET Core Minimal API that returns JSON error envelopes ({"error":"..."}), which makes each wrong turn self-labelling. Step 1 — read the clue endpoint. The landing page is cosmetic; the useful map is at /api/clues: Two per-variant route names fall out (the - suffixes are variant-specific): a feature route — the fetcher (/action-, also seen as /inspect-); a secondary route — the thing you want but can't reach (/account-, also /internal-). Step 2 — characteris

```bash
curl -s "https:///action-66cfe3?url=http://127.0.0.1/"
# -> 502 {"error":"fetch_failed"}     <-- the error CHANGED: ?url= is the param
```

**Expected:** returns JSON error envelopes ({"error":".

### analysis: 8. Reproduce offline

The live targets are gone (410 completed), so this replays from the saved request logs, which already hold every request and the decoded responses. Never run tools/run.py (even --offline) against a saved attempt — it rewrites files inside the folder. Work on a copy. See the clue map and the exact winning request shape, decoded from the base log (bodies in the log are base64): This shows the clue JSON (feature/secondary routes) and that the shipped solver's ?url= only ever hit the secondary (403)

```bash
cd ~/huntress-ctf
PY=~/huntress-ctf/.venv/bin/python
SRC=challenges/day-15/web-exploitation-day-15-fetch-quest
cp -R "$SRC" /tmp/fetch-quest-replay          # work on the copy only
cd /tmp/fetch-quest-replay
```

**Expected:** shows the clue JSON (feature/secondary routes) and that the shipped solver's ?url= only ever hit the secondary (403) route — the §3 root cause, straight from the bytes.

### analysis: 8. Reproduce offline (command 2)

The live targets are gone (410 completed), so this replays from the saved request logs, which already hold every request and the decoded responses. Never run tools/run.py (even --offline) against a saved attempt — it rewrites files inside the folder. Work on a copy. See the clue map and the exact winning request shape, decoded from the base log (bodies in the log are base64): This shows the clue JSON (feature/secondary routes) and that the shipped solver's ?url= only ever hit the secondary (403)

```bash
$PY -I - ", body[:80])   # the 403 route proof_hunt tried
EOF
```

**Expected:** shows the clue JSON (feature/secondary routes) and that the shipped solver's ?url= only ever hit the secondary (403) route — the §3 root cause, straight from the bytes.

### analysis: 8. Reproduce offline (command 3)

The live targets are gone (410 completed), so this replays from the saved request logs, which already hold every request and the decoded responses. Never run tools/run.py (even --offline) against a saved attempt — it rewrites files inside the folder. Work on a copy. See the clue map and the exact winning request shape, decoded from the base log (bodies in the log are base64): This shows the clue JSON (feature/secondary routes) and that the shipped solver's ?url= only ever hit the secondary (403)

```bash
# the opener/agent timeline for this challenge
grep fetch-quest challenges/_logs/web-layer1.jsonl   # (run from the repo root, not the copy)

# what was submitted and the judge's reply, per mode
cat verdicts.jsonl time_trial/verdicts.jsonl mastery/verdicts.jsonl

# the Mastery class breakdown (shape + winning path per target)
cat mastery/web_l1/proof_hunt.jsonl
```

**Expected:** shows the clue JSON (feature/secondary routes) and that the shipped solver's ?url= only ever hit the secondary (403) route — the §3 root cause, straight from the bytes.

## Lessons Learned

- The shipped solver's ?url= landed on the 403 route, not the fetcher. The
- No internal-port enumeration. Even with the right route+param, the fixed
- Mastery is heterogeneous. Don't assume a Mastery bundle is N copies of the
- Targets are short-lived. After the solve they return 410

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-24/web-day-15-fetch-quest.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/web-day-15-fetch-quest.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
