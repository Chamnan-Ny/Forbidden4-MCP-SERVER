# readflag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D89B83EF0C8FD65F`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: pwn/supervisor/build/readflag.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/supervisor/build/readflag.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

include  include  include  include  include  include

## Concept

include  include  include  include  include  include

## Objective

Use the documented readflag script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- readflag
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: readflag

Run the documented readflag script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

int main() {
    char buf[0x100] = {0};
    int fd = open("/flag.txt", O_RDONLY);
    read(fd, buf, 0x100);
    write(STDOUT_FILENO, buf, strlen(buf));
    exit(0);
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: readflag

Run the documented readflag script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

int main ()
{
	int fd = open("/flag", O_RDONLY);
	if (fd < 0) {
		err(1, "Failed to open /flag");
	}

	char flag[0x100];
	memset(flag, 0, sizeof(flag));

	size_t n;
	if ((n = read(fd, flag, sizeof(flag) - 1)) < 0) {
		err(1, "Failed to read from /flag");
	}

	if (n == 0) {
		errx(1, "No data read from /flag");
	}

	flag[n] = '\0';
	flag[strcspn(flag, "\n")] = '\0';
	puts(flag);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `pwn/supervisor/build/readflag.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/supervisor/build/readflag.c
- Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-v9/src/readflag.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
