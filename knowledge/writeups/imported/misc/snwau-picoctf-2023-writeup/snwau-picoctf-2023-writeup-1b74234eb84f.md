# Permissions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DA25219BD458731`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: General Skills/Permissions/Permissions.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/General%20Skills/Permissions/Permissions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

100 points Category: General Skills Tags : #sudo

## Concept

100 points Category: General Skills Tags : #sudo

## Objective

Reproduce the documented solution for Permissions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

vi may be run as a superuser via sudo, so we'll run it using the following command to show us a directory listing of /root as we don't its contents as yet : $ sudo vi /root " ============================================================================ " Netrw Directory Listing (netrw v165) " /root " Sorted by name " Sort sequence: [\/]$,\,\.h$,\.c$,\.cpp$,\~\=\*$,*,\.o$,\.obj$,\.info$,\.swp$ " Quick Help: :help -:go up dir D:delete R:rename s:sort-by x:special " =================================

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `General Skills/Permissions/Permissions.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/General%20Skills/Permissions/Permissions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
