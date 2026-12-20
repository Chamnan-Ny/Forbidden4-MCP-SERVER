# Secret Service

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A782725E7C726ADC`
> Repository: Dvd848/CTFs
> Original path: 2019_BSidesTLV/Secret_Service.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_BSidesTLV/Secret_Service.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 BSidesTLV
**Difficulty:** 

## Description

Hello there, In order for us to trust you, you must prove the you either have access to our RSA keys or already have the encrypted command: "FLAGPLX" (flag please thanks, in short). Come back to us when you have the flag so we know who we're talking to. http://secretservice.challenges.bsidestlv.com/index.php

## Concept

Hello there, In order for us to trust you, you must prove the you either have access to our RSA keys or already have the encrypted command: "FLAGPLX" (flag please thanks, in short). Come back to us when you have the flag so we know who we're talking to. http://secretservice.challenges.bsidestlv.com/index.php

## Objective

Reproduce the documented solution for Secret Service and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, pycryptodome

## Phases

### exploitation: Solution

We enter the website and see two APIs: 1. Execute an encrypted command and view the result 2. "Create Demo Commands" - view the encrypted value for a list of several example commands The demo commands included the following options: Number 2 Number 3 Number 4 Number 5 Number 6 Number 7 Number 8 Number 9 cat hi.txt cat bye.txt CANIHAZSOME? Selecting a demo command returned the encrypted version of it, encoded in Base 64: We could later send this to the "execute" API, and see the return value: We

```bash
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# curl "http://secretservice.challenges.bsidestlv.com/index.php?action=demo&value=2" && echo ""
NDQ5NTAyMTI4NDQ0NTY2OTAyMjQ4NDA5NjczNjQ5MjY5ODAzNjEyOTkxMTU0NzQ3NDE5NzYxMzI0MjcyOTE1MDM3NjQ1NTUxMTAwNTc=
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# curl "http://secretservice.challenges.bsidestlv.com/index.php?action=demo&value=cat%20hi.txt" && echo ""
MTc3MzA0MDM4NDk0OTExNzQyODYyOTM3ODIxMDk5MTAwNDU2NjgyNTAxMDY2NjYyODcxNjQzMjQ5MTkxNDI3MDg2MDY3MTQwMjk1ODM=
```

**Expected:** root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# curl -s "http://secretservice.challenges.bsidestlv.com/index.php?action=demo&value=2" | base64 -d
44950212844456690224840967364926980361299115474741976132427291503764555110057
...
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# echo -n FLAGPLX | xxd -p
464c4147504c58
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# echo $((16#464c4147504c58))
19787091622775896
...
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# printf "%x" 19787091622775896 | xxd -p -r
FLAGPLX

### exploitation: Solution (command 2)

We enter the website and see two APIs: 1. Execute an encrypted command and view the result 2. "Create Demo Commands" - view the encrypted value for a list of several example commands The demo commands included the following options: Number 2 Number 3 Number 4 Number 5 Number 6 Number 7 Number 8 Number 9 cat hi.txt cat bye.txt CANIHAZSOME? Selecting a demo command returned the encrypted version of it, encoded in Base 64: We could later send this to the "execute" API, and see the return value: We

```bash
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# curl "http://secretservice.challenges.bsidestlv.com/index.php?action=execute&value=NDQ5NTAyMTI4NDQ0NTY2OTAyMjQ4NDA5NjczNjQ5MjY5ODAzNjEyOTkxMTU0NzQ3NDE5NzYxMzI0MjcyOTE1MDM3NjQ1NTUxMTAwNTc=" && echo ""
2
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# curl "http://secretservice.challenges.bsidestlv.com/index.php?action=execute&value=MTc3MzA0MDM4NDk0OTExNzQyODYyOTM3ODIxMDk5MTAwNDU2NjgyNTAxMDY2NjYyODcxNjQzMjQ5MTkxNDI3MDg2MDY3MTQwMjk1ODM=" && echo ""
cat hi.txt
```

**Expected:** root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# curl -s "http://secretservice.challenges.bsidestlv.com/index.php?action=demo&value=2" | base64 -d
44950212844456690224840967364926980361299115474741976132427291503764555110057
...
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# echo -n FLAGPLX | xxd -p
464c4147504c58
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# echo $((16#464c4147504c58))
19787091622775896
...
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# printf "%x" 19787091622775896 | xxd -p -r
FLAGPLX

### exploitation: Solution (command 3)

We enter the website and see two APIs: 1. Execute an encrypted command and view the result 2. "Create Demo Commands" - view the encrypted value for a list of several example commands The demo commands included the following options: Number 2 Number 3 Number 4 Number 5 Number 6 Number 7 Number 8 Number 9 cat hi.txt cat bye.txt CANIHAZSOME? Selecting a demo command returned the encrypted version of it, encoded in Base 64: We could later send this to the "execute" API, and see the return value: We

```python
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# ptpython
>>> import requests
>>> import base64
>>> URI = "http://secretservice.challenges.bsidestlv.com/index.php"
>>> def get_representation(n):
...     r = requests.get("{}?action=demo&value={}".format(URI, n))
...     return int(base64.b64decode(r.text))
...
... def run_command(cmd):
...     r = requests.get("{}?action=execute&value={}".format(URI, base64.b64encode(str(cmd).rstrip("L"))))
...     return r.text
>>> 
>>> get_representation(2)
44950212844456690224840967364926980361299115474741976132427291503764555110057L
>>> run_command(get_representation(2))
u'2'
>>> run_command(get_representation(2) * get_representation(2))
u'4'
```

**Expected:** root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# curl -s "http://secretservice.challenges.bsidestlv.com/index.php?action=demo&value=2" | base64 -d
44950212844456690224840967364926980361299115474741976132427291503764555110057
...
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# echo -n FLAGPLX | xxd -p
464c4147504c58
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# echo $((16#464c4147504c58))
19787091622775896
...
root@kali:/media/sf_CTFs/bsidestlv/Secret_Service# printf "%x" 19787091622775896 | xxd -p -r
FLAGPLX

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_BSidesTLV/Secret_Service.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_BSidesTLV/Secret_Service.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
