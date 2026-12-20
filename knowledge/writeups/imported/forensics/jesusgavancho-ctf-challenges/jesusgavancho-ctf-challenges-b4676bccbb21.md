# makeconst

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E07BE787045A6FE`
> Repository: jesusgavancho/CTF-Challenges
> Original path: Forensics/100-HackedAccount/python-utmp-0.8/makeconst.c
> Source: https://github.com/jesusgavancho/CTF-Challenges/blob/9fb708d1b7a64ebc8309e3559b80d96915c6ada6/Forensics/100-HackedAccount/python-utmp-0.8/makeconst.c
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Challenges
**Difficulty:** 

## Description

include  include  include "constants.h" define PRL(s) printf(#s" = %i\n", s); define PRLS(s) printf(#s" = \"%s\"\n", s);

## Concept

include  include  include "constants.h" define PRL(s) printf(#s" = %i\n", s); define PRLS(s) printf(#s" = \"%s\"\n", s);

## Objective

Use the documented makeconst script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- makeconst
- forensics

## Phases

### analysis: Review the documented script

include  include  include "constants.h" define PRL(s) printf(#s" = %i\n", s); define PRLS(s) printf(#s" = \"%s\"\n", s);

**Expected:** The script's inputs and assumptions match the target.

### exploitation: makeconst

Run the documented makeconst script with challenge-specific values.

```c
#include 
#include 

#include "constants.h"

#define PRL(s) printf(#s" = %i\n", s);

#define PRLS(s) printf(#s" = \"%s\"\n", s);

int main(void)
{
    PRL(EMPTY);
    PRL(RUN_LVL);
    PRL(BOOT_TIME);
    PRL(NEW_TIME);
    PRL(OLD_TIME);
    PRL(INIT_PROCESS);
    PRL(LOGIN_PROCESS);
    PRL(USER_PROCESS);
    PRL(DEAD_PROCESS);
    PRL(ACCOUNTING);
    PRL(UT_UNKNOWN);
    printf("\n");
    PRL(UT_LINESIZE);
    PRL(UT_NAMESIZE);
    PRL(UT_HOSTSIZE);
    PRL(UT_IDSIZE);
    printf("\n");
    PRLS(UTMP_FILE);
    PRLS(WTMP_FILE);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `jesusgavancho/CTF-Challenges`
- Path: `Forensics/100-HackedAccount/python-utmp-0.8/makeconst.c`
- Commit: `9fb708d1b7a64ebc8309e3559b80d96915c6ada6`
- URL: https://github.com/jesusgavancho/CTF-Challenges/blob/9fb708d1b7a64ebc8309e3559b80d96915c6ada6/Forensics/100-HackedAccount/python-utmp-0.8/makeconst.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
