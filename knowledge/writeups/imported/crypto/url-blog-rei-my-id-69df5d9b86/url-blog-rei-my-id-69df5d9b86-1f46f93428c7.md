# CryptoNite CTF 2026 - The Epstein Files - Forensics Writeup - Reidho Satria

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89ED976E4274BF5D`
> Repository: url/blog-rei-my-id-69df5d9b86
> Original path: https://blog.rei.my.id/posts/75/cryptonite-ctf-2026-the-epstein-files-forensics-writeup/
> Source: https://blog.rei.my.id/posts/75/cryptonite-ctf-2026-the-epstein-files-forensics-writeup/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Cryptonite CTF 2026 The Epstein Files Forensics Writeup.html
**Difficulty:** 

## Description

Welp, a person of interest seems to have hidden the flag in the given extract of the epstein files. But something feels off, almost like things have been erased from plain view. Can you find what’s going on underneath and recover the flag?

## Concept

The file looked like an ordinary PDF at first, so I started with basic type confirmation. The challenge hint about something being erased from plain view made me check the page tree itself. The /Pages object said there were only 3 kids, but object 6 was also a full /Type /Page with its own content stream and resources. That is exactly the kind of “hidden in structure” trick this challenge was pointing at. From visible text, the document literally leaked an AES key string, and from raw strings it leaked an aes-iv key: marker. Those two values became the crypto parameters. Then I decoded the hidden orphan-page text stream (10 0 R) by parsing the F8 ToUnicode CMap and translating CID pairs to h

## Objective

Reproduce the documented solution for CryptoNite CTF 2026 - The Epstein Files - Forensics Writeup - Reidho Satria and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis (command 2)
- Analysis (command 3)
- Solution

## Tools

netcat, python, strings, file, radare2, qpdf

## Phases

### analysis: Analysis

The file looked like an ordinary PDF at first, so I started with basic type confirmation. The challenge hint about something being erased from plain view made me check the page tree itself. The /Pages object said there were only 3 kids, but object 6 was also a full /Type /Page with its own content stream and resources. That is exactly the kind of “hidden in structure” trick this challenge was pointing at. From visible text, the document literally leaked an AES key string, and from raw strings it

```python
141:Password reference string recovered from notebook corresponding AES-128 Key:

142:3f9c2a7b8d4e1f609a2b3c4d5e6f7081
```

**Expected:** file
 /home/rei/Downloads/output.pdf
...
/home/rei/Downloads/output.pdf: PDF document, version 1.7, 3 page(s)
...
qpdf
 --show-object=4
 /home/rei/Downloads/output.pdf
 |
 rg
 "/Count|/Kids|/Type"
...
>
...
qpdf
 --show-object=6
 /home/rei/Downloads/output.pdf
 |
 rg
 "/Type /Page|/Contents|/Parent|/F8|/Image38|/Image40"
...
> ... /XObject > ... /Type /Page >>
...
pdftotext
 /home/rei/Downloads/output.pdf
 -
 |
 rg
 -n
 "AES-128 Key|3f9c2a7b8d4e1f609a2b3c4d5e6f7081"
...
2:%aes-iv key:a1b2c3d4e5f60718293a4b5c6d7e8f90
...
# extract_hidden_hex.py

import
 re

import
 subprocess

pdf 
=
 "/home/rei/Downloads/output.pdf"

def
 show_object
(obj_id: 
int
, stream: 
bool
 =
 False
) -> 
str
:

    cmd 
=
 [
"qpdf"
, 
f
"--show-object=
{
obj_id
}
"
, pdf]

    if
 stream:

        cmd 
=
 [
"qpdf"
, 
f
"--show-object=
{
obj_id
}
"
, 
"--filtered-stream-data"
, pdf]

    return
 subprocess.run(cmd, 
capture_output
=
True
, 
text
=
True
, 
check
=
False
).stdout

obj6 
=
 show_object(
6
)

f8_obj 
=
 int
(re.search(
r
"
/F8
\s
+
(\

### analysis: Analysis (command 2)

The file looked like an ordinary PDF at first, so I started with basic type confirmation. The challenge hint about something being erased from plain view made me check the page tree itself. The /Pages object said there were only 3 kids, but object 6 was also a full /Type /Page with its own content stream and resources. That is exactly the kind of “hidden in structure” trick this challenge was pointing at. From visible text, the document literally leaked an AES key string, and from raw strings it

```bash
strings
 /home/rei/Downloads/output.pdf
 |
 rg
 -n
 "aes-iv key|a1b2c3d4e5f60718293a4b5c6d7e8f90"
