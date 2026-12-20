# crypto 5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6619CC8F0F5B410`
> Repository: p4-team/ctf
> Original path: 2016-01-29-nullcon/crypto_5/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-01-29-nullcon/crypto_5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2016 01 29 Nullcon
**Difficulty:** 

## Description

RSA (Crypto, 500p) Now you are one step away from knowing who is that WARRIOR. The Fighter who will decide the fate of war between the 2 countries. The Pride of One and Envey of the Other... You have got the secrete file which has the crucial information to identify the fighter. But the file is encrypted with a RSA-Private key. Good news you have its corresponding public key in a file. Bad news there are 49 other keys. Whos is the Fighter. PL ENG Dostajemy szyfrowany plik oraz zbiór kluczy publicznych. Plik został zaszyfrowany przy pomocy klucza prywatnego RSA (dość dziwny pomysł, ale matematycznie zupełnie poprawny) a jeden z kluczy publicznych którymi dysponujemy pasuje do tego klucza prywatnego. W przypadku RSA parametry kluczy są dobrane tak, aby: d*e = 1 mod (totient(n)) ponieważ dzięki temu (x^e)^d mod n = x^ed mod n = m Jak nie trudno zauważyć, nie ma więc znaczenia czy jak w klas

## Concept

RSA (Crypto, 500p) Now you are one step away from knowing who is that WARRIOR. The Fighter who will decide the fate of war between the 2 countries. The Pride of One and Envey of the Other... You have got the secrete file which has the crucial information to identify the fighter. But the file is encrypted with a RSA-Private key. Good news you have its corresponding public key in a file. Bad news there are 49 other keys. Whos is the Fighter. PL ENG Dostajemy szyfrowany plik oraz zbiór kluczy publicznych. Plik został zaszyfrowany przy pomocy klucza prywatnego RSA (dość dziwny pomysł, ale matematycznie zupełnie poprawny) a jeden z kluczy publicznych którymi dysponujemy pasuje do tego klucza prywatnego. W przypadku RSA parametry kluczy są dobrane tak, aby: d*e = 1 mod (totient(n)) ponieważ dzięki temu (x^e)^d mod n = x^ed mod n = m Jak nie trudno zauważyć, nie ma więc znaczenia czy jak w klas

## Objective

Reproduce the documented solution for crypto 5 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import codecs
from Crypto.PublicKey import RSA
from base64 import b64decode
from Crypto.Util.number import long_to_bytes, bytes_to_long

with codecs.open("warrior.txt", "rb") as warrior:
    w = warrior.read()
    ciphertext = bytes_to_long(w)
    print(len(w))
    with codecs.open("all_keys.txt") as input_file:
        data = input_file.read()
        for i, key in enumerate(data.split("-----END PUBLIC KEY-----")):
            key = key.replace("\n", "")
            key = key.replace("-----BEGIN PUBLIC KEY-----", "")
            if key:
                keyDER = b64decode(key)
                keyPub = RSA.importKey(keyDER)
                print(i)
                pt = pow(ciphertext, keyPub.key.e, keyPub.key.n)
                print("plaitnext: " + long_to_bytes(pt))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import codecs
from Crypto.PublicKey import RSA
from base64 import b64decode
from Crypto.Util.number import long_to_bytes, bytes_to_long

with codecs.open("warrior.txt", "rb") as warrior:
    w = warrior.read()
    ciphertext = bytes_to_long(w)
    print(len(w))
    with codecs.open("all_keys.txt") as input_file:
        data = input_file.read()
        for i, key in enumerate(data.split("-----END PUBLIC KEY-----")):
            key = key.replace("\n", "")
            key = key.replace("-----BEGIN PUBLIC KEY-----", "")
            if key:
                keyDER = b64decode(key)
                keyPub = RSA.importKey(keyDER)
                print(i)
                pt = pow(ciphertext, keyPub.key.e, keyPub.key.n)
                print("plaitnext: " + long_to_bytes(pt))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-01-29-nullcon/crypto_5/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-01-29-nullcon/crypto_5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
