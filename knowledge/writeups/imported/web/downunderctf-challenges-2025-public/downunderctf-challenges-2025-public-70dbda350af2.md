# mutant

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD5A81437B269655`
> Repository: downunderctf/Challenges_2025_Public
> Original path: web/mutant/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/web/mutant/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

Mutant ============ The JavaScript includes some code that removes elements with length 6 or 8, as well as removing attributes from elements. Because it uses a template innerHTML to check the elements in the payload, we can use a mutation XSS to bypass it as described here. The issue with the payload at that link is that the payload uses mglyph which is blocked by the waf. However, it also tells us that malignmark is an alternative for mglyph, so we can use that instead. We can then replace the JavaScript with a cookie stealer to exfiltrate the cookie back to our domain, for example:

## Concept

Mutant ============ The JavaScript includes some code that removes elements with length 6 or 8, as well as removing attributes from elements. Because it uses a template innerHTML to check the elements in the payload, we can use a mutation XSS to bypass it as described here. The issue with the payload at that link is that the payload uses mglyph which is blocked by the waf. However, it also tells us that malignmark is an alternative for mglyph, so we can use that instead. We can then replace the JavaScript with a cookie stealer to exfiltrate the cookie back to our domain, for example:

## Objective

Reproduce the documented solution for mutant and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `web/mutant/solve/WRITEUP.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/web/mutant/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
