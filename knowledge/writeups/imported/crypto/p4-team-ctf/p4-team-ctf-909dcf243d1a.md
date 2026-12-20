# Whistleblower (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A104BF06BB59E92`
> Repository: p4-team/ctf
> Original path: 2018-04-14-midnight-quals/crypto_whistleblower/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-14-midnight-quals/crypto_whistleblower/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 04 14 Midnight Quals
**Difficulty:** 

## Description

Public 2018 04 14 midnight quals write-up for Whistleblower (crypto).

## Concept

Public 2018 04 14 midnight quals write-up for Whistleblower (crypto).

## Objective

Reproduce the documented solution for Whistleblower (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** {"ciphertext":"680a2f38d93aaf86e562ab01bb6f7ef9eaf50a2e393bb2262d5d0f32541a7543bf6361220aa7cc1ad1a94efd6ed2fa99aa80c26379316199e70b6c7fbb2d9f81272fce8abf1edf8facce85a8dc89a9eb9d16ca22845545e55460d99c8fe98e383c25b9acc108ea88c7f6cf6666ccc4f56db3886ce0524b185c58aea95e59659c","keyid":"e845799dc6bb731000221f5e20587814"}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** {"key":"corrupted_missing_data_not_here!","id":"e845799dc6bb731000221f5e20587814"}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
{
  "message": "key store in read-only maintenance mode", 
  "status": "error"
}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
{
  "message": "key not found", 
  "status": "error"
}

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
import requests

from crypto_commons.symmetrical.symmetrical import oracle_padding_recovery

s = requests.session()

def oracle(ct):
    url = "http://web.midnightsunctf.se/data"
    data = {"ciphertext": ct, "keyid": "e845799dc6bb731000221f5e20587814"}
    r = s.post(url, json=data)
    return r.status_code == 200 # return True if padding was correct

def main():
    ct = '680a2f38d93aaf86e562ab01bb6f7ef9eaf50a2e393bb2262d5d0f32541a7543bf6361220aa7cc1ad1a94efd6ed2fa99aa80c26379316199e70b6c7fbb2d9f81272fce8abf1edf8facce85a8dc89a9eb9d16ca22845545e55460d99c8fe98e383c25b9acc108ea88c7f6cf6666ccc4f56db3886ce0524b185c58aea95e59659c'
    oracle_padding_recovery(ct, oracle)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-04-14-midnight-quals/crypto_whistleblower/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-14-midnight-quals/crypto_whistleblower/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
