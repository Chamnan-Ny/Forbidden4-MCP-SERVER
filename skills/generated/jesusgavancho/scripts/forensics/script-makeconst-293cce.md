---
id: script-makeconst-293cce
name: makeconst
description: include include include "constants.h" define PRL(s) printf(#s" = %i\n", s); define PRLS(s) printf(#s" = \"%s\"\n", s);
category: forensics
triggers: [makeconst, forensics]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf-challenges-b4676bccbb21
source_type: script
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# makeconst

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-ctf-challenges-b4676bccbb21.json` (`TECH-7E07BE787045A6FE`)
**Source validation:** `imported`

## When to use

- makeconst
- forensics

## Steps

### 1. Review the documented script

include include include "constants.h" define PRL(s) printf(#s" = %i\n", s); define PRLS(s) printf(#s" = \"%s\"\n", s);

**Expected:** The script's inputs and assumptions match the target.

### 2. makeconst

Run the documented makeconst script with challenge-specific values.

```bash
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

## Placeholders to review

`PRL`, `PRLS`, `EMPTY`, `RUN_LVL`, `BOOT_TIME`, `NEW_TIME`, `OLD_TIME`, `INIT_PROCESS`, `LOGIN_PROCESS`, `USER_PROCESS`, `DEAD_PROCESS`, `ACCOUNTING`, `UT_UNKNOWN`, `UT_LINESIZE`, `UT_NAMESIZE`, `UT_HOSTSIZE`, `UT_IDSIZE`, `UTMP_FILE`, `WTMP_FILE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
