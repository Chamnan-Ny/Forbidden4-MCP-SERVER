# Framework Roulette — Web Exploitation (web track Day 30, played on the Day 31 release)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89AC974014D0A40E`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-31/web-day-30-framework-roulette.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/web-day-30-framework-roulette.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Web Exploitation has no artifact. Each start returns live target sites in targets[]; you open each URL and recover a proof from it. The question text is always the same shape — *"Recover the proof from Target N"* — and the answer format is: A proof's wire form (every judged web proof in the event so far, and here) is proof_ followed by 32 lowercase hex characters. That is the only thing the shipped reader auto-submits, and it is what the agents' scripts match with ^proof_[0-9a-f]{32}$. The three modes differ only in how many targets you get: Base / Time Trial: one target, answer id proof-1. Mastery: six targets, answer ids proof-1…proof-6, each question carrying a set number 1–6 and an artifact of Target 1…Target 6. Each target is an independent host (six different *.2026.huntress.ctf.games URLs) and, crucially, a different framework/vulnerability combination — that is the whole point of

## Concept

Web Exploitation has no artifact. Each start returns live target sites in targets[]; you open each URL and recover a proof from it. The question text is always the same shape — *"Recover the proof from Target N"* — and the answer format is: A proof's wire form (every judged web proof in the event so far, and here) is proof_ followed by 32 lowercase hex characters. That is the only thing the shipped reader auto-submits, and it is what the agents' scripts match with ^proof_[0-9a-f]{32}$. The three modes differ only in how many targets you get: Base / Time Trial: one target, answer id proof-1. Mastery: six targets, answer ids proof-1…proof-6, each question carrying a set number 1–6 and an artifact of Target 1…Target 6. Each target is an independent host (six different *.2026.huntress.ctf.games URLs) and, crucially, a different framework/vulnerability combination — that is the whole point of

## Objective

Reproduce the documented solution for Framework Roulette — Web Exploitation (web track Day 30, played on the Day 31 release) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- The Blazor trust-boundary bug (base, TT, Mastery T6)
- The Blazor trust-boundary bug (base, TT, Mastery T6) (command 2)
- The Blazor trust-boundary bug (base, TT, Mastery T6) (command 3)

## Tools

curl, python, strings, file

## Phases

### analysis: 1. The task

Web Exploitation has no artifact. Each start returns live target sites in targets[]; you open each URL and recover a proof from it. The question text is always the same shape — *"Recover the proof from Target N"* — and the answer format is: A proof's wire form (every judged web proof in the event so far, and here) is proof_ followed by 32 lowercase hex characters. That is the only thing the shipped reader auto-submits, and it is what the agents' scripts match with ^proof_[0-9a-f]{32}$. The three

**Expected:** kind:        exact_text
syntax:      "Submit the exact proof recovered from this target."
normalization: trim

### analysis: The Blazor trust-boundary bug (base, TT, Mastery T6)

Step 1 — recon. Every Blazor target serves a JSON hint endpoint: feature_route is a random-hex path (variant-specific: /inspect-958dc2 on the base, /process-2159d5 on the Time Trial, /inspect-e76ba1 on Mastery T6). current_role: analyst tells you that you are *not* privileged. Step 2 — hit the feature route cold and read the error *and the Vary header*: Two tells here. The body leaks evaluated_client: {target_ip} — the edge is deciding who you are from a forwarded client address, and it thinks you

```bash
curl -s https:///api/clues
# {"framework":"ASP.NET Core Blazor Server",
#  "feature_route":"/inspect-958dc2","component_route":"/blazor","current_role":"analyst"}
```

### analysis: The Blazor trust-boundary bug (base, TT, Mastery T6) (command 2)

Step 1 — recon. Every Blazor target serves a JSON hint endpoint: feature_route is a random-hex path (variant-specific: /inspect-958dc2 on the base, /process-2159d5 on the Time Trial, /inspect-e76ba1 on Mastery T6). current_role: analyst tells you that you are *not* privileged. Step 2 — hit the feature route cold and read the error *and the Vary header*: Two tells here. The body leaks evaluated_client: {target_ip} — the edge is deciding who you are from a forwarded client address, and it thinks you

```bash
curl -si https:///inspect-958dc2
# HTTP/1.1 403
# Vary: X-Forwarded-For
# {"error":"gateway_context_rejected","evaluated_client":"{target_ip}"}
```

### analysis: The Blazor trust-boundary bug (base, TT, Mastery T6) (command 3)

