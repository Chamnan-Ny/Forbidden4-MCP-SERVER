---
id: challenge-findme-145c90
name: findme
description: 176 solves / 100 points Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆
category: misc
triggers: [findme, encoding, crewctf 2023]
tools: [python, file]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-04694d7f4aae
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# findme

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-04694d7f4aae.json` (`TECH-6CA2E0CA6CCF5E77`)
**Source validation:** `imported`

## When to use

- findme
- encoding
- CrewCTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: As you can see, it's a road somewhere in Japan. (As a Hongkonger, I can read traditional and simplify Chinese, as well as some kanji, so right off the bat I knew it's in Japan.) During doing OSINT in finding a place, I always take a note of some characteristics of the picture: 1. Tall building on the top left 2. 2 road signs, 1 is brown, 1 is blue 3. It has an overpass, stair is on the right side 4. It has a shelter map on the left side (避難場所) 5. It has

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Misc/findme)-[2023.07.08|16:58:47(HKT)]
└> file chall.png
chall.png: PNG image data, 1920 x 963, 8-bit/color RGB, non-interlaced
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Misc/findme)-[2023.07.08|17:36:10(HKT)] └> python3 solve.py [*] Trying coordinate: 35.6682,138.5699 (crew{35.6682,138.5699}). Hashed: cbb510f471de8b8808890599e9893afa [+] Found correct coordinate: 35.6682,138.5699. Hashed: cbb510f471de8b8808890599e9893afa

### 2. Find the flag (command 2)

In this challenge, we can download a file: As you can see, it's a road somewhere in Japan. (As a Hongkonger, I can read traditional and simplify Chinese, as well as some kanji, so right off the bat I knew it's in Japan.) During doing OSINT in finding a place, I always take a note of some characteristics of the picture: 1. Tall building on the top left 2. 2 road signs, 1 is brown, 1 is blue 3. It has an overpass, stair is on the right side 4. It has a shelter map on the left side (避難場所) 5. It has

```python
#!/usr/bin/env python3
from hashlib import md5

if __name__ == '__main__':
    targetFlagMd5 = 'cbb510f471de8b8808890599e9893afa'
    latitude = '35'
    longitude = '138'
    try:
        for latitudeDecimal in range(6600, 10000):
            for longitudeDecimal in range(5000, 10000):
                coordinate = f'{latitude}.{latitudeDecimal:04d},{longitude}.{longitudeDecimal:04d}'
                flag = 'crew{' + coordinate + '}'
                hashed = md5(flag.encode('utf-8')).hexdigest()
                
                print(f'[*] Trying coordinate: {coordinate} ({flag}). Hashed: {hashed}', end='\r')
                if hashed == targetFlagMd5:
                    print(f'\n[+] Found correct coordinate: {coordinate}. Hashed: {hashed}')
                    exit(0)
    except KeyboardInterrupt:
        print('\n[*] Bye!')
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Misc/findme)-[2023.07.08|17:36:10(HKT)] └> python3 solve.py [*] Trying coordinate: 35.6682,138.5699 (crew{35.6682,138.5699}). Hashed: cbb510f471de8b8808890599e9893afa [+] Found correct coordinate: 35.6682,138.5699. Hashed: cbb510f471de8b8808890599e9893afa

## Placeholders to review

`HKT`, `RGB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
