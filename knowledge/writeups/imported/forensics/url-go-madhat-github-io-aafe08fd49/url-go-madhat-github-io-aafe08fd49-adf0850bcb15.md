# hwp Write up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E4D8A470A9CC80A`
> Repository: url/go-madhat-github-io-aafe08fd49
> Original path: https://go-madhat.github.io/hwp-writeup/
> Source: https://go-madhat.github.io/hwp-writeup/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for hwp Write up.

## Concept

Reproduce the documented solution for hwp Write up and recover the flag.

## Objective

Reproduce the documented solution for hwp Write up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** /CCE2019 <2e39f57b3338326348657473b9966e64f665774c6f676963027567386164397d6363657b303832634c65747346696e644e65774c6f67696342756738d164397d6d7cdf75308c3bae6ddd753f8b483a0c2716573c1d080e112318475b000a57121743071e104a470d6c0c1a5302263d44230a1329416a6469667567386164397dd6e357a4c1d96eefbd8428ffb78832e8cbef2fc19f8635efc7ff39b5918565f1310a0613c1d96eef4c65747346696e641e20774c23666b63f68729656164397d6363657bd038306247647a67466b6e644e67774c6f676963426567386174397d6343657b303872634c757473466b6e644865774c6f676963447567386164397d6353657b303a32634c65747344692ee14e65674c6f776963427577386174397d6363657b203832634c65747346696e644e65774c6f676963427567386164397d6363657b303832634c65747346696e644e65774c6f676963425567387d64397d6363657b303832634c65747346696e644e65774c6f676963427567386164397d6363657b303832634c65747346696e644e65774c6f676963427567386164397d6363657b303832636211110b32696e648d64774c6f776963427767386166397d6363657b303832634c65747366696e046017132d1b0669631e7567386144397d6361657b303c32634c65747346696e644e65774c2f676923427567386164397d36e88987d8b132634c05fd9677bb0aef1c55fc1e63ec3b77c9074f37d62e1f4c9c52a5d70c594e616045b5bc4b68a986be3720c73d77e2217e74b7b3211cbcbd172964ab60b37a7bc73d5472958a522dc551fc

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import
 
requests

import
 
os

import
 
zipfile

import
 
shutil

url
 
=
 
"http://hwp3.cstek.shop/report.hwpx"

r
 
=
 
requests
.
get
(
url
,
 
allow_redirects
=
True
)

open
(
"report.zip"
,
 
"wb"
)
.
write
(
r
.
content
)

report
 
=
 
zipfile
.
ZipFile
(
"./report.zip"
)

report
.
extractall
()

f
 
=
 
open
(
"./BinData/image1.ps"
)

data
 
=
 
f
.
readline
()[
0xbca
:
0xc0a
]

flag
 
=
 
""

for
 
i
 
in
 
range
(
0
,
 
len
(
data
),
 
2
):

	
flag
 
=
 
flag
 
+
 
chr
(
int
(
data
[
i
:
i
+
2
],
 
16
))

print
 
flag

os
.
remove
(
"report.zip"
)

os
.
remove
(
"settings.xml"
)

os
.
remove
(
"mimetype"
)

os
.
remove
(
"version.xml"
)

shutil
.
rmtree
(
"BinData"
)

shutil
.
rmtree
(
"Preview"
)

shutil
.
rmtree
(
"META-INF"
)

shutil
.
rmtree
(
"Contents"
)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** FLAG : <REDACTED_FLAG>

## Source

- Repository: `url/go-madhat-github-io-aafe08fd49`
- Path: `https://go-madhat.github.io/hwp-writeup/`
- Commit: ``
- URL: https://go-madhat.github.io/hwp-writeup/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
