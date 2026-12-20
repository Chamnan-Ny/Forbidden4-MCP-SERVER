# My huge file

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3739CCA6575F1810`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Misc/My-huge-file.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Misc/My-huge-file.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

In this challenge we had to connect to a remote machine trought SSH and find information in a huge file. Upon connecting my first reflex was:

## Concept

Reproduce the documented solution for My huge file and recover the flag.

## Objective

Reproduce the documented solution for My huge file and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Investigation
- Getting the Flag

## Tools

python, file

## Phases

### analysis: Investigation

16 Tb is big for a file, and we can't expect every team to parse that much information in such a short time, without being a news: record with 100 Tb for 23 minutes link Tells us that the the machine doesn't have that much memory to begin with. A quick Google search taught me about sparse files: wiki. The data was only allocated when we attempted to read into it, and we would only get zeros.

**Expected:** df --human-readable

### flag_recovery: Getting the Flag

Fortunately when reading a file in Python 3.3 we can ask to jump to the next allocated chunk: My algorithm was simply to jump in the file with *lseek* read the next few bytes. then using file.tell(). Get the current position, to make another jump with lseek. In the end, the bytes of the flag were scattered across the file. Flag:

```python
os.lseek(file_descriptor, pos, os.SEEK_SET | os.SEEK_DATA)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Misc/My-huge-file.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Misc/My-huge-file.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
