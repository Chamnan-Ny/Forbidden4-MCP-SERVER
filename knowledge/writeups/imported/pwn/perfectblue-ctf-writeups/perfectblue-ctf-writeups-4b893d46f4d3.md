# crypto01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9BDA888DD715790`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/whitehat-grandprix-2018/crypto01.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/crypto01.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

ToPlayer - crypto01 writeup =========================== We are given the code for a chat bot and a chat client that communicate over a custom encrypted protocol. The functionality is very simple, the client sends messages from the user to the bot server and the bot server finds a response for the message from its records file. The bot server also has some special commands: "super" and "secret", that we will talk about later. At the beginning, the client asks for a user id and the user's secret key, and it generates a encryption key using the secret key and the current timestamp. Then it uses the encryption key to generate a stream cipher using A5/1 cryptosystem, and sends it to the server along with the timestamp used for the genration of the key. The server uses the key for the user id and generates its own timestamp to create another keystream for encrypting data sent back to the clien

## Concept

ToPlayer - crypto01 writeup =========================== We are given the code for a chat bot and a chat client that communicate over a custom encrypted protocol. The functionality is very simple, the client sends messages from the user to the bot server and the bot server finds a response for the message from its records file. The bot server also has some special commands: "super" and "secret", that we will talk about later. At the beginning, the client asks for a user id and the user's secret key, and it generates a encryption key using the secret key and the current timestamp. Then it uses the encryption key to generate a stream cipher using A5/1 cryptosystem, and sends it to the server along with the timestamp used for the genration of the key. The server uses the key for the user id and generates its own timestamp to create another keystream for encrypting data sent back to the clien

## Objective

Reproduce the documented solution for crypto01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

pwntools, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./chatclient {target_ip} 3425

one of secret key:

id: manh

key: 0x7f6949db22eeada0 Can you get the secret?

material.grandprix.whitehatvn.com/crypto01
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
} else if (sInput == "super") {
      superMode = true;
      if (!a51Comm.send(std::string("Enter supper mode!"))) {
        // some error occured
        std::cerr << "Some error occured at send\n";
        return (1);
      }
      l.log("Enter super mode");
      getSuperSecretKey(superSecretKey, argv[3]);
      a51Comm = A51Comm(superSecretKey, COMM_TIMEOUT, fd, fd);
    } else if (sInput == "secret") {
      if (!superMode) {
        if (!a51Comm.send(std::string("You have not entered super mode!"))) {
          // some error occured
          std::cerr << "Some error occured at send\n";
          return (1);
        }
        l.log("Have not entered super mode!");
      } else {
        std::string data = "Secret: ";
        data += getSecretData(argv[4]);
        if (!a51Comm.send(data)) {
          // some error occured
          std::cerr << "Some error occured at send\n";
          return (1);
        }
        l.log("Sent secret");
      }
    } else {
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
==============Set up communication===============
Your id: manh
Input your key: 0x7f6949db22eeada0
Your id is found. Enter encrypted mode!
super
sessionKey: 498181133
block1: 98da4a431d27c1a24cd4e817fece
timestamp: 1534857965
data-length: 18
partnerSessionKey: 498181133
block1: 98da4a431d27c1a24cd4e817fece
block1: f4c6c3e2a2dca6030c30579185c7
Enter supper mode!
secret
sessionKey: 498181133
block1: 98da4a431d27c1a24cd4e817fece
timestamp: 1534857966
data-length: 3
partnerSessionKey: 461928030
block1: be64e610e8e23bf8dbb4d9a47da4

Ȼ

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
a51Comm = A51Comm(superSecretKey, COMM_TIMEOUT, fd, fd);
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```py
from pwn import *

#proc = process(["chat-client/chatclient", "0.0.0.0", "1234"])
proc = process(["chat-client/chatclient", "{target_ip}", "3425"])

proc.sendline("manh")
proc.sendline("0x7f6949db22eeada0")
proc.recvuntil("encrypted mode!\n")

proc.sendline("super")
proc.recvuntil("finish-comms\n")

proc.sendline("How are you?")
proc.recvlines(4)
length = int(proc.recvline().strip().split()[1])
if length != 56:
    print("FAIL: Retry")
    exit()
proc.recvline()
my_key = ""
for i in range(4):
    my_key += proc.recvline().strip().split()[1]
recv = proc.recvline().strip()
recv_actl = xor(recv.decode('hex'), my_key.decode('hex'))
print recv.encode('hex')
known = "I'm a bot, I don't feel much of anything, how about you?"
key = xor(recv_actl, known)
for i in range(4):
    print key[14*i:14*(i+1)].encode('hex')

my_key = my_key.decode('hex')
proc.recvuntil("finish-comms\n")

proc.sendline(xor(xor('secret', my_key[0:6]), key[0:6]))
#proc.sendline("How are you?")
proc.recvuntil("partnerSessionKey: ")
proc.recvline()
fin = None
while True:
    fin = proc.recvline().strip()
    if not fin.startswith('block1'):
        break
print fin
fin = fin.decode('hex')

print xor(xor(fin, my_key), key)[:len(fin)]
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/whitehat-grandprix-2018/crypto01.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/crypto01.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
