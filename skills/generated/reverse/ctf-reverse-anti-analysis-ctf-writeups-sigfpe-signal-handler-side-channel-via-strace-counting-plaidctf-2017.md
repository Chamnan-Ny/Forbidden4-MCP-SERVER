---
id: ctf-reverse-anti-analysis-ctf-writeups-sigfpe-signal-handler-side-channel-via-strace-counting-plaidctf-2017
name: CTF Reverse - Anti-Analysis CTF Writeups - SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)
description: Binary uses SIGFPE signal handlers for control flow, making static analysis unreliable. Brute-force by counting SIGFPE signals via strace — correct input characters produce more signals.
category: reverse
triggers: [sigfpe signal handler side-channel via strace counting plaid, dynamic_analysis, reverse_engineering, ctf, reverse, anti-analysis, writeups, sigfpe, signal, handler]
tools: [strace]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-reverse-anti-analysis-ctf-writeups-sigfpe-signal-handle
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Reverse - Anti-Analysis CTF Writeups - SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-anti-analysis-ctf-writeups-sigfpe-signal-handler-side-channel-via-strace-coun-be5de93.json` (`TECH-AB8EA0A6691F2374`)
**Source validation:** `imported`

## When to use

- SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)
- dynamic_analysis
- reverse_engineering

## Steps

### 1. Recognize SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)

Binary uses SIGFPE signal handlers for control flow, making static analysis unreliable. Brute-force by counting SIGFPE signals via strace — correct input characters produce more signals.

### 2. SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)

Apply the documented sigfpe signal handler side-channel via strace counting (plaidctf 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Count SIGFPE signals per input character guess
for c in {a..z} {A..Z} {0..9}; do
    count=$(echo -n "${c}AAAAAAA" | strace -e signal=SIGFPE ./binary 2>&1 | grep -c SIGFPE)
    echo "$c: $count"
done
# Character producing the most SIGFPEs is correct
# Repeat for each position, extending the known prefix
```

## Placeholders to review

`SIGFPE`, `AAAAAAA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
