# Me Tarjan, You Jane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40FC78EBC919A8B1`
> Repository: Dvd848/CTFs
> Original path: 2020_CheckPoint_CSA/Me_Tarjan_You_Jane.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_CheckPoint_CSA/Me_Tarjan_You_Jane.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020 CheckPoint CSA
**Difficulty:** 

## Description

Tarjan got lost in the jungle! Can you help him to find the way to his beloved Jane? We put our faith in you. Good Luck! Two files were attached.

## Concept

Tarjan got lost in the jungle! Can you help him to find the way to his beloved Jane? We put our faith in you. Good Luck! Two files were attached.

## Objective

Reproduce the documented solution for Me Tarjan, You Jane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

Let's take a look at the files. The first file: Like the name indicates, it's a list of pairs. The second file: This file is 16MB of random (printable) data. Now, we have a pairs file, a tree file and Tarjen in the challenge name, this all points to Tarjan's off-line lowest common ancestors algorithm. This algorithm, given a list of pairs and a tree, computes the lowest common ancestors of each pair. Assuming this is true, we first need to determine how the tree is represented in tree.txt. If we

```bash
root@kali:/media/sf_CTFs/checkpoint/Me_Tarjan_You_Jane/Tarjan# xxd -g 1 tree.txt | head
00000000: 21 34 4d 4b 7d 3b 6d 4e 46 34 7e 77 33 25 3e 76  !4MK};mNF4~w3%>v
00000010: 2a 3f 55 68 33 7d 6c 2a 5a 2b 57 4e 3c 71 5d 6b  *?Uh3}l*Z+WN-u^ui+zS8
00000060: 48 67 2b 53 64 6b 7b 65 25 3c 75 29 54 4f 59 4c  Hg+Sdk{e%cnc.!d:xC
00000080: 5d 27 72 34 6a 5a 6e 62 42 24 22 6c 5d 63 4d 3f  ]'r4jZnbB$"l]cM?
00000090: 46 52 5b 40 35 79 6e 7b 27 67 67 30 57 73 42 57  FR[@5yn{'gg0WsBW
root@kali:/media/sf_CTFs/checkpoint/Me_Tarjan_You_Jane/Tarjan# xxd -g 1 tree.txt | tail
00ffff60: 2c 4a 4d 45 29 3c 36 7a 46 78 63 43 48 44 63 2c  ,JME)<6zFxcCHDc,
00ffff70: 28 59 4a 7b 36 60 2b 6e 52 5c 44 2f 2d 5e 3a 66  (YJ{6`+nR\D/-^:f
00ffff80: 43 3f 5f 4a 63 44 23 38 6d 58 4c 53 48 53 6a 7a  C?_JcD#8mXLSHSjz
00ffff90: 55 3a 61 6c 42 6d 35 6b 40 49 45 67 46 7e 27 6d  U:alBm5k@IEgF~'m
00ffffa0: 27 26 5f 33 34 6a 3a 34 2e 3b 24 49 67 63 64 3c  '&_34j:4.;$Igcd<
00ffffb0: 7a 69 44 67 46 62 6f 6a 70 7e 40 6d 41 69 24 22  ziDgFbojp~@mAi$"
00ffffc0: 70 63 70 79 70 6c 49 21 43 2b 63 57 21 26 4e 3f  pcpyplI!C+cW!&N?
00ffffd0: 65 30 69 28 35 42 22 6a 52 42 59 6a 26 56 7b 39  e0i(5B"jRBYj&V{9
00ffffe0: 35 60 73 6b 5d 44 45 2a 6f 6d 46 69 73 2e 30 6f  5`sk]DE*omFis.0o
00fffff0: 2d 74 49 64 66 4c 4a 4f 35 76 57 22 50 6b 34     -tIdfLJO5vW"Pk4
root@kali:/media/sf_CTFs/checkpoint/Me_Tarjan_You_Jane/Tarjan# ls -lh tree.txt
-rwxrwx--- 1 root vboxsf 16M Apr 29 08:31 tree.txt
```

**Expected:** root@kali:/media/sf_CTFs/checkpoint/Me_Tarjan_You_Jane/Tarjan# cat pairs.txt
[[9459011, 9459014], [8834567, 8834570], [16484715, 16484718], [10536999, 10537002], [5360200, 5360202], [9219552, 9219554], [12180815, 12180822], [6840232, 6840234], [9045060, 9045061], [11177208, 11177209], [11759735, 11759737], [14370512, 14370514], [5040815, 10081638], [14104364, 14104365], [5298400, 5298401], [520991, 520993], [4762656, 4762657], [3424404, 3424406], [1955787, 15646330], [15455827, 15455830], [16176083, 16176085], [16746452, 16746453], [5806147, 1451538], [8531676, 8531678], [847235, 6777909], [13936711, 13936714], [4484468, 4484470], [1783775, 1783777], [1515704, 757854], [1362647, 1362650], [9927216, 9927217], [12178935, 12178938], [15606523, 15606526], [8906755, 8906758], [3688248, 3688249], [13860120, 13860121], [7669927, 7669929], [11053915, 11053917], [10777908, 2694478], [12786419, 3196605], [13042600, 13042602], [15378273, 7689137], [15287808, 15287810], [1187667, 1187670], [597726
...
+---+---+---+---+---+---+
| A | B | C | D | E | F |
+---+---+---+---+---+---+

### exploitation: Solution (command 2)

Let's take a look at the files. The first file: Like the name indicates, it's a list of pairs. The second file: This file is 16MB of random (printable) data. Now, we have a pairs file, a tree file and Tarjen in the challenge name, this all points to Tarjan's off-line lowest common ancestors algorithm. This algorithm, given a list of pairs and a tree, computes the lowest common ancestors of each pair. Assuming this is true, we first need to determine how the tree is represented in tree.txt. If we

Documented artifact:
A    
     /   \
    B     C
  /  \   /
 D    E F

**Expected:** root@kali:/media/sf_CTFs/checkpoint/Me_Tarjan_You_Jane/Tarjan# cat pairs.txt
[[9459011, 9459014], [8834567, 8834570], [16484715, 16484718], [10536999, 10537002], [5360200, 5360202], [9219552, 9219554], [12180815, 12180822], [6840232, 6840234], [9045060, 9045061], [11177208, 11177209], [11759735, 11759737], [14370512, 14370514], [5040815, 10081638], [14104364, 14104365], [5298400, 5298401], [520991, 520993], [4762656, 4762657], [3424404, 3424406], [1955787, 15646330], [15455827, 15455830], [16176083, 16176085], [16746452, 16746453], [5806147, 1451538], [8531676, 8531678], [847235, 6777909], [13936711, 13936714], [4484468, 4484470], [1783775, 1783777], [1515704, 757854], [1362647, 1362650], [9927216, 9927217], [12178935, 12178938], [15606523, 15606526], [8906755, 8906758], [3688248, 3688249], [13860120, 13860121], [7669927, 7669929], [11053915, 11053917], [10777908, 2694478], [12786419, 3196605], [13042600, 13042602], [15378273, 7689137], [15287808, 15287810], [1187667, 1187670], [597726
...
+---+---+---+---+---+---+
| A | B | C | D | E | F |
+---+---+---+---+---+---+

### exploitation: Solution (command 3)

Let's take a look at the files. The first file: Like the name indicates, it's a list of pairs. The second file: This file is 16MB of random (printable) data. Now, we have a pairs file, a tree file and Tarjen in the challenge name, this all points to Tarjan's off-line lowest common ancestors algorithm. This algorithm, given a list of pairs and a tree, computes the lowest common ancestors of each pair. Assuming this is true, we first need to determine how the tree is represented in tree.txt. If we

Documented artifact:
0    
     /   \
    1     2
  /  \   /
 3    4 5

**Expected:** root@kali:/media/sf_CTFs/checkpoint/Me_Tarjan_You_Jane/Tarjan# cat pairs.txt
[[9459011, 9459014], [8834567, 8834570], [16484715, 16484718], [10536999, 10537002], [5360200, 5360202], [9219552, 9219554], [12180815, 12180822], [6840232, 6840234], [9045060, 9045061], [11177208, 11177209], [11759735, 11759737], [14370512, 14370514], [5040815, 10081638], [14104364, 14104365], [5298400, 5298401], [520991, 520993], [4762656, 4762657], [3424404, 3424406], [1955787, 15646330], [15455827, 15455830], [16176083, 16176085], [16746452, 16746453], [5806147, 1451538], [8531676, 8531678], [847235, 6777909], [13936711, 13936714], [4484468, 4484470], [1783775, 1783777], [1515704, 757854], [1362647, 1362650], [9927216, 9927217], [12178935, 12178938], [15606523, 15606526], [8906755, 8906758], [3688248, 3688249], [13860120, 13860121], [7669927, 7669929], [11053915, 11053917], [10777908, 2694478], [12786419, 3196605], [13042600, 13042602], [15378273, 7689137], [15287808, 15287810], [1187667, 1187670], [597726
...
+---+---+---+---+---+---+
| A | B | C | D | E | F |
+---+---+---+---+---+---+

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_CheckPoint_CSA/Me_Tarjan_You_Jane.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_CheckPoint_CSA/Me_Tarjan_You_Jane.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
