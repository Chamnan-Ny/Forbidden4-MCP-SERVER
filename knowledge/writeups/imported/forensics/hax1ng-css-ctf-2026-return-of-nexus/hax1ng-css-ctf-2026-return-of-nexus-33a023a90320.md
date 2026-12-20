# Echoes of the Relay

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE73FD8D94971775`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: forensics/echoes-of-the-relay/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/echoes-of-the-relay/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

The Kuiper Belt Relay was one of the first Nexus nodes to come back online after the Severance — for exactly 47 seconds. Before it went silent again, an automated recovery system transmitted a damaged storage image from one of its maintenance terminals. Nexus engineers inspected the *visible* files and found nothing useful, but the terminal's final operator apparently hid something before shutdown. Attachment: relay_backup.img (32 MiB raw disk image — omitted here for size, see Files).

## Concept

Reproduce the documented solution for Echoes of the Relay and recover the flag.

## Objective

Reproduce the documented solution for Echoes of the Relay and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- Initial analysis
- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

file, sleuthkit

## Phases

### analysis: Initial analysis

The image is a raw ext4 filesystem: Mounting and browsing the *live* tree shows only innocuous files (operator/Pictures/relay_status.png, etc.) — exactly what the engineers saw. The hint ("tried to preserve something") points at two classic forensic layers that a casual browse misses: deleted inodes and data appended after a file's logical end. Walking the inode table with the Sleuth Kit surfaces a deleted entry:

```bash
file relay_backup.img
relay_backup.img: Linux rev 1.0 ext4 filesystem data ...
```

**Expected:** $ fls -r -p relay_backup.img | grep emergency_note
-/r * 25:   operator/Documents/emergency_note.txt
$ istat relay_backup.img 25        # unallocated, 0 links — a deleted file

### exploitation: Exploitation

Recover the deleted note first: So the picture (relay_status.png, inode 24) carries an appended, password-protected archive. Carve the file out and confirm the structure — the PNG IEND ends at byte 19274, immediately followed by a ZIP local-file header (PK\x03\x04): Extract with the recovered password:  <REDACTED_SECRET> the source (KUIPER-RELAY-04) and operator (NX-17). The whole flow is scripted in recover.sh; the recovered artifacts are committed under recovered/.

```bash
icat relay_backup.img 25
NX-17 PERSONAL NOTE
They are wiping the relay.
I couldn't leave the transmission as a normal file.
I attached the recovery package to the diagnostic image before the node went offline.
    archive password = 
Look beyond what the image viewer shows you.
-NX17
```

### exploitation: Exploitation (command 2)

Recover the deleted note first: So the picture (relay_status.png, inode 24) carries an appended, password-protected archive. Carve the file out and confirm the structure — the PNG IEND ends at byte 19274, immediately followed by a ZIP local-file header (PK\x03\x04): Extract with the recovered password:  <REDACTED_SECRET> the source (KUIPER-RELAY-04) and operator (NX-17). The whole flow is scripted in recover.sh; the recovered artifacts are committed under recovered/.

```bash
icat relay_backup.img 24 > relay_status.png
unzip -l relay_status.png
warning: 19274 extra bytes at beginning or within zipfile
  Length      Name
      155     transmission/manifest.txt
       83     transmission/core_recovery.txt
```

### exploitation: Exploitation (command 3)

Recover the deleted note first: So the picture (relay_status.png, inode 24) carries an appended, password-protected archive. Carve the file out and confirm the structure — the PNG IEND ends at byte 19274, immediately followed by a ZIP local-file header (PK\x03\x04): Extract with the recovered password:  <REDACTED_SECRET> the source (KUIPER-RELAY-04) and operator (NX-17). The whole flow is scripted in recover.sh; the recovered artifacts are committed under recovered/.

```bash
unzip -P severance2101 relay_status.png
cat transmission/core_recovery.txt
The Nexus remembers what the filesystem forgets.
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- A deleted file is only unlinked, not erased — fls/istat/icat read the inode's
- IEND is where an image viewer stops, not where the file ends; always check for
- Follow the breadcrumbs in order: the deleted note is what tells you the picture is a

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `forensics/echoes-of-the-relay/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/echoes-of-the-relay/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
