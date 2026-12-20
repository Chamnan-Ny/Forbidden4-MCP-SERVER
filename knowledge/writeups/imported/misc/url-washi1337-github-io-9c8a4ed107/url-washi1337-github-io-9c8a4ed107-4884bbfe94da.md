# 3 - aray

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9787A8F99091480A`
> Repository: url/washi1337-github-io-9c8a4ed107
> Original path: https://washi1337.github.io/ctf-writeups/writeups/flare-on/2024/3/
> Source: https://washi1337.github.io/ctf-writeups/writeups/flare-on/2024/3/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

First, let’s clean up some of the code. Sadly, it doesn’t seem like Visual Studio Code has a formatter for YARA files. However, with some regex find+replace magic, we can insert before every and keyword a newline (\n). Add a few tab characters (\t) as well to fix up the indentation and you get a near clean file: This reveals that all the YARA rule really does is checking whether a bunch of specific bytes follow a set of constraints.

## Concept

First, let’s clean up some of the code. Sadly, it doesn’t seem like Visual Studio Code has a formatter for YARA files. However, with some regex find+replace magic, we can insert before every and keyword a newline (\n). Add a few tab characters (\t) as well to fix up the indentation and you get a near clean file: This reveals that all the YARA rule really does is checking whether a bunch of specific bytes follow a set of constraints.

## Objective

Reproduce the documented solution for 3 - aray and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solving the Constraints

## Tools

python, file, z3

## Phases

### analysis: Solving the Constraints

We can group the types of constraints based on the type of comparisons or data that they operate on. The first obvious one is the expected file size, and is the easiest to solve: Then there is a checksum for the full file: Not super interesting to us, we will not be cracking MD5 hashes for 85 bytes of input, but it can be good as a final verification step. Then, there are a bunch of hashes and checksums computed for very small chunks of the file, each only 2 bytes long: Two byte constants are ea

```python
import
 
hashlib

import
 
binascii

def
 
bruteforce
(
func
,
 
expected
):

    
result
 
=
 
bytearray
(
2
)

    
for
 
i
 
in
 
range
(
0x10000
):

        
result
[
0
]
 
=
 
i
 
&
 
0xFF

        
result
[
1
]
 
=
 
(
i
 
>>
 
8
)
 
&
 
0xFF

        
if
 
func
(
result
)
 
==
 
expected
:

            
return
 
result

    
return
 
None

crc1
 
=
 
bruteforce
(
binascii
.
crc32
,
 
0x61089c5c
)

crc2
 
=
 
bruteforce
(
binascii
.
crc32
,
 
0x5888fc1b
)

crc3
 
=
 
bruteforce
(
binascii
.
crc32
,
 
0x66715919
)

crc4
 
=
 
bruteforce
(
binascii
.
crc32
,
 
0x7cab8d64
)

sha1
 
=
 
bruteforce
(
lambda
 
x
:
 
hashlib
.
sha256
(
x
).
hexdigest
(),
 
"403d5f23d149670348b147a15eeb7010914701a7e99aad2e43f90cfa0325c76f"
)

sha2
 
=
 
bruteforce
(
lambda
 
x
:
 
hashlib
.
sha256
(
x
).
hexdigest
(),
 
"593f2d04aab251f60c9e4b8bbc1e05a34e920980ec08351a18459b2bc7dbf2f6"
)

md1
 
=
 
bruteforce
(
lambda
 
x
:
 
hashlib
.
md5
(
x
).
hexdigest
(),
 
"89484b14b36a8d5329426a3d944d2983"
)

md2
 
=
 
bruteforce
(
lambda
 
x
:
 
hashlib
.
md5
(
x
).
hexdigest
(),
 
"f98ed07a4d5f50f7de1410d905f1477f"
)

md3
 
=
 
bruteforce
(
lambda
 
x
:
 
hashlib
.
md5
(
x
).
hexdigest
(),
 
"657dae0913ee12be6fb2a6f687aae1c7"
)

md4
 
=
 
bruteforce
(
lambda
 
x
:
 
hashlib
.
md5
(
x
).
hexdigest
(),
 
"738a656e8e8ec272ca17cd51e12f558b"
)
```

**Expected:** filesize == 85
...
hash.md5(0, filesize) == "b7dc94ca98aa58dabb5404541c812db2"
...
hash.crc32(8, 2) == 0x61089c5c
hash.crc32(34, 2) == 0x5888fc1b
hash.crc32(63, 2) == 0x66715919
hash.crc32(78, 2) == 0x7cab8d64
hash.sha256(14, 2) == "403d5f23d149670348b147a15eeb7010914701a7e99aad2e43f90cfa0325c76f"
hash.sha256(56, 2) == "593f2d04aab251f60c9e4b8bbc1e05a34e920980ec08351a18459b2bc7dbf2f6"
hash.md5(0, 2) == "89484b14b36a8d5329426a3d944d2983"
hash.md5(76, 2) == "f98ed07a4d5f50f7de1410d905f1477f"
hash.md5(50, 2) == "657dae0913ee12be6fb2a6f687aae1c7"
hash.md5(32, 2) == "738a656e8e8ec272ca17cd51e12f558b"
...
filesize
 
=
 
85

data
 
=
 
[
BitVec
(
f
"b
{
i
}
"
,
 
85
 
*
 
8
)
 
for
 
i
 
in
 
range
(
filesize
)]
...
s
 
=
 
Solver
()

s
.
add
(
filesize
 
^
 
data
[
11
]
 
!=
 
107
)

s
.
add
(
data
[
55
]
 
&
 
128
 
==
 
0
)

s
.
add
(
data
[
58
]
 
+
 
25
 
==
 
122
)

s
.
add
(
data
[
7
]
 
&
 
128
 
==
 
0
)

s
.
add
(
data
[
48
]
 
%
 
12
 

 
31
)

s
.
add
(
data
[
68
]
 
>
 
10
)

s
.
add
(
data
[
56
]
 
<
 
155
)

s
.
add
((
data
[
52
]
 
|
 
(
data
[
52
+
1
]
 
<<
 
8
)
 
|
 
(
data
[
52
+
2
]
 
<<
 
16
)
 
|
 
(
data
[
52
+
3
]
 
<<
 
24
))

## Source

- Repository: `url/washi1337-github-io-9c8a4ed107`
- Path: `https://washi1337.github.io/ctf-writeups/writeups/flare-on/2024/3/`
- Commit: ``
- URL: https://washi1337.github.io/ctf-writeups/writeups/flare-on/2024/3/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
