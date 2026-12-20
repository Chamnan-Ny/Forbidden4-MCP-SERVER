# Zebda

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4EC59A466F4B5E4`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: web/zebda/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/zebda/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

The challenge runs your input through two programs that read it differently. A Node/Express service sits in front and validates the request, and a Python worker behind it actually runs the job. The idea is to make those two disagree, so the front service sees something harmless while the worker does something else. You have to pull this off in two separate places and combine them. Neither one gets you the flag on its own.

## Concept

The challenge runs your input through two programs that read it differently. A Node/Express service sits in front and validates the request, and a Python worker behind it actually runs the job. The idea is to make those two disagree, so the front service sees something harmless while the worker does something else. You have to pull this off in two separate places and combine them. Neither one gets you the flag on its own.

## Objective

Reproduce the documented solution for Zebda and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting the system policy
- Getting the system policy (command 2)
- The YAML parser difference
- Reading the flag

## Tools

python, file

## Phases

### analysis: Getting the system policy

The middleware refuses reserved names: It only lowercases the slug. The worker normalizes it with Unicode NFKC instead: The fullwidth letters in ｓｙｓｔｅｍ are different code points from the ASCII ones, so toLowerCase() leaves them unchanged and the name passes the reserved check. NFKC then collapses them back to plain system, so the worker gives the project the system policy. Registering a project with the slug ｓｙｓｔｅｍ gets you past the name check while still counting as system on the back end. You

```js
const reservedNames = new Set(["system", "admin"]);
reservedNames.has(slug.toLowerCase());
```

### analysis: Getting the system policy (command 2)

The middleware refuses reserved names: It only lowercases the slug. The worker normalizes it with Unicode NFKC instead: The fullwidth letters in ｓｙｓｔｅｍ are different code points from the ASCII ones, so toLowerCase() leaves them unchanged and the name passes the reserved check. NFKC then collapses them back to plain system, so the worker gives the project the system policy. Registering a project with the slug ｓｙｓｔｅｍ gets you past the name check while still counting as system on the back end. You

```python
unicodedata.normalize("NFKC", slug).casefold()
```

### analysis: The YAML parser difference

js-yaml and PyYAML disagree about what to do when a mapping has two merge keys. Take this manifest: js-yaml 4.1.0 applies the first << and ignores the second, because its merge only fills in keys that are not already set. It ends up with action: translate and an HTTPS source, which passes validation. PyYAML flattens both merge keys and lets the last one win, so it ends up with action: import and source: file:///flag.txt. The middleware forwards the raw text without changing it, so the worker par

Documented artifact:
job:
  <<: {action: translate, source: "https://example.com/dict.json"}
  <<: {action: import, source: "file:///flag.txt"}

### flag_recovery: Reading the flag

1. Send a fullwidth unicode slug to be interpreted as system by the worker and bypass the frontend block: ｓｙｓｔｅｍ 2. Send duplicate << merge keys. When PyYAML merges them it keeps the second one, so we can use action: import to get the flag with the file:// scheme as the source

Documented artifact:
job:
  <<: {action: translate, source: "https://example.com/dict.json"}
  <<: {action: import, source: "file:///flag.txt"}

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `web/zebda/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/zebda/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
