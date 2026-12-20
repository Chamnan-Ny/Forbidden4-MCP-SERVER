# H1 Thermostat - FLAG1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A275C63AC1BCDDB`
> Repository: testert1ng/hacker101-ctf
> Original path: h1_thermostat/flag1/README.md
> Source: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/h1_thermostat/flag1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hacker 101 CTF
**Difficulty:** 

## Description

There are different messages sending through. We can decode them with [base64][1]. As the app shows current temperature is 73 and target 70. Tried to manually change the temperature by encode But got an error as following

## Concept

There are different messages sending through. We can decode them with [base64][1]. As the app shows current temperature is 73 and target 70. Tried to manually change the temperature by encode But got an error as following

## Objective

Reproduce the documented solution for H1 Thermostat - FLAG1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x00 Params
- 0x00 Params (command 2)
- 0x01 Check Source

## Phases

### analysis: 0x00 Params

There are different messages sending through. We can decode them with [base64][1]. As the app shows current temperature is 73 and target 70. Tried to manually change the temperature by encode But got an error as following

```javascript
//eyJjbWQiOiJzZXRUZW1wIiwidGVtcCI6NzN9
base64({"cmd":"setTemp","temp":73})
```

**Expected:** shows current temperature is 73 and target 70.

### analysis: 0x00 Params (command 2)

There are different messages sending through. We can decode them with [base64][1]. As the app shows current temperature is 73 and target 70. Tried to manually change the temperature by encode But got an error as following

Documented artifact:
//eyJzdWNjZXNzIjogZmFsc2UsICJlcnJvciI6ICJNQUMgZmFpbHVyZSJ9
{"success": false, "error": "MAC failure"}

**Expected:** shows current temperature is 73 and target 70.

### exploitation: 0x01 Check Source

Something wrong with that MAC. Need go back to check the source for some help. Both flags can be found here. [1]: https://www.base64decode.org/

Documented artifact:
classes.dex -> com -> hacker101 -> level11 -> PlayloadRequest

## Source

- Repository: `testert1ng/hacker101-ctf`
- Path: `h1_thermostat/flag1/README.md`
- Commit: `dabdea75ac6d72ae5796e5809f4a9330ff9ec301`
- URL: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/h1_thermostat/flag1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
