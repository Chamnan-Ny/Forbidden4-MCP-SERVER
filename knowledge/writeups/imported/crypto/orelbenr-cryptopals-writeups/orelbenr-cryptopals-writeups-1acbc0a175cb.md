# Set 6: RSA and DSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7F3DDC38AF2D343`
> Repository: Orelbenr/cryptopals-writeups
> Original path: Set6_RSA_and_DSA/README.md
> Source: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set6_RSA_and_DSA/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge: https://cryptopals.com/sets/6/challenges/41 In this challenge, we have a server that can decrypt a message only on its first arrival. We, as the attacker, want to find a way to decrypt a message that has already been decrypted by the server. Our attack is based on the following property: RSA has the property that the product of two ciphertexts is equal to the encryption of the product of the respective plaintexts. That is: $$ m_{1}^{e} \cdot m_{2}^{e} = (m_{1} \cdot m_{2})^{e} \mod n $$ So, in order to decrypt a ciphertext $C$ , we create a new ciphertext $C'$ (where $s$ is a random number): $$ C' = (s^{e} \mod N) \cdot C \mod N $$ The decryption of $C'$ (based on the presented properly) will be: $$ P' = s \cdot P \mod N $$ And then we can recover $P$ using the cyclic invmod operation: $$ P = invmod(s, N) \cdot P' $$ We start with implementing the server: And testing its excep

## Concept

Challenge: https://cryptopals.com/sets/6/challenges/41 In this challenge, we have a server that can decrypt a message only on its first arrival. We, as the attacker, want to find a way to decrypt a message that has already been decrypted by the server. Our attack is based on the following property: RSA has the property that the product of two ciphertexts is equal to the encryption of the product of the respective plaintexts. That is: $$ m_{1}^{e} \cdot m_{2}^{e} = (m_{1} \cdot m_{2})^{e} \mod n $$ So, in order to decrypt a ciphertext $C$ , we create a new ciphertext $C'$ (where $s$ is a random number): $$ C' = (s^{e} \mod N) \cdot C \mod N $$ The decryption of $C'$ (based on the presented properly) will be: $$ P' = s \cdot P \mod N $$ And then we can recover $P$ using the cyclic invmod operation: $$ P = invmod(s, N) \cdot P' $$ We start with implementing the server: And testing its excep

## Objective

Reproduce the documented solution for Set 6: RSA and DSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 41 - Implement unpadded message recovery oracle
- Challenge 41 - Implement unpadded message recovery oracle (command 2)
- Challenge 41 - Implement unpadded message recovery oracle (command 3)
- Challenge 42 - Bleichenbacher's e=3 RSA Attack

## Tools

python, radare2

## Phases

### exploitation: Challenge 41 - Implement unpadded message recovery oracle

Challenge: https://cryptopals.com/sets/6/challenges/41 In this challenge, we have a server that can decrypt a message only on its first arrival. We, as the attacker, want to find a way to decrypt a message that has already been decrypted by the server. Our attack is based on the following property: RSA has the property that the product of two ciphertexts is equal to the encryption of the product of the respective plaintexts. That is: $$ m_{1}^{e} \cdot m_{2}^{e} = (m_{1} \cdot m_{2})^{e} \mod n

```python
class Server:
    def __init__(self):
        self.rsa_obj = RSA(512)
        self.prev_msg = []
        self.timestamps = []

    def encrypt(self, msg: bytes) -> int:
        return self.rsa_obj.encrypt(msg)

    def decrypt(self, ciphertext: int) -> bytes:
        # check for older decryption
        msg_hash = sha256(long_to_bytes(ciphertext)).digest()
        if msg_hash in self.prev_msg:
            raise PermissionError('The message has already been decrypted.')

        # update history
        self.prev_msg.append(msg_hash)
        self.timestamps.append(time.time())

        # decrypt the message
        plaintext = self.rsa_obj.decrypt(ciphertext)
        return plaintext
```

### exploitation: Challenge 41 - Implement unpadded message recovery oracle (command 2)

Challenge: https://cryptopals.com/sets/6/challenges/41 In this challenge, we have a server that can decrypt a message only on its first arrival. We, as the attacker, want to find a way to decrypt a message that has already been decrypted by the server. Our attack is based on the following property: RSA has the property that the product of two ciphertexts is equal to the encryption of the product of the respective plaintexts. That is: $$ m_{1}^{e} \cdot m_{2}^{e} = (m_{1} \cdot m_{2})^{e} \mod n

