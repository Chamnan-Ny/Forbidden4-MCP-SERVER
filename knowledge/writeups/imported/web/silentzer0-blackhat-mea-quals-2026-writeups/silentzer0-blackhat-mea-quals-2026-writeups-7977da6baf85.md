# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D07470A6F8F9CED9`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: web/dead-drop/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/web/dead-drop/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Imported HTML.

## Concept

Reproduce the documented solution for Imported HTML and recover the flag.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
An empty conditional block — content rendered only for the courier. That is where the flag lives, and it turns out to be a hidden `

` carrying it in `value`.

---

## The CSS filter

First instinct: CSS-based exfiltration with `background-image: url(/px/1?…)`. Blocked:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Probing the boundaries shows it is a **real CSS parser**, not a regex:

| construct | verdict |
| --- | --- |
| `url(a)`, `URL(a)` | rejected |
| `\75 rl(/px/1)` (escaped ident) | rejected — so not naive string matching |
| `image-set()`, `-webkit-image-set()` | rejected |
| `src()`, `image()`, `cross-fade()` | rejected |
| `element()`, `paint()`, `attr()` | rejected |
| `@import`, `@font-face`, `behavior` | rejected |
| `[attr^="…"]`, plain selectors | **accepted** |

Selectors survive; anything that can issue a network request does not.

### Escaping the parser

The theme is injected verbatim into a dedicated `

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
/*

*/

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `web/dead-drop/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/web/dead-drop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
