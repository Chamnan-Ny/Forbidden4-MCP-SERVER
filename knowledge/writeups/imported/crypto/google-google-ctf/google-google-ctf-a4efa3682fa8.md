# crypto-mytls

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C922E71344450A20`
> Repository: google/google-ctf
> Original path: 2023/quals/crypto-mytls/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/crypto-mytls/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

Public 2023 write-up for crypto-mytls.

## Concept

Reproduce the documented solution for crypto-mytls and recover the flag.

## Objective

Reproduce the documented solution for crypto-mytls and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python3 client.py ./challenge/guest-ecdhcert.pem ./challenge/guest-ecdhkey.pem mytls.2023.ctfcompetition.com 1337
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python3 client.py ./challenge/admin-ecdhcert.pem ./challenge/server-ecdhkey.pem mytls.2023.ctfcompetition.com 1337 --kci
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/crypto-mytls/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/crypto-mytls/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