```python
server = Server()

# encrypt message
msg = b'Implement unpadded message recovery oracle'
c = server.encrypt(msg)

# first decryption
p = server.decrypt(c)
print(f'{p=}')  # p=b'Implement unpadded message recovery oracle'

# second decryption
try:
    server.decrypt(c)
except PermissionError:
    print('Second attempt failed successfully :)')  # Second attempt failed successfully :)
```

### exploitation: Challenge 41 - Implement unpadded message recovery oracle (command 3)

Challenge: https://cryptopals.com/sets/6/challenges/41 In this challenge, we have a server that can decrypt a message only on its first arrival. We, as the attacker, want to find a way to decrypt a message that has already been decrypted by the server. Our attack is based on the following property: RSA has the property that the product of two ciphertexts is equal to the encryption of the product of the respective plaintexts. That is: $$ m_{1}^{e} \cdot m_{2}^{e} = (m_{1} \cdot m_{2})^{e} \mod n

```python
def attack(server: Server, ciphertext: int) -> bytes:
    # some consts
    N = server.rsa_obj.n
    e = server.rsa_obj.e

    s = random.randint(2, N - 1)
    s_inv = invmod(s, N)

    # create fake ciphertext
    fake_ciphertext = (pow(s, e, N) * ciphertext) % N

    # decrypt
    p_fake = RSA.bytes_to_num(server.decrypt(fake_ciphertext))
    p = (s_inv * p_fake) % N
    p = RSA.num_to_bytes(p)

    return p
```

### exploitation: Challenge 42 - Bleichenbacher's e=3 RSA Attack

Challenge: https://cryptopals.com/sets/6/challenges/42 We start by implementing RSA PCKS #1 version 1.5 standard. The standard provides the basic definitions of and recommendations for implementing the RSA algorithm for public-key cryptography. It defines the mathematical properties of public and private keys, primitive operations for encryption and signatures, secure cryptographic schemes, and related ASN.1 syntax representations.* Note that the verifier isn't checking all the padding! Conseque

```python
class RSA_SIG_PKCS1:
    """
    Implementation of RSA.
    Based on the standard PKCS #1 Version 1.5
    Using MD5 digest.
    """
    ASN1_MD5 = b'\x30\x20\x30\x0c\x06\x08\x2a\x86\x48\x86\xf7\x0d\x02\x05\x05\x00\x04\x10'

    def __init__(self):
        self.rsa_obj = RSA()

    def sign(self, msg: bytes) -> int:
        # digest the message
        msg_hash = hashlib.md5(msg).digest()
        msg_hash = self.ASN1_MD5 + msg_hash

        # encode the data
        prefix = b'\x00\x01'
        padding = b'\xFF' * (self.rsa_obj.k - 3 - len(msg_hash))
        suffix = b'\x00'

        # EB = 00 || BT || PS || 00 || D
        msg_encoded = prefix + padding + suffix + msg_hash
        assert len(msg_encoded) == self.rsa_obj.k

        # convert to int and sign
        sig = self.rsa_obj.sign(msg_encoded)

        return sig

    def verify(self, msg: bytes, sig: int) -> bool:
        # decrypt sig and convert to bytes
        sig = self.rsa_obj.verify_sign(sig)

        # find the signature  marker
        if sig[0:2] != b'\x00\x01':
            return False

        # find the 00 separator between the padding and the payload
        try:
            sep_idx = sig.index(b'\x00', 2)
            sep_idx += 1
        except ValueError:
            return False

        # parse ASN1
        if not sig[sep_idx:].startswith(self.ASN1_MD5):
            return False

        # parse hash
        msg_hash = sig[sep_idx+len(self.ASN1_MD5):sep_idx+len(self.ASN1_MD5)+16]
        real_msg_hash = hashlib.md5(msg).digest()

        # check message integrity
        return msg_hash == real_msg_hash
```

### exploitation: Challenge 42 - Bleichenbacher's e=3 RSA Attack (command 2)

Challenge: https://cryptopals.com/sets/6/challenges/42 We start by implementing RSA PCKS #1 version 1.5 standard. The standard provides the basic definitions of and recommendations for implementing the RSA algorithm for public-key cryptography. It defines the mathematical properties of public and private keys, primitive operations for encryption and signatures, secure cryptographic schemes, and related ASN.1 syntax representations.* Note that the verifier isn't checking all the padding! Conseque

