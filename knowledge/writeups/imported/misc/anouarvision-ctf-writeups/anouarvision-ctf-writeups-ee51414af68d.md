# Bosh

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56AE4AA68D1FE7D7`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/1a_Giornata/SSH/Bosh/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/SSH/Bosh/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

To access the machine via SSH use the user ITSCyberGame and password ITSCyberGame :)

## Concept

To access the machine via SSH use the user ITSCyberGame and password ITSCyberGame :)

## Objective

Reproduce the documented solution for Bosh and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Initial reconnaissance
- Step 3 — Check aliases
- Step 4 — Bypass using absolute paths

## Tools

file

## Phases

### recon: Step 2 — Initial reconnaissance

Some common commands behave oddly: cat asks to *remove* the file instead of printing it. Something is wrong.

```bash
ITSCyberGame@aa2c28ad8dce:~$ ls        # shows a train animation
ITSCyberGame@aa2c28ad8dce:~$ ls -la    # shows a train animation
ITSCyberGame@aa2c28ad8dce:~$ cat /etc/passwd
rm: remove write-protected regular file '/etc/passwd'?
```

### analysis: Step 3 — Check aliases

List defined aliases: Several common commands are remapped to useless or destructive aliases:

```bash
ITSCyberGame@aa2c28ad8dce:~$ alias
alias cat='rm'
alias cd='hollywood'
alias find='sudo apt update && upgrade'
alias grep='cowsay'
alias ls='sl'
...
```

### exploitation: Step 4 — Bypass using absolute paths

Aliases only apply to the short command names. Calling the absolute binary path executes the real program and ignores aliases: The flag file is a hidden dotfile (.flag.txt) which does not appear with plain ls.

```bash
ITSCyberGame@1697bd62f0e7:~$ /bin/cat .flag.txt
flag{...}
```

**Expected:** ITSCyberGame@1697bd62f0e7:~$ /bin/ls -la
total 32
drwxr-x--- 1 ITSCyberGame ITSCyberGame 4096 Mar 23 22:16 .
drwxr-xr-x 1 root         root         4096 Feb  2 18:45 ..
-rw-r--r-- 1 ITSCyberGame ITSCyberGame  220 Mar 31  2024 .bash_logout
-rw-r--r-- 1 ITSCyberGame ITSCyberGame 3913 Feb  2 18:45 .bashrc
drwx------ 2 ITSCyberGame ITSCyberGame 4096 Mar 23 22:16 .cache
-rw------- 1 ITSCyberGame ITSCyberGame   31 Mar 23 22:16 .flag.txt
-rw-r--r-- 1 ITSCyberGame ITSCyberGame  807 Mar 31  2024 .profile

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/1a_Giornata/SSH/Bosh/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/SSH/Bosh/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
