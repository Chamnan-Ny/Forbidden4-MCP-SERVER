# HITCON CTF 2014: Pneumotoulthamicrescopicfilicoloaganiconissis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17E3B10FCAC3F571`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/pneumotoulthamicrescopicfilicoloaganiconissis/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/pneumotoulthamicrescopicfilicoloaganiconissis/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

By searching for the string (just part of it) in the google we find out that it's the http://en.wikipedia.org/wiki/Longest_word_in_English that contains 189 819 characters and apparenty (by reading the hint) it was modified. We need to obtain the original one. Some more Googling reveals the word in its full form: . Now that we have the original, we can write a short Python script: Running the script produces: …which is the flag.

## Concept

By searching for the string (just part of it) in the google we find out that it's the http://en.wikipedia.org/wiki/Longest_word_in_English that contains 189 819 characters and apparenty (by reading the hint) it was modified. We need to obtain the original one. Some more Googling reveals the word in its full form: . Now that we have the original, we can write a short Python script: Running the script produces: …which is the flag.

## Objective

Reproduce the documented solution for HITCON CTF 2014: Pneumotoulthamicrescopicfilicoloaganiconissis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file

## Phases

### analysis: Write-up

By searching for the string (just part of it) in the google we find out that it's the http://en.wikipedia.org/wiki/Longest_word_in_English that contains 189 819 characters and apparenty (by reading the hint) it was modified. We need to obtain the original one. Some more Googling reveals the word in its full form: . Now that we have the original, we can write a short Python script: Running the script produces: …which is the flag.

```python
longest = '' # put the longest word here
longest_modified = '' # put the modified longest word here
i = 0
password = ''
plLen = len(longest_modified)

for j in range(0, plLen):
  c = longest_modified[j]
  d = longest[i]
  if c != d:
    password = <REDACTED_SECRET> + c
  i = i + 1
  j = j + 1

print password
```

**Expected:** reveals the word in its full form: .

### analysis: Write-up (command 2)

By searching for the string (just part of it) in the google we find out that it's the http://en.wikipedia.org/wiki/Longest_word_in_English that contains 189 819 characters and apparenty (by reading the hint) it was modified. We need to obtain the original one. Some more Googling reveals the word in its full form: . Now that we have the original, we can write a short Python script: Running the script produces: …which is the flag.

Documented artifact:
<REDACTED_FLAG>

**Expected:** reveals the word in its full form: .

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/pneumotoulthamicrescopicfilicoloaganiconissis/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/pneumotoulthamicrescopicfilicoloaganiconissis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
