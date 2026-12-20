# OBJECTIVE 3 - Linux 101

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CEE68663687AB30`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 03 - Linux 101 .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2003%20-%20Linux%20101%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 44.45% of challenge participants_

## Concept

_Completed by 44.45% of challenge participants_

## Objective

_Completed by 44.45% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

curl, file

## Phases

### analysis: PROCEDURE :

Type "yes" to begin: yes Perform a directory listing of your home directory to find a troll and retrieve a present! ~$ ls Now find the troll inside the troll. ~$ cat troll_19315479765589239 Great, now remove the troll in your home directory. ~$ rm troll_19315479765589239 Print the present working directory using a command. ~$ pwd Good job but it looks like another troll hid itself in your home directory. Find the hidden troll! ~$ ls -a Excellent, now find the troll in your command history. ~$ hi

Documented artifact:
1  echo troll_9394554126440791
    2  ls
    3  cat troll_19315479765589239 
    4  rm troll_19315479765589239 
    5  pwd
    6  ls -a
    7  history

**Expected:** showcase/src/main/resources/tRoLl.

### analysis: PROCEDURE : (command 2)

Type "yes" to begin: yes Perform a directory listing of your home directory to find a troll and retrieve a present! ~$ ls Now find the troll inside the troll. ~$ cat troll_19315479765589239 Great, now remove the troll in your home directory. ~$ rm troll_19315479765589239 Print the present working directory using a command. ~$ pwd Good job but it looks like another troll hid itself in your home directory. Find the hidden troll! ~$ ls -a Excellent, now find the troll in your command history. ~$ hi

Documented artifact:
>Trolls have blown the fuses in /home/elf/workshop/electrical. cd into electrical and rename blown_fuse0 to fuse0.

**Expected:** showcase/src/main/resources/tRoLl.

### analysis: PROCEDURE : (command 3)

Type "yes" to begin: yes Perform a directory listing of your home directory to find a troll and retrieve a present! ~$ ls Now find the troll inside the troll. ~$ cat troll_19315479765589239 Great, now remove the troll in your home directory. ~$ rm troll_19315479765589239 Print the present working directory using a command. ~$ pwd Good job but it looks like another troll hid itself in your home directory. Find the hidden troll! ~$ ls -a Excellent, now find the troll in your command history. ~$ hi

Documented artifact:
>Now, make a symbolic link (symlink) named fuse1 that points to fuse0

`~/workshop/electrical$ ln -s fuse0 fuse1`

>Make a copy of fuse1 named fuse2.

`~/workshop/electrical$ cp fuse1 fuse2`

>We need to make sure trolls don't come back. Add the characters "TROLL_REPELLENT" into the file fuse2.

`~/workshop/electrical$ echo "TROLL_REPELLENT" >> fuse2`

>Find the troll somewhere in /opt/troll_den.

**Expected:** showcase/src/main/resources/tRoLl.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 03 - Linux 101 .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2003%20-%20Linux%20101%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
