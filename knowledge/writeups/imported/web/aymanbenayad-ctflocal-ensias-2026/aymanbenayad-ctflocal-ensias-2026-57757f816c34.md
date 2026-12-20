# Power

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BCED78387E4DB98B`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: web/power/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/web/power/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "The concept of admin is so confusing, as no one man should have all that power. http://HOST:PORT (Password bruteforcing is prohibited)" No files were provided.

## Concept

Description: "The concept of admin is so confusing, as no one man should have all that power. http://HOST:PORT (Password bruteforcing is prohibited)" No files were provided.

## Objective

Reproduce the documented solution for Power and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

burpsuite

## Phases

### analysis: Writeup

The challenge starts with a blank web page and no apparent attack vectors. The description mentions an *admin* role, so the first step is to test the /admin endpoint. The request returns an HTTP 302 status code with a redirection to the index page. The objective remains to access the admin interface, but no exploitable endpoint is exposed. At this point, directory fuzzing is the most relevant approach. The fuzzing process reveals a /form endpoint exposing a login page. It is clear that the goal

**Expected:** returns an HTTP 302 status code with a redirection to the index page.

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `web/power/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/web/power/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
