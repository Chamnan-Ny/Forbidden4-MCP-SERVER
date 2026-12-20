# Reverse engineering an unknown CRC Published on 2023.03.31

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC59EFA185400B40`
> Repository: url/voidcomputing-hu-f8f66553bf
> Original path: https://voidcomputing.hu/blog/crc-reversing/
> Source: https://voidcomputing.hu/blog/crc-reversing/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

I had an embedded (Cortex-M4-based) device on my hand, some ~5 firmware files that I obtained *fully legally*. If I booted the device while holding down the "volume UP" button, this splash screen appeared on USB-to-serial: (It has been redacted because it's not important and I don't want to appear in specific search results) Naturally, I pressed $ 1, and got a new prompt: Not having any better ideas, I switched to a pyserial to automate the process and with it, directly sent in one of the firmware files. And it started successfully after the $5 command. OK, we are done with the positive control. Looking at the firmware files, it was quite apparent that it didn't have any cryptographic signatures (there were no 0x80 or bigger blobs with very high entropy), and in fact the header was incredibly simple: It may not look *that* simple to you, so let me break it down: ee a1 19 6f: 4 byte check

## Concept

I had an embedded (Cortex-M4-based) device on my hand, some ~5 firmware files that I obtained *fully legally*. If I booted the device while holding down the "volume UP" button, this splash screen appeared on USB-to-serial: (It has been redacted because it's not important and I don't want to appear in specific search results) Naturally, I pressed $ 1, and got a new prompt: Not having any better ideas, I switched to a pyserial to automate the process and with it, directly sent in one of the firmware files. And it started successfully after the $5 command. OK, we are done with the positive control. Looking at the firmware files, it was quite apparent that it didn't have any cryptographic signatures (there were no 0x80 or bigger blobs with very high entropy), and in fact the header was incredibly simple: It may not look *that* simple to you, so let me break it down: ee a1 19 6f: 4 byte check

## Objective

Reproduce the documented solution for Reverse engineering an unknown CRC Published on 2023.03.31 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The task
- CRC
- The first success
- Brute forcing the CRC polynomial

## Tools

python, strings, file

## Phases

### analysis: The task

I had an embedded (Cortex-M4-based) device on my hand, some ~5 firmware files that I obtained *fully legally*. If I booted the device while holding down the "volume UP" button, this splash screen appeared on USB-to-serial: (It has been redacted because it's not important and I don't want to appear in specific search results) Naturally, I pressed $ 1, and got a new prompt: Not having any better ideas, I switched to a pyserial to automate the process and with it, directly sent in one of the firmwa

**Expected:** =========================
 
Home
 
Menu
 
==========================

==============================================================

--------------------------------------------------------------

=
  
Version
:
 
Vxx
.
xx
.
xx
                                        
=

=
  
Revise
 
Date
:
 
xx
-
xx
-
xx
                                     
=

=
  
Software
 
Name
:
 
xxxxxxx_Bootloader
                         
=

=
  
(
c
)
 
COPYRIGHT
 
xxxxxxxxxxxxxxxxxxxxxxx
 
All
 
rights
 
reserved
 
=

==============================================================

$
1
 
-------
 
Download
 
New
 
xxxxxxxxxxx_App

$
2
 
-------
 
Download
 
xxxxProgram

$
3
 
-------
 
Download
 
xxxxxxProgram

$
5
 
-------
 
Jump
 
To
 
xxxxx
 
App
...
Waiting
 
New
 
xxxxxxx_App
 
to
 
be
 
Write
 
Flash_addr
 
0
xxxxxxxx

Start
 
Download
 
xxxxx
 
APP
...
Download
 
xxxxxApp
 
Length
 
is
 
80681
 
Byte
!

Check
 
New
 
xxxxxxx_App
 
CRC
 
Success
!

Recvd
:
 

 
File
 
Name
 
:
 
CONF7

 
Size
:
 
80681
     
Bytes
...
ee a1 19 6f 29 3b 01 00  43 4f 4e 46 37 00 56 30  |...o);..CONF7.V0|
2e 31 2e 32 00 00 a8 53  01 20 35 10 05 08 97 0d  |.1.2...S. 5.....|
05 08 f9 0d 05 08 fb 0d  05 08 fd 0d 05 08

### analysis: CRC

Spoiler: CRC is literally just division over GF(2) polynomials. The CRC polynomial is the divisor, CRC checksum itself is the remainder. It's the same as long division taught in elementary school, but spicier. Just remember that over GF(2), addition and subtraction are the same. There's a great example of the steps on wikipedia, which I'll just copy paste here: And an example code with the CCIT-16 polynomial (a.k.a the XMODEM checksum):

**Expected:** 11010011101100
 
000
 
<---
 
input
 
right
 
padded
 
by
 
3
 
bits

1011
               
<---
 
divisor

01100011101100
 
000
 
<---
 
result
 
(
not
e
 
the
 
first
 
four
 
bits
 
are
 
the
 
XOR
 
with
 
the
 
divisor
 
beneath
,
 
the
 
rest
 
of
 
the
 
bits
 
are
 
unchanged
)

 
1011
              
<---
 
divisor
 
...

00111011101100
 
000

  
1011

00010111101100
 
000

   
1011

00000001101100
 
000
 
<---
 
not
e
 
that
 
the
 
divisor
 
moves
 
over
 
to
 
align
 
with
 
the
 
next
 
1
 
in
 
the
 
dividend
 
(
sin
ce
 
quotient
 
for
 
that
 
step
 
was
 
zero
)

       
1011
             
(
in
 
other
 
words
,
 
it
 
doesn
'
t
 
necessarily
 
move
 
on
e
 
bit
 
per
 
iteration
)

00000000110100
 
000

        
1011

00000000011000
 
000

         
1011

00000000001110
 
000

          
1011

00000000000101
 
000

           
101
 
1

00000000000000
 
100

            
10
 
11

00000000000000
 
100

             
1
 
011

-----------------

00000000000000
 
100
 
<---

### analysis: The first success

So I learned all the above yesterday, it was an interesting refresher for my rusty college math skills. Fortunately this little side-quest only took a few hours, which is lucky considering my untreated ADHD. But... we were doing something important, weren't we? Oh yeah, I still have a firmware checksum to crack. But first, I wanted to try the xor thing. I found two firmware files that had the same length. In fact, they differed in two bits (a version character was upped from '1' to '2'). I xored

**Expected:** $
 
hexdump
 
-C
 
xxxor.bin

00000000
  
15
 
a8
 
97
 
7c
 
00
 
00
 
00
 
00
  
00
 
00
 
00
 
00
 
00
 
00
 
00
 
00
  
|
...
|
............
|

00000010
  
00
 
00
 
00
 
00
 
00
 
00
 
00
 
00
  
00
 
00
 
00
 
00
 
00
 
00
 
00
 
00
  
|
................
|

*

00001870
  
00
 
00
 
00
 
00
 
00
 
00
 
00
 
00
  
00
 
00
 
00
 
03
 
00
 
00
 
00
 
00
  
|
................
|

00001880
  
00
 
00
 
00
 
00
 
00
 
00
 
00
 
00
  
00
 
00
 
00
 
00
 
00
 
00
 
00
 
00
  
|
................
|

*
0000fca0
  
00
                                                
|
.
|

0000fca1
...
Download
 
xxxxxApp
 
Length
 
is
 
64665
 
Byte
!

Check
 
New
 
xxxxxxx_App
 
CRC
 
Success
!

Recvd
:
 

 
File
 
Name
 
:
 

 
Size
:
 
64665
     
Bytes

### analysis: Brute forcing the CRC polynomial

I had several choices for doing the brute force: Writing it in python Writing it in C, C++, Rust, CUDA, whatever Using someone else's solution I opted for the last one, because obviously. The tool that worked for me is called CRC RevEng. The usage was straightforward: 1. I Modified my firmware files so they look like [data] + [checksumbytes], without the length field. 2. Ran RevEng with the following parameters: ./reveng -w 32 -i 0 -x 0 -f -s fw_mod1 fw_mod2 fw_mod3 fw_mod4 It spat out a result

**Expected:** width=32
poly=0xf4acfb13
init=0x00000000
refin=false
refout=false
xorout=0x00000000
check=0x6c9f84a8
residue=0x00000000
name=(none)
...
Download
 
xxxxxApp
 
Length
 
is
 
80681
 
Byte
!

Check
 
New
 
xxxxxxx_App
 
CRC
 
Success
!

Recvd
:
 

 
File
 
Name
 
:
 
HACKD

 
Size
:
 
80681
     
Bytes

## Source

- Repository: `url/voidcomputing-hu-f8f66553bf`
- Path: `https://voidcomputing.hu/blog/crc-reversing/`
- Commit: ``
- URL: https://voidcomputing.hu/blog/crc-reversing/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
