# Challenge: Baby Steps — DevTools or Bust

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8932B6A7DDA35A74`
> Repository: securinets-enit/cat-the-flag2
> Original path: web_challenges/challenge1_baby_steps/README.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/web_challenges/challenge1_baby_steps/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Find the flag being quietly loaded by the page.

## Concept

Find the flag being quietly loaded by the page.

## Objective

Find the flag being quietly loaded by the page.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# Build
docker build -t baby-steps .

# Run
docker run --rm -p 8080:80 baby-steps

# Open
# http://localhost:8080/
```

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `web_challenges/challenge1_baby_steps/README.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/web_challenges/challenge1_baby_steps/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
