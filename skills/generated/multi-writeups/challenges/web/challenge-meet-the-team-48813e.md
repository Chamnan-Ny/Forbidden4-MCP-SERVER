---
id: challenge-meet-the-team-48813e
name: Meet the team
description: We have to recover the list! Again we can use webctf to find hints: But nope! Time to go deeper! .git/logs/, also nothing. How about .git/logs/HEAD?
category: web
triggers: [meet the team, general, unknown, meet, team]
tools: [git]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-72b084c63bd4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Meet the team

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-72b084c63bd4.json` (`TECH-59924F2E8B28AE74`)
**Source validation:** `imported`

## When to use

- Meet the team
- general
- Unknown

## Steps

### 1. Page

We have to recover the list! Again we can use webctf to find hints: But nope! Time to go deeper! .git/logs/, also nothing. How about .git/logs/HEAD? Documented artifact: 0000000000000000000000000000000000000000 1142cc3145fdba8d9eb8f9c9e7ee79bdfda64d9a Leo Rison 1614124430 -0500 commit (initial): Added initial assets and landing page 1142cc3145fdba8d9eb8f9c9e7ee79bdfda64d9a 87b17a86409582c162e260795afdf104dc1d46b1 Leo Rison 1614124968 -0500 commit: Added the Meet The Team page 87b17a86409582c162e260795afdf104dc1d46b1 8e9e7afad5d1f7c6c3dcf322a3a94aeebc1e0073 Leo Rison 1614125173 -0500 commit: Management said I need to remove the team details so I redacted that page and added it to robots.txt 8e9e7afad5d1f7c6c3dcf322a3a94aeebc1e0073 87b17a86409582c162e260795afdf104dc1d46b1 Leo Rison 1614125488 -0500 checkout: moving from master to 87b17a 87b17a86409582c162e260795afdf104dc1d46b1 0780dea9ede681b1e4276d74740bb11056d97c39 Leo Rison 1614125881 -0500 commit: Management said I need to remove the

**Expected:** webctf https://constellations.page/meet-the-team.html ============= COMMENTS ============= [+] 1 : Vela, can we please stop sharing our version control software out on the public internet? <---- [+] 2 : Bootstrap core CSS [+] 3 : Custom fonts for this template [+] 4 : Custom styles for this template [+] 5 : Navigation [+] 6 : Header [+] 7 : About Section [+] 8 : Contact Section [+] 9 : Footer [+] 10 : Bootstrap core JavaScript [+] 11 : Plugin JavaScript [+] 12 : Custom scripts for this template 

### 2. Page (command 2)

We have to recover the list! Again we can use webctf to find hints: But nope! Time to go deeper! .git/logs/, also nothing. How about .git/logs/HEAD? Documented artifact: 1142cc3145fdba8d9eb8f9c9e7ee79bdfda64d9a 4c88ac1c56fe228267cf415c3ef87d7c3b8abd60 Leo Rison 1614125972 -0500 commit: Added the Meet The Team page

**Expected:** webctf https://constellations.page/meet-the-team.html ============= COMMENTS ============= [+] 1 : Vela, can we please stop sharing our version control software out on the public internet? <---- [+] 2 : Bootstrap core CSS [+] 3 : Custom fonts for this template [+] 4 : Custom styles for this template [+] 5 : Navigation [+] 6 : Header [+] 7 : About Section [+] 8 : Contact Section [+] 9 : Footer [+] 10 : Bootstrap core JavaScript [+] 11 : Plugin JavaScript [+] 12 : Custom scripts for this template 

### 3. Dumping

I used this tool, specificaly gitdumper.sh:

```bash
cd git; cd .git; git log

commit 4c88ac1c56fe228267cf415c3ef87d7c3b8abd60
Author: Leo Rison 
Date: Tue Feb 23 18:53:50 2021 -0500

    Added the Meet The Team page
```

**Expected:** gitdumper.sh https://constellations.page/.git/ git

### 4. Dumping (command 2)

I used this tool, specificaly gitdumper.sh: Documented artifact: <REDACTED_FLAG> -->

**Expected:** gitdumper.sh https://constellations.page/.git/ git

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
