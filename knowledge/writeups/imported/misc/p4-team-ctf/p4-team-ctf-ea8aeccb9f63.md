# Collision course

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ECD801E6E853F860`
> Repository: p4-team/ctf
> Original path: 2016-06-04-backdoor-ctf/crypto_collision_course/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/crypto_collision_course/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 06 04 Backdoor CTF
**Difficulty:** 

## Description

Public 2016 06 04 backdoor ctf write-up for Collision course.

## Concept

Public 2016 06 04 backdoor ctf write-up for Collision course.

## Objective

Reproduce the documented solution for Collision course and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```text
def hash(block):
	block^=A
	ROR(block, 7)
	block+=B
	ROL(block, 7)
	block*=C
	return block

state=0
for 4-byte block in input:
	h=hash(block)
	state^=h
	ROR(state, 7)
	print state
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
s(i+1)=ROR( s(i)^hash(block), 7 )
ROL( s(i+1), 7 )=s(i)^hash(block)
hash(block) = s(i) ^ ROL( s(i+1), 7 )

## Source

- Repository: `p4-team/ctf`
- Path: `2016-06-04-backdoor-ctf/crypto_collision_course/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/crypto_collision_course/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
