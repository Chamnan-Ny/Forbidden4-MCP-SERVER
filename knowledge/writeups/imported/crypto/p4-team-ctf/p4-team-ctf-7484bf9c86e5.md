# authenticator (pwn, 2 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5375D97B25ABA70`
> Repository: p4-team/ctf
> Original path: 2018-11-8-defcamp-finals/authenticator/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-8-defcamp-finals/authenticator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 11 8 Defcamp Finals
**Difficulty:** 

## Description

Public 2018 11 8 defcamp finals write-up for authenticator (pwn, 2 solves).

## Concept

Public 2018 11 8 defcamp finals write-up for authenticator (pwn, 2 solves).

## Objective

Reproduce the documented solution for authenticator (pwn, 2 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int main()
{
	sha = boost_sha1(); //buffer of 16 bytes
	
	if (strcmp(user_input(),"HELLO")) return 0;
	
	bytes = read("/dev/urandom",16); //buffer of 16 bytes
	print_bytes_hex(bytes);
	bytes2 = read("/dev/urandom",16); //buffer of 16 bytes
	print_bytes_hex(bytes2);
	
	print_some_strange_data(); //idk what is this, it's not needed anyway :)
	
	if(crypto_function(bytes2, user_input(), 16, some_bytes) == bytes1)
	  print crypto_function(bytes2, flag, 16, some_bytes);
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** .data.rel.ro:000000000073F4F8                 dq offset _ZTIN8CryptoPP14CTR_ModePolicyE ; `typeinfo for'CryptoPP::CTR_ModePolicy
.data.rel.ro:000000000073F500 unk_73F500      db    0

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** .data.rel.ro:0000000000741BC8                 dq offset _ZTIN8CryptoPP8Rijndael4BaseE ; `typeinfo for'CryptoPP::Rijndael::Base
.data.rel.ro:0000000000741BD0 unk_741BD0      db    0                 ; DATA XREF: sub_406410+3CD↑o

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from pwn import *
from crypto_commons.symmetrical import aes
        
def aes_encode(input):
	global key
	global ctr
	AES = aes.AES()
	AES.init(key)
	w = AES.encrypt(ctr)
	w = xor(input, w)
	return w

def aes_decode(input):
	global key
	global ctr
	AES = aes.AES()
	AES.init(key)
	w = AES.encrypt(ctr)
	w = xor(input, w)
	return w	
	
key = "f70a0a0d0f00000d0b0a0a0d0f00000d" #wytestowac nowe kombinacje
ctr = "f3 e9 cf 98 bb 8d 94 58 43 61 21 f4 f8 e3 19 ad"
input = "a"*16

ctr = ctr.replace(" ","").decode("hex")
key = key.replace(" ","").decode("hex")
	
x = aes_encode(input)
print "encrypted user input: "+x.encode("hex")
print "the output from binary: 9bcefda8b86570db6d8330986472ac5e"
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** a@x:~/Desktop/Authenticator$ python test.py 
encrypted user input: 9bcefda8b86570db6d8330986472ac5e
the output from binary: 9bcefda8b86570db6d8330986472ac5e

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```text
from pwn import *
from crypto_commons.symmetrical import aes

def recvall(r):
    d = ""
    n = "a"
    
    while n:
        n = r.recv(timeout = 0.2)
        d += n
        
    return d 
	
def aes_decode_(key,input,ctr):
	print ctr
	ctr = hex(ctr)[2:]
	ctr = ctr.rjust(32,"0")
	ctr = ctr.decode("hex")
	
	AES = aes.AES()
	AES.init(key)
	
	w = AES.encrypt(ctr)
	w = xor(input, w)
	return w	

def split_string(string, split_string):
    return [string[i:i+split_string] for i in range(0, len(string), split_string)]

def aes_decode(key,input,ctr):
	ctr = ctr.encode("hex")
	ctr = int(ctr,16)
	input = split_string(input, 16)
	decrypted = ""
	for i in input:
		decrypted += aes_decode_(key, i, ctr)
		ctr += 1
	return decrypted

def try_key(key):
	r = remote("{target_ip}", 13031)
	r.sendline("HELLO")

	data = recvall(r)
	print data
	random1 = data.split("\n")[0]
	random2 = data.split("\n")[1]
	print "-----------"
	print random1
	print random2

	random1 = random1.replace(" ","").decode("hex")
	random2 = random2.replace(" ","").decode("hex")

	key = key.decode("hex")

	inp = aes_decode(key, random1, random2)
	print inp.encode("hex") 

	r.send("1"+inp+"\n")

	print "encrypted flag:"

	encrypted_flag = r.recv()
	print len(encrypted_flag)
	print encrypted_flag
	print "###"
	decrypted = aes_decode(key,encrypted_flag,random2)
	print decrypted
	if "DCTF" in decrypted:
		exit()
	r.close()

for brut_byte in range(0x00,0x100):
	gg = hex(brut_byte)[2:]
	gg=gg.rjust(2,"0")
	print gg
	try_key(gg+"0a0a0d0f00000d0b0a0a0d0f00000d")
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-11-8-defcamp-finals/authenticator/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-8-defcamp-finals/authenticator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
