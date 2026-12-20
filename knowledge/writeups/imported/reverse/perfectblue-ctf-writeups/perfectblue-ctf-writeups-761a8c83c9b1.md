# Density

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62DB32A1ACFB6128`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/asis-ctf-2018-quals/density/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/density/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for Density.

## Concept

Reproduce the documented solution for Density and recover the flag.

## Objective

Reproduce the documented solution for Density and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, pwntools, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Keep it short and simple

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
x=open("pe","rb").read()
import binascii
f=binascii.hexlify(x)
re=bin(int(f,16))
re=re[re.index("000000010010001000010"):re.index("111110111110100000")+18]
y=open("pee","rb").read()
for i in range(len(x)):
    if x[i] in y:
        print ord(x[i])
z=open("scam","rb")
from pwn import *
import string,sys
f=binascii.hexlify(z.read())
print bin(int(f,16))
print bin(int(ord("A")-0x41))
print bin(int(ord("S")-0x41))
print re
poo1="000000010010001000010010111110111110011110110100110101011101111110011100111000001101011101111110011100000110101000001011000011111110011100000000010010001000010010111110011100110101000011011110111000111110011100111000000111111000101101111110011100100000110100011110111001111110011100011111110100101011111110011100100101101100111110011101111110111110100000"
#    000000010010001000010010111110111110011110110100110101011101111110011100111000001101011101111110011100000110101000001011000011111110011100000000010010001000010010111110011100110101000011011110111000111110011100111000000111111000101101111110011100100000110100011110111001111110011100011111110100101011111110011100100101101100111110011101111110111110100000
#    000000010010001000010010111110111110011110110100110101111110011100111000001101011101111110011100000110101000001011000011111110011100000000010010001000010010111110011100110101000011011110111000111110011100111000000111111000101101111110011100100000110100011110111001111110011100011111110100101011111110011100100101101100111110111110100000
poo="000000010010001000010010111110111110011110110100110101011101111110011100111000001101011101111110011100000110101000001011000011111110011100000000010010001000010010111110011100110101000011011110111000111110011100111000000111111000101101111110011100100000110100011110111001111110011100011111110100101011111110011100100101101100111110011101111110111110100000"
#    000000010010001000010010111110111110011110110100110101011101111110011100111000001101011101111110011100000110101000001011000011111110011100000000010010001000010010111110011100110101000011011110111000111110011100111000000111111000101101111110011100100000110100011110111001111110011100011111110100101011111110011100100101101100111110111110100000
print poo.index("101110")
fag="000000010010001000010010111110111110011110110100110101011101111110011100111000001101011101111110011100000110101000001011000011111110011100000000010010001000010010111110011100110101000011011110111000111110011100111000000111111000101101111110011100100000110100011110111001111110011100011111110100101011111110011100100101101100111110011101111110111110100000"
print fag==poo
for i in range(0,128):
    try:#<REDACTED_FLAG>
        #p=process("./b64pack <REDACTED_FLAG>",shell=True)#01111001111011010011010111
        flag="<REDACTED_FLAG>"
        p=process("./b64pack "+flag,shell=True)
        x=p.recvall()
        f=binascii.hexlify(x)
        re=bin(int(f,16))
        re=re[re.index("000000010010001000010"):re.index("111110111110100000")+18]
        print re[54:60],chr(i)
        print poo[54:60],chr(i)
        print re
        if re[54:60]=="110100":
            print chr(i)
            sys.exit()
    except:
        pass
print re==poo
print poo==poo1
print flag
print bin(int(f,16))
#from pwn import *

sys.exit()
rep={}
penis=string.lowercase+string.uppercase+"0123456789{_}"

'''
for i in range(69,256):
    p=process("./b64pack "+chr(i)*12+"SSSS",shell=True)
    f=p.recvall()
    print i
    if "Error" in f:
        print "dd"
    else:
        f=binascii.hexlify(f)
        f=bin(int(f,16))
        print f
        if  f[f.index("010010010010010010010010")-12:f.index("010010010010010010010010")]=="111000000111":
            sys.exit(0)
        #rep[f[f.index("010010010010")-12:f.index("010010010010")]]=penis[i]
'''

for i in range(64):
    p=process("./b64pack "+penis[i]*9+"SS",shell=True)
    f=p.recvall()
    if "Error" in f:
        sys.exit(0)
    else:
        f=binascii.hexlify(f)
        f=bin(int(f,16))
        print f[f.index("010010010010")-18:f.index("010010010010")-12]
        rep[f[f.index("010010010010")-18:f.index("010010010010")-12]]=penis[i]
rep["010010"]="S"
print rep["101011"]
0b1110111100101010111111010011001101111111010010110100011100000011101001001001001001011111010010110010011110010110100011111111011111001101011001000001010
gayy=""
while True:
    #111110011100
    #111110111110100000
    re=poo[:6]

    poo=poo[6:]
    gayy+=rep[re]
    print gayy
    if re=="111110":
        poo=poo[6:]
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/asis-ctf-2018-quals/density/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/density/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
