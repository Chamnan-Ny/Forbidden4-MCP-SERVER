# sanitized

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F306AA4361DB4D2`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Web/sanitized/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Web/sanitized/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

You are not going to find a DOMPurify 0day right?

## Concept

You are not going to find a DOMPurify 0day right?

## Objective

Reproduce the documented solution for sanitized and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

DOMPurify uses HTML parser by default, but XHTML parsing allows CDATA so it is possible to use a combination of and CDATA to bypass it. Actual HTML payload should be encoded inside a HTML attribute. To bypass CSP, you need to abuse the page not found fallback route and use that to construct a valid js using url path. It is necessary to clobber window.Page to prevent the js from throwing error. To make a tag load when inserted using innerHTML, the only way is to use . But you can't do that easily

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Web/sanitized/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Web/sanitized/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
