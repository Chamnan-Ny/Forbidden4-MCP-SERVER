---
id: challenge-textual-50808f
name: textual
description: Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ I made a LaTeX to HTML converter. Why? Because I believe in more than WYSIWYG. Don't worry though, it's totally safe! https://textual.chall.pwnoh.io Author: v0rtex Difficulty: Beginner
category: web
triggers: [textual, general, buckeyectf 2022]
tools: [file, docker]
artifacts: [.zip, .yml, .json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-32bfb6e7bd90
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# textual

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-32bfb6e7bd90.json` (`TECH-BC313D889ACA2429`)
**Source validation:** `imported`

## When to use

- textual
- general
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: flag.tex: Looks like we need to cat this file to get the flag. Home page: Hmm... LaTeX to HTML. Let's google about LaTeX exploit! This blog looks good for us: Now, since we know the flag file is flag.tex, we can use this payload to extract it! We got the flag! Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Web/textual] └─# file textual.zip textual.zip: Zip archive data, at least v1.0 to extract, compression method=store ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Web/textual] └─# unzip textual.zip Archive: textual.zip creating: static/ creating: static/stylesheets/ inflating: static/stylesheets/main.css inflating: static/index.html inflating: Dockerfile inflating: docker-compose.yml inflating: index.js inflating: jail.cfg inflating: package-lock.json inflating: package.json inflating: run.sh inflating: flag.tex

### 2. Find the flag (command 2)

In this challenge, we can download a file: flag.tex: Looks like we need to cat this file to get the flag. Home page: Hmm... LaTeX to HTML. Let's google about LaTeX exploit! This blog looks good for us: Now, since we know the flag file is flag.tex, we can use this payload to extract it! We got the flag! Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Web/textual] └─# cat flag.tex \<REDACTED_FLAG> \<REDACTED_FLAG> \<REDACTED_FLAG> \date{November, 2022} \<REDACTED_FLAG> \maketitle \<REDACTED_FLAG> Nobody is ever going to be able to see this document, so it's a good thing I decided to hide the flag in here! $<REDACTED_FLAG>$ \<REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
