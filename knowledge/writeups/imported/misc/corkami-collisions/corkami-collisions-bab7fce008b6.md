# Prefixes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3ABAEBF1A2D3D51`
> Repository: corkami/collisions
> Original path: workshop/prefixes/README.html
> Source: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/workshop/prefixes/README.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Default N=1 variant. N = 2 variant. N = 3 variant. Prefix longer than a block. 20 bytes prefix in the last block. 24 bytes prefix in the last block. PNG exploit prefix.

## Concept

Default N=1 variant. N = 2 variant. N = 3 variant. Prefix longer than a block. 20 bytes prefix in the last block. 24 bytes prefix in the last block. PNG exploit prefix.

## Objective

Reproduce the documented solution for Prefixes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- FastColl
- UniColl
- HashClash CPC

## Tools

file

## Phases

### analysis: FastColl

No prefix No prefix, 2nd try. With a prefix.

**Expected:** $ radiff2 -x 01*
  offset     0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF    0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF

0x00000000  
3775c1f1c4a75ae79ce0de7a5b108026 7u....Z....z[..&   3775c1f1c4a75ae79ce0de7a5b108026 7u....Z....z[..&

0x00000010! 
02abd9
39
c96c5f0212c27fdacd0da3b0
 
...
9
.l_.........
   
02abd9
b9
c96c5f0212c27fdacd0da3b0
 
...
.
.l_.........

0x00000020! 
8cedfaf3e1a3fdb4ef09e7fbb1
c399
1d
 
.............
..
.
   
8cedfaf3e1a3fdb4ef09e7fbb1
439a
1d
 
.............
C.
.

0x00000030! 
cd91c845e66efd3dc7bb61
52
3ef4e038
 
...E.n.=..a
R
>..8
   
cd91c845e66efd3dc7bb61
d2
3ef4e038
 
...E.n.=..a
.
>..8

0x00000040  
49118569ebcc179c934f40eb3302ad20 I..i.....O@.3..    49118569ebcc179c934f40eb3302ad20 I..i.....O@.3.. 

0x00000050! 
a4092d
fb
15fa201dd1db17cddd29591e
 
..-
.
.. ......)Y.
   
a4092d
7b
15fa201dd1db17cddd29591e
 
..-
{
.. ......)Y.

0x00000060! 
39899ef679469fe68b85c5efde
424f
46
 
9...yF.......
BO
F
   
39899ef679469fe68b85c5efde
c24e
46
 
9...yF
...
$ radiff2 -x 02*
  offset     0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF    0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF

0x00000000  
1d9256c934f6c6f2c90c9790aa16552a ..V.4.........U*

### analysis: UniColl

Default N=1 variant. N = 2 variant. N = 3 variant. Prefix longer than a block. 20 bytes prefix in the last block. 24 bytes prefix in the last block. PNG exploit prefix.

**Expected:** $ radiff2 -x 04*
  offset     0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF    0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF

0x00000000! 
48657265206973206d
79
207072656669
 
Here is m
y
 prefi
   
48657265206973206d
7a
207072656669
 
Here is m
z
 prefi

0x00000010  
7821210a853377e34e2db4f73352cd17 x!!..3w.N-..3R..   7821210a853377e34e2db4f73352cd17 x!!..3w.N-..3R..

0x00000020  
63f024118e42ee0d6d731d18faba3f2d c.$..B..ms....?-   63f024118e42ee0d6d731d18faba3f2d c.$..B..ms....?-
...

0x00000040! 
537543d73b339afee7
b8
edbdaea807b9
 
SuC.;3...
.
......
   
537543d73b339afee7
b7
edbdaea807b9
 
SuC.;3...
.
......

0x00000050  
f449fa94340154dbbe873c39afcda182 .I..4.T...<9....   f449fa94340154dbbe873c39afcda182 .I..4.T...<9....

0x00000060  
c4ea3af89b7cbad3acaf3d47a1030d34 ..:..|....=G...4   c4ea3af89b7cbad3acaf3d47a1030d34 ..:..|....=G...4
...
...
$ radiff2 -x 05-uc-n2-*
  offset     0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF    0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF

0x00000000! 
556e69
43
6f6c6c203220707265666978
 
Uni
C
oll 2 prefix
   
556e69
c3
6f6c6c203220707265666978
 
Uni
.
oll 2 prefix

0x00000010! 
2032306224fa3f502f7ab1
a7
04dc2f39
 
 20b$.?P/z.
.

### analysis: HashClash CPC

yes/no Colliding PE headers (CPC+IPC exploit).

**Expected:** $ radiff2 -x 10*
  offset     0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF    0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF

0x00000000! 6e6f00
00000000000000000000000000
 
no.
.............
   
796573
00000000000000000000000000
 
yes
.............

0x00000010  
00000000000000000000000000000000 ................   00000000000000000000000000000000 ................

0x00000020  
00000000000000000000000000000000 ................   00000000000000000000000000000000 ................

0x00000030! 
0000000000000000
1971e7f70972fb06
 
........
.q...r..
   
0000000000000000
b74638098a46f17b
 
........
.F8..F.{

0x00000040  
f34526136660c801b92a75255a6723a6 .E&.f`...*u%Zg#.   f34526136660c801b92a75255a6723a6 .E&.f`...*u%Zg#.

0x00000050  
923deb8db0b757f1459f2295bec04375 .=....W.E."...Cu   923deb8db0b757f1459f2295bec04375 .=....W.E."...Cu

0x00000060! 
9198a2d3e0fd59edd1c5fa0b796597
51
 
......Y.....ye.
Q
   
9198a2d3e0fd59edd1c5fa0b796597
4d
 
......Y.....ye.
M

0x00000070  
b3b3e40c110c90
...
$ radiff2 -x 11*
  offset     0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF    0 1 2 3 4 5 6 7 8 9 A B C D E F 0123456789ABCDEF

0x00000000  
4d5a90000300000004000000ffff0000 MZ..............

## Source

- Repository: `corkami/collisions`
- Path: `workshop/prefixes/README.html`
- Commit: `e3c2088246bdb2ce377e77fdd4742fc6adea0276`
- URL: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/workshop/prefixes/README.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
