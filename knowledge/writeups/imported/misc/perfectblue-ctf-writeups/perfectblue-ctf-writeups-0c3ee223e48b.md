# tracks 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A48CD6CD58E9F6C`
> Repository: perfectblue/ctf-writeups
> Original path: 2017/csaw-hsf-2017/tracks-300/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/tracks-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017
**Difficulty:** 

## Description

Let's apply some critical thinking skills for a moment. We know that the flag format is not in the standard '<REDACTED_FLAG>' format. This means that the flag is probably encoded in a very strange way such that the regular format would be impossible to use. Along with the challenge name and description, this would indicate strongly that the flag will be found within some side-channel. This is a "BS" problem. We know that Gus Naughton used to work in an industry related to avionics in the past. So this probably indicates something that has to do with planes. We notice the data is refreshing so we set up a quick script to curl it every .1 seconds into a file. After ten minutes we see that the data is looping so we run uniq on it. (loghdu.json) Then we just load each line as json and sort by timestamp. Gus doesn't do stupid crap like octals or hexadecimal so it's probably something to do with the fli

## Concept

Let's apply some critical thinking skills for a moment. We know that the flag format is not in the standard '<REDACTED_FLAG>' format. This means that the flag is probably encoded in a very strange way such that the regular format would be impossible to use. Along with the challenge name and description, this would indicate strongly that the flag will be found within some side-channel. This is a "BS" problem. We know that Gus Naughton used to work in an industry related to avionics in the past. So this probably indicates something that has to do with planes. We notice the data is refreshing so we set up a quick script to curl it every .1 seconds into a file. After ten minutes we see that the data is looping so we run uniq on it. (loghdu.json) Then we just load each line as json and sort by timestamp. Gus doesn't do stupid crap like octals or hexadecimal so it's probably something to do wi

## Objective

Reproduce the documented solution for tracks 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

curl, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
{
  "category": "A0",
  "squawk": "7700",
  "flight": "WF1337",
  "lon": "-70.068680",
  "track": 64,
  "hex": "l0l3b3",
  "altitude": 6000,
  "vert_rate": 0,
  "messages": 3166,
  "lat": "40.933332",
  "speed": 200
}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import json

datas = open('loghdu.txt').readlines()
datas = map(json.loads, datas)
datas.sort(key=lambda snapshot:snapshot['now'])

prev_lon = 0
start_lon = 0
asdf = ''
for snapshot in datas:
    now = snapshot['now']
    snapshot = snapshot['aircraft']
    for ac in snapshot:
        if ac['hex'] == 'l0l3b3':
            lon = float(ac['lon'])
            lat = float(ac['lat'])
            print '{%f, %f},' % (lat, lon),

print asdf
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2017/csaw-hsf-2017/tracks-300/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/tracks-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
