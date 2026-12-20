# Queue the Confusion: Day 30, Web Exploitation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-937FD19BC33E125A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-30/web-day-29-queue-the-confusion.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/web-day-29-queue-the-confusion.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, the same in every mode: Your job went into the queue with your name on it. Loosen the binding and watch somebody else's outcome come out wearing your stamp. There is nothing to download. A web start returns targets[], a list of live sites, one per question. For our attempts they were hosts of the form https://.2026.huntress.ctf.games/. The base and the Time Trial each had one target. The Mastery had six. Those targets no longer exist. All the questions have the same form: proof-N: "Recover the proof from Target N." Kind exact_text, syntax "Submit the exact proof recovered from this target.", normalization trim. The base and the Time Trial ask only proof-1. The Mastery asks proof-1 to proof-6. Each Mastery question carries "set": N and points at Target N. The two timed modes came back as regular attempts. Both start responses say "run_for_time": false, "hall_of_fame_eligible":

## Concept

The prompt, the same in every mode: Your job went into the queue with your name on it. Loosen the binding and watch somebody else's outcome come out wearing your stamp. There is nothing to download. A web start returns targets[], a list of live sites, one per question. For our attempts they were hosts of the form https://.2026.huntress.ctf.games/. The base and the Time Trial each had one target. The Mastery had six. Those targets no longer exist. All the questions have the same form: proof-N: "Recover the proof from Target N." Kind exact_text, syntax "Submit the exact proof recovered from this target.", normalization trim. The base and the Time Trial ask only proof-1. The Mastery asks proof-1 to proof-6. Each Mastery question carries "set": N and points at Target N. The two timed modes came back as regular attempts. Both start responses say "run_for_time": false, "hall_of_fame_eligible":

## Objective

Reproduce the documented solution for Queue the Confusion: Day 30, Web Exploitation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 8. Reproduce offline
- 8. Reproduce offline (command 2)

## Tools

python, strings, file, git

## Phases

### analysis: 8. Reproduce offline

The targets are gone, so nothing can be replayed against them. What can be reproduced from disk, on a copy of the folder, without contacting anything: Command 4 shows the base and Time Trial at no proof after 54 and 33 requests, Mastery sets 1 to 4 answered at wave3 with the shapes backup, idor, sqli and lfi, set 5 at baseline proof decoy only with one plain proof, and set 6 at no proof. Command 3 prints the same hint lines Layer 1 wrote into the handoff, for the base, the Time Trial and Mastery

```bash
mkdir -p /tmp/qtc
cp -R ~/huntress-ctf/challenges/day-29/web-exploitation-day-29-queue-the-confusion /tmp/qtc/
cd /tmp/qtc/web-exploitation-day-29-queue-the-confusion

# 1. The request chain the agent sent on the base, with the proof masked
cut -c1-300 notes-agent1.md | grep -v "GET / " | sed -E 's/proof_[0-9a-f]{32}/proof_/g'

# 2. The verdicts of all three modes
~/huntress-ctf/.venv/bin/python -I -c "
import json
for p in ('verdicts.jsonl','time_trial/verdicts.jsonl','mastery/verdicts.jsonl'):
    for l in open(p):
        d=json.loads(l); print(p, d['ids'], d['result'], d['remaining'])
"

# 4. proof_hunt's outcome per id: requests, seconds, stop reason, wave, shape, number of plain (decoy) proofs
~/huntress-ctf/.venv/bin/python -I -c "
import json
for p in ('web_l1/proof_hunt.jsonl','time_trial/web_l1/proof_hunt.jsonl','mastery/web_l1/proof_hunt.jsonl'):
    for l in open(p):
        d=json.loads(l)
        print(p.split('/')[0], d['answer_id'], d['requests'], d['seconds'], d['stopped'], d['where'], d['shape'],
              len(d['plain_proofs']))
"
```

**Expected:** shows the base and Time Trial at no proof after 54 and 33 requests, Mastery sets 1 to 4 answered at wave3 with the shapes backup, idor, sqli and lfi, set 5 at baseline proof decoy only with one plain proof, and set 6 at no proof.

### analysis: 8. Reproduce offline (command 2)

The targets are gone, so nothing can be replayed against them. What can be reproduced from disk, on a copy of the folder, without contacting anything: Command 4 shows the base and Time Trial at no proof after 54 and 33 requests, Mastery sets 1 to 4 answered at wave3 with the shapes backup, idor, sqli and lfi, set 5 at baseline proof decoy only with one plain proof, and set 6 at no proof. Command 3 prints the same hint lines Layer 1 wrote into the handoff, for the base, the Time Trial and Mastery

```bash
# 3. proof_hunt's class hint, recomputed from the saved request logs (no request is sent; about 0.2 s)
cd ~/huntress-ctf
.venv/bin/python -c "
import json, sys
sys.path.insert(0, 'solvers/web')
import proof_hunt
d = '/tmp/qtc/web-exploitation-day-29-queue-the-confusion/'
for p in ('web_l1/proof_hunt-proof-1.json', 'time_trial/web_l1/proof_hunt-proof-1.json',
          'mastery/web_l1/proof_hunt-proof-6.json', 'mastery/web_l1/proof_hunt-proof-5.json'):
    print(p, '->', (proof_hunt.class_hint(json.load(open(d + p))) or {}).get('line'))
"
```

**Expected:** shows the base and Time Trial at no proof after 54 and 33 requests, Mastery sets 1 to 4 answered at wave3 with the shapes backup, idor, sqli and lfi, set 5 at baseline proof decoy only with one plain proof, and set 6 at no proof.

## Lessons Learned

- Most of the 40 to 60 s gap was agent time. Layer 1 sent the base start at 09:00:03.6 and had the target ready
- No shipped contract for a "choose the owner" POST. proof_hunt spent 54 GET requests on template probes,
- The decoy rule cost Mastery set 5. A clue-named route whose plain GET returns an effect word and a proof
- The helper's script crashed because it treated WebClient results as requests responses. The only
- Check first next time: the handoff's class-hint line and the error bodies. request_fields,

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-30/web-day-29-queue-the-confusion.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/web-day-29-queue-the-confusion.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
