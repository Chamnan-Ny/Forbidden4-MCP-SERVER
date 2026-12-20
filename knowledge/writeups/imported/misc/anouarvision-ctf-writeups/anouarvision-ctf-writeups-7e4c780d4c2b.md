# Wi-Fi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2B7886BE3CFD5A4`
> Repository: AnouarVision/ctf-writeups
> Original path: FCSC/2022/Misc/Wi-Fi/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/FCSC/2022/Misc/Wi-Fi/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

Saurez-vous déchiffrer cette capture Wi-Fi ? Le mot de passe du réseau est FCSC p0w3r is the answer. A Wi‑Fi network capture is provided (pcapng, compressed with xz). Traffic is protected with WPA2. The network password is given — decrypt the capture and find the flag in cleartext traffic.

## Concept

Saurez-vous déchiffrer cette capture Wi-Fi ? Le mot de passe du réseau est FCSC p0w3r is the answer. A Wi‑Fi network capture is provided (pcapng, compressed with xz). Traffic is protected with WPA2. The network password is given — decrypt the capture and find the flag in cleartext traffic.

## Objective

Reproduce the documented solution for Wi-Fi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Open IEEE 802.11 preferences
- Step 2 — Enable decryption
- 3. Find the flag — Follow HTTP Stream

## Tools

file, wireshark

## Phases

### analysis: Step 1 — Open IEEE 802.11 preferences

Go to: or open Edit → Preferences and search for 802.11.

**Expected:** Edit → Preferences → Protocols → IEEE 802.11

### exploitation: Step 2 — Enable decryption

In IEEE 802.11, ensure: is checked.

**Expected:** ☑ Enable decryption

### flag_recovery: 3. Find the flag — Follow HTTP Stream

In the display filter, enter: and press Enter. Two HTTP frames appear: GET /my_precious HTTP/1.1 — the client request HTTP/1.0 200 OK — the server response containing the flag Right‑click the response frame (HTTP/1.0 200 OK) → Follow → TCP Stream. The TCP stream window shows the full session; the response body contains the flag:

**Expected:** http
...
HTTP/1.0 200 OK
...

FCSC{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `FCSC/2022/Misc/Wi-Fi/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/FCSC/2022/Misc/Wi-Fi/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
