# Follow the rainbow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D17AC7F3AB98839C`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/1a_Giornata/SSH/FollowTheRainbow/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/SSH/FollowTheRainbow/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Follow the rainbow and it will lead you to the flag. Connect via SSH with ITSCyberGame:rainbow. Log in to an SSH server using the provided credentials. The goal is to find the flag by following the "rainbow".

## Concept

Follow the rainbow and it will lead you to the flag. Connect via SSH with ITSCyberGame:rainbow. Log in to an SSH server using the provided credentials. The goal is to find the flag by following the "rainbow".

## Objective

Reproduce the documented solution for Follow the rainbow and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. SSH connection
- 2. Inspect `.bashrc
- 3. Inspect the binary
- 3. Inspect the binary (command 2)

## Phases

### analysis: 1. SSH connection

The home directory is essentially empty:

```bash
ssh -p  ITSCyberGame@sfide.itscybergame.it
# password: <REDACTED_SECRET>
```

**Expected:** ITSCyberGame@5729c66040d4:~$ ls -la
total 28
drwxr-x--- 1 ITSCyberGame ITSCyberGame 4096 .
drwxr-xr-x 1 root         root         4096 ..
-rw-r--r-- 1 ITSCyberGame ITSCyberGame  220 .bash_logout
-rw-r--r-- 1 ITSCyberGame ITSCyberGame 3989 .bashrc
drwx------ 2 ITSCyberGame ITSCyberGame 4096 .cache
-rw-r--r-- 1 ITSCyberGame ITSCyberGame  807 .profile

### analysis: 2. Inspect `.bashrc`

At the end of .bashrc there is a custom function: The prompt changes color on every command by calling /usr/local/bin/color-changer color — this is the "rainbow".

```bash
prompt_color() {
  color_code=$(/usr/local/bin/color-changer color 2>/dev/null || echo "\[\033[38;5;196m\]")
  PS1="${color_code}\u@\h:\w\$ \[\033[0m\]"
}
PROMPT_COMMAND="prompt_color"
export PROMPT_COMMAND
```

### analysis: 3. Inspect the binary

color-changer is a custom root-owned binary. Running it with --help shows: The flag is printed directly in the binary's help output.

```bash
ls -la /usr/local/bin/color-changer
# -rwxr-xr-x 1 root root 706768 Feb  4 12:06 /usr/local/bin/color-changer
```

**Expected:** shows: The flag is printed directly in the binary's help output.

### analysis: 3. Inspect the binary (command 2)

color-changer is a custom root-owned binary. Running it with --help shows: The flag is printed directly in the binary's help output.

```bash
/usr/local/bin/color-changer
/usr/local/bin/color-changer list
/usr/local/bin/color-changer next
flag{...}
```

**Expected:** shows: The flag is printed directly in the binary's help output.

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/1a_Giornata/SSH/FollowTheRainbow/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/SSH/FollowTheRainbow/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
