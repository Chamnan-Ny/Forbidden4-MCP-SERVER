# LeakerJo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A9A6BFC9F8E05A7`
> Repository: sameerfakhoury/CTFWriteups
> Original path: NCSCCTFv4/LeakerJo.md
> Source: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/LeakerJo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** NCSCCTFv 4
**Difficulty:** easy

## Description

A Jordanian developer was involved in a data breach targeting the company he worked for. The compromised data appears to contain sensitive information related to the CEO company. At this point, all we have is the underlying breach data itself, and it’s uncertain whether it has been removed from public access. Our goal is to identify and interpret this breach data, as it may hold the flag we’re looking for.

## Concept

A Jordanian developer was involved in a data breach targeting the company he worked for. The compromised data appears to contain sensitive information related to the CEO company. At this point, all we have is the underlying breach data itself, and it’s uncertain whether it has been removed from public access. Our goal is to identify and interpret this breach data, as it may hold the flag we’re looking for.

## Objective

Reproduce the documented solution for LeakerJo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Solution
- Challenge Solution (command 2)

## Tools

file, cyberchef, git

## Phases

### exploitation: Challenge Solution

Once we open the folder we can see anything, upon executing ls-a we can see that we have .git folder, based on that we can execute the git log and git show as git show displays details of a specific commit (diff, message, metadata), while git log lists the commit history) As as can see we have a .pdf file and .txt file, but directly we can’t access the .pdf file to check it’s contents, we can execute the underline command, that takes the file version stored in that commit and writes it to a file

```bash
git show commit:file.pdf > file.pdf
```

**Expected:** 47 5a 43 55 57 36 53 47 4f 4e 54 47 49 59 5a 57 49 4a 47 46 43 4d 5a 57 4d 46 5a 55 59 59 54 54 4e 56 4a 56 45 35 44 52 4a 52 58 48 41 52 42 58 4f 4a 4c 55 49 35 4b 46 4a 4e 33 47 32 34 4b 44 47 45 33 44 47 57 44 56 49 52 5a 44 53 51 32 52 4d 4e 42 45 4d 4d 32 47 4b 52 32 45 45 52 33 58 47 52 47 56 47 34 54 59 4a 4e 34 44 49 4d 54 32 4e 4e 53 58 41 52 4c 56 4f 46 44 55 59 59 54 55 49 52 44 58 45 56 42 55 4e 4a 58 58 53 33 33 43 49 52 43 45 59 4f 4b 53 49 35 46 57 4f 5a 44 59 4b 4e 33 44 45 56 4a 57 49 5a 44 57 51 35 4c 4a 4a 56 46 54 49 55 43 42 4d 52 55 44 4b 55 32 4c 4c 46 32 45 4d 53 44 55 4b 56 4e 45 4d 57 52 58 47 5a 43 54 4d 35 53 4c 4f 4e 42 45 43 32 32 32 4f 52 44 55 4f 57 4b 53 4b 41 5a 45 49 52 53 52 49 46 54 46 55 52 54 57 4f 46 4d 57 36 54 4b 49 4a 4e 4a 55 43 55 53 4e 4b 35 35 44 45 36 4b 51 4d 5a 53 56 49 36 4a 59 4b 42 45 46 47 33 4c 57 47 35 47 56 4d 53 32 43 47 35 45 46 51 33 4b 57 4e 46 5a 56 51 57 54 46 4b 56 49 58 47 55 52 53 4e 42 55 47 47 36 4b 55 50 4a 53 44 47 5

### exploitation: Challenge Solution (command 2)

Once we open the folder we can see anything, upon executing ls-a we can see that we have .git folder, based on that we can execute the git log and git show as git show displays details of a specific commit (diff, message, metadata), while git log lists the commit history) As as can see we have a .pdf file and .txt file, but directly we can’t access the .pdf file to check it’s contents, we can execute the underline command, that takes the file version stored in that commit and writes it to a file

Documented artifact:
Internal memo from CEO RabieZayeed reveals expansion plans into three new global markets by Q2 next year. Confidential budget allocation of $12M earmarked for AI-driven product enhancements. 

Early prototype of "Project Horizon" mentioned, promising breakthrough in virtual collaboration tools. 

Hiring strategy includes recruiting 50 top-tier engineers from rival firms. Zayeed’s message emphasizes “speed, innovation, and bold risk-taking” as pillars for 2026 growth.

For more Information Check this Link: [https://rentry.co/47podscy](https://rentry.co/47podscy)

**Expected:** 47 5a 43 55 57 36 53 47 4f 4e 54 47 49 59 5a 57 49 4a 47 46 43 4d 5a 57 4d 46 5a 55 59 59 54 54 4e 56 4a 56 45 35 44 52 4a 52 58 48 41 52 42 58 4f 4a 4c 55 49 35 4b 46 4a 4e 33 47 32 34 4b 44 47 45 33 44 47 57 44 56 49 52 5a 44 53 51 32 52 4d 4e 42 45 4d 4d 32 47 4b 52 32 45 45 52 33 58 47 52 47 56 47 34 54 59 4a 4e 34 44 49 4d 54 32 4e 4e 53 58 41 52 4c 56 4f 46 44 55 59 59 54 55 49 52 44 58 45 56 42 55 4e 4a 58 58 53 33 33 43 49 52 43 45 59 4f 4b 53 49 35 46 57 4f 5a 44 59 4b 4e 33 44 45 56 4a 57 49 5a 44 57 51 35 4c 4a 4a 56 46 54 49 55 43 42 4d 52 55 44 4b 55 32 4c 4c 46 32 45 4d 53 44 55 4b 56 4e 45 4d 57 52 58 47 5a 43 54 4d 35 53 4c 4f 4e 42 45 43 32 32 32 4f 52 44 55 4f 57 4b 53 4b 41 5a 45 49 52 53 52 49 46 54 46 55 52 54 57 4f 46 4d 57 36 54 4b 49 4a 4e 4a 55 43 55 53 4e 4b 35 35 44 45 36 4b 51 4d 5a 53 56 49 36 4a 59 4b 42 45 46 47 33 4c 57 47 35 47 56 4d 53 32 43 47 35 45 46 51 33 4b 57 4e 46 5a 56 51 57 54 46 4b 56 49 58 47 55 52 53 4e 42 55 47 47 36 4b 55 50 4a 53 44 47 5

## Source

- Repository: `sameerfakhoury/CTFWriteups`
- Path: `NCSCCTFv4/LeakerJo.md`
- Commit: `c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1`
- URL: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/LeakerJo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
