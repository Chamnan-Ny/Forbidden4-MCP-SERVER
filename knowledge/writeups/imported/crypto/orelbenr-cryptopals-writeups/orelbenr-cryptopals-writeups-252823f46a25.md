# Set 4: Stream crypto and randomness

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDF358470DF4E51E`
> Repository: Orelbenr/cryptopals-writeups
> Original path: Set4_Stream_crypto_and_randomness/README.md
> Source: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set4_Stream_crypto_and_randomness/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

25. Challenge 25 - Break "random access read/write" AES CTR 26. Challenge 26 - CTR bitflipping 27. Challenge 27 - Recover the key from CBC with IV=Key 28. Challenge 28 - Implement a SHA-1 keyed MAC 29. Challenge 29 - Break a SHA-1 keyed MAC using length extension 30. Challenge 30 - Break an MD4 keyed MAC using length extension 31. Challenge 31 - Implement and break HMAC-SHA1 with an artificial timing leak 32. Challenge 32 - Break HMAC-SHA1 with a slightly less artificial timing leak

## Concept

25. Challenge 25 - Break "random access read/write" AES CTR 26. Challenge 26 - CTR bitflipping 27. Challenge 27 - Recover the key from CBC with IV=Key 28. Challenge 28 - Implement a SHA-1 keyed MAC 29. Challenge 29 - Break a SHA-1 keyed MAC using length extension 30. Challenge 30 - Break an MD4 keyed MAC using length extension 31. Challenge 31 - Implement and break HMAC-SHA1 with an artificial timing leak 32. Challenge 32 - Break HMAC-SHA1 with a slightly less artificial timing leak

## Objective

Reproduce the documented solution for Set 4: Stream crypto and randomness and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 25 - Break "random access read/write" AES CTR
- Challenge 25 - Break "random access read/write" AES CTR (command 2)
- Challenge 25 - Break "random access read/write" AES CTR (command 3)
- Challenge 26 - CTR bitflipping

## Tools

netcat, python, file

## Phases

### analysis: Challenge 25 - Break "random access read/write" AES CTR

Challenge: https://cryptopals.com/sets/4/challenges/25 First, we load the file and recover the plaintext (challenge 10): Now we implement the requested edit function which can modify the plaintext and return the result: To recover the original plaintext we can just use the edit function with the *ciphertext* as *new_text*. This way, the new encryption will result in: $$ciphertext \oplus keystream =$$ $$plaintext \oplus keystream \oplus keystream = $$ $$plaintext $$

```python
# load cipher and decode base64 to bytes  
with open('25.txt', 'r') as fh:  
  ciphertext = base64.b64decode(fh.read())  
  
key = b"YELLOW SUBMARINE"  
plaintext = aes_ecb_decrypt(ciphertext=ciphertext, key=key, remove_padding=True)
```

**Expected:** return the result: To recover the original plaintext we can just use the edit function with the *ciphertext* as *new_text*.

### analysis: Challenge 25 - Break "random access read/write" AES CTR (command 2)

Challenge: https://cryptopals.com/sets/4/challenges/25 First, we load the file and recover the plaintext (challenge 10): Now we implement the requested edit function which can modify the plaintext and return the result: To recover the original plaintext we can just use the edit function with the *ciphertext* as *new_text*. This way, the new encryption will result in: $$ciphertext \oplus keystream =$$ $$plaintext \oplus keystream \oplus keystream = $$ $$plaintext $$

```python
def edit(self, ciphertext: bytes, offset: int, new_text: bytes):  
    key_stream = self.ctr_obj.generate_key_stream(len(ciphertext))  
    key_stream = key_stream[offset: offset + len(new_text)]  

    new_cipher = xor_bytes((key_stream, new_text))  
    out = ciphertext[:offset] + new_cipher + ciphertext[offset+len(new_cipher):]  
    return out
