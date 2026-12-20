# backroot archive

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E80E58871BDF36BE`
> Repository: anousheh-qureshi/secleaf-2026-writeups
> Original path: forensics/backroot-archive.md
> Source: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/forensics/backroot-archive.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Blackroot Archive Category: Forensics (multi-stage) Points: 200 Files: blackroot_archive.pcap Flag: <REDACTED_FLAG> Verified by: XOR, then base64 decode, yields a readable flag.

## Concept

Blackroot Archive Category: Forensics (multi-stage) Points: 200 Files: blackroot_archive.pcap Flag: <REDACTED_FLAG> Verified by: XOR, then base64 decode, yields a readable flag.

## Objective

Reproduce the documented solution for backroot archive and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Stage 1: HTTP (the manifest)
- Stage 2: SMTP (the key)
- Stage 3: The data channel (tcp/4711)
- Stage 4: Decode

## Tools

python, file

## Phases

### analysis: Stage 1: HTTP (the manifest)

The workstation {target_ip} downloaded /exports/ledger-sync.manifest, split over several TCP segments. The body is base64. Decoded, it reads: The manifest is a map: look in the mail for the key, and at port 4711 for the data.

Documented artifact:
BLACKROOT_ARCHIVE_MANIFEST, artifact=ledger-sync-2026, encoding=base64, key_source=mail:archive-notice, next_service=tcp/4711

### analysis: Stage 2: SMTP (the key)

A plaintext SMTP session from {target_ip} to operations@ carries the archive notice, which contains:

**Expected:** Recovery key: rootleaf

### analysis: Stage 3: The data channel (tcp/4711)

The workstation connected to the external host {target_ip} on port 4711 and sent ten lines of the form: Joined in record order, the blobs make 64 bytes. Decoys: TCP ports 4700 to 4703 carry only "healthy" ping messages. UDP port 9000 carries fake CPU metrics.

Documented artifact:
record=NN;blob=

### exploitation: Stage 4: Decode

XOR the 64 bytes with the repeating key rootleaf (the keystream continues across records). The result is another base64 string, which decodes to the flag.

```python
import base64

data = bytes.fromhex(''.join(blobs))               # 64 bytes, records in order
b64  = bytes(b ^ b'rootleaf'[i % 8] for i, b in enumerate(data))
print(base64.b64decode(b64))
# <REDACTED_FLAG>
```

**Expected:** The result is another base64 string, which decodes to the flag.

## Source

- Repository: `anousheh-qureshi/secleaf-2026-writeups`
- Path: `forensics/backroot-archive.md`
- Commit: `8bdbec0f3c0b61d662dda69300d73599116a44f1`
- URL: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/forensics/backroot-archive.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
