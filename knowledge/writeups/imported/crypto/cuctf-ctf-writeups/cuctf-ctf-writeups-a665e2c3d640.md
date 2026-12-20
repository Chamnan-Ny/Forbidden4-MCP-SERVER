# Very Serious Cryptography

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C73F6688C31C00FE`
> Repository: CUCTF/ctf-writeups
> Original path: kalmarctf-2025/crypto/very-serious-cryptography/Readme.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/kalmarctf-2025/crypto/very-serious-cryptography/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Kalmarctf 2025
**Difficulty:** 

## Description

Challenge Description As CTF becomes more mainstream, a troubling new trend is emerging of player fanclubs becoming so large that top players and challenge authors are having their lives disrupted from the sheer volume of valentines gifts they are receiving! With some instances of the extreme valentines pressure even leading to the last minute postponement of major CTFs!?! As such, we have decided to expand our traditional CTF valentines cards service, to provide a utility for efficiently generating meaningful, romantic gifts. We hope this will enable busy CTF players to be all set for the upcoming white day, and the huge number of return gifts they will inevitably have to send back, ensuring that no more CTF's will have to be postponed this year! Note: Our infra team was worried that the sheer number of gifts required could take down our servers. But luckily i stumbled upon a solution t

## Concept

Challenge Description As CTF becomes more mainstream, a troubling new trend is emerging of player fanclubs becoming so large that top players and challenge authors are having their lives disrupted from the sheer volume of valentines gifts they are receiving! With some instances of the extreme valentines pressure even leading to the last minute postponement of major CTFs!?! As such, we have decided to expand our traditional CTF valentines cards service, to provide a utility for efficiently generating meaningful, romantic gifts. We hope this will enable busy CTF players to be all set for the upcoming white day, and the huge number of return gifts they will inevitably have to send back, ensuring that no more CTF's will have to be postponed this year! Note: Our infra team was worried that the sheer number of gifts required could take down our servers. But luckily i stumbled upon a solution t

## Objective

Reproduce the documented solution for Very Serious Cryptography and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Context (command 2)
- Context (command 3)

## Tools

python, file

## Phases

### analysis: Context

The Very Serious Cryptography challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the encryption script (chall.py), for analysis. The chall.py script implements a AES in CBC decrypt mode to encrypt messages and send them to the client. When a client connects to the server, it generates a random AES key.It then asks the user for an input, and combines that input, some filler text, and the flag into a single string with: romantic_message = f'Dear {r

Documented artifact:
## Vulnerability

There are two critical issues with this implementaion, each of which would individually make this implementation exploitable. They are the use of a set nonce, and using decrypt mode to encrypt message. The wrongful use of decrypt mode is substantially simpler to exploit, so that is what we will focus on here.

This is how AES CBC encryption normally works. The plaintext is divided into blocks. For the first block it is XORed with the IV, and then encrypted. For the subsequent blocks, they are XORed with the previous (encrypted) ciphertext block. 

This process is secure, since even if we know the ciphertext block, we cannot get any information about the plaintext block. This is because the block cipher encryption process with an unknown key is fundamentally unpredictable. Thus, with a random nonce, we cannot control what the plaintext is XORed with before it passes through, so the plaintext block will be purturbed in an unpredictable and differe

**Expected:** The script then creates a new instance of the AES algorithem with the key, CBC (Cipher Block Chaining) mode, and the iv 'preprocessedlove'. 

Finally it runs the message through the AES instance, but in decrypt mode instead of encrypt mode, and sends the result to the client.
...
For every byte in the flag, starting at 0, we iterate through the printable ascii characters as a guess for the flag byte. For each guess, we craft a payload to check if that guess is correct.

That payload is crafted as follows
...
Going step by step, we are crafting a payload to be decrypted, but first it will be inserted into a larger string. That larger string is of the form
...
When the actual flag is encrypted, it will be of the form.
...
Thus, by checking if the encryptions of the two blocks are equal, we can check if our guess is correct.
...
Execute solution script against local target in container. You must modify the pwn target by uncommenting the marked line

### analysis: Context (command 2)

The Very Serious Cryptography challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the encryption script (chall.py), for analysis. The chall.py script implements a AES in CBC decrypt mode to encrypt messages and send them to the client. When a client connects to the server, it generates a random AES key.It then asks the user for an input, and combines that input, some filler text, and the flag into a single string with: romantic_message = f'Dear {r

Documented artifact:
We are trying to guess x, the flag, and we know y and z. Thus, if we can control some part of the encrypted text to make a guess at x, we can check if that guess is correct by checking if the output of the AES decryption is equal to the output of the AES decryption that contains the real flag.

This process is made even simpler by the fact that we can control the length of an early part of the plaintext. We can use that to block align the flag as we need to, and only guess 1 byte of it at a time.
## Exploitation

**Exploit overview**: The exploid involves guessing the flag byte by byte. The exploit uses the fact that the AES decryption algorithm is deterministic, and we can control parts of the plaintext to make guesses about what the flag is, then check them against the actual flag.

**Exploit mitigation considerations**:
* A set IV should not be used for AES encryption. The IV should be random and unique for each encryption operation to ensure security. This wo

**Expected:** The script then creates a new instance of the AES algorithem with the key, CBC (Cipher Block Chaining) mode, and the iv 'preprocessedlove'. 

Finally it runs the message through the AES instance, but in decrypt mode instead of encrypt mode, and sends the result to the client.
...
For every byte in the flag, starting at 0, we iterate through the printable ascii characters as a guess for the flag byte. For each guess, we craft a payload to check if that guess is correct.

That payload is crafted as follows
...
Going step by step, we are crafting a payload to be decrypted, but first it will be inserted into a larger string. That larger string is of the form
...
When the actual flag is encrypted, it will be of the form.
...
Thus, by checking if the encryptions of the two blocks are equal, we can check if our guess is correct.
...
Execute solution script against local target in container. You must modify the pwn target by uncommenting the marked line

### analysis: Context (command 3)

The Very Serious Cryptography challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the encryption script (chall.py), for analysis. The chall.py script implements a AES in CBC decrypt mode to encrypt messages and send them to the client. When a client connects to the server, it generates a random AES key.It then asks the user for an input, and combines that input, some filler text, and the flag into a single string with: romantic_message = f'Dear {r

Documented artifact:
The first thing we do is block align the rest of the name, by adding padding to the start of the name.

We then find the first 15 bytes of the block that our guess will go on. This is the block we must exactly replacate to check our guess.

We then find the 16 bytes that came before the block we are guessing. This is not strictly nessary, but it makes the code cleaner. If we fix this block as well as the block we are guessing, we only have to check for equality between the target blocks, istead of doing XOR operations, since both will be XORed with the same thing.

We combine all of those into a guess, and finally add some more padding to ensure that the byte of the flag we are trying to guess is the last byte in the flag.

So by crafting this payload, we are causing the encryption of something of this form:

**Expected:** The script then creates a new instance of the AES algorithem with the key, CBC (Cipher Block Chaining) mode, and the iv 'preprocessedlove'. 

Finally it runs the message through the AES instance, but in decrypt mode instead of encrypt mode, and sends the result to the client.
...
For every byte in the flag, starting at 0, we iterate through the printable ascii characters as a guess for the flag byte. For each guess, we craft a payload to check if that guess is correct.

That payload is crafted as follows
...
Going step by step, we are crafting a payload to be decrypted, but first it will be inserted into a larger string. That larger string is of the form
...
When the actual flag is encrypted, it will be of the form.
...
Thus, by checking if the encryptions of the two blocks are equal, we can check if our guess is correct.
...
Execute solution script against local target in container. You must modify the pwn target by uncommenting the marked line

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `kalmarctf-2025/crypto/very-serious-cryptography/Readme.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/kalmarctf-2025/crypto/very-serious-cryptography/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
