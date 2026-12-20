# findme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CA2E0CA6CCF5E77`
> Repository: siunam321/CTF-Writeups
> Original path: CrewCTF-2023/Misc/findme/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/CrewCTF-2023/Misc/findme/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CrewCTF 2023
**Difficulty:** 

## Description

176 solves / 100 points Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Concept

176 solves / 100 points Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Objective

Reproduce the documented solution for findme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

python, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: As you can see, it's a road somewhere in Japan. (As a Hongkonger, I can read traditional and simplify Chinese, as well as some kanji, so right off the bat I knew it's in Japan.) During doing OSINT in finding a place, I always take a note of some characteristics of the picture: 1. Tall building on the top left 2. 2 road signs, 1 is brown, 1 is blue 3. It has an overpass, stair is on the right side 4. It has a shelter map on the left side (避難場所) 5. It has

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Misc/findme)-[2023.07.08|16:58:47(HKT)]
└> file chall.png
chall.png: PNG image data, 1920 x 963, 8-bit/color RGB, non-interlaced
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Misc/findme)-[2023.07.08|17:36:10(HKT)]
└> python3 solve.py
[*] Trying coordinate: 35.6682,138.5699 (crew{35.6682,138.5699}). Hashed: cbb510f471de8b8808890599e9893afa
[+] Found correct coordinate: 35.6682,138.5699. Hashed: cbb510f471de8b8808890599e9893afa

### flag_recovery: Find the flag (command 2)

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

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Misc/findme)-[2023.07.08|17:36:10(HKT)]
└> python3 solve.py
[*] Trying coordinate: 35.6682,138.5699 (crew{35.6682,138.5699}). Hashed: cbb510f471de8b8808890599e9893afa
[+] Found correct coordinate: 35.6682,138.5699. Hashed: cbb510f471de8b8808890599e9893afa

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `CrewCTF-2023/Misc/findme/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/CrewCTF-2023/Misc/findme/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
