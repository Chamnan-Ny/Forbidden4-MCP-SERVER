# L3ak CTF 2025 03 Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC94F95F0954AC6C`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: forensics/Wi-Fight-A-Ghost/solution/Wi-FightAGhost Walkthrough.pdf
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/forensics/Wi-Fight-A-Ghost/solution/Wi-FightAGhost%20Walkthrough.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

A Ghost never stays in one place for long. We have been hunting one and intercepted his device after a recent op. We believe it holds clues to his movements across the city. Your task is to retrace his footsteps. Analyze system artifacts, browser history, and wireless configurations. Find out: Which networks he connected to When and where he connected What he was doing while online This isn’t just digital — his path through the physical world is buried in the data.

## Concept

A Ghost never stays in one place for long. We have been hunting one and intercepted his device after a recent op. We believe it holds clues to his movements across the city. Your task is to retrace his footsteps. Analyze system artifacts, browser history, and wireless configurations. Find out: Which networks he connected to When and where he connected What he was doing while online This isn’t just digital — his path through the physical world is buried in the data.

## Objective

Reproduce the documented solution for L3ak CTF 2025 03 Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- KAPE
- 1. What was the hostname of the device?
- 2. What was the SSID of the first Wi-Fi network they connected to?
- SQL

## Tools

file

## Phases

### analysis: KAPE

output containing Windows artifacts. Most of the questions can be answered using the Registry files found in . Many answers are contained in the logs from as well. Regripper will make the tasks easier.

**Expected:** onfig
c
...
winevent

### analysis: 1. What was the hostname of the device?

Using regripper on SYSTEM. Answer:

**Expected:** PHOENIXDOWNS
99

### analysis: 2. What was the SSID of the first Wi-Fi network they connected to?

Using regripper on SYSTEM

**Expected:** mugs
guest
_
_
5
G

### analysis: SQL

database in . Looking in can open with sqlitebrowser . Looking at the urls table. They visited a GitHub page on DFIR.

**Expected:** pp
t
...
A
Da
a
sers
ot
i
pp
t
o
l
i
rosoft
dge
ser
t
ef
ult
...
/
/
/
/
/
/
/
/
/
KAPEOUT
C
U
N
V
A
Da
a
L
ca
M
c
E
U
Da
a
D
a
istory
...
H
...
https
githu
om
d
issell
lo
m
in
lue
ook
lue
ook
md
://
.
/
/
/
/
/
_
/
_
.
b
c
b
6
DFIR
b
b
a
B
B
B
B

### analysis: 6. What file did they download at the first café?

Further down on the same table we see they went to download Chrome . Shifting to the downloads table in the db. In regripper we can see further evidence of the file.

**Expected:** SYSTEM
...
hrome
etup
exe
.
C
S

### analysis: 7. They started taking notes — what was the name of the file?

From @ we can view RecentDocs. This shows a text file.

**Expected:** regripper
r
sers
ot
i
-
.
-
/
/
/
/
NTUSER
DAT
a
KAPEOUT
C
U
N
V
...
ow
o
k
he
orld
txt
.
H
T
Hac
T
W

### analysis: 8. What is the contents of the notes?

Looking at the to the file we can see it it should be on the onedrive desktop Going to the KAPE output we dont have that file. Looking at the Orange box we can see the file is really small. If the file is smaller than ~900 bytes it could be stored in the MFT itself. Using Chainsaw to dump and decode the .

**Expected:** lnk
...
.
...
MFT
...
r
ti
e
nd
t
ke
good
notes
P
ac
c
a
a

### analysis: 9. What was the SSID of the second Wi-Fi network they connected to?

In regripper

**Expected:** SYSTEM
...
lley
t
A
Ca

### analysis: 13. What website did they log into at the second café?

From the first couple questions we found that they downloaded Chrome . This information can be accessed like before at Again, using sqlitebrowser to view . Looking at the url table the answer is in the 3rd row.

**Expected:** sers
ot
i
pp
t
o
l
oogle
hrome
ser
/
/
/
/
/
/
/
/
KAPEOUT
C
U
N
V
A
Da
a
L
ca
G
C
U
t
ef
ult
/
Da
a
D
a
...
istory
H
...
https
www
l
k
te
m
://
.
.
a
a
3

### analysis: 14. What was the MAC address of the Wi-Fi adapter used at the cafés?

In regripper looking at we can see the We can confirm this using the logs from . Looking again at the second café.

**Expected:** i
i
erm
nent
ddress
-
SYSTEM
W
F
P
a
A
...
winevt
...
e
:
:
:
:
:
48
51
c
5
35
a
53

### analysis: 16. What city did all of this take place in?

Again using regripper on can see the device is in Mountain Time. Can confirm this with Mugs cafe being right next to Alley Cat.

**Expected:** SYSTEM
...
ort
ollins
F
C

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `forensics/Wi-Fight-A-Ghost/solution/Wi-FightAGhost Walkthrough.pdf`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/forensics/Wi-Fight-A-Ghost/solution/Wi-FightAGhost%20Walkthrough.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
