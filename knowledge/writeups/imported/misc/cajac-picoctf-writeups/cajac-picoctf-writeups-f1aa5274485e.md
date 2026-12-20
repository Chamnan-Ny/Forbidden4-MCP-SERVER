# Commitment Issues

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9CEBAB310BC97FCA`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/General_Skills/Commitment_Issues.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/Commitment_Issues.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/411

## Concept

Challenge link: https://learn.cylabacademy.org/library/411

## Objective

Reproduce the documented solution for Commitment Issues and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the git repo
- Analyse the git repo (command 2)
- Get the flag

## Tools

file, john, git

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/411

**Expected:** Level: Easy
Points: 50
Tags: picoCTF 2024, General Skills, browser_webshell_solvable, git
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JEFFERY JOHN

Description:
I accidentally wrote the flag down. Good thing I deleted it!

You download the challenge files here:
challenge.zip

Hints:
1. Version control can help you recover files if you change or lose them!
2. Read the chapter on Git from the picoPrimer here
3. You can 'checkout' commits to see the files inside them

### analysis: Analyse the git repo

We start by unpacking the zip-file Next, we check for changes with git log in the repository The sensitve data, a.k.a the flag, is in the commit e720dc26a1a55405fbdf4d338d465335c439fb3e.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/Commitment_Issues]
└─$ unzip challenge.zip
Archive:  challenge.zip
   creating: drop-in/
   creating: drop-in/.git/
   creating: drop-in/.git/branches/
  inflating: drop-in/.git/description
   creating: drop-in/.git/hooks/
  inflating: drop-in/.git/hooks/applypatch-msg.sample
  inflating: drop-in/.git/hooks/commit-msg.sample
  inflating: drop-in/.git/hooks/fsmonitor-watchman.sample
  inflating: drop-in/.git/hooks/post-update.sample
  inflating: drop-in/.git/hooks/pre-applypatch.sample
  inflating: drop-in/.git/hooks/pre-commit.sample
```

### analysis: Analyse the git repo (command 2)

We start by unpacking the zip-file Next, we check for changes with git log in the repository The sensitve data, a.k.a the flag, is in the commit e720dc26a1a55405fbdf4d338d465335c439fb3e.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/Commitment_Issues]
└─$ cd drop-in

┌──(kali㉿kali)-[/mnt/…/picoCTF_2024/General_Skills/Commitment_Issues/drop-in]
└─$ git log
fatal: detected dubious ownership in repository at '/mnt/hgfs/CTFs/picoCTF/picoCTF_2024/General_Skills/Commitment_Issues/drop-in'
To add an exception for this directory, call:

        git config --global --add safe.directory /mnt/hgfs/CTFs/picoCTF/picoCTF_2024/General_Skills/Commitment_Issues/drop-in

┌──(kali㉿kali)-[/mnt/…/picoCTF_2024/General_Skills/Commitment_Issues/drop-in]
└─$ git config --global --add safe.directory /mnt/hgfs/CTFs/picoCTF/picoCTF_2024/General_Skills/Commitment_Issues/drop-in

┌──(kali㉿kali)-[/mnt/…/picoCTF_2024/General_Skills/Commitment_Issues/drop-in]
└─$ git log
commit a6dca68e4310585eac3b5c9caf0f75967dfe972c (HEAD -> master)
Author: picoCTF 
Date:   Sat Mar 9 21:10:06 2024 +0000

    remove sensitive info

commit e720dc26a1a55405fbdf4d338d465335c439fb3e
Author: picoCTF 
Date:   Sat Mar 9 21:10:06 2024 +0000

    create flag

┌──(kali㉿kali)-[/mnt/…/picoCTF_2024/General_Skills/Commitment_Issues/drop-in]
└─$
```

### flag_recovery: Get the flag

Finally, to get the flag we display the commit with git show And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2024/General_Skills/Commitment_Issues/drop-in]
└─$ git show e720dc26a1a55405fbdf4d338d465335c439fb3e
commit e720dc26a1a55405fbdf4d338d465335c439fb3e
Author: picoCTF 
Date:   Sat Mar 9 21:10:06 2024 +0000

    create flag

diff --git a/message.txt b/message.txt
new file mode 100644
index 0000000..d263841
--- /dev/null
+++ b/message.txt
@@ -0,0 +1 @@
+<REDACTED_FLAG>

┌──(kali㉿kali)-[/mnt/…/picoCTF_2024/General_Skills/Commitment_Issues/drop-in]
└─$
```

**Expected:** show And there we have the flag.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/General_Skills/Commitment_Issues.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/Commitment_Issues.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
