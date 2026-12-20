# Deno9

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CCA53368D49D3FD`
> Repository: infobahnctf/CTF-2025
> Original path: rev/deno9/README.md
> Source: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/rev/deno9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF 2025
**Difficulty:** 

## Description

“+” ← Does this look like an addition operator to you? Hmm… maybe it’s tricking you.

## Concept

“+” ← Does this look like an addition operator to you? Hmm… maybe it’s tricking you.

## Objective

Reproduce the documented solution for Deno9 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
sqlite3 v8_code_cache_v2 "SELECT hex(data) FROM codecache" | xxd -r -p > ./cache_orig.bin
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
deno run --v8-flags=--print-bytecode main.ts
```

## Source

- Repository: `infobahnctf/CTF-2025`
- Path: `rev/deno9/README.md`
- Commit: `4fd49c2a87ef83fbb19d5eb674b149c99a43122d`
- URL: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/rev/deno9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
