# Persistence

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D776F1E3884969A7`
> Repository: siunam321/CTF-Writeups
> Original path: Cyber-Apocalypse-2023/Misc/Persistence/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Misc/Persistence/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Persistence and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

curl, python

## Phases

### flag_recovery: Find the flag

According to the challenge's description, we need to send a GET request to /flag 1000 times?? Yep, it just returns random data. Hmm... Let's write a Python script to automate this process: We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Persistence)-[2023.03.19|13:41:01(HKT)]
└> curl http://{target_ip}:30048/flag
szTzdfvnzT<FN}sWFA6#L$|S
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Persistence)-[2023.03.19|13:47:38(HKT)]
└> python3 solve.py
[...]
[*] Trying 464: |`BHJlB+}@#Ld{b7q"V}?qn~0gCFN
[*] Trying 463: nA|r`|sv=KN)s@8+>sYM&y)TQ
[*] Trying 466: %kRX=-H0]Q+pW-
[*] Trying 467: vZ
[*] Trying 468: <REDACTED_FLAG>
[+] We found the flag! <REDACTED_FLAG>

### flag_recovery: Find the flag (command 2)

According to the challenge's description, we need to send a GET request to /flag 1000 times?? Yep, it just returns random data. Hmm... Let's write a Python script to automate this process: We found the flag! Flag: <REDACTED_FLAG>

```py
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

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Persistence)-[2023.03.19|13:47:38(HKT)]
└> python3 solve.py
[...]
[*] Trying 464: |`BHJlB+}@#Ld{b7q"V}?qn~0gCFN
[*] Trying 463: nA|r`|sv=KN)s@8+>sYM&y)TQ
[*] Trying 466: %kRX=-H0]Q+pW-
[*] Trying 467: vZ
[*] Trying 468: <REDACTED_FLAG>
[+] We found the flag! <REDACTED_FLAG>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Cyber-Apocalypse-2023/Misc/Persistence/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Misc/Persistence/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
