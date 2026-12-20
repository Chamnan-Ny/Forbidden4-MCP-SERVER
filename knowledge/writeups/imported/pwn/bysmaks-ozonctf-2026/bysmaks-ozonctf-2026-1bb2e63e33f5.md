# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE07E3D0E48BD4CC`
> Repository: bysmaks/OzonCTF-2026
> Original path: pwn/secure-malloc/src/main.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/secure-malloc/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

include  include  include  include  define MAX_CHUNKS 0x400

## Concept

include  include  include  include  define MAX_CHUNKS 0x400

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define MAX_CHUNKS 0x400

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define MAX_CHUNKS 0x400

char *chunks[MAX_CHUNKS] = {0};

int getlong(char *msg) {
	write(1, msg, strlen(msg));
	char buf[0x10] = {0};
	read(0, buf, sizeof(buf) - 1);
	return atol(buf);
}

int main() {
	size_t index, size, off;
	ssize_t c;
	for (;;) {
		switch (getlong("1. add\n2. view\n3. delete\n4. edit\n> ")) {
			case 1:
				if ((index = getlong("index: ")) >= MAX_CHUNKS) break;
				if ((size = getlong("size: ")) >= 0x5000 || !size) break;
				
				chunks[index] = malloc(size);
				write(1, "data: ", 6);
				c = read(0, chunks[index], size - 1);
				if (c = MAX_CHUNKS || !chunks[index]) break;
				write(1, chunks[index], strlen(chunks[index]));write(1, "\n", 1);
				break;
			case 3:
				if ((index = getlong("index: ")) >= MAX_CHUNKS || !chunks[index]) break;
				free(chunks[index]);
				chunks[index] = NULL;
				break;
			case 4:
				if ((index = getlong("index: ")) >= MAX_CHUNKS || !chunks[index]) break;
				if ((off = getlong("offset: ")) >= 0x2000) break;
				write(1, "data: ", 6);
				c = read(0, chunks[index] + off, 0x2000 - off);
				if (c <= 0) _exit(1);
				break;
			default:_exit(0);
		}
	}
	_exit(0);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `pwn/secure-malloc/src/main.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/secure-malloc/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
