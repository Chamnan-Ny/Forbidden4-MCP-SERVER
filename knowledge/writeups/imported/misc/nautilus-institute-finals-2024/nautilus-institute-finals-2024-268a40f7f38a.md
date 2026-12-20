# verify

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE1243B0CAB1A004`
> Repository: Nautilus-Institute/finals-2024
> Original path: codewords/data/next-years-organizers/patches/patch@next-years-organizers@1723395767-b5c4f3c0-65f7-47a6-8a3b-11e7d632f491/verify.c
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/next-years-organizers/patches/patch@next-years-organizers@1723395767-b5c4f3c0-65f7-47a6-8a3b-11e7d632f491/verify.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2024
**Difficulty:** 

## Description

include  define ROTL(a,b) (((a) > (32 - (b)))) define QR(a, b, c, d) (             \

## Concept

include  define ROTL(a,b) (((a) > (32 - (b)))) define QR(a, b, c, d) (             \

## Objective

Use the documented verify script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- verify
- miscellaneous

## Phases

### analysis: Review the documented script

include  define ROTL(a,b) (((a) > (32 - (b)))) define QR(a, b, c, d) (             \

**Expected:** The script's inputs and assumptions match the target.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 

const uint64_t ROUNDS = 23;

const uint64_t SHAKED = (uint64_t)(-145114034439147179);

#define ROTL(a,b) (((a) > (32 - (b))))
#define QR(a, b, c, d) (             \
	a += b, d ^= a, d = ROTL(d, 16), \
	c += d, b ^= c, b = ROTL(b, 12), \
	a += b, d ^= a, d = ROTL(d,  8), \
	c += d, b ^= c, b = ROTL(b,  7))

uint64_t shake(uint64_t in)
{
	int i;
	uint32_t x[4] = { 0xdeadbeef, in & 0xffffffff, in >> 32, 0x13371337 };

	for (i = 0; i 
#include 
int main() {
	uint64_t token;
	token = <REDACTED_SECRET>;
	//getentropy(&token, sizeof token);
	printf("token = <REDACTED_SECRET>", token);
	printf("SHAKED = %ld\n", shake(token));
	return 0;
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `codewords/data/next-years-organizers/patches/patch@next-years-organizers@1723395767-b5c4f3c0-65f7-47a6-8a3b-11e7d632f491/verify.c`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/next-years-organizers/patches/patch@next-years-organizers@1723395767-b5c4f3c0-65f7-47a6-8a3b-11e7d632f491/verify.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
