# Google CTF Quals 2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D82431F35BEDACD6`
> Repository: balsn/ctf_writeup
> Original path: 20190622-googlectfquals/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190622-googlectfquals/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 20190622 Googlectfquals
**Difficulty:** 

## Description

We got a webpage in this challenge, and the only interesting thing is a java script file src/metrics.js We can tell that it uses some obfuscation techniques. But we can use function b to decode the encoded string. In the end of src/metrics.js, you can find out the following code. var s = b('0x16', '%RuL'); var t = documentb('0x17', 'jAUm')); t[b('0x19', 'F#*Z')] = function() { try { var u = stegb('0x1a', 'OfTH'); } catch (v) {} if (Number(/\x61\x6e\x64\x72\x6f\x69\x64/i b('0x1b', 'JQ&l')]))) { s[s]s(); } }; T.e0 = function(a, b) { var c, d, e; return a = String(a), b = String(b), 0 == a.length ? '' : (c = T.f0(a.u0()), d = T.f0(b.u0().slice(0, 16)), c.length, c = T.e1(c, d), e = T.longsToStr

## Concept

We got a webpage in this challenge, and the only interesting thing is a java script file src/metrics.js We can tell that it uses some obfuscation techniques. But we can use function b to decode the encoded string. In the end of src/metrics.js, you can find out the following code. var s = b('0x16', '%RuL'); var t = documentb('0x17', 'jAUm')); t[b('0x19', 'F#*Z')] = function() { try { var u = stegb('0x1a', 'OfTH'); } catch (v) {} if (Number(/\x61\x6e\x64\x72\x6f\x69\x64/i b('0x1b', 'JQ&l')]))) { s[s]s(); } }; T.e0 = function(a, b) { var c, d, e; return a = String(a), b = String(b), 0 == a.length ? '' : (c = T.f0(a.u0()), d = T.f0(b.u0().slice(0, 16)), c.length, c = T.e1(c, d), e = T.longsToStr

## Objective

Reproduce the documented solution for Google CTF Quals 2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First stage
- First stage (command 2)
- First stage (command 3)

## Tools

netcat, python, pwntools, strings, file, openssl, jadx, z3

## Phases

### analysis: First stage

We got a webpage in this challenge, and the only interesting thing is a java script file src/metrics.js We can tell that it uses some obfuscation techniques. But we can use function b to decode the encoded string. In the end of src/metrics.js, you can find out the following code. var s = b('0x16', '%RuL'); var t = documentb('0x17', 'jAUm')); t[b('0x19', 'F#*Z')] = function() { try { var u = stegb('0x1a', 'OfTH'); } catch (v) {} if (Number(/\x61\x6e\x64\x72\x6f\x69\x64/i b('0x1b', 'JQ&l')]))) { s

Documented artifact:
* It use regex to match the string 'android' in useragent. So the first stage needs you to modify your useragent
#### Second stage 

* Then we have another js file `src/uHsdvEHFDwljZFhPyKxp.js`

**Expected:** return a = String(a), b = String(b), 0 == a.

### analysis: First stage (command 2)

We got a webpage in this challenge, and the only interesting thing is a java script file src/metrics.js We can tell that it uses some obfuscation techniques. But we can use function b to decode the encoded string. In the end of src/metrics.js, you can find out the following code. var s = b('0x16', '%RuL'); var t = documentb('0x17', 'jAUm')); t[b('0x19', 'F#*Z')] = function() { try { var u = stegb('0x1a', 'OfTH'); } catch (v) {} if (Number(/\x61\x6e\x64\x72\x6f\x69\x64/i b('0x1b', 'JQ&l')]))) { s

Documented artifact:
* After some investigations, I found out that T.d0() is actually doing XXTEA decryption. And it took dJw() as key.
* dJw() will take your browser information and generate a string like `ANDRO00000ZH0000011MOZILLA010`. But XXTEA only took first 16 bytes, so only the first 16 bytes matter.
* Just bruteforce all the possible combinations. We can find out the key is `LINUX10000FR1000`

#### Third stage

* Still, we got a js file `src/npoTHyBXnpZWgLorNrYc.js`.
* It use the similar trick in first script to encode strings.
* You just decode all the strings in the script then you can find out the last js file `src/WFmJWvYBQmZnedwpdQBU.js`
* In that script you can get the flag `<REDACTED_FLAG>` 

### Flaggy Bird

Use jadx to decompile the java code.
The program would read "level%d.bin".
"level%d.bin" is a gziped game map, move the flag button next to the player.
But there is no flag...
Check the code and discover that need to put EGG in EGG_HOLDER.
And there is a lib name

**Expected:** return a = String(a), b = String(b), 0 == a.

### analysis: First stage (command 3)

We got a webpage in this challenge, and the only interesting thing is a java script file src/metrics.js We can tell that it uses some obfuscation techniques. But we can use function b to decode the encoded string. In the end of src/metrics.js, you can find out the following code. var s = b('0x16', '%RuL'); var t = documentb('0x17', 'jAUm')); t[b('0x19', 'F#*Z')] = function() { try { var u = stegb('0x1a', 'OfTH'); } catch (v) {} if (Number(/\x61\x6e\x64\x72\x6f\x69\x64/i b('0x1b', 'JQ&l')]))) { s

Documented artifact:
And will find this input can pass `M` and `C`
`0x09,0x08,0x07,0x02,0x0b,0x0f,0x0d,0x0a,0x06,0x05,0x0e,0x04,0x03,0x00,0x0c,0x01`

And the java code says, there only 15 EGG_HOLDER can hold EGG.
So brute force 2^15 possible of input which would satisfy the sha256.
`sha-256: 2e325c91c91478b35c2e0cb65b7851c6fa98855a77c3bfd3f00840bc99ace26b`

Input the final array into the game, and get the flag.

flag: `<REDACTED_FLAG>`

### Dialtone
Read the full writeup [here](https://sasdf.cf/ctf/writeup/2019/google/rev/dial/).

#### TL;DR
1. Reverse the executable
2. Extract the sequence from switch case.
3. Convert to value using a DTMF keypad table.

## Misc

### Doomed to Repeat It

Look the source code `random.go`, and there only 131072 possible game.
Just write a program to get all of the game.

**Expected:** return a = String(a), b = String(b), 0 == a.

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190622-googlectfquals/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190622-googlectfquals/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
