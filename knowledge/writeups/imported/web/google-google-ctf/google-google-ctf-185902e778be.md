# Liencse of this file

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35D688F667B84912`
> Repository: google/google-ctf
> Original path: 2021/quals/web-empty-ls-admin/challenge/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls-admin/challenge/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2021
**Difficulty:** 

## Description

To change the flag Then change the flag in the configs in empty-ls, since those are the configs with the flag. Of course a new deployment of both challenges will be needed.

## Concept

To change the flag Then change the flag in the configs in empty-ls, since those are the configs with the flag. Of course a new deployment of both challenges will be needed.

## Objective

Reproduce the documented solution for Liencse of this file and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag

## Tools

file

## Phases

### flag_recovery: Flag

To change the flag Then change the flag in the configs in empty-ls, since those are the configs with the flag. Of course a new deployment of both challenges will be needed.

```bash
echo -n '<REDACTED_FLAG>' > flag
```

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/web-empty-ls-admin/challenge/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls-admin/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
