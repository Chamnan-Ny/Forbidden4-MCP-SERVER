# pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67917E1992E76C72`
> Repository: XDSEC/miniLCTF_2026
> Original path: Challenges/pwn/1byte/pwn.c
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/pwn/1byte/pwn.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented pwn script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pwn
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pwn

Run the documented pwn script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

long long idx;
size_t len;

void init()
{
    setbuf(stdout, NULL);
    setbuf(stdin, NULL);
    setbuf(stderr, NULL);
}

static long read_long(void)
{
    char line[0x20];
    size_t used = 0;

    while (used + 1  ", 33);
    idx = read_long();

    if (idx > 0x50) {
        lose();
    }
    write(1, "What's the length?\n> ", 21);
    len=read_long();

    size_t maxlen=0x69-idx;

    write(1, "Let's go\n> ", 11);

    if(len>maxlen)
        read(0,&buf[idx],maxlen);
    else
        read(0,&buf[idx],len);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `Challenges/pwn/1byte/pwn.c`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/pwn/1byte/pwn.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
