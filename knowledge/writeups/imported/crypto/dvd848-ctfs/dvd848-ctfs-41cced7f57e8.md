# BackHash

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2E28EF21564AB83`
> Repository: Dvd848/CTFs
> Original path: 2019_KipodAfterFree/BackHash.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/BackHash.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2019 KipodAfterFree
**Difficulty:** 

## Description

We found this thingy - we dont know what it does.

## Concept

We found this thingy - we dont know what it does.

## Objective

Reproduce the documented solution for BackHash and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python

## Phases

### exploitation: Solution

We enter the provided link and see the following form: Entering a value and clicking the button results in a request being sent to the server: In the example above, we sent test and received a response of <REDACTED_HASH>. Searching for this response online, we find out that it is the MD5 of the SHA1 of test: So it looks like we have to find a string s such that MD5(SHA1(s)).contains('f1a9'). The following script does that: Output: We send 2286 to the server and get back the flag

Documented artifact:
BackHash
The yeet replaces all occurences of f1a9 with the flag

Result

**Expected:** root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","p
arameters":{"input":"test"}}' && echo
{"backhash":{"status":{"generate":true},"result":{"generate":"68358d5d9cbbf39fe571ba41f26524b6"}}}
...
root@kali:/media/sf_CTFs/kaf/BackHash# python solve.py
plaintext: "2286", hash: 904127e6901da6f1a9cdd436701a253f
...
root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","parameters":{"input":"2286"}}' && echo
{"backhash":{"status":{"generate":true},"result":{"generate":"<REDACTED_FLAG>cdd436701a253f"}}}
...
root@kali:/media/sf_CTFs/kaf/BackHash# echo -n "812" | md5sum
81e74d678581a3bb7a720b019f4f1a93  -
root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","parameters":{"input":"812"}}' && echo
{"backhash

### exploitation: Solution (command 2)

We enter the provided link and see the following form: Entering a value and clicking the button results in a request being sent to the server: In the example above, we sent test and received a response of <REDACTED_HASH>. Searching for this response online, we find out that it is the MD5 of the SHA1 of test: So it looks like we have to find a string s such that MD5(SHA1(s)).contains('f1a9'). The following script does that: Output: We send 2286 to the server and get back the flag

```bash
root@kali:/media/sf_CTFs/kaf/BackHash# echo -n "test" | sha1sum | awk '{ printf $1 }' | md5sum
68358d5d9cbbf39fe571ba41f26524b6  -
```

**Expected:** root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","p
arameters":{"input":"test"}}' && echo
{"backhash":{"status":{"generate":true},"result":{"generate":"68358d5d9cbbf39fe571ba41f26524b6"}}}
...
root@kali:/media/sf_CTFs/kaf/BackHash# python solve.py
plaintext: "2286", hash: 904127e6901da6f1a9cdd436701a253f
...
root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","parameters":{"input":"2286"}}' && echo
{"backhash":{"status":{"generate":true},"result":{"generate":"<REDACTED_FLAG>cdd436701a253f"}}}
...
root@kali:/media/sf_CTFs/kaf/BackHash# echo -n "812" | md5sum
81e74d678581a3bb7a720b019f4f1a93  -
root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","parameters":{"input":"812"}}' && echo
{"backhash

### exploitation: Solution (command 3)

We enter the provided link and see the following form: Entering a value and clicking the button results in a request being sent to the server: In the example above, we sent test and received a response of <REDACTED_HASH>. Searching for this response online, we find out that it is the MD5 of the SHA1 of test: So it looks like we have to find a string s such that MD5(SHA1(s)).contains('f1a9'). The following script does that: Output: We send 2286 to the server and get back the flag

```python
import hashlib

target = 'f1a9'
candidate = 0
while True:
    plaintext = str(candidate)
    hash = hashlib.sha1(plaintext.encode('ascii')).hexdigest()
    hash = hashlib.md5(hash.encode('ascii')).hexdigest()
    if target in hash:
        print('plaintext: "' + plaintext + '", hash: ' + hash)
        break
    candidate = candidate + 1
```

**Expected:** root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","p
arameters":{"input":"test"}}' && echo
{"backhash":{"status":{"generate":true},"result":{"generate":"68358d5d9cbbf39fe571ba41f26524b6"}}}
...
root@kali:/media/sf_CTFs/kaf/BackHash# python solve.py
plaintext: "2286", hash: 904127e6901da6f1a9cdd436701a253f
...
root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","parameters":{"input":"2286"}}' && echo
{"backhash":{"status":{"generate":true},"result":{"generate":"<REDACTED_FLAG>cdd436701a253f"}}}
...
root@kali:/media/sf_CTFs/kaf/BackHash# echo -n "812" | md5sum
81e74d678581a3bb7a720b019f4f1a93  -
root@kali:/media/sf_CTFs/kaf/BackHash# curl 'http://ctf.kaf.sh:1070/scripts/backend/backhash/backhash.php' -H 'Content-Type: application/x-www-form-urlencoded' --data-binary 'backhash={"action":"generate","parameters":{"input":"812"}}' && echo
{"backhash

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_KipodAfterFree/BackHash.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/BackHash.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
