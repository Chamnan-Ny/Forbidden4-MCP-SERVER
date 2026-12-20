# sudhackar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C45D9BE8B35BDD7`
> Repository: ByteBandits/writeups
> Original path: ekoparty-pre-ctf-2015/rev/ekogift/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-pre-ctf-2015/rev/ekogift/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Ekoparty Pre CTF 2015
**Difficulty:** 

## Description

Public ekoparty pre ctf 2015 write-up for sudhackar.

## Concept

Reproduce the documented solution for sudhackar and recover the flag.

## Objective

Reproduce the documented solution for sudhackar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file GIFT.exe
GIFT.exe: PE32 executable (console) Intel 80386 (stripped to external PDB), for MS Windows
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
if (*v3 == 69) {
                // 0x401c2d
                if (*(char *)(g6 + 1) == 75) {
                    // 0x401c33
                    if (*(char *)(g6 + 2) == 79) {
                        // 0x401c39
                        if (*(char *)(g6 + 3) == 123) {
                            // 0x401c3f
                            if (*(char *)(g6 + 4) == 116) {
                                // 0x401c45
                                if (*(char *)(g6 + 5) == 104) {
                                    // 0x401c4b
                                    if (*(char *)(g6 + 6) == 105) {
                                        // 0x401c51
                                        if (*(char *)(g6 + 7) == 115) {
                                            // 0x401c57
                                            if (*(char *)(g6 + 8) == 95) {
                                                // 0x401c5d
                                                if (*(char *)(g6 + 9) == 105) {
                                                    // 0x401c63
                                                    if (*(char *)(g6 + 10) == 115) {
                                                        // 0x401c69
                                                        if (*(char *)(g6 + 11) == 95) {
                                                            // 0x401c6f
                                                            if (*(char *)(g6 + 12) == 97) {
                                                                // 0x401c75
                                                                if (*(char *)(g6 + 13) == 95) {
                                                                    // 0x401c7b
                                                                    if (*(char *)(g6 + 14) == 103) {
                                                                        // 0x401c81
                                                                        if (*(char *)(g6 + 15) == 105) {
                                                                            // 0x401c87
                                                                            if (*(char *)(g6 + 16) == 102) {
                                                                                // 0x401c8d
                                                                                if (*(char *)(g6 + 17) == 116) {
                                                                                    // 0x401c97
                                                                                    if (*(char *)(g6 + 18) == 125) {
                                                                                        // 0x401ca1
                                                                                        printf("Great! your flag is %s\n", v3);
                                                                                    }
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
flag=[69,75,79,1123,116,104,105,115,95,105,115,95,97,95,103,105,102,116,125]
print ''.join(chr(i) for i in flag)
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `ekoparty-pre-ctf-2015/rev/ekogift/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-pre-ctf-2015/rev/ekogift/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
