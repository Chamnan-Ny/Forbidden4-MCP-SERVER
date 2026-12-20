# Huddle -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3014738237AD3AAB`
> Repository: secopssite/BHMEA26
> Original path: web/huddle.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/web/huddle.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** medium

## Description

Two stages: (1) become owner (with video enabled) by SHA-256 length-extension on the workspace MAC SHA-256(secret ‖ message) (12-byte secret), then (2) abuse the video tooling — a QuickTime dref external data reference that reads a server file (/flag.txt) as frame data, decoded back to bytes via a custom palette. Correction vs. our original guess (mass-assignment / SSRF): the real path is a MAC length-extension for the privilege bump and a QuickTime dref external-reference file read for the flag.

## Concept

Two stages: (1) become owner (with video enabled) by SHA-256 length-extension on the workspace MAC SHA-256(secret ‖ message) (12-byte secret), then (2) abuse the video tooling — a QuickTime dref external data reference that reads a server file (/flag.txt) as frame data, decoded back to bytes via a custom palette. Correction vs. our original guess (mass-assignment / SSRF): the real path is a MAC length-extension for the privilege bump and a QuickTime dref external-reference file read for the flag.

## Objective

Reproduce the documented solution for Huddle -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip && pip3 install requests hashpumpy

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Length-extend the MAC → owner + video
- 2. QuickTime `dref` external file read → /flag.txt

## Tools

curl, python, file

## Phases

### analysis: 1. Length-extend the MAC → owner + video

The role/features token is SHA-256(secret ‖ message) with the length exposed and a 12-byte secret. Append owner + video-enabled fields and re-sign without the secret:

```python
import hashpumpy
new_mac, new_msg = hashpumpy.hashpump(orig_mac, orig_msg,
                                      "&role=owner&video=1", 12)   # 12-byte secret
# send new_msg + new_mac back as the token
```

### flag_recovery: 2. QuickTime `dref` external file read → /flag.txt

Craft a QuickTime file whose sample table uses a dref external data reference pointing at /flag.txt, so the server reads that file as frame data when it processes your "video message". Retrieve the produced media and map its pixels back with the custom palette:

```bash
# upload the crafted .mov as a video message, fetch the rendered output, then:
python3 decode_palette.py rendered.out       # custom palette -> flag bytes
```

## Source

- Repository: `secopssite/BHMEA26`
- Path: `web/huddle.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/web/huddle.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
