# C'était caché

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC84478E7E64F3EA`
> Repository: AnouarVision/ctf-writeups
> Original path: 404CTF/2026/OSINT/C'EtaitCache/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/C'EtaitCache/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** 404 CTF
**Difficulty:** 

## Description

The challenge provides an image showing a screenshot of a public repository, almost entirely covered by large red scribbles. Zooming in, however, you can still make out something in the URL bar: fragments like alice-reco..., ...ileur-repo-pos... and at the end FLAG.TXT. Some commits are also visible. The rest is covered. Ok, alice-reco + "grande dame française de l'informatique", I searched on Google: First result: Alice Recoque, a pioneer of French computing, one of the first women to work on mainframe computers in the 1960s–70s. The URL fragment was clearly alice-recoque as a username. Her GitHub profile contains a single public repository: le-meilleur-repo-possible (exactly what was visib

## Concept

The challenge provides an image showing a screenshot of a public repository, almost entirely covered by large red scribbles. Zooming in, however, you can still make out something in the URL bar: fragments like alice-reco..., ...ileur-repo-pos... and at the end FLAG.TXT. Some commits are also visible. The rest is covered. Ok, alice-reco + "grande dame française de l'informatique", I searched on Google: First result: Alice Recoque, a pioneer of French computing, one of the first women to work on mainframe computers in the 1960s–70s. The URL fragment was clearly alice-recoque as a username. Her GitHub profile contains a single public repository: le-meilleur-repo-possible (exactly what was visib

## Objective

Reproduce the documented solution for C'était caché and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Reconstructing the censored image
- Exploring the Git history
- Exploring the Git history (command 2)
- Exploring the Git history (command 3)

## Tools

file, git

## Phases

### recon: Reconstructing the censored image

The challenge provides an image showing a screenshot of a public repository, almost entirely covered by large red scribbles. Zooming in, however, you can still make out something in the URL bar: fragments like alice-reco..., ...ileur-repo-pos... and at the end FLAG.TXT. Some commits are also visible. The rest is covered. Ok, alice-reco + "grande dame française de l'informatique", I searched on Google: First result: Alice Recoque, a pioneer of French computing, one of the first women to work on m

**Expected:** alice reco informatique française

### analysis: Exploring the Git history

After cloning the repository, the first step is to analyze the full commit history. To do so we use: The output is huge: many renames appear, all following the same pattern, from uppercase to lowercase, e.g. R100 A/A/A.TXT a/a/a.txt. At this point I decide to search for the string 404CTF across the entire history, including every commit: Using git rev-list --all | xargs git grep, we identified the file s/t/k/flag.txt (written as S/T/K/FLAG.TXT in older commits) as the one containing the flag. Lo

```bash
git clone https://github.com/alice-recoque/le-meilleur-repo-possible.git
cd le-meilleur-repo-possible
```

**Expected:** output is huge: many renames appear, all following the same pattern, from uppercase to lowercase, e.

### analysis: Exploring the Git history (command 2)

After cloning the repository, the first step is to analyze the full commit history. To do so we use: The output is huge: many renames appear, all following the same pattern, from uppercase to lowercase, e.g. R100 A/A/A.TXT a/a/a.txt. At this point I decide to search for the string 404CTF across the entire history, including every commit: Using git rev-list --all | xargs git grep, we identified the file s/t/k/flag.txt (written as S/T/K/FLAG.TXT in older commits) as the one containing the flag. Lo

```bash
git log --all --name-status
```

**Expected:** output is huge: many renames appear, all following the same pattern, from uppercase to lowercase, e.

### analysis: Exploring the Git history (command 3)

After cloning the repository, the first step is to analyze the full commit history. To do so we use: The output is huge: many renames appear, all following the same pattern, from uppercase to lowercase, e.g. R100 A/A/A.TXT a/a/a.txt. At this point I decide to search for the string 404CTF across the entire history, including every commit: Using git rev-list --all | xargs git grep, we identified the file s/t/k/flag.txt (written as S/T/K/FLAG.TXT in older commits) as the one containing the flag. Lo

```bash
git rev-list --all | xargs git grep -a "404CTF"
```

**Expected:** output is huge: many renames appear, all following the same pattern, from uppercase to lowercase, e.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `404CTF/2026/OSINT/C'EtaitCache/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/C'EtaitCache/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