```

**Expected:** return the result: To recover the original plaintext we can just use the edit function with the *ciphertext* as *new_text*.

### analysis: Challenge 25 - Break "random access read/write" AES CTR (command 3)

Challenge: https://cryptopals.com/sets/4/challenges/25 First, we load the file and recover the plaintext (challenge 10): Now we implement the requested edit function which can modify the plaintext and return the result: To recover the original plaintext we can just use the edit function with the *ciphertext* as *new_text*. This way, the new encryption will result in: $$ciphertext \oplus keystream =$$ $$plaintext \oplus keystream \oplus keystream = $$ $$plaintext $$

```python
# attack  
recovered_plaintext = oracle.edit(ciphertext=ciphertext, offset=0, new_text=ciphertext)  
print(recovered_plaintext)
# b"I'm back and I'm ringin' the bell \nA rockin' on the mike while the fly girls yell \nIn ecstasy in the back of me \nWell that's my DJ Deshay cuttin' all them ..."
```

**Expected:** return the result: To recover the original plaintext we can just use the edit function with the *ciphertext* as *new_text*.

### analysis: Challenge 26 - CTR bitflipping

Challenge: https://cryptopals.com/sets/4/challenges/26 We adjust the oracle from *challenge 16* to use CTR mode: Remember that CTR mode is just a simple stream cipher; We can use a cheap trick to modify the output. Denote our *target* with with $<REDACTED_FLAG>$ and choose $c_{1}$ and $c_{2}$ such that $<REDACTED_FLAG> = c_{1} \oplus c_{2}$. Now, encrypt $c_{1}$. The encryption will result in $c_{1} \oplus keystream$. Then XOR the result against $c_{2}$ and decrypt. The decryption will evaluate into: $$ c

```python
class Oracle:
    def __init__(self):
        self.key = get_random_bytes(AES_BLOCK_SIZE)
        self.ctr_obj = AesCtr(self.key)

    def encode(self, plaintext: bytes) -> bytes:
        prefix = b"comment1=cooking%20MCs;userdata="
        suffix = b";comment2=%20like%20a%20pound%20of%20bacon"

        # quote out ";" and "="
        plaintext = plaintext.replace(b";", b"").replace(b"=", b"")
        plaintext = prefix + plaintext + suffix

        # encrypt and return
        ciphertext = self.ctr_obj.encrypt(plaintext)
        return ciphertext

    def parse(self, ciphertext: bytes) -> bool:
        decrypted = self.ctr_obj.decrypt(ciphertext)
        return b';admin=true;' in decrypted
```

**Expected:** output.

### analysis: Challenge 26 - CTR bitflipping (command 2)

Challenge: https://cryptopals.com/sets/4/challenges/26 We adjust the oracle from *challenge 16* to use CTR mode: Remember that CTR mode is just a simple stream cipher; We can use a cheap trick to modify the output. Denote our *target* with with $<REDACTED_FLAG>$ and choose $c_{1}$ and $c_{2}$ such that $<REDACTED_FLAG> = c_{1} \oplus c_{2}$. Now, encrypt $c_{1}$. The encryption will result in $c_{1} \oplus keystream$. Then XOR the result against $c_{2}$ and decrypt. The decryption will evaluate into: $$ c

```python
def detect_prefix_length(oracle: Oracle) -> int:
    c1 = oracle.encode(b'A' * 5)
    c2 = oracle.encode(b'B' * 5)

    for i in range(len(c1)):
        if c1[i] != c2[i]:
            return i

    raise Exception('detect_prefix_length failed')
```

**Expected:** output.

### analysis: Challenge 26 - CTR bitflipping (command 3)

Challenge: https://cryptopals.com/sets/4/challenges/26 We adjust the oracle from *challenge 16* to use CTR mode: Remember that CTR mode is just a simple stream cipher; We can use a cheap trick to modify the output. Denote our *target* with with $<REDACTED_FLAG>$ and choose $c_{1}$ and $c_{2}$ such that $<REDACTED_FLAG> = c_{1} \oplus c_{2}$. Now, encrypt $c_{1}$. The encryption will result in $c_{1} \oplus keystream$. Then XOR the result against $c_{2}$ and decrypt. The decryption will evaluate into: $$ c

```python
def generate_attack_sequence(oracle: Oracle, prefix_len: int):
    # target and corresponding target=c1+c2
    target = b';admin=true;'
    c1 = b'F' * len(target)
    c2 = xor_bytes((target, c1))

    # get ciphertext and build modification
    ciphertext = oracle.encode(c1)
    c2_padded = bytes([0] * prefix_len) + c2
    c2_padded += bytes([0] * (len(ciphertext) - len(c2_padded)))
    modified_ciphertext = xor_bytes((ciphertext, c2_padded))
    return modified_ciphertext
