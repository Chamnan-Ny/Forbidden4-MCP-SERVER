# gitresethard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-472711F3CB8F0AE4`
> Repository: LosFuzzys/GlacierCTF2025_writeups
> Original path: misc/gitresethard/solution/WRITEUP.md
> Source: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/misc/gitresethard/solution/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

https://ecomaikgolf.com/posts/0014-glacierctf2025---gitresethard/ gitresethard is a simple misc challenge I authored in GlacierCTF 2025. Hours before the CTF ends, the challenge had 166 solves. In this challenge you receive a tarball containing the "disk" that hosted a git repository where a malicious employee did a git reset hard and a git push force. The task of the challenge is to recover a missing commit. This challenge is not that security-oriented, initially it was something different and then it was re-purposed into a beginner git/misc challenge. First we untar the file we got and we see it is a git barebone repo: As that is a git repo, one can query for dangling commits on the repo via git fsck --lost-found --full: Them, with the danbling commit, you can see its diff: And we see a command on the matching commit, we run it and outputs This was to avoid a simple grep or similar. I

## Concept

https://ecomaikgolf.com/posts/0014-glacierctf2025---gitresethard/ gitresethard is a simple misc challenge I authored in GlacierCTF 2025. Hours before the CTF ends, the challenge had 166 solves. In this challenge you receive a tarball containing the "disk" that hosted a git repository where a malicious employee did a git reset hard and a git push force. The task of the challenge is to recover a missing commit. This challenge is not that security-oriented, initially it was something different and then it was re-purposed into a beginner git/misc challenge. First we untar the file we got and we see it is a git barebone repo: As that is a git repo, one can query for dangling commits on the repo via git fsck --lost-found --full: Them, with the danbling commit, you can see its diff: And we see a command on the matching commit, we run it and outputs This was to avoid a simple grep or similar. I

## Objective

Reproduce the documented solution for gitresethard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, openssl, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
repo/objects/f9/
repo/objects/f9/18954e0094e965c5cce7e06837764258fc267f
repo/objects/f9/e055723842f05609b1754a9b8facb23dacea13
repo/objects/fa/
repo/objects/fa/455611d217077539410a514588cfc899dd5a17
repo/objects/fb/
repo/objects/fb/a80f10872080f0d01b095c2bf80189006b324c
repo/objects/fc/
repo/objects/fc/01fe4cdf875664f2cb4d8f1b91b4745d0e5493
repo/objects/fc/80e3eea1cc7f7cd46cc2ab0838d2bc45bb9562
repo/objects/fc/b7012c41376c02141982cb9cba560e439e20ce
repo/objects/ff/
repo/objects/ff/4f0ffb8da68f19ca727eb20c2f10a2b990773c
repo/objects/info/
repo/objects/pack/
repo/refs/
repo/refs/heads/
repo/refs/heads/main
repo/refs/tags/

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [ecomaikgolf@laptop ../gitresethard/repo/]$ git fsck --lost-found --full
Checking ref database: 100% (1/1), done.
Checking object directories: 100% (256/256), done.
dangling commit 6a81c76ebba614823433d7caf0ea7e523a998fcb

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** [ecomaikgolf@laptop ../gitresethard/repo/]$ git fsck --lost-found --full
commit 6a81c76ebba614823433d7caf0ea7e523a998fcb
Author: Kevin Saiger 
Date:   Wed Jul 23 20:39:34 2025 +0200

    leaving a shit in the carpet

diff --git a/carpet/shit b/carpet/shit
new file mode 100755
index 000000000000..8be5575f5ff1
--- /dev/null
+++ b/carpet/shit
@@ -0,0 +1,3 @@
+#!/bin/bash
+
+openssl enc -d -aes-256-cbc -pbkdf2 -pass pass:tJnAQZQF2bKx4 -in <(base64 -d <(echo "U2FsdGVkX18liMZqk4AiqSRX5HZpfrnZAmrfRaS1UztVewZqjgX1wTHCNNj2H5crA/0VUhBXMk9bo/N/lKfFPQ==")) -A -out -
~

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```py
os.system("tar xvf repo.tar.gz")
os.system("git config --global --add safe.directory /app/repo")
os.chdir("repo/")
cmd = "git show $(git fsck --lost-found --full 2>&1 | tail -n 1 | cut -d' ' -f 3) | tail -n 1 | cut -d'+' -f 2 | bash"
out = subprocess.check_output(cmd, shell=True)

f = find_flag(out)
if f is not None:
    log.success(f)
    exit(0)
else:
    exit(1)
```

## Source

- Repository: `LosFuzzys/GlacierCTF2025_writeups`
- Path: `misc/gitresethard/solution/WRITEUP.md`
- Commit: `ee0cb9a353191591eb6ca5af1d81dcc05e15ab94`
- URL: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/misc/gitresethard/solution/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
