# Log Hunt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D63BD5E23BDBAD5D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoMini_by_CMU-Africa/General_Skills/Log_Hunt.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/General_Skills/Log_Hunt.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/527

## Concept

Challenge link: https://learn.cylabacademy.org/library/527

## Objective

Reproduce the documented solution for Log Hunt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Extract the flag parts
- Get the flag

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/527

**Expected:** Level: Easy
Points: 50
Tags: General Skills, picoMini by CMU-Africa, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Yahaya Meddy

Description:
Our server seems to be leaking pieces of a secret flag in its logs. The parts are scattered and sometimes repeated. 
Can you reconstruct the original flag?

Download the logs and figure out the full flag from the fragments.

Hints:
1. You can use grep to filter only matching lines from the log.
2. Some lines are duplicates; ignore extra occurrences.

### exploitation: Solution

We start by examining the server log.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/General_Skills/Log_Hunt]
└─$ head server.log                                                                                                                      
[1990-08-09 10:00:10] INFO FLAGPART: <REDACTED_FLAG>
[1990-08-09 10:00:16] WARN Disk space low
[1990-08-09 10:00:19] DEBUG Cache cleared
[1990-08-09 10:00:23] WARN Disk space low
[1990-08-09 10:00:25] INFO Service restarted
[1990-08-09 10:00:33] WARN Disk space low
[1990-08-09 10:00:38] ERROR Connection lost
[1990-08-09 10:00:46] ERROR Failed login attempt
[1990-08-09 10:00:48] INFO User logged in
[1990-08-09 10:00:50] INFO User logged in

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/General_Skills/Log_Hunt]
└─$ tail server.log                           
[1990-08-09 13:32:52] WARN Disk space low
[1990-08-09 13:32:59] ERROR Failed login attempt
[1990-08-09 13:33:01] WARN High memory usage detected
[1990-08-09 13:33:11] WARN Disk space low
[1990-08-09 13:33:20] INFO Se

### flag_recovery: Extract the flag parts

Next, we use grep to select only the flag parts. As mentioned in the challenge description the parts are present multiple times. Let's use cut to extract only the flag parts.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/General_Skills/Log_Hunt]
└─$ grep FLAGPART server.log | cut -d ' ' -f5
<REDACTED_FLAG>
}
}
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
}
}
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
}
}
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/General_Skills/Log_Hunt]
└─$ grep FLAGPART server.log 
[1990-08-09 10:00:10] INFO FLAGPART: <REDACTED_FLAG>
[1990-08-09 10:10:58] INFO FLAGPART: }
[1990-08-09 10:11:06] INFO FLAGPART: }
[1990-08-09 11:04:27] INFO FLAGPART: <REDACTED_FLAG>
[1990-08-09 11:04:29] INFO FLAGPART: <REDACTED_FLAG>
[1990-08-09 11:04:37] INFO FLAGPART: <REDACTED_FLAG>
[1990-08-09 11:16:59] INFO FLAGPART: }
[1990-08-09 11:17:00] INFO FLAGPART: }
[1990-08-09 12:19:23] INFO FLAGPART: <REDACTED_FLAG>
[1990-08-09 12:19:29] I

### flag_recovery: Get the flag

Finally, we add head, uniq and tr to construct the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/General_Skills/Log_Hunt]
└─$ grep FLAGPART server.log | cut -d ' ' -f5 | head -n5
<REDACTED_FLAG>

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/General_Skills/Log_Hunt]
└─$ grep FLAGPART server.log | cut -d ' ' -f5 | head -n5 | uniq
<REDACTED_FLAG>

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/General_Skills/Log_Hunt]
└─$ grep FLAGPART server.log | cut -d ' ' -f5 | head -n5 | uniq | tr -d '\n'
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoMini_by_CMU-Africa/General_Skills/Log_Hunt.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/General_Skills/Log_Hunt.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
