# cmake putc helper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F738665B22354D0`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/tools/cmake_putc_helper.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/cmake_putc_helper.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

* Converts a decimal ascii code into a character which will then be printed to
 * stdout.
 *
 * Required by CMake backend since CMake does not handle binary data well.

## Concept

* Converts a decimal ascii code into a character which will then be printed to
 * stdout.
 *
 * Required by CMake backend since CMake does not handle binary data well.

## Objective

Use the documented cmake putc helper script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- cmake putc helper
- miscellaneous

## Phases

### analysis: Review the documented script

* Converts a decimal ascii code into a character which will then be printed to
 * stdout.
 *
 * Required by CMake backend since CMake does not handle binary data well.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: cmake putc helper

Run the documented cmake putc helper script with challenge-specific values.

```c
#include 
#include 
#include 

/**
 * Converts a decimal ascii code into a character which will then be printed to
 * stdout.
 *
 * Required by CMake backend since CMake does not handle binary data well.
 */
int main(int argc, char const** argv) {
  if (2 != argc) {
    fprintf(stderr, "Usage: putc \n");
    return EXIT_FAILURE;
  }

  char const* decimal_ascii_code = argv[1];
  int const ascii_code = atoi(decimal_ascii_code);

  if ((ascii_code  UINT8_MAX)) {
    fprintf(stderr, "Invalid ascii code %d\n", ascii_code);
    return EXIT_FAILURE;
  }

  fprintf(stdout, "%c", ascii_code);
  return EXIT_SUCCESS;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/tools/cmake_putc_helper.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/cmake_putc_helper.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
