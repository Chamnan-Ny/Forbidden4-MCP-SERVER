# Ezchallz (crypto/web, 60 solved, 100p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-65FAA1343E66A653`
> Repository: p4-team/ctf
> Original path: 2018-07-13-meepwn-ctf/crypto_ezchallz/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/crypto_ezchallz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018 07 13 Meepwn CTF
**Difficulty:** 

## Description

Public 2018 07 13 meepwn ctf write-up for Ezchallz (crypto/web, 60 solved, 100p).

## Concept

Public 2018 07 13 meepwn ctf write-up for Ezchallz (crypto/web, 60 solved, 100p).

## Objective

Reproduce the documented solution for Ezchallz (crypto/web, 60 solved, 100p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import hashlib
import requests
from crypto_commons.generic import xor_string

def main():
    username = "test"
    plain = hashlib.md5(username).digest()
    our_dir = "b8240bb93fb5c4321196ff675b7f98eb".decode("hex")
    salt = xor_string(our_dir, plain)
    admin = xor_string(hashlib.md5("admin").digest(), salt)
    admin_dir = admin.encode("hex")
    print((requests.get("http://{target_ip}/ezchallz/users/%s/flag.php" % admin_dir)).text)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-13-meepwn-ctf/crypto_ezchallz/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/crypto_ezchallz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
