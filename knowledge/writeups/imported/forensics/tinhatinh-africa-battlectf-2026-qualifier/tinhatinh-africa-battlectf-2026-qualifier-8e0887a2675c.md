# Operation BLACKHOLE 4 — the GET method behind every flood request

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-775F6407172A5ABB`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE4.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE4.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

Question 4 of the series: which HTTP method is used for flooding. The general triage lives in operation-blackhole-1.

## Concept

The capture contains 668 TCP connections to {target_ip}:8000, each carrying one HTTP request. There are 667 200 OK responses and one 404. Count http.request.method within these connections to identify the method.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 4 — the GET method behind every flood request and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

tshark

## Phases

### exploitation: Solution

Step 1 - Count HTTP methods across the whole capture. Step 2 - Restrict to the flood (TCP, port 8000). All 668 flood requests are GET; no second method exists. Step 3 - Verify against real request samples. Read the request line of the first few connections (using http.request.method + http.request.uri; note that http.request.line holds the headers, not the request line): The URI distribution shows 617 requests as GET /, 50 as GET /?debug=N and one as GET /fichier-inexistant; all of them are stil

```bash
tshark -r CTF1.pcapng -Y 'http.request' \
  -T fields -e http.request.method | sort | uniq -c | sort -rn
```

**Expected:** 668 GET
     45 M-SEARCH
...
668 GET
...
4       GET     /       HTTP/1.1
15      GET     /       HTTP/1.1
26      GET     /       HTTP/1.1

### exploitation: Solution (command 2)

Step 1 - Count HTTP methods across the whole capture. Step 2 - Restrict to the flood (TCP, port 8000). All 668 flood requests are GET; no second method exists. Step 3 - Verify against real request samples. Read the request line of the first few connections (using http.request.method + http.request.uri; note that http.request.line holds the headers, not the request line): The URI distribution shows 617 requests as GET /, 50 as GET /?debug=N and one as GET /fichier-inexistant; all of them are stil

```bash
tshark -r CTF1.pcapng -Y 'http.request && tcp.dstport==8000' \
  -T fields -e http.request.method | sort | uniq -c
```

**Expected:** 668 GET
     45 M-SEARCH
...
668 GET
...
4       GET     /       HTTP/1.1
15      GET     /       HTTP/1.1
26      GET     /       HTTP/1.1

### exploitation: Solution (command 3)

Step 1 - Count HTTP methods across the whole capture. Step 2 - Restrict to the flood (TCP, port 8000). All 668 flood requests are GET; no second method exists. Step 3 - Verify against real request samples. Read the request line of the first few connections (using http.request.method + http.request.uri; note that http.request.line holds the headers, not the request line): The URI distribution shows 617 requests as GET /, 50 as GET /?debug=N and one as GET /fichier-inexistant; all of them are stil

```bash
tshark -r CTF1.pcapng -Y 'http.request && tcp.dstport==8000' \
  -T fields -e frame.number -e http.request.method -e http.request.uri -e http.request.version | head -3
```

**Expected:** 668 GET
     45 M-SEARCH
...
668 GET
...
4       GET     /       HTTP/1.1
15      GET     /       HTTP/1.1
26      GET     /       HTTP/1.1

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE4.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
