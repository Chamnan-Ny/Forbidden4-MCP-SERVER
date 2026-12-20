# Trend Micro CTF 2018

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A14938938F28BB99`
> Repository: balsn/ctf_writeup
> Original path: 20180914-trendmicroctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180914-trendmicroctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** 20180914 Trendmicroctf
**Difficulty:** 

## Description

We are given a program oracle which reads our input. If our input matches the flag, it outputs True, otherwise, False. According to the hints from the description, (1) The program exits as fast as possible. (2) This is not a reverse challenge. So, let's take a look at the system calls it uses:

## Concept

We are given a program oracle which reads our input. If our input matches the flag, it outputs True, otherwise, False. According to the hints from the description, (1) The program exits as fast as possible. (2) This is not a reverse challenge. So, let's take a look at the system calls it uses:

## Objective

Reproduce the documented solution for Trend Micro CTF 2018 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 200
- 200 (command 2)
- 300
- 300 (command 2)

## Tools

python, strings, file, binwalk, strace, gmpy2, z3

## Phases

### analysis: 200

We are given a program oracle which reads our input. If our input matches the flag, it outputs True, otherwise, False. According to the hints from the description, (1) The program exits as fast as possible. (2) This is not a reverse challenge. So, let's take a look at the system calls it uses:

```bash
strace ./oracle <REDACTED_FLAG>
execve("./oracle", ["./oracle", "<REDACTED_FLAG>"], [/* 23 vars */]) = 0
brk(NULL)                               = 0x146d000
brk(0x146e1c0)                          = 0x146e1c0
arch_prctl(ARCH_SET_FS, 0x146d880)      = 0
uname({sysname="Linux", nodename="ubuntu-xenial", ...}) = 0
readlink("/proc/self/exe", "/home/vagrant/trend/analysis-200"..., 4096) = 39
brk(0x148f1c0)                          = 0x148f1c0
brk(0x1490000)                          = 0x1490000
access("/etc/ld.so.nohwcap", F_OK)      = -1 ENOENT (No such file or directory)
nanosleep({0, 15000000}, NULL)          = 0
nanosleep({0, 15000000}, NULL)          = 0
nanosleep({0, 15000000}, NULL)          = 0
nanosleep({0, 15000000}, NULL)          = 0
nanosleep({0, 15000000}, NULL)          = 0
nanosleep({0, 15000000}, NULL)          = 0
fstat(1, {st_mode=S_IFCHR|0620, st_rdev=makedev(136, 0), ...}) = 0
write(1, "False\n", 6False
)                  = 6
exit_group(0)                           = ?
+++ exited with 0 +++
```

**Expected:** outputs True, otherwise, False.

### analysis: 200 (command 2)

We are given a program oracle which reads our input. If our input matches the flag, it outputs True, otherwise, False. According to the hints from the description, (1) The program exits as fast as possible. (2) This is not a reverse challenge. So, let's take a look at the system calls it uses:

```python
import subprocess
import string

flag = '<REDACTED_FLAG>'
while True:
    for c in string.ascii_letters + string.digits + '{}_':
        batcmd = '/usr/bin/strace ./oracle "{}" 2>&1'.format(flag + c)
        result = subprocess.check_output(batcmd, shell=True)
        if result.count('nano') == len(flag) + 1:
            flag += c
            break
    print(flag)
```

**Expected:** outputs True, otherwise, False.

### analysis: 300

We are given three people's public keys and the messages for them respectively. For example, FLAG: <REDACTED_FLAG>

Documented artifact:
message for Alice:
18700320110367574655449823553009212724937318442101140581378358928204994827498139841897479168675123789374462637095265564472109735802305521045676412446455683615469865332270051569768255072111079626023422

Alice's public key (e,N):
( 65537 , 23795719145225386804055015945976331504878851440464956768596487167710701468817080174616923533397144140667518414516928416724767417895751634838329442802874972281385084714429143592029962130216053890866347 )

### analysis: 300 (command 2)

We are given three people's public keys and the messages for them respectively. For example, FLAG: <REDACTED_FLAG>

```python
from gmpy2 import *

...

g_ab = gcd(a_N, b_N)
g_bc = gcd(b_N, c_N)

def decrypt(msg, p, q, N):
    phi_n = (p-1)*(q-1)
    d = invert(65537, phi_n)
    msg = pow(msg, d, N)
    print(int2text(msg))

