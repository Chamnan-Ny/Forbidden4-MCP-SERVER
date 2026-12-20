---
id: challenge-restricted-6f0420
name: Restricted
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: misc
triggers: [restricted, general, cyber apocalypse 2023]
tools: [file]
artifacts: [.zip, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-4256520ac394
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Restricted

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-4256520ac394.json` (`TECH-DF7A7511B5748899`)
**Source validation:** `imported`

## When to use

- Restricted
- general
- Cyber Apocalypse 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: In Dockerfile we see there's a system user called restricted: And it has no password. However, it's shell is using rbash or Restricted Bash shell. Now, let's SSH into that user: As you can see, it's pretty restricted. However, there're a lot of ways can bypass that shell. If you Google "rbash escape", you'll find this Gist: That being said, we can use the -t flag in ssh to spawn a bash shell: Although the $SHELL environment variable said it's rbash, we Documented artifact: ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted)-[2023.03.19|14:09:38(HKT)] └> file misc_restricted.zip misc_restricted.zip: Zip archive data, at least v1.0 to extract, compression method=store ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted)-[2023.03.19|14:09:40(HKT)] └> unzip misc_restricted.zip Archive: misc_restricted.zip creating: misc_restricted/ inflating: misc_restricted/Dockerfile inflating: misc_restricted/build_docker.sh creating: misc_re

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:09:54(HKT)] └> ssh -p 31396 restricted@{target_ip} [...] restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $SHELL /bin/rbash restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ env -rbash: env: command not found restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $PATH /home/restricted/.bin ... ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:11:49(HKT

### 2. Find the flag (command 2)

In this challenge, we can download a file: In Dockerfile we see there's a system user called restricted: And it has no password. However, it's shell is using rbash or Restricted Bash shell. Now, let's SSH into that user: As you can see, it's pretty restricted. However, there're a lot of ways can bypass that shell. If you Google "rbash escape", you'll find this Gist: That being said, we can use the -t flag in ssh to spawn a bash shell: Although the $SHELL environment variable said it's rbash, we

```bash
RUN adduser --disabled-password restricted
RUN usermod --shell /bin/rbash restricted
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:09:54(HKT)] └> ssh -p 31396 restricted@{target_ip} [...] restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $SHELL /bin/rbash restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ env -rbash: env: command not found restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $PATH /home/restricted/.bin ... ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:11:49(HKT

## Placeholders to review

`RUN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
