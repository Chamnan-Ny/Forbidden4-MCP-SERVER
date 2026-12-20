# Lunizz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49D2AD4342FFB3B9`
> Repository: xnomas/TryHackMe-Writeups
> Original path: Lunizz CTF/README.md
> Source: https://github.com/xnomas/TryHackMe-Writeups/blob/32b0e52657a746cd5ceeb229f0b1c4faa27e68b1/Lunizz%20CTF/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Lunizz CTF
**Difficulty:** 

## Description

Since I believe the answer to be really way too far down rockyou.txt do the following: sed -n '7288400,7288830p' /usr/share/wordlists/rockyou.txt > list.txt. This will make a 430-ish long wordlist. Now just to create the keygeneration script. For this you can just rewrite the original:

## Concept

Since I believe the answer to be really way too far down rockyou.txt do the following: sed -n '7288400,7288830p' /usr/share/wordlists/rockyou.txt > list.txt. This will make a 430-ish long wordlist. Now just to create the keygeneration script. For this you can just rewrite the original:

## Objective

Reproduce the documented solution for Lunizz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Keygen
- Keygen (command 2)

## Tools

nmap, gobuster, dirb, curl, netcat, python, strings, file, john, openssl

## Phases

### analysis: Keygen

Since I believe the answer to be really way too far down rockyou.txt do the following: sed -n '7288400,7288830p' /usr/share/wordlists/rockyou.txt > list.txt. This will make a 430-ish long wordlist. Now just to create the keygeneration script. For this you can just rewrite the original:

```python
#!/usr/bin/env python3

import bcrypt
import base64

wordlist = []

with open('list.txt','rt') as file:
    f = file.readlines()
    wordlist = [ x.strip() for x in f ]

salt = b'$2b$12$SVInH5XmuS3C7eQkmqa6UO'
passwd = b'$2b$12$SVInH5XmuS3C7eQkmqa6UOM6sDIuumJPrvuiTr.Lbz3GCcUqdf.z6'

for word in wordlist:
    password = word
    bpass = password.encode('utf-8')
    passed= str(base64.b64encode(bpass))

    hashAndSalt = bcrypt.hashpw(passed.encode(), salt)
    
    #print(hashAndSalt)
    
    if hashAndSalt == passwd:
        <REDACTED_SECRET>'found: {word}')
        break
```

### analysis: Keygen (command 2)

Since I believe the answer to be really way too far down rockyou.txt do the following: sed -n '7288400,7288830p' /usr/share/wordlists/rockyou.txt > list.txt. This will make a 430-ish long wordlist. Now just to create the keygeneration script. For this you can just rewrite the original:

```python
./key_gen.py 
found: ********
```

## Source

- Repository: `xnomas/TryHackMe-Writeups`
- Path: `Lunizz CTF/README.md`
- Commit: `32b0e52657a746cd5ceeb229f0b1c4faa27e68b1`
- URL: https://github.com/xnomas/TryHackMe-Writeups/blob/32b0e52657a746cd5ceeb229f0b1c4faa27e68b1/Lunizz%20CTF/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