```

**Expected:** output.

### exploitation: Challenge 27 - Recover the key from CBC with IV=Key

Challenge: https://cryptopals.com/sets/4/challenges/27 Let's examine the proposed method: 1. Encrypt a message that is at least 3 blocks long: AES-CBC(P_1, P_2, P_3) -> C_1, C_2, C_3 2. Modify the message (you are now the attacker): C_1, C_2, C_3 -> C_1, 0, C_1 3. Decrypt the message: P'_1, P'_2, P'_3 4. Extract the key: P'_1 XOR P'_3 Remember that in CBC mode: $$ p_{m} = D(c_{m}) \oplus c_{m-1} $$ Thus: $$ p'_{3} = D(c_{3}) \oplus c_{2} = D(c_{1}) \oplus 0 = D(c_{1}) $$ $$ p'_{1} = D(c_{1}) \op

```python
class Oracle:
    def __init__(self):
        self.key = get_random_bytes(AES_BLOCK_SIZE)
        self.nonce = self.key

    def encode(self, plaintext: bytes) -> bytes:
        prefix = b"comment1=cooking%20MCs;userdata="
        suffix = b";comment2=%20like%20a%20pound%20of%20bacon"

        # quote out ";" and "="
        plaintext = plaintext.replace(b";", b"").replace(b"=", b"")
        plaintext = prefix + plaintext + suffix

        # encrypt and return
        ciphertext = aes_cbc_encrypt(plaintext, key=self.key, nonce=self.nonce, add_padding=True)
        return ciphertext

    def parse(self, ciphertext: bytes) -> bool:
        decrypted = aes_cbc_decrypt(ciphertext, key=self.key, nonce=self.nonce, remove_padding=True)

        # verify each byte of the plaintext for ASCII compliance
        try:
            decoded = decrypted.decode('ascii')
        except UnicodeDecodeError:
            raise ValueError('Ciphertext contain illegal characters!', decrypted)

        return ';admin=true;' in decoded
```

### exploitation: Challenge 27 - Recover the key from CBC with IV=Key (command 2)

Challenge: https://cryptopals.com/sets/4/challenges/27 Let's examine the proposed method: 1. Encrypt a message that is at least 3 blocks long: AES-CBC(P_1, P_2, P_3) -> C_1, C_2, C_3 2. Modify the message (you are now the attacker): C_1, C_2, C_3 -> C_1, 0, C_1 3. Decrypt the message: P'_1, P'_2, P'_3 4. Extract the key: P'_1 XOR P'_3 Remember that in CBC mode: $$ p_{m} = D(c_{m}) \oplus c_{m-1} $$ Thus: $$ p'_{3} = D(c_{3}) \oplus c_{2} = D(c_{1}) \oplus 0 = D(c_{1}) $$ $$ p'_{1} = D(c_{1}) \op

```python
def detect_key(oracle: Oracle):
    # some ciphertext with at least 3 blocks
    ciphertext = oracle.encode(b'A' * 3 * AES_BLOCK_SIZE)
    ciphertext = bytearray(ciphertext)

    # modify ciphertext: C_1, C_2, C_3 -> C_1, 0, C_1
    ciphertext[AES_BLOCK_SIZE:2*AES_BLOCK_SIZE] = bytes([0]*AES_BLOCK_SIZE)
    ciphertext[2*AES_BLOCK_SIZE:3*AES_BLOCK_SIZE] = ciphertext[:AES_BLOCK_SIZE]

    # send modified ciphertext to oracle
    try:
        oracle.parse(ciphertext)
        raise Exception('detect_key failed')
    except ValueError as e:
        decrypted = e.args[1]

    # parse key: P'_1 XOR P'_3
    key = xor_bytes((decrypted[:AES_BLOCK_SIZE], decrypted[2*AES_BLOCK_SIZE:3*AES_BLOCK_SIZE]))
    return key