```

**Expected:** file
 /home/rei/Downloads/output.pdf
...
/home/rei/Downloads/output.pdf: PDF document, version 1.7, 3 page(s)
...
qpdf
 --show-object=4
 /home/rei/Downloads/output.pdf
 |
 rg
 "/Count|/Kids|/Type"
...
>
...
qpdf
 --show-object=6
 /home/rei/Downloads/output.pdf
 |
 rg
 "/Type /Page|/Contents|/Parent|/F8|/Image38|/Image40"
...
> ... /XObject > ... /Type /Page >>
...
pdftotext
 /home/rei/Downloads/output.pdf
 -
 |
 rg
 -n
 "AES-128 Key|3f9c2a7b8d4e1f609a2b3c4d5e6f7081"
...
2:%aes-iv key:a1b2c3d4e5f60718293a4b5c6d7e8f90
...
# extract_hidden_hex.py

import
 re

import
 subprocess

pdf 
=
 "/home/rei/Downloads/output.pdf"

def
 show_object
(obj_id: 
int
, stream: 
bool
 =
 False
) -> 
str
:

    cmd 
=
 [
"qpdf"
, 
f
"--show-object=
{
obj_id
}
"
, pdf]

    if
 stream:

        cmd 
=
 [
"qpdf"
, 
f
"--show-object=
{
obj_id
}
"
, 
"--filtered-stream-data"
, pdf]

    return
 subprocess.run(cmd, 
capture_output
=
True
, 
text
=
True
, 
check
=
False
).stdout

obj6 
=
 show_object(
6
)

f8_obj 
=
 int
(re.search(
r
"
/F8
\s
+
(\

### analysis: Analysis (command 3)

The file looked like an ordinary PDF at first, so I started with basic type confirmation. The challenge hint about something being erased from plain view made me check the page tree itself. The /Pages object said there were only 3 kids, but object 6 was also a full /Type /Page with its own content stream and resources. That is exactly the kind of “hidden in structure” trick this challenge was pointing at. From visible text, the document literally leaked an AES key string, and from raw strings it

```bash
python
 /home/rei/Downloads/extract_hidden_hex.py
```

**Expected:** file
 /home/rei/Downloads/output.pdf
...
/home/rei/Downloads/output.pdf: PDF document, version 1.7, 3 page(s)
...
qpdf
 --show-object=4
 /home/rei/Downloads/output.pdf
 |
 rg
 "/Count|/Kids|/Type"
...
>
...
qpdf
 --show-object=6
 /home/rei/Downloads/output.pdf
 |
 rg
 "/Type /Page|/Contents|/Parent|/F8|/Image38|/Image40"
...
> ... /XObject > ... /Type /Page >>
...
pdftotext
 /home/rei/Downloads/output.pdf
 -
 |
 rg
 -n
 "AES-128 Key|3f9c2a7b8d4e1f609a2b3c4d5e6f7081"
...
2:%aes-iv key:a1b2c3d4e5f60718293a4b5c6d7e8f90
...
# extract_hidden_hex.py

import
 re

import
 subprocess

pdf 
=
 "/home/rei/Downloads/output.pdf"

def
 show_object
(obj_id: 
int
, stream: 
bool
 =
 False
) -> 
str
:

    cmd 
=
 [
"qpdf"
, 
f
"--show-object=
{
obj_id
}
"
, pdf]

    if
 stream:

        cmd 
=
 [
"qpdf"
, 
f
"--show-object=
{
obj_id
}
"
, 
"--filtered-stream-data"
, pdf]

    return
 subprocess.run(cmd, 
capture_output
=
True
, 
text
=
True
, 
check
=
False
).stdout

obj6 
=
 show_object(
6
)

f8_obj 
=
 int
(re.search(
r
"
/F8
\s
+
(\

### exploitation: Solution

CryptoNite CTF 2026 - The Epstein Files - Forensics Writeup https://blog.rei.my.id/posts/75/cryptonite-ctf-2026-the-epstein-files-forensics-writeup/ Author Reidho Satria Published at 2026-03-10 License CC BY-NC-SA 4.0

```bash
python
 /home/rei/Downloads/solve_epstein_files.py
```

**Expected:** # solve_epstein_files.py

from
 Crypto.Cipher 
import
 AES

import
 itertools

import
 re

prefix_pt 
=
 b
"TACHYON{PDF_St3g4n0gr4phy_i5_koo"

base_ct 
=
 bytes
.fromhex(

    "4fc80625b049f68462f7d02e79a8cbc1875ecd11a2b331eaccc998fc9ffb3647d0adb35e9930"

)

key 
=
 bytes
.fromhex(
"3f9c2a7b8d4e1f609a2b3c4d5e6f7081"
)

iv 
=
 bytes
.fromhex(
"a1b2c3d4e5f60718293a4b5c6d7e8f90"
)

seeds 
=
 [

    "15f4aa88c894c09a9967"
,

    "15f4aa88c894c09a9a67"
,

    "15f4aa88cc894c09a9a6"
,

    "15f4aa88c894c094c09a"
,

]

hexchars 
=
 "0123456789abcdef"

candidates 
=
 set
(seeds)

for
 s 
in
 seeds:

    for
 i, ch 
in
 enumerate
(s):

        for
 repl 
in
 hexchars:

            if
 repl 
!=
 ch:

                candidates.add(s[:i] 
+
 repl 
+
 s[i 
+
 1
 :])

    for
 i, j 
in
 itertools.combinations(
range
(
len
(s)), 
2
):

        for
 r1 
in
 hexchars:

            if
 r1 
==
 s[i]:

                continue

            for
 r2 
in
 hexchars:

                if
 r2 
==
 s[j]:

      
...
VALID_PKCS7_COUNT 1

TAIL 15f4aa88c894c09a9a67 PAD 7

PLAINTEXT <REDACTED_FLAG>

FLAGS ['<REDACTED_FLAG>']

## Source

- Repository: `url/blog-rei-my-id-69df5d9b86`
- Path: `https://blog.rei.my.id/posts/75/cryptonite-ctf-2026-the-epstein-files-forensics-writeup/`
- Commit: ``
- URL: https://blog.rei.my.id/posts/75/cryptonite-ctf-2026-the-epstein-files-forensics-writeup/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
