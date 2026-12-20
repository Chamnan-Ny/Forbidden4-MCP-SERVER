# 31C3 CTF 2014: hwaes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F07A12AE9140B033`
> Repository: ctfs/write-ups-2014
> Original path: 31c3-ctf-2014/crypto/hwaes/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/31c3-ctf-2014/crypto/hwaes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 31 C 3 CTF 2014
**Difficulty:** 

## Description

If you examine the script you see that we have several functions: setkey getkey encrypt flag So we can give a key and encrypt a string with that key. But if we encrypt the flag, the code uses a random key to encrypt it but the program doesn't seem to change the key after it encrypted the flag. So maybe we can use getkey and decrypt the flag? But that doesn't work. After some testing with setkey, encrypt and getkey we notice that after an encryption our key changed. However it was still encrypted with the key we set and subsequent encryption are also encrypted with the key we set. So what key do we get if we use getkey? The answer can be found by examining the encryption cipher very closely.

## Concept

If you examine the script you see that we have several functions: setkey getkey encrypt flag So we can give a key and encrypt a string with that key. But if we encrypt the flag, the code uses a random key to encrypt it but the program doesn't seem to change the key after it encrypted the flag. So maybe we can use getkey and decrypt the flag? But that doesn't work. After some testing with setkey, encrypt and getkey we notice that after an encryption our key changed. However it was still encrypted with the key we set and subsequent encryption are also encrypted with the key we set. So what key do we get if we use getkey? The answer can be found by examining the encryption cipher very closely.

## Objective

Reproduce the documented solution for 31C3 CTF 2014: hwaes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Inverse key expansion
- Inverse key expansion (command 2)
- Inverse key expansion (command 3)

## Tools

netcat, python, file

## Phases

### analysis: Inverse key expansion

This step requires some logic thinking but is mostly straightforward. You can find lots of information on the expanded key algorithm and you can write the code yourself or just find the code online but you don't really need this. You only need to inverse the expansion algorithm. However for completeness I added the expansion algorithm in python below. To inverse this I started with the last part and unmixed bytes from the previous subkey. This results in the following code: Note that I only unmi

```python
# 4-byte temporary variable for key expansion
  word = exkey[-4:]
  # Each expansion cycle uses 'i' once for Rcon table lookup
  for i in xrange(1, 11):

    #### key schedule core:
    # left-rotate by 1 byte
    word = word[1:4] + word[0:1]
    # apply S-box to all bytes
    for j in xrange(4):
      word[j] = aes_sbox[word[j]]
    # apply the Rcon table to the leftmost byte
    word[0] = word[0] ^ aes_Rcon[i]
    #### end key schedule core

    for z in xrange(4):
      for j in xrange(4):
        # mix in bytes from the last subkey
        word[j] ^= exkey[-self.key_size + j]
      exkey.extend(word)
```

### analysis: Inverse key expansion (command 2)

This step requires some logic thinking but is mostly straightforward. You can find lots of information on the expanded key algorithm and you can write the code yourself or just find the code online but you don't really need this. You only need to inverse the expansion algorithm. However for completeness I added the expansion algorithm in python below. To inverse this I started with the last part and unmixed bytes from the previous subkey. This results in the following code: Note that I only unmi

```python
for z in xrange(3):
  for j in xrange(4):
    # unmix the bytes from the last subkey
    word[j] ^= invexkey[j - (z+2)*4]
  temp[:0] = word
  word = invexkey[-(z+2)*4:-(z+1)*4]
```

### analysis: Inverse key expansion (command 3)

This step requires some logic thinking but is mostly straightforward. You can find lots of information on the expanded key algorithm and you can write the code yourself or just find the code online but you don't really need this. You only need to inverse the expansion algorithm. However for completeness I added the expansion algorithm in python below. To inverse this I started with the last part and unmixed bytes from the previous subkey. This results in the following code: Note that I only unmi

```python
word = temp[-4:]
#### key schedule core:
# left-rotate by 1 byte
word = word[1:4] + word[0:1]
# apply S-box to all bytes
for j in xrange(4):
  word[j] = aes_sbox[word[j]]
# apply the Rcon table to the leftmost byte
word[0] = word[0] ^ aes_Rcon[i]
#### end key schedule core

for j in xrange(4):
  # unmix the bytes from the last subkey
  word[j] ^= invexkey[-self.key_size + j]
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `31c3-ctf-2014/crypto/hwaes/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/31c3-ctf-2014/crypto/hwaes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