```

### exploitation: Challenge 27 - Recover the key from CBC with IV=Key (command 3)

Challenge: https://cryptopals.com/sets/4/challenges/27 Let's examine the proposed method: 1. Encrypt a message that is at least 3 blocks long: AES-CBC(P_1, P_2, P_3) -> C_1, C_2, C_3 2. Modify the message (you are now the attacker): C_1, C_2, C_3 -> C_1, 0, C_1 3. Decrypt the message: P'_1, P'_2, P'_3 4. Extract the key: P'_1 XOR P'_3 Remember that in CBC mode: $$ p_{m} = D(c_{m}) \oplus c_{m-1} $$ Thus: $$ p'_{3} = D(c_{3}) \oplus c_{2} = D(c_{1}) \oplus 0 = D(c_{1}) $$ $$ p'_{1} = D(c_{1}) \op

```python
oracle = Oracle()
key = detect_key(oracle)

ciphertext = oracle.encode(b'cryptopals')
plaintext = aes_cbc_decrypt(ciphertext=ciphertext, key=key, nonce=key, remove_padding=True)
print(plaintext)

# b'comment1=cooking%20MCs;userdata=cryptopals;comment2=%20like%20a%20pound%20of%20bacon'
```

### analysis: Challenge 28 - Implement an SHA-1 keyed MAC

Challenge: https://cryptopals.com/sets/4/challenges/28 We start by implementing SHA-1 (https://en.wikipedia.org/wiki/SHA-1#SHA-1_pseudocode) Now, the function to authenticate a message under a secret key: And an example of usage:

```python
def SHA1(msg: bytes) -> bytes:
    # Initialize variables
    h0 = 0x67452301
    h1 = 0xEFCDAB89
    h2 = 0x98BADCFE
    h3 = 0x10325476
    h4 = 0xC3D2E1F0

    # message length in bits
    ml = len(msg) * 8

    # Pre-processing:
    # append the bit '1' to the message
    msg += bytes([0x80])

    # append bits '0' to match len of 448 (mod 512)
    pad_len = (448 // 8) - (len(msg) % (512 // 8))
    pad_len = (512 // 8) + pad_len if pad_len I', i) for i in [h0, h1, h2, h3, h4])
    hh = b''.join(hh)
    return hh
```

### analysis: Challenge 28 - Implement an SHA-1 keyed MAC (command 2)

Challenge: https://cryptopals.com/sets/4/challenges/28 We start by implementing SHA-1 (https://en.wikipedia.org/wiki/SHA-1#SHA-1_pseudocode) Now, the function to authenticate a message under a secret key: And an example of usage:

```python
def sha1_mac(msg: bytes, key: bytes):
    return SHA1(key + msg)
```

### analysis: Challenge 28 - Implement an SHA-1 keyed MAC (command 3)

Challenge: https://cryptopals.com/sets/4/challenges/28 We start by implementing SHA-1 (https://en.wikipedia.org/wiki/SHA-1#SHA-1_pseudocode) Now, the function to authenticate a message under a secret key: And an example of usage:

```python
key = get_random_bytes(16)
msg = b"Don't cheat. It won't work."
digestion = sha1_mac(msg=msg, key=key)
print(digestion)  # b'\x0c\xddB\x045U\xf5GZ\xaab\x15\xac}\xa0\xbfbTZb'
```

## Source

- Repository: `Orelbenr/cryptopals-writeups`
- Path: `Set4_Stream_crypto_and_randomness/README.md`
- Commit: `9feb67cb61dd91d436aa4e3289cf32318ce55d95`
- URL: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set4_Stream_crypto_and_randomness/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
