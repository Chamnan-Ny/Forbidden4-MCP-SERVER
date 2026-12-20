# Jebena / Buna Direct — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CB0FD68642C8840`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/web/Jebena — Buna Direct SSRF.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Jebena%20—%20Buna%20Direct%20SSRF.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** BunaByte
**Difficulty:** 

## Description

Lab: https://74174680-f537-4389-b78f-7fce0f471970.lab.bunabyte.com Capture: jebena_leak_traffic.pcap (16 one-way HTTP POSTs) Admin token: <REDACTED_SECRET>

## Concept

Lab: https://74174680-f537-4389-b78f-7fce0f471970.lab.bunabyte.com Capture: jebena_leak_traffic.pcap (16 one-way HTTP POSTs) Admin token: <REDACTED_SECRET>

## Objective

Reproduce the documented solution for Jebena / Buna Direct — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — pcap: hidden base64 in the roast log
- Step 2 — IDOR leaks the admin token
- Step 3 — SSRF to the internal warehouse service

## Phases

### analysis: Step 1 — pcap: hidden base64 in the roast log

All 16 packets are {target_ip} -> {target_ip}:51000, POST /webhook/roast-log. Only BATCH-1077, BATCH-1079 and BATCH-1081 carry note_b64: They are slices of one base64 string, cut on offsets that do not align to 4-character groups. Frame 9 alone decodes to garbage (57 45 f6 c3 06 75 f6) — that is the trap. Join first, then decode: Fragment 1: th3_r045t_l0g_n3v3r_l135 ("the roast log never lies").

Documented artifact:
dGgzX3IwNDV0X2wwZ19uM3Yzcl9sMTM1 -> th3_r045t_l0g_n3v3r_l135

**Expected:** dGgzX3IwND    V0X2wwZ19u    M3Yzcl9sMTM1

### analysis: Step 2 — IDOR leaks the admin token

The login page publishes player / buna123. /orders/ renders the owner's "Session Token" but never checks ownership. Order 1000 belongs to admin_kebede and leaks: That value is accepted as X-Admin-Token on POST /admin/export-roast-profile (403 without it, 400 profile_url required with it).

**Expected:** adm_0bcbee15de7f49fcdb9c91e18c57b2cd9c166483

### analysis: Step 3 — SSRF to the internal warehouse service

POST /admin/export-roast-profile fetches a caller-supplied profile_url and returns the body. Port scan through the SSRF found: 127.0.0.1:5000 — the portal itself 127.0.0.1:8080 — warehouse-inventory-internal 127.0.0.1:8081 — legacy-inventory-v1 (decoy: not_the_real_one) Request: Response: Fragment 2: 55rf_p1v0t_ ("ssrf pivot"; trailing underscore signals the next piece).

**Expected:** POST /admin/export-roast-profile
X-Admin-Token: <REDACTED_SECRET>
Content-Type: application/json

{"profile_url":"http://127.0.0.1:8080/internal/vendor-keys"}
...
{"fragment":"55rf_p1v0t_","internal_note":"rotate_key_before_harvest","vendor":"Sidamo Coffee Exporters"}

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/web/Jebena — Buna Direct SSRF.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Jebena%20—%20Buna%20Direct%20SSRF.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
