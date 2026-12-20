# Challenge: Baby Steps — Challenge Summary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE6B2D7A171F8B6C`
> Repository: securinets-enit/cat-the-flag2
> Original path: web_challenges/challenge1_baby_steps/CHALLENGE_SUMMARY.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/web_challenges/challenge1_baby_steps/CHALLENGE_SUMMARY.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Category: Web-Exploitation Difficulty: Easy Points: 100

## Concept

Category: Web-Exploitation Difficulty: Easy Points: 100

## Objective

Reproduce the documented solution for Challenge: Baby Steps — Challenge Summary and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# From this challenge directory
# Build image
docker build -t baby-steps .

# Run container on port 8080
docker run --rm -p 8080:80 --name baby-steps baby-steps

# Open in browser
# http://localhost:8080/
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
# Rebuild without cache to reflect changes
docker rm -f baby-steps 2>/dev/null || true
docker build --no-cache -t baby-steps .
docker run --rm -p 8080:80 --name baby-steps baby-steps
```

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `web_challenges/challenge1_baby_steps/CHALLENGE_SUMMARY.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/web_challenges/challenge1_baby_steps/CHALLENGE_SUMMARY.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
