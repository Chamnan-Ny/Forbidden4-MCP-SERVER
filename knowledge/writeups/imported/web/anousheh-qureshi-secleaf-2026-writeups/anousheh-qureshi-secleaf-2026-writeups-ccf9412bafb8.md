# CTF Write-up: Slow Leak

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F76618AC141D2AD8`
> Repository: anousheh-qureshi/secleaf-2026-writeups
> Original path: web/Slow_Leak.md
> Source: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/web/Slow_Leak.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

"Hollow Creek Water Authority keeps losing pressure on Main 07, but every display in the control room reads normal. The repair crews have left their notes in the incident log, and they all agree that something is getting out, one drop at a time. Plug in, read the log and work out what's leaking."* Target URL: http://web.secleaf.xyz:8080 Flag Format: SecLeaf{...}

## Concept

Issuing an initial raw HTTP request using curl confirms the side-channel headers:

## Objective

Reproduce the documented solution for CTF Write-up: Slow Leak and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Technical Inspection & Protocol Analysis
- Raw Response Headers

## Tools

curl, python

## Phases

### analysis: 3. Technical Inspection & Protocol Analysis

Issuing an initial raw HTTP request using curl confirms the side-channel headers:

```bash
curl -i http://web.secleaf.xyz:8080/
```

### analysis: Raw Response Headers

X-Drip: Contains a single leaked character (S). X-Drip-Serial: Supplies the character's exact 1-based position and total length (1/40). Set-Cookie: Contains a signed JSON session token preserving the client's drop counter and sequence seed. Repeating the request while preserving the session cookie returns a different index and character:

```bash
curl -i -b cookie.txt -c cookie.txt http://web.secleaf.xyz:8080/
```

**Expected:** HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
X-Drip: S
X-Drip-Serial: 1/40
Set-Cookie: work_order=eyJkcm9wcyI6MSwic2VlZCI6MTQyMDQ1MTUwOH0...; HttpOnly; Path=/; SameSite=Lax
...
HTTP/1.1 200 OK
X-Drip: 3
X-Drip-Serial: 18/40
Set-Cookie: work_order=eyJkcm9wcyI6Miwic2VlZCI6MTIwNTE3OTI0MX0...

## Lessons Learned

- Covert Channels via HTTP Headers: Custom HTTP headers (X-*) can serve as data exfiltration vectors that bypass naive body-content inspection and client UI rendering.
- Stateful Automation: Retaining cookies via requests.Session() or WebRequestSession is critical when server-side logic enforces progressive sequence tracking.
- Fragment Reassembly: When streams arrive out-of-order, index metadata (X-Drip-Serial: X/40) enables deterministic reconstruction regardless of network jitter or randomization.

## Source

- Repository: `anousheh-qureshi/secleaf-2026-writeups`
- Path: `web/Slow_Leak.md`
- Commit: `8bdbec0f3c0b61d662dda69300d73599116a44f1`
- URL: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/web/Slow_Leak.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
