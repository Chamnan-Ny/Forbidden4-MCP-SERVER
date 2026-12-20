# Secret server (Crypto, 221p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F7340A7CFD84F40`
> Repository: p4-team/ctf
> Original path: 2017-11-04-hitcon/secret_server/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-11-04-hitcon/secret_server/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2017 11 04 Hitcon
**Difficulty:** 

## Description

Public 2017 11 04 hitcon write-up for Secret server (Crypto, 221p).

## Concept

Public 2017 11 04 hitcon write-up for Secret server (Crypto, 221p).

## Objective

Reproduce the documented solution for Secret server (Crypto, 221p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** AES is unbreakable. Right?

nc {target_ip} 9999

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
for i in range(255):
	iv[7] = ord(iv[7]) ^ ord('g') ^ i
	if command_ok(iv):
		print(chr(i))
		break
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-11-04-hitcon/secret_server/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-11-04-hitcon/secret_server/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
