# 500 Internal Server Error

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D4047F89183D740`
> Repository: siunam321/CTF-Writeups
> Original path: TFC-CTF-2024/Web/FUNNY/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TFC-CTF-2024/Web/FUNNY/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** TFC CTF 2024
**Difficulty:** 

## Description

Public tfc ctf 2024 write-up for 500 Internal Server Error.

## Concept

Public tfc ctf 2024 write-up for 500 Internal Server Error.

## Objective

Reproduce the documented solution for 500 Internal Server Error and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, wget, python, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
It worked! The normal `id` command returned `uid=1000(www) gid=1000(www) gr`, while with argument `-u` returned `1000`!

Hmm... Now I wonder which binary we can leverage to exfiltrate the flag.

To see all the binaries in `/usr/bin/`, we can spawn a remote shell inside the Docker container:

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** After finding which binary we can take advantage of, I found the `wget` binary:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Ah ha! We can **use `wget` to write a PHP webshell into a publicly accessible path**!

> Note: There're many more different ways to achieve the same goal.

But wait, where's the publicly accessible path, the webroot of this web application?

In the Apache config file, we can see this:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TFC-CTF-2024/Web/FUNNY/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TFC-CTF-2024/Web/FUNNY/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
