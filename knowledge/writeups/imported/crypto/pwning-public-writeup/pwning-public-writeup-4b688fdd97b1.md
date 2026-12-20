# Boxes of Ballots Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D18510822E203651`
> Repository: pwning/public-writeup
> Original path: hackthevote2016/crypto200-boxes-of-ballots/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackthevote2016/crypto200-boxes-of-ballots/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hackthevote 2016
**Difficulty:** 

## Description

In addition to this description, the Russian spy was also able to exfil a transmission snippet which when reconstructed looks like this: {"debug": true, "data": "BBBBBBBBBBBBBBBB", "op": "enc"} [+] Remote Debugging Enabled Traceback (most recent call last): File "./blocks.py", line 115, in dataReceived self.key = encData['key'] KeyError: 'key' [+] Remote Debugging Enabled {"Status": "ok", "data": "0134c8a2c19a4c9af41d8dd5f34916e0"} [+] Remote Debugging Enabled Traceback (most recent call last): File "./blocks.py", line 97, in encrypt_data enc = encrypt_cbc(self.key, self.iv, encData['data']) File "./blocks.py", line 61, in encrypt_cbc ctxt = xor_block(blocks[i],IV) File "./blocks.py", line 45, in xor_block first[i] = chr(ord(first[i]) ^ ord(second[i])) TypeError: ord() expected string of length 1, but int found [+] Remote Debugging Enabled Traceback (most recent call last): File "./block

## Concept

In addition to this description, the Russian spy was also able to exfil a transmission snippet which when reconstructed looks like this: {"debug": true, "data": "BBBBBBBBBBBBBBBB", "op": "enc"} [+] Remote Debugging Enabled Traceback (most recent call last): File "./blocks.py", line 115, in dataReceived self.key = encData['key'] KeyError: 'key' [+] Remote Debugging Enabled {"Status": "ok", "data": "0134c8a2c19a4c9af41d8dd5f34916e0"} [+] Remote Debugging Enabled Traceback (most recent call last): File "./blocks.py", line 97, in encrypt_data enc = encrypt_cbc(self.key, self.iv, encData['data']) File "./blocks.py", line 61, in encrypt_cbc ctxt = xor_block(blocks[i],IV) File "./blocks.py", line 45, in xor_block first[i] = chr(ord(first[i]) ^ ord(second[i])) TypeError: ord() expected string of length 1, but int found [+] Remote Debugging Enabled Traceback (most recent call last): File "./block

## Objective

Reproduce the documented solution for Boxes of Ballots Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** If we send this to the server, we get back a response that remote debugging enabled along with an error:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Now we know that the remote debugging mode allows to leak information about the program itself. If we add a field for the key of the appropriate length (16 bytes), the server responds with:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
## Gathering Information

Now that we have a basic idea of what the server expects from us, we can manipulate the program to crash at different points in the execution. Since the program gives us the error traceback, we can use this to reconstruct the program source.

For instance, if we give the data as a list with the same length as the key instead of a string, we learn that the data is being encrypted with CBC:

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** And if we make the list shorter, we get another error which leaks information about how the plaintext is padded.

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** After several more of these leaks, most of the source code is recovered:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** After reconstructing the source, it was still unclear what we were actually trying to discover. After toying with some requests for a litter longer, I realized that the if the debug field is removed, the encryption key is ignored *and* that the ciphertext is longer than it should be.

## Source

- Repository: `pwning/public-writeup`
- Path: `hackthevote2016/crypto200-boxes-of-ballots/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackthevote2016/crypto200-boxes-of-ballots/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
