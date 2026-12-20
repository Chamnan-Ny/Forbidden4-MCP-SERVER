# The Phish 01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD7AA2A3E2125472`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Phish 01.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Phish%2001.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** EACAS
**Difficulty:** 

## Description

Our email gateway flagged a suspicious message after the breach had already occurred. It was sent to Ahmad Mansour, a senior systems administrator with elevated privileges to the billing infrastructure. The email appeared to come from the internal IT department, urging Ahmad to install a "Critical Server Update" immediately. He clicked the link. We've extracted the raw email from the gateway logs. Your job: find the attacker's real IP address hidden in the email headers. Files: urgent_update.eml (5.3 KB), PLAYER_BRIEFING.html

## Concept

Our email gateway flagged a suspicious message after the breach had already occurred. It was sent to Ahmad Mansour, a senior systems administrator with elevated privileges to the billing infrastructure. The email appeared to come from the internal IT department, urging Ahmad to install a "Critical Server Update" immediately. He clicked the link. We've extracted the raw email from the gateway logs. Your job: find the attacker's real IP address hidden in the email headers. Files: urgent_update.eml (5.3 KB), PLAYER_BRIEFING.html

## Objective

Reproduce the documented solution for The Phish — Email Header Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Examine the Email Headers
- 2. Trace the Origin
- Flag

## Phases

### analysis: 1. Examine the Email Headers

The Received header chain (reading bottom-to-top, oldest-to-newest):

Documented artifact:
Received: from localhost (localhost [127.0.0.1])
    by smtp-relay.telecom-corp.local (Postfix) with ESMTP id ...
    ; Mon, 14 Jun 2026 01:47:20 +0300 (AST)

Received: from smtp-relay.telecom-corp.local (unknown [{target_ip}])
    by mail-filter.telecom-corp.local (Postfix) with ESMTP id ...
    for 
    (envelope-from it-updates@telecom-corp.local)
    ; Mon, 14 Jun 2026 01:47:21 +0300 (AST)

Received: from mail-filter.telecom-corp.local (mail-filter [{target_ip}])
    by mail-gw.telecom-corp.local (Postfix) with ESMTP id ...
    ; Mon, 14 Jun 2026 01:47:22 +0300 (AST)

Received: from mail-gw.telecom-corp.local (mail-gw [{target_ip}])
    by mx-primary.telecom-corp.local (Postfix) with ESMTPS id ...
    ; Mon, 14 Jun 2026 01:47:23 +0300 (AST)

### analysis: 2. Trace the Origin

The first Received header shows the email was submitted to smtp-relay from localhost [127.0.0.1] — meaning it was injected directly on the server, not via a remote SMTP connection from a legitimate client. The X-Originating-IP header reveals the actual source: This is consistent with findings from The Download challenge, where {target_ip} hosted telecom-update-server.local — the attacker's phishing server that delivered billing_patch_v2.exe.

**Expected:** X-Originating-IP: [{target_ip}]

### flag_recovery: Flag

The attacker's real IP address is hidden in the X-Originating-IP header, matching the telecom-update-server infrastructure identified in subsequent challenges.

**Expected:** [REDACTED]

### flag_recovery: Flag

The attacker's real IP address ({target_ip}) is hidden in the X-Originating-IP header, matching the telecom-update-server infrastructure identified in subsequent challenges.

**Expected:** [REDACTED]

## Lessons Learned

- X-Originating-IP reveals the true sending host even when the From address and Received chain are spoofed or relayed.
- Read Received headers bottom-to-top (oldest to newest) to trace the delivery path.
- SPF softfail + DMARC fail plus urgency-themed social engineering are classic spear-phishing indicators.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Phish 01.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Phish%2001.md
- Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Phish%20—%20Email%20Header%20Analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
