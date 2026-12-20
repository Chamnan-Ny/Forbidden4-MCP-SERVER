# jnotes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-076FAF5C03534908`
> Repository: DiceGang/dicectf-2023-challenges
> Original path: web/jnotes/SOLUTION.md
> Source: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/web/jnotes/SOLUTION.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Dicectf 2023 Challenges
**Difficulty:** 

## Description

the basic idea: smuggle flag cookie into notes cookie, use XSS to read the rendered contents on the page jetty webserver does weird shit with cookie parsing. if a cookie starts with an open quote, it will continue reading the cookie string until it reaches an end quote we can abuse this to smuggle the flag cookie into the note cookie and get it to render on the page e.g. if we have 3 cookies: note="a flag=<REDACTED_FLAG> end=b" and the browser sends the cookie header: note="a; flag=<REDACTED_FLAG>; end=b"; jetty will parse it as a single cookie: note=a; flag=<REDACTED_FLAG>; end=b" So, the idea is to use our XSS to tamper with the cookies, but the problem is - how do we get the cookies to be in that order? we need to abuse chrome's cookie ordering behavior to smuggle it correctly! chrome orders cookies by longest path length first, then least recently updated first. We can figure this ou

## Concept

the basic idea: smuggle flag cookie into notes cookie, use XSS to read the rendered contents on the page jetty webserver does weird shit with cookie parsing. if a cookie starts with an open quote, it will continue reading the cookie string until it reaches an end quote we can abuse this to smuggle the flag cookie into the note cookie and get it to render on the page e.g. if we have 3 cookies: note="a flag=<REDACTED_FLAG> end=b" and the browser sends the cookie header: note="a; flag=<REDACTED_FLAG>; end=b"; jetty will parse it as a single cookie: note=a; flag=<REDACTED_FLAG>; end=b" So, the idea is to use our XSS to tamper with the cookies, but the problem is - how do we get the cookies to be in that order? we need to abuse chrome's cookie ordering behavior to smuggle it correctly! chrome orders cookies by longest path length first, then least recently updated first. We can figure this ou

## Objective

Reproduce the documented solution for jnotes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
document.cookie = `note="a; path=//`; // use double slash path to get it to appear at start (longest path)
document.cookie = `end=ok;"`; // last cookie (most recently updated)
w = window.open('https://jnotes.mc.ax//')

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
note="a; note=Hello+world%21; flag=<REDACTED_FLAG>; end=b"

## Source

- Repository: `DiceGang/dicectf-2023-challenges`
- Path: `web/jnotes/SOLUTION.md`
- Commit: `938afcc0a09a2bebedd5d1c18d13b363ff1d54c7`
- URL: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/web/jnotes/SOLUTION.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
