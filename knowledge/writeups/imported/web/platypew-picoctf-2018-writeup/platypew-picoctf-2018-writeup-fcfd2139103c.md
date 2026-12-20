# absolutely relative

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BC9A664A0E6152B`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/absolutely relative/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/absolutely%20relative/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In a filesystem, everything is relative ¯\\\_(ツ)\_/¯. Can you find a way to get a flag from this program? You can find it in /problems/absolutely-relative_1_15eb86fcf5d05ec169cc417d24e02c87 on the shell server. Source.

## Concept

In a filesystem, everything is relative ¯\\\_(ツ)\_/¯. Can you find a way to get a flag from this program? You can find it in /problems/absolutely-relative_1_15eb86fcf5d05ec169cc417d24e02c87 on the shell server. Source.

## Objective

Reproduce the documented solution for absolutely relative and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Reading the source code, the binary wants a file _permission.txt_ with the contents _yes_ in it. Just open the web shell, create the file in a directory which you have write permissions. Run the binary from current directory. This works because the file _flag.txt_ is referenced using an absolute path while the _permission.txt_ is being referenced from your local directory.

Documented artifact:
$ pwd
/home/Platy
$ echo -n "yes" > permissions.txt
$ /problems/absolutely-relative_1_15eb86fcf5d05ec169cc417d24e02c87/absolutely-relative
You have the write permissions.
<REDACTED_FLAG>

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/absolutely relative/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/absolutely%20relative/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
