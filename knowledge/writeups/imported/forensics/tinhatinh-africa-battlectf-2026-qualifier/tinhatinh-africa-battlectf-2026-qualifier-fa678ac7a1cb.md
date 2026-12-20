# Operation BLACKHOLE 5 — the curl User-Agent carrying the debug requests

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B7F3E1DC49D0644`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE5.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE5.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

Question 5 of the series: which User-Agent is associated with the malicious requests. General triage is in operation-blackhole-1.

## Concept

The 668 flood requests use 108 distinct User-Agents, showing that requests use several UA strings. The way they were generated is not established by this count. The frequency distribution is very flat: the most common browser UA appears only 12 times, most others between 2 and 10. "Most frequent UA" is therefore not a reliable discriminator when looking only at Mozilla/5.0... strings. The real outlier is the format of the string itself: exactly one UA does not look like a browser.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 5 — the curl User-Agent carrying the debug requests and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

curl, strings, tshark

## Phases

### exploitation: Solution

Step 1 - Count User-Agents within the flood. curl/8.21.0 leads with 52 occurrences, above the Chromium strings occurring 20 times, and identifies a command-line client. Step 2 - Bind the UA to behaviour. What does this UA request? 50 of them are the sequence GET /?debug=1..50, and each carries Referer: http://ctf.local/<REDACTED_FLAG> — the flag of question 8. The /fichier-inexistant request receives the 404, the only unsuccessful request in the whole capture. Step 3 - Verificatio

```bash
tshark -r CTF1.pcapng -Y 'http.request && tcp.dstport==8000' \
  -T fields -e http.user_agent | sort | uniq -c | sort -rn | head -8
```

**Expected:** 52 curl/8.21.0
     12 Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1
     10 Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Vivaldi/7.0.3495.18 Chrome/{target_ip} Safari/537.36
     10 Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36
     10 Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36
     10 Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Mobile Safari/537.36
...
1 /
     50 /?debug=N
      1 /fichier-inexistant

### exploitation: Solution (command 2)

Step 1 - Count User-Agents within the flood. curl/8.21.0 leads with 52 occurrences, above the Chromium strings occurring 20 times, and identifies a command-line client. Step 2 - Bind the UA to behaviour. What does this UA request? 50 of them are the sequence GET /?debug=1..50, and each carries Referer: http://ctf.local/<REDACTED_FLAG> — the flag of question 8. The /fichier-inexistant request receives the 404, the only unsuccessful request in the whole capture. Step 3 - Verificatio

```bash
tshark -r CTF1.pcapng -Y 'http.request && http.user_agent=="curl/8.21.0"' \
  -T fields -e http.request.uri | sed 's/=[0-9][0-9]*$/=N/' | sort | uniq -c
```

**Expected:** 52 curl/8.21.0
     12 Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1
     10 Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Vivaldi/7.0.3495.18 Chrome/{target_ip} Safari/537.36
     10 Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36
     10 Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36
     10 Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Mobile Safari/537.36
...
1 /
     50 /?debug=N
      1 /fichier-inexistant

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE5.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE5.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
