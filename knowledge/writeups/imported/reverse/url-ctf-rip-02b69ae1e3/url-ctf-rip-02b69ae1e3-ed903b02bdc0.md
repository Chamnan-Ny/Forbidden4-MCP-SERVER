# SecuInside CTF 2016 - Cykor 00002 CGC Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14FD026FD40919D3`
> Repository: url/ctf-rip-02b69ae1e3
> Original path: https://ctf.rip/secuinside2016-cykor00002/
> Source: https://ctf.rip/secuinside2016-cykor00002/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Secuinside 2016 Cykor 00002.html
**Difficulty:** 

## Description

Reading time ~8 minutes /.entry-reading-time /.header-title-wrap Was pretty surprised to see CGC challenges on the SecuInside CTF this year so I got involved with these. Dusted off my CGC vagrant VM from Defcon earlier this year and went to town. This second challenge was a bit more in depth than Cykor_0001 so I’ll write this one up instead. Firstly I just downloaded the binary and ran it in my CGC VM. It seemed to be pretty straightforward: Ok. Generally for CGC challenges in my experience you need to exploit them so a quick bit of fuzzing to see if any of these obvious inputs result in a segfault is generally my first quick step. In this case none of these inputs crash at any length that I

## Concept

Reading time ~8 minutes /.entry-reading-time /.header-title-wrap Was pretty surprised to see CGC challenges on the SecuInside CTF this year so I got involved with these. Dusted off my CGC vagrant VM from Defcon earlier this year and went to town. This second challenge was a bit more in depth than Cykor_0001 so I’ll write this one up instead. Firstly I just downloaded the binary and ran it in my CGC VM. It seemed to be pretty straightforward: Ok. Generally for CGC challenges in my experience you need to exploit them so a quick bit of fuzzing to see if any of these obvious inputs result in a segfault is generally my first quick step. In this case none of these inputs crash at any length that I

## Objective

Reproduce the documented solution for SecuInside CTF 2016 - Cykor 00002 CGC Challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- July 10, 2016
- July 10, 2016 (command 2)
- July 10, 2016 (command 3)

## Tools

python, pwntools, file, ida, z3

## Phases

### analysis: July 10, 2016

Reading time ~8 minutes /.entry-reading-time /.header-title-wrap Was pretty surprised to see CGC challenges on the SecuInside CTF this year so I got involved with these. Dusted off my CGC vagrant VM from Defcon earlier this year and went to town. This second challenge was a bit more in depth than Cykor_0001 so I’ll write this one up instead. Firstly I just downloaded the binary and ran it in my CGC VM. It seemed to be pretty straightforward: Ok. Generally for CGC challenges in my experience you

```python
#!/usr/bin/python

bytelist = [x.strip() for x in open('bytes.txt','r').readlines()] 

lin = open('linear_eqs.py','w')
lin.write("#!/usr/bin/pythonnfrom z3 import *n")

for i in range(26):
lin.write("var_"+str(i)+" = Int('var_"+str(i)+"')n")

lin.write("solve(")

def replacelabel(bytenum):
firstbyte = 0x805F454
thisbyte = int(bytenum.split("_")[1],16)
intnum = thisbyte - firstbyte
return("var_" + str(intnum))

block = [] for line in bytelist:
if "=" in line:
block.append(replacelabel(line.split()[0]))
lin.write(' + '.join(block)+" == "+line.split()[2]+",")
block = [] elif "byte_" in line:
block.append(replacelabel(line))

lin.write(")")
lin.close()
```

