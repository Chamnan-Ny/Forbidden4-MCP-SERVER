# Hyper Loop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-362497AA033B2EC8`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Crypto/HyperLoop/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Crypto/HyperLoop/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

The author is aware that XOR alone is not sufficiently secure, but they have implemented a solution to address this issue. Use the provided Python script to recover the original flag. Format : <REDACTED_FLAG> Author : xanhacks

## Concept

The author is aware that XOR alone is not sufficiently secure, but they have implemented a solution to address this issue. Use the provided Python script to recover the original flag. Format : <REDACTED_FLAG> Author : xanhacks

## Objective

Reproduce the documented solution for Hyper Loop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up (Xanhacks)
- Write Up (Xanhacks) (command 2)
- Write Up (Xanhacks) (command 3)
- Write Up (Alol)

## Tools

python

## Phases

### analysis: Write Up (Xanhacks)

The key is a random value repeated three times, example: The flag is XORed 32 times: However, its like the flag has been XORed only one time: You can find the 5 first chars of the key using <REDACTED_FLAG>. Execution:

```python
>> from os import urandom
>>> urandom(6) * 3
b'\xec\xab\xf6\x02s\x87\xec\xab\xf6\x02s\x87\xec\xab\xf6\x02s\x87'
# b'\xec\xab\xf6\x02s\x87  \xec\xab\xf6\x02s\x87  \xec\xab\xf6\x02s\x87'
>>> urandom(6) * 3
b'cW\xc4\xbe\x13\xf5cW\xc4\xbe\x13\xf5cW\xc4\xbe\x13\xf5'
# b'cW\xc4\xbe\x13\xf5  cW\xc4\xbe\x13\xf5  cW\xc4\xbe\x13\xf5'
```

### analysis: Write Up (Xanhacks) (command 2)

The key is a random value repeated three times, example: The flag is XORed 32 times: However, its like the flag has been XORed only one time: You can find the 5 first chars of the key using <REDACTED_FLAG>. Execution:

Documented artifact:
output[0] = flag[0] ^ key[0] ^ key[1] ^ ... ^ key[31]
output[1] = flag[1] ^ key[0] ^ key[1] ^ ... ^ key[31]
...
output[17] = flag[17] ^ key[0] ^ key[1] ^ ... ^ key[31]

### analysis: Write Up (Xanhacks) (command 3)

The key is a random value repeated three times, example: The flag is XORed 32 times: However, its like the flag has been XORed only one time: You can find the 5 first chars of the key using <REDACTED_FLAG>. Execution:

Documented artifact:
output[0] = flag[0] ^ X
with X = key[0] ^ key[1] ^ ... ^ key[31] 
output[1] = flag[1] ^ Y
with Y = key[0] ^ key[1] ^ ... ^ key[31]

### analysis: Write Up (Alol)

This challenge is a classical flag XOR key challenge with a little twist. The flag is xored with not 1 but 32 keys. The keys are composed of 6 random bytes repeated 3 times. Thus we have something that looks like this, where we know enc and flag but not the values of k : Notice that we can simplify the equations as : We don't need to know the values of all the keys, we only need to find the values of K_i. Since we know 6 bytes of plaintext (<REDACTED_FLAG>) we can find K and decrypt the flag.

Documented artifact:
\<REDACTED_FLAG> 
  enc_0 &= flag_0 \oplus k_{0,0} \oplus k_{0,1} \oplus ... \oplus k_{0,32} \\
  enc_1 &= flag_1 \oplus k_{1,0} \oplus k_{1,1} \oplus ... \oplus k_{1,32} \\
... \\
   enc_{17} &= flag_{17} \oplus k_{17,0} \oplus k_{17,1} \oplus ... \oplus k_{17,32} \\
\<REDACTED_FLAG>

### analysis: Write Up (Alol) (command 2)

This challenge is a classical flag XOR key challenge with a little twist. The flag is xored with not 1 but 32 keys. The keys are composed of 6 random bytes repeated 3 times. Thus we have something that looks like this, where we know enc and flag but not the values of k : Notice that we can simplify the equations as : We don't need to know the values of all the keys, we only need to find the values of K_i. Since we know 6 bytes of plaintext (<REDACTED_FLAG>) we can find K and decrypt the flag.

Documented artifact:
\<REDACTED_FLAG> 
  enc_0 &= flag_0 \oplus K_{0} \\
  enc_1 &= flag_1 \oplus K_{1} \\
... \\
   enc_{17} &= flag_{17} \oplus K_{17} \\
\<REDACTED_FLAG>

### analysis: Write Up (Alol) (command 3)

This challenge is a classical flag XOR key challenge with a little twist. The flag is xored with not 1 but 32 keys. The keys are composed of 6 random bytes repeated 3 times. Thus we have something that looks like this, where we know enc and flag but not the values of k : Notice that we can simplify the equations as : We don't need to know the values of all the keys, we only need to find the values of K_i. Since we know 6 bytes of plaintext (<REDACTED_FLAG>) we can find K and decrypt the flag.

Documented artifact:
K_{i} = k_{i,0} \oplus k_{i,1} \oplus ... \oplus k_{i,32}

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Crypto/HyperLoop/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Crypto/HyperLoop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