decrypt(a_msg, g_ab, a_N/g_ab, a_N)
decrypt(b_msg, g_ab, b_N/g_ab, b_N)
decrypt(c_msg, g_bc, c_N/g_bc, c_N)
```

### analysis: 400 ACME Protocol

We are given a protocol and some reference implementation in Python. The author of this challenge is so kind. Even a protocol spec is given! so let's take a closer look at the protocol to find the vulnerability. First, our objective is obvious: run getflag as admin Okay, the next problem is how to generate a valid IdentityFromTicket, which is a JSON string encrypted by KS (server key)? What we want to do is to send Encrypt({"user":"admin","groups":["admin"]} | timestamp). Note that in this chall

Documented artifact:
4.6 COMMAND (Message Type 0x06)

Message Format: Client -> Server: 0x06 | Ticket | Command

Explanation: Client requests execution of the command specified by the string Command. Ticket must be a valid, current ticket received via a LOGON_SUCCESS message.

Processing: The server executes the following algorithm upon receipt:

Set D = Decrypt(Base64Decode(Ticket), KS)
Scan D sequentially as follows:
Set IdentityFromTicket = JSON string (UTF-8, null-terminated)
Set Timestamp = 8 bytes
If Timestamp is too old (> 1 hour):
	Respond with message AUTHX_FAILURE
	End
Set U to the string IdentityFromTicket.user
Iterate over IdentityFromTicket.groups, collecting the results into an array of strings, G
Set Identity = object expressing U and G
If Command = “whoami”:
	Set Result = JSON string: { user: Identity.U, groups: [ G1, G2, ... ] }
		where G1, G2, ... are the elements of Identity.G
Else If Command = “getflag”:
	If G contains the string “admin”:
		Set Result = CTF flag

**Expected:** block 0: 8-byte nonce + 8-byte garbage
block 1,2,3: 16 * 3 bytes JSON string
block 4: 8-byte timestamp + 8-byte PKCS#7 padding

### analysis: 400 ACME Protocol (command 2)

We are given a protocol and some reference implementation in Python. The author of this challenge is so kind. Even a protocol spec is given! so let's take a closer look at the protocol to find the vulnerability. First, our objective is obvious: run getflag as admin Okay, the next problem is how to generate a valid IdentityFromTicket, which is a JSON string encrypted by KS (server key)? What we want to do is to send Encrypt({"user":"admin","groups":["admin"]} | timestamp). Note that in this chall

Documented artifact:
4.1 LOGON_REQUEST (Message Type 0x01)

Message format: Client -> Server: 0x01 | U

Explanation: The client sends this message to the server to initiate authentication with username U.

Processing: The server executes the following algorithm upon receipt:

Set Nonce = 8-byte random nonce
Set Timestamp = current timestamp
Set ChallengeCookie = Base64Encode(Encrypt(Nonce | U | Timestamp, KS))
Respond with message LOGON_CHALLENGE(Nonce, ChallengeCookie)

**Expected:** block 0: 8-byte nonce + 8-byte garbage
block 1,2,3: 16 * 3 bytes JSON string
block 4: 8-byte timestamp + 8-byte PKCS#7 padding

### analysis: 400 ACME Protocol (command 3)

We are given a protocol and some reference implementation in Python. The author of this challenge is so kind. Even a protocol spec is given! so let's take a closer look at the protocol to find the vulnerability. First, our objective is obvious: run getflag as admin Okay, the next problem is how to generate a valid IdentityFromTicket, which is a JSON string encrypted by KS (server key)? What we want to do is to send Encrypt({"user":"admin","groups":["admin"]} | timestamp). Note that in this chall

```python
#!/usr/bin/env python3
import socket
import time
import numpy as np
import json
import base64

def send(s):
    sock.send(s)
    print(f'[] {repr(s)}')
    return s

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("localhost", 9999))

payload = '{"user":"admin","groups":["admin", "aaaaaaaaa"]}'
assert len(payload) == 16 * 3
send(b'\x01garbage!' + payload.encode() + b'\x00')
# 0x02 | 8 byte Nonce | ChallengeCookie (null byte terminated)
enc = base64.b64decode(recv()[1+8:-1])
# enc: 6 blocks: iv | (8 byte Nonce | 8 byte garbage!) | 48 bytes payload | Timestamp
assert len(enc) == 16 * 6

