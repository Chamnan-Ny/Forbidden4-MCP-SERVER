# Double Spent (played on Day 27, Web Exploitation)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B2AD0936301D2C8`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-27/web-day-21-double-spent.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/web-day-21-double-spent.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, from start.json: One credit, two purchases. The ledger can't count what it can't see coming — race it and spend the same credit twice. Nothing is downloaded. The start response returns targets[], a list of live sites, one per question. The base and the Time Trial each had one target (Target 1). The Mastery had four (Target 1 to Target 4). Each target was its own hostname under *.2026.huntress.ctf.games. Those hostnames belonged to our attempts and are gone now. The question is the same in every mode, once per target: In the Mastery, each question also carries a set number (1 to 4), and question N names Target N as its artifact. Every answer is a proof_ string followed by 32 hex characters, different for each target. None appears here.

## Concept

The prompt, from start.json: One credit, two purchases. The ledger can't count what it can't see coming — race it and spend the same credit twice. Nothing is downloaded. The start response returns targets[], a list of live sites, one per question. The base and the Time Trial each had one target (Target 1). The Mastery had four (Target 1 to Target 4). Each target was its own hostname under *.2026.huntress.ctf.games. Those hostnames belonged to our attempts and are gone now. The question is the same in every mode, once per target: In the Mastery, each question also carries a set number (1 to 4), and question N names Target N as its artifact. Every answer is a proof_ string followed by 32 hex characters, different for each target. None appears here.

## Objective

Reproduce the documented solution for Double Spent (played on Day 27, Web Exploitation) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 8. Reproduce offline

## Tools

python, file, git

## Phases

### exploitation: 3. The solve path by hand

Every request and response below is from notes-agent1.md, notes-helper.md and Layer 1's saved request log (web_l1/proof_hunt-proof-1.json, which holds all 49 of the hunt's requests with their bodies). The route names are specific to our base variant; the timed variants had others (section 5). 1. Read the clue document. GET /api/clues answered 200 with {"framework":"Rails","feature_route":"/execute-bdb3f6","secondary_route":"/audit-ad790f","current_role":"analyst"}. The framework comes from the t

```bash
cd ~/huntress-ctf
.venv/bin/python -I -c "
import json,base64,re,urllib.parse
for m in ['','time_trial/','mastery/']:
    f='challenges/day-21/web-exploitation-day-21-double-spent/'+m+'web_l1/proof_hunt-proof-'+('4' if m=='mastery/' else '1')+'.json'
    seen=set()
    for r in json.load(open(f)):
        u=urllib.parse.urlsplit(r['url'])
        if u.query or u.path in seen or r['status']==404: continue
        seen.add(u.path)
        b=base64.b64decode(r['body']).decode('utf-8','replace') if r['body'] else ''
        if b.startswith('{'): print(m or 'base/', r['method'], u.path, r['status'], re.sub(r'proof_[0-9a-f]{32}','proof_',b)[:140])
"
```

### analysis: 8. Reproduce offline

The targets are gone, and the exploit cannot be replayed: it needs a live target with an unspent credit. What can be replayed is the evidence. The command in section 3 shows the target's answers. The three commands below show Layer 1's steps, every judged submission and every hunt's outcome. They print no proof and contact nothing, and all of them were run for this write-up.

```bash
cd ~/huntress-ctf
# Layer 1's steps for all three modes
.venv/bin/python -I -c "
import json
for l in open('challenges/_logs/web-layer1.jsonl'):
    r=json.loads(l)
    if (r.get('challenge') or '').startswith('web-exploitation-day-21-double-spent'):
        print(r['at'][11:19], r['mode'], r['step'], r['seconds'])"

# Every judged submission, values left out
.venv/bin/python -I -c "
import json,datetime
for m in ['','time_trial/','mastery/']:
    for l in open('challenges/day-21/web-exploitation-day-21-double-spent/'+m+'verdicts.jsonl'):
        r=json.loads(l); print(m or 'base/', datetime.datetime.fromtimestamp(r['at']).strftime('%H:%M:%S.%f')[:12], r['ids'], r['result'])"

# Each proof_hunt run: shape found, requests, seconds, why it stopped, probes refused
.venv/bin/python -I -c "
import json
for m in ['','time_trial/','mastery/']:
    for l in open('challenges/day-21/web-exploitation-day-21-double-spent/'+m+'web_l1/proof_hunt.jsonl'):
        r=json.loads(l); print(m or 'base/', r['answer_id'], r['shape'], r['requests'], r['seconds'], r['stopped'], r['where'], len(r.get('refused') or []))"
```

**Expected:** shows the target's answers.

## Lessons Learned

- The automatic hunt cannot reach this class, and should not try. Layer 1 spent 7.7 s on the base and
- The helper stalled. The helper was launched at 09:01:02 and stopped by a model refusal. It sent
- Where the time went. Team D's first solves (09:00:21, 09:00:40, 09:00:53) were 1m25s to 2m27s ahead of
- 17.2 s was the start itself. That is longer than the Time Trial's 5.7 s and the Mastery's 9.4 s, and
- 7.7 s was the hunt.
- About 78 s was the agent, 44 s of it between reading the 403 and the successful race.
- The routes were already on disk. Layer 1 had read /api/clues and both routes by 09:00:23.9 (the
- What to check first next time. On a web target, read /api/clues and GET each named route. A 403 or 409

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-27/web-day-21-double-spent.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/web-day-21-double-spent.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
