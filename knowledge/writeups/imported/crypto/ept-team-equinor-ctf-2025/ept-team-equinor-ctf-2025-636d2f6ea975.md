# Post Quantum Resistant Crypto for Enterprises

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDB5887009DC1239`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/crypto/Post Quantum Resistant Crypto for Enterprises/RumbleInTheJungle/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/Post%20Quantum%20Resistant%20Crypto%20for%20Enterprises/RumbleInTheJungle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Author: zledge Enterprises are worried about the advent of quantum computers breaking their cryptographic systems. As a result, they are exploring post-quantum cryptographic algorithms to secure their data against harvest-now-decrypt-later threats. You are hired as a cryptography consultant to verify the strength of the current implementation of the post-quantum crypto that they have rolled in fare for losing data to quatum crooks. The crypto is so strong that is should be resistant to any crypto analysis even when the full encryption code is known. As a reward, a flag has been encrypted. Using a quantum computer with sufficient qubits is not regarding a cheating in this challenge, but it should not give you any advantage either since the crypto is post-quantum safe.

## Concept

Author: zledge Enterprises are worried about the advent of quantum computers breaking their cryptographic systems. As a result, they are exploring post-quantum cryptographic algorithms to secure their data against harvest-now-decrypt-later threats. You are hired as a cryptography consultant to verify the strength of the current implementation of the post-quantum crypto that they have rolled in fare for losing data to quatum crooks. The crypto is so strong that is should be resistant to any crypto analysis even when the full encryption code is known. As a reward, a flag has been encrypted. Using a quantum computer with sufficient qubits is not regarding a cheating in this challenge, but it should not give you any advantage either since the crypto is post-quantum safe.

## Objective

Reproduce the documented solution for Post Quantum Resistant Crypto for Enterprises and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)

## Tools

cyberchef

## Phases

### analysis: Writeup

The challenge provides encryptor.py and cipher.txt. From the encrypt function in encryptor.py we get a pretty clear picture of how this super strong crypto works: Treating this caliber of post quantum resistant crypto with the respect it deserves, the only real choice is solving it manually in CyberChef. I use the "ROT47 Brute Force" operation to find the ROT47 shift amount that most resembles a base64 string, then replace the "ROT47 Brute Force" with a regular "ROT47" operation with that amount

```py
def encrypt(plaintext, key):
    """
    Encrypt plaintext using the key with ROT47 and base64 encoding.
    For each character in the key, apply ROT47 to the entire text, then base64 encode.
    """
    if not key:
        raise ValueError("Key cannot be empty")
    
    # Start with the plaintext
    ciphertext = plaintext
    
    # For each character in the key
    for key_char in key:
        # Apply ROT to the entire current ciphertext
        ciphertext = rot_string(ciphertext, shift=int(ord(key_char)))
        
        # Base64 encode the result
        encoded_bytes = base64.b64encode(ciphertext.encode('ascii'))
        ciphertext = encoded_bytes.decode('ascii')
    
    return ciphertext
```

### analysis: Writeup (command 2)

The challenge provides encryptor.py and cipher.txt. From the encrypt function in encryptor.py we get a pretty clear picture of how this super strong crypto works: Treating this caliber of post quantum resistant crypto with the respect it deserves, the only real choice is solving it manually in CyberChef. I use the "ROT47 Brute Force" operation to find the ROT47 shift amount that most resembles a base64 string, then replace the "ROT47 Brute Force" with a regular "ROT47" operation with that amount

Documented artifact:
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(74)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(20)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(74)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(83)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(66)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(11)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(9)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(22)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(67)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(37)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(78)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(29)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(46)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(20)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(46)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(8)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(68)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(6)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(76)
From_Base64('A-Za-z0-9+/=',true,false)
ROT47(37)

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/crypto/Post Quantum Resistant Crypto for Enterprises/RumbleInTheJungle/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/Post%20Quantum%20Resistant%20Crypto%20for%20Enterprises/RumbleInTheJungle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
