# CTF write-up | My First Blog | TUCTF 2023 | SSTI sandbox bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B77927345313DCA5`
> Repository: Hope0351/CTF-collection
> Original path: 02-web/writeups/medium/ctf-write-up-my-first-blog-tuctf-2023-ssti-sandbox-bypass-ee64b84c7104.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/02-web/writeups/medium/ctf-write-up-my-first-blog-tuctf-2023-ssti-sandbox-bypass-ee64b84c7104.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for CTF write-up | My First Blog | TUCTF 2023 | SSTI sandbox bypass.

## Concept

Reproduce the documented solution for CTF write-up | My First Blog | TUCTF 2023 | SSTI sandbox bypass and recover the flag.

## Objective

Reproduce the documented solution for CTF write-up | My First Blog | TUCTF 2023 | SSTI sandbox bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** {{().__class__}}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ().__class__

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** ()|attr('__class__')

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** ()|attr('\x5f\x5f\x63lass\x5f\x5f')

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** ()|attr('__class__')|attr('__base__')

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** ().__class__.__base__

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `02-web/writeups/medium/ctf-write-up-my-first-blog-tuctf-2023-ssti-sandbox-bypass-ee64b84c7104.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/02-web/writeups/medium/ctf-write-up-my-first-blog-tuctf-2023-ssti-sandbox-bypass-ee64b84c7104.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
