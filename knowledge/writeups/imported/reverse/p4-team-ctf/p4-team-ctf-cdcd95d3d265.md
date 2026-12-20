# re 50 srm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5ACC1BB862809AA`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/re_50_srm/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_50_srm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

The flag is : The valid serial number Download ENG PL We downloaded windows binary and run it. It asks us to enter serial and checks its validity. We disasembled it, and checked content of its DialogFunc. We can clearly see interesting fragment: Different xXX stand for different characters of input - using debugger it's easy to check which variable is which character. Reversing this check took a while, because every comparsion had to be implemented, but when we succeeded, we get valid serial that turned out to be flag: CZ9dmq4c8g9G7bAX PL version Pobieramy windowsową binarkę i uruchamiamy. Prosi ona o podanie serialu i sprawdza jego poprawność. Disasemblujemy ją więc, i patrzymy na zawartośc

## Concept

The flag is : The valid serial number Download ENG PL We downloaded windows binary and run it. It asks us to enter serial and checks its validity. We disasembled it, and checked content of its DialogFunc. We can clearly see interesting fragment: Different xXX stand for different characters of input - using debugger it's easy to check which variable is which character. Reversing this check took a while, because every comparsion had to be implemented, but when we succeeded, we get valid serial that turned out to be flag: CZ9dmq4c8g9G7bAX PL version Pobieramy windowsową binarkę i uruchamiamy. Prosi ona o podanie serialu i sprawdza jego poprawność. Disasemblujemy ją więc, i patrzymy na zawartośc

## Objective

Reproduce the documented solution for re 50 srm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SRM (Reverse, 50p)
- SRM (Reverse, 50p) (command 2)

## Phases

### analysis: SRM (Reverse, 50p)

The flag is : The valid serial number Download ENG PL We downloaded windows binary and run it. It asks us to enter serial and checks its validity. We disasembled it, and checked content of its DialogFunc. We can clearly see interesting fragment: Different xXX stand for different characters of input - using debugger it's easy to check which variable is which character. Reversing this check took a while, because every comparsion had to be implemented, but when we succeeded, we get valid serial tha

```c
if (strlen(v13) != 16
  || v13[0] != 67
  || v25 != 88
  || v13[1] != 90
  || v13[1] + v24 != 155
  || v13[2] != 57
  || v13[2] + v23 != 155
  || v13[3] != 100
  || v22 != 55
  || v14 != 109
  || v21 != 71
  || v15 != 113
  || v15 + v20 != 170
  || v16 != 52
  || v19 != 103
  || v17 != 99
  || v18 != 56 ) {
    // FAIL
  } else {
    // OK
  }
```

### analysis: SRM (Reverse, 50p) (command 2)

The flag is : The valid serial number Download ENG PL We downloaded windows binary and run it. It asks us to enter serial and checks its validity. We disasembled it, and checked content of its DialogFunc. We can clearly see interesting fragment: Different xXX stand for different characters of input - using debugger it's easy to check which variable is which character. Reversing this check took a while, because every comparsion had to be implemented, but when we succeeded, we get valid serial tha

```c
if (strlen(v13) != 16
  || v13[0] != 67
  || v25 != 88
  || v13[1] != 90
  || v13[1] + v24 != 155
  || v13[2] != 57
  || v13[2] + v23 != 155
  || v13[3] != 100
  || v22 != 55
  || v14 != 109
  || v21 != 71
  || v15 != 113
  || v15 + v20 != 170
  || v16 != 52
  || v19 != 103
  || v17 != 99
  || v18 != 56 ) {
    // FAIL
  } else {
    // OK
  }
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/re_50_srm/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_50_srm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
