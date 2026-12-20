# Lumeta Mesh Protocol (LMP) v1.3 — wire format

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B34D793EAFE866C`
> Repository: hax1ng/Cryovault-2026-Quals
> Original path: forensics/phantom-mesh/docs/LMP-protocol.md
> Source: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/phantom-mesh/docs/LMP-protocol.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Cryovault 2026 Quals
**Difficulty:** 

## Description

Every protected LMP command uses AES-CCM\* with: key length: 128 bits nonce length: 13 bytes M (MIC length): 4 bytes L (length-field size): 2 bytes The nonce is constructed as Security control is always 0x05 (ENC-MIC-32). The authenticated-but-not-encrypted header fed to CCM\* is Note the byte-order mismatch between nonce and AAD representations of src_eui64. It is intentional and matches the vendor's firmware.

## Concept

Reproduce the documented solution for Lumeta Mesh Protocol (LMP) v1.3 — wire format and recover the flag.

## Objective

Reproduce the documented solution for Lumeta Mesh Protocol (LMP) v1.3 — wire format and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Cryptography
- Cryptography (command 2)
- 0x11 TRANSPORT_KEY (TC Link Key protected)
- 0x12 KEY_CONFIRM (plaintext)

## Phases

### analysis: Cryptography

Every protected LMP command uses AES-CCM\* with: key length: 128 bits nonce length: 13 bytes M (MIC length): 4 bytes L (length-field size): 2 bytes The nonce is constructed as Security control is always 0x05 (ENC-MIC-32). The authenticated-but-not-encrypted header fed to CCM\* is Note the byte-order mismatch between nonce and AAD representations of src_eui64. It is intentional and matches the vendor's firmware.

Documented artifact:
nonce = src_eui64 (8 bytes, big-endian) || frame_counter (4 bytes, little-endian) || sec_ctl (1 byte)

### analysis: Cryptography (command 2)

Every protected LMP command uses AES-CCM\* with: key length: 128 bits nonce length: 13 bytes M (MIC length): 4 bytes L (length-field size): 2 bytes The nonce is constructed as Security control is always 0x05 (ENC-MIC-32). The authenticated-but-not-encrypted header fed to CCM\* is Note the byte-order mismatch between nonce and AAD representations of src_eui64. It is intentional and matches the vendor's firmware.

Documented artifact:
aad = sec_ctl (1) || frame_counter (4, little-endian) || src_eui64 (8, little-endian)

### analysis: 0x11 TRANSPORT_KEY (TC Link Key protected)

The plaintext hidden under ct is a fresh 128-bit Network Key which is installed by the receiving node as its active NWK key.

Documented artifact:
+-------+----------------+-----------------------+-----------+--------+
| 0x05  | frame_counter  |    src_eui64 (LE)     |  ct (16)  | mic(4) |
+-------+----------------+-----------------------+-----------+--------+
   1B           4B                   8B

### analysis: 0x12 KEY_CONFIRM (plaintext)

The receiver uses confirm_tag to verify that the sender possesses the fleet-wide Trust Center link key. The exact construction is a one-call AES-128 primitive — Lumeta's integration guide only specifies that "confirm_tag is derived deterministically from nonce under the TC Link Key, truncated to 8 octets". Devices refuse to install a Transport-Key that is not immediately followed by a KEY_CONFIRM whose tag they can reproduce locally.

**Expected:** +-------------- 16 bytes --------------+------- 8 bytes -------+
|              nonce                   |      confirm_tag      |
+--------------------------------------+-----------------------+

### analysis: 0x21 SECURE_REPORT (NWK Key protected)

The hidden plaintext is a ZCL-like attribute report: All multi-byte integer fields are little-endian. value is an opaque byte string, up to 64 bytes, interpreted by the receiver according to cluster_id / attribute_id.

**Expected:** +-------+----------------+-----------------------+--------- ... ---------+--------+
| 0x05  | frame_counter  |    src_eui64 (LE)     |          ct           | mic(4) |
+-------+----------------+-----------------------+-----------------------+--------+
...
+----------- 2B ----------+----------- 2B ------------+------ 2B ------+-- vlen --+
|        cluster_id       |        attribute_id       |      vlen      |  value   |
+-------------------------+---------------------------+----------------+----------+

### analysis: 0x30 BEACON (plaintext)

Perform the documented 0x30 BEACON (plaintext) step.

**Expected:** +---------- 4B ----------+---- 2B ----+---------- 10 bytes ---------+
|         epoch          |    PAN     |         fabric_name         |
+------------------------+------------+-----------------------------+

## Source

- Repository: `hax1ng/Cryovault-2026-Quals`
- Path: `forensics/phantom-mesh/docs/LMP-protocol.md`
- Commit: `f93878a9e631c8fa68c5a49d1e1add381aec4b5b`
- URL: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/phantom-mesh/docs/LMP-protocol.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
