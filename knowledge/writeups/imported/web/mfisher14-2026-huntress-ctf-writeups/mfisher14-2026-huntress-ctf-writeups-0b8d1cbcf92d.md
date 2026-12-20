# Back Up a Minute — Web Exploitation, Web Day 01 (played on event Day 19, 2026-10-19)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D457F048B63A7473`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/web-day-01-backup-exposure.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/web-day-01-backup-exposure.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (identical across all three modes): The deploy left its diary behind. Somewhere out in the open, an old backup is still telling secrets — go find the archive this site forgot to clean up. What is delivered. Nothing to download. Each started attempt returns its live target(s) in the start response's targets[] array, each a { "id": "Target N", "url": "https://.2026.huntress.ctf.games/" }. The Mastery guidance text spells the model out: *"Web Exploitation has no downloadable artifact: each started attempt returns its live target sites in targets[] (open each url); a team has one live Web target at a time, and a start reports preparing, with no deadline yet, until its target is ready."* The questions. One question per target, all the same shape: id proof-N (proof-1, and in Mastery also proof-2), artifact Target N. question "Recover the proof from Target N." answer_format { "kind": "ex

## Concept

Prompt (identical across all three modes): The deploy left its diary behind. Somewhere out in the open, an old backup is still telling secrets — go find the archive this site forgot to clean up. What is delivered. Nothing to download. Each started attempt returns its live target(s) in the start response's targets[] array, each a { "id": "Target N", "url": "https://.2026.huntress.ctf.games/" }. The Mastery guidance text spells the model out: *"Web Exploitation has no downloadable artifact: each started attempt returns its live target sites in targets[] (open each url); a team has one live Web target at a time, and a start reports preparing, with no deadline yet, until its target is ready."* The questions. One question per target, all the same shape: id proof-N (proof-1, and in Mastery also proof-2), artifact Target N. question "Recover the proof from Target N." answer_format { "kind": "ex

## Objective

Reproduce the documented solution for Back Up a Minute — Web Exploitation, Web Day 01 (played on event Day 19, 2026-10-19) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 4. Time Trial and Mastery

## Tools

curl, python, strings, file

## Phases

### exploitation: 2. The solve path by hand

The target is a tiny "Status Sprout" status page served, per its own footer, by "a tiny native Node.js HTTP server." The exposure chain is four hops; a person can walk it entirely with curl. Hop 1 — read the landing page and its hint. GET / returns a small HTML status page. Near the bottom is an HTML comment that is the same on every variant: "Crawler policy" is the nudge toward robots.txt. Hop 2 — read robots.txt for the "hidden" directory. The crawler policy disallows exactly one path, a rando

Documented artifact:

**Expected:** returns a small HTML status page.

### exploitation: 2. The solve path by hand (command 2)

The target is a tiny "Status Sprout" status page served, per its own footer, by "a tiny native Node.js HTTP server." The exposure chain is four hops; a person can walk it entirely with curl. Hop 1 — read the landing page and its hint. GET / returns a small HTML status page. Near the bottom is an HTML comment that is the same on every variant: "Crawler policy" is the nudge toward robots.txt. Hop 2 — read robots.txt for the "hidden" directory. The crawler policy disallows exactly one path, a rando

```bash
curl -s https:/// | grep -o ']*-->'
```

**Expected:** returns a small HTML status page.

### exploitation: 2. The solve path by hand (command 3)

The target is a tiny "Status Sprout" status page served, per its own footer, by "a tiny native Node.js HTTP server." The exposure chain is four hops; a person can walk it entirely with curl. Hop 1 — read the landing page and its hint. GET / returns a small HTML status page. Near the bottom is an HTML comment that is the same on every variant: "Crawler policy" is the nudge toward robots.txt. Hop 2 — read robots.txt for the "hidden" directory. The crawler policy disallows exactly one path, a rando

```bash
curl -s https:///robots.txt
# User-agent: *
# Disallow: /snapshots-e181b/      (variant-specific name)
```

**Expected:** returns a small HTML status page.

### analysis: 4. Time Trial and Mastery

What changes between variants. Everything that is cosmetic or path-level is randomized per variant, while the structure is fixed: Fixed across variants: the prompt, the HTML comment hinting at the crawler policy, the single Disallow line, the open directory index, the decoy release-notes.txt, and the .json.bak whose support_note is the proof. The .bak body always has the shape {"environment": "production", "support_note": "proof_…"}. Because nothing about the *method* changes, the hand walk (and

**Expected:** X-CTF-Time-Trial-Deadline-Ms: 45000
X-CTF-Time-Trial-Remaining-Ms: 38443

### analysis: 7. Reproduce offline

The live targets are gone, so you cannot re-fetch. But the exact response bodies are saved under web_fetch/ and the whole chain can be re-walked from them. Do not run tools/run.py (even with offline) in place against a saved attempt — it rewrites files inside the attempt folder. Copy first, then work on the copy. The same steps work on the Time Trial copy under time_trial/web_fetch/ (different directory and filename — archives-c66f0/site-config-be0fed.json.bak). The Mastery folder saved no page

```bash
cd ~/huntress-ctf
VENV=.venv/bin/python
SRC=challenges/day-01/web-exploitation-day-01-backup-exposure

# 1. Work on a copy, never the saved attempt
cp -R "$SRC" /tmp/backup-exposure-replay
cd /tmp/backup-exposure-replay

# 2. The landing-page hint, the robots.txt signpost, and the open index
grep -o ']*-->' web_fetch/root
cat web_fetch/robots.txt
grep -o 'href="[^"]*"' web_fetch/snapshots-e181b

# 3. The backup file that carries the proof (its support_note field)
cat web_fetch/snapshots-e181b_environment-copy-edb7fe.json.bak

# 4. Reconstruct from the raw request log (bodies are stored base64-encoded in
#    log.json). NOTE: the base log.json holds only the two files fetched from
#    inside the archive directory — the .json.bak payoff and the release-notes
#    decoy — not the recon hops (/, robots.txt, the index), which are the
#    separate web_fetch/root, robots.txt and snapshots-e181b files from step 2.
#    This prints the decoded JSON, including support_note = proof_.
~/huntress-ctf/.venv/bin/python -I -c "
import json, base64
log = json.load(open('web_fetch/log.json'))
for e in log:
    print('==', e['url'].rsplit('/',1)[-1], e['status'], e.get('elapsed'), 's')
    print(base64.b64decode(e['body']).decode('utf-8','replace'))
"
```

## Lessons Learned

- The whole loss was operational, not technical. The exposure chain is a few-second walk, but the
- Live-target timed starts don't behave like the other lanes. A plain start on this route returns a
- The player's relayed blocker was this lane, not Warmups. The Day 19 retro (docs/retro/day-19/retro.md)
- What to check first next time: / for a comment, then robots.txt, then any disallowed directory

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/web-day-01-backup-exposure.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/web-day-01-backup-exposure.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
