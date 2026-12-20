---
id: challenge-persistence-1654d9
name: Persistence
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: misc
triggers: [persistence, general, cyber apocalypse 2023]
tools: [curl, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c5f361ddf46d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Persistence

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c5f361ddf46d.json` (`TECH-D776F1E3884969A7`)
**Source validation:** `imported`

## When to use

- Persistence
- general
- Cyber Apocalypse 2023

## Steps

### 1. Find the flag

According to the challenge's description, we need to send a GET request to /flag 1000 times?? Yep, it just returns random data. Hmm... Let's write a Python script to automate this process: We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Persistence)-[2023.03.19|13:41:01(HKT)]
└> curl http://{target_ip}:30048/flag
szTzdfvnzT<FN}sWFA6#L$|S
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Persistence)-[2023.03.19|13:47:38(HKT)] └> python3 solve.py [...] [*] Trying 464: |`BHJlB+}@#Ld{b7q"V}?qn~0gCFN [*] Trying 463: nA|r`|sv=KN)s@8+>sYM&y)TQ [*] Trying 466: %kRX=-H0]Q+pW- [*] Trying 467: vZ [*] Trying 468: <REDACTED_FLAG> [+] We found the flag! <REDACTED_FLAG>

### 2. Find the flag (command 2)

According to the challenge's description, we need to send a GET request to /flag 1000 times?? Yep, it just returns random data. Hmm... Let's write a Python script to automate this process: We found the flag! Flag: <REDACTED_FLAG>

```python
#!/usr/bin/env python3
import requests
from threading import Thread
from time import sleep

class Requester:
    def __init__(self, URL):
        self.URL = URL

    def sendRequest(self, tryNumber):
        requestResult = requests.get(self.URL)
        requestText = requestResult.text.strip()
        print(f'[*] Trying {tryNumber}: {requestText}')

        if 'HTB' in requestText:
            print(f'[+] We found the flag! {requestText}')

def main():
    URL = 'http://{target_ip}:30048/flag'
    requester = Requester(URL)

    # Create 1000 jobs
    for job in range(1000):
        thread = Thread(target=requester.sendRequest, args=(job + 1,))
        thread.start()

        # You can adjust how fast of each thread
        sleep(0.02)

if __name__ == '__main__':
    main()
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Persistence)-[2023.03.19|13:47:38(HKT)] └> python3 solve.py [...] [*] Trying 464: |`BHJlB+}@#Ld{b7q"V}?qn~0gCFN [*] Trying 463: nA|r`|sv=KN)s@8+>sYM&y)TQ [*] Trying 466: %kRX=-H0]Q+pW- [*] Trying 467: vZ [*] Trying 468: <REDACTED_FLAG> [+] We found the flag! <REDACTED_FLAG>

## Placeholders to review

`HKT`, `HTB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