```python
def forge_sig(msg: bytes, sig_len: int):
    # create ASN1 | HASH
    msg_hash = hashlib.md5(msg).digest()
    msg_hash = RSA_SIG_PKCS1.ASN1_MD5 + msg_hash

    # format the message block
    msg_encoded = b'\x00\x01\xFF\xFF\xFF\xFF\x00'
    msg_encoded += msg_hash
    msg_encoded += b'\x00' * (sig_len - len(msg_encoded))

    # transform to integer
    msg_encoded = RSA.bytes_to_integer(msg_encoded)

    # cube root the result (floor)
    sig = invpow_integer(msg_encoded, 3)

    return sig + 1
```

### exploitation: Challenge 42 - Bleichenbacher's e=3 RSA Attack (command 3)

Challenge: https://cryptopals.com/sets/6/challenges/42 We start by implementing RSA PCKS #1 version 1.5 standard. The standard provides the basic definitions of and recommendations for implementing the RSA algorithm for public-key cryptography. It defines the mathematical properties of public and private keys, primitive operations for encryption and signatures, secure cryptographic schemes, and related ASN.1 syntax representations.* Note that the verifier isn't checking all the padding! Conseque

```python
# create signature object
rsa_sig = RSA_SIG_PKCS1()

# the message we choose
msg = b'hi mom'

# real signature
real_sig = rsa_sig.sign(msg)

# forged signature
sig_len = math.ceil(math.log2(rsa_sig.rsa_obj.n) / 8)
forged_sig = forge_sig(msg, sig_len)

# verify signature
real_sig_res = rsa_sig.verify(msg, real_sig)
print(f'{real_sig_res=}')  # real_sig_res=True
forged_sig_res = rsa_sig.verify(msg, forged_sig)
print(f'{forged_sig_res=}')  # forged_sig_res=True
```

### exploitation: Challenge 43 - DSA key recovery from nonce

Challenge: https://cryptopals.com/sets/6/challenges/43 We start with implementing DSA: In this challenge, we have the message and the signature, and we need to determine the private key. The "bug" in the used DSA implementation is that *k* is chosen from the range [0, 2^16]. The small space of *k* values allows us to brute-force the result. We start by recovering the private key *x* given the subkey *k*: Then, we brute-force the possible values of *k* until we find a *k* that produces the given

```python
class DSA:
    p = int('800000000000000089e1855218a0e7dac38136ffafa72eda7'
            '859f2171e25e65eac698c1702578b07dc2a1076da241c76c6'
            '2d374d8389ea5aeffd3226a0530cc565f3bf6b50929139ebe'
            'ac04f48c3c84afb796d61e5a4f9a8fda812ab59494232c7d2'
            'b4deb50aa18ee9e132bfa85ac4374d7f9091abc3d015efc87'
            '1a584471bb1', 16)

    q = int('f4f47f05794b256174bba6e9b396a7707e563c5b', 16)

    g = int('5958c9d3898b224b12672c0b98e06c60df923cb8bc999d119'
            '458fef538b8fa4046c8db53039db620c094c9fa077ef389b5'
            '322a559946a71903f990f1f7e0e025e2d7f7cf494aff1a047'
            '0f5b64c36b625a097f1651fe775323556fe00b3608c887892'
            '878480e99041be601a62166ca6894bdd41a7054ec89f756ba'
            '9fc95302291', 16)

    def __init__(self):
        # Per-user keys
        self.x = random.randint(1, self.q - 1)  # private key
        self.y = pow(self.g, self.x, self.p)  # public key

    @staticmethod
    def H(x):
        return int(hashlib.sha1(x).hexdigest(), 16)

    def sign(self, msg: bytes) -> (int, int):
        while True:
            k = random.randint(1, self.q - 1)
            r = pow(self.g, k, self.p) % self.q
            if r == 0:
                continue

            k_inv = invmod(k, self.q)
            s = (k_inv * (self.H(msg) + self.x * r)) % self.q
            if s != 0:
                break

        return r, s

    def verify(self, msg: bytes, sig: (int, int)) -> bool:
        # unpack sig
        r, s = sig

        # check signature bounds
        if not (0 < r < self.q and 0 < s < self.q):
            return False

        w = invmod(s, self.q)
        u1 = (self.H(msg) * w) % self.q
        u2 = (r * w) % self.q
        v = ((pow(self.g, u1, self.p) * pow(self.y, u2, self.p)) % self.p) % self.q

        return v == r
```

### exploitation: Challenge 43 - DSA key recovery from nonce (command 2)

