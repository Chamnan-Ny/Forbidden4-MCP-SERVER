# for 100 fashion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F4747717283DD7E`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/for_100_fashion/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/for_100_fashion/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

In Sharif CTF we have lots of task ready to use, so we stored their data about author or creation date and other related information in some files. But one of our staff used a method to store data efficiently and left the group some days ago. So if you want the flag for this task, you have to find it yourself! Download fashion.tar.gz ENG PL In this task we had a bunch of unknown files and one fashion.model. Looking at hexdump of it, we see string "FemtoZIP". It turns out it's name of a compression program. Downloading it and decompressing the files, we have a couple thousand of files with contents like: for f in ls; do cat $f | grep "'points': 100" | grep "'category': 'forensic'" | grep "'ye

## Concept

In Sharif CTF we have lots of task ready to use, so we stored their data about author or creation date and other related information in some files. But one of our staff used a method to store data efficiently and left the group some days ago. So if you want the flag for this task, you have to find it yourself! Download fashion.tar.gz ENG PL In this task we had a bunch of unknown files and one fashion.model. Looking at hexdump of it, we see string "FemtoZIP". It turns out it's name of a compression program. Downloading it and decompressing the files, we have a couple thousand of files with contents like: for f in ls; do cat $f | grep "'points': 100" | grep "'category': 'forensic'" | grep "'ye

## Objective

Reproduce the documented solution for for 100 fashion and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- We lost the Fashion Flag! (Forensics, 100p)

## Tools

file

## Phases

### flag_recovery: We lost the Fashion Flag! (Forensics, 100p)

In Sharif CTF we have lots of task ready to use, so we stored their data about author or creation date and other related information in some files. But one of our staff used a method to store data efficiently and left the group some days ago. So if you want the flag for this task, you have to find it yourself! Download fashion.tar.gz ENG PL In this task we had a bunch of unknown files and one fashion.model. Looking at hexdump of it, we see string "FemtoZIP". It turns out it's name of a compressi

**Expected:** {'category': 'reverse', 'author': 'staff_4', 'challenge': 'Fashion', 'flag': '<REDACTED_FLAG>', 'ctf': 'Shairf CTF', 'points': 300, 'year': 2014}
...
{'category': 'reverse', 'author': 'staff_4', 'challenge': 'Fashion', 'flag': '<REDACTED_FLAG>', 'ctf': 'Shairf CTF', 'points': 300, 'year': 2014}

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/for_100_fashion/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/for_100_fashion/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
