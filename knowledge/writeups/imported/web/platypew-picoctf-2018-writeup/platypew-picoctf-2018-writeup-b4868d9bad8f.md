# in out error

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-41B9D224E1596106`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/in out error/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/in%20out%20error/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you utlize stdin, stdout, and stderr to get the flag from this program? You can also find it in /problems/in-out-error_2_c33e2a987fbd0f75e78481b14bfd15f4 on the shell server

## Concept

Can you utlize stdin, stdout, and stderr to get the flag from this program? You can also find it in /problems/in-out-error_2_c33e2a987fbd0f75e78481b14bfd15f4 on the shell server

## Objective

Reproduce the documented solution for in out error and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Upon running the file in the web shell, we get Rick Roll'd which is mashed up together with the flag. The flag is printed as _stderr_, while the lyrics are printed as _stdout_ Redirect all _stdout_ into _/dev/null_ to only show the flag.

```bash
./in-out-error 1> /dev/null
Please may I have the flag?
<REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG>
```

**Expected:** show the flag.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/in out error/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/in%20out%20error/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
