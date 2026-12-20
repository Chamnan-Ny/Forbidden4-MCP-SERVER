# Administratively Speaking: Day 20 (web track day 05), Web Exploitation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B1A2F85A7BCE31A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-20/web-day-05-administratively-speaking.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/web-day-05-administratively-speaking.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt (identical on all three modes): There's a staff-only door with no lock on it — just a sign. Walk through like you own the place and prove the bouncer never existed. That is a plain-language description of a broken-access-control bug: a route that *looks* restricted (a sign on the door) but enforces nothing (no lock, no bouncer). "Prove the bouncer never existed" means: reach the privileged resource with no credential at all and read the proof it hands back. There is no artifact to download. Each started attempt returns its live target(s) in targets[], each a https://.2026.huntress.ctf.games/ host. The questions are all the same shape, one per target: Base and Time Trial: one question, answer id proof-1, artifact "Target 1": "Recover the proof from Target 1."* Mastery: two questions, proof-1 (set 1, "Target 1") and proof-2 (set 2, "Target 2"), one per target host. The two Maste

## Concept

The prompt (identical on all three modes): There's a staff-only door with no lock on it — just a sign. Walk through like you own the place and prove the bouncer never existed. That is a plain-language description of a broken-access-control bug: a route that *looks* restricted (a sign on the door) but enforces nothing (no lock, no bouncer). "Prove the bouncer never existed" means: reach the privileged resource with no credential at all and read the proof it hands back. There is no artifact to download. Each started attempt returns its live target(s) in targets[], each a https://.2026.huntress.ctf.games/ host. The questions are all the same shape, one per target: Base and Time Trial: one question, answer id proof-1, artifact "Target 1": "Recover the proof from Target 1."* Mastery: two questions, proof-1 (set 1, "Target 1") and proof-2 (set 2, "Target 2"), one per target host. The two Maste

## Objective

Reproduce the documented solution for Administratively Speaking: Day 20 (web track day 05), Web Exploitation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

curl, python, strings, file

## Phases

### exploitation: 3. The solve path by hand

The whole challenge is: find the hidden "staff" route, then request it with no authentication. The site publishes the route itself through a small JSON "clue" inventory. Step 1 — look at the front door and the clue inventory. Fetch the landing page and the JSON endpoint the track uses as a route inventory: /api/clues returns JSON. Somewhere in it is a string value that is a same-host path — the challenge's feature_route. On this track the feature route looks like /dispatch- or /process-: an ungu

```bash
TARGET="https://.2026.huntress.ctf.games"   # from start.json targets[].url
curl -s "$TARGET/"
curl -s "$TARGET/api/clues"
```

**Expected:** returns JSON.

### exploitation: 3. The solve path by hand (command 2)

The whole challenge is: find the hidden "staff" route, then request it with no authentication. The site publishes the route itself through a small JSON "clue" inventory. Step 1 — look at the front door and the clue inventory. Fetch the landing page and the JSON endpoint the track uses as a route inventory: /api/clues returns JSON. Somewhere in it is a string value that is a same-host path — the challenge's feature_route. On this track the feature route looks like /dispatch- or /process-: an ungu

```bash
curl -s "$TARGET/dispatch-"      # the exact path comes from /api/clues on your variant
```

**Expected:** returns JSON.

### exploitation: 3. The solve path by hand (command 3)

The whole challenge is: find the hidden "staff" route, then request it with no authentication. The site publishes the route itself through a small JSON "clue" inventory. Step 1 — look at the front door and the clue inventory. Fetch the landing page and the JSON endpoint the track uses as a route inventory: /api/clues returns JSON. Somewhere in it is a string value that is a same-host path — the challenge's feature_route. On this track the feature route looks like /dispatch- or /process-: an ungu

```bash
curl -s "$TARGET/dispatch-" | grep -oE 'proof_[0-9a-f]{32}' | head -1
```

**Expected:** returns JSON.

### analysis: 8. Reproduce offline

The target hosts are gone and no HTTP response bodies were saved, so the solve cannot be replayed end to end. What can be reproduced is the inspection of the saved attempt and the exact request shape a live replay would use. Work on a copy so no tool rewrites the saved attempt: The request shape the solver uses against a live target (do NOT run against anything but a legitimate, in-scope live instance — the Day 20 hosts no longer exist): Against a live target the same thing runs through the ship

```bash
cd ~/huntress-ctf
BASE=challenges/day-05/web-exploitation-day-05-administratively-speaking
cp -R "$BASE" /tmp/admin-speak
cd /tmp/admin-speak

# the task, the live target URLs, and the questions, from the saved start
.venv/bin/python -I -c 'import json;d=json.load(open("start.json"));\
print(d["prompt"]);\
print([(q["id"],q["answer_format"]["kind"]) for q in d["questions"]]);\
print([t["url"] for t in d["targets"]])'

# what we submitted and how the judge answered (proof values redacted on sight)
cat answers.hand.json
cat verdicts.jsonl
cat result.json
```

### analysis: 8. Reproduce offline (command 2)

The target hosts are gone and no HTTP response bodies were saved, so the solve cannot be replayed end to end. What can be reproduced is the inspection of the saved attempt and the exact request shape a live replay would use. Work on a copy so no tool rewrites the saved attempt: The request shape the solver uses against a live target (do NOT run against anything but a legitimate, in-scope live instance — the Day 20 hosts no longer exist): Against a live target the same thing runs through the ship

```bash
# 1. read the route inventory
curl -s "$TARGET/api/clues"
# 2. GET the same-host path it names (the feature route), e.g. /dispatch-
curl -s "$TARGET/" | grep -oE 'proof_[0-9a-f]{32}'
```

### analysis: 8. Reproduce offline (command 3)

The target hosts are gone and no HTTP response bodies were saved, so the solve cannot be replayed end to end. What can be reproduced is the inspection of the saved attempt and the exact request shape a live replay would use. Work on a copy so no tool rewrites the saved attempt: The request shape the solver uses against a live target (do NOT run against anything but a legitimate, in-scope live instance — the Day 20 hosts no longer exist): Against a live target the same thing runs through the ship

```bash
~/huntress-ctf/.venv/bin/python \
  solvers/web/proof_hunt.py web-exploitation-day-05-administratively-speaking \
  --target proof-1=https:///
# then bank by hand:  tools/verify.py  --answers FILE
```

## Lessons Learned

- The shipped web reader was missing. The single biggest fact is that solvers/web/proof_hunt.py did not
- The lane ran serially and started late. Web Layer 1 was spawned only after every standard lane's handoff
- Check /api/clues first. The fastest route to the answer on this shape is to read the clue inventory

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-20/web-day-05-administratively-speaking.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/web-day-05-administratively-speaking.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
