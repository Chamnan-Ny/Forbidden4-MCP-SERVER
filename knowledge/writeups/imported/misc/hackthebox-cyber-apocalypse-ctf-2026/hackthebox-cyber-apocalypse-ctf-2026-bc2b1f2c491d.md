# htb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-32A53C16A4B10488`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: quantum/The Coin That Won't Land/htb/solve.py
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Coin%20That%20Won't%20Land/htb/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

!/usr/bin/env python3 # one Bell pair per strand, then answer whatever basis the court asks for

## Concept

!/usr/bin/env python3 # one Bell pair per strand, then answer whatever basis the court asks for

## Objective

Use the documented htb script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- htb
- miscellaneous
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # one Bell pair per strand, then answer whatever basis the court asks for

**Expected:** The script's inputs and assumptions match the target.

### exploitation: htb

Run the documented htb script with challenge-specific values.

```python
#!/usr/bin/env python3
import sys
import requests

def main():
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = sys.argv[2] if len(sys.argv) > 2 else "1337"
    api = f"http://{host}:{port}"
    sess = requests.Session()

    start = sess.post(f"{api}/api/new").json()
    token = <REDACTED_SECRET>"token"]
    strands, rounds = start["strands"], start["rounds"]

    # one Bell pair per strand, then answer whatever basis the court asks for
    bell = [[["H", "a"], ["CX", "a", "b"]] for _ in range(strands)]

    flag = None
    for r in range(rounds):
        c = sess.post(f"{api}/api/commit", json={"token": token, "slots": bell}).json()["challenge"]
        mine = sess.post(f"{api}/api/peek", json={"token": token, "basis": "Z" if c == 0 else "X"}).json()["a_outcomes"]
        res = sess.post(f"{api}/api/open", json={"token": token, "values": mine}).json()
        print(f"round {r:2d}  c={c}  held={res['round_held']}  {res['passes']}/{res['total']}")
        flag = res.get("flag", flag)

    print(flag or "no flag")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `quantum/The Coin That Won't Land/htb/solve.py`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Coin%20That%20Won't%20Land/htb/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
