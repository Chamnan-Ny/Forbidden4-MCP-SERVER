# Break In 2017 - Aalekh and a secret window

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14E57B98C49E86F9`
> Repository: ctfs/write-ups-2017
> Original path: breakin-ctf-2017/networking/Aalekh-and-a-secret-window/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/networking/Aalekh-and-a-secret-window/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Breakin CTF 2017
**Difficulty:** 

## Description

by ironmaniiith When you crack the given md5 (which is easy to crack as it's given that it is a md5sum corresponding to a number), you get the number to be 1143. Now the question gives one more hint that all the windows in the hostel are assigned some numbers, which can be related to the port numbers. Also it was given that Aalekh and that girl do NOT talk in a usual way, which gives us the hint that some other protocol (instead of usual TCP) is involved. On sending a test UDP request on port 1143 of https://felicity.iiit.ac.in, we get the response as: When we change the method to PUT we obtain this: Now if we include the header i-want-flag and set it's value to be true (or anything other th

## Concept

by ironmaniiith When you crack the given md5 (which is easy to crack as it's given that it is a md5sum corresponding to a number), you get the number to be 1143. Now the question gives one more hint that all the windows in the hostel are assigned some numbers, which can be related to the port numbers. Also it was given that Aalekh and that girl do NOT talk in a usual way, which gives us the hint that some other protocol (instead of usual TCP) is involved. On sending a test UDP request on port 1143 of https://felicity.iiit.ac.in, we get the response as: When we change the method to PUT we obtain this: Now if we include the header i-want-flag and set it's value to be true (or anything other th

## Objective

Reproduce the documented solution for Break In 2017 - Aalekh and a secret window and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat

## Phases

### analysis: Write-up

by ironmaniiith When you crack the given md5 (which is easy to crack as it's given that it is a md5sum corresponding to a number), you get the number to be 1143. Now the question gives one more hint that all the windows in the hostel are assigned some numbers, which can be related to the port numbers. Also it was given that Aalekh and that girl do NOT talk in a usual way, which gives us the hint that some other protocol (instead of usual TCP) is involved. On sending a test UDP request on port 11

```bash
printf "hello" | nc -u felicity.iiit.ac.in 1143
# => bad method
```

**Expected:** gives us the hint that some other protocol (instead of usual TCP) is involved.

### analysis: Write-up (command 2)

by ironmaniiith When you crack the given md5 (which is easy to crack as it's given that it is a md5sum corresponding to a number), you get the number to be 1143. Now the question gives one more hint that all the windows in the hostel are assigned some numbers, which can be related to the port numbers. Also it was given that Aalekh and that girl do NOT talk in a usual way, which gives us the hint that some other protocol (instead of usual TCP) is involved. On sending a test UDP request on port 11

```bash
printf "PUT / HTTP/1.0\r\n" | nc -u felicity.iiit.ac.in 1143
# => Header-Missing: i-want-flag
```

**Expected:** gives us the hint that some other protocol (instead of usual TCP) is involved.

### analysis: Write-up (command 3)

by ironmaniiith When you crack the given md5 (which is easy to crack as it's given that it is a md5sum corresponding to a number), you get the number to be 1143. Now the question gives one more hint that all the windows in the hostel are assigned some numbers, which can be related to the port numbers. Also it was given that Aalekh and that girl do NOT talk in a usual way, which gives us the hint that some other protocol (instead of usual TCP) is involved. On sending a test UDP request on port 11

```bash
printf "PUT / HTTP/1.0\r\ni-want-flag: true\r\n" | nc -u felicity.iiit.ac.in 1143
# Only a person who wanted to find the flag - find it, but not use it - would be able to get it.
```

**Expected:** gives us the hint that some other protocol (instead of usual TCP) is involved.

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `breakin-ctf-2017/networking/Aalekh-and-a-secret-window/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/networking/Aalekh-and-a-secret-window/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
