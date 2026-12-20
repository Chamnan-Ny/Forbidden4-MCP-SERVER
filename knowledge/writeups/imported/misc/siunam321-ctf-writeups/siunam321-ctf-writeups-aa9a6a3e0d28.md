# Dirt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28208684B982511B`
> Repository: siunam321/CTF-Writeups
> Original path: KnightCTF-2023/Misc/Dirt/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Misc/Dirt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** KnightCTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge static score: 50

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge static score: 50

## Objective

Reproduce the documented solution for Dirt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

strings, file

## Phases

### flag_recovery: Find the flag

In the challenge's description, we can download an attachment. Let's download it: It's a zip archive file. We can unzip that: Oh! Looks like we found the flag?? However, it looks like it's reversed. Let's use rev to reverse it back: Nice! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Misc/Dirt)-[2023.01.21|13:42:50(HKT)]
└> file dirt.zip
dirt.zip: Zip archive data, at least v1.0 to extract, compression method=store
```

### flag_recovery: Find the flag (command 2)

In the challenge's description, we can download an attachment. Let's download it: It's a zip archive file. We can unzip that: Oh! Looks like we found the flag?? However, it looks like it's reversed. Let's use rev to reverse it back: Nice! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Misc/Dirt)-[2023.01.21|13:42:52(HKT)]
└> unzip dirt.zip
Archive:  dirt.zip
   creating: challenge/
   creating: challenge/}/
   creating: challenge/}/s/
   creating: challenge/}/s/r/
   creating: challenge/}/s/r/3/
   creating: challenge/}/s/r/3/d/
   creating: challenge/}/s/r/3/d/l/
   creating: challenge/}/s/r/3/d/l/0/
   creating: challenge/}/s/r/3/d/l/0/f/
   creating: challenge/}/s/r/3/d/l/0/f/_/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/T/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/T/C/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/T/C/K/
```

### flag_recovery: Find the flag (command 3)

In the challenge's description, we can download an attachment. Let's download it: It's a zip archive file. We can unzip that: Oh! Looks like we found the flag?? However, it looks like it's reversed. Let's use rev to reverse it back: Nice! We found the flag! Flag: <REDACTED_FLAG>

Documented artifact:
}sr3dl0f_3d15n1_sr3dl0f{FTCK

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `KnightCTF-2023/Misc/Dirt/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Misc/Dirt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
