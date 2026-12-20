# empires

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A38BB4154676C32`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/redpwn/2021/pwn/empires/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/redpwn/2021/pwn/empires/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

This is a two part challenge. The first part is intended to be a baby challenge, and the challenge environment will have the CTF_CHALLENGE_EASY_MODE environment variable set. For an introduction to SBX, see this post. Note that this challenge was designed to be solvable without setting up your own Chromium build. However, the build data is still provided for completeness. The actual admin bot is run with redpwn/admin-bot. Once you have a shell, the flag is located at /flag-random-string-here.

## Concept

This is a two part challenge. The first part is intended to be a baby challenge, and the challenge environment will have the CTF_CHALLENGE_EASY_MODE environment variable set. For an introduction to SBX, see this post. Note that this challenge was designed to be solvable without setting up your own Chromium build. However, the build data is still provided for completeness. The actual admin bot is run with redpwn/admin-bot. Once you have a shell, the flag is located at /flag-random-string-here.

## Objective

Reproduce the documented solution for empires and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cat out/pwn/args.gn
is_debug=false
git diff HEAD~1 HEAD > ~/ctf-challenge/diff
git log -n 3 > ~/ctf-challenge/log
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./chromium/chrome --enable-blink-features=MojoJS --user-data-dir=/does-not-exist --headless --disable-gpu --remote-debugging-port=$((1024 + $RANDOM % 10000)) $PAYLOAD_URL
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/redpwn/2021/pwn/empires/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/redpwn/2021/pwn/empires/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
