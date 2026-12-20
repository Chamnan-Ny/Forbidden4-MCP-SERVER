# Perfect secrecy (crypto 158p, 74 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AADD86AFB8FF79CE`
> Repository: p4-team/ctf
> Original path: 2018-06-23-google-ctf/crypto_secrecy/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/crypto_secrecy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2018 06 23 Google CTF
**Difficulty:** 

## Description

Public 2018 06 23 google ctf write-up for Perfect secrecy (crypto 158p, 74 solved).

## Concept

Public 2018 06 23 google ctf write-up for Perfect secrecy (crypto 158p, 74 solved).

## Objective

Reproduce the documented solution for Perfect secrecy (crypto 158p, 74 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, gmpy2, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
m0 = reader.read(1)
    m1 = reader.read(1)
    ciphertext = reader.read(private_key.public_key().key_size // 8)
    dice = RsaDecrypt(private_key, ciphertext)
    for rounds in range(100):
      p = [m0, m1][dice & 1]
      k = random.randint(0, 2)
      c = (ord(p) + k) % 2
      writer.write(bytes((c,)))
    writer.flush()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
random.randint(a, b)
    Return a random integer N such that a <= N <= b.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def check_bit(data):
    one = 0
    zero = 0
    for result in data:
        if result == '\1':
            one += 1
        else:
            zero += 1
    print("diff", abs(zero - one))
    if one - zero > 10:
        return 0
    elif zero - one > 10:
        return 1
    else:
        print("not sure for " + str(zero) + " " + str(one))
        return -1
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
ct = pt^e mod n
ct' = ct * 2^e mod n = pt^e mod n * 2^e mod n = 2pt^e mod n
ct'^d = (2pt^e mod n)^d mod n = 2pt^ed mod n = 2pt mod n

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def sanity_test():
    import gmpy2
    import random
    from crypto_commons.generic import bytes_to_long, long_to_bytes
    from crypto_commons.oracle.lsb_oracle import lsb_oracle
    from crypto_commons.rsa.rsa_commons import modinv

    def server_oracle(c):
        dice = pow(c, d, n) & 1
        result = ""
        for rounds in range(100):
            p = ['\1', '\2'][dice & 1]
            k = random.randint(0, 2)
            c = (ord(p) + k) % 2
            result += chr(c)
        return result

    def test_oracle(c):
        while True:
            response = server_oracle(c)
            bit = check_bit(response)
            if bit != -1:
                return bit

    p = gmpy2.next_prime(2 ** 512)
    q = gmpy2.next_prime(p)
    n = p * q
    e = 65537
    d = modinv(e, (p - 1) * (q - 1))
    flag = "<REDACTED_FLAG>"

    long_flag = bytes_to_long(flag)
    ct = pow(long_flag, e, n)
    multiply_plaintext_by_2 = lambda c: (c * pow(2, e, n)) % n
    result = lsb_oracle(ct, multiply_plaintext_by_2, n, lambda c: test_oracle(c))
    print(long_to_bytes(result))

sanity_test()
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
from Crypto.PublicKey import RSA

from crypto_commons.generic import bytes_to_long, long_to_bytes
from crypto_commons.netcat.netcat_commons import nc
from crypto_commons.oracle.lsb_oracle import lsb_oracle

def check_bit(data):
    one = 0
    zero = 0
    for result in data:
        if result == '\1':
            one += 1
        else:
            zero += 1
    print("diff", abs(zero - one))
    if one - zero > 10:
        return 0
    elif zero - one > 10:
        return 1
    else:
        print("not sure for " + str(zero) + " " + str(one))
        return -1

def oracle(payload):
    data = ""
    while True:
        try:
            url = "perfect-secrecy.ctfcompetition.com"
            port = 1337
            s = nc(url, port)
            s.settimeout(5)
            bytes_payload = long_to_bytes(payload).zfill(128)
            s.sendall("\1\2" + bytes_payload)
            data = ""
            for i in range(100):
                data += s.recv(1)
            try:
                s.close()
            except:
                pass
            print(len(data), data)
            if len(data) == 100:
                bit = check_bit(data)
                if bit != -1:
                    return bit
        except Exception as e:
            print('retry ' + str(e) + " data received=" + data + " payload=" + str(payload))
            pass

def main():
    import codecs
    with codecs.open("key_pub.pem", "r") as key_file:
        with codecs.open("flag.txt", "rb") as flag_file:
            flag_data = bytes_to_long(flag_file.read())
            data = key_file.read()
            key = RSA.importKey(data)
            n = key.n
            e = key.e
            multiply_plaintext_by_2 = lambda c: (c * pow(2, e, n)) % n
            result = lsb_oracle(flag_data, multiply_plaintext_by_2, n, oracle)
            print(long_to_bytes(result))

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-23-google-ctf/crypto_secrecy/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/crypto_secrecy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
