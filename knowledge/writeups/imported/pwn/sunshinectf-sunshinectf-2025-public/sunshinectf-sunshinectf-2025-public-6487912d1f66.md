# Space is my Banner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3B7AEA7481A5F97`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: Pwn/SpaceIsMyBanner/writeup.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Pwn/SpaceIsMyBanner/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

1. For this one, the users will first go into the spy-satellite screen... which has disabled access to tmux's config menu by unbinding all keys 2. Then, combing through the screens, there seems to be a lot of stuff referencing tmux. Including a 100s tutorial and the actual tmux config files used 3. Once users figure out that the "secure" instance unbinds all keys unbind-keys -a and the other instances don't, it's as simple as re-logging into the system and not hitting "I will not hack the system". 4. Then, users can "break out" with: 1) CTRL+b Shift+: (go to tmux global configuration) 2) set -g default-shell /bin/sh (switch the default shell to /bin/sh) 3) CTRL+b Shift+" (open a new pane spl

## Concept

1. For this one, the users will first go into the spy-satellite screen... which has disabled access to tmux's config menu by unbinding all keys 2. Then, combing through the screens, there seems to be a lot of stuff referencing tmux. Including a 100s tutorial and the actual tmux config files used 3. Once users figure out that the "secure" instance unbinds all keys unbind-keys -a and the other instances don't, it's as simple as re-logging into the system and not hitting "I will not hack the system". 4. Then, users can "break out" with: 1) CTRL+b Shift+: (go to tmux global configuration) 2) set -g default-shell /bin/sh (switch the default shell to /bin/sh) 3) CTRL+b Shift+" (open a new pane spl

## Objective

Reproduce the documented solution for Space is my Banner and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

1. For this one, the users will first go into the spy-satellite screen... which has disabled access to tmux's config menu by unbinding all keys 2. Then, combing through the screens, there seems to be a lot of stuff referencing tmux. Including a 100s tutorial and the actual tmux config files used 3. Once users figure out that the "secure" instance unbinds all keys unbind-keys -a and the other instances don't, it's as simple as re-logging into the system and not hitting "I will not hack the system

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `Pwn/SpaceIsMyBanner/writeup.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Pwn/SpaceIsMyBanner/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
