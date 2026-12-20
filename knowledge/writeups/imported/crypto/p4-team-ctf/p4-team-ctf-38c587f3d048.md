# Dogestore (crypto, 267p, 27 sovled)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2A48EFDE187E3E7`
> Repository: p4-team/ctf
> Original path: 2018-06-23-google-ctf/crypto_dogestore/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/crypto_dogestore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 06 23 Google CTF
**Difficulty:** 

## Description

Public 2018 06 23 google ctf write-up for Dogestore (crypto, 267p, 27 sovled).

## Concept

Public 2018 06 23 google ctf write-up for Dogestore (crypto, 267p, 27 sovled).

## Objective

Reproduce the documented solution for Dogestore (crypto, 267p, 27 sovled) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, strings, openssl, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
iv = get_iv();
    openssl::symm::decrypt(
        openssl::symm::Cipher::aes_256_ctr(),
        &key,
        Some(&iv),
        data
    )

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def find(key_byte_number, get_result_fun=get_result):
    payload = [0] * 110
    attempts = 0
    while True:
        attempts += 1
        if attempts % 5 == key_byte_number % 5:
            print(key_byte_number, attempts)
        payload[key_byte_number] = 0
        payload[key_byte_number + 1] = random.randint(0, 255)
        payload[key_byte_number + 2] = random.randint(0, 255)
        payload[key_byte_number + 3] = random.randint(0, 255)
        res = get_result_fun(payload)
        for i in range(4):
            pay2 = payload[:]
            pay2[key_byte_number + 1] ^= 1 << i
            pay2[key_byte_number + 3] ^= 1 << i
            r2 = get_result_fun(pay2)
            if res == r2:
                print("KEY[%d] ^ KEY[%d] = %d" % (key_byte_number, key_byte_number + 2, payload[key_byte_number + 2]))
                print(res, r2, payload, pay2)
                return payload[key_byte_number + 2]
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def sanity_test():
    secret = <REDACTED_SECRET>"

    def decrypt(data):
        return xor_string(secret, data)

    def deserialize(decrypted):
        return chunk(decrypted, 2)

    def decode(secret):
        return "".join([a * (ord(b) + 1) for a, b in secret])

    def mimick_server(data):
        import sha3
        decrypted = decrypt(data)
        secret = <REDACTED_SECRET>
        expanded = decode(secret)
        return sha3.sha3_256(expanded).digest()

    def fake_get_result(data):
        payload_bytes = "".join(map(chr, data))
        return base64.b64encode(mimick_server(payload_bytes))

    flag = xor_string("<REDACTED_FLAG>", secret)
    found = []
    for i in range(0, len(secret) - 2, 2):
        found.append(find(i, fake_get_result))
    print(found)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from crypto_commons.netcat.netcat_commons import nc, send

def get_result(payload):
    url = "dogestore.ctfcompetition.com"
    port = 1337
    while True:
        try:
            s = nc(url, port)
            payload_bytes = "".join(map(chr, payload))
            send(s, payload_bytes)
            result = s.recv(9999)
            return result
        except:
            pass
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def brute_first():
    found = [191, 119, 132, 188, 171, 242, 33, 15, 50, 0, 32, 130, 110, 51, 57, 36, 108, 223, 132, 48, 58, 47, 190, 144, 54, 115, 250, 91, 13, 16, 25, 193, 178,26,115, 140, 231, 65, 99, 180, 221, 121, 92, 206, 16, 64, 152, 181, 231, 228, 136, 149, 177, 237, 0]
    with codecs.open("encrypted_secret") as flag_file:
        flag = flag_file.read()
        for first in range(256):
            real_even_keystream = [chr(first)]
            for c in found:
                real_even_keystream.append(chr(ord(real_even_keystream[-1]) ^ c))
            with_zeros = reduce(lambda x, y: x + y, map(list, zip(real_even_keystream, ['0'] * len(found))))
            xored = xor_string(flag, "".join(with_zeros))
            even_chars = "".join([xored[i] for i in range(0, len(xored), 2)])
            print(first, even_chars)

brute_first()
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
(174, '<REDACTED_FLAG><REDACTED_FLAG>')

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-23-google-ctf/crypto_dogestore/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/crypto_dogestore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