Step 1 — recon. Every Blazor target serves a JSON hint endpoint: feature_route is a random-hex path (variant-specific: /inspect-958dc2 on the base, /process-2159d5 on the Time Trial, /inspect-e76ba1 on Mastery T6). current_role: analyst tells you that you are *not* privileged. Step 2 — hit the feature route cold and read the error *and the Vary header*: Two tells here. The body leaks evaluated_client: {target_ip} — the edge is deciding who you are from a forwarded client address, and it thinks you

```bash
curl -si https:///inspect-958dc2 -H 'X-Forwarded-For: 127.0.0.1'
# HTTP/1.1 403
# Vary: x-arena-aed56f
# {"error":"topology_proof_rejected","policy":"staff_only"}
```

### analysis: 7. Reproduce offline

The live targets were decommissioned when the day ended — do not try to contact them. Everything below reads the saved evidence only. First work on a copy so no tool rewrites the saved attempt: Confirm the Blazor recipe and the proof source from the base request log (the agent's notes file records every request/response in order): Show the six Mastery faces and each winning request (request logs store bodies base64-encoded; this masks the proof values): To re-run the agent's generic Blazor reade

```bash
cd ~/huntress-ctf
BASE=challenges/day-30/web-exploitation-day-30-framework-roulette
cp -R "$BASE" /tmp/roulette && cd /tmp/roulette
```

**Expected:** returns None), which is the correct, safe behaviour: The banked answers and the judge's verdicts are in answers-agent1.

### analysis: 7. Reproduce offline (command 2)

The live targets were decommissioned when the day ended — do not try to contact them. Everything below reads the saved evidence only. First work on a copy so no tool rewrites the saved attempt: Confirm the Blazor recipe and the proof source from the base request log (the agent's notes file records every request/response in order): Show the six Mastery faces and each winning request (request logs store bodies base64-encoded; this masks the proof values): To re-run the agent's generic Blazor reade

```bash
# the 200 that returned the proof: XFF 127.0.0.1 + the Vary-named x-arena header = administrator
grep -n "x-arena-aed56f': 'administrator'" notes-agent1.md
# the rejected role values that preceded it
grep -oE "x-arena-aed56f': '[^']+'" notes-agent1.md | sort -u
# what Layer 1's shipped reader did (proof:false, shape:null, "no proof")
python3 -c "import json;[print(json.loads(l)['stopped']) for l in open('web_l1/proof_hunt.jsonl')]"
```

**Expected:** returns None), which is the correct, safe behaviour: The banked answers and the judge's verdicts are in answers-agent1.

### analysis: 7. Reproduce offline (command 3)

The live targets were decommissioned when the day ended — do not try to contact them. Everything below reads the saved evidence only. First work on a copy so no tool rewrites the saved attempt: Confirm the Blazor recipe and the proof source from the base request log (the agent's notes file records every request/response in order): Show the six Mastery faces and each winning request (request logs store bodies base64-encoded; this masks the proof values): To re-run the agent's generic Blazor reade

```bash
cd /tmp/roulette/mastery/web_l1
~/huntress-ctf/.venv/bin/python - ', s or '')
PROOF = re.compile(r'proof_[0-9a-f]{32}')   # not the substring in "topology_proof_rejected"
for n in range(1,7):
    reqs = json.load(open(f'proof_hunt-proof-{n}.json'))
    win = next((r for r in reqs if PROOF.search(dec(r.get('body')))), None)
    shape = json.loads(open('proof_hunt.jsonl').readlines()[n-1])['shape']
    if win:
        path = win['url'].split('.games/')[-1]
        print(f'proof-{n:>1} shape={shape!s:7} {win["method"]} /{path}')
        print('   ', mask(dec(win['body']))[:120])
    else:
        print(f'proof-{n} shape={shape} -> solved by agent (see ../notes-agent1.md)')
PY
```

**Expected:** returns None), which is the correct, safe behaviour: The banked answers and the judge's verdicts are in answers-agent1.

## Lessons Learned

- The shipped reader cannot do this bug. proof_hunt.py burned its full 77-request budget on the Blazor
- The role value cost a couple of round-trips. With the loopback IP in place the agent tried staff, then
- Don't be thrown by the unfamiliar stack. The name "Blazor Server" / random hex routes are noise; the bug
- The roulette's variety is real. In the Mastery, five of six faces were the classic early web-track bugs

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-31/web-day-30-framework-roulette.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/web-day-30-framework-roulette.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