Challenge: https://cryptopals.com/sets/6/challenges/43 We start with implementing DSA: In this challenge, we have the message and the signature, and we need to determine the private key. The "bug" in the used DSA implementation is that *k* is chosen from the range [0, 2^16]. The small space of *k* values allows us to brute-force the result. We start by recovering the private key *x* given the subkey *k*: Then, we brute-force the possible values of *k* until we find a *k* that produces the given

```python
def estimate_x_given_k(self, k: int):
    r_inv = invmod(self.r, self.q)
    x_est = (r_inv * (self.s * k - self.hash_func(self.msg))) % self.q
    return x_est
```

### exploitation: Challenge 43 - DSA key recovery from nonce (command 3)

Challenge: https://cryptopals.com/sets/6/challenges/43 We start with implementing DSA: In this challenge, we have the message and the signature, and we need to determine the private key. The "bug" in the used DSA implementation is that *k* is chosen from the range [0, 2^16]. The small space of *k* values allows us to brute-force the result. We start by recovering the private key *x* given the subkey *k*: Then, we brute-force the possible values of *k* until we find a *k* that produces the given

```python
def detect_k(self, k_max_val: int):
    """ Find the value of k using brute-force approach """
    for k in range(1, k_max_val):
        # calc r based on k
        tmp_r = pow(self.g, k, self.p) % self.q
        if tmp_r == self.r:
            return k
```

### exploitation: Challenge 44 - DSA nonce recovery from repeated nonce

Challenge: https://cryptopals.com/sets/6/challenges/44 We have two messages that were signed using the same *k* value. We can find *k* from the messages and signatures using the following way: The equation for s is: $$ s = k^{-1}(H(m) + x \cdot r) \mod q $$ Now, we look at two messages m1, m2 that were signed with the same k: $$ s1 = k^{-1}(H(m1) + x \cdot r1) \mod q $$ $$ s2 = k^{-1}(H(m2) + x \cdot r2) \mod q $$ (Note that r1 = r2 is the same for both messages since it depends only on k) We ge

```python
def eval_k(msg1: bytes, s1: int, msg2: bytes, s2: int) -> int:
    # domain parameters
    q = DSA.q

    # equation parts
    hm1_minus_hm2 = (DSA.H(msg1) - DSA.H(msg2)) % q
    s1_minus_s2 = (s1 - s2) % q
    s1_minus_s2_inv = invmod(s1_minus_s2, q)

    # calc k
    k = (hm1_minus_hm2 * s1_minus_s2_inv) % q
    return k
```

### exploitation: Challenge 44 - DSA nonce recovery from repeated nonce (command 2)

Challenge: https://cryptopals.com/sets/6/challenges/44 We have two messages that were signed using the same *k* value. We can find *k* from the messages and signatures using the following way: The equation for s is: $$ s = k^{-1}(H(m) + x \cdot r) \mod q $$ Now, we look at two messages m1, m2 that were signed with the same k: $$ s1 = k^{-1}(H(m1) + x \cdot r1) \mod q $$ $$ s2 = k^{-1}(H(m2) + x \cdot r2) \mod q $$ (Note that r1 = r2 is the same for both messages since it depends only on k) We ge

```python
msg1 = b'Listen for me, you better listen for me now. '
r1 = 1105520928110492191417703162650245113664610474875
s1 = 1267396447369736888040262262183731677867615804316

msg2 = b'Pure black people mon is all I mon know. '
r2 = 1105520928110492191417703162650245113664610474875
s2 = 1021643638653719618255840562522049391608552714967
```

### exploitation: Challenge 44 - DSA nonce recovery from repeated nonce (command 3)

Challenge: https://cryptopals.com/sets/6/challenges/44 We have two messages that were signed using the same *k* value. We can find *k* from the messages and signatures using the following way: The equation for s is: $$ s = k^{-1}(H(m) + x \cdot r) \mod q $$ Now, we look at two messages m1, m2 that were signed with the same k: $$ s1 = k^{-1}(H(m1) + x \cdot r1) \mod q $$ $$ s2 = k^{-1}(H(m2) + x \cdot r2) \mod q $$ (Note that r1 = r2 is the same for both messages since it depends only on k) We ge

```python
# eval k
k = eval_k(msg1=msg1, s1=s1, msg2=msg2, s2=s2)
print(f'{k=}')  # k=108994997653034620063305500641348549625
```

## Source

- Repository: `Orelbenr/cryptopals-writeups`
- Path: `Set6_RSA_and_DSA/README.md`
- Commit: `9feb67cb61dd91d436aa4e3289cf32318ce55d95`
- URL: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set6_RSA_and_DSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
