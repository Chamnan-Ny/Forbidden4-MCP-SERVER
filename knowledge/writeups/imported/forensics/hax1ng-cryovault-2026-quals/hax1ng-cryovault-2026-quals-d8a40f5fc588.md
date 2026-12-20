# Phantom Mesh

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E286415FD1F3B84`
> Repository: hax1ng/Cryovault-2026-Quals
> Original path: forensics/phantom-mesh/README.md
> Source: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/phantom-mesh/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

A smart lighting mesh at an office has a device on it that nobody added, and it sends a short diagnostics report at the same time every day. You get an over-the-air radio capture, the raw signal straight off the coordinator antenna, and the vendor's notes on their protocol. Nobody has the network key. Recover the report and read the flag out of it. You are given mesh.pcap, the raw I/Q trace and nonces under traces/, and the vendor protocol notes under docs/. The flag is in isfcr{...} format, with printable ASCII and no spaces inside the braces.

## Concept

Reproduce the documented solution for Phantom Mesh and recover the flag.

## Objective

Reproduce the documented solution for Phantom Mesh and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Exploitation
- Exploitation (command 2)
- Flag

## Tools

python, tshark

## Phases

### analysis: Initial Analysis

Three artifacts matter: mesh.pcap — IEEE 802.15.4 frames carrying the Lumeta Mesh Protocol (LMP). traces/iq.npz — 2,500 aligned I/Q recordings (one per transmitted KEY_CONFIRM). Not committed here — 43 MB. traces/nonces.csv — the public 16-byte nonce that went on air during each recording. Listing the raw 802.15.4 payloads shows the traffic shape: Every LMP PDU begins 1c 03 . Most frames are small SECURE_REPORTs (cmd 0x21). The notable ones: Frames 32–39: plaintext KEY_CONFIRM (cmd 0x12). Frame

```bash
tshark -r mesh.pcap -T fields -e frame.number -e wpan.src16 -e wpan.dst16 -e data.data
```

**Expected:** shows the traffic shape: Every LMP PDU begins 1c 03 .

### exploitation: Exploitation

Stage 1 — CPA to recover the TC Link Key (solve_cpa.py). The script builds all 16×256 Hamming-weight hypotheses, normalizes both hypotheses and power columns, and does the correlation as one matrix multiply (torch/GPU for speed; iq.npz required): Winning bytes → TC Link Key 7cf8b0b78be9f36a225c1e70692e1e1c. Confirming it's real. KEY_CONFIRM carries a tag derived "deterministically from nonce under the TC Link Key, truncated to 8 octets." The natural construction AES-ECB(tc_key, nonce)[:8] exactl

```bash
python3 solve_cpa.py traces/iq.npz traces/nonces.csv
```

**Expected:** $ python3 decrypt_lmp.py
KEY_CONFIRM tag check OK: c38d863b06d04469
Network Key: ffa0be732cd8f56eae8caa21359baf06
FLAG:

### exploitation: Exploitation (command 2)

Stage 1 — CPA to recover the TC Link Key (solve_cpa.py). The script builds all 16×256 Hamming-weight hypotheses, normalizes both hypotheses and power columns, and does the correlation as one matrix multiply (torch/GPU for speed; iq.npz required): Winning bytes → TC Link Key 7cf8b0b78be9f36a225c1e70692e1e1c. Confirming it's real. KEY_CONFIRM carries a tag derived "deterministically from nonce under the TC Link Key, truncated to 8 octets." The natural construction AES-ECB(tc_key, nonce)[:8] exactl

```python
nonce = eui64_le[::-1] + counter + sec_ctl   # EUI-64 big-endian in the nonce
aad   = sec_ctl + counter + eui64_le          # little-endian in the AAD
```

**Expected:** $ python3 decrypt_lmp.py
KEY_CONFIRM tag check OK: c38d863b06d04469
Network Key: ffa0be732cd8f56eae8caa21359baf06
FLAG:

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- A side channel can live in the *transmitter*: a sloppy PA supply turned the radio envelope itself into a power trace.
- CPA on the first-round SBOX[nonce ^ key] with known nonces + many aligned traces recovers an AES key one byte at a time.
- AEAD tags are free verification — the KEY_CONFIRM match and the CCM tag both confirm each recovered key before you trust it.
- Read the "flavor" docs carefully; the missing decoupling cap and "software AES" lines *are* the vulnerability.

## Source

- Repository: `hax1ng/Cryovault-2026-Quals`
- Path: `forensics/phantom-mesh/README.md`
- Commit: `f93878a9e631c8fa68c5a49d1e1add381aec4b5b`
- URL: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/phantom-mesh/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
