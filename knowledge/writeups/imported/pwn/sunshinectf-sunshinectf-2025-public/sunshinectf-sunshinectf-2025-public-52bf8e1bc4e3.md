# drop groups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F47C2CF23D4C079`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: Pwn/SpaceIsLessThanIdeal/src/drop-groups.c
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Pwn/SpaceIsLessThanIdeal/src/drop-groups.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

* @brief Yeah this is stupid, but drops the supplementary groups. UID/GID is correct, but the extra groups include things like "root".
 * This is because socat is freaking out this year and wants more permissions than su itself allows in order to get the pty to work

## Concept

* @brief Yeah this is stupid, but drops the supplementary groups. UID/GID is correct, but the extra groups include things like "root".
 * This is because socat is freaking out this year and wants more permissions than su itself allows in order to get the pty to work

## Objective

Use the documented drop groups script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- drop groups
- binary_exploitation

## Tools

socat

## Phases

### analysis: Review the documented script

* @brief Yeah this is stupid, but drops the supplementary groups. UID/GID is correct, but the extra groups include things like "root".
 * This is because socat is freaking out this year and wants more permissions than su itself allows in order to get the pty to work

**Expected:** The script's inputs and assumptions match the target.

### exploitation: drop groups

Run the documented drop groups script with challenge-specific values.

```c
#include 
#include 
#include 

/**
 * @brief Yeah this is stupid, but drops the supplementary groups. UID/GID is correct, but the extra groups include things like "root".
 * This is because socat is freaking out this year and wants more permissions than su itself allows in order to get the pty to work
 */
int main() {
    if (setgroups(0, NULL) == -1) {
        write(1, "0 Error\n", 9);
        return 1;
    }
    system("/app/fake-term.sh");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `Pwn/SpaceIsLessThanIdeal/src/drop-groups.c`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Pwn/SpaceIsLessThanIdeal/src/drop-groups.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
