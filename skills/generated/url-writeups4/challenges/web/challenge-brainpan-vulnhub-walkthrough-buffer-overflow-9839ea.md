---
id: challenge-brainpan-vulnhub-walkthrough-buffer-overflow-9839ea
name: BrainPan — Vulnhub Walkthrough(Buffer Overflow)
description: > Source: https://medium.com/@shiva5856/brainpan-vulnhub-walkthrough-buffer-overflow-c091cc1c5cfb [Buffer Overflow](https://medium-com.translate.goog/tag/buffer-overflow?source=post_page---header_tags--c091cc1c5cfb------------------------------------------&_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en) [Vulnhub](https://medium-com.translate.goog/tag/vulnhub?source=post_page---header_tags--c091cc1c5cfb------------------------------------------&_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en) [Beginners Guide](https://medium-com.translate.goog/tag/beginners-guide?source=post_page---header_tags--c091cc1c5cfb------
category: web
triggers: [brainpan vulnhub walkthrough buffer overflow, web, brainpan, vulnhub, walkthrough, buffer, overflow]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-18a0e177a715
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# BrainPan — Vulnhub Walkthrough(Buffer Overflow)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-18a0e177a715.json` (`TECH-5964A279A3805C30`)
**Source validation:** `imported`

## When to use

- BrainPan — Vulnhub Walkthrough(Buffer Overflow)
- web

## Steps

### 1. Brainpan Walkthrough

Download **Link:** [https://www.vulnhub.com/entry/brainpan-1,51/](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://www.vulnhub.com/entry/brainpan-1,51/) 1. Download the Brainpan VM from above link and provision it as a VM. Open Brainpan and set Network Adapter to NAT. Press enter or click to view image in full size 2\. Let’s try to find the IP of this machine using arp-scan. Below, we can see that the IP address is discovered to be 192.168.113.130. **Command: arp-scan — interface=eth0 — localnet** Press enter or click to view image in full size 3\. Perform an nmap scan on this. Below are the results of the nmap scan, where port 9999 and http running on 10000 were detected.

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
