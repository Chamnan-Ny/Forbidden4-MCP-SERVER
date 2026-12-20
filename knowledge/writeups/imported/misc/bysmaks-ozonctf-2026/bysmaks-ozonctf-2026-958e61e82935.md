# run backup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6DF689372E87163`
> Repository: bysmaks/OzonCTF-2026
> Original path: misc/sector-b7/deploy/levels/level9.5/run_backup.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/misc/sector-b7/deploy/levels/level9.5/run_backup.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Иначе дочерний shell (/bin/sh) сбросит euid в ruid, и "backup" выполнится от pathuser

## Concept

Иначе дочерний shell (/bin/sh) сбросит euid в ruid, и "backup" выполнится от pathuser

## Objective

Use the documented run backup script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- run backup
- miscellaneous

## Phases

### analysis: Review the documented script

Иначе дочерний shell (/bin/sh) сбросит euid в ruid, и "backup" выполнится от pathuser

**Expected:** The script's inputs and assumptions match the target.

### exploitation: run backup

Run the documented run backup script with challenge-specific values.

```c
#include 
#include 

int main(void) {
    /* Иначе дочерний shell (/bin/sh) сбросит euid в ruid, и "backup" выполнится от pathuser */
    setuid(0);
    setgid(0);
    system("backup");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `misc/sector-b7/deploy/levels/level9.5/run_backup.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/misc/sector-b7/deploy/levels/level9.5/run_backup.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
