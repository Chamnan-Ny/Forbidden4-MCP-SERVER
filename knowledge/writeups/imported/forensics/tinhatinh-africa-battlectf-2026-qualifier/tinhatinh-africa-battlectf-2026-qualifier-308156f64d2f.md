# Operation BLACKHOLE 8 — Flag hidden in the Referer header

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-886CD97E529FB8C5`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE8.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE8.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

The last question of the series: recover the flag hidden in an HTTP header. Unlike the previous six questions, the answer here carries a wrapper, and the prefix is <REDACTED_FLAG>

## Concept

Among the 52 requests using curl/8.21.0, 50 target /?debug=N and contain the relevant header. URI and UA alone do not establish whether these requests were sent manually or by a script.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 8 — Flag hidden in the Referer header and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)
- Result

## Tools

curl, strings, tshark

## Phases

### exploitation: Solution

Step 1 - Grep for the flag's real prefix. The string CTF appears in 50 frames: Step 2 - Inspect those 50 frames. The header carrying the flag is Referer, a client-to-server header — the attacker attached the flag to its own requests; the service is not leaking it. Step 3 - Verify uniqueness. Exactly one non-empty Referer value exists in the whole capture, repeated identically 50 times, and those 50 frames are precisely the 50 frames that matched "CTF" in Step 1. Preserve UF0N3t_DD0S_4n4lys1s_202

```bash
tshark -r CTF1.pcapng -Y 'frame contains "CTF"' \
  -T fields -e frame.number | wc -l
```

**Expected:** 50
...
6757    /?debug=1       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
6768    /?debug=2       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
6779    /?debug=3       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
...
http://ctf.local/<REDACTED_FLAG>

### exploitation: Solution (command 2)

Step 1 - Grep for the flag's real prefix. The string CTF appears in 50 frames: Step 2 - Inspect those 50 frames. The header carrying the flag is Referer, a client-to-server header — the attacker attached the flag to its own requests; the service is not leaking it. Step 3 - Verify uniqueness. Exactly one non-empty Referer value exists in the whole capture, repeated identically 50 times, and those 50 frames are precisely the 50 frames that matched "CTF" in Step 1. Preserve UF0N3t_DD0S_4n4lys1s_202

```bash
tshark -r CTF1.pcapng -Y 'http.request && http.referer != ""' \
  -T fields -e frame.number -e http.request.uri -e http.user_agent -e http.referer | head -3
```

**Expected:** 50
...
6757    /?debug=1       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
6768    /?debug=2       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
6779    /?debug=3       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
...
http://ctf.local/<REDACTED_FLAG>

### exploitation: Solution (command 3)

Step 1 - Grep for the flag's real prefix. The string CTF appears in 50 frames: Step 2 - Inspect those 50 frames. The header carrying the flag is Referer, a client-to-server header — the attacker attached the flag to its own requests; the service is not leaking it. Step 3 - Verify uniqueness. Exactly one non-empty Referer value exists in the whole capture, repeated identically 50 times, and those 50 frames are precisely the 50 frames that matched "CTF" in Step 1. Preserve UF0N3t_DD0S_4n4lys1s_202

```bash
tshark -r CTF1.pcapng -Y 'http.request && http.referer != ""' \
  -T fields -e http.referer | sort -u
```

**Expected:** 50
...
6757    /?debug=1       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
6768    /?debug=2       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
6779    /?debug=3       curl/8.21.0   http://ctf.local/<REDACTED_FLAG>
...
http://ctf.local/<REDACTED_FLAG>

### analysis: Result

Confirmation status: extracted directly from packets; the flag was submitted and accepted.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE8.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE8.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
