# six76seven

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06A6A820B871C0DF`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/2a_Giornata/Misc/Six76Seven/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/2a_Giornata/Misc/Six76Seven/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

git gud An archive containing a git repository is provided. The goal is to find the flag by analysing the commit history and object store.

## Concept

git gud An archive containing a git repository is provided. The goal is to find the flag by analysing the commit history and object store.

## Objective

Reproduce the documented solution for six76seven and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract the archive
- 2. Inspect the commit history
- 2. Inspect the commit history (command 2)
- 3. Enumerate all git objects

## Tools

file, git

## Phases

### exfiltration: 1. Extract the archive

The repository contains a single file: README.md.

```bash
tar -xf six76seven.tar.gz
cd six76seven
```

### analysis: 2. Inspect the commit history

Example output (minor README edits): Nothing suspicious in the visible history.

```bash
git log --oneline --all
```

**Expected:** output (minor README edits): Nothing suspicious in the visible history.

### analysis: 2. Inspect the commit history (command 2)

Example output (minor README edits): Nothing suspicious in the visible history.

Documented artifact:
9c478bc Ritocca ritmo e punteggiatura
c4d5e20 Aggiungi una nota di energia
f841ba4 Semplifica la chiusura
744bc94 Rendi "memorabilli" più evocativo
d681c47 Espandi la comunità
d09e666 Rafforza collaborazione
03c32d5 Cambio forme verbali
5e9d8e1 Dettagli sul quartiere
28652c4 Incipit più scorrevole
44b5dbe Primo Commit

**Expected:** output (minor README edits): Nothing suspicious in the visible history.

### enumeration: 3. Enumerate all git objects

Git keeps every object ever created in the object store, even objects not referenced by any commit. List all objects and check blob sizes: Look for blobs with an unusual size. In this repository there is one extra blob larger than the others (example id 0a81b8ab). Inspect it: The blob contains a paragraph and the hidden flag embedded in the text: The flag is inside the orphan blob.

```bash
git cat-file --batch-all-objects --batch-check
```

### enumeration: 3. Enumerate all git objects (command 2)

Git keeps every object ever created in the object store, even objects not referenced by any commit. List all objects and check blob sizes: Look for blobs with an unusual size. In this repository there is one extra blob larger than the others (example id 0a81b8ab). Inspect it: The blob contains a paragraph and the hidden flag embedded in the text: The flag is inside the orphan blob.

```bash
git cat-file blob 0a81b8ab8a3c8906ea433503ec60cec1d29c2dd3
```

### enumeration: 3. Enumerate all git objects (command 3)

Git keeps every object ever created in the object store, even objects not referenced by any commit. List all objects and check blob sizes: Look for blobs with an unusual size. In this repository there is one extra blob larger than the others (example id 0a81b8ab). Inspect it: The blob contains a paragraph and the hidden flag embedded in the text: The flag is inside the orphan blob.

Documented artifact:
# six76seven

... Forte Umanità
Costruisce Kermesse flag{...} Inclusive Creative
Elettrizzanti ...

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/2a_Giornata/Misc/Six76Seven/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/2a_Giornata/Misc/Six76Seven/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
