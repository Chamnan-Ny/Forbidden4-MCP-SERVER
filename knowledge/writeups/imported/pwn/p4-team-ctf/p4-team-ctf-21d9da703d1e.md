# pwn02 (pwn 130p, 37 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3C33CA2398A0CA6`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/pwn02/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/pwn02/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

1. Add a book with a short brief The purpose is to create brief that can be enlarged and edited during use-after-free exploitation. 2. Add a best selling book Book to be used as use-after-free victim via The best selling book today section of List output. 3. Enter use-after-free state by deallocating the best selling book Deallocate the best selling book by removing it *two* times. This is due to details of reference counting implementation. 4. Leak libc address by exploiting use-after-free vulnerability Enlarge the brief of first book to reuse the memory chunk of the deallocated best selling book. Leak libc address by overwriting brief pointer of the best selling book with location of .got

## Concept

1. Add a book with a short brief The purpose is to create brief that can be enlarged and edited during use-after-free exploitation. 2. Add a best selling book Book to be used as use-after-free victim via The best selling book today section of List output. 3. Enter use-after-free state by deallocating the best selling book Deallocate the best selling book by removing it *two* times. This is due to details of reference counting implementation. 4. Leak libc address by exploiting use-after-free vulnerability Enlarge the brief of first book to reuse the memory chunk of the deallocated best selling book. Leak libc address by overwriting brief pointer of the best selling book with location of .got

## Objective

Reproduce the documented solution for pwn02 (pwn 130p, 37 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

1. Add a book with a short brief The purpose is to create brief that can be enlarged and edited during use-after-free exploitation. 2. Add a best selling book Book to be used as use-after-free victim via The best selling book today section of List output. 3. Enter use-after-free state by deallocating the best selling book Deallocate the best selling book by removing it *two* times. This is due to details of reference counting implementation. 4. Leak libc address by exploiting use-after-free vuln

**Expected:** output.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/pwn02/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/pwn02/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
