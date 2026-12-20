---
id: challenge-what-you-see-is-what-you-git-4aa054
name: what-you-see-is-what-you-git
description: Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ I definitely made a Git repo, but I somehow broke it. Something about not getting a HEAD of myself. Author: matthewa26 Difficulty: Beginner
category: misc
triggers: [what-you-see-is-what-you-git, encoding, buckeyectf 2022]
tools: [file, git]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-0446c2fc72f5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# what-you-see-is-what-you-git

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-0446c2fc72f5.json` (`TECH-FDD14FDCB8FDAD91`)
**Source validation:** `imported`

## When to use

- what-you-see-is-what-you-git
- encoding
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a git repository! Let's check any logs there! Hmm... Nothing? However in the logs/HEAD, there are some commits! Hmm... Looks like the refs/heads/main is missing. Normal git repositroy: Since I have a normal git repository, let's compare both of them. In my normal git repository, the refs/heads/main is a hex value, which is the latest commit hash: However, the challenge's git is missing the latest commit hash! Let's create a new main file before the Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git] └─# unzip what-you-see-is-what-you-git.zip Archive: what-you-see-is-what-you-git.zip creating: what-u-see-is-what-u-git/ inflating: what-u-see-is-what-u-git/flag creating: what-u-see-is-what-u-git/.git/ inflating: what-u-see-is-what-u-git/.git/config creating: what-u-see-is-what-u-git/.git/objects/ inflating: what-u-see-is-what-u-git/.git/HEAD creating: what-u-see-is-what-u-git/.git/info/ creating: w

**Expected:** ┌──(root🌸siunam)-[~/…/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git] └─# git log fatal: your current branch 'main' does not have any commits yet ... ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# cat HEAD ref: refs/heads/main ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# ls -lah refs/heads/ total 8.0K drwxr-xr-x 2 root root 4.0K Nov 5 23:30 . drwxr-xr-x 4 root root 4.0K Nov 4 20:

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a git repository! Let's check any logs there! Hmm... Nothing? However in the logs/HEAD, there are some commits! Hmm... Looks like the refs/heads/main is missing. Normal git repositroy: Since I have a normal git repository, let's compare both of them. In my normal git repository, the refs/heads/main is a hex value, which is the latest commit hash: However, the challenge's git is missing the latest commit hash! Let's create a new main file before the Documented artifact: ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# cat logs/HEAD 0000000000000000000000000000000000000000 30b26c2c7e8d48612cc5f6da4a374e262ccf860c NOT Gent Semaj 1667608995 -0400 commit (initial): Initial commit 30b26c2c7e8d48612cc5f6da4a374e262ccf860c 02417f390d6d72ad68082cd243760461aa3bd42a Shannon's Man 1667609597 -0400 commit: Added Andy Warhol effect to file 7ae8453a76a41d40bdfcc7992175390f70ba9fdf c4681c8d561653cee9ecbea5d5ca562

**Expected:** ┌──(root🌸siunam)-[~/…/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git] └─# git log fatal: your current branch 'main' does not have any commits yet ... ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# cat HEAD ref: refs/heads/main ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# ls -lah refs/heads/ total 8.0K drwxr-xr-x 2 root root 4.0K Nov 5 23:30 . drwxr-xr-x 4 root root 4.0K Nov 4 20:

### 3. Find the flag (command 3)

In this challenge, we can download a file: It's a git repository! Let's check any logs there! Hmm... Nothing? However in the logs/HEAD, there are some commits! Hmm... Looks like the refs/heads/main is missing. Normal git repositroy: Since I have a normal git repository, let's compare both of them. In my normal git repository, the refs/heads/main is a hex value, which is the latest commit hash: However, the challenge's git is missing the latest commit hash! Let's create a new main file before the Documented artifact: ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# cat logs/HEAD 0000000000000000000000000000000000000000 30b26c2c7e8d48612cc5f6da4a374e262ccf860c NOT Gent Semaj 1667608995 -0400 commit (initial): Initial commit 30b26c2c7e8d48612cc5f6da4a374e262ccf860c 02417f390d6d72ad68082cd243760461aa3bd42a Shannon's Man 1667609597 -0400 commit: Added Andy Warhol effect to file 7ae8453a76a41d40bdfcc7992175390f70ba9fdf c4681c8d561653cee9ecbea5d5ca562

**Expected:** ┌──(root🌸siunam)-[~/…/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git] └─# git log fatal: your current branch 'main' does not have any commits yet ... ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# cat HEAD ref: refs/heads/main ┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git] └─# ls -lah refs/heads/ total 8.0K drwxr-xr-x 2 root root 4.0K Nov 5 23:30 . drwxr-xr-x 4 root root 4.0K Nov 4 20:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
