# Brewery hack J1 (forensics/osint/reverse/crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9ACBA787B9AF2439`
> Repository: p4-team/ctf
> Original path: 2018-12-15-trendmicro/j1/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-15-trendmicro/j1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018 12 15 Trendmicro
**Difficulty:** 

## Description

Public 2018 12 15 trendmicro write-up for Brewery hack J1 (forensics/osint/reverse/crypto).

## Concept

Public 2018 12 15 trendmicro write-up for Brewery hack J1 (forensics/osint/reverse/crypto).

## Objective

Reproduce the documented solution for Brewery hack J1 (forensics/osint/reverse/crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, wireshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
case "exe":
    start_and_load_exe();
    request("exe", "info=OK", 1);
    break;

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
void encrypt(char* dest, unsigned char* src, int seedx, int sz) {
	unsigned int* destptri = (unsigned int*)dest;
	unsigned int* srcptri = (unsigned int*)src;
	unsigned int* keyptri = (unsigned int*)key;
	for (int i = 0; i = (unsigned int*)(key + 40)) {
			keyptri = (unsigned int*) key;
		}
	}
	seed = seedx;
	short tab[10000];
	for (int i = 0; i < sz; i++) {
		printf("%02x\n", (unsigned int)dest[i]&0xff);
		tab[i] = weird_base(dest[i]);
	}
	char* asd = (char*)tab;
	for (int i=0; i<sz; i+=1) {
		dest[2*i] = asd[2*i+1];
		dest[2*i+1] = asd[2*i];
	}
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
for (int i=0; i<sz; i++) {
    dst[i] = (src[2*i+1] & 0xf) | ((src[2*i] & 0xf) << 4);
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
void decrypt(char* dst, unsigned char* src, int sz) {
	for (int i=0; i= (unsigned int*)(key + 40)) {
			keyptri = (unsigned int*) key;
		}
	}
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-12-15-trendmicro/j1/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-15-trendmicro/j1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
