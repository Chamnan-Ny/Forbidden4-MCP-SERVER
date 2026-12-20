# AdultCSP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5204EBD7A98B161D`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/DiceCTF/2021/pwn/AdultCSP/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/DiceCTF/2021/pwn/AdultCSP/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

I've decided to a bit of dev work on my chrome instance. I'm not sure if it's very secure though, can you give it a look? Some relevant files: ~/chromium/src (ctf) $ git log -10 > log.txt ~/chromium/src (ctf) $ git diff 36207b9a431a90704bec616b9f6b972ec85db777 72ef15b02c86efcf5c4a0c7b1134bcbb928143f6 > diff.txt Setting up a Build Deployment Files Admin Bot The admin bot has a timeout of 20 seconds. The reference solution runs in around 10 seconds against remote. The flag is stored at ./flag-$(openssl rand -hex 16)

## Concept

I've decided to a bit of dev work on my chrome instance. I'm not sure if it's very secure though, can you give it a look? Some relevant files: ~/chromium/src (ctf) $ git log -10 > log.txt ~/chromium/src (ctf) $ git diff 36207b9a431a90704bec616b9f6b972ec85db777 72ef15b02c86efcf5c4a0c7b1134bcbb928143f6 > diff.txt Setting up a Build Deployment Files Admin Bot The admin bot has a timeout of 20 seconds. The reference solution runs in around 10 seconds against remote. The flag is stored at ./flag-$(openssl rand -hex 16)

## Objective

Reproduce the documented solution for AdultCSP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

openssl, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
~/chromium/src (ctf) $ cat out/Default/args.gn
# Set build arguments here. See `gn help buildargs`.
is_debug=false

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ~/chromium/src (ctf) $ sha1sum out/Default/chrome
a941d8692603dba7c75bb1330cc25b04e2882faa  out/Default/chrome

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./chromium/chrome --enable-blink-features=MojoJS --user-data-dir=/does-not-exist --headless --disable-gpu --remote-debugging-port=9222 $URL
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/DiceCTF/2021/pwn/AdultCSP/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/DiceCTF/2021/pwn/AdultCSP/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
