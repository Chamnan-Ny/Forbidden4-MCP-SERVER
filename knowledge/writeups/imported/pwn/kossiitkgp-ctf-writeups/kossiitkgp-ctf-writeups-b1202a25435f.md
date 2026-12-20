# Biscuits

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABDFBFE6CE3CE19C`
> Repository: kossiitkgp/ctf-writeups
> Original path: BITSCTF/pwn/bisuits/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/pwn/bisuits/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** BITSCTF
**Difficulty:** 

## Description

Public bitsctf write-up for Biscuits.

## Concept

Reproduce the documented solution for Biscuits and recover the flag.

## Objective

Reproduce the documented solution for Biscuits and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, pwntools, gdb, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./solve | ./main
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
for i in {0..500};do ./solve $i | nc {target_ip} 6000 ; done
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
...
Guess the cookie: Correct! The cookie was: Speculoos
Guess the cookie: Correct! The cookie was: Peanut Butter
Guess the cookie: Correct! The cookie was: Pinwheel Cookie
Guess the cookie: Correct! The cookie was: Gingerbread
Guess the cookie: Correct! The cookie was: Shortcake
Guess the cookie: Correct! The cookie was: Palmier
Congrats!
Flag: <REDACTED_FLAG>
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
gef➤  x/s (char**)(cookies)
0x555555557008:	"Chocolate Chip"
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `BITSCTF/pwn/bisuits/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/pwn/bisuits/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
