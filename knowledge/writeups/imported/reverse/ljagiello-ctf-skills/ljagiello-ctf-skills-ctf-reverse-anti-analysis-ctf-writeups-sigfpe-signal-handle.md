# CTF Reverse - Anti-Analysis CTF Writeups - SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB8EA0A6691F2374`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/anti-analysis-ctf.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis-ctf.md#sigfpe-signal-handler-side-channel-via-strace-counting-plaidctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binary uses SIGFPE signal handlers for control flow, making static analysis unreliable. Brute-force by counting SIGFPE signals via strace — correct input characters produce more signals.

## Concept

Apply the documented SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Binary uses SIGFPE signal handlers for control flow, making static analysis unreliable. Brute-force by counting SIGFPE signals via strace — correct input characters produce more si
- SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)

## Tools

strace

## Phases

### analysis: Recognize SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)

Binary uses SIGFPE signal handlers for control flow, making static analysis unreliable. Brute-force by counting SIGFPE signals via strace — correct input characters produce more signals.

### exploitation: SIGFPE Signal Handler Side-Channel via strace Counting (PlaidCTF 2017)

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

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/anti-analysis-ctf.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis-ctf.md#sigfpe-signal-handler-side-channel-via-strace-counting-plaidctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
