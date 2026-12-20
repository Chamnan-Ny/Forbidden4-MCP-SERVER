# Baby Crypto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2035FF7E4B5FCF5`
> Repository: kossiitkgp/ctf-writeups
> Original path: BITSCTF/cry/baby_crypto/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/cry/baby_crypto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** BITSCTF
**Difficulty:** 

## Description

Public bitsctf write-up for Baby Crypto.

## Concept

Public bitsctf write-up for Baby Crypto.

## Objective

Reproduce the documented solution for Baby Crypto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
n = (very large public key)
e = 65537 or something idr
c = the ciphertext

enter cipher text to decode
> ...

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
from Crypto.Util.number import long_to_bytes

print(long_to_bytes(39639837536156593072703000049994066086289431135207913625429785307924943603979635946981909260898213168370823268973219279443746657679296399190096606077830951260950823052936192667655676091351812437731066 // 2))
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `BITSCTF/cry/baby_crypto/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/cry/baby_crypto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
