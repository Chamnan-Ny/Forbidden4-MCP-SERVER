# setuid cat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7BFA04258910332`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: Pwn/SpaceIsLessThanIdeal/src/setuid-cat.c
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Pwn/SpaceIsLessThanIdeal/src/setuid-cat.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

* @brief simple script that just directly runs open/read on the flag.

## Concept

* @brief simple script that just directly runs open/read on the flag.

## Objective

Use the documented setuid cat script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- setuid cat
- binary_exploitation

## Phases

### analysis: Review the documented script

* @brief simple script that just directly runs open/read on the flag.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: setuid cat

Run the documented setuid cat script with challenge-specific values.

```c
#include 
#include 
#include 

/**
 * @brief simple script that just directly runs open/read on the flag. 
 */
int main(void) {
    const char *filepath = "/app/flag.txt";
    int fd = open(filepath, 0);
    if (fd  0) {
        write(1, buffer, bytes_read);
    }

    if (bytes_read < 0) {
        write(1, "2 Error reading\n", 14);
    }
    close(fd);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `Pwn/SpaceIsLessThanIdeal/src/setuid-cat.c`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Pwn/SpaceIsLessThanIdeal/src/setuid-cat.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