**Expected:** vagrant@crs:~$ uname -a
Linux crs 3.13.11-ckt21-cgc #1 SMP Mon Feb 29 16:42:11 UTC 2016 i686 GNU/Linux
vagrant@crs:~$ file cykor_00002
cykor_00002: CGC 32-bit LSB executable, (CGC/Linux)
vagrant@crs:~$ ./cykor_00002
--------------
- Simple Echo System -
--------------
What is your name?
name: Example
Hi Example
: ABCDEF
ABCDEF
...
int __cdecl main(int argc, const char **argv, const char **envp)
{
char v3; // ST04_1@1
char v4; // ST04_1@1
char v5; // ST04_1@1
char v6; // ST04_1@3
char v7; // ST04_1@9
char v9; // [sp+4h] [bp-4B4h]@0
char v10; // [sp+4h] [bp-4B4h]@1
char v11; // [sp+4h] [bp-4B4h]@2
char name_buffer; // [sp+70h] [bp-448h]@1
char echo_buffer; // [sp+B0h] [bp-408h]@3
char v14; // [sp+B1h] [bp-407h]@4
int v15; // [sp+4B0h] [bp-8h]@1 

v15 = 0;
transmit("--------------n", v9);
transmit("- Simple Echo System -n", v3);
transmit("--------------n", v4);
transmit("What is your name?n", v5);
receive(&name_buffer);
if ( !strcmp(&name_buffer, "ADMIN", 5u) )
{
transmit("+ Gimme a key : ", v10);
get_input(&key_storage, 27u, 10);
if ( validate_key() )
{
transmit("Welcome Admin :)n", v11);
transmit(": ", v6);
get_input(&echo_buffer, 1000u, 10);
if ( echo_buffer == 'C' && v14 == 'K

### analysis: July 10, 2016 (command 2)

Reading time ~8 minutes /.entry-reading-time /.header-title-wrap Was pretty surprised to see CGC challenges on the SecuInside CTF this year so I got involved with these. Dusted off my CGC vagrant VM from Defcon earlier this year and went to town. This second challenge was a bit more in depth than Cykor_0001 so I’ll write this one up instead. Firstly I just downloaded the binary and ran it in my CGC VM. It seemed to be pretty straightforward: Ok. Generally for CGC challenges in my experience you

```python
#!/usr/bin/python
from z3 import *
var_0 = Int('var_0')
var_1 = Int('var_1')
var_2 = Int('var_2')
var_3 = Int('var_3')
var_4 = Int('var_4')
var_5 = Int('var_5')
var_6 = Int('var_6')
var_7 = Int('var_7')
var_8 = Int('var_8')
var_9 = Int('var_9')
var_10 = Int('var_10')
var_11 = Int('var_11')
var_12 = Int('var_12')
var_13 = Int('var_13')
var_14 = Int('var_14')
var_15 = Int('var_15')
var_16 = Int('var_16')
var_17 = Int('var_17')
var_18 = Int('var_18')
var_19 = Int('var_19')
var_20 = Int('var_20')
var_21 = Int('var_21')
var_22 = Int('var_22')
var_23 = Int('var_23')
var_24 = Int('var_24')
var_25 = Int('var_25')
solve(var_20 + var_3 + var_12 + var_21 + var_23 + var_7 + var_1 + var_6 + var_9 + var_17 + var_11 + var_18 + var_5 == 1068,var_10 + var_7 + var_9 + var_17 + var_18 + var_22 + var_2 + var_1 + var_13 + var_15 == 760,var_14 + var_1 + var_9 + var_16 + var_0 + var_13 + var_15 + var_11 + var_12 + var_20 + var_5 + var_22 + var_21 == 997,var_4 + var_8 + var_19 + var_21 + var_1 + var_6 + var_23 + var_13 + var_16 + var_12 == 782,var_19 + var_10 + var_18 + var_16 + var_13 + var_2 + var_7 + var_6 + var_20 + var_14 == 778,var_20 + var_19 + var_5 + var_9 + var_4 + var_14 + var_22 + var_21 + var_3 + var_24 + var_12 + var_23 + var_18 + var_13 == 1123,var_22 + var_8 + var_5 + var_13 + var_15 + var_11 + var_7 + var_10 + var_1 + var_18 + var_0 + var_14 + var_19 + var_2 + var_23 == 1180,var_5 + var_24 + var_11 + var_23 + var_19 + var_22 + var_0 + var_4 + var_3 + var_8 + var_13 + var_20 + var_18 + var_2 + var_9 + var_17 + var_7 + var_12 == 1498,var_18 + var_23 + var_14 + var_4 + var_24 + var_1 + var_0 + var_21 + var_5 + var_16 + var_7 + var_12 + var_15 + var_20 + var_3 == 1213,var_17 + var_21 + var_9 + var_10 + var_6 + var_14 + var_20 + var_1 + var_8 + var_24 == 779,var_0 + var_3 + var_19 + var_2 + var_23 + var_22 + var_15 + var_20 + var_4 == 742,var_15 + var_23 + var_19 + var_6 + var_17 + var_10 + var_8 + var_4 + var_5 + var_11 + var_1 + var_9 + var_14 + var_3 + var_20 == 1196,var_6 + var_1 + var_8 + var_13 + var_11 + var_24 + var_12 + var_21 + var_18 + var_23 + var_14 + var_15 + var_22 + var_17 == 1091,var_21 + var_17 + var_22 + var_0 + var_4 + var_1 + var_18 + var_19 + var_12 == 764,var_13 + var_16 + var_22 + var_1 + var_11 + var_24 + var_17 + var_14 + var_10 + var_4 + var_8 + var_7 + var_0 + var_18 + var_6 + var_21 + var_20 + var_9 == 1463,var_15 + var_8 + var_1 + var_11 + var_21 + var_19 == 465,var_16 + var_18 + var_11 + var_24 + var_4 + var_19 + var_12 + var_1 + var_6 + var_13 + var_0 + var_21 == 955,var_6 + var_7 + var_21 + var_18 + var_0 + var_9 + var_14 + var_17 == 654,var_1 + var_2 + var_16 + var_12 + var_23 + var_0 + var_10 + var_6 + var_20 + var_18 + var_22 + var_7 + var_15 == 1030,var_22 + var_23 + var_11 == 275,var_21 + var_3 + var_1 + var_20 + var_0 + var_8 + var_12 == 563,var_14 + var_5 + var_11 + var_18 + var_17 + var_24 == 509,var_19 + var_10 + var_12 + var_21 + var_16 + var_24 + var_14 == 556,var_1 + var_12 + var_21 + var_19 + var_18 + var_2 + var_3 + var_11 + var_15 + var_23 + var_22 + var_17 + var_24 + var_8 + var_5 + var_10 + var_20 + var_16 == 1464,var_14 + var_21 + var_7 + var_22 + var_20 + var_5 + var_16 + var_10 + var_11 == 758)
```

**Expected:** vagrant@crs:~$ uname -a
Linux crs 3.13.11-ckt21-cgc #1 SMP Mon Feb 29 16:42:11 UTC 2016 i686 GNU/Linux
vagrant@crs:~$ file cykor_00002
cykor_00002: CGC 32-bit LSB executable, (CGC/Linux)
vagrant@crs:~$ ./cykor_00002
--------------
- Simple Echo System -
--------------
What is your name?
name: Example
Hi Example
: ABCDEF
ABCDEF
...
int __cdecl main(int argc, const char **argv, const char **envp)
{
char v3; // ST04_1@1
char v4; // ST04_1@1
char v5; // ST04_1@1
char v6; // ST04_1@3
char v7; // ST04_1@9
char v9; // [sp+4h] [bp-4B4h]@0
char v10; // [sp+4h] [bp-4B4h]@1
char v11; // [sp+4h] [bp-4B4h]@2
char name_buffer; // [sp+70h] [bp-448h]@1
char echo_buffer; // [sp+B0h] [bp-408h]@3
char v14; // [sp+B1h] [bp-407h]@4
int v15; // [sp+4B0h] [bp-8h]@1 

v15 = 0;
transmit("--------------n", v9);
transmit("- Simple Echo System -n", v3);
transmit("--------------n", v4);
transmit("What is your name?n", v5);
receive(&name_buffer);
if ( !strcmp(&name_buffer, "ADMIN", 5u) )
{
transmit("+ Gimme a key : ", v10);
get_input(&key_storage, 27u, 10);
if ( validate_key() )
{
transmit("Welcome Admin :)n", v11);
transmit(": ", v6);
get_input(&echo_buffer, 1000u, 10);
if ( echo_buffer == 'C' && v14 == 'K

### analysis: July 10, 2016 (command 3)

Reading time ~8 minutes /.entry-reading-time /.header-title-wrap Was pretty surprised to see CGC challenges on the SecuInside CTF this year so I got involved with these. Dusted off my CGC vagrant VM from Defcon earlier this year and went to town. This second challenge was a bit more in depth than Cykor_0001 so I’ll write this one up instead. Firstly I just downloaded the binary and ran it in my CGC VM. It seemed to be pretty straightforward: Ok. Generally for CGC challenges in my experience you

```python
#!/usr/bin/python

from pwn import *

powfile = "pov.xml"
host, port = "cgc.cykor.kr", 34523
conn = remote(host,port)
print conn.recvline()
conn.sendline("XML")
powdata = open(powfile,'rb').read()
print conn.recvline()
conn.sendline(str(len(powdata)))
print conn.recvline()
conn.sendline(powdata)
conn.interactive()
```

**Expected:** vagrant@crs:~$ uname -a
Linux crs 3.13.11-ckt21-cgc #1 SMP Mon Feb 29 16:42:11 UTC 2016 i686 GNU/Linux
vagrant@crs:~$ file cykor_00002
cykor_00002: CGC 32-bit LSB executable, (CGC/Linux)
vagrant@crs:~$ ./cykor_00002
--------------
- Simple Echo System -
--------------
What is your name?
name: Example
Hi Example
: ABCDEF
ABCDEF
...
int __cdecl main(int argc, const char **argv, const char **envp)
{
char v3; // ST04_1@1
char v4; // ST04_1@1
char v5; // ST04_1@1
char v6; // ST04_1@3
char v7; // ST04_1@9
char v9; // [sp+4h] [bp-4B4h]@0
char v10; // [sp+4h] [bp-4B4h]@1
char v11; // [sp+4h] [bp-4B4h]@2
char name_buffer; // [sp+70h] [bp-448h]@1
char echo_buffer; // [sp+B0h] [bp-408h]@3
char v14; // [sp+B1h] [bp-407h]@4
int v15; // [sp+4B0h] [bp-8h]@1 

v15 = 0;
transmit("--------------n", v9);
transmit("- Simple Echo System -n", v3);
transmit("--------------n", v4);
transmit("What is your name?n", v5);
receive(&name_buffer);
if ( !strcmp(&name_buffer, "ADMIN", 5u) )
{
transmit("+ Gimme a key : ", v10);
get_input(&key_storage, 27u, 10);
if ( validate_key() )
{
transmit("Welcome Admin :)n", v11);
transmit(": ", v6);
get_input(&echo_buffer, 1000u, 10);
if ( echo_buffer == 'C' && v14 == 'K

## Source

- Repository: `url/ctf-rip-02b69ae1e3`
- Path: `https://ctf.rip/secuinside2016-cykor00002/`
- Commit: ``
- URL: https://ctf.rip/secuinside2016-cykor00002/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
