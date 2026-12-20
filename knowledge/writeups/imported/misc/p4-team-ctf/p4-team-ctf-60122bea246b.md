# TokyoWesterns - easy hash (75pt / 226 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B97B6891AD748664`
> Repository: p4-team/ctf
> Original path: 2020-09-19-tokyowesterns/easy_hash/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/easy_hash/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2020 09 19 Tokyowesterns
**Difficulty:** 

## Description

Public 2020 09 19 tokyowesterns write-up for TokyoWesterns - easy hash (75pt / 226 solves).

## Concept

Public 2020 09 19 tokyowesterns write-up for TokyoWesterns - easy hash (75pt / 226 solves).

## Objective

Reproduce the documented solution for TokyoWesterns - easy hash (75pt / 226 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

curl, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import struct
import os

MSG = b'twctf: please give me the flag of 2020'

assert os.environ['FLAG']

def easy_hash(x):
    m = 0
    for i in range(len(x) - 3):
        m += struct.unpack('<I', x[i:i + 4])[0]
        m = m & 0xffffffff
    return m

def index(request):
    message = request.get_data()
    if message[0:7] != b'twctf: ' or message[-4:] != b'2020':
        return b'invalid message format: ' + message

    if message == MSG:
        return b'dont cheet'

    msg_hash = easy_hash(message)
    expected_hash = easy_hash(MSG)
    if msg_hash == expected_hash:
        return 'Congrats! The flag is ' + os.environ['FLAG']
    return 'Failed: easy_hash({}) is {}. but expected value is {}.'.format(message, msg_hash, expected_hash)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
curl https://crypto01.chal.ctf.westerns.tokyo -d 'twctf: qleare give me the flag of 2020'
Congrats! The flag is <REDACTED_FLAG>
```

## Source

- Repository: `p4-team/ctf`
- Path: `2020-09-19-tokyowesterns/easy_hash/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/easy_hash/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
