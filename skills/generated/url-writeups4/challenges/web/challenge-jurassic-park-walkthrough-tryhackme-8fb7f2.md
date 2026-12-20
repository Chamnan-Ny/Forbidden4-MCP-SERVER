---
id: challenge-jurassic-park-walkthrough-tryhackme-8fb7f2
name: JURASSIC PARK WALKTHROUGH : TRYHACKME
description: > Source: https://medium.com/@rizzziom/jurassic-park-walkthrough-tryhackme-83b1a7201802 [Ctf](https://medium-com.translate.goog/tag/ctf?source=post_page---header_tags--83b1a7201802------------------------------------------&_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en) [Ctf Writeup](https://medium-com.translate.goog/tag/ctf-writeup?source=post_page---header_tags--83b1a7201802------------------------------------------&_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en) [Tryhackme](https://medium-com.translate.goog/tag/tryhackme?source=post_page---header_tags--83b1a7201802------------------------------------------&_
category: web
triggers: [jurassic park walkthrough tryhackme, web, jurassic, park, walkthrough, tryhackme]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-83bd6196b7c8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JURASSIC PARK WALKTHROUGH : TRYHACKME

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-83bd6196b7c8.json` (`TECH-BB0086CC74907287`)
**Source validation:** `imported`

## When to use

- JURASSIC PARK WALKTHROUGH : TRYHACKME
- web

## Steps

### 1. SCANNING

I performed an **nmap** aggressive scan to find open ports, service info and script scan results on the target. Press enter or click to view image in full size The target had only 2 ports open: * Port 80 : http * Port 22 : ssh

**Expected:** Section objective confirmed.

### 2. FOOTHOLD

I accessed the web application through my browser. Press enter or click to view image in full size I clicked on the _online shop_ and was given an option to select a package. Press enter or click to view image in full size I clicked on a package and noticed that the package details was being fetched using the **id** parameter. I tried adding a **’** to see how the application behaved to it. Press enter or click to view image in full size It instantly triggered an error. Press enter or click to view image in full size Scrolling to the bottom of the page revealed a challenge. Press enter or click to view image in full size I then fuzzed for files in the web application and found _robots.txt_ t

**Expected:** Section objective confirmed.

### 3. PRIVILEGE ESCALATION

I then looked at me **sudo** privileges and found that I was allowed to run **scp** as root. Press enter or click to view image in full size My directory also contained a _bash_history_ file which would contain a log of commands entered on the terminal. Press enter or click to view image in full size Viewing the _bash_history_ file revealed the third flag. I also got a hint of the location of the fifth flag. Press enter or click to view image in full size I copied the _shadow_ file to see if it had the root password hash. Press enter or click to view image in full size Press enter or click to view image in full size I then visited **GTFOBins** and found a way to exploit the **sudo** privileg

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
