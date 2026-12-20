# re 50 dmd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FBBF538ADA3F34C0`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/re_50_dmd/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_50_dmd/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

Flag is : The valid input Download ENG PL We downloaded the program and started analysing it with help of disasembler. Skipping boring parts, most important part of program was looking like: We just concatenated all hash characters and got to: <REDACTED_HASH> This is equal to md5("<REDACTED_HASH>"), so that's what the flag is. Interesting fact, that text is also equal to md5(md5("grape")), so that's probably how task authors generated that hash. PL version Pobieramy program i analizujemy go za pomocą disasemblera. Żeby nie przedłużać, widać najważniejsze miejsce programu od razu: Po zebraniu wszystkich znaków, otrzymujemy <REDACTED_HASH> Jes

## Concept

Flag is : The valid input Download ENG PL We downloaded the program and started analysing it with help of disasembler. Skipping boring parts, most important part of program was looking like: We just concatenated all hash characters and got to: <REDACTED_HASH> This is equal to md5("<REDACTED_HASH>"), so that's what the flag is. Interesting fact, that text is also equal to md5(md5("grape")), so that's probably how task authors generated that hash. PL version Pobieramy program i analizujemy go za pomocą disasemblera. Żeby nie przedłużać, widać najważniejsze miejsce programu od razu: Po zebraniu wszystkich znaków, otrzymujemy <REDACTED_HASH> Jes

## Objective

Reproduce the documented solution for re 50 dmd and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- dMd (Reverse, 50p)
- dMd (Reverse, 50p) (command 2)

## Phases

### analysis: dMd (Reverse, 50p)

Flag is : The valid input Download ENG PL We downloaded the program and started analysing it with help of disasembler. Skipping boring parts, most important part of program was looking like: We just concatenated all hash characters and got to: <REDACTED_HASH> This is equal to md5("<REDACTED_HASH>"), so that's what the flag is. Interesting fact, that text is also equal to md5(md5("grape")), so that's probably how task authors generated that hash. PL version Pobie

```c
int main() {
  // ...
  input = md5(input);
  // ...
  if (input[0] != 55
   || input[1] != 56
   || input[2] != 48
   || input[3] != 52
   || input[4] != 51
   || input[5] != 56
   || input[6] != 100
   || input[7] != 53
   || input[8] != 98
   || input[9] != 54
   || input[10] != 101
   || input[11] != 50
   || input[12] != 57
   || input[13] != 100
   || input[14] != 98
   || input[15] != 48
   || input[16] != 56
   || input[17] != 57
   || input[18] != 56
   || input[19] != 98
   || input[20] != 99
   || input[21] != 52
   || input[22] != 102
   || input[23] != 48
   || input[24] != 50
   || input[25] != 50
   || input[26] != 53
   || input[27] != 57
   || input[28] != 51
   || input[29] != 53
   || input[30] != 99
   || input[31] != 48 ) {
        // FAIL
    } else {
        // OK
    }
}
```

### analysis: dMd (Reverse, 50p) (command 2)

Flag is : The valid input Download ENG PL We downloaded the program and started analysing it with help of disasembler. Skipping boring parts, most important part of program was looking like: We just concatenated all hash characters and got to: <REDACTED_HASH> This is equal to md5("<REDACTED_HASH>"), so that's what the flag is. Interesting fact, that text is also equal to md5(md5("grape")), so that's probably how task authors generated that hash. PL version Pobie

```c
int main() {
  // ...
  input = md5(input);
  // ...
  if (input[0] != 55
   || input[1] != 56
   || input[2] != 48
   || input[3] != 52
   || input[4] != 51
   || input[5] != 56
   || input[6] != 100
   || input[7] != 53
   || input[8] != 98
   || input[9] != 54
   || input[10] != 101
   || input[11] != 50
   || input[12] != 57
   || input[13] != 100
   || input[14] != 98
   || input[15] != 48
   || input[16] != 56
   || input[17] != 57
   || input[18] != 56
   || input[19] != 98
   || input[20] != 99
   || input[21] != 52
   || input[22] != 102
   || input[23] != 48
   || input[24] != 50
   || input[25] != 50
   || input[26] != 53
   || input[27] != 57
   || input[28] != 51
   || input[29] != 53
   || input[30] != 99
   || input[31] != 48 ) {
        // FAIL
    } else {
        // OK
    }
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/re_50_dmd/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_50_dmd/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
