# 21. Tablet of Knossos

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1FD1BC7C6679A74`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 21_Tablet_of_Knossos/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/21_Tablet_of_Knossos/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

You managed to find the secret ingredient but the key it contains failed to unlock the next room. On looking around more deeply, you see that there remain signs of something that used to be there. Its was shattered and its fragments were scattered across the dark corridors of the labyrinth. However, nothing in the labyrinth is truly lost. Some objects are merely unreachable. Uncover what lies beyond the visible branches to piece together the thread and escape.

## Concept

You managed to find the secret ingredient but the key it contains failed to unlock the next room. On looking around more deeply, you see that there remain signs of something that used to be there. Its was shattered and its fragments were scattered across the dark corridors of the labyrinth. However, nothing in the labyrinth is truly lost. Some objects are merely unreachable. Uncover what lies beyond the visible branches to piece together the thread and escape.

## Objective

Reproduce the documented solution for 21. Tablet of Knossos and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

file, git

## Phases

### exploitation: Solve

You are given a zip which contains .git folder and a secret.md file which just states that the flag has been hidden inside this folder and has been divided into 16 parts. So We need to find the parts, as this in inititalized with git Flag is divided into 16 parts combine all and wrap in labyrinth{} wrapper to get the complete flag and submit. Now as the folder is initialized in git, i checked the git log using the following command : Inside the .git/objects/pack folder has a .mtimes file, which

Documented artifact:
commit 608a7a483206f909ca3f713c9b4f5852edcc8614 (HEAD -> master)
Author: daedalus 
Date:   Tue Mar 3 10:00:00 2026 +0000

    seal the northern gate

commit b4047973519d06f962fb54daa5366713a0aacc6d
Author: daedalus 
Date:   Mon Mar 2 10:00:00 2026 +0000

    add the hall of mirrors

commit ab24f62c0eee6865a6e6e4ccf55a20809a1abe99
Author: daedalus 
Date:   Sun Mar 1 10:00:00 2026 +0000

    chart the first corridor
(END)

**Expected:** show-index oids.

### exploitation: Solve (command 2)

You are given a zip which contains .git folder and a secret.md file which just states that the flag has been hidden inside this folder and has been divided into 16 parts. So We need to find the parts, as this in inititalized with git Flag is divided into 16 parts combine all and wrap in labyrinth{} wrapper to get the complete flag and submit. Now as the folder is initialized in git, i checked the git log using the following command : Inside the .git/objects/pack folder has a .mtimes file, which

Documented artifact:
❯ git fsck --unreachable --no-reflogs
Checking ref database: 100% (1/1), done.
Checking object directories: 100% (256/256), done.
Checking objects: 100% (25/25), done.
unreachable commit cdb855df2f8f3b39473051120ca48e58e5fd1583
unreachable commit 8e0e59ec9639aa0b57e1a1b9d2d5c10cad7e86e8
unreachable commit 91f26cf458c65ee42563af9f96e58bd5effbd048
unreachable commit 937f93c6601f545e4db315c4398e1fe05713105d
unreachable commit 59fc0db2c635bdc95c97d122b865a2b336fa7442
unreachable commit db4acaa12699006a6bc5b7f894971b120799c2a5
unreachable commit 20cedd8420c987469708da94209b3801336c1b77
unreachable commit a8184dfdb5f5dd2ec22382c87c101fdadd9de86f
unreachable commit 6ad8fe916e4edeec76358bc0aec1653eab6a3b62
unreachable commit 2c5f072d82bffc852bdbeadca334b9e1119b666d
unreachable commit b0569a15ca368820738213e9f868f88fc51a372e
unreachable commit b153cb537d52b93aa219f1e0f7a6ad89e87fcc37
unreachable commit f2c28ef15d40ecb044c445028da60f676021bd43
unreachable commit 3781b0fbc7a

**Expected:** show-index oids.

### exploitation: Solve (command 3)

You are given a zip which contains .git folder and a secret.md file which just states that the flag has been hidden inside this folder and has been divided into 16 parts. So We need to find the parts, as this in inititalized with git Flag is divided into 16 parts combine all and wrap in labyrinth{} wrapper to get the complete flag and submit. Now as the folder is initialized in git, i checked the git log using the following command : Inside the .git/objects/pack folder has a .mtimes file, which

Documented artifact:
❯ git cat-file -p cdb855df2f8f3b39473051120ca48e58e5fd1583
tree 4b825dc642cb6eb9a060e54bf8d69288fbee4904
author daedalus  1773154800 +0000
committer daedalus  1773154800 +0000

corridor 15: 2e4e

**Expected:** show-index oids.

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `21_Tablet_of_Knossos/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/21_Tablet_of_Knossos/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
