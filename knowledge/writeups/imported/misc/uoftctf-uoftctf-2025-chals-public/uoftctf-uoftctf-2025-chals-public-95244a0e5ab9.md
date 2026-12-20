# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3403F000F26F000`
> Repository: UofTCTF/uoftctf-2025-chals-public
> Original path: decrypt-me/solve/solve.py
> Source: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/decrypt-me/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uoftctf 2025 Chals Public
**Difficulty:** 

## Description

crack rar with rockyou.txt to discover password is toronto416 try seeding random with all times from  2025:01:05 21:13:00-05:00 to 2025:01:05 21:13:59-05:00

## Concept

crack rar with rockyou.txt to discover password is toronto416 try seeding random with all times from  2025:01:05 21:13:00-05:00 to 2025:01:05 21:13:59-05:00

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Tools

file, pycryptodome

## Phases

### analysis: Review the documented script

crack rar with rockyou.txt to discover password is toronto416 try seeding random with all times from  2025:01:05 21:13:00-05:00 to 2025:01:05 21:13:59-05:00

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
from pyads import ADS
from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from time import time
import random
import datetime
# crack rar with rockyou.txt to discover password is toronto416
KEY = SHA256.new(str(random.getrandbits(256)).encode()).digest()
file = "flag.py"
handler = ADS(file)
if handler.has_streams():
    for stream in handler:
        print(f"Stream: {stream}")
        
encrypted = handler.get_stream_content("flag.enc")

# try seeding random with all times from  2025:01:05 21:13:00-05:00 to 2025:01:05 21:13:59-05:00
start_time = datetime.datetime(2025, 1, 5, 21, 13, 0)

for i in range(60):
    random.seed(int((start_time + datetime.timedelta(seconds=i)).timestamp()))
    key = SHA256.new(str(random.getrandbits(256)).encode()).digest()
    cipher = AES.new(key, AES.MODE_EAX, nonce=encrypted[:16])
    try:
        decrypted = cipher.decrypt(encrypted[16:])
        print(f"Decrypted flag: {decrypted.decode()}")
    except:
        pass
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2025-chals-public`
- Path: `decrypt-me/solve/solve.py`
- Commit: `86cbd20dd46d8548862b448eb1730a1ee998cdb3`
- URL: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/decrypt-me/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
