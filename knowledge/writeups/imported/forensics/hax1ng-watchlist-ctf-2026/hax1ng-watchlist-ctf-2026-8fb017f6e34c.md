# Carter's Note

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0592E3D387935699`
> Repository: hax1ng/Watchlist-ctf-2026
> Original path: forensics/carters-note/README.md
> Source: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/carters-note/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

[ FILE REF: S3E9 "THE CROSSING" ] Detective Joss Carter was killed in November of last year. Her death is filed as a closed homicide. It is not. Her effects included a USB drive. I have imaged it. It contains the public surface of her life: case notes, family photographs, her son's school papers. It also contains four files she deleted before she was killed. She was a careful detective. She did not delete by accident. One of those files is the work. The others are her cover. Find what she did not want them to find. Artifact: carter_note.zip (25 MB) → challenges/forensics/F100/usb-0412-a.img Note: the 300 MB FAT32 image (usb-0412-a.img) is not committed to this repo for size. Recreate from the challenge artifact if you want to follow along.

## Concept

Reproduce the documented solution for Carter's Note and recover the flag.

## Objective

Reproduce the documented solution for Carter's Note and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial analysis
- Initial analysis (command 2)
- Solving it
- Solving it (command 2)

## Tools

file, sleuthkit

## Phases

### analysis: Initial analysis

The artifact is a ~300 MB FAT32 image labelled USB-0412-A. With no sudo in the box we can't mount it, so The Sleuth Kit does the work instead of a loopback mount: Deleted entries recovered:

```bash
fsstat usb-0412-a.img            # confirms FAT32
fls -r -p usb-0412-a.img | grep '^-/- \*'   # list DELETED entries (marked with *)
```

### analysis: Initial analysis (command 2)

The artifact is a ~300 MB FAT32 image labelled USB-0412-A. With no sudo in the box we can't mount it, so The Sleuth Kit does the work instead of a loopback mount: Deleted entries recovered:

Documented artifact:
inode 312  case_files/2024/draft_resignation.docx
inode 314  case_files/2024/note_0847.txt
inode 1945 personal/birthday_ideas.txt
inode 1948 personal/password_hints.txt
inode 1950 personal/.cipher_note

### analysis: Solving it

Carve the deleted files by inode: note_0847.txt (the real note) says the number is split in two. It carries the second piece and points at "the household reminders" for the first: X3dhc19zdGlsbF9icmVhdGhpbmc= .cipher_note (the household reminders — WD-40, a prescription) carries the first piece: aGVyX3dpdG5lc3M= Decode and concatenate (first piece + second piece): See solve.sh for the full command sequence.

```bash
icat usb-0412-a.img 314   # note_0847.txt  -> "the work"
icat usb-0412-a.img 1950  # .cipher_note   -> "household reminders"
```

### analysis: Solving it (command 2)

Carve the deleted files by inode: note_0847.txt (the real note) says the number is split in two. It carries the second piece and points at "the household reminders" for the first: X3dhc19zdGlsbF9icmVhdGhpbmc= .cipher_note (the household reminders — WD-40, a prescription) carries the first piece: aGVyX3dpdG5lc3M= Decode and concatenate (first piece + second piece): See solve.sh for the full command sequence.

```bash
echo -n aGVyX3dpdG5lc3M=            | base64 -d   # -> her_witness
echo -n X3dhc19zdGlsbF9icmVhdGhpbmc= | base64 -d   # -> _was_still_breathing
# her_witness + _was_still_breathing = her_witness_was_still_breathing
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- No mount, no root? Reach for The Sleuth Kit: fls to enumerate (deleted entries are
- Read the *story*: the "cover" files are deliberate noise — only two of the four hold
- Split secrets are common; look for base64 fragments that only make sense combined.

## Source

- Repository: `hax1ng/Watchlist-ctf-2026`
- Path: `forensics/carters-note/README.md`
- Commit: `37cbd696819a13a81ebac968a0a1ea2337e83f11`
- URL: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/carters-note/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
