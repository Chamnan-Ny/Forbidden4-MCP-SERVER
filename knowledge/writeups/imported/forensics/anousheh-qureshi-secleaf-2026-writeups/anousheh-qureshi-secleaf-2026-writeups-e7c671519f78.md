# 8. LeafSync

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-824DE0EC6C86E854`
> Repository: anousheh-qureshi/secleaf-2026-writeups
> Original path: forensics/leaf-sync.md
> Source: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/forensics/leaf-sync.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

A developer workstation downloaded a "synchronization helper" from an internal docs server and then began repeated DNS queries to an unfamiliar domain. Work out what was exfiltrated.

## Concept

A developer workstation downloaded a "synchronization helper" from an internal docs server and then began repeated DNS queries to an unfamiliar domain. Work out what was exfiltrated.

## Objective

Reproduce the documented solution for 8. LeafSync and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. DNS: the exfiltration
- 3. Decoding the chunks

## Tools

python

## Phases

### exfiltration: 2. DNS: the exfiltration

Straight after, the host sent six odd queries to its DNS server {target_ip} of the form: where NN counts 01 to 06. Every query came back NXDOMAIN: the data is in the question, not the answer.

Documented artifact:
NN..sync-cache.training.local

### exploitation: 3. Decoding the chunks

The chunk labels are base64. In sequence order: Concatenated and decoded:

```python
import base64

print(base64.b64decode('U2VjTGVh' 'ZntkbnNf' 'bGFiZWxz' 'X2hpZGVf' 'dGhlX3Ry' 'dXRofQ=='))
# -> b'<REDACTED_FLAG>'
```

## Source

- Repository: `anousheh-qureshi/secleaf-2026-writeups`
- Path: `forensics/leaf-sync.md`
- Commit: `8bdbec0f3c0b61d662dda69300d73599116a44f1`
- URL: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/forensics/leaf-sync.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
