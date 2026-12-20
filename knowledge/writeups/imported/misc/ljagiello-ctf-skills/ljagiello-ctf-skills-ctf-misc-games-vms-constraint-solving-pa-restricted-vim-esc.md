# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Restricted vim Escape via CTRL-W F and netrw File Browser (TokyoWesterns 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-739AE963533A5F33`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#restricted-vim-escape-via-ctrl-w-f-and-netrw-file-browser-tokyowesterns-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A vim jail blocks :, Q, g, and scripting interfaces (:py, :lua, :ruby), but leaves normal-mode navigation commands alive. Press CTRL-W followed by F (capital) — vim splits a new window and opens the netrw file browser on the path under the cursor. From netrw you navigate like a directory listing and read arbitrary files with zero : commands.

## Concept

Apply the documented Restricted vim Escape via CTRL-W F and netrw File Browser (TokyoWesterns 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Restricted vim Escape via CTRL-W F and netrw File Browser (TokyoWesterns 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- A vim jail blocks :, Q, g, and scripting interfaces (:py, :lua, :ruby), but leaves normal-mode navigation commands alive. Press CTRL-W followed by F (capital) — vim splits a new wi
- Restricted vim Escape via CTRL-W F and netrw File Browser (TokyoWesterns 2018)

## Tools

python, file, z3

## Phases

### analysis: Recognize Restricted vim Escape via CTRL-W F and netrw File Browser (TokyoWesterns 2018)

A vim jail blocks :, Q, g, and scripting interfaces (:py, :lua, :ruby), but leaves normal-mode navigation commands alive. Press CTRL-W followed by F (capital) — vim splits a new window and opens the netrw file browser on the path under the cursor. From netrw you navigate like a directory listing and read arbitrary files with zero : commands.

### exploitation: Restricted vim Escape via CTRL-W F and netrw File Browser (TokyoWesterns 2018)

Apply the documented restricted vim escape via ctrl-w f and netrw file browser (tokyowesterns 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** # Keystrokes (no ex commands required)
:   — blocked
CTRL-W F    — splits window, opens current path as netrw buffer
j / k       — navigate entries
Enter       — read selected file into a new buffer

# If you need to run a command and `:` is banned, put the cursor on a keyword
# such as `ls` and press K — vim opens the man page, then inside the man page
# you can press `!` and get a shell prompt.

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#restricted-vim-escape-via-ctrl-w-f-and-netrw-file-browser-tokyowesterns-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