#0x06 | Ticket | Command
send(b'\x06' + base64.b64encode(enc[16:]) + b'\x00' + b'getflag\x00')
print(recv())
# <REDACTED_FLAG>
sock.close()
```

**Expected:** block 0: 8-byte nonce + 8-byte garbage
block 1,2,3: 16 * 3 bytes JSON string
block 4: 8-byte timestamp + 8-byte PKCS#7 padding

### analysis: 100 (sces60107)

1. Use PyInstaller Extractor v1.9 and uncompyle2 2. Now we have this source code import struct, os, time, threading, urllib, requests, ctypes, base64 from Cryptodome.Random import random from Cryptodome.Cipher import AES, ARC4 from Cryptodome.Hash import SHA infile = 'EncryptMe1234.txt' encfile = 'EncryptMe1234.txt.CRYPTED' keyfile = 'keyfile' sz = 1024 bs = 16 passw = 'secretpassword' URL = 'http://{target_ip}' rkey = 'secretkey' key = os.urandom(bs) iv = os.urandom(bs) def callbk(): global

Documented artifact:
3. Extract information from filecrypt.pcap and decrypt the message then get this string `id=d1&key=2f87011fadc6c2f7376117867621b606&iv=95bc0ed56ab0e730b64cce91c9fe9390`
4. But these are not the original key and the original iv. Take a look of this part of code, then you can recover the original key and the original iv

**Expected:** And you would get the output in about 15 seconds on Intel 8650U.
...
We could find a regular pattern of the results, it repeats every three rounds. Though we do not know the actual number of rounds of encryption, but there are only three possiblities to try. Here is our script for decryption:

### analysis: 100 (sces60107) (command 2)

1. Use PyInstaller Extractor v1.9 and uncompyle2 2. Now we have this source code import struct, os, time, threading, urllib, requests, ctypes, base64 from Cryptodome.Random import random from Cryptodome.Cipher import AES, ARC4 from Cryptodome.Hash import SHA infile = 'EncryptMe1234.txt' encfile = 'EncryptMe1234.txt.CRYPTED' keyfile = 'keyfile' sz = 1024 bs = 16 passw = 'secretpassword' URL = 'http://{target_ip}' rkey = 'secretkey' key = os.urandom(bs) iv = os.urandom(bs) def callbk(): global

Documented artifact:
5. The original key = `"ce66e0fe4c272316d680f66797c057e7".decode("hex")`
6. The original iv = `"745def348b5106d157ad2f70281f7271".decode("hex")`
7. Now you know how to retrieve the flag `<REDACTED_FLAG>`

### 300 
The PE file has been `MEW` packed, we can using ollydbg to unpack it. And it also has anti debugger detection, but we can easily using static analysis to find the flag.

### 400
#### part 2
Using state compression to boost the speed of searching.

**Expected:** And you would get the output in about 15 seconds on Intel 8650U.
...
We could find a regular pattern of the results, it repeats every three rounds. Though we do not know the actual number of rounds of encryption, but there are only three possiblities to try. Here is our script for decryption:

### analysis: 100 (sces60107) (command 3)

1. Use PyInstaller Extractor v1.9 and uncompyle2 2. Now we have this source code import struct, os, time, threading, urllib, requests, ctypes, base64 from Cryptodome.Random import random from Cryptodome.Cipher import AES, ARC4 from Cryptodome.Hash import SHA infile = 'EncryptMe1234.txt' encfile = 'EncryptMe1234.txt.CRYPTED' keyfile = 'keyfile' sz = 1024 bs = 16 passw = 'secretpassword' URL = 'http://{target_ip}' rkey = 'secretkey' key = os.urandom(bs) iv = os.urandom(bs) def callbk(): global

Documented artifact:
Send the instructions into the problem program.
And you would get the flag:`<REDACTED_FLAG>`
By the way, there are 1348396 solutions of this problem.
## Forensics-Crypto1

### 400
We are given a pair of plaintext and ciphertext, also, an encrypted secret text. In this challenge, Feistel cipher is used in encryption. The round function is choosen to be `xor`, while the number of rounds of encryption is unknown. Our goal is to decrypt the secret text.

Let's first write down the results after every round of encryption. Let `L`, `R` be the first and last half of the plaintext, we simply ignore the difference of the keys and denote the xor sum of them as `K`. (But remember that they are not actually the same.) Note that the operation `+` means `xor`.

**Expected:** And you would get the output in about 15 seconds on Intel 8650U.
...
We could find a regular pattern of the results, it repeats every three rounds. Though we do not know the actual number of rounds of encryption, but there are only three possiblities to try. Here is our script for decryption:

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20180914-trendmicroctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180914-trendmicroctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
